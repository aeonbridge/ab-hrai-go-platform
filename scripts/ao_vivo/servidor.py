#!/usr/bin/env python3
"""Live room for the HRAI-GO talk: serves the presentation and collects anonymous audience input.

Standard library only. Nothing depends on Supabase or on the published site.

    python3 scripts/ao_vivo/servidor.py --tunel     # phones join over the internet (cloudflared)
    python3 scripts/ao_vivo/servidor.py --rede      # phones join over the same Wi-Fi
    python3 scripts/ao_vivo/servidor.py             # this computer only (rehearsal)

Every accepted action is appended to runs/ao-vivo/<sala>/eventos.jsonl (git-ignored), so a restart with the
same --sala recovers the state. No name, e-mail or IP address is stored; the participant id is random.
"""
from __future__ import annotations

import argparse
import hmac
import json
import mimetypes
import re
import secrets
import shutil
import socket
import subprocess
import threading
import time
from collections import Counter
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[2]
SITE = ROOT / "docs/relatorios/perguntas-norteadoras/apresentacao-polis"
REACTIONS = ("sustento", "contesto", "fonte")
LENSES = {"omissao": "Falta no modelo (QN3)", "excesso": "Sobra no modelo (QN2)", "vantagem": "Especificidade do Brasil (QN1)"}
STATUSES = ("pendente", "aprovada", "recusada")
MAX_BODY, MAX_TEXT, MAX_PEOPLE, MAX_TEXTS_EACH = 4096, 280, 500, 5
PID = re.compile(r"^[a-f0-9]{32}$")

SPECIFICITIES = [
    ("E1", "Nuvem soberana e supercomputador", "Previstos no PBIA com orçamento público."),
    ("E2", "Modelos de linguagem em português", "Com dados nacionais, previstos no PBIA."),
    ("E3", "Matriz elétrica renovável", "88,2% em 2024. No conselho, dois assentos deixaram de tratá-la, sozinha, como vantagem."),
    ("E4", "Governança com 0,45% do PBIA", "Parcela do plano destinada a regulação e governança."),
    ("E5", "Déficit de 530 mil profissionais de TIC", "Estimativa citada no corpus."),
    ("E6", "Dados do SUS em escala", "Base pública de saúde de alcance nacional."),
    ("E7", "SIA coordenando reguladores existentes", "Previsto no PL 2338/2023, que ainda não é lei."),
    ("E8", "Responsabilidade civil pelo CDC", "Regras do Código de Defesa do Consumidor e do Código Civil."),
]
CANDIDATES = [
    ("K1", "Controle externo e cultura de contestação", "TCU, Ministério Público e Judiciário. Citado em 17 das 77 teses do conselho; fonte por verificar."),
    ("K2", "gov.br e Pix como infraestrutura pública", "Citado em 15 das 77 teses; a base no cenário é um pacote fictício."),
    ("K3", "Desigualdade regional e digital", "Citada em 14 das 77 teses; a base no cenário é um pacote fictício."),
]


def read_js(path: Path) -> dict:
    """Read the single JSON object assigned in data.js / council.js."""
    text = path.read_text(encoding="utf-8")
    return json.JSONDecoder().raw_decode(text[text.index("{"):])[0]


def load_items(site: Path = SITE) -> list[dict]:
    """Everything the audience can react to, taken from the same files the slides use."""
    items = [{"id": i, "g": "especificidades", "t": t, "d": d} for i, t, d in SPECIFICITIES]
    items += [{"id": i, "g": "candidatas", "t": t, "d": d} for i, t, d in CANDIDATES]
    items += [{"id": f"Q{n}", "g": "perguntas", "t": q["t"], "d": q["q"]} for n, q in enumerate(read_js(site / "data.js")["Q"])]
    verdict = {"groundedInSources": "Crítico: fundamentada nas fontes.", "extrapolatesSources": "Crítico: vai além das fontes.",
               "unsupported": "Crítico: sem apoio nas fontes."}
    items += [{"id": p["id"], "g": "propostas", "t": p["t"], "d": f'{p["sup"]} assento(s) de apoio. {verdict.get(p.get("cv"), "")}'.strip()}
              for p in read_js(site / "council.js")["props"]]
    return items


class Rejected(Exception):
    """Input refused; carries the HTTP status and a message the participant can read."""

    def __init__(self, status: int, message: str):
        super().__init__(message)
        self.status, self.message = status, message


