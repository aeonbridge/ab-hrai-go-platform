"""Servidor do contêiner (docker/server/hraigo_server.py): partes que não precisam de banco.
O teste ponta a ponta com Postgres roda contra o contêiner: docker/smoke.py e docker/carga.py."""
import importlib.util
import os
import uuid
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("hraigo_server", ROOT / "docker/server/hraigo_server.py")
srv = importlib.util.module_from_spec(spec)
spec.loader.exec_module(srv)

OK = {"sala": "cin-1712", "k": "q1", "v": "T5", "setor": "aca", "ts": 1765800000000}


def test_token_is_bound_to_the_pid_and_the_secret():
    pid = str(uuid.uuid4())
    tok = srv.assinar(b"segredo", pid)
    assert srv.pid_do_token(b"segredo", tok) == pid
    assert srv.pid_do_token(b"outro", tok) is None                      # outro segredo
    outro = str(uuid.uuid4())
    assert srv.pid_do_token(b"segredo", outro + "." + tok.split(".", 1)[1]) is None   # assinatura de outra pessoa
    assert srv.pid_do_token(b"segredo", "nao-e-uuid.abc") is None
    assert srv.pid_do_token(b"segredo", "") is None


@pytest.mark.parametrize("mudanca", [
    {"sala": "abc"}, {"sala": "Sala-Maiuscula"}, {"sala": "x" * 41}, {"k": "q9"}, {"k": "r:"}, {"k": "r:" + "a" * 65},
    {"setor": "xyz"}, {"ts": "1"}, {"ts": True}, {"ts": 0}, {"v": "x" * 1300},
    {"k": "nome", "v": "   "}, {"k": "nome", "v": "n" * 61}, {"k": "nome", "v": 5},
    {"k": "q2r1", "v": 2}, {"k": "q2r1", "v": "0.1"}, {"k": "q2r1", "v": True},
])
def test_rejects_what_the_database_schema_rejects(mudanca):
    with pytest.raises(srv.Invalido):
        srv.validar_linha({**OK, **mudanca})


@pytest.mark.parametrize("linha", [
    OK, {**OK, "setor": None}, {**OK, "k": "q2", "v": -0.35}, {**OK, "k": "q2r1", "v": 1}, {**OK, "k": "nome", "v": None},
    {**OK, "k": "nome", "v": "Ana"}, {**OK, "k": "r:3f2a-91", "v": "apoio"}, {**OK, "k": "q4", "v": {"mv": "challenge", "tx": "x", "alvo": "T5"}},
])
def test_accepts_the_rows_the_site_sends(linha):
    assert srv.validar_linha(linha)["sala"] == "cin-1712"


def test_body_must_be_an_object():
    with pytest.raises(srv.Invalido):
        srv.validar_linha(["q1"])


def test_rate_limit_is_a_sliding_minute():
    lim = srv.Limite(3)
    assert [lim.ok("a", 0), lim.ok("a", 1), lim.ok("a", 2), lim.ok("a", 3)] == [True, True, True, False]
    assert lim.ok("b", 3)            # outra chave não é afetada
    assert lim.ok("a", 61)           # a janela andou


def test_static_files_cannot_escape_the_site_folder(tmp_path):
    (tmp_path / "web").mkdir()
    (tmp_path / "web/index.html").write_text("ok")
    (tmp_path / "segredo.txt").write_text("não")
    raiz = (tmp_path / "web").resolve()
    assert srv.caminho_estatico(raiz, "/") == raiz / "index.html"
    assert srv.caminho_estatico(raiz, "/../segredo.txt") is None
    assert srv.caminho_estatico(raiz, "/%2e%2e/segredo.txt") is None
    assert srv.caminho_estatico(raiz, "/nao-existe.js") is None


def test_the_secret_comes_from_the_environment_or_a_private_file(tmp_path, monkeypatch):
    monkeypatch.setenv("HRAIGO_SECRET", "abc")
    assert srv.carregar_segredo() == b"abc"
    monkeypatch.delenv("HRAIGO_SECRET")
    monkeypatch.setenv("HRAIGO_SECRET_FILE", str(tmp_path / "s/segredo"))
    primeiro = srv.carregar_segredo()
    assert primeiro == srv.carregar_segredo() and len(primeiro) == 64   # persistiu
    assert oct((tmp_path / "s/segredo").stat().st_mode)[-3:] == "600"


def test_schema_has_the_same_rules_as_the_supabase_migrations():
    sql = (ROOT / "docker/db/schema.sql").read_text()
    for regra in ("check (sala ~ '^[a-z0-9-]{4,40}$')", "octet_length(v::text) <= 1200", "'q2r1'", "respostas_nome_check", "respostas_q2r1_check", "pg_notify('respostas'"):
        assert regra in sql
    codigo = "\n".join(l for l in sql.splitlines() if not l.strip().startswith("--"))   # os comentários explicam o que saiu
    assert "auth.uid" not in codigo and "supabase_realtime" not in codigo and "enable row level security" not in codigo


