#!/usr/bin/env python3
"""Generate the comparator page from the graph (RT-VIS-03, section 7.2; V-25; PC2, PC3, PC4, PC5, PC9).

web/comparador/index.html shows, for Brazil (PL 2338, Senate text 2024) and the EU (AI Act):
  - the declared limits of the observatory (RT-VIS-03, chapter 9), at the top;
  - the matrix of the 25 criteria plus E1: value and label on the approved scale, the justifying articles
    (linked to their resolvable IRI pages) and the agreement with the paper's authors (PC5, V-09);
  - the provisions side by side, with correspondence type and transposition (PC2);
  - what was incorporated without capacity (PC3) and exposure without coverage (PC4, with its scope);
  - what is specific to Brazil (QN1 specificities, PC9).

Generated from the graph; never edited by hand.

Usage:
  python3 scripts/ontologia/build_comparador.py           # regenerate
  python3 scripts/ontologia/build_comparador.py --check   # fail if the page differs from the graph
"""

from __future__ import annotations

import argparse
import html
import sys
from collections import defaultdict
from pathlib import Path

import rdflib
from rdflib.namespace import DCTERMS, RDF, RDFS, SKOS

sys.path.insert(0, str(Path(__file__).resolve().parent))
import consultas  # noqa: E402
import publicar_iris  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "web/comparador/index.html"
OUT_VISUAL = ROOT / "web/comparador/visual/index.html"
H = rdflib.Namespace("https://hrai-go.aeonbridge.io/ontology/regulatory#")
C = rdflib.Namespace("https://hrai-go.aeonbridge.io/ontology/comparativo#")
SUBJECT = {"Brasil": rdflib.URIRef("https://hrai-go.aeonbridge.io/data/regulatory/br/pl2338#Versao_2024"),
           "UE": rdflib.URIRef("https://hrai-go.aeonbridge.io/data/regulatory/eu/aiact#AIAct_2024")}
LIMITS = [
    ("Não é aconselhamento jurídico.", "Marcar algo como potencialmente afetado não diz se há conformidade ou violação."),
    ("Perspectivas sintéticas não são representativas da população.", "Elas ampliam o que é considerado; não substituem consulta pública."),
    ("Lacunas valem dentro do escopo declarado.", "Uma ausência só vale dentro do escopo da avaliação de cobertura que a produziu."),
    ("Validade das codificações.", "As codificações dependem das escalas aprovadas e da revisão humana; a concordância com os autores do paper é publicada para tornar isso visível."),
]
CSS = """body{margin:0;background:#0B1220;color:#EAF0F7;font:16px/1.55 system-ui,-apple-system,"Segoe UI",sans-serif}
main{max-width:1100px;margin:0 auto;padding:28px 20px 60px}a{color:#7CC4FF}h1{font-size:28px;margin:0 0 6px}h2{font-size:21px;margin:34px 0 8px}
.nota{color:#93A3BC;font-size:14px}.limites{border:1px dashed rgba(214,226,240,.35);border-radius:10px;padding:12px 16px;margin:16px 0}
.limites li{margin:4px 0}table{width:100%;border-collapse:collapse;font-size:14px}th,td{text-align:left;vertical-align:top;padding:7px 8px;border-top:1px solid rgba(214,226,240,.14)}
th{color:#93A3BC;font-weight:600}.ok{color:#9FE3D9}.div{color:#F5C571}.v{font-weight:700}
.card{border-top:1px solid rgba(214,226,240,.14);padding:10px 0}nav a{display:inline-block;margin-right:14px;min-height:44px;line-height:44px}
/* iPad / toque: links de artigo (números curtos) ganham área de toque maior sem mudar o layout; botões de 44 px */
@media (pointer:coarse){main a,nav a{position:relative}main a::after{content:"";position:absolute;inset:-14px -8px}.filtros button{min-height:44px}nav a{min-height:44px}}"""


def label(g, x) -> str:
    return str(g.value(x, RDFS.label) or g.value(x, SKOS.prefLabel) or str(x).split("#")[-1])


def link(g, x, text=None) -> str:
    return f"<a href='{html.escape(publicar_iris.href(x))}'>{html.escape(text or label(g, x))}</a>"


