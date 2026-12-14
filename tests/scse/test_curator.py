"""Curator wired into the rounds (--curator off | deterministic | model), offline with the mock provider only."""
import json
import re
from pathlib import Path

import pytest

from scse import curation as cur
from scse.config import ModelConfig
from scse.council import compose
from scse.curator import CURATOR_SCHEMA, ContextCurator
from scse.governance_engine import GovernanceEngine
from scse.providers.base import CompletionResult
from scse.providers.mock_provider import MockProvider
from scse.runner import RunOptions, run_scenario
from scse.world import load_scenario, prepare

ROOT = Path(__file__).resolve().parents[2]
GOV = ROOT / "scenarios/governanca-brasil/GOV-BR-001.json"
CURATED = re.compile(r"<curated_context>(.*?)</curated_context>", re.S)


class Recorder(MockProvider):
    """Mock that keeps every prompt; ``broken`` makes the curator answer break the contract."""
    prompts: list = []
    broken = False

    def complete(self, req):
        Recorder.prompts.append((self.spec.provider, req.schema_name, req.user))
        if req.schema_name == "gov_curator" and Recorder.broken:
            return CompletionResult(text="não é JSON", model_requested=self.spec.id, model_served=self.spec.id,
                                    input_tokens=10, output_tokens=3, stop_reason="end_turn")
        return super().complete(req)


def _engine(curator, seats=10, seed=5, **kw):
    cfg = ModelConfig.load()
    sc = load_scenario(GOV)
    snap = prepare(sc, scenario_path=GOV, seats_override=seats)
    Recorder.prompts = []
    return GovernanceEngine(snap, compose(snap, cfg, seed=seed), cfg, run_id=f"cur-{curator}", seed=seed,
                            dry_run=True, providers_factory=lambda spec: Recorder(spec), curator=curator, **kw)


def _round(prompt: str) -> str:
    return re.search(r'"round": "(R\d)"', prompt).group(1)


@pytest.fixture(scope="module")
def det_run():
    eng = _engine("deterministic")
    eng.run()
    yield eng, list(Recorder.prompts)
    eng.close()


def test_off_keeps_the_uncurated_prompt():
    eng = _engine("off")
    eng.run()
    turns = [u for _, s, u in Recorder.prompts if s == "gov_turn" and _round(u) in ("R3", "R5", "R6")]
    assert turns and all("ClaimMemory" in u and "visibleFindings" in u and "<curated_context>" not in u for u in turns)
    assert eng.curator is None
    eng.close()


def test_every_curated_context_is_valid_and_logged(det_run):
    eng, _ = det_run
    assert [c["feedsRound"] for c in eng.curator.contexts] == ["R3", "R4", "R5", "R6", "R7"]
    for prev, ctx in zip([None, *eng.curator.contexts], eng.curator.contexts):
        assert ctx["previousContext"] == (prev["@id"] if prev else None)
        assert cur.SCHEMA and not list(cur._VALIDATOR.iter_errors(ctx))
    logged = [e for e in eng.ledger.events if e["type"] == "context.curated"]
    assert [e["payload"]["stateHash"] for e in logged] == [c["stateHash"] for c in eng.curator.contexts]
    assert not [e for e in eng.ledger.events if e["type"] == "context.invalid"]
    assert eng.ledger.verify()


def test_seats_read_the_curated_context_instead_of_the_history(det_run):
    _, prompts = det_run
    for _, schema, user in prompts:
        if schema != "gov_turn" or _round(user) in ("R1", "R2"):
            continue
        assert "<curated_context>" in user and "ClaimMemory" not in user
        ctx = json.loads(re.search(r"<turn_context>(.*?)</turn_context>", user, re.S).group(1))
        assert "visibleFindings" not in ctx


