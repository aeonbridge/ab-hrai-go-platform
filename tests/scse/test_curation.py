"""Curated context contract (ontology scse/curadoria 0.1.0): ontology <-> JSON-LD context <-> JSON Schema <-> instances."""
import copy
import json
from pathlib import Path

import pytest

from scse import curation as cur
from scse.config import ModelConfig
from scse.council import compose
from scse.governance_engine import GovernanceEngine
from scse.world import load_scenario, prepare

ROOT = Path(__file__).resolve().parents[2]
GOV = ROOT / "scenarios/governanca-brasil/GOV-BR-001.json"
ONTO = ROOT / "ontologies/scse/curadoria/SCSE_Curated_Context.ttl"
SCSE = ROOT / "ontologies/scse/SCSE_Shadow_Council_Ontology.ttl"
CONTEXT = ROOT / "schemas/scse/curated-context.context.jsonld"
SCC = "https://hrai-go.aeonbridge.io/ontology/scse/curadoria#"
EXTERNAL = ("http://www.w3.org/ns/prov#", "http://purl.org/dc/terms/")


def _graph(*paths):
    rdflib = pytest.importorskip("rdflib")
    g = rdflib.Graph()
    for p in paths:
        g.parse(p)
    return g


def _declared(g):
    import rdflib
    from rdflib.namespace import OWL, RDF

    kinds = (OWL.Class, OWL.ObjectProperty, OWL.DatatypeProperty, OWL.AnnotationProperty)
    return {str(s) for k in kinds for s in g.subjects(RDF.type, k) if isinstance(s, rdflib.URIRef)}


def _expand(term: str, ctx: dict) -> str:
    prefix, _, local = term.partition(":")
    return ctx[prefix] + local if local and prefix in ctx else term


# ------------------------------------------------------------------ ontology
def test_ontology_imports_scse_and_declares_only_its_namespace():
    import rdflib
    from rdflib.namespace import OWL

    g = _graph(ONTO)
    assert (rdflib.URIRef(SCC[:-1]), OWL.imports, rdflib.URIRef("https://hrai-go.aeonbridge.io/ontology/scse")) in g
    assert all(t.startswith(SCC) for t in _declared(g))


def test_every_property_says_who_fills_it_and_only_grouping_is_curator():
    import rdflib
    from rdflib.namespace import OWL, RDF

    g = _graph(ONTO)
    filled = rdflib.URIRef(SCC + "filledBy")
    props = {str(s) for k in (OWL.ObjectProperty, OWL.DatatypeProperty) for s in g.subjects(RDF.type, k)}
    who = {p: {str(o) for o in g.objects(rdflib.URIRef(p), filled)} for p in props}
    assert all(len(v) == 1 and v <= {"engine", "curator"} for v in who.values()), who
    curator = {p.removeprefix(SCC) for p, v in who.items() if v == {"curator"}}
    assert curator == {"hasCluster", "hasMember", "gist"}


def test_jsonld_context_maps_only_to_declared_terms():
    ctx = json.loads(CONTEXT.read_text(encoding="utf-8"))["@context"]
    known = _declared(_graph(ONTO, SCSE))
    for key, value in ctx.items():
        if key.startswith("@") or key in ("scc", "scse", "prov", "dcterms"):
            continue
        iri = _expand(value["@id"] if isinstance(value, dict) else value, ctx)
        assert iri in known or iri.startswith(EXTERNAL), (key, iri)


def test_every_schema_key_is_mapped_in_the_context():
    ctx = json.loads(CONTEXT.read_text(encoding="utf-8"))["@context"]
    keys = set()

    def walk(node):
        if isinstance(node, dict):
            keys.update(k for k in node.get("properties", {}) if not k.startswith("@"))
            for v in node.values():
                walk(v)
        elif isinstance(node, list):
            for v in node:
                walk(v)

    walk(cur.SCHEMA)
    assert keys and keys <= set(ctx), sorted(keys - set(ctx))