def test_landing_becomes_the_container_home(tmp_path):
    prep = importlib.util.spec_from_file_location("prepara_site", ROOT / "docker/prepara_site.py")
    m = importlib.util.module_from_spec(prep); prep.loader.exec_module(m)
    web = tmp_path / "web"; (web / "plataforma").mkdir(parents=True)
    (web / "index.html").write_text("OBSERVATORIO")
    (web / "plataforma/index.html").write_text(
        '<a href="../">obs</a><a href="../#conhecimento">k</a><a href="../ao-vivo/">sala</a><script src="../assets/x.js"></script>')
    m.main(web)
    assert (web / "app.html").read_text() == "OBSERVATORIO"
    home = (web / "index.html").read_text()
    assert 'href="app.html"' in home and 'href="app.html#conhecimento"' in home
    assert 'href="ao-vivo/"' in home and 'src="assets/x.js"' in home and "../" not in home
    with pytest.raises(SystemExit):
        m.main(web)        # não aplica duas vezes


def test_real_landing_has_footer_links_and_powered_by():
    html = (ROOT / "web/plataforma/index.html").read_text()
    rodape = html[html.index("<footer>"):html.index("</footer>")]
    for alvo in ("../ao-vivo/", "../apresentacao/", "../inventario/", "assets/aeonbridge-logo.png", "https://aeonbridge.com/"):
        assert alvo in rodape
    assert "Powered by" in rodape
    assert (ROOT / "web/assets/aeonbridge-logo.png").stat().st_size > 1000


def test_last_slide_opens_the_real_council_room():
    deck = (ROOT / "web/apresentacao/index.html").read_text()
    assert '../conselho/#conselho' in deck and 'telao=1")' not in deck.split("#prox")[-1].split("\n")[0]
    assert "docs/relatorios/perguntas-norteadoras/apresentacao-polis /app/web/conselho" in (ROOT / "Dockerfile").read_text()
    assert "web/conselho" in (ROOT / ".github/workflows/pages.yml").read_text()


# ---- controle remoto da apresentação (modo apresentador)
CANAL = "canal-de-teste-0123456789"
SEG = "segredo-de-teste-0123456789"


def test_remote_channel_needs_the_secret_to_read_or_write():
    c = srv.Controle()
    assert c.abrir(CANAL, SEG)
    assert c.abrir(CANAL, SEG)                                   # o telão pode reabrir o seu canal
    assert not c.abrir(CANAL, "outro-segredo-0123456789")        # ninguém toma o canal
    assert c.assinar(CANAL, "outro-segredo-0123456789") is None
    assert not c.publicar(CANAL, "outro-segredo-0123456789", "fone", {"a": "prox"})
    assert c.assinar("canal-que-nao-existe-123", SEG) is None
    assert SEG not in repr(c.canais)                             # só o hash fica guardado


def test_remote_channel_replays_the_last_deck_state_to_a_new_phone():
    c = srv.Controle()
    c.abrir(CANAL, SEG)
    c.publicar(CANAL, SEG, "deck", {"tipo": "estado", "i": 3})
    c.publicar(CANAL, SEG, "fone", {"a": "prox"})                # comando do celular não vira estado
    c.publicar(CANAL, SEG, "deck", {"tipo": "alvos", "v": 1, "alvos": []})
    c.publicar(CANAL, SEG, "deck", {"tipo": "efemero"})            # só estado, lista e alvos são guardados
    q = c.assinar(CANAL, SEG)
    recebido = [q.get_nowait() for _ in range(2)]
    assert '"i": 3' in recebido[0] and '"alvos"' in recebido[1] and q.empty()
    c.publicar(CANAL, SEG, "fone", {"a": "ant"})
    assert '"ant"' in q.get_nowait()


def test_remote_channel_limits_channels_and_listeners(monkeypatch):
    monkeypatch.setattr(srv, "MAX_CANAIS", 2)
    c = srv.Controle()
    assert c.abrir("a" * 16, SEG) and c.abrir("b" * 16, SEG) and not c.abrir("c" * 16, SEG)
    assert all(c.assinar("a" * 16, SEG) for _ in range(8)) and c.assinar("a" * 16, SEG) is None


@pytest.mark.parametrize("mudanca", [
    {"canal": "curto"}, {"canal": "x" * 65}, {"canal": "com espaço 0123456789"}, {"k": "curto"}, {"k": "a/b" + "x" * 20},
    {"de": "plateia"}, {"msg": "texto"}, {"msg": {"x": "y" * 3100}},
])
def test_remote_message_validation(mudanca):
    with pytest.raises(srv.Invalido):
        srv.validar_controle({"canal": CANAL, "k": SEG, "de": "fone", "msg": {"a": "prox"}, **mudanca})


def test_deck_and_phone_pages_speak_the_channel_protocol():
    deck = (ROOT / "web/apresentacao/index.html").read_text(encoding="utf-8")
    fone = (ROOT / "web/apresentacao/controle/index.html").read_text(encoding="utf-8")
    for trecho in ("api/controle/abrir", "api/controle/stream", "api/controle/enviar", 'id="apresentador"', "aprEstado()"):
        assert trecho in deck, trecho
    for trecho in ("api/controle/stream", "api/controle/enviar", "location.hash", 'a: "prox"', 'a: "ant"', 'a: "ir"'):
        assert trecho in fone, trecho
    assert 'url.hash = "c="' in deck and 'searchParams.set("k"' not in deck     # o segredo vai no fragmento do QR, nunca na query


def test_live_chamber_can_be_moved_by_touch():
    html = (ROOT / "web/ao-vivo/index.html").read_text()
    for trecho in ('"pointermove"', "setPointerCapture", "pointercancel", "resetaVista", "stopImmediatePropagation"):
        assert trecho in html
    assert "#gl{touch-action:none}" in html