def test_revision_and_minority_rounds_see_only_their_own_clusters(det_run):
    eng, prompts = det_run
    for _, schema, user in prompts:
        if schema != "gov_turn" or _round(user) not in ("R4", "R7"):
            continue
        view = json.loads(CURATED.search(user).group(1))
        agent = re.search(r'"agentId": "([^"]+)"', user).group(1)
        for k in view["clusters"]:
            assert any(m["by"] == agent for m in k["members"]), (agent, k["id"])
        owned = {m["id"] for k in view["clusters"] for m in k["members"] if m["by"] == agent}
        assert all(x["on"] in owned for x in view["openChallenges"])


def test_cluster_ids_are_stable_across_rounds(det_run):
    eng, _ = det_run
    seen: dict[tuple, str] = {}
    for ctx in eng.curator.contexts:
        for k in ctx["clusters"]:
            m = k["members"][0]
            key = (k["lens"], k["topic"], k["componentId"], m["branch"])
            assert seen.setdefault(key, k["@id"]) == k["@id"]


def test_model_mode_rotates_the_curator_and_validates():
    eng = _engine("model")
    eng.run()
    calls = [p for p, s, _ in Recorder.prompts if s == "gov_curator"]
    assert len(calls) >= 3
    assert all(a != b for a, b in zip(calls, calls[1:])), calls  # consecutive rounds use different providers
    for ctx in eng.curator.contexts:
        assert ctx["curation"]["method"] == "model" and not list(cur._VALIDATOR.iter_errors(ctx))
    called = [c for c in eng.curator.contexts if c["curation"].get("inputTokens")]
    assert called and all(len(c["curation"]["promptHash"]) == 64 for c in called)
    assert eng.curator.summary()["calls"] == len(calls)
    eng.close()


def test_fixed_curator_provider():
    eng = _engine("model", curator_provider="anthropic")
    eng.run()
    assert {p for p, s, _ in Recorder.prompts if s == "gov_curator"} == {"anthropic"}
    eng.close()


def test_broken_curator_answer_falls_back_to_code_grouping():
    Recorder.broken = True
    try:
        eng = _engine("model")
        eng.run()
    finally:
        Recorder.broken = False
    first = eng.curator.contexts[0]["curation"]
    assert first["method"] == "deterministic" and first["fallbackReason"]
    assert all(not list(cur._VALIDATOR.iter_errors(c)) for c in eng.curator.contexts)
    eng.close()


def test_curator_cannot_drop_invent_or_cross_lenses():
    """A hostile grouping: one id left out, one invented, one repeated, everything in one mixed cluster."""
    eng = _engine("deterministic")
    for i, r in enumerate(("R1", "R2", "R3")):
        eng._run_round(r, i)
    curator = ContextCurator(eng, "model")
    vis = [c for c in cur.visible(eng.claims) if c.kind != "challenge"]
    ids = [c.id for c in vis]
    hostile = {"clusters": [{"extends": None, "gist": "tudo junto " * 40, "claimIds": ids[1:] + [ids[1], "C9999-R9"]}]}

    def answer(provider, system, user, *a, **k):
        return hostile, {"error": None}

    eng._call = answer
    ctx = curator.curate("R4", "R3")
    assert ctx is not None and ctx["curation"]["placedByEngine"] == 1
    assert not cur.validate(ctx, claims=eng.claims, minority=eng.minority, questions=eng.questions,
                            known_ids=eng.snapshot.evidence_ids)
    assert all(len(k["gist"]) <= cur.GIST_MAX for k in ctx["clusters"])
    assert all(len({cur.lens_of(eng.claims[m["@id"]]) for m in k["members"]}) == 1 for k in ctx["clusters"])
    eng.close()


def test_curator_schema_uses_only_portable_keywords():
    text = json.dumps(CURATOR_SCHEMA)
    assert all(k not in text for k in ("maxLength", "minItems", "pattern", "format"))


