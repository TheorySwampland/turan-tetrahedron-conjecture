"""Reuse 256 certified cone premises without replaying their arithmetic.

The first 128 premises come through the pinned geometry history loader; the
next 128 come from the independently audited geometry campaign. A read-only
prefix view lets the old loader check its unchanged 4075-clause contract.
All threshold meanings and allocated variables are preserved by the new
frontier wrapper. Neither loader generates a model or invokes a solver.
"""

from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
HISTORY_SHA256 = "8e00c42a9bc6a1286a43ee98406526b2f1f83cb4122913e1ebaa5ca2877ef0eb"
PINS = {
    "row-geometry-pilot-run.json": "3a651012451a12a95cdd52814b92775ead71e3eaeab852d7ce82ace7f17c265d",
    "row-geometry-pilot-state.json": "a8ef5ff89d34d7008f7ce967fc8c65f4b5b7f9f3169e1d4635ad94400519b455",
    "row-geometry-pilot-profiles.jsonl": "543319a870c611e91e26918dc8887110adcd925037009651f8a42054060ea9b2",
    "row-geometry-pilot-base.cnf": "995ec36109c63916ef5227c8e401f80b19490f390af589a0e6b8777ce9bead46",
    "row-geometry-pilot-initial.cnf": "9d506e4ea3fc53a04a8c10cb40cb1253221a3a74f3101d11eee2d61068b1d35c",
    "row-geometry-pilot-replay.cnf": "0af434936f8ac78f6d224ba579278a4f0083798f67c0cb264e73a8e30e8e3dec",
    "row-geometry-ledger.json": "1a60d417ae66152ab65215833f2bff12f93fb8f2a10c5cb3659d6756a358f8a0",
    "row-geometry-execution-review.md": "cad8c0dff5ddb794fa810793f7b488e7897579e1387c6dc1aba205cf3d6a651d",
    "row-geometry-source.json": "99dcee6e1f026d169ec1a53aa41a1a2adc4354c26277be56206f2fb36bcf326f",
    "row-geometry-source-review.md": "5c8f16ba7e0c02dd5bb6ef555b02bf6cdc527457f2b5ded8772f28ec148b95b8",
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def load_history(instance):
    """Return cached clauses in historical order and serializable provenance."""
    path = HERE / "row-geometry-history.py"
    require(sha256(path.read_bytes()).hexdigest() == HISTORY_SHA256,
            "changed earlier cached-premise loader")
    for name, expected in PINS.items():
        require(sha256((HERE / name).read_bytes()).hexdigest() == expected,
                "changed geometry cone premise: " + name)
    require(instance["variables"] == 1188 and len(instance["clauses"]) == 4121,
            "unexpected frontier model size")
    spec = spec_from_file_location("row_frontier_frozen_history", path)
    old_history = module_from_spec(spec)
    spec.loader.exec_module(old_history)
    view = dict(instance, clauses=instance["clauses"][:4075])
    earlier = old_history.load_history(view)
    require(len(earlier["clauses"]) == 128, "unexpected earlier premise count")

    run = json.loads((HERE / "row-geometry-pilot-run.json").read_text())
    state = json.loads((HERE / "row-geometry-pilot-state.json").read_text())
    ledger = json.loads((HERE / "row-geometry-ledger.json").read_text())
    require(run["status"] == state["status"] == ledger["status"] == "PROFILE_LIMIT",
            "unexpected geometry campaign terminal status")
    require(run["final_resource_guard_pass"] is True
            and run["worker_process"]["returncode"] == 0
            and run["worker_process"]["censor_reason"] is None,
            "geometry campaign did not complete cleanly")
    require(run["worker_state"] == state
            and run["audited_cone_profiles"] == state["verified_cone_profiles"]
            == state["cuts_added"] == ledger["controller_rechecked_cones"] == 128
            and run["total_retained_cones"] == ledger["total_retained_cones"] == 256,
            "geometry campaign audit counters disagree")
    require(run["history_summary"] == state["history_summary"] == earlier["summary"]
            and run["source_manifest_sha256"] == PINS["row-geometry-source.json"]
            and run["profile_stream_sha256"] == PINS["row-geometry-pilot-profiles.jsonl"],
            "geometry campaign source or history linkage disagrees")
    base = (HERE / "row-geometry-pilot-base.cnf").read_text().splitlines()
    require(base == ["p cnf 1188 4075"] + [" ".join(map(str, c)) + " 0"
                                         for c in instance["clauses"][:4075]],
            "frontier model changed the geometry base prefix")
    initial = (HERE / "row-geometry-pilot-initial.cnf").read_text().splitlines()
    require(initial == ["p cnf 1188 4203"] + base[1:]
            + [" ".join(map(str, c)) + " 0" for c in earlier["clauses"]],
            "geometry initial formula changed its cached premises")

    added = []
    with (HERE / "row-geometry-pilot-profiles.jsonl").open("rb") as stream:
        for index, line in enumerate(stream, 1):
            require(line.endswith(b"\n"), "incomplete geometry profile line")
            item = json.loads(line)
            verification = item["verification"]
            require(type(item["profile"]) is int and item["profile"] == index
                    and item["kind"] == "verified_cone"
                    and verification["status"] == "CONE_VERIFIED",
                    "geometry profile is not a certified cone")
            specification = verification["clause_specification"]
            require(item["cut"]["specification"] == specification,
                    "geometry clause specifications disagree")
            mapped = tuple(instance["thresholds"][part["rows"][0], part["rows"][1], part["minimum"]]
                           for part in specification)
            require(list(mapped) == item["cut"]["clause"]
                    and all(type(lit) is int and 1 <= abs(lit) <= 1188 for lit in mapped),
                    "geometry cone threshold meanings changed")
            added.append(mapped)
    clauses = list(earlier["clauses"]) + added
    require(len(added) == 128 and len(clauses) == len(set(clauses)) == 256,
            "wrong combined cached-cone count")
    replay = (HERE / "row-geometry-pilot-replay.cnf").read_text().splitlines()
    require(replay == ["p cnf 1188 4331"] + initial[1:]
            + [" ".join(map(str, c)) + " 0" for c in added],
            "geometry replay does not match its certified clauses")
    return {"clauses": clauses, "summary": {
        "status": "CACHED_CERTIFIED_PREMISES", "seed_cone_count": 256,
        "inherited_history": earlier["summary"], "source_sha256": PINS,
        "history_source_sha256": HISTORY_SHA256, "prior_source_commit": "9fa80af",
        "prior_evidence_commit": "47c34c9", "old_support_arithmetic_replays": 0,
        "old_model_generations": 0, "literal_mapping_checks": 256,
        "prior_replay_text_matches": True, "base_prefix_matches": True,
        "scope": "Reuse of 256 independently verified cone theorems by immutable identity; no new arithmetic certification."}}