class Room:
    """State of one session, rebuilt from an append-only log."""

    def __init__(self, folder: Path, items: list[dict]):
        self.name = folder.name
        self.lock = threading.RLock()
        self.items = items
        self.ids = {i["id"] for i in items}
        self.anchors = {i["id"]: i["t"] for i in items if i["g"] in ("especificidades", "candidatas")}
        self.people: set[str] = set()
        self.votes: dict[tuple[str, str], str] = {}
        self.texts: dict[str, dict] = {}
        self.focus, self.open, self.auto = "capa", True, False
        self.version = 0
        self.last: dict[str, list[float]] = {}
        folder.mkdir(parents=True, exist_ok=True)
        key_file = folder / "chave.txt"
        if not key_file.exists():
            key_file.write_text(secrets.token_urlsafe(18), encoding="utf-8")
            key_file.chmod(0o600)
        self.key = key_file.read_text(encoding="utf-8").strip()
        self.log = folder / "eventos.jsonl"
        if self.log.exists():
            for line in self.log.read_text(encoding="utf-8").splitlines():
                try:
                    self._apply(json.loads(line))
                except (ValueError, KeyError):
                    continue  # a line cut by a crash must not stop the room from reopening

    def _apply(self, e: dict) -> None:
        kind = e["tipo"]
        if kind == "entrada":
            self.people.add(e["pid"])
        elif kind == "voto":
            if e["v"]:
                self.votes[(e["pid"], e["item"])] = e["v"]
            else:
                self.votes.pop((e["pid"], e["item"]), None)
        elif kind == "texto":
            self.texts[e["id"]] = {k: e[k] for k in ("id", "pid", "lente", "item", "texto", "estado")}
        elif kind == "moderacao":
            self.texts[e["id"]]["estado"] = e["estado"]
        elif kind == "controle":
            self.open, self.auto = e["aberta"], e["auto"]
        self.version += 1

    def _record(self, e: dict) -> None:
        e["ts"] = round(time.time(), 3)
        with self.log.open("a", encoding="utf-8") as f:
            f.write(json.dumps(e, ensure_ascii=False) + "\n")
        self._apply(e)

    def _person(self, body: dict) -> str:
        pid = body.get("pid")
        if not isinstance(pid, str) or not PID.match(pid):
            raise Rejected(400, "Identificador inválido. Recarregue a página.")
        now = time.time()
        recent = [t for t in self.last.get(pid, []) if now - t < 10]
        if len(recent) >= 25:
            raise Rejected(429, "Muitas ações seguidas. Espere alguns segundos.")
        if pid not in self.people:
            if len(self.people) >= MAX_PEOPLE:
                raise Rejected(429, "A sala está cheia.")
            self._record({"tipo": "entrada", "pid": pid})
        self.last[pid] = recent + [now]
        return pid

    def join(self, body: dict) -> dict:
        with self.lock:
            self._person(body)
            return {"ok": True}

    def vote(self, body: dict) -> dict:
        with self.lock:
            if not self.open:
                raise Rejected(403, "A participação está pausada.")
            item, v = body.get("item"), body.get("v")
            approved = isinstance(item, str) and self.texts.get(item, {}).get("estado") == "aprovada"
            if not isinstance(item, str) or (item not in self.ids and not approved) or v not in (*REACTIONS, ""):
                raise Rejected(400, "Escolha inválida.")
            pid = self._person(body)
            if self.votes.get((pid, item), "") != v:
                self._record({"tipo": "voto", "pid": pid, "item": item, "v": v})
            return {"ok": True}

    def text(self, body: dict) -> dict:
        with self.lock:
            if not self.open:
                raise Rejected(403, "A participação está pausada.")
            raw = body.get("texto")
            text = " ".join(raw.split()) if isinstance(raw, str) else ""
            if not 3 <= len(text) <= MAX_TEXT:
                raise Rejected(400, f"Escreva de 3 a {MAX_TEXT} caracteres.")
            if body.get("lente") not in LENSES:
                raise Rejected(400, "Escolha se falta, sobra ou é especificidade.")
            # QN2 and QN3 are answered in the light of QN1: every contribution names the specificity it rests on.
            if body.get("item") not in self.anchors:
                raise Rejected(400, "Escolha a especificidade em que sua contribuição se apoia.")
            pid = self._person(body)
            if sum(t["pid"] == pid for t in self.texts.values()) >= MAX_TEXTS_EACH:
                raise Rejected(429, f"Limite de {MAX_TEXTS_EACH} contribuições por pessoa.")
            status = "aprovada" if self.auto else "pendente"
            self._record({"tipo": "texto", "id": f"C{len(self.texts) + 1:03d}", "pid": pid, "lente": body["lente"],
                          "item": body["item"], "texto": text, "estado": status})
            return {"ok": True, "estado": status}

    def control(self, body: dict) -> dict:
        with self.lock:
            if isinstance(body.get("foco"), str) and re.fullmatch(r"[a-z0-9-]{1,40}", body["foco"]):
                if body["foco"] != self.focus:
                    self.focus = body["foco"]
                    self.version += 1
            if "id" in body:
                if body["id"] not in self.texts or body.get("estado") not in STATUSES:
                    raise Rejected(400, "Contribuição ou estado inválido.")
                self._record({"tipo": "moderacao", "id": body["id"], "estado": body["estado"]})
            if isinstance(body.get("aberta"), bool) or isinstance(body.get("auto"), bool):
                self._record({"tipo": "controle", "aberta": bool(body.get("aberta", self.open)), "auto": bool(body.get("auto", self.auto))})
            return {"ok": True}

    def tally(self) -> dict[str, list[int]]:
        out: dict[str, list[int]] = {}
        for (_, item), v in self.votes.items():
            out.setdefault(item, [0, 0, 0])[REACTIONS.index(v)] += 1
        return out

    def state(self, moderator: bool = False) -> dict:
        """Public state: totals and approved texts only. Participant ids never leave the server."""
        with self.lock:
            texts = [{k: t[k] for k in ("id", "lente", "item", "texto", "estado")} for t in self.texts.values()
                     if moderator or t["estado"] == "aprovada"]
            return {"v": self.version, "pessoas": len(self.people), "votantes": len({p for p, _ in self.votes}), "foco": self.focus,
                    "aberta": self.open, "auto": self.auto, "votos": self.tally(), "textos": texts,
                    "pendentes": sum(t["estado"] == "pendente" for t in self.texts.values())}

    def summary(self) -> str:
        with self.lock:
            s, tally = self.state(), self.tally()
            rows = []
            for i in self.items:
                if i["id"] in tally:
                    a, b, c = tally[i["id"]]
                    rows.append(f'| {i["id"]} | {i["t"].replace("|", "/")} | {a} | {b} | {c} |')
            texts = [f'- **{LENSES[t["lente"]]}**, sobre "{self.anchors[t["item"]]}": {t["texto"]}' for t in s["textos"]]
            states = Counter(t["estado"] for t in self.texts.values())
            return "\n".join([
                "# HRAI-GO: Human-centred Regulatory AI, Governance Observatory · resumo da sala ao vivo", "",
                f'{s["pessoas"]} aparelhos entraram; {s["votantes"]} reagiram a pelo menos um item.', "",
                "> Exercício de sala, anônimo. Um aparelho não é uma pessoa verificada, a turma não é amostra da população e "
                "nada aqui é consulta pública nem decisão registrada.", "",
                "| Item | Título | Sustento | Contesto | Falta fonte |", "|---|---|---:|---:|---:|", *(rows or ["| – | sem reações | 0 | 0 | 0 |"]), "",
                "## Contribuições aprovadas", "", *(texts or ["Nenhuma."]), "",
                f'Pendentes: {states["pendente"]}. Recusadas: {states["recusada"]}.', ""])


