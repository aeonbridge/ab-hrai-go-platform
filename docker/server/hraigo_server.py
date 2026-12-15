#!/usr/bin/env python3
"""HRAI-GO: servidor do contêiner. Serve o site (web/) e a API que substitui o Supabase.

O site usa três coisas do Supabase: sessão anônima, ler/gravar a tabela `respostas` e o canal de tempo real. Aqui:

    POST /api/auth/anon        cria uma identidade anônima e devolve {pid, token}
    GET  /api/respostas        linhas de uma sala (?sala=...&limit=...)
    POST /api/respostas        grava (upsert) a linha da própria pessoa; o pid vem do token, nunca do corpo
    GET  /api/stream           tempo real por Server-Sent Events (?sala=...), alimentado por LISTEN/NOTIFY do Postgres
    POST /api/controle/abrir   abre um canal de controle remoto da apresentação (o celular do apresentador)
    POST /api/controle/enviar  publica uma mensagem no canal (do telão ou do celular)
    GET  /api/controle/stream  mensagens do canal por Server-Sent Events
    GET  /api/saude            verificação de saúde

O navegador continua usando o mesmo código do site: web/vendor/hraigo-db.js imita o trecho do supabase-js que o site chama.
Configuração por variáveis de ambiente (ver docker/README.md). Bibliotecas: só `psycopg` (com pool).
"""
from __future__ import annotations

import base64
import hashlib
import hmac
import json
import mimetypes
import os
import queue
import re
import secrets
import sys
import threading
import time
import uuid
from collections import defaultdict, deque
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, unquote, urlsplit

WEB = Path(os.environ.get("HRAIGO_WEB", Path(__file__).resolve().parents[2] / "web")).resolve()
DSN = os.environ.get("HRAIGO_DSN", "dbname=hraigo user=app host=/var/run/postgresql")
PORT = int(os.environ.get("HRAIGO_PORT", "8080"))
SALA_PADRAO = os.environ.get("HRAIGO_SALA", "cin-1712")
URL_PUBLICA = os.environ.get("HRAIGO_PUBLIC_URL", "").rstrip("/")
CONFIAR_PROXY = os.environ.get("HRAIGO_TRUST_PROXY", "") == "1"
LIM_TOKENS_IP_MIN = int(os.environ.get("HRAIGO_LIM_TOKENS_IP_MIN", "300"))   # uma sala inteira atrás do mesmo Wi-Fi divide o IP
LIM_ESCRITAS_PID_MIN = int(os.environ.get("HRAIGO_LIM_ESCRITAS_PID_MIN", "90"))
MAX_PESSOAS_SALA = int(os.environ.get("HRAIGO_MAX_PESSOAS_SALA", "1500"))
MAX_STREAMS = int(os.environ.get("HRAIGO_MAX_STREAMS", "1500"))
MAX_CORPO = 4096
CANAL_RE = re.compile(r"^[A-Za-z0-9_-]{16,64}$")
SEGREDO_CONTROLE_RE = re.compile(r"^[A-Za-z0-9_-]{16,64}$")
MAX_CANAIS = int(os.environ.get("HRAIGO_MAX_CANAIS", "40"))
TIPOS_GUARDADOS = ("estado", "lista", "alvos")   # o que um celular novo recebe ao entrar
MAX_MSG_CONTROLE = 3000          # caracteres do JSON de uma mensagem de controle (a lista de cenas cabe)
VALIDADE_CANAL = 12 * 3600       # um canal sem uso por 12 h some
SALA_RE = re.compile(r"^[a-z0-9-]{4,40}$")
SETORES = {"gov", "reg", "leg", "est", "aca", "soc", "pri", "out"}
CHAVE_RE = re.compile(r"^(setor|q1|q2|q2r1|q3|q4|nome|r:[A-Za-z0-9-]{1,64})$")


