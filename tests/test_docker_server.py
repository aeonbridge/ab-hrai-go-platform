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
