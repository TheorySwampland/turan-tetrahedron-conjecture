"""Reuse 128 previously independently verified cone premises by frozen identity.

This loader performs file, record, and literal-map checks. It does not replay
the old support arithmetic. Validity of the premises is the retained theorem
from the pinned successful controller audit in commit fc319d5, with its source
and independent execution review. The new formula retains that model's entire
4008-clause prefix and all threshold meanings. Therefore its old cone clauses
retain the same mathematical meaning and can safely seed a new search.

No formula generation, solver call, or file write occurs here. load_history
returns only clauses and serializable provenance, not the large old records.
"""

from hashlib import sha256
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
PINS = {
    "row-completion-pilot-run.json": "3f7aae7e087faedd9eaf3c65668c7b7a5a874eaa3274eff0fa3e9394cb15f159",
    "row-completion-pilot-state.json": "873e43dcf6f5a47ad1ebe6f7b29c50f6b2631bf818b1c8e5de6cdc200fba5c48",
    "row-completion-pilot-profiles.jsonl": "e2480669b3d76d0f9b8fb3d845d2a08f3ff974e9798278e38d5b24819e5feecf",
    "row-completion-pilot-base.cnf": "b4c921a12bd2ecc7bf57c4710d8ee6ba120fe9b8f510dfeecb4f4186395eeb7d",
    "row-completion-pilot-replay.cnf": "a4129e9763a10deb3be2773111b51120eaf6eb1fae4ea71e10cf5816eb9d683c",
    "row-completion-ledger.json": "a8fbe3051851497d15f5d34704eec8381610bc9682fc15d300172de0e92d9f72",
    "row-completion-execution-review.md": "dcecb201699c3a3413386409b9768b92ecfc9f3438906c371e3d9a3702c13bea",
    "row-completion-source.json": "8c3f8967e9bafd00bc5e219ed27a6b3d8b2d3e984193165681f2c2c9e82b65df",
    "row-completion-source-review.md": "2a728e7aa79a377cac0fb076d2344fb267d1eef8c269b101591ead0f7573e0c9",
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def load_history(instance):
    """Return {'clauses': [...], 'summary': {...}} after cached-premise checks."""
    for name, expected in PINS.items():
        require(sha256((HERE / name).read_bytes()).hexdigest() == expected,
                "changed cached cone premise: " + name)
    run = json.loads((HERE / "row-completion-pilot-run.json").read_text())
    state = json.loads((HERE / "row-completion-pilot-state.json").read_text())
    ledger = json.loads((HERE / "row-completion-ledger.json").read_text())
    require(run["status"] == state["status"] == ledger["status"] == "PROFILE_LIMIT",
            "unexpected historical terminal status")
    require(run["final_resource_guard_pass"] is True
            and run["worker_process"]["returncode"] == 0
            and run["worker_process"]["censor_reason"] is None,
            "historical campaign did not complete cleanly")
    require(run["worker_state"] == state and run["audited_cone_profiles"] == 128
            and state["verified_cone_profiles"] == state["cuts_added"] == 128
            and ledger["controller_rechecked_cones"] == 128,
            "historical audit counters disagree")
    require(run["source_manifest_sha256"] == PINS["row-completion-source.json"]
            and run["profile_stream_sha256"] == PINS["row-completion-pilot-profiles.jsonl"],
            "historical source or stream linkage disagrees")

    base_lines = (HERE / "row-completion-pilot-base.cnf").read_text().splitlines()
    require(instance["variables"] == 1188 and len(instance["clauses"]) == 4075,
            "unexpected structural model size")
    require(base_lines[0] == "p cnf 1188 4008"
            and base_lines[1:] == [" ".join(map(str, c)) + " 0"
                                   for c in instance["clauses"][:4008]],
            "new model changed a cached threshold or base clause")
    clauses = []
    with (HERE / "row-completion-pilot-profiles.jsonl").open("rb") as stream:
        for index, line in enumerate(stream, 1):
            require(line.endswith(b"\n"), "incomplete historical profile line")
            item = json.loads(line)
            verification = item["verification"]
            require(type(item["profile"]) is int and item["profile"] == index
                    and item["kind"] == "verified_cone"
                    and verification["status"] == "CONE_VERIFIED",
                    "historical profile is not a certified cone")
            specification = verification["clause_specification"]
            require(item["cut"]["specification"] == specification,
                    "historical clause specifications disagree")
            mapped = tuple(instance["thresholds"][part["rows"][0], part["rows"][1], part["minimum"]]
                           for part in specification)
            require(list(mapped) == item["cut"]["clause"]
                    and all(type(lit) is int and 1 <= abs(lit) <= 1188 for lit in mapped),
                    "cached cone literal meanings changed")
            clauses.append(mapped)
    require(len(clauses) == len(set(clauses)) == 128, "wrong historical cone count")
    replay_lines = (HERE / "row-completion-pilot-replay.cnf").read_text().splitlines()
    require(replay_lines == ["p cnf 1188 4136"] + base_lines[1:]
            + [" ".join(map(str, c)) + " 0" for c in clauses],
            "historical replay does not match its certified clauses")
    return {"clauses": clauses, "summary": {
        "status": "CACHED_CERTIFIED_PREMISES", "seed_cone_count": 128,
        "source_sha256": PINS, "prior_source_commit": "d8e0639",
        "prior_evidence_commit": "fc319d5", "old_support_arithmetic_replays": 0,
        "old_model_generations": 0, "literal_mapping_checks": 128,
        "prior_replay_text_matches": True, "base_prefix_matches": True,
        "scope": "Reuse of previously verified cone theorems by immutable identity; no new arithmetic certification."}}
