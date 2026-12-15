"""Live room of the talk (scripts/ao_vivo/servidor.py): rules, privacy, recovery and HTTP access."""
import importlib.util
import json
import threading
import urllib.error
import urllib.request
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("ao_vivo", ROOT / "scripts/ao_vivo/servidor.py")
av = importlib.util.module_from_spec(spec)
spec.loader.exec_module(av)
A, B = "a" * 32, "b" * 32


@pytest.fixture
def room(tmp_path):
    return av.Room(tmp_path / "sala", av.load_items())


def test_items_match_the_slides(room):
    groups = [i["g"] for i in room.items]
    assert [groups.count(g) for g in ("especificidades", "candidatas", "perguntas", "propostas")] == [8, 3, 31, 28]
    assert len(room.ids) == len(room.items)


def test_one_vote_per_device_can_change_and_be_removed(room):
    room.vote({"pid": A, "item": "K1", "v": "sustento"})
    room.vote({"pid": A, "item": "K1", "v": "contesto"})
    room.vote({"pid": B, "item": "K1", "v": "fonte"})
    assert room.state()["votos"]["K1"] == [0, 1, 1]
    room.vote({"pid": A, "item": "K1", "v": ""})
    assert room.state()["votos"]["K1"] == [0, 0, 1]


@pytest.mark.parametrize("body", [{"item": "X", "v": "sustento"}, {"item": "K1", "v": "x"}, {"item": ["K1"], "v": "fonte"}, {"item": "K1", "v": []}])
def test_invalid_votes_are_refused(room, body):
    with pytest.raises(av.Rejected):
        room.vote({"pid": A, **body})
    assert not room.people


def test_text_needs_an_anchor_and_waits_for_moderation(room):
    with pytest.raises(av.Rejected):  # QN2/QN3 rest on QN1
        room.text({"pid": A, "lente": "omissao", "item": "", "texto": "Falta consulta"})
    room.text({"pid": A, "lente": "omissao", "item": "K3", "texto": "Falta consulta"})
    assert room.state()["textos"] == [] and room.state()["pendentes"] == 1
    with pytest.raises(av.Rejected):
        room.vote({"pid": B, "item": "C001", "v": "sustento"})
    room.control({"id": "C001", "estado": "aprovada"})
    room.vote({"pid": B, "item": "C001", "v": "sustento"})
    assert room.state()["textos"][0]["texto"] == "Falta consulta"
    assert A not in json.dumps([room.state(True), room.summary()])


def test_limits_and_pause(room):
    for n in range(av.MAX_TEXTS_EACH):
        room.text({"pid": A, "lente": "excesso", "item": "E1", "texto": f"texto {n}"})
    with pytest.raises(av.Rejected):
        room.text({"pid": A, "lente": "excesso", "item": "E1", "texto": "mais um"})
    with pytest.raises(av.Rejected):
        room.text({"pid": B, "lente": "excesso", "item": "E1", "texto": "x" * 281})
    room.control({"aberta": False})
    with pytest.raises(av.Rejected):
        room.vote({"pid": B, "item": "K1", "v": "fonte"})


def test_restart_recovers_even_with_a_cut_line(tmp_path):
    first = av.Room(tmp_path, av.load_items())
    first.vote({"pid": A, "item": "K2", "v": "sustento"})
    with first.log.open("a") as f:
        f.write('{"tipo": "vo')
    again = av.Room(tmp_path, av.load_items())
    assert again.state()["votos"] == {"K2": [1, 0, 0]} and again.key == first.key


def test_http_access(room):
    handler = type("H", (av.Handler,), {"room": room, "public_url": "http://x/p"})
    server = av.Server(("127.0.0.1", 0), handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{server.server_port}"

    def call(path, body=None, key=None):
        req = urllib.request.Request(base + path, data=None if body is None else body if isinstance(body, bytes) else json.dumps(body).encode(),
                                     headers={"X-Chave": key} if key else {})
        try:
            with urllib.request.urlopen(req) as r:
                return r.status, r.read()
        except urllib.error.HTTPError as e:
            return e.code, e.read()

    try:
        assert call("/")[0] == call("/p")[0] == call("/moderar")[0] == call("/api/estado")[0] == 200
        assert call("/api/voto", {"pid": A, "item": "K1", "v": "sustento"})[0] == 200
        assert call("/api/controle", {"aberta": False})[0] == call("/api/moderacao")[0] == call("/api/resumo")[0] == 403
        assert call("/api/controle", {"aberta": True}, room.key)[0] == 200
        assert call("/%2e%2e/relatorio-QN.md")[0] == call("/../../../../.env")[0] == 404
        assert call("/api/voto", b"{")[0] == call("/api/voto", b"[1]")[0] == 400
        # only the public totals may be read from another origin (the inventory page asks whether the room is up)
        with urllib.request.urlopen(base + "/api/estado") as r:
            assert r.headers["Access-Control-Allow-Origin"] == "*"
        with urllib.request.urlopen(base + "/api/itens") as r:
            assert r.headers["Access-Control-Allow-Origin"] is None
        assert call("/api/voto", b"x" * 5000)[0] == 413
        assert room.key.encode() not in call("/api/itens")[1] + call("/api/estado")[1]
    finally:
        server.shutdown()
        server.server_close()
