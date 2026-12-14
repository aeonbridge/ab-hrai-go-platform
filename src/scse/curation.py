"""Curated context: the structured deliberation state sent to the seats instead of the full claim history.

The contract is the ontology ``ontologies/scse/curadoria/SCSE_Curated_Context.ttl`` (v0.2.0), mapped to JSON by
``schemas/scse/curated-context.context.jsonld`` and validated by ``schemas/scse/curated-context.schema.json`` plus
the invariants I1-I7 in :func:`validate`.

Division of labour (the boundary that limits one model's framing):
* the ENGINE fills every structural field from the ledger: ids, authors, strata, status, support, challenges,
  dissent, cited sources and verbatim excerpts;
* the CURATOR (a model) only proposes the grouping of claims into clusters and one neutral gist per cluster.
  When there is no curator, or its output breaks the contract, :func:`group_deterministic` is used.

This module is pure: it builds and checks instances from claim state; wiring into the rounds lives in the engine.
"""
from __future__ import annotations

import hashlib
import json
from dataclasses import asdict, is_dataclass
from pathlib import Path

from jsonschema import Draft202012Validator

CONTRACT_IRI = "https://hrai-go.aeonbridge.io/ontology/scse/curadoria/0.2.0"
CONTEXT_REF = "https://hrai-go.aeonbridge.io/schemas/scse/curated-context.context.jsonld"
_SCHEMA_PATH = Path(__file__).resolve().parents[2] / "schemas/scse/curated-context.schema.json"
SCHEMA = json.loads(_SCHEMA_PATH.read_text(encoding="utf-8"))
_VALIDATOR = Draft202012Validator(SCHEMA)

EXCERPT_CHARS = {"claim": 280, "challenge": 280, "minority": 400, "request": 240}
GIST_MAX = 240


# ------------------------------------------------------------------ helpers
def _get(c, key, default=None):
    return getattr(c, key, default) if not isinstance(c, dict) else c.get(key, default)


def _plain(c) -> dict:
    return asdict(c) if is_dataclass(c) else dict(c)


def canonical_hash(value) -> str:
    return hashlib.sha256(json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
                          .encode("utf-8")).hexdigest()


def excerpt(text: str, limit: int) -> tuple[str, bool]:
    text = text or ""
    return (text, False) if len(text) <= limit else (text[:limit], True)


def ledger_hash(claims: dict, minority: list[dict], questions: list[dict]) -> str:
    return canonical_hash({"claims": [_plain(claims[k]) for k in sorted(claims)],
                           "minority": minority, "questions": questions})


def context_id(run_id: str, round_id: str) -> str:
    return f"urn:scse:run:{run_id}:context:{round_id}"


def visible(claims: dict) -> list:
    """Same visibility rule as the engine's ClaimMemory: public and active."""
    return [c for c in claims.values() if _get(c, "visibility") == "public" and _get(c, "status") == "active"]


# ------------------------------------------------------------------ engine projections (never written by a model)
def project_claim(c, limit: int | None = None) -> dict:
    text, cut = excerpt(_get(c, "text"), EXCERPT_CHARS["claim"] if limit is None else limit)
    return {
        "@id": _get(c, "id"), "@type": "ArgumentClaim", "kind": _get(c, "kind"), "status": _get(c, "status"),
        "round": _get(c, "roundId"), "author": _get(c, "agentId"), "stratum": _get(c, "stratumId"),
        "topic": _get(c, "topic"), "componentId": _get(c, "componentId"),
        "change": _get(c, "change"), "classification": _get(c, "classification"), "title": _get(c, "title"),
        "excerpt": text, "excerptTruncated": cut,
        "sourceIds": list(_get(c, "sourceIds") or []), "contextFeatureIds": list(_get(c, "contextFeatureIds") or []),
        "tensionIds": list(_get(c, "tensionIds") or []), "supporters": list(_get(c, "supporters") or []),
        "challengedBy": list(_get(c, "challengedBy") or []), "target": _get(c, "targetClaimId"),
        "branch": _get(c, "branchId"),
    }


def project_challenge(c, claims: dict, limit: int | None = None) -> dict:
    text, cut = excerpt(_get(c, "text"), EXCERPT_CHARS["challenge"] if limit is None else limit)
    target = claims.get(_get(c, "targetClaimId"))
    return {"@type": "OpenChallenge", "challengedClaim": _get(c, "targetClaimId"), "challengingClaim": _get(c, "id"),
            "author": _get(c, "agentId"), "stratum": _get(c, "stratumId"), "round": _get(c, "roundId"),
            "excerpt": text, "excerptTruncated": cut, "sourceIds": list(_get(c, "sourceIds") or []),
            "answered": target is not None and _get(target, "status") in ("superseded", "withdrawn")}