def build() -> str:
    g = consultas.reasoned_graph()
    authors = rdflib.URIRef("https://hrai-go.aeonbridge.io/data/comparativo/codificacoes#AutoresAlanoca2025")
    codings = defaultdict(dict)   # criterion -> {(jur, who): coding}
    for c in g.subjects(RDF.type, H.CriterionCoding):
        subj = g.value(c, H.codingSubject)
        jur = next((j for j, s in SUBJECT.items() if s == subj), None)
        if jur:
            who = "autores" if g.value(c, H.codingCoder) == authors else "sessao"
            codings[g.value(c, H.codingCriterion)][(jur, who)] = c
    crits = sorted(codings, key=lambda k: (str(g.value(k, SKOS.notation)).startswith("E"), int(str(g.value(k, SKOS.notation))[1:])))
    rows = []
    for k in crits:
        cells = [f"<td><b>{html.escape(str(g.value(k, SKOS.notation)))}</b> {html.escape(str(g.value(k, SKOS.altLabel) or label(g, k)))}</td>"]
        for jur in ("Brasil", "UE"):
            c, a = codings[k].get((jur, "sessao")), codings[k].get((jur, "autores"))
            if c is None:
                cells.append("<td>—</td>"); continue
            v = int(float(g.value(c, H.codingScaleValue)))
            arts = ", ".join(link(g, d, str(g.value(d, SKOS.notation) or "")) for d in sorted(g.objects(c, H.codingJustifiedBy), key=lambda d: int(str(g.value(d, SKOS.notation) or 0))))
            agree = ""
            if a is not None:
                av = int(float(g.value(a, H.codingScaleValue)))
                agree = f"<br><span class='{'ok' if av == v else 'div'}'>autores: {av}{' (concorda)' if av == v else ' (diverge)'}</span>"
            reviewed = any((cand, H.hasReviewDecision, None) in g for cand in g.subjects(DCTERMS.subject, c))
            cells.append(f"<td><span class='v'>{v}</span> {html.escape(str(g.value(c, H.codingValueLabel)))}<br><span class='nota'>art. {arts}"
                         f" · {'revisada' if reviewed else 'candidata'}</span>{agree}</td>")
        rows.append("<tr>" + "".join(cells) + "</tr>")
    corr = []
    for c in sorted(g.subjects(RDF.type, H.ProvisionCorrespondence), key=str):
        src, dst, t = g.value(c, H.correspondenceFrom), g.value(c, H.correspondenceTo), g.value(c, H.correspondenceHasType)
        transposed = (dst, H.provisionTransposedFrom, src) in g
        corr.append(f"<tr><td>{link(g, dst)}</td><td>{link(g, src)}</td><td>{html.escape(label(g, t).replace('Correspondence', ''))}"
                    f"{' · transposição (R26)' if transposed else ''}</td><td class='nota'>{html.escape(str(g.value(c, RDFS.comment) or ''))}</td></tr>")
    q = lambda name: next(p for p in consultas.QUERIES.glob(name + "_*.rq") if not p.name.startswith("._")).read_text(encoding="utf-8")  # noqa: E731
    pc3 = [f"<li>{link(g, r.requisito)}: {html.escape(str(r.situacao))}" + (f" ({link(g, r.indicador)})" if r.indicador else "") + "</li>"
           for r in g.query(q("PC3"))]
    pc4 = list(g.query(q("PC4")))
    specs = []
    for s in sorted(g.subjects(RDF.type, H.NationalSpecificity), key=str):
        comps = "".join(f"<li>{html.escape(label(g, g.value(c, H.comparisonJurisdiction)))}: {html.escape(str(g.value(c, H.comparisonValue)))}</li>"
                        for c in sorted(g.objects(s, H.specificityComparison), key=lambda c: label(g, g.value(c, H.comparisonJurisdiction))))
        specs.append(f"<div class='card'><b>{link(g, s)}</b><br><span class='nota'>{html.escape(label(g, g.value(s, H.specificityDimension)))} · "
                     f"{html.escape(label(g, g.value(s, H.differenceType)))}</span><ul>{comps}</ul></div>")
    return (f"<!DOCTYPE html><html lang='pt-BR'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'>"
            f"<title>Comparador Brasil × UE · HRAI-GO</title><style>{CSS}</style></head><body><main>"
            f"<nav><a href='/'>HRAI-GO</a><a href='/#conhecimento'>Conhecimento</a><a href='/ontology/regulatory/'>Ontologia</a><a href='/ao-vivo/'>Câmara ao vivo</a><a href='/comparador/visual/'>Versão visual</a></nav>"
            f"<h1>Comparador Brasil × União Europeia</h1><p class='nota'>Brasil: PL 2338, texto aprovado pelo Senado (2024). UE: AI Act (2024). "
            f"Gerado do grafo (scripts/ontologia/build_comparador.py); cada valor abre o artigo que o justifica.</p>"
            f"<div class='limites'><b>Limites declarados</b><ul>" + "".join(f"<li><b>{html.escape(a)}</b> {html.escape(b)}</li>" for a, b in LIMITS) + "</ul></div>"
            f"<h2>Critérios da taxonomia (25 + E1)</h2><p class='nota'>Escalas aprovadas (D-02). Ao lado, o valor dos autores do paper convertido para a mesma escala.</p>"
            f"<table><thead><tr><th>Critério</th><th>Brasil</th><th>UE</th></tr></thead><tbody>{''.join(rows)}</tbody></table>"
            f"<h2>Dispositivos lado a lado</h2><table><thead><tr><th>Brasil</th><th>AI Act</th><th>Tipo</th><th>Por quê</th></tr></thead><tbody>{''.join(corr)}</tbody></table>"
            f"<h2>Incorporado sem capacidade</h2><ul>{''.join(pc3)}</ul>"
            f"<h2>Exposição sem cobertura</h2><p class='nota'>" + (f"{len(pc4)} exposições" if pc4 else
              "Nenhuma lacuna afirmada: falta declarar o escopo da avaliação de cobertura (premissa P-03); sem escopo, uma ausência não vale.") + "</p>"
            f"<h2>O que é próprio do Brasil</h2>{''.join(specs)}</main></body></html>\n")