class Handler(BaseHTTPRequestHandler):
    room: Room
    public_url = ""
    protocol_version = "HTTP/1.1"
    timeout = 30

    def log_message(self, *args) -> None:  # no access log: it would hold addresses
        pass

    def _send(self, status: int, body: bytes, kind: str, cache: str = "no-store", cors: bool = False) -> None:
        self.send_response(status)
        if cors:  # lets the public inventory page read whether the room is up; the answer holds no key or personal data
            self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Content-Type", kind)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", cache)
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Referrer-Policy", "no-referrer")
        self.send_header("X-Frame-Options", "DENY")
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(body)

    def _json(self, obj, status: int = 200, cors: bool = False) -> None:
        self._send(status, json.dumps(obj, ensure_ascii=False).encode(), "application/json; charset=utf-8", cors=cors)

    def _is_presenter(self) -> bool:
        return hmac.compare_digest(self.headers.get("X-Chave", "").encode(), self.room.key.encode())

    def do_GET(self) -> None:
        path = unquote(urlsplit(self.path).path)
        if path == "/api/estado":
            return self._json(self.room.state(), cors=True)
        if path == "/api/itens":
            return self._json({"itens": self.room.items, "lentes": LENSES, "url": self.public_url, "sala": self.room.name})
        if path in ("/api/moderacao", "/api/resumo"):
            if not self._is_presenter():
                return self._json({"erro": "Chave do apresentador inválida."}, 403)
            if path == "/api/resumo":
                return self._send(200, self.room.summary().encode(), "text/markdown; charset=utf-8")
            return self._json(self.room.state(moderator=True))
        path = {"/": "/index.html", "/p": "/ao-vivo/participar.html", "/moderar": "/ao-vivo/moderar.html"}.get(path, path)
        target = (SITE / path.lstrip("/")).resolve() if "\0" not in path else SITE
        if not target.is_relative_to(SITE.resolve()) or not target.is_file() or target.name.startswith("."):
            return self._send(404, "Não encontrado.".encode(), "text/plain; charset=utf-8")
        kind = mimetypes.guess_type(target.name)[0] or "application/octet-stream"
        if kind.startswith("text/") or kind.endswith("javascript"):
            kind += "; charset=utf-8"
        heavy = target.parent.name in ("vendor", "fonts")
        self._send(200, target.read_bytes(), kind, "public, max-age=86400" if heavy else "no-cache")

    do_HEAD = do_GET

    def do_POST(self) -> None:
        try:
            size = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            size = -1
        if not 0 < size <= MAX_BODY:
            self.close_connection = True
            return self._json({"erro": "Pedido inválido."}, 413)
        raw = self.rfile.read(size)
        route = {"/api/entrar": self.room.join, "/api/voto": self.room.vote, "/api/texto": self.room.text,
                 "/api/controle": self.room.control}.get(urlsplit(self.path).path)
        try:
            if route is None:
                raise Rejected(404, "Não encontrado.")
            if route == self.room.control and not self._is_presenter():
                raise Rejected(403, "Chave do apresentador inválida.")
            body = json.loads(raw)
            if not isinstance(body, dict):
                raise Rejected(400, "Pedido inválido.")
            self._json(route(body))
        except Rejected as e:
            self._json({"erro": e.message}, e.status)
        except (ValueError, TypeError):
            self._json({"erro": "Pedido inválido."}, 400)