def test_run_writes_curated_context_and_manifest(tmp_path):
    cfg = ModelConfig.load()
    out = run_scenario(GOV, cfg, RunOptions(dry_run=True, seats=8, replicates=1, curator="deterministic",
                                            max_cost=5.0), out_root=tmp_path)
    rep = Path(out["outDir"]) / "rep-01"
    lines = [json.loads(x) for x in (rep / "curated-context.jsonl").read_text(encoding="utf-8").splitlines()]
    assert lines and all(not list(cur._VALIDATOR.iter_errors(x)) for x in lines)
    manifest = json.loads((rep / "run-manifest.json").read_text(encoding="utf-8"))
    assert manifest["curator"]["mode"] == "deterministic" and manifest["curator"]["contexts"] == len(lines)
    assert (manifest["status"], manifest["stopReason"], manifest["lastRound"]) == ("completed", None, "R7")
    report = json.loads((rep / "report.json").read_text(encoding="utf-8"))
    assert any("Curadoria de contexto" in x for x in report["limitations"])


def test_curator_requires_a_governance_scenario_and_a_council_provider(tmp_path):
    from scse.config import ConfigError

    cfg = ModelConfig.load()
    with pytest.raises(ConfigError):
        run_scenario(GOV, cfg, RunOptions(dry_run=True, seats=8, replicates=1, curator="model",
                                          curator_provider="nobody"), out_root=tmp_path)


def test_http_402_stops_the_run_instead_of_paying_for_failures():
    from scse.providers.base import ProviderError

    class NoCredit(MockProvider):
        calls = 0

        def complete(self, req):
            NoCredit.calls += 1
            if '"round": "R3"' in req.user:
                raise ProviderError("openrouter HTTP 402: limit", status=402)
            return super().complete(req)

    cfg = ModelConfig.load()
    snap = prepare(load_scenario(GOV), scenario_path=GOV, seats_override=8)
    eng = GovernanceEngine(snap, compose(snap, cfg, seed=5), cfg, run_id="nocredit", seed=5, dry_run=True,
                           max_workers=1, critic=True, providers_factory=lambda spec: NoCredit(spec),
                           curator="deterministic")
    eng.run()
    assert "402" in (eng.stopped_reason or "")
    rounds = [e["roundId"] for e in eng.ledger.events if e["type"] == "round.started"]
    assert rounds == ["R1", "R2", "R3"]
    assert NoCredit.calls == 8 + 8 + 1  # R1, R2, then one R3 call; the other R3 seats are skipped
    eng.close()


@pytest.mark.parametrize("failing_round,contexts", [("R1", 0), ("R3", 1)])
def test_manifest_records_why_and_where_the_run_stopped(tmp_path, failing_round, contexts):
    """A 402 in R1 ends the run before the first curated context (R3): contexts=0 must come with its reason."""
    from scse.providers.base import ProviderError
    from scse.report import compile_run

    class NoCredit(MockProvider):
        def complete(self, req):
            if f'"round": "{failing_round}"' in req.user:
                raise ProviderError("xai HTTP 402: {'error': {'code': 402, 'metadata': "
                                    "{'reason': 'in_flight_budget_exhausted'}}, 'user_id': 'user_secret'}", status=402)
            return super().complete(req)

    cfg = ModelConfig.load()
    snap = prepare(load_scenario(GOV), scenario_path=GOV, seats_override=8)
    eng = GovernanceEngine(snap, compose(snap, cfg, seed=5), cfg, run_id="stopped", seed=5, dry_run=True,
                           max_workers=1, providers_factory=lambda spec: NoCredit(spec), curator="deterministic")
    eng.run()
    compile_run(eng, tmp_path)
    eng.close()
    manifest = json.loads((tmp_path / "run-manifest.json").read_text(encoding="utf-8"))
    summary = json.loads((tmp_path / "run-summary.json").read_text(encoding="utf-8"))
    assert manifest["status"] == "stopped" and manifest["lastRound"] == failing_round
    assert "402" in manifest["stopReason"] and "in_flight_budget_exhausted" in manifest["stopReason"]
    assert "user_secret" not in manifest["stopReason"]
    assert manifest["stopReason"] == summary["stoppedReason"]
    assert manifest["curator"]["contexts"] == contexts and manifest["failedTurns"] == 8
