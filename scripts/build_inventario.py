#!/usr/bin/env python3
"""Build the artifact inventory page of HRAI-GO: Human-centred Regulatory AI, Governance Observatory.

Reads the repository, copies the downloadable files next to the page and writes ``web/inventario/inventario.js``
(``window.INVENTARIO``). Nothing generated here is committed: the Pages workflow and the VPS deploy run this script.

    python3 scripts/build_inventario.py                              # rooms: only the ones on the site
    python3 scripts/build_inventario.py --sala-pc https://x.trycloudflare.com   # also the room on the presenter's laptop
    python3 scripts/build_inventario.py --sala-vps https://sala.hrai-go.aeonbridge.io

The room URLs can also come from SALA_PC_URL and SALA_VPS_URL. Only https addresses on trycloudflare.com,
aeonbridge.io or aeonbridge.com (or localhost) are accepted, so that the page cannot be pointed anywhere else.
Standard library only; thumbnails need ``pdftoppm`` (poppler) and are skipped without it.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "web/inventario"
REPO = "https://github.com/aeonbridge/ab-hrai-go-platform"
BRANCH = "main"
MAX_COPY = 12_000_000  # bytes; larger files only get a GitHub link (all current PDFs fit, so the drawer viewer opens them)
ROOM_URL = re.compile(
    r"https://(?:[a-z0-9-]+\.)+(?:trycloudflare\.com|aeonbridge\.io|aeonbridge\.com)"
    r"|http://(?:localhost|127\.0\.0\.1)(?::\d{2,5})?"
)

SECTIONS = [
    ("palestra", "Palestra e salas ao vivo",
     "A apresentação de 17/12/2026 (CIn-UFPE, 15 minutos), as salas em que a plateia participa e o material de apoio."),
    ("relatorios", "Relatórios técnicos",
     "Documentos LaTeX na ABNT NBR 10719. Pré-visualize aqui e baixe o PDF ou o código-fonte."),
    ("qn", "Perguntas norteadoras e conselho",
     "As respostas a QN1, QN2 e QN3, a verificação no Polis e a execução completa do conselho sintético (GOV-BR-001)."),
    ("ontologias", "Ontologias e consultas",
     "Núcleo regulatório, instâncias por jurisdição, comparativo, SCSE e conselho instanciado, em Turtle (.ttl) e OWL (.owl)."),
    ("dados", "Cenários, esquemas e dados",
     "Entradas e contratos do simulador: cenários, taxonomia, contexto curado, esquemas JSON e a migração da câmara."),
    ("docs", "Documentação",
     "Nomenclatura, padrão de relatórios, notas do método e documentação do simulador."),
    ("corpus", "Corpus regulatório",
     "Documentos de terceiros que sustentam as instâncias da ontologia. Ficam no repositório; aqui só há o link."),
    ("codigo", "Código e operação",
     "Repositório, simulador, servidor da sala ao vivo, fluxos de publicação e testes."),
]

# (path, title, description, code, version) for the technical reports; sources and PDFs are paired by hand
REPORTS = [
    ("docs/relatorios/visao/hrai-go-visao.pdf", "docs/relatorios/visao/hrai-go-visao.tex", "RT-VIS-03", "15 dez. 2026",
     "Observatório HRAI-GO: descrição metodológica e aplicação",
     "Método, perguntas de competência e aplicação do observatório. Define as três perguntas norteadoras."),
    ("docs/relatorios/ontologia/relatorio.pdf", "docs/relatorios/ontologia/relatorio.tex", "RT-ONT-01", "1.0, 17 nov. 2026",
     "Ontologia regulatória HRAI-GO como fonte de verdade da câmara de governança",
     "Método de raciocínio rastreável, proposta de utilização e resultados de um cenário de mudança."),
    ("docs/especificacoes/ESP-ONT-02/especificacao.pdf", "docs/especificacoes/ESP-ONT-02/especificacao.tex", "ESP-ONT-02",
     "17 nov. 2026", "Uso prático da ontologia HRAI-GO na análise comparada e na deliberação com o Shadow Council",
     "Documentação do trabalho realizado e especificação de ajuste do método."),
    ("artifacts/hrai-go/HRAI-GO_Plataforma_Inteligencia_Regulatoria_Shadow_Council.pdf",
     "docs/hrai-go/HRAI-GO_Plataforma_Inteligencia_Regulatoria_Shadow_Council.tex", "DC-PLAT-01", "0.4",
     "Plataforma aberta de inteligência regulatória e governança de IA",
     "Documento conceitual: ontologias, agentes contínuos, avaliação de conformidade, comparação internacional e Shadow Council."),
    ("artifacts/scse/SCSE_Shadow_Council_Simulation_Spec.pdf", "docs/scse/SCSE_Shadow_Council_Simulation_Spec.tex",
     "ESP-SCSE-01", "1.1", "Shadow Council Simulation Environment",
     "Ambiente deliberativo multiagente para avaliar regulações perante regimes jurídicos específicos."),
    (None, "docs/latex/modelo-relatorio-tecnico.tex", "RT-XXX-00", "modelo",
     "Modelo de relatório técnico (ABNT NBR 10719)",
     "Ponto de partida de todo relatório novo: classe abntex2 e pacote hraigo-abnt."),
]
PACKAGES = [
    ("artifacts/hrai-go/HRAI-GO_Documento_Pedagogico_Completo.zip", "Documento da plataforma, pacote completo",
     "DC-PLAT-01: LaTeX, PDF, estilo e referências."),
    ("artifacts/scse/SCSE_Shadow_Council_Especificacao_Completa.zip", "Especificação do SCSE, pacote completo",
     "ESP-SCSE-01: LaTeX, PDF, esquemas JSON e exemplo de requisição."),
    ("artifacts/scse/SCSE_REENVIO_COMPLETO.zip", "Reenvio do SCSE, pacote completo",
     "Reenvio da especificação, com capa em SVG, esquemas e README."),
    ("artifacts/scse/SCSE_Ontology_TTL_OWL.zip", "Ontologia do SCSE (TTL e OWL)", "Os dois formatos da ontologia do conselho."),
]
TEXTS = [  # (path, section, group, title, description)
    ("docs/relatorios/perguntas-norteadoras/relatorio-QN.md", "qn", "Respostas", "Resposta inicial às perguntas norteadoras",
     "QN1 (especificidades do Brasil), QN2 (o que se considera e não deveria) e QN3 (o que falta considerar)."),
    ("docs/relatorios/perguntas-norteadoras/polis/verificacao-polis.md", "qn", "Polis",
     "Verificação das três perguntas no Polis", "Método e contagens conferidas: 31 perguntas, 27 especulativas."),
    ("docs/relatorios/perguntas-norteadoras/polis/context-brief-polis.pdf", "qn", "Polis", "Context Brief do Polis (PDF)",
     "O contexto gerado no Polis em 12/12/2026: 10 tensões, 13 atores, 17 entidades, 11 sinais e 105 fontes. Sem a seção 07 (pessoas físicas)."),
    ("docs/relatorios/perguntas-norteadoras/polis/revisao-context-brief.md", "qn", "Polis", "Revisão do Context Brief do Polis",
     "O que confere com o repositório, 12 problemas encontrados, o mapa das 10 tensões e o que não foi verificado."),
    ("docs/relatorios/perguntas-norteadoras/polis/polis-perguntas-raw.md", "qn", "Polis", "Perguntas do Polis, texto bruto",
     "As perguntas como o Polis as devolveu."),
    ("docs/relatorios/perguntas-norteadoras/polis/README.md", "qn", "Polis", "Polis: como ler esta pasta", "Guia dos arquivos do Polis."),
    ("docs/relatorios/perguntas-norteadoras/conselho-GOV-BR-001/README.md", "qn", "Conselho GOV-BR-001",
     "Conselho sintético GOV-BR-001: execução completa de 14/12/2026", "Relato da execução, custos, rodadas e limites."),
    ("docs/relatorios/perguntas-norteadoras/conselho-GOV-BR-001/execucao-20261214T174641Z-curador-det/review-sheet.md",
     "qn", "Conselho GOV-BR-001", "Folha de revisão da execução com contexto curado", "Itens para o autor revisar, um a um."),
    ("docs/relatorios/perguntas-norteadoras/conselho-GOV-BR-001/execucao-20261214T174641Z-curador-det/sensitivity-report.json",
     "qn", "Conselho GOV-BR-001", "Relatório de sensibilidade da execução", "Comparação entre execuções do conselho."),
    ("docs/relatorios/perguntas-norteadoras/conselho-GOV-BR-001/execucao-20261214T174641Z-curador-det/merged-packet.json",
     "qn", "Conselho GOV-BR-001", "Pacote consolidado da execução", "Posições, ações e tensões do conselho, em JSON."),
    ("docs/relatorios/perguntas-norteadoras/palestra/roteiro-palestra.md", "palestra", "Material de apoio",
     "Roteiro da palestra", "Slide a slide, com a verificação no Polis, o enquadramento crítico e as perguntas prováveis."),
    ("docs/relatorios/perguntas-norteadoras/palestra/slides-mudancas.md", "palestra", "Material de apoio",
     "Mudanças a fazer no deck do Google Slides", "Lista, slide a slide, do que está desatualizado."),
    ("docs/relatorios/perguntas-norteadoras/palestra/README.md", "palestra", "Material de apoio", "Palestra: como ler esta pasta",
     "Guia dos arquivos da palestra."),
    ("docs/relatorios/perguntas-norteadoras/apresentacao-polis/README.md", "palestra", "Material de apoio",
     "Deck de slides interativo: como funciona", "Funciona sem internet; explica os dados e a sala ao vivo."),
    ("docs/NOMENCLATURA.md", "docs", "Padrões", "Nomenclatura oficial", "Nome, subtítulo e o que nunca escrever."),
    ("docs/PADRAO_RELATORIOS.md", "docs", "Padrões", "Padrão de formatação dos relatórios técnicos", "ABNT NBR 10719 pelo padrão da casa."),
    ("docs/scse/SCSE_README.md", "docs", "Simulador (SCSE)", "SCSE: visão geral", "Artefatos e como usá-los."),
    ("docs/scse/SCSE_RUNTIME.md", "docs", "Simulador (SCSE)", "SCSE Runtime: conselho multi-provedor", "Instalação e execução."),
    ("docs/scse/SCSE_GOVERNANCE_REVIEW.md", "docs", "Simulador (SCSE)", "SCSE v2: o conselho questiona o modelo",
     "Relação com a primeira versão e o desenho da revisão."),
    ("docs/especificacoes/ESP-ONT-02/EXECUCAO_LOOP.md", "docs", "ESP-ONT-02", "Execução do ciclo", "Como o trabalho foi executado."),
    ("docs/especificacoes/ESP-ONT-02/PROGRESSO.md", "docs", "ESP-ONT-02", "Progresso", "Estado dos requisitos."),
    ("docs/especificacoes/ESP-ONT-02/METODO_EXTRACAO.md", "docs", "ESP-ONT-02", "Método de extração", "Como as instâncias foram extraídas."),
    ("docs/especificacoes/ESP-ONT-02/PREMISSAS.md", "docs", "ESP-ONT-02", "Premissas", "O que se assumiu."),
    ("docs/especificacoes/ESP-ONT-02/concordancia-codificacoes.md", "docs", "ESP-ONT-02", "Concordância das codificações",
     "Acordo entre codificações."),
    ("docs/especificacoes/ESP-ONT-02/escalas-E4-proposta.md", "docs", "ESP-ONT-02", "Escalas E4, proposta", "Escalas de avaliação."),
    ("docs/especificacoes/ESP-ONT-02/impacto-inclusao-china.md", "docs", "ESP-ONT-02", "Impacto da inclusão da China",
     "O que mudou ao incluir a China."),
    ("web/README.md", "docs", "Site", "Site do observatório: como funciona e como publicar", "Rotas, câmara ao vivo e publicação."),
    ("ontologies/regulatory/README.md", "docs", "Ontologias", "Núcleo regulatório: README", "Escopo e uso."),
    ("ontologies/scse/README.md", "docs", "Ontologias", "SCSE: README da ontologia", "Versão 1.2.0 e relação com o núcleo."),
    ("ontologies/comparativo/README.md", "docs", "Ontologias", "Comparativo: README", "Escopo e uso."),
    ("ontologies/consultas/README.md", "docs", "Ontologias", "Consultas de competência: README",
     "Uma consulta por pergunta de competência."),
    ("ontologies/scse/curadoria/README.md", "docs", "Ontologias", "Curadoria do contexto: README", "Como o contexto é curado."),
]
ONTOLOGY_NOTES = {  # stem -> (group, title, description, site page)
    "HRAI_GO_Regulatory_General": ("Núcleo regulatório", "Núcleo regulatório",
                                   "Provisões legais, requisitos, exceções, jurisdições e avaliações.", "../ontology/regulatory/"),
    "HRAI_GO_Regulatory_BR_PBIA_2025": ("Instâncias por jurisdição", "Brasil: PBIA 2025", "Plano Brasileiro de Inteligência Artificial.",
                                        "../data/regulatory/br/pbia/"),
    "HRAI_GO_Regulatory_BR_PL2338": ("Instâncias por jurisdição", "Brasil: PL 2338/2023", "Texto do projeto de lei.",
                                     "../data/regulatory/br/pl2338/"),
    "HRAI_GO_Regulatory_BR_Capacidade": ("Instâncias por jurisdição", "Brasil: capacidade", "Capacidades do Estado e da economia.",
                                         "../data/regulatory/br/capacidade/"),
    "HRAI_GO_Regulatory_EU_AIAct": ("Instâncias por jurisdição", "União Europeia: AI Act", "Regulamento (UE) 2024/1689.",
                                    "../data/regulatory/eu/aiact/"),
    "HRAI_GO_Regulatory_CN": ("Instâncias por jurisdição", "China", "Normas chinesas sobre IA.", "../data/regulatory/cn/china/"),
    "HRAI_GO_Regulatory_UK_WhitePaper": ("Instâncias por jurisdição", "Reino Unido: white paper", "Abordagem pró-inovação.",
                                         "../data/regulatory/uk/whitepaper/"),
    "HRAI_GO_Regulatory_US_NIST": ("Instâncias por jurisdição", "Estados Unidos: NIST AI 100-1", "Estrutura de gestão de riscos.",
                                   "../data/regulatory/us/nist/"),
    "GOV-BR-001_sementes": ("Camadas do trabalho", "Sementes do cenário GOV-BR-001", "Pontos de partida do cenário.",
                            "../data/regulatory/br/sementes/"),
    "BR_UE_PL2338_AIAct": ("Camadas do trabalho", "Correspondências PL 2338 × AI Act", "Quais dispositivos correspondem a quais.",
                           "../data/regulatory/correspondencias/br-ue/"),
    "decisoes_autor": ("Camadas do trabalho", "Decisões do autor", "Decisões registradas como instâncias.",
                       "../data/regulatory/decisoes/"),
    "QN_respostas": ("Camadas do trabalho", "Respostas às perguntas norteadoras", "QN1, QN2 e QN3 como instâncias.",
                     "../data/regulatory/respostas/"),
    "camara_GM_para_PBIA": ("Camadas do trabalho", "Alinhamento do modelo da câmara ao PBIA", "Do modelo de governança ao plano.",
                            "../data/governance/br/"),
    "E1_PL2338_texto_camara": ("Camadas do trabalho", "Cenário E1: texto do PL 2338 na Câmara", "Cenário de mudança.",
                               "../data/regulatory/br/cenario-e1/"),
    "A1_analise_comparativa_BR_AIAct": ("Camadas do trabalho", "Afirmações A1: análise comparativa Brasil × AI Act",
                                        "Afirmações com lastro.", "../data/regulatory/claims/a1/"),
    "HRAI_GO_Comparativo": ("Comparativo", "Ontologia do comparativo", "Áreas, definições e escalas da análise comparada.",
                            "../ontology/comparativo/"),
    "BR_UE_codificacoes": ("Comparativo", "Codificações Brasil × UE", "Codificação das áreas por jurisdição.",
                           "../data/comparativo/codificacoes/"),
    "SCSE_Shadow_Council_Ontology": ("SCSE e conselho", "Ontologia do Shadow Council (SCSE 1.2.0)",
                                     "Tensões, conselho, estratos, assentos, rodadas, posições e decisões.", "../ontology/scse/"),
    "GOV-BR-001": ("SCSE e conselho", "Conselho instanciado: GOV-BR-001",
                   "1 cenário, 1 conselho, 8 estratos, 20 assentos, 6 tensões, 6 lacunas e 4 ramos.", "../data/scse/gov-br-001/"),
    "SCSE_Curated_Context": ("SCSE e conselho", "Contexto curado", "Contexto congelado antes da execução.",
                             "../ontology/scse/curadoria/"),
}
CORPUS_NOTES = {
    "OJ_L_202401689_EN_TXT.pdf": "Regulamento (UE) 2024/1689 (AI Act), texto oficial em inglês",
    "NIST.AI.100-1.pdf": "NIST AI 100-1, estrutura de gestão de riscos de IA",
    "PL2338-2023_texto-aprovado-Senado-2024_Camara-20250317.pdf": "PL 2338/2023: texto aprovado no Senado, na Câmara em 17/03/2025",
    "a-pro-innovation-approach-to-ai-regulation-amended-web-ready.pdf": "Reino Unido: A pro-innovation approach to AI regulation",
    "uk_ai_regulation_impact_assessment.pdf": "Reino Unido: avaliação de impacto da regulação de IA",
    "apuestas-estrategicas.pdf": "Apuestas estratégicas para el liderazgo de Brasil en IA (2025-2035)",
    "perspectivas-comparativas.pdf": "Perspectivas envolvidas no AI Act (nota de 11 páginas)",
}
ONTOLOGY_ORDER = ["Núcleo regulatório", "Instâncias por jurisdição", "Camadas do trabalho", "Comparativo", "SCSE e conselho",
                  "Consultas SPARQL de competência"]
JURISDICTION = {"br": "Brasil", "eu": "União Europeia", "ch": "China", "uk": "Reino Unido", "us": "Estados Unidos"}
OTHER_DATA = [  # (path, group, title, description)
    ("scenarios/governanca-brasil/GOV-BR-001.json", "Cenário GOV-BR-001", "Cenário GOV-BR-001", "O cenário que o conselho deliberou."),
    ("scenarios/governanca-brasil/taxonomy.json", "Cenário GOV-BR-001", "Taxonomia dos estratos", "Os 8 estratos."),
    ("scenarios/governanca-brasil/context/2026-11-14.json", "Cenário GOV-BR-001", "Contexto Polis de 14/11/2026",
     "Contexto capturado do Polis."),
    ("scenarios/governanca-brasil/model/brasil-governanca-v0.json", "Cenário GOV-BR-001", "Modelo brasileiro de governança v0",
     "O modelo que o conselho revisa."),
    ("scenarios/brasil-ficticio/world.json", "Brasil fictício", "Mundo do Brasil fictício", "Cenário de partida do simulador."),
    ("config/scse/models.toml", "Configuração", "Modelos do conselho", "Quais modelos ocupam os assentos."),
    ("supabase/migrations/20261117000000_respostas_demo.sql", "Câmara ao vivo (site)", "Migração da tabela de respostas",
     "Tabela, políticas RLS e Realtime da câmara no site."),
    ("schemas/mural.sql", "Câmara ao vivo (site)", "Esquema do mural", "Tabela do mural."),
]
CODE = [  # (title, description, repo path or url, kind)
    ("Repositório no GitHub", "Código, documentos e histórico. Público.", REPO, "url"),
    ("Servidor da sala ao vivo", "Só biblioteca padrão do Python. Serve o deck e recebe os votos da plateia.",
     "scripts/ao_vivo/servidor.py", "blob"),
    ("Simulador do conselho (SCSE)", "Execução multi-provedor, curadoria, deliberação e relatório.", "src/scse", "tree"),
    ("Gerador do deck do conselho", "Gera council.js a partir da ontologia instanciada e das chamadas HTTP.",
     "scripts/build_apresentacao_conselho.py", "blob"),
    ("Fluxo: publicar o site (GitHub Pages)", "Publica a pasta web/ e este inventário.", ".github/workflows/pages.yml", "blob"),
    ("Fluxo: compilar PDFs e pacotes", "Compila os relatórios e os pacotes .zip.", ".github/workflows/build-artifacts.yml", "blob"),
    ("Testes", "Nomenclatura, padrão de relatórios, sala ao vivo, ontologias e conselho.", "tests", "tree"),
]


def run(*cmd: str) -> str:
    try:
        return subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, check=True).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return ""


def tracked_on_main() -> set[str] | None:
    """Paths tracked on origin/main; None when git or the remote ref is unavailable."""
    out = run("git", "ls-tree", "-r", "--name-only", "origin/main")
    return set(out.splitlines()) if out else None


def gh(kind: str, path: str) -> str:
    base = {"blob": f"{REPO}/blob/{BRANCH}/", "tree": f"{REPO}/tree/{BRANCH}/", "raw": f"https://raw.githubusercontent.com/aeonbridge/ab-hrai-go-platform/{BRANCH}/"}[kind]
    return base + path.replace(" ", "%20")


class Builder:
    def __init__(self, out: Path, thumbs: bool) -> None:
        self.out = out
        self.main = tracked_on_main()
        self.items: list[dict] = []
        self.thumbs = thumbs and shutil.which("pdftoppm") is not None
        shutil.rmtree(out / "arquivos", ignore_errors=True)
        shutil.rmtree(out / "miniaturas", ignore_errors=True)

    def file(self, path: str, label: str) -> dict:
        """Describe one repository file; copy it next to the page when it is small enough."""
        src = ROOT / path
        if not src.is_file():
            raise SystemExit(f"Falta no repositório: {path}")
        size = src.stat().st_size
        suffix = src.suffix.lower().lstrip(".")
        f = {"rotulo": label, "tipo": suffix, "bytes": size, "github": gh("blob", path)}
        if size <= MAX_COPY:
            dst = self.out / "arquivos" / path
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)
            f["href"] = "arquivos/" + path.replace(" ", "%20")
        else:
            f["href"] = gh("raw", path)
            f["externo"] = True
        if self.main is not None and path not in self.main:
            f["fora_da_main"] = True
        return f

    def thumb(self, item_id: str, pdf: str) -> str | None:
        if not self.thumbs:
            return None
        dst = self.out / "miniaturas"
        dst.mkdir(parents=True, exist_ok=True)
        stem = dst / item_id
        subprocess.run(["pdftoppm", "-jpeg", "-jpegopt", "quality=72", "-f", "1", "-l", "1", "-singlefile", "-scale-to-x", "520",
                        "-scale-to-y", "-1", str(ROOT / pdf), str(stem)], check=False, capture_output=True)
        return f"miniaturas/{item_id}.jpg" if stem.with_suffix(".jpg").exists() else None

    def add(self, secao: str, grupo: str, titulo: str, descricao: str, arquivos=(), links=(), codigo: str = "", versao: str = "",
            miniatura: str | None = None, tipo: str = "doc") -> None:
        self.items.append({"id": f"i{len(self.items) + 1}", "secao": secao, "grupo": grupo, "tipo": tipo, "titulo": titulo,
                           "descricao": descricao, "codigo": codigo, "versao": versao, "arquivos": list(arquivos),
                           "links": list(links), "miniatura": miniatura})


def room_url(value: str | None) -> str | None:
    value = (value or "").strip().rstrip("/")
    return value if value and ROOM_URL.fullmatch(value) else None


def build(sala_pc: str | None, sala_vps: str | None, thumbs: bool = True, out: Path = OUT) -> dict:
    b = Builder(out, thumbs)

    # --- palestra: pages and rooms that exist on the site ---
    site = [
        ("Apresentação em 24 cenas (3D)", "Storytelling do conceito à iteração contínua; a câmara se monta camada por camada.",
         "../apresentacao/", "Apresentações"),
        ("Câmara ao vivo: sala ai-ethic-br", "Telão 3D da sala anterior, no site (Supabase).", "../ao-vivo/?sala=ai-ethic-br", "Salas no site"),
        ("Câmara ao vivo: sala cin-1712", "Sala da palestra de 17/12, no site (Supabase).", "../ao-vivo/?sala=cin-1712", "Salas no site"),
        ("Participar: sala cin-1712", "O que a plateia abre no celular, na sala do site.", "../?sala=cin-1712#participar", "Salas no site"),
        ("Participar: sala ai-ethic-br", "O que a plateia abre no celular, na sala anterior.", "../?sala=ai-ethic-br#participar", "Salas no site"),
        ("Como usar a plataforma (landing)", "O que a plateia faz no celular, o que o telão mostra e como entrar, com demonstração dos cinco passos.", "../plataforma/", "Ferramentas"),
        ("Tour 3D do Shadow Council", "Percurso guiado, com alternativa sem WebGL.", "../camara/", "Ferramentas"),
        ("Comparador de modelos", "Compara as jurisdições por área.", "../comparador/", "Ferramentas"),
        ("Observatório (página inicial do site)", "Participar, painel, conhecimento e monitoramento.", "../", "Ferramentas"),
    ]
    for t, d, href, g in site:
        b.add("palestra", g, t, d, links=[{"rotulo": "Abrir", "href": href}], tipo="web")
    rooms = {"pc": room_url(sala_pc), "vps": room_url(sala_vps)}  # drawn by the page, which checks whether they answer
    for path, secao, grupo, titulo, desc in TEXTS:
        if secao == "palestra":
            b.add("palestra", grupo, titulo, desc, arquivos=[b.file(path, "Markdown")], tipo="texto")

    # --- relatórios ---
    for pdf, tex, code, version, title, desc in REPORTS:
        # the template's PDF is git-ignored (docs/latex/*.pdf), so it only ships its source
        files = ([b.file(pdf, "PDF")] if pdf else []) + [b.file(tex, "LaTeX")]
        b.add("relatorios", "Séries HRAI-GO", title, desc, arquivos=files, codigo=code, versao=version,
              miniatura=b.thumb(code.lower(), pdf) if pdf else None, tipo="pdf" if pdf else "texto")
    for path, title, desc in PACKAGES:
        b.add("relatorios", "Pacotes (.zip)", title, desc, arquivos=[b.file(path, "ZIP")], tipo="zip")

    # --- textos: qn, docs ---
    for path, secao, grupo, titulo, desc in TEXTS:
        if secao in ("qn", "docs"):
            b.add(secao, grupo, titulo, desc, arquivos=[b.file(path, path.rsplit(".", 1)[-1].upper().replace("MD", "Markdown"))], tipo="texto")
    b.add("docs", "Referências", "ethical-ai, proposta (notas de 17/11/2026)", "Duas páginas: o que foi feito até então.",
          arquivos=[b.file("docs/notas/ethical-ai - p 2026-11-17T18-42-50-517Z.pdf", "PDF")], tipo="pdf")
    b.add("docs", "Referências", "Comparing Apples to Oranges: a taxonomy for navigating the global landscape of AI regulation",
          "Alanoca e outros. A taxonomia que orienta o comparativo (24 páginas).",
          arquivos=[b.file("docs/references/3715275.3732059.pdf", "PDF")], tipo="pdf")

    # --- ontologias: one item per stem, formats merged ---
    stems: dict[tuple[str, str], list[Path]] = {}
    for p in sorted((ROOT / "ontologies").rglob("*")):
        if p.suffix in {".ttl", ".owl", ".swrl"} and not p.name.startswith("._"):
            stems.setdefault((p.parent.as_posix(), p.stem), []).append(p)
    for (_, stem), files in stems.items():
        note = ONTOLOGY_NOTES.get(stem)
        if note is None:
            raise SystemExit(f"Ontologia sem descrição em build_inventario.py (ONTOLOGY_NOTES): {stem}")
        group, title, desc, page = note
        arquivos = [b.file(p.relative_to(ROOT).as_posix(), {".ttl": "Turtle (.ttl)", ".owl": "OWL (.owl)", ".swrl": "SWRL"}[p.suffix])
                    for p in sorted(files, key=lambda q: [".ttl", ".owl", ".swrl"].index(q.suffix))]
        if not (ROOT / "web" / page.replace("../", "").rstrip("/") / "index.html").is_file():
            raise SystemExit(f"Página de documentação não existe: web/{page}")
        b.add("ontologias", group, title, desc, arquivos=arquivos, links=[{"rotulo": "Documentação", "href": page}], tipo="ontologia")
    for p in sorted((ROOT / "ontologies/consultas").glob("*.rq")):
        b.add("ontologias", "Consultas SPARQL de competência", p.stem.replace("_", " "), "Pergunta de competência (ver README das consultas).",
              arquivos=[b.file(p.relative_to(ROOT).as_posix(), "SPARQL (.rq)")], tipo="consulta")
    for p in sorted((ROOT / "ontologies/comparativo").glob("*.json")):
        b.add("ontologias", "Comparativo", p.stem, "Dados do comparativo, em JSON.", arquivos=[b.file(p.relative_to(ROOT).as_posix(), "JSON")], tipo="texto")

    # --- dados ---
    for path, group, title, desc in OTHER_DATA:
        b.add("dados", group, title, desc, arquivos=[b.file(path, path.rsplit(".", 1)[-1].upper())], tipo="texto")
    for p in sorted((ROOT / "schemas/scse").glob("*")):
        if p.is_file() and not p.name.startswith("._"):
            b.add("dados", "Esquemas do SCSE", p.name, "Contrato de dados do simulador.", arquivos=[b.file(p.relative_to(ROOT).as_posix(), p.suffix.lstrip(".").upper())], tipo="texto")

    # --- corpus: PDFs are copied next to the page (so the viewers can open them), with the GitHub link kept ---
    self_file = lambda rel: b.file(rel, "PDF")
    for p in sorted((ROOT / "docs/ai-regulations").rglob("*.pdf")):
        if p.name.startswith("._"):
            continue
        rel = p.relative_to(ROOT).as_posix()
        folder = p.parent.name
        group = JURISDICTION.get(folder, "Análises sobre o corpus")
        title = CORPUS_NOTES.get(p.name, p.stem.replace("_", " "))
        b.add("corpus", group, title, f"{p.name} · {p.stat().st_size // 1024} KB" + ("" if p.name in CORPUS_NOTES else " · título pelo nome do arquivo"),
              arquivos=[self_file(rel)], tipo="pdf")

    # --- código ---
    for title, desc, target, kind in CODE:
        href = target if kind == "url" else gh(kind, target)
        b.add("codigo", "Repositório e operação", title, desc, links=[{"rotulo": "Abrir no GitHub", "href": href}], tipo="codigo")

    b.items.sort(key=lambda i: (0, ONTOLOGY_ORDER.index(i["grupo"])) if i["secao"] == "ontologias" else (0, 0))  # stable: other sections keep their order

    counts = {sid: sum(1 for i in b.items if i["secao"] == sid) for sid, _, _ in SECTIONS}
    return {
        "gerado_em": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "commit": run("git", "rev-parse", "--short", "HEAD") or os.environ.get("BUILD_COMMIT", ""),
        "ramo": run("git", "branch", "--show-current") or os.environ.get("BUILD_BRANCH", ""),
        "repo": REPO,
        "salas": rooms,
        "secoes": [{"id": s, "titulo": t, "texto": x, "n": counts[s]} for s, t, x in SECTIONS],
        "itens": b.items,
    }


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--sala-pc", default=os.environ.get("SALA_PC_URL"), help="endereço público da sala no notebook (túnel)")
    ap.add_argument("--sala-vps", default=os.environ.get("SALA_VPS_URL"), help="endereço fixo da sala na VPS")
    ap.add_argument("--sem-miniaturas", action="store_true")
    args = ap.parse_args()
    for flag, value in (("--sala-pc", args.sala_pc), ("--sala-vps", args.sala_vps)):
        if value and not room_url(value):
            print(f"Ignorado {flag}: só https em trycloudflare.com, aeonbridge.io ou aeonbridge.com (ou localhost).")
    data = build(args.sala_pc, args.sala_vps, thumbs=not args.sem_miniaturas)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "inventario.js").write_text("window.INVENTARIO = " + json.dumps(data, ensure_ascii=False, indent=1) + ";\n", encoding="utf-8")
    print(f"{len(data['itens'])} itens em {len(SECTIONS)} seções -> {OUT.relative_to(ROOT)}/inventario.js")
    for s in data["secoes"]:
        print(f"  {s['titulo']}: {s['n']}")


if __name__ == "__main__":
    main()