# ----------------------------------------------------------------------------- visual version
import math  # noqa: E402

FLAG_NAMES = {"Brasil": "br", "UE": "eu", "União Europeia": "eu", "China": "cn", "Reino Unido": "uk",
              "Estados Unidos da América": "us", "Estados Unidos": "us"}


def _star(cx: float, cy: float, r: float, fill: str) -> str:
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.4
        pts.append(f"{cx + rr * math.cos(a):.2f},{cy + rr * math.sin(a):.2f}")
    return f"<polygon points='{' '.join(pts)}' fill='{fill}'/>"


def flag(code: str, size: int = 26) -> str:
    """Inline SVG flag (simplified), 3:2 box; no external assets, so it prints and works offline."""
    body = {
        "br": "<rect width='30' height='20' fill='#009C3B'/><polygon points='15,2.2 27.4,10 15,17.8 2.6,10' fill='#FFDF00'/>"
              "<circle cx='15' cy='10' r='4.6' fill='#002776'/><path d='M10.6 8.7 Q15 7.4 19.4 11.3' stroke='#fff' stroke-width='.9' fill='none'/>",
        "eu": "<rect width='30' height='20' fill='#003399'/>" + "".join(
            _star(15 + 6.4 * math.cos(i * math.pi / 6), 10 + 6.4 * math.sin(i * math.pi / 6), 1.25, "#FFCC00") for i in range(12)),
        "cn": "<rect width='30' height='20' fill='#DE2910'/>" + _star(5.5, 5.2, 2.9, "#FFDE00") + _star(10.6, 2.2, .95, "#FFDE00")
              + _star(12.4, 4.4, .95, "#FFDE00") + _star(12.4, 7.2, .95, "#FFDE00") + _star(10.6, 9.2, .95, "#FFDE00"),
        "uk": "<rect width='30' height='20' fill='#012169'/><path d='M0 0L30 20M30 0L0 20' stroke='#fff' stroke-width='3.4'/>"
              "<path d='M0 0L30 20M30 0L0 20' stroke='#C8102E' stroke-width='1.3'/><path d='M15 0V20M0 10H30' stroke='#fff' stroke-width='6'/>"
              "<path d='M15 0V20M0 10H30' stroke='#C8102E' stroke-width='3.4'/>",
        "us": "<rect width='30' height='20' fill='#fff'/>" + "".join(f"<rect y='{i * 20 / 13 * 2:.2f}' width='30' height='{20 / 13:.2f}' fill='#B22234'/>" for i in range(7))
              + "<rect width='13' height='10.8' fill='#3C3B6E'/>" + "".join(
                  f"<circle cx='{2 + c * 2.4 + (1.2 if r % 2 else 0):.1f}' cy='{1.6 + r * 1.9:.1f}' r='.45' fill='#fff'/>" for r in range(5) for c in range(4)),
    }.get(code)
    if body is None:
        return ""
    h = round(size * 2 / 3)
    return f"<svg class='flag' viewBox='0 0 30 20' width='{size}' height='{h}' role='img' aria-hidden='true'>{body}</svg>"


