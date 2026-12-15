"""Apresentação: um slide de detalhe por passo, logo depois da cena 1 (web/apresentacao/index.html)."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HTML = (ROOT / "web/apresentacao/index.html").read_text()


def test_one_detail_slide_per_step_in_order():
    bloco = HTML[HTML.index("const CENAS_PASSOS = ["):HTML.index("/* ================= cenas ================= */")]
    indices = [int(i) for i in re.findall(r"passoCena\((\d),", bloco)]
    assert indices == list(range(9))                                   # nove passos, na ordem em que foram feitos
    assert HTML.count("...CENAS_PASSOS,") == 1
    assert HTML.index("...CENAS_PASSOS,") > HTML.index('acao: "fluxo" },')   # entram depois da cena 1


def test_scene_indexes_follow_the_insertion():
    assert "soCena: 16" in HTML                                         # tensões: era a cena de índice 7, agora 7 + 9
    assert "Ver o slide deste passo" in HTML and "data-passo" in HTML


def test_docs_state_the_new_scene_count():
    assert "23 cenas" in (ROOT / "web/README.md").read_text()
    assert "23 cenas" in (ROOT / "scripts/build_inventario.py").read_text()