class Server(ThreadingHTTPServer):
    daemon_threads = True
    request_queue_size = 128


def lan_address() -> str:
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
        try:
            s.connect(("192.0.2.1", 9))  # no packet is sent; it only selects the outgoing interface
            return s.getsockname()[0]
        except OSError:
            return "127.0.0.1"


def open_tunnel(port: int) -> tuple[subprocess.Popen, str]:
    """Start a temporary cloudflared tunnel, ignoring any configuration the user has for other tunnels."""
    exe = shutil.which("cloudflared")
    if not exe:
        raise SystemExit("cloudflared não está instalado. Use --rede, ou instale com: brew install cloudflared")
    proc = subprocess.Popen([exe, "tunnel", "--config", "/dev/null", "--no-autoupdate", "--url", f"http://127.0.0.1:{port}"],
                            stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, text=True)
    found: list[str] = []
    ready = threading.Event()

    def drain() -> None:
        for line in proc.stderr:
            m = re.search(r"https://(?!api\.)[a-z0-9-]+\.trycloudflare\.com", line)
            if m and not found:
                found.append(m.group(0))
            if found and "Registered tunnel connection" in line:
                ready.set()
        ready.set()

    threading.Thread(target=drain, daemon=True).start()
    if not ready.wait(45) or not found or proc.poll() is not None:
        proc.terminate()
        raise SystemExit("O túnel não abriu em 45 s. Verifique a internet ou use --rede.")
    return proc, found[0]


def main() -> None:
    ap = argparse.ArgumentParser(description="Sala ao vivo da apresentação HRAI-GO")
    ap.add_argument("--sala", default="cin-1712", help="nome da sessão; repetir o nome recupera o estado")
    ap.add_argument("--porta", type=int, default=8787)
    how = ap.add_mutually_exclusive_group()
    how.add_argument("--tunel", action="store_true", help="endereço público temporário, via cloudflared")
    how.add_argument("--rede", action="store_true", help="celulares no mesmo Wi-Fi")
    args = ap.parse_args()
    if not re.fullmatch(r"[a-z0-9-]{3,40}", args.sala):
        ap.error("--sala aceita letras minúsculas, números e hífen (3 a 40)")
    Handler.room = Room(ROOT / "runs/ao-vivo" / args.sala, load_items())
    server = Server(("0.0.0.0" if args.rede else "127.0.0.1", args.porta), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    tunnel, base = None, f"http://127.0.0.1:{args.porta}"
    try:
        if args.tunel:
            tunnel, base = open_tunnel(args.porta)
        elif args.rede:
            base = f"http://{lan_address()}:{args.porta}"
        Handler.public_url = base + "/p"
        key = Handler.room.key
        print(f"\nTelão (só neste computador):  http://127.0.0.1:{args.porta}/#chave={key}"
              f"\nModeração (não projete):      {base}/moderar#chave={key}"
              f"\nCelulares (QR code no telão): {base}/p"
              f"\nDados: {Handler.room.log}\n\nCtrl+C encerra.", flush=True)
        while tunnel is None or tunnel.poll() is None:
            time.sleep(1)
        print("O túnel caiu. Os votos estão salvos; rode o mesmo comando e mostre o novo QR code.", flush=True)
    except KeyboardInterrupt:
        pass
    finally:
        if tunnel and tunnel.poll() is None:
            tunnel.terminate()
        server.shutdown()


if __name__ == "__main__":
    main()
