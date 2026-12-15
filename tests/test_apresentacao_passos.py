"""Apresentação: um slide de detalhe por passo, logo depois da cena 1 (web/apresentacao/index.html)."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HTML = (ROOT / "web/apresentacao/index.html").read_text()


def test_one_detail_slide_per_step_in_order():
    bloco = HTML[HTML.index("const CENAS_PASSOS = ["):HTML.index("/* ================= cenas ================= */")]
    indices = [int(i) for i in re.findall(r"passoCena\((\d),", bloco)]
    assert indices == list(range(10))                                  # dez passos, na ordem em que foram feitos
    assert HTML.count("...CENAS_PASSOS,") == 1
    assert HTML.index("...CENAS_PASSOS,") > HTML.index('acao: "fluxo" },')   # entram depois da cena 1


def test_scene_indexes_follow_the_insertion():
    assert "soCena: 17" in HTML                                         # tensões: era a cena de índice 7, agora 7 + 10
    assert "Ver o slide deste passo" in HTML and "data-passo" in HTML


def test_docs_state_the_new_scene_count():
    assert "24 cenas" in (ROOT / "web/README.md").read_text()
    assert "24 cenas" in (ROOT / "scripts/build_inventario.py").read_text()


def test_polis_step_comes_before_the_council_and_has_real_questions():
    assert HTML.index("Gerar o contexto no Polis") < HTML.index("Convocar o conselho")      # na ordem em que foi feito
    polis = (ROOT / "docs/relatorios/perguntas-norteadoras/polis/polis-perguntas-raw.md").read_text()
    assert "Ativo real: infraestrutura ou capacidade de supervisão?" in HTML and "Ativo real: infraestrutura ou capacidade de supervisão?" in polis
    assert "SIA sem ANPD no centro de comando?" in HTML and "SIA sem ANPD no centro de comando?" in polis
    verif = (ROOT / "docs/relatorios/perguntas-norteadoras/polis/verificacao-polis.md").read_text()
    assert "10 tensões, 13 atores, 105 fontes em 43 domínios" in verif and "31 perguntas, 27 especulativas" in verif


def test_ontology_example_matches_the_instance_files():
    ttl = (ROOT / "ontologies/regulatory/instances/br/HRAI_GO_Regulatory_BR_PL2338.ttl").read_text()
    assert "82e264056ab6" in ttl and "82e264056ab6" in HTML                                 # hash do instantâneo da fonte
    assert "Art. 45 · O Poder Executivo é autorizado a estabelecer o Sistema Nacional de Regulação e Governança" in ttl
    geral = (ROOT / "ontologies/regulatory/HRAI_GO_Regulatory_General.ttl").read_text()
    for termo in ("LegislativeProposal", "LegalInstrumentVersion", "LegalProvision", "SourceSnapshot",
                  "hasVersion", "versionContainsProvision", "publishedAtSource"):
        assert f"hrai:{termo}" in geral and f"hrai:{termo}" in HTML


def test_ontology_counts_follow_the_current_release():
    assert "80 classes" in HTML and "29 regras" in HTML and "66 classes" not in HTML       # v1.2.0, conferido com rdflib


def test_polis_brief_download_is_linked_and_registered():
    pdf = "docs/relatorios/perguntas-norteadoras/polis/context-brief-polis.pdf"
    assert (ROOT / pdf).is_file() and (ROOT / pdf).stat().st_size <= 2_000_000        # abaixo do limite de cópia do inventário
    assert f"../inventario/arquivos/{pdf}" in HTML                                    # link do slide do Polis
    assert pdf in (ROOT / "scripts/build_inventario.py").read_text()                  # entra no inventário (cópia em inventario/arquivos)
    assert (ROOT / "docs/relatorios/perguntas-norteadoras/polis/revisao-context-brief.md").is_file()
    assert "https://go.aeonbridge.io/regulation-ai-br" in HTML                        # contexto no Polis


def test_sources_scene_has_a_3d_layer_with_the_corpus_counts():
    assert 'cam: "fontes", camadas: ["base", "fontes"]' in HTML and 'grupo("fontes")' in HTML
    assert sum(int(n) for n in re.findall(r'\["[^"]+", (\d), 0x[0-9A-F]+\]', HTML[HTML.index("const CORPUS"):HTML.index("const COR =")])) == 16


def test_inventory_references_open_in_a_side_drawer():
    """Reference items open a drawer (PDF viewer + download, or details + download) instead of leaving the deck."""
    html = (ROOT / "web/apresentacao/index.html").read_text(encoding="utf-8")
    assert 'id="gaveta"' in html and "function abrirGaveta" in html and "function fecharGaveta" in html
    assert "<iframe" in html and "Baixar" in html  # PDF viewer and download
    assert 'class="abre"' in html
    assert 'target="_blank" rel="noopener">${esc(it.titulo)}' not in html  # the card items no longer leave the page
    assert "if (gavetaAberta())" in html  # arrow keys do not change scene while the drawer is open


def test_three_guiding_questions_have_a_3d_layer():
    """Step 1 (the three guiding questions) has its own 3D layer: a balance: QN1 pillar anchored on Brazil, QN2 solid blocks, QN3 ghost blocks."""
    html = (ROOT / "web/apresentacao/index.html").read_text(encoding="utf-8")
    assert 'grupo("perguntas")' in html and 'cam: "perguntas", camadas: ["base", "perguntas"]' in html
    for rotulo in ("QN1 · o que é próprio do Brasil", "QN2 · considerado e não deveria", "QN3 · não considerado e deveria"):
        assert rotulo in html


def test_taxonomy_paper_is_referenced_by_the_vocabulary_and_model_steps():
    """The paper the taxonomy comes from (Alanoca et al.) must show in the references of steps 3 and 4."""
    html = (ROOT / "web/apresentacao/index.html").read_text(encoding="utf-8")
    assert html.count("/^Comparing Apples to Oranges/.test(it.titulo)") == 2