# ------------------------------------------------------------------ instances from a real engine state
@pytest.fixture(scope="module")
def engine_after_r3():
    cfg = ModelConfig.load()
    snap = prepare(load_scenario(GOV), scenario_path=GOV, seats_override=10)
    eng = GovernanceEngine(snap, compose(snap, cfg, seed=5), cfg, run_id="cur", seed=5, dry_run=True)
    for i, r in enumerate(("R1", "R2", "R3")):
        eng._run_round(r, i)
    yield eng
    eng.close()


def _build(eng, **kw):
    return cur.build(run_id=eng.run_id, feeds_round="R4", summarizes_up_to="R3", claims=eng.claims,
                     minority=eng.minority, questions=eng.questions, **kw)


def _errors(eng, ctx):
    return cur.validate(ctx, claims=eng.claims, minority=eng.minority, questions=eng.questions,
                        known_ids=eng.snapshot.evidence_ids)


def test_instance_from_round_state_is_valid(engine_after_r3):
    eng = engine_after_r3
    ctx = _build(eng)
    assert _errors(eng, ctx) == []
    assert ctx["openChallenges"], "the dry run should produce challenges by R3"
    assert ctx["curatedChars"] > 0 and len(cur.seat_view(ctx)["clusters"]) == len(ctx["clusters"])


def _rehash(ctx):
    ctx["stateHash"] = cur.state_hash(ctx)
    return ctx


@pytest.mark.parametrize("tamper, invariant", [
    (lambda c: max(c["clusters"], key=lambda k: len(k["members"]))["members"].pop(), "I1"),
    (lambda c: c["clusters"][0]["members"][0].update(author="agent:outro-99"), "engine fields"),
    (lambda c: c["clusters"][0]["members"][0].update(excerpt="paráfrase do curador"), "engine fields"),
    (lambda c: c["openChallenges"].pop(), "I1"),
    (lambda c: c["evidenceRequests"].clear(), "evidence requests"),
    (lambda c: c.update(ledgerHash="0" * 64), "ledgerHash"),
])
def test_tampering_is_detected(engine_after_r3, tamper, invariant):
    eng = engine_after_r3
    ctx = _build(eng)
    if invariant == "evidence requests" and not ctx["evidenceRequests"]:
        pytest.skip("no evidence requests in this dry run")
    tamper(ctx)
    assert any(invariant in e for e in _errors(eng, _rehash(ctx)))


def test_state_hash_is_checked(engine_after_r3):
    ctx = _build(engine_after_r3)
    ctx["clusters"][0]["gist"] = "outro resumo"
    assert any("I7" in e for e in _errors(engine_after_r3, ctx))


def test_curator_grouping_cannot_mix_lenses_or_lose_dissent(engine_after_r3):
    eng = engine_after_r3
    ids = [c.id for c in cur.visible(eng.claims) if c.kind != "challenge"]
    one_big_cluster = [{"claimIds": ids, "gist": "tudo junto"}]
    ctx = _build(eng, groups=one_big_cluster, curation={
        "@type": "Curation", "method": "model", "agent": {"@type": "CuratorAgent", "provider": "mock", "model": "m"}})
    assert _errors(eng, ctx) == []
    assert all(len({cur.lens_of(eng.claims[m["@id"]]) for m in k["members"]}) == 1 for k in ctx["clusters"])
    assert len(ctx["openChallenges"]) == sum(1 for c in cur.visible(eng.claims) if c.kind == "challenge")


def test_minority_opinions_are_preserved(engine_after_r3):
    eng = engine_after_r3
    claims, minority = copy.deepcopy(eng.claims), [{
        "claimId": next(iter(eng.claims)), "agentId": "agent:x-01", "stratumId": "x", "roundId": "R3",
        "rationale": "dissenso", "sourceIds": []}]
    ctx = cur.build(run_id="cur", feeds_round="R4", summarizes_up_to="R3", claims=claims, minority=minority,
                    questions=eng.questions)
    assert cur.validate(ctx, claims=claims, minority=minority, questions=eng.questions,
                        known_ids=eng.snapshot.evidence_ids) == []
    ctx["minorityOpinions"] = []
    assert any("I3" in e for e in cur.validate(_rehash(ctx), claims=claims, minority=minority,
                                               questions=eng.questions, known_ids=eng.snapshot.evidence_ids))
