#!/usr/bin/env python3
"""Build ``council.js`` for the HRAI-GO/Polis presentation from one real council run.

    python3 scripts/build_apresentacao_conselho.py runs/GOV-BR-001/<run> --cap 12

Everything comes from the run's own files; nothing is typed by hand. The page keeps working offline because the
result is a plain script (``window.CO``), not a fetch.
"""
from __future__ import annotations

import argparse
import json
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs/relatorios/perguntas-norteadoras/apresentacao-polis/council.js"
ROUNDS = ["R1", "R2", "R3", "R4", "R5", "R6", "R7"]
LENSES = ["omission", "excess", "advantage"]
VERDICTS = {"extrapolatesSources": "extrapola as fontes", "groundedInSources": "fundamentada nas fontes"}
CORE, CRITIC = -1, -2  # positions in the 3D room that are not seats


def clip(text: str | None, limit: int = 118) -> str:
    text = " ".join((text or "").split())
    return text if len(text) <= limit else text[:limit].rsplit(" ", 1)[0] + "…"


def seat_order() -> list[str]:
    """Seat order of data.js, which the 3D room uses as its index."""
    text = (OUT.parent / "data.js").read_text(encoding="utf-8")
    seats = json.JSONDecoder().raw_decode(text[text.index("{", text.index("window.HR")):])[0]["seats"]
    return ["agent:" + s["id"] for s in seats]


