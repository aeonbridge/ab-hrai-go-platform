"""Inventory page (web/inventario): every catalogued file exists, links resolve, rooms are allow-listed, nothing secret ships."""
import importlib.util
import json
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
KEY_PREFIX = "sk-or-" + "v1"  # split so that a repository-wide search for the prefix finds only real keys
spec = importlib.util.spec_from_file_location("inventario", ROOT / "scripts/build_inventario.py")
inv = importlib.util.module_from_spec(spec)
spec.loader.exec_module(inv)


@pytest.fixture(scope="module")
def data(tmp_path_factory):
    out = tmp_path_factory.mktemp("inventario")
    result = inv.build("https://abc-def.trycloudflare.com", "https://sala.hrai-go.aeonbridge.io", thumbs=False, out=out)
    result["_out"] = out
    return result


def test_every_section_has_items_and_every_item_belongs_to_one(data):
    ids = {s["id"] for s in data["secoes"]}
    assert all(s["n"] > 0 for s in data["secoes"])
    assert {i["secao"] for i in data["itens"]} == ids
    assert len({i["id"] for i in data["itens"]}) == len(data["itens"])


def test_items_are_described(data):
    for i in data["itens"]:
        assert i["titulo"].strip() and i["descricao"].strip(), i["id"]
        assert i["arquivos"] or i["links"], i["titulo"]


def test_downloads_are_copied_next_to_the_page(data):
    for i in data["itens"]:
        for a in i["arquivos"]:
            if a.get("externo"):
                assert a["href"].startswith("https://raw.githubusercontent.com/aeonbridge/")
            else:
                assert (data["_out"] / a["href"].replace("%20", " ")).is_file(), a["href"]
            assert a["bytes"] > 0


def test_site_links_point_at_pages_that_exist(data):
    for i in data["itens"]:
        for link in i["links"]:
            href = link["href"]
            if href.startswith("../"):
                path = ROOT / "web" / re.split(r"[?#]", href[3:])[0]
                assert (path / "index.html").is_file() or path == ROOT / "web", href


def test_reports_have_pdf_and_source(data):
    reports = {i["codigo"]: i for i in data["itens"] if i["secao"] == "relatorios" and i["codigo"]}
    for code in ("RT-VIS-03", "RT-ONT-01", "ESP-ONT-02", "DC-PLAT-01", "ESP-SCSE-01"):
        assert {a["tipo"] for a in reports[code]["arquivos"]} == {"pdf", "tex"}, code


def test_every_ontology_file_is_listed():
    listed = {p.stem for p in (ROOT / "ontologies").rglob("*") if p.suffix in {".ttl", ".owl", ".swrl"} and not p.name.startswith("._")}
    assert listed <= set(inv.ONTOLOGY_NOTES), listed - set(inv.ONTOLOGY_NOTES)


def test_rooms_are_allow_listed():
    assert inv.room_url("https://abc-def.trycloudflare.com/") == "https://abc-def.trycloudflare.com"
    assert inv.room_url("https://sala.hrai-go.aeonbridge.io") and inv.room_url("http://127.0.0.1:8787")
    for bad in ("https://evil.example.com", "http://abc.trycloudflare.com", "https://trycloudflare.com.evil.io",
                "https://abc.trycloudflare.com@evil.io", "javascript:alert(1)", "", None, "https://x.aeonbridge.io/p"):
        assert inv.room_url(bad) is None, bad


def test_nothing_secret_ships(data):
    text = json.dumps({k: v for k, v in data.items() if k != "_out"}, ensure_ascii=False)
    assert not re.search(KEY_PREFIX + r"|#chave=|Bearer\s+\w{8,}", text)
    for f in (data["_out"] / "arquivos").rglob("*"):
        if f.is_file() and f.suffix in {".md", ".json", ".toml", ".ttl", ".owl", ".tex", ".sql", ".rq", ".swrl"}:
            assert KEY_PREFIX not in f.read_text(encoding="utf-8", errors="ignore"), f


def test_page_states_the_official_name():
    html = (ROOT / "web/inventario/index.html").read_text(encoding="utf-8")
    assert "Human-centred Regulatory AI, Governance Observatory" in html
    assert not re.search(r"High[- ]Risk\s+AI", html, re.IGNORECASE)
    assert "https://aeonbridge.com/" in html  # the sponsor is always linked
