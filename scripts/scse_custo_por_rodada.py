#!/usr/bin/env python3
"""Cost and tokens per round and provider of a real council run, read from its OpenRouter HTTP trace.

    python3 scripts/scse_custo_por_rodada.py runs/GOV-BR-001/<run> [<other run> ...]

Each billed response is assigned to the round that was open when it arrived (ledger ``round.started`` events).
Critic calls happen after R7 closes and are listed as ``critico``.
"""
from __future__ import annotations

import base64
import json
import sys
from bisect import bisect_right
from collections import defaultdict
from pathlib import Path


def body(record: dict) -> dict:
    raw = record.get("bodyText")
    if raw is None:
        raw = base64.b64decode(next(v for k, v in record.items() if "ase64" in k and v)).decode("utf-8")
    return json.loads(raw.strip())


def per_round(run: Path) -> dict:
    rep = run / "rep-01"
    marks = []
    for line in (rep / "deliberation-events.jsonl").read_text(encoding="utf-8").splitlines():
        e = json.loads(line)
        if e["type"] == "round.started":
            marks.append((e["timestamp"], e["roundId"]))
        elif e["type"] == "audit.grounding":
            marks.append((e["timestamp"], "critico"))
    marks.sort()
    times = [t for t, _ in marks]
    out: dict = defaultdict(lambda: defaultdict(lambda: [0, 0, 0, 0.0]))
    with (rep / "http/openrouter-http.jsonl").open(encoding="utf-8") as fh:
        for line in fh:
            r = json.loads(line)
            if r.get("event") != "response" or r.get("statusCode") != 200:
                continue
            b = body(r)
            u = b.get("usage") or {}
            cell = out[marks[bisect_right(times, r["recordedAt"]) - 1][1]][b["model"].split("/")[0]]
            for i, v in enumerate((1, u.get("prompt_tokens", 0), u.get("completion_tokens", 0), u.get("cost", 0.0))):
                cell[i] += v
    return out


def main() -> None:
    for path in map(Path, sys.argv[1:]):
        data = per_round(path)
        total = [0, 0, 0, 0.0]
        prov: dict = defaultdict(lambda: [0, 0, 0, 0.0])
        print(f"\n{path.name}\nrodada    cham.   entrada    saída      US$")
        for rnd, cells in data.items():
            row = [sum(c[i] for c in cells.values()) for i in range(4)]
            total = [a + b for a, b in zip(total, row)]
            for p, c in cells.items():
                prov[p] = [a + b for a, b in zip(prov[p], c)]
            print(f"{rnd:8s} {row[0]:5d} {row[1]:9d} {row[2]:8d} {row[3]:8.3f}")
        for name, row in [*sorted(prov.items()), ("TOTAL", total)]:
            print(f"{name:12s} {row[0]:3d} {row[1]:9d} {row[2]:8d} {row[3]:8.3f}")


if __name__ == "__main__":
    main()
