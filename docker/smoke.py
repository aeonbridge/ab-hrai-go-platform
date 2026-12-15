#!/usr/bin/env python3
"""Teste ponta a ponta contra um contêiner no ar. Uso: python3 docker/smoke.py [http://127.0.0.1:8080]
Cria uma sala de teste, confere identidade, gravação, leitura, regras do banco, isolamento entre pessoas e tempo real."""
import json
import sys
import threading
import time
import urllib.error
import urllib.request

BASE = (sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8080").rstrip("/")
SALA = "teste-" + str(int(time.time()))[-6:]


def chamar(metodo, caminho, corpo=None, token=None):
    req = urllib.request.Request(BASE + caminho, method=metodo, data=json.dumps(corpo).encode() if corpo is not None else None,
                                 headers={"User-Agent": "hraigo-smoke/1.0", "Content-Type": "application/json", **({"Authorization": "Bearer " + token} if token else {})})
    try:
        with urllib.request.urlopen(req, timeout=10) as r:
            return r.status, json.loads(r.read() or b"null")
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read() or b"null")


falhas = []
def conferir(nome, ok, detalhe=""):
    print(("ok   " if ok else "FALHA"), nome, detalhe if not ok else "")
    if not ok:
        falhas.append(nome)

linha = lambda k, v, setor="aca": {"sala": SALA, "k": k, "v": v, "setor": setor, "ts": int(time.time() * 1000)}

conferir("saúde", chamar("GET", "/api/saude")[0] == 200)
_, a = chamar("POST", "/api/auth/anon"); _, b = chamar("POST", "/api/auth/anon")
conferir("identidades diferentes", a["pid"] != b["pid"])

eventos = []
def ouvir():
    with urllib.request.urlopen(urllib.request.Request(BASE + "/api/stream?sala=" + SALA, headers={"User-Agent": "hraigo-smoke/1.0"}), timeout=20) as r:
        for bruto in r:
            if bruto.startswith(b"data: "):
                eventos.append(json.loads(bruto[6:]))
                if len(eventos) >= 2:
                    return
threading.Thread(target=ouvir, daemon=True).start(); time.sleep(0.8)

conferir("grava setor", chamar("POST", "/api/respostas", linha("setor", "aca"), a["token"])[0] == 200)
conferir("grava voto q1", chamar("POST", "/api/respostas", linha("q1", "T5"), a["token"])[0] == 200)
conferir("atualiza (upsert) q1", chamar("POST", "/api/respostas", linha("q1", "T2"), a["token"])[0] == 200)
conferir("outra pessoa grava", chamar("POST", "/api/respostas", linha("q3", "participation", "gov"), b["token"])[0] == 200)
st, rows = chamar("GET", "/api/respostas?sala=" + SALA)
q1 = [r for r in rows if r["k"] == "q1"]
conferir("leitura devolve 3 linhas (a:setor,q1 e b:q3)", st == 200 and len(rows) == 3, str(rows))
conferir("upsert manteve uma linha por (sala,pessoa,chave), com o valor novo", len(q1) == 1 and q1[0]["v"] == "T2")
conferir("pid vem do token, não do corpo", all(r["pid"] in (a["pid"], b["pid"]) for r in rows) and {r["pid"] for r in rows} == {a["pid"], b["pid"]})
conferir("sem token: 401", chamar("POST", "/api/respostas", linha("q1", "T1"))[0] == 401)
conferir("token adulterado: 401", chamar("POST", "/api/respostas", linha("q1", "T1"), a["token"][:-3] + "AAA")[0] == 401)
conferir("token de A não escreve como B", {r["pid"] for r in chamar("GET", "/api/respostas?sala=" + SALA)[1] if r["k"] == "q3"} == {b["pid"]})
conferir("sala inválida: 400", chamar("POST", "/api/respostas", {**linha("q1", "T1"), "sala": "x"}, a["token"])[0] == 400)
conferir("q2r1 fora de [-1,1]: 400", chamar("POST", "/api/respostas", linha("q2r1", 3), a["token"])[0] == 400)
conferir("nome vazio: 400", chamar("POST", "/api/respostas", linha("nome", "  "), a["token"])[0] == 400)
conferir("nome null (voltar a anônimo): 200", chamar("POST", "/api/respostas", linha("nome", None), a["token"])[0] == 200)
conferir("corpo enorme: 413", chamar("POST", "/api/respostas", {**linha("q4", "x"), "lixo": "y" * 5000}, a["token"])[0] == 413)
conferir("leitura sem sala: 400", chamar("GET", "/api/respostas")[0] == 400)

time.sleep(1.5)
conferir("tempo real entregou as gravações da sala", len(eventos) >= 2, str(eventos))
conferir("evento traz sala, pid, k, v, ts", bool(eventos) and {"sala", "pid", "k", "v", "ts"} <= set(eventos[0]))
for p in ("/", "/ao-vivo/", "/apresentacao/", "/inventario/", "/vendor/supabase.js", "/config.js", "/evento.js"):
    req = urllib.request.Request(BASE + p, headers={"User-Agent": "hraigo-smoke/1.0"})
    try:
        ok = urllib.request.urlopen(req, timeout=10).status == 200
    except urllib.error.HTTPError:
        ok = False
    conferir("serve " + p, ok)
corpo = urllib.request.urlopen(urllib.request.Request(BASE + "/vendor/supabase.js", headers={"User-Agent": "hraigo-smoke/1.0"})).read().decode()
conferir("/vendor/supabase.js é o cliente do contêiner", "hraigo-db" in corpo or "/api/auth/anon" in corpo)
try:
    urllib.request.urlopen(BASE + "/..%2f..%2fetc/passwd", timeout=5); conferir("path traversal bloqueado", False)
except urllib.error.HTTPError as e:
    conferir("path traversal bloqueado", e.code in (400, 404))
print(f"\nsala de teste: {SALA}  (apague com docker/limpar-sala.sh {SALA})")
sys.exit(1 if falhas else 0)