def project_minority(m: dict, limit: int = EXCERPT_CHARS["minority"]) -> dict:
    text, cut = excerpt(m.get("rationale", ""), limit)
    return {"@type": "MinorityOpinion", "claim": m.get("claimId"), "author": m["agentId"],
            "stratum": m["stratumId"], "round": m["roundId"], "excerpt": text, "excerptTruncated": cut,
            "sourceIds": list(m.get("sourceIds") or [])}


def project_request(q: dict, limit: int = EXCERPT_CHARS["request"]) -> dict:
    text, cut = excerpt(q.get("text", ""), limit)
    return {"@type": "EvidenceRequest", "author": q["agentId"], "round": q["roundId"], "excerpt": text,
            "excerptTruncated": cut}


def lens_of(c) -> str:
    return _get(c, "lens") or "none"


def cluster_key(c) -> tuple:
    return (lens_of(c), _get(c, "topic"), _get(c, "componentId"), _get(c, "branchId"))


def group_deterministic(claims_to_group: list) -> list[dict]:
    """Fallback grouping: same lens, topic, component and branch. Returns [{claimIds, gist}]."""
    groups: dict[tuple, list] = {}
    for c in sorted(claims_to_group, key=lambda x: _get(x, "id")):
        groups.setdefault(cluster_key(c), []).append(c)
    out = []
    for (lens, topic, comp, branch), members in sorted(groups.items(), key=lambda kv: tuple(str(x) for x in kv[0])):
        where = " / ".join(x for x in (topic, comp, f"ramo {branch}" if branch else None) if x) or "sem tópico"
        out.append({"claimIds": [_get(m, "id") for m in members],
                    "gist": f"[agrupamento automático] lente {lens}: {where}; {len(members)} achado(s)."[:GIST_MAX]})
    return out


def _contested(members: list) -> bool:
    if any(_get(m, "challengedBy") for m in members):
        return True
    by_comp: dict[str, set] = {}
    for m in members:
        if _get(m, "componentId") and _get(m, "change"):
            by_comp.setdefault(_get(m, "componentId"), set()).add(_get(m, "change"))
    return any("remove" in s and s & {"keep", "add"} for s in by_comp.values())


def _split_by_lens(groups: list[dict], claims: dict) -> list[dict]:
    """Enforce I4 on a curator grouping: a cluster never mixes lenses. The first lens keeps the cluster id."""
    out = []
    for g in groups:
        by_lens: dict[str, list[str]] = {}
        for cid in g["claimIds"]:
            by_lens.setdefault(lens_of(claims[cid]), []).append(cid)
        for i, ids in enumerate(by_lens.values()):
            out.append({"claimIds": ids, "gist": g.get("gist"), **({"id": g["id"]} if g.get("id") and i == 0 else {})})
    return out


def _assign_ids(groups: list[dict]) -> list[dict]:
    """Keep the ids a group already has (stable across versions); number the rest after the highest."""
    used = {g["id"] for g in groups if g.get("id")}
    nxt = max((int(i[1:]) for i in used), default=0)
    out = []
    for g in groups:
        if not g.get("id"):
            nxt += 1
            g = {**g, "id": f"K{nxt:02d}"}
        out.append(g)
    return out


