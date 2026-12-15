#!/usr/bin/env python3
"""Carga de ensaio contra um contêiner no ar: N pessoas entram e respondem os cinco passos, com L navegadores ouvindo a sala.
Uso: python3 docker/carga.py [url] [pessoas=150] [ouvintes=40]
Mede o tempo de cada gravação e o atraso até o evento chegar ao ouvinte. Só biblioteca padrão; isto não é um teste de produção."""
import json
import statistics
import sys
import threading
import time
import urllib.request

BASE = (sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8080").rstrip("/")
N = int(sys.argv[2]) if len(sys.argv) > 2 else 150
L = int(sys.argv[3]) if len(sys.argv) > 3 else 40
SALA = "carga-" + str(int(time.time()))[-6:]
SETORES = ["gov", "reg", "leg", "est", "aca", "soc", "pri", "out"]
grav, atrasos, erros, recebidos = [], [], [], [0]
trava = threading.Lock()


def post(caminho, corpo=None, token=None):
    req = urllib.request.Request(BASE + caminho, method="POST", data=json.dumps(corpo).encode() if corpo is not None else None,
                                 headers={"Content-Type": "application/json", **({"Authorization": "Bearer " + token} if token else {})})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read() or b"null")


def ouvinte():
    try:
        with urllib.request.urlopen(BASE + "/api/stream?sala=" + SALA, timeout=120) as r:
            for linha in r:
                if linha.startswith(b"data: "):
                    ev = json.loads(linha[6:])
                    with trava:
                        recebidos[0] += 1
                        if isinstance(ev.get("v"), dict) and "t0" in ev["v"]:
                            atrasos.append(time.time() * 1000 - ev["v"]["t0"])
    except Exception:
        pass


def pessoa(i):
    try:
        s = post("/api/auth/anon")
        for k, v in (("setor", SETORES[i % 8]), ("q1", "T%d" % (i % 6 + 1)), ("q2", ((i % 21) - 10) / 10), ("q3", "participation"), ("q4", {"mv": "challenge", "tx": "teste", "alvo": "T5", "t0": 0})):
            t0 = time.time()
            if k == "q4":
                v["t0"] = t0 * 1000
            post("/api/respostas", {"sala": SALA, "k": k, "v": v, "setor": SETORES[i % 8], "ts": int(t0 * 1000)}, s["token"])
            with trava:
                grav.append((time.time() - t0) * 1000)
            time.sleep(0.05)
    except Exception as e:
        with trava:
            erros.append(repr(e)[:80])


for _ in range(L):
    threading.Thread(target=ouvinte, daemon=True).start()
time.sleep(1.5)
t0 = time.time()
ts = [threading.Thread(target=pessoa, args=(i,)) for i in range(N)]
[t.start() for t in ts]; [t.join() for t in ts]
dur = time.time() - t0
time.sleep(3)
q = lambda xs, p: sorted(xs)[min(len(xs) - 1, int(len(xs) * p))] if xs else float("nan")
print(f"sala {SALA}: {N} pessoas, {L} ouvintes, {len(grav)} gravações em {dur:.1f}s ({len(grav)/dur:.0f}/s), {len(erros)} erros")
print(f"gravação: mediana {statistics.median(grav):.0f} ms · p95 {q(grav, .95):.0f} ms · máx {max(grav):.0f} ms")
esperado = len(grav) * L
print(f"tempo real: {recebidos[0]} eventos recebidos de {esperado} esperados ({100*recebidos[0]/max(esperado,1):.1f}%)")
if atrasos:
    print(f"atraso gravação→ouvinte (q4): mediana {statistics.median(atrasos):.0f} ms · p95 {q(atrasos, .95):.0f} ms · máx {max(atrasos):.0f} ms")
if erros:
    print("primeiros erros:", erros[:3])
print(f"apague com: docker/limpar-sala.sh {SALA}")
sys.exit(1 if erros or recebidos[0] < esperado * 0.99 else 0)