VCSS = """:root{--bg:#070C16;--tx:#EAF0F7;--tx2:#93A3BC;--ln:rgba(214,226,240,.14);--br:#3DD68C;--eu:#6C9BFF;--am:#F5C571;--ok:#9FE3D9}
*{box-sizing:border-box}body{margin:0;background:radial-gradient(1200px 600px at 80% -10%,#14223A,#070C16 55%) fixed;color:var(--tx);font:16px/1.55 system-ui,-apple-system,"Segoe UI",sans-serif}
main{max-width:1100px;margin:0 auto;padding:22px 20px 80px}a{color:#7CC4FF}.nota{color:var(--tx2);font-size:14px}
nav a{display:inline-block;margin-right:14px;min-height:44px;line-height:44px}
h1{font-size:clamp(26px,4vw,40px);line-height:1.1;margin:6px 0 8px;letter-spacing:-.02em}h2{font-size:22px;margin:46px 0 6px;letter-spacing:-.01em}
.flag{border-radius:3px;box-shadow:0 0 0 1px rgba(255,255,255,.25);display:block;flex:none}
.hero{display:flex;align-items:center;gap:18px;flex-wrap:wrap;margin:6px 0 4px}.duo{display:flex;align-items:center;gap:12px}
.duo .lado{display:flex;align-items:center;gap:8px;font-weight:700}.duo .lado .flag{width:44px;height:auto}
.pont{position:relative;width:110px;height:6px}.pont:before{content:"";position:absolute;inset:2px 0;background:repeating-linear-gradient(90deg,var(--am) 0 8px,transparent 8px 14px);background-size:14px 2px;animation:flui 1s linear infinite;opacity:.8}
.pont i{position:absolute;top:-1px;left:0;width:8px;height:8px;border-radius:50%;background:var(--am);box-shadow:0 0 10px var(--am);animation:vai 2.2s ease-in-out infinite}
@keyframes flui{to{background-position-x:14px}}@keyframes vai{0%{left:0;opacity:0}15%{opacity:1}85%{opacity:1}100%{left:calc(100% - 8px);opacity:0}}
.limites{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:10px;margin:18px 0}
.lim{border:1px dashed rgba(214,226,240,.35);border-radius:12px;padding:12px 14px;background:rgba(7,12,22,.45)}.lim b{display:block;margin-bottom:2px}
.lim:before{content:"!";display:inline-grid;place-items:center;width:20px;height:20px;border-radius:50%;background:var(--am);color:#1b1304;font-weight:800;font-size:13px;margin-bottom:6px}
.resumo{display:flex;gap:10px;flex-wrap:wrap;margin:14px 0}.resumo .n{border:1px solid var(--ln);border-radius:12px;padding:8px 14px;background:rgba(7,12,22,.5)}.resumo b{font-size:22px;margin-right:6px}
.filtros{display:flex;gap:8px;flex-wrap:wrap;margin:10px 0 6px}.filtros button{font:inherit;font-size:14px;color:var(--tx);background:rgba(7,12,22,.55);border:1px solid var(--ln);border-radius:999px;padding:8px 16px;min-height:44px;cursor:pointer}
.filtros button[aria-pressed=true]{background:var(--am);color:#1b1304;border-color:var(--am);font-weight:700}
.legenda{display:flex;gap:16px;flex-wrap:wrap;font-size:13px;color:var(--tx2);margin:4px 0 14px}.legenda span{display:inline-flex;align-items:center;gap:6px}
.crit{border-top:1px solid var(--ln);padding:16px 0 12px;opacity:0;transform:translateY(14px);transition:opacity .6s,transform .6s}.crit.on{opacity:1;transform:none}
.crit h3{margin:0 0 2px;font-size:16px}.crit h3 small{color:var(--am);font:600 12px ui-monospace,monospace;margin-right:8px;letter-spacing:.08em}
.eixo{position:relative;height:78px;margin:14px 6px 2px}.eixo .reg{position:absolute;left:4%;right:4%;top:22px;height:2px;background:var(--ln)}
.eixo .tk{position:absolute;top:-8px;transform:translateX(-50%);font:11px ui-monospace,monospace;color:var(--tx2)}
.mk{position:absolute;top:8px;width:30px;height:30px;transform:translateX(-50%);border-radius:50%;display:grid;place-items:center;background:#0B1220;border:2px solid var(--c);box-shadow:0 0 0 4px color-mix(in srgb,var(--c) 18%,transparent);transition:left 1s cubic-bezier(.2,.8,.2,1)}
.mk .flag{width:20px;height:auto}.mk.pequeno{top:50px;width:20px;height:20px;border-width:2px;box-shadow:none;opacity:.95}.mk.pequeno .flag{width:12px}
.mk.ok{border-color:var(--ok)}.mk.div{border-color:var(--am)}
.cabo{position:absolute;top:21px;height:4px;border-radius:4px;transform-origin:var(--o);transform:scaleX(0);transition:transform 1.1s cubic-bezier(.2,.8,.2,1) .25s;background:repeating-linear-gradient(90deg,var(--am) 0 8px,transparent 8px 14px);background-size:14px 4px;animation:flui 1s linear infinite}
.crit.on .cabo{transform:scaleX(1)}.cabo i{position:absolute;top:-2px;width:8px;height:8px;border-radius:50%;background:var(--am);box-shadow:0 0 10px var(--am);left:0;animation:vai 2.4s ease-in-out infinite}.cabo.volta i{animation-direction:reverse}
.igual .mk{animation:pulsa 2.4s ease-in-out infinite}@keyframes pulsa{50%{box-shadow:0 0 0 9px color-mix(in srgb,var(--c) 6%,transparent)}}
.sel{position:absolute;top:-2px;left:50%;transform:translateX(-50%);font:700 11px system-ui;background:var(--ok);color:#06241f;border-radius:999px;padding:1px 9px;white-space:nowrap}
.dets{display:grid;grid-template-columns:1fr 1fr;gap:10px 18px}.det{display:flex;gap:10px;align-items:flex-start;font-size:14px}.det .flag{margin-top:4px;width:26px;height:auto}
.det .v{font-weight:800;font-size:17px;color:var(--c)}.ok{color:var(--ok)}.div{color:var(--am)}
.sec{margin-top:6px}.par{display:grid;grid-template-columns:1fr 150px 1fr;gap:6px 12px;align-items:center;border-top:1px solid var(--ln);padding:14px 0 10px;opacity:0;transform:translateY(14px);transition:opacity .6s,transform .6s}.par.on{opacity:1;transform:none}
.chip{display:flex;gap:8px;align-items:center;border:1px solid var(--c);border-radius:12px;padding:9px 12px;background:color-mix(in srgb,var(--c) 10%,#0B1220);font-size:14px}.chip .flag{width:26px;height:auto}
.lig{position:relative;height:30px;text-align:center;font-size:12px;color:var(--am);display:flex;align-items:center;justify-content:center}.lig:before{content:"";position:absolute;left:0;right:0;top:50%;height:2px;background:repeating-linear-gradient(90deg,var(--am) 0 8px,transparent 8px 14px);background-size:14px 2px;animation:flui 1s linear infinite}
.lig span{position:relative;background:#0B1220;padding:0 8px;border-radius:99px}
.par .por{grid-column:1/-1}
ul.sem{margin:6px 0;padding-left:20px}
.esp{border:1px solid var(--ln);border-radius:16px;padding:14px 16px;margin:12px 0;background:rgba(7,12,22,.5)}.esp header{display:flex;gap:12px;align-items:center}.esp header .flag{width:34px;height:auto}
.raios{margin:10px 0 0 16px;padding-left:18px;border-left:2px dashed rgba(245,197,113,.4);display:grid;gap:8px;position:relative}
.raios .r{display:flex;gap:10px;align-items:flex-start;font-size:14px;position:relative}.raios .r:before{content:"";position:absolute;left:-18px;top:13px;width:16px;border-top:2px dashed rgba(245,197,113,.4)}
.raios .r .flag{margin-top:2px;width:26px;height:auto}
.dot{position:absolute;left:-5px;top:0;width:8px;height:8px;border-radius:50%;background:var(--am);box-shadow:0 0 10px var(--am);animation:desce 3s ease-in-out infinite}@keyframes desce{0%{top:-4px;opacity:0}15%{opacity:1}85%{opacity:1}100%{top:calc(100% - 4px);opacity:0}}
@media(max-width:700px){.dets{grid-template-columns:1fr}.par{grid-template-columns:1fr}.lig{height:36px}}
@media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}.crit,.par{opacity:1;transform:none}.cabo{transform:scaleX(1)}}
/* iPad / toque: links de artigo (números curtos) ganham área de toque maior sem mudar o layout; botões de 44 px */
@media (pointer:coarse){main a,nav a{position:relative}main a::after{content:"";position:absolute;inset:-14px -8px}.filtros button{min-height:44px}nav a{min-height:44px}}"""