# ------------------------------------------------------------------ instantiate the contract for one round
def build(*, run_id: str, feeds_round: str, summarizes_up_to: str, claims: dict, minority: list[dict],
          questions: list[dict], groups: list[dict] | None = None, curation: dict | None = None,
          version: int = 1, previous: str | None = None, full_chars: int = 0) -> dict:
    """Instantiate the contract from the ledger state after ``summarizes_up_to``.

    ``groups`` is the curator's proposal ([{claimIds, gist}]); ``None`` means deterministic grouping.
    The engine projections are always recomputed here, so a model cannot change them.
    """
    vis = visible(claims)
    to_group = [c for c in vis if _get(c, "kind") != "challenge"]
    challenges = [c for c in vis if _get(c, "kind") == "challenge"]
    groups = _split_by_lens(groups, claims) if groups is not None else group_deterministic(to_group)
    clusters = []
    for g in _assign_ids([g for g in groups if g["claimIds"]]):
        members = [claims[cid] for cid in g["claimIds"]]
        lens = lens_of(members[0])
        topics = {_get(m, "topic") for m in members}
        comps = {_get(m, "componentId") for m in members}
        clusters.append({
            "@id": g["id"], "@type": "ArgumentCluster", "lens": lens,
            "topic": topics.pop() if len(topics) == 1 else None,
            "componentId": comps.pop() if len(comps) == 1 else None,
            "gist": (g.get("gist") or "").strip()[:GIST_MAX] or "(sem resumo)",
            "contested": _contested(members),
            "members": [project_claim(m) for m in members],
        })
    curation = curation or {"@type": "Curation", "method": "deterministic",
                            "agent": {"@type": "CuratorAgent", "provider": "engine", "model": "group_deterministic"}}
    ctx = {
        "@context": CONTEXT_REF, "@id": context_id(run_id, feeds_round), "@type": "CuratedContext",
        "contract": CONTRACT_IRI, "run": f"urn:scse:run:{run_id}", "feedsRound": feeds_round,
        "summarizesUpTo": summarizes_up_to, "contextVersion": version, "previousContext": previous,
        "ledgerHash": ledger_hash(claims, minority, questions), "stateHash": "0" * 64,
        "curation": curation, "clusters": clusters,
        "openChallenges": [project_challenge(c, claims) for c in sorted(challenges, key=lambda x: _get(x, "id"))],
        "minorityOpinions": [project_minority(m) for m in minority],
        "evidenceRequests": [project_request(q) for q in questions],
        "fullChars": full_chars, "curatedChars": 0,
    }
    ctx["curatedChars"] = len(json.dumps(seat_view(ctx), ensure_ascii=False))
    ctx["stateHash"] = state_hash(ctx)
    return ctx


def state_hash(ctx: dict) -> str:
    return canonical_hash({k: v for k, v in ctx.items() if k != "stateHash"})


# ------------------------------------------------------------------ what the seats read
def seat_view(ctx: dict, *, own: set[str] | None = None, requests: bool = True) -> dict:
    """The projection of the instance that goes into a seat's prompt.

    Same content as the instance, written for token economy: fields shared by a cluster are lifted to the cluster,
    empty and default values are dropped (status is always active; the round is the id suffix; the stratum is in
    the author id), and supporters become a count, as in the uncurated view. See SEAT_VIEW_LEGEND.

    ``own`` scopes the view to one seat (rounds whose actions only touch the seat's own claims: R4 revision and R7
    minority): only clusters holding one of its claims and the challenges to them are kept. ``requests=False`` drops
    the evidence requests (the uncurated prompt shows them only in R3-R5).
    """
    def member(m: dict, k: dict) -> dict:
        out = {"id": m["@id"], "by": m["author"]}
        if m["kind"] != "thesis":
            out["kind"] = m["kind"]
        for key in ("topic", "componentId"):  # only when the cluster does not already carry it
            if m[key] and not k[key]:
                out[key] = m[key]
        for key, short in (("change", "change"), ("target", "target"), ("branch", "branch")):
            if m[key]:
                out[short] = m[key]
        if m["classification"] != "syntheticPerspective":
            out["cls"] = m["classification"]
        if m["title"]:
            out["title"] = m["title"]
        out["text"] = m["excerpt"] + ("…" if m["excerptTruncated"] else "")
        for key, short in (("sourceIds", "src"), ("contextFeatureIds", "cf"), ("tensionIds", "t"),
                           ("challengedBy", "challengedBy")):
            if m[key]:
                out[short] = m[key]
        if m["supporters"]:
            out["sup"] = len(m["supporters"])
        return out

    def short(x: dict, keys: tuple) -> dict:
        out = {k: x[k] for k in keys if x.get(k) not in (None, [])}
        out["text"] = x["excerpt"] + ("…" if x["excerptTruncated"] else "")
        if x.get("sourceIds"):
            out["src"] = x["sourceIds"]
        return out

    clusters = []
    for k in ctx["clusters"]:
        if own is not None and not any(m["@id"] in own for m in k["members"]):
            continue
        head = {"id": k["@id"], "lens": k["lens"]}
        for key in ("topic", "componentId"):
            if k[key]:
                head[key] = k[key]
        if k["contested"]:
            head["contested"] = True
        head["gist"] = k["gist"]
        head["members"] = [member(m, k) for m in k["members"]]
        clusters.append(head)
    return {
        "version": ctx["contextVersion"], "stateHash": ctx["stateHash"][:12],
        "curator": f"{ctx['curation']['agent']['provider']} ({ctx['curation']['method']})",
        "clusters": clusters,
        "openChallenges": [{"on": x["challengedClaim"], "id": x["challengingClaim"], "by": x["author"],
                            **({"answered": True} if x["answered"] else {}),
                            **{k: v for k, v in short(x, ()).items()}} for x in ctx["openChallenges"]
                           if own is None or x["challengedClaim"] in own],
        "minorityOpinions": [{"on": x["claim"], **short(x, ("author",))} for x in ctx["minorityOpinions"]],
        "evidenceRequests": [{"by": x["author"], **short(x, ())} for x in ctx["evidenceRequests"]] if requests else [],
    }