# ---------------------------------------------------------------- identidade
def carregar_segredo() -> bytes:
    """O segredo assina os tokens. Vem de HRAIGO_SECRET ou fica num arquivo no volume, para sobreviver a reinícios."""
    env = os.environ.get("HRAIGO_SECRET")
    if env:
        return env.encode()
    arq = Path(os.environ.get("HRAIGO_SECRET_FILE", "/var/lib/hraigo/segredo"))
    try:
        return arq.read_bytes().strip()
    except OSError:
        pass
    segredo = secrets.token_hex(32).encode()
    try:
        arq.parent.mkdir(parents=True, exist_ok=True)
        fd = os.open(arq, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        with os.fdopen(fd, "wb") as f:
            f.write(segredo)
    except OSError:
        pass  # sem volume gravável: o segredo vale até reiniciar (as sessões antigas deixam de valer)
    return segredo


def assinar(segredo: bytes, pid: str) -> str:
    mac = hmac.new(segredo, pid.encode(), hashlib.sha256).digest()
    return pid + "." + base64.urlsafe_b64encode(mac).decode().rstrip("=")[:43]


def pid_do_token(segredo: bytes, token: str) -> str | None:
    pid, _, _ = (token or "").partition(".")
    try:
        uuid.UUID(pid)
    except ValueError:
        return None
    return pid if hmac.compare_digest(assinar(segredo, pid), token) else None


# ---------------------------------------------------------------- validação
class Invalido(ValueError):
    pass


def validar_linha(corpo: object) -> dict:
    """Mesmas regras de supabase/migrations/*.sql. O banco repete as checagens de formato; aqui o erro sai claro."""
    if not isinstance(corpo, dict):
        raise Invalido("corpo deve ser um objeto JSON")
    sala, k, v, setor, ts = (corpo.get(x) for x in ("sala", "k", "v", "setor", "ts"))
    if not isinstance(sala, str) or not SALA_RE.match(sala):
        raise Invalido("sala inválida")
    if not isinstance(k, str) or not CHAVE_RE.match(k):
        raise Invalido("chave inválida")
    if setor is not None and setor not in SETORES:
        raise Invalido("setor inválido")
    if isinstance(ts, bool) or not isinstance(ts, int) or not 0 < ts < 10**14:
        raise Invalido("ts deve ser inteiro em milissegundos")
    if len(json.dumps(v, ensure_ascii=False)) > 1200:
        raise Invalido("v maior que 1200 caracteres")
    if k == "nome" and v is not None and not (isinstance(v, str) and 1 <= len(v.strip()) <= 60):
        raise Invalido("nome deve ter de 1 a 60 caracteres ou null")
    if k == "q2r1" and (isinstance(v, bool) or not isinstance(v, (int, float)) or not -1 <= v <= 1):
        raise Invalido("q2r1 deve ser um número entre -1 e 1")
    return {"sala": sala, "k": k, "v": v, "setor": setor, "ts": ts}


class Limite:
    """Janela deslizante de um minuto por chave (IP ou pid)."""

    def __init__(self, maximo: int):
        self.maximo, self.vistos, self.trava = maximo, defaultdict(deque), threading.Lock()

    def ok(self, chave: str, agora: float | None = None) -> bool:
        agora = time.monotonic() if agora is None else agora
        with self.trava:
            fila = self.vistos[chave]
            while fila and fila[0] <= agora - 60:
                fila.popleft()
            if len(fila) >= self.maximo:
                return False
            fila.append(agora)
            if len(self.vistos) > 20000:  # evita crescer sem fim
                for k in [k for k, f in self.vistos.items() if not f or f[-1] <= agora - 60][:5000]:
                    self.vistos.pop(k, None)
            return True


def caminho_estatico(raiz: Path, url_path: str) -> Path | None:
    rel = unquote(url_path).lstrip("/") or "index.html"
    alvo = (raiz / rel).resolve()
    if alvo.is_dir():
        alvo = alvo / "index.html"
    try:
        alvo.relative_to(raiz)
    except ValueError:
        return None
    return alvo if alvo.is_file() else None


# ---------------------------------------------------------------- tempo real
class Difusor:
    """Um ouvinte do Postgres (LISTEN) repassa cada gravação aos navegadores conectados na sala."""

    def __init__(self):
        self.salas: dict[str, set[queue.Queue]] = defaultdict(set)
        self.trava = threading.Lock()
        self.total = 0

    def assinar(self, sala: str) -> queue.Queue | None:
        with self.trava:
            if self.total >= MAX_STREAMS:
                return None
            q: queue.Queue = queue.Queue(maxsize=300)
            self.salas[sala].add(q)
            self.total += 1
            return q

    def cancelar(self, sala: str, q: queue.Queue) -> None:
        with self.trava:
            if q in self.salas.get(sala, ()):
                self.salas[sala].discard(q)
                self.total -= 1

    def publicar(self, sala: str, texto: str) -> None:
        with self.trava:
            filas = list(self.salas.get(sala, ()))
        for q in filas:
            try:
                q.put_nowait(texto)
            except queue.Full:
                pass  # navegador lento: ao reconectar ele relê a sala inteira

    def ouvir(self) -> None:
        import psycopg
        while True:
            try:
                with psycopg.connect(DSN, autocommit=True) as con:
                    con.execute("LISTEN respostas")
                    print("ouvindo o canal respostas", flush=True)
                    for n in con.notifies():
                        try:
                            self.publicar(json.loads(n.payload)["sala"], n.payload)
                        except (ValueError, KeyError):
                            pass
            except Exception as e:  # banco reiniciou ou caiu: tenta de novo
                print("ouvinte caiu:", e, file=sys.stderr, flush=True)
                time.sleep(2)


# ---------------------------------------------------------------- controle remoto da apresentação
class Controle:
    """Canais em memória para o modo apresentador: o telão e o celular trocam mensagens curtas.

    Quem abre o canal escolhe um segredo; o servidor guarda só o hash. Sem o segredo não se lê nem se escreve, e o
    segredo viaja no fragmento (#) do QR code, que o navegador não envia ao servidor. Nada vai ao banco: se o servidor
    reinicia, o telão reabre o canal sozinho.
    """

    def __init__(self):
        self.canais: dict[str, dict] = {}
        self.trava = threading.Lock()

    @staticmethod
    def hash(segredo: str) -> str:
        return hashlib.sha256(segredo.encode()).hexdigest()

    def _limpa(self, agora: float) -> None:
        for c in [c for c, d in self.canais.items() if agora - d["uso"] > VALIDADE_CANAL]:
            del self.canais[c]

    def abrir(self, canal: str, segredo: str) -> bool:
        agora = time.monotonic()
        with self.trava:
            self._limpa(agora)
            d = self.canais.get(canal)
            if d is None:
                if len(self.canais) >= MAX_CANAIS:
                    return False
                d = self.canais[canal] = {"h": self.hash(segredo), "subs": set(), "ultimo": {}, "uso": agora}
            elif not hmac.compare_digest(d["h"], self.hash(segredo)):
                return False
            d["uso"] = agora
            return True

    def _canal(self, canal: str, segredo: str) -> dict | None:
        d = self.canais.get(canal)
        return d if d and hmac.compare_digest(d["h"], self.hash(segredo)) else None

    def assinar(self, canal: str, segredo: str) -> queue.Queue | None:
        with self.trava:
            d = self._canal(canal, segredo)
            if d is None or len(d["subs"]) >= 8:
                return None
            q: queue.Queue = queue.Queue(maxsize=100)
            for texto in d["ultimo"].values():
                q.put_nowait(texto)              # quem chega agora já vê a cena, a lista e os elementos do telão
            d["subs"].add(q)
            d["uso"] = time.monotonic()
            return q

    def cancelar(self, canal: str, q: queue.Queue) -> None:
        with self.trava:
            d = self.canais.get(canal)
            if d:
                d["subs"].discard(q)

    def publicar(self, canal: str, segredo: str, de: str, msg: dict) -> bool:
        texto = json.dumps({"de": de, "msg": msg}, ensure_ascii=False)
        with self.trava:
            d = self._canal(canal, segredo)
            if d is None:
                return False
            d["uso"] = time.monotonic()
            if de == "deck" and msg.get("tipo") in TIPOS_GUARDADOS:
                d["ultimo"][msg["tipo"]] = texto
            filas = list(d["subs"])
        for q in filas:
            try:
                q.put_nowait(texto)
            except queue.Full:
                pass
        return True


def validar_controle(corpo: object) -> tuple[str, str, str, dict]:
    if not isinstance(corpo, dict):
        raise Invalido("corpo deve ser um objeto JSON")
    canal, k, de, msg = (corpo.get(x) for x in ("canal", "k", "de", "msg"))
    if not isinstance(canal, str) or not CANAL_RE.match(canal):
        raise Invalido("canal inválido")
    if not isinstance(k, str) or not SEGREDO_CONTROLE_RE.match(k):
        raise Invalido("segredo inválido")
    if de not in ("deck", "fone"):
        raise Invalido("remetente inválido")
    if not isinstance(msg, dict) or len(json.dumps(msg, ensure_ascii=False)) > MAX_MSG_CONTROLE:
        raise Invalido("mensagem inválida ou grande demais")
    return canal, k, de, msg


# ---------------------------------------------------------------- HTTP
class Servidor(ThreadingHTTPServer):
    daemon_threads = True
    request_queue_size = 256
    allow_reuse_address = True


class H(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"
    segredo: bytes
    pool = None
    difusor: Difusor
    lim_tokens: Limite
    lim_escritas: Limite
    controle: Controle
    lim_controle: Limite

    def log_message(self, fmt, *a):  # sem IP nos registros
        if os.environ.get("HRAIGO_LOG") == "1":
            print(self.command, self.path.split("?")[0], a[1] if len(a) > 1 else "", flush=True)

    # -- util
    def ip(self) -> str:
        if CONFIAR_PROXY:
            f = self.headers.get("CF-Connecting-IP") or (self.headers.get("X-Forwarded-For") or "").split(",")[0].strip()
            if f:
                return f
        return self.client_address[0]

    def enviar(self, status: int, corpo: bytes = b"", tipo: str = "application/json; charset=utf-8", extra: dict | None = None):
        self.send_response(status)
        self.send_header("Content-Type", tipo)
        self.send_header("Content-Length", str(len(corpo)))
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Referrer-Policy", "no-referrer")
        self.send_header("Cache-Control", "no-store" if tipo.startswith("application/json") else "no-cache")
        for k, v in (extra or {}).items():
            self.send_header(k, v)
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(corpo)

    def json(self, status: int, obj) -> None:
        self.enviar(status, json.dumps(obj, ensure_ascii=False).encode())

    def corpo_json(self):
        return json.loads(self.corpo or b"null")

    def pid_logado(self) -> str | None:
        auth = self.headers.get("Authorization", "")
        return pid_do_token(self.segredo, auth[7:]) if auth.startswith("Bearer ") else None

    # -- rotas
    def do_HEAD(self):
        self.do_GET()

    def do_GET(self):
        u = urlsplit(self.path)
        q = parse_qs(u.query)
        try:
            if u.path == "/api/saude":
                with self.pool.connection() as c:
                    c.execute("select 1")
                return self.json(200, {"ok": True})
            if u.path == "/api/respostas":
                return self.ler(q)
            if u.path == "/api/stream":
                return self.fluxo(q)
            if u.path == "/api/controle/stream":
                return self.fluxo_controle(q)
            if u.path == "/config.js":
                return self.enviar(200, ("/* gerado pelo servidor do contêiner */\nwindow.HRAIGO_CONFIG = { supabaseUrl: \"self\", supabaseAnonKey: \"self\" };\n").encode(), "text/javascript; charset=utf-8")
            if u.path == "/evento.js":
                link = f'{URL_PUBLICA}/?sala={SALA_PADRAO}#participar' if URL_PUBLICA else ""
                return self.enviar(200, (f"/* gerado pelo servidor do contêiner */\nwindow.HRAIGO_EVENTO = {{ sala: {json.dumps(SALA_PADRAO)}, linkPublico: {json.dumps(link)} }};\n").encode(), "text/javascript; charset=utf-8")
            if u.path == "/vendor/supabase.js":  # o site pede o supabase-js; aqui ele recebe a versão que fala com /api
                return self.arquivo(WEB / "vendor/hraigo-db.js")
            if u.path.startswith("/api/"):
                return self.json(404, {"erro": "rota inexistente"})
            if u.path in ("/", "/index.html") and "sala" in q and (WEB / "app.html").is_file():
                return self.arquivo(WEB / "app.html")  # link do QR (/?sala=...#participar): o app do participante
            alvo = caminho_estatico(WEB, u.path)
            if alvo is None:
                return self.enviar(404, "Não encontrado".encode(), "text/plain; charset=utf-8")
            self.arquivo(alvo)
        except (BrokenPipeError, ConnectionResetError):
            pass
        except Exception as e:
            print("erro:", repr(e), file=sys.stderr, flush=True)
            try:
                self.json(500, {"erro": "falha interna"})
            except OSError:
                pass

    def arquivo(self, alvo: Path):
        tipo = mimetypes.guess_type(alvo.name)[0] or "application/octet-stream"
        if tipo.startswith("text/") or tipo in ("application/javascript", "application/json", "image/svg+xml"):
            tipo += "; charset=utf-8"
        self.enviar(200, alvo.read_bytes(), tipo)

    def do_POST(self):
        u = urlsplit(self.path)
        try:
            n = int(self.headers.get("Content-Length") or 0)
            if n > MAX_CORPO:  # o corpo não é lido: fecha a conexão para não misturar com o próximo pedido
                self.close_connection = True
                return self.json(413, {"erro": "corpo grande demais"})
            self.corpo = self.rfile.read(n)  # sempre lido por inteiro, mesmo nas respostas de erro (keep-alive)
            if u.path == "/api/auth/anon":
                if not self.lim_tokens.ok(self.ip()):
                    return self.json(429, {"erro": "muitas sessões novas deste endereço; espere um minuto"})
                pid = str(uuid.uuid4())
                return self.json(200, {"pid": pid, "token": assinar(self.segredo, pid)})
            if u.path == "/api/respostas":
                return self.gravar()
            if u.path in ("/api/controle/abrir", "/api/controle/enviar"):
                if not self.lim_controle.ok(self.ip()):
                    return self.json(429, {"erro": "muitos comandos; espere um instante"})
                canal, k, de, msg = validar_controle({"de": "deck", "msg": {}, **self.corpo_json()}) if u.path.endswith("abrir") else validar_controle(self.corpo_json())
                if u.path.endswith("abrir"):
                    return self.json(200, {"ok": True}) if self.controle.abrir(canal, k) else self.json(403, {"erro": "canal ocupado ou cheio"})
                return self.json(200, {"ok": True}) if self.controle.publicar(canal, k, de, msg) else self.json(403, {"erro": "canal ou segredo inválido"})
            self.json(404, {"erro": "rota inexistente"})
        except Invalido as e:
            self.json(400, {"erro": str(e)})
        except json.JSONDecodeError:
            self.json(400, {"erro": "JSON inválido"})
        except (BrokenPipeError, ConnectionResetError):
            pass
        except Exception as e:
            print("erro:", repr(e), file=sys.stderr, flush=True)
            try:
                self.json(500, {"erro": "falha interna"})
            except OSError:
                pass

    def ler(self, q):
        sala = (q.get("sala") or [""])[0]
        if not SALA_RE.match(sala):
            return self.json(400, {"erro": "sala inválida"})
        try:
            lim = max(1, min(5000, int((q.get("limit") or ["5000"])[0])))
        except ValueError:
            lim = 5000
        with self.pool.connection() as c:
            linhas = c.execute("select pid::text, k, v, setor, ts from respostas where sala = %s order by ts limit %s", (sala, lim)).fetchall()
        self.json(200, [{"pid": p, "k": k, "v": v, "setor": s, "ts": ts} for p, k, v, s, ts in linhas])

    def gravar(self):
        pid = self.pid_logado()
        if not pid:
            return self.json(401, {"erro": "sessão ausente ou inválida"})
        if not self.lim_escritas.ok(pid):
            return self.json(429, {"erro": "muitas gravações; espere um instante"})
        r = validar_linha(self.corpo_json())
        from psycopg import errors
        from psycopg.types.json import Jsonb
        try:
            with self.pool.connection() as c:
                if not c.execute("select 1 from respostas where sala = %s and pid = %s limit 1", (r["sala"], pid)).fetchone():
                    n = c.execute("select count(distinct pid) from respostas where sala = %s", (r["sala"],)).fetchone()[0]
                    if n >= MAX_PESSOAS_SALA:
                        return self.json(403, {"erro": "sala cheia"})
                c.execute(
                    "insert into respostas (sala, pid, k, v, setor, ts) values (%s, %s, %s, %s, %s, %s) "
                    "on conflict (sala, pid, k) do update set v = excluded.v, setor = excluded.setor, ts = excluded.ts",
                    (r["sala"], pid, r["k"], Jsonb(r["v"]), r["setor"], r["ts"]))
        except (errors.CheckViolation, errors.InvalidTextRepresentation, errors.NumericValueOutOfRange) as e:
            return self.json(400, {"erro": "o banco recusou o formato", "detalhe": str(e).splitlines()[0]})
        self.json(200, {"ok": True})

    def fluxo_controle(self, q):
        canal, k = ((q.get(x) or [""])[0] for x in ("canal", "k"))
        if not CANAL_RE.match(canal) or not SEGREDO_CONTROLE_RE.match(k):
            return self.json(400, {"erro": "canal ou segredo inválido"})
        fila = self.controle.assinar(canal, k)
        if fila is None:
            return self.json(403, {"erro": "canal ou segredo inválido"})
        try:
            self.send_response(200)
            for h, v in (("Content-Type", "text/event-stream; charset=utf-8"), ("Cache-Control", "no-store"), ("Connection", "keep-alive"), ("X-Accel-Buffering", "no")):
                self.send_header(h, v)
            self.end_headers()
            self.wfile.write(b"retry: 1500\n: aberto\n\n")
            self.wfile.flush()
            while True:
                try:
                    self.wfile.write(b"data: " + fila.get(timeout=15).encode() + b"\n\n")
                except queue.Empty:
                    self.wfile.write(b": ping\n\n")
                self.wfile.flush()
        except (BrokenPipeError, ConnectionResetError, OSError):
            pass
        finally:
            self.controle.cancelar(canal, fila)
            self.close_connection = True

    def fluxo(self, q):
        sala = (q.get("sala") or [""])[0]
        if not SALA_RE.match(sala):
            return self.json(400, {"erro": "sala inválida"})
        fila = self.difusor.assinar(sala)
        if fila is None:
            return self.json(503, {"erro": "conexões ao vivo esgotadas"})
        try:
            self.send_response(200)
            for k, v in (("Content-Type", "text/event-stream; charset=utf-8"), ("Cache-Control", "no-store"), ("Connection", "keep-alive"), ("X-Accel-Buffering", "no")):
                self.send_header(k, v)
            self.end_headers()
            self.wfile.write(b"retry: 2000\n: aberto\n\n")
            self.wfile.flush()
            while True:
                try:
                    self.wfile.write(b"data: " + fila.get(timeout=15).encode() + b"\n\n")
                except queue.Empty:
                    self.wfile.write(b": ping\n\n")
                self.wfile.flush()
        except (BrokenPipeError, ConnectionResetError, OSError):
            pass
        finally:
            self.difusor.cancelar(sala, fila)
            self.close_connection = True


def main() -> None:
    from psycopg_pool import ConnectionPool
    H.segredo = carregar_segredo()
    H.pool = ConnectionPool(DSN, min_size=2, max_size=12, open=True, kwargs={"autocommit": True})
    H.pool.wait(timeout=30)
    H.difusor = Difusor()
    H.lim_tokens, H.lim_escritas = Limite(LIM_TOKENS_IP_MIN), Limite(LIM_ESCRITAS_PID_MIN)
    H.controle, H.lim_controle = Controle(), Limite(240)
    threading.Thread(target=H.difusor.ouvir, daemon=True).start()
    srv = Servidor(("0.0.0.0", PORT), H)
    print(f"HRAI-GO no ar em :{PORT} · site {WEB} · sala padrão {SALA_PADRAO}", flush=True)
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