VJS = """(function(){
var reduz=matchMedia('(prefers-reduced-motion: reduce)').matches;
var els=[].slice.call(document.querySelectorAll('.crit,.par'));
if(reduz||!('IntersectionObserver' in window)){els.forEach(function(e){e.classList.add('on')});}
else{var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('on');io.unobserve(e.target);}})},{rootMargin:'0px 0px -8% 0px'});els.forEach(function(e){io.observe(e)});}
var bt=[].slice.call(document.querySelectorAll('.filtros button'));
bt.forEach(function(b){b.addEventListener('click',function(){bt.forEach(function(x){x.setAttribute('aria-pressed',x===b?'true':'false')});
var f=b.dataset.f;document.querySelectorAll('.crit').forEach(function(c){var ig=c.dataset.igual==='1',dv=c.dataset.dive==='1';c.hidden=!(f==='todos'||(f==='iguais'&&ig)||(f==='diferem'&&!ig)||(f==='divergem'&&dv));if(!c.hidden)c.classList.add('on');});});});
})();"""


def _pos(v: int) -> float:
    return 4 + v / 3 * 92


def build_visual() -> str:
    """Visual twin of the comparator page: same values, articles, texts and links; flags identify the origin and motion links them."""
    g = consultas.reasoned_graph()
    authors = rdflib.URIRef("https://hrai-go.aeonbridge.io/data/comparativo/codificacoes#AutoresAlanoca2025")
    codings = defaultdict(dict)
    for c in g.subjects(RDF.type, H.CriterionCoding):
        subj = g.value(c, H.codingSubject)
        jur = next((j for j, s in SUBJECT.items() if s == subj), None)
        if jur:
            codings[g.value(c, H.codingCriterion)][(jur, "autores" if g.value(c, H.codingCoder) == authors else "sessao")] = c
    crits = sorted(codings, key=lambda k: (str(g.value(k, SKOS.notation)).startswith("E"), int(str(g.value(k, SKOS.notation))[1:])))
    cor = {"Brasil": "var(--br)", "UE": "var(--eu)"}
    code = {"Brasil": "br", "UE": "eu"}
    cards, n_igual, n_concorda, n_autores, n_div = [], 0, 0, 0, 0
    for k in crits:
        info = {}
        for jur in ("Brasil", "UE"):
            c, a = codings[k].get((jur, "sessao")), codings[k].get((jur, "autores"))
            if c is None:
                info[jur] = None
                continue
            v = int(float(g.value(c, H.codingScaleValue)))
            arts = ", ".join(link(g, d, str(g.value(d, SKOS.notation) or "")) for d in sorted(g.objects(c, H.codingJustifiedBy), key=lambda d: int(str(g.value(d, SKOS.notation) or 0))))
            av = int(float(g.value(a, H.codingScaleValue))) if a is not None else None
            reviewed = any((cand, H.hasReviewDecision, None) in g for cand in g.subjects(DCTERMS.subject, c))
            info[jur] = dict(v=v, label=str(g.value(c, H.codingValueLabel)), arts=arts, av=av, reviewed=reviewed)
        both = info["Brasil"] and info["UE"]
        igual = bool(both and info["Brasil"]["v"] == info["UE"]["v"])
        dive = any(i and i["av"] is not None and i["av"] != i["v"] for i in info.values())
        n_igual += igual
        for i in info.values():
            if i and i["av"] is not None:
                n_autores += 1
                n_concorda += i["av"] == i["v"]
        n_div += dive
        notation = html.escape(str(g.value(k, SKOS.notation)))
        title = html.escape(str(g.value(k, SKOS.altLabel) or label(g, k)))
        marks, dets = [], []
        # axis: ticks, bridge, markers
        ticks = "".join(f"<span class='tk' style='left:{_pos(t):.1f}%'>{t}</span>" for t in range(4))
        if both:
            lo, hi = sorted((info["Brasil"]["v"], info["UE"]["v"]))
            a, b = _pos(lo), _pos(hi)
            origem = "left" if info["Brasil"]["v"] <= info["UE"]["v"] else "right"
            if not igual:
                marks.append(f"<span class='cabo {'' if origem == 'left' else 'volta'}' style='left:{a:.1f}%;width:{b - a:.1f}%;--o:{origem}'><i></i></span>")
        for jur in ("Brasil", "UE"):
            i = info[jur]
            if not i:
                dets.append(f"<div class='det'>—</div>")
                continue
            off = (-17 if jur == "Brasil" else 17) if igual else 0
            cls = "ok" if i["av"] == i["v"] else "div"
            marks.append(f"<span class='mk' style='--c:{cor[jur]};left:calc({_pos(i['v']):.1f}% + {off}px)' title='{jur}: {i['v']} {html.escape(i['label'])}'>{flag(code[jur])}</span>")
            if i["av"] is not None:
                marks.append(f"<span class='mk pequeno {cls}' style='left:calc({_pos(i['av']):.1f}% + {off // 2}px)' title='Autores do paper ({jur}): {i['av']}'>{flag(code[jur])}</span>")
            agree = "" if i["av"] is None else (f"<br><span class='{'ok' if i['av'] == i['v'] else 'div'}'>autores: {i['av']}{' (concorda)' if i['av'] == i['v'] else ' (diverge)'}</span>")
            dets.append(f"<div class='det' style='--c:{cor[jur]}'>{flag(code[jur])}<div><span class='v'>{i['v']}</span> {html.escape(i['label'])}<br>"
                        f"<span class='nota'>art. {i['arts']} · {'revisada' if i['reviewed'] else 'candidata'}</span>{agree}</div></div>")
        selo = "<span class='sel'>mesmo valor</span>" if igual else ""
        cards.append(f"<section class='crit {'igual' if igual else ''}' data-igual='{int(igual)}' data-dive='{int(dive)}'>"
                     f"<h3><small>{notation}</small>{title}</h3>"
                     f"<div class='eixo' role='img' aria-label='{notation}: Brasil {info['Brasil']['v'] if info['Brasil'] else 'sem valor'}, UE {info['UE']['v'] if info['UE'] else 'sem valor'}'>"
                     f"<span class='reg'></span>{ticks}{selo}{''.join(marks)}</div><div class='dets'>{''.join(dets)}</div></section>")
    total = len(crits)
    # provisions side by side
    pares = []
    for c in sorted(g.subjects(RDF.type, H.ProvisionCorrespondence), key=str):
        src, dst, t = g.value(c, H.correspondenceFrom), g.value(c, H.correspondenceTo), g.value(c, H.correspondenceHasType)
        transposed = (dst, H.provisionTransposedFrom, src) in g
        tipo = html.escape(label(g, t).replace("Correspondence", "")) + (" · transposição (R26)" if transposed else "")
        pares.append(f"<div class='par'><div class='chip' style='--c:var(--br)'>{flag('br')}<div>{link(g, dst)}</div></div>"
                     f"<div class='lig'><span>{tipo}</span></div><div class='chip' style='--c:var(--eu)'>{flag('eu')}<div>{link(g, src)}</div></div>"
                     f"<div class='por nota'>{html.escape(str(g.value(c, RDFS.comment) or ''))}</div></div>")
    q = lambda name: next(p for p in consultas.QUERIES.glob(name + "_*.rq") if not p.name.startswith("._")).read_text(encoding="utf-8")  # noqa: E731
    pc3 = [f"<li>{link(g, r.requisito)}: {html.escape(str(r.situacao))}" + (f" ({link(g, r.indicador)})" if r.indicador else "") + "</li>" for r in g.query(q("PC3"))]
    pc4 = list(g.query(q("PC4")))
    specs = []
    for s in sorted(g.subjects(RDF.type, H.NationalSpecificity), key=str):
        raios = ""
        for cm in sorted(g.objects(s, H.specificityComparison), key=lambda c: label(g, g.value(c, H.comparisonJurisdiction))):
            nome = label(g, g.value(cm, H.comparisonJurisdiction))
            raios += f"<div class='r'>{flag(FLAG_NAMES.get(nome, ''))}<div><b>{html.escape(nome)}:</b> {html.escape(str(g.value(cm, H.comparisonValue)))}</div></div>"
        specs.append(f"<div class='esp'><header>{flag('br')}<div><b>{link(g, s)}</b><br><span class='nota'>{html.escape(label(g, g.value(s, H.specificityDimension)))} · "
                     f"{html.escape(label(g, g.value(s, H.differenceType)))}</span></div></header><div class='raios'><span class='dot'></span>{raios}</div></div>")
    nav = ("<nav><a href='/'>HRAI-GO</a><a href='/#conhecimento'>Conhecimento</a><a href='/ontology/regulatory/'>Ontologia</a><a href='/ao-vivo/'>Câmara ao vivo</a>"
           "<a href='/comparador/'>Versão em tabela</a></nav>")
    return (f"<!DOCTYPE html><html lang='pt-BR'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'>"
            f"<title>Comparador visual Brasil × UE · HRAI-GO</title><style>{VCSS}</style></head><body><main>{nav}"
            f"<div class='hero'><h1>Comparador Brasil × União Europeia</h1></div>"
            f"<div class='duo'><span class='lado'>{flag('br', 44)}Brasil</span><span class='pont'><i></i></span><span class='lado'>{flag('eu', 44)}UE</span></div>"
            f"<p class='nota'>Brasil: PL 2338, texto aprovado pelo Senado (2024). UE: AI Act (2024). Gerado do grafo (scripts/ontologia/build_comparador.py); cada valor abre o artigo que o justifica. "
            f"Mesmos dados da <a href='/comparador/'>versão em tabela</a>.</p>"
            f"<div class='limites'>" + "".join(f"<div class='lim'><b>{html.escape(a)}</b> {html.escape(b)}</div>" for a, b in LIMITS) + "</div>"
            f"<h2>Critérios da taxonomia (25 + E1)</h2><p class='nota'>Escalas aprovadas (D-02). Ao lado, o valor dos autores do paper convertido para a mesma escala.</p>"
            f"<div class='resumo'><div class='n'><b>{n_igual}</b>de {total} critérios com o mesmo valor</div>"
            f"<div class='n'><b>{n_concorda}</b>de {n_autores} valores concordam com os autores</div></div>"
            f"<div class='filtros' role='group' aria-label='Filtrar critérios'><button type='button' data-f='todos' aria-pressed='true'>Todos ({total})</button>"
            f"<button type='button' data-f='iguais' aria-pressed='false'>Mesmo valor ({n_igual})</button><button type='button' data-f='diferem' aria-pressed='false'>Valores diferentes ({total - n_igual})</button>"
            f"<button type='button' data-f='divergem' aria-pressed='false'>Divergem dos autores ({n_div})</button></div>"
            f"<div class='legenda'><span>{flag('br', 18)}{flag('eu', 18)} círculo grande: valor desta plataforma (0 a 3)</span><span>círculo pequeno: valor dos autores do paper</span>"
            f"<span style='color:var(--ok)'>● concorda</span><span style='color:var(--am)'>● diverge · linha pontilhada: distância entre os dois</span></div>"
            f"{''.join(cards)}"
            f"<h2>Dispositivos lado a lado</h2><div class='sec'>{''.join(pares)}</div>"
            f"<h2>Incorporado sem capacidade</h2><ul class='sem'>{''.join(pc3)}</ul>"
            f"<h2>Exposição sem cobertura</h2><p class='nota'>" + (f"{len(pc4)} exposições" if pc4 else
              "Nenhuma lacuna afirmada: falta declarar o escopo da avaliação de cobertura (premissa P-03); sem escopo, uma ausência não vale.") + "</p>"
            f"<h2>O que é próprio do Brasil</h2>{''.join(specs)}</main><script>{VJS}</script></body></html>\n")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    pages = [(OUT, build()), (OUT_VISUAL, build_visual())]
    if args.check:
        ok = all(o.exists() and o.read_text(encoding="utf-8") == page for o, page in pages)
        print("comparador:", "atualizado" if ok else "DESATUALIZADO: rode python3 scripts/ontologia/build_comparador.py")
        return 0 if ok else 1
    for o, page in pages:
        o.parent.mkdir(parents=True, exist_ok=True)
        o.write_text(page, encoding="utf-8")
        print(f"{o.relative_to(ROOT)} gerado")
    return 0


if __name__ == "__main__":
    sys.exit(main())