SEAT_VIEW_LEGEND = (
    "Legenda: cada cluster agrupa achados da mesma lente; `gist` é texto do CURADOR, não uma posição, e pode errar: "
    "decida pelos trechos dos autores. Em cada achado: `id` (cite este ID em targetClaimId), `by` (assento autor), "
    "`text` (trecho literal do autor; … indica corte), `src`/`cf` (fontes e traços citados), `t` (tensões), "
    "`title` (rótulo dado pelo autor), `sup` (nº de apoios), `challengedBy` (IDs das contestações), "
    "`cls` (quando não é syntheticPerspective). O `id` do cluster se mantém de uma rodada para a outra. "
    "`openChallenges` lista cada contestação ativa (`on` = achado contestado) e `minorityOpinions` o dissenso preservado.")


# ------------------------------------------------------------------ validation: schema + invariants I1-I7
def validate(ctx: dict, *, claims: dict, minority: list[dict], questions: list[dict],
             known_ids: set[str]) -> list[str]:
    errors = [f"schema: {'/'.join(map(str, e.path))}: {e.message}" for e in _VALIDATOR.iter_errors(ctx)]
    if errors:
        return errors
    vis = {_get(c, "id"): c for c in visible(claims)}
    seen: dict[str, int] = {}
    for k in ctx["clusters"]:
        lenses = set()
        for m in k["members"]:
            seen[m["@id"]] = seen.get(m["@id"], 0) + 1
            src = vis.get(m["@id"])
            if src is None:
                errors.append(f"I1: {m['@id']} is not an active public claim")
                continue
            lenses.add(lens_of(src))
            if m != project_claim(src):  # engine fields cannot be altered (covers I5/I6 for members)
                errors.append(f"engine fields of {m['@id']} differ from the ledger")
        if lenses and lenses != {k["lens"]}:
            errors.append(f"I4: cluster {k['@id']} mixes lenses {sorted(lenses)}")
    for x in ctx["openChallenges"]:
        cid = x["challengingClaim"]
        seen[cid] = seen.get(cid, 0) + 1
        src = vis.get(cid)
        if src is None or _get(src, "kind") != "challenge":
            errors.append(f"I2: {cid} is not an active challenge")
        elif x != project_challenge(src, claims):
            errors.append(f"I2: open challenge {cid} differs from the ledger")
    missing = sorted(set(vis) - set(seen))
    if missing:
        errors.append(f"I1: claims missing from the context: {missing}")
    dup = sorted(cid for cid, n in seen.items() if n > 1)
    if dup:
        errors.append(f"I1: claims listed more than once: {dup}")
    if [project_minority(m) for m in minority] != ctx["minorityOpinions"]:
        errors.append("I3: minority opinions differ from the ledger")
    if [project_request(q) for q in questions] != ctx["evidenceRequests"]:
        errors.append("evidence requests differ from the ledger")
    cited = {s for k in ctx["clusters"] for m in k["members"] for s in (*m["sourceIds"], *m["contextFeatureIds"])}
    cited |= {s for x in (*ctx["openChallenges"], *ctx["minorityOpinions"]) for s in x["sourceIds"]}
    unknown = sorted(cited - known_ids)
    if unknown:
        errors.append(f"I5: unknown source ids {unknown}")
    if ctx["ledgerHash"] != ledger_hash(claims, minority, questions):
        errors.append("ledgerHash does not match the ledger")
    if ctx["stateHash"] != state_hash(ctx):
        errors.append("I7: stateHash does not match the content")
    return errors