def build(run_dir: Path, cap: float | None) -> dict:
    rep = run_dir / "rep-01"
    load = lambda p: json.loads(p.read_text(encoding="utf-8"))  # noqa: E731
    claims = {c["id"]: c for c in load(rep / "claims.json")}
    manifest, summary = load(rep / "run-manifest.json"), load(rep / "run-summary.json")
    stats, score = load(rep / "turn-stats.json"), load(rep / "provider-scorecard.json")
    packet = load(run_dir / "merged-packet.json")
    tensions, matrix = load(rep / "tensions.json"), load(rep / "coverage-matrix.json")
    events = [json.loads(x) for x in (rep / "deliberation-events.jsonl").read_text(encoding="utf-8").splitlines()]
    seats = seat_order()
    if {s["agentId"] for s in manifest["seats"]} != set(seats):
        raise SystemExit("os assentos da execução não são os de data.js; atualize data.js antes")
    idx = {a: i for i, a in enumerate(seats)}
    label = lambda c: clip(c.get("title") or c["text"])  # noqa: E731

    ev, actions, verdicts = [], Counter(), Counter()
    for e in events:
        r = ROUNDS.index(e["roundId"]) if e.get("roundId") in ROUNDS else None
        a, cid, text = idx.get(e.get("agentId"), CORE), e.get("claimId") or "", e["payload"].get("text")
        c, kind = claims.get(cid), e.get("action")
        owner = idx[c["agentId"]] if c else CORE
        lens = LENSES.index(c["lens"]) if c and c.get("lens") in LENSES else -1
        if e["type"] == "agent.failed":
            why = "crédito do OpenRouter (HTTP 402)" if "402" in str(e["payload"].get("detail")) else "erro ou resposta inválida"
            ev.append([r, "f", a, a, -1, f"turno sem resposta: {why}", ""])
        elif e["type"] == "agent.refused":
            ev.append([r, "f", a, a, -1, "turno sem resposta: recusa do modelo", ""])
        elif e["type"] == "critic.review":
            verdict = e["payload"]["verdict"]
            verdicts[verdict] += 1
            generic = " · genérica" if e["payload"].get("genericity") == "generic" else ""
            ev.append([r, "k", CRITIC, owner, -1, f"crítico: {VERDICTS.get(verdict, verdict)}{generic}", cid])
        elif kind and e["type"] in ("action.accepted", "claim.challenged"):
            actions[kind] += 1
            target = claims.get(c.get("targetClaimId")) if c else None
            to = idx[target["agentId"]] if target else CORE
            if kind == "assertClaim" and e["roundId"] == "R6":
                ev.append([r, "b", CORE, a, -1, f"ramo {c['branchId']}: {label(c)}", cid])
            elif kind == "assertClaim":
                # R2 findings land on their lens over the table (-10, -11, -12); R1 expectations land on the core
                ev.append([r, "a", a, -10 - lens if lens >= 0 else CORE, lens, label(c) if r else clip(c["text"]), cid])
            elif kind == "declareUncertainty":
                ev.append([r, "u", a, CORE, -1, clip(c["text"]), cid])
            elif kind == "support":
                ev.append([r, "s", a, owner, -1, f"apoia: {label(c)}", cid])
            elif kind == "challenge":
                ev.append([r, "c", a, to, -1, clip(c["text"]), cid])
            elif kind == "requestEvidence":
                ev.append([r, "e", a, CORE, -1, f"pede evidência: {clip(text)}", cid])
            elif kind == "revise":
                ev.append([r, "r", a, CORE, -1, f"revisa: {label(c)}", cid])
            elif kind == "withdraw":
                ev.append([r, "w", a, CORE, -1, f"retira: {label(c)}", cid])
            elif kind == "proposeAmendment":
                ev.append([r, "p", a, to, lens, f"emenda: {label(c)}", cid])
            elif kind == "submitMinorityOpinion":
                ev.append([r, "m", a, CORE, -1, f"opinião minoritária: {label(c)}", cid])

    ok, bad, seat_fail = defaultdict(int), defaultdict(int), Counter()
    for t in stats:
        (ok if t["schemaValid"] else bad)[t["roundId"]] += 1
        seat_fail[t["agentId"]] += not t["schemaValid"]
    after_r1 = defaultdict(list)
    for c in claims.values():
        if c["roundId"] != "R1":
            after_r1[c["agentId"]].append(c)
    r2 = [c for c in claims.values() if c["roundId"] == "R2" and c["kind"] == "thesis"]
    usage = manifest["usage"]
    cost = lambda prov: round(sum(u["cost_usd"] for k, u in usage.items()  # noqa: E731
                                  if prov is None or k.startswith(prov + ":")), 2)
    pct = lambda v: None if v is None else round(v, 2)  # noqa: E731
    minority = [{"st": m["stratumId"] if "stratumId" in m else claims[m["claimId"]]["stratumId"], "id": m["claimId"],
                 "t": clip(claims[m["claimId"]]["text"], 400), "r": clip(m["rationale"], 400)}
                for m in load(rep / "report.json")["minorityOpinions"] if m.get("claimId") in claims]
    models = {s["agentId"]: s["model"].split("/")[-1] for s in manifest["seats"]}
    branch = Counter(c["branchId"] for c in claims.values() if c.get("branchId"))
    curator = manifest.get("curator") or {}
    contexts = []
    if (rep / "curated-context.jsonl").exists():
        for line in (rep / "curated-context.jsonl").read_text(encoding="utf-8").splitlines():
            x = json.loads(line)
            contexts.append({"r": ROUNDS.index(x["feedsRound"]), "v": x["contextVersion"], "k": len(x["clusters"]),
                             "c": len(x["openChallenges"]),
                             "a": sum(c["answered"] for c in x["openChallenges"]), "h": x["stateHash"][:8], "full": x["fullChars"],
                             "cur": x["curatedChars"]})
    return {
        "run": {"id": manifest["runId"], "dir": run_dir.name, "start": events[0]["timestamp"], "end": events[-1]["timestamp"],
                "cost": cost(None), "cap": cap, "events": manifest["events"], "stopped": summary["stoppedReason"],
                "reps": 1, "models": len(usage), "intact": manifest["ledgerIntact"],
                "curator": curator.get("mode", "off")},
        "ctx": contexts,
        # seats that were given a turn in each round: the engine's send between rounds reaches only them
        "to": [sorted({idx[t["agentId"]] for t in stats if t["roundId"] == r}) for r in ROUNDS],
        "part": [[ok[r], bad[r]] for r in ROUNDS],
        "prov": {p: {"calls": sum(u["calls"] for k, u in usage.items() if k.startswith(p + ":")), "cost": cost(p),
                     "fail": sum(1 for t in stats if t["provider"] == p and not t["schemaValid"]),
                     "self": pct(s.get("selfSupportShare")), "ch": pct(s.get("challengesPerR3Turn")),
                     "grd": pct(s.get("criticGroundedRate")), "sup": s.get("supportGivenTo") or {}}
                 for p, s in score.items()},
        "seat": [{"m": models[a], "n": len(after_r1[a]), "f": seat_fail[a],
                  "x": [[c["roundId"], c["lens"], label(c)] for c in after_r1[a] if c["roundId"] == "R2"][:3]}
                 for a in seats],
        "ev": ev,
        "lens": [sum(c["lens"] == x for c in r2) for x in LENSES],
        "counts": {"r2": len(r2), "ch": actions["challenge"], "sup": actions["support"], "am": actions["proposeAmendment"],
                   "prop": len(packet["proposals"]), "wd": actions["withdraw"], "rev": actions["revise"],
                   "br": sum(branch.values()), "brseats": len({c["agentId"] for c in claims.values() if c.get("branchId")}),
                   "min": len(minority), "fail": sum(bad.values()), "crit": dict(verdicts)},
        "props": [{"id": p["proposalId"], "l": p["lens"], "ch": p["change"], "gm": p["componentId"],
                   "gt": p.get("componentTitle"), "t": clip(claims[p["claimId"]].get("title") or p["text"], 96), "d": clip(p["text"], 260),
                   "st": p["author"]["stratumId"], "sup": p["support"]["seats"], "sst": len(p["support"]["strata"]),
                   "spv": len(p["support"]["providers"]), "cv": p["criticVerdict"], "x": len(p["challenges"])}
                  for p in packet["proposals"]],
        "tens": [{"id": t["id"], "d": t["description"], "a": label(claims[t["supportingClaimIds"][0]]),
                  "n": len(t["counterClaimIds"]), "c": clip(claims[t["counterClaimIds"][0]]["text"], 150),
                  "on": t["supportingClaimIds"][0]} for t in tensions],
        "min": minority,
        "gaps": [r["label"] for r in matrix if r["gap"]],
        "frag": [r["label"] for r in matrix if r["fragile"]],
    }


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("run_dir", type=Path)
    ap.add_argument("--cap", type=float, help="teto de custo usado na execução (US$)")
    ap.add_argument("--out", type=Path, default=OUT)
    args = ap.parse_args()
    data = build(args.run_dir, args.cap)
    args.out.write_text("window.CO=" + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + ";\n",
                        encoding="utf-8")
    print(f"{args.out}: {len(data['ev'])} eventos, {len(data['props'])} propostas, {len(data['ctx'])} contextos curados")


if __name__ == "__main__":
    main()
