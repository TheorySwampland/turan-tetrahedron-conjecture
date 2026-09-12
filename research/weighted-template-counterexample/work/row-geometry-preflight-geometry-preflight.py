"""Prescribed delta controls for geometry clauses and cached cone reuse.

No work is executed on import. The preceding passing completion preflight is
a pinned premise, not a program to rerun. Synthetic controls assign only the
already-validated signed threshold meanings; they are not legal links.
Seven actual compatibility controls reuse known final anchors and perform
no support arithmetic, positive decoding, or omitted-bit maximality suite.
"""

from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations
from pathlib import Path
import json
import time


HERE = Path(__file__).resolve().parent
DEPENDENCIES = {
    "row-geometry-model.py": "1d7ad19fe17ec0bb27bd2c12205d4625a7bdfc0cb99bcb725a6941c0b1bf9a60",
    "row-geometry-history.py": "8e00c42a9bc6a1286a43ee98406526b2f1f83cb4122913e1ebaa5ca2877ef0eb",
    "row-completion.py": "fdabfff206255abdc083bbae369390f2a708c3526261bf7221adcc210014996c",
    "row-cone-model.py": "88cf97410882c9b0b1ffb5b5a217b63884c4a8074d429ad27f38c46b142653d9",
    "row-cone-certificate.py": "211fcd1813d8b1cee14f38c739e2076bb8642500916eef3d76060d25020a1702",
    "row-count-geometry.md": "1e89fa32c3a1c9ec2db0c1ff499108f99a3af5e329eb2d74c39dd81e6ee91547",
    "row-count-geometry-review.md": "5928691179d59c256ff4e9a1b93f6ddaebd82a166c454fa0ae07983eda1ebef6",
    "row-completion-preflight.py": "87bf82c3022009868236bc88e1f278b2de28a87910e9fe245afa2b513ed7dc75",
    "row-completion-preflight-result.json": "ce3908a9d7ea6cbdf936337249757f025aec696f6d939a2b859291e6e5ab8b82",
    "row-completion-preflight-run.json": "7dc89eff299a42822a19b472dded2b425c2b104b2893b592ea5ce87576527be0",
    "row-completion-source.json": "8c3f8967e9bafd00bc5e219ed27a6b3d8b2d3e984193165681f2c2c9e82b65df",
    "row-completion-source-review.md": "2a728e7aa79a377cac0fb076d2344fb267d1eef8c269b101591ead0f7573e0c9",
    "row-completion-ledger.json": "a8fbe3051851497d15f5d34704eec8381610bc9682fc15d300172de0e92d9f72",
    "row-completion-pilot-profiles.jsonl": "e2480669b3d76d0f9b8fb3d845d2a08f3ff974e9798278e38d5b24819e5feecf",
    "row-completion-pilot-base.cnf": "b4c921a12bd2ecc7bf57c4710d8ee6ba120fe9b8f510dfeecb4f4186395eeb7d",
    "row-completion-pilot-replay.cnf": "a4129e9763a10deb3be2773111b51120eaf6eb1fae4ea71e10cf5816eb9d683c",
    "row-cone-pilot-profiles.jsonl": "bf599efb4167837a4149ac71b060318a02dc809e9239b6851b970c9e5210f16d",
}


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def digest(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def load(name, filename):
    spec = spec_from_file_location(name, HERE / filename)
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def literal(lit, values):
    return values[abs(lit)] if lit > 0 else not values[abs(lit)]


def holds(clauses, values):
    return all(any(literal(lit, values) for lit in clause) for clause in clauses)


def direct_matrix(pairs, primary):
    """Recount through the 12x12 symmetric link, independently of the helper."""
    link = [[False] * 12 for _ in range(12)]
    for (i, j), value in zip(pairs, primary):
        link[i][j] = link[j][i] = value
    return [[sum(link[i][j] for i in range(3 * r, 3 * r + 3)
                 for j in range(3 * s, 3 * s + 3))
             for s in range(4)] for r in range(4)]


def actual_primary(primary):
    return type(primary) is list and len(primary) == 78 and all(type(v) is bool for v in primary)


def threshold_values(instance, matrix):
    """Synthetic semantic assignment only; it is not a full SAT assignment."""
    values = {}
    for (r, s, minimum), lit in instance["thresholds"].items():
        predicate = matrix[r][s] >= minimum
        value = predicate if lit > 0 else not predicate
        require(abs(lit) not in values or values[abs(lit)] == value,
                "inconsistent aliased threshold semantics")
        values[abs(lit)] = value
    return values


def expected_geometry(instance):
    thresholds = instance["thresholds"]
    clauses, specification = [], []
    for r, s in combinations(range(4), 2):
        for cross_minimum, forbidden_sum in ((7, 5), (8, 2), (9, 1)):
            for upper_diagonal in range(forbidden_sum + 1):
                lower_diagonal = forbidden_sum - upper_diagonal
                clause = [-thresholds[r, s, cross_minimum]]
                if upper_diagonal:
                    clause.append(-thresholds[r, r, upper_diagonal])
                if lower_diagonal:
                    clause.append(-thresholds[s, s, lower_diagonal])
                clauses.append(tuple(clause))
                specification.append((r, s, cross_minimum, upper_diagonal, lower_diagonal))
    star_spec = ((0, 0, 4), (1, 1, 4), (2, 2, 4),
                 (0, 1, 6), (0, 2, 6), (1, 2, 5))
    star = tuple(-thresholds[key] for key in star_spec)
    return tuple(clauses), tuple(specification), star, star_spec


def stream_records(filename):
    payload = (HERE / filename).read_bytes()
    records = [json.loads(line) for line in payload.splitlines()]
    require(payload.endswith(b"\n") and len(records) == 128, "historical stream shape changed")
    require([item["profile"] for item in records] == list(range(1, 129)),
            "historical profile order changed")
    return records


def run_preflight(output):
    started = time.process_time()
    with Path(output).open("x", encoding="utf-8") as stream:
        for filename, expected in DEPENDENCIES.items():
            require(digest(HERE / filename) == expected, "changed dependency: " + filename)
        old_result = json.loads((HERE / "row-completion-preflight-result.json").read_text())
        old_run = json.loads((HERE / "row-completion-preflight-run.json").read_text())
        require(old_result["status"] == old_run["status"] == "PASS", "old preflight is not PASS")
        require(old_run["final_resource_guard_pass"] is True, "old resource guard failed")
        require(old_run["result_sha256"] == DEPENDENCIES["row-completion-preflight-result.json"]
                and old_run["source_manifest_sha256"] == DEPENDENCIES["row-completion-source.json"]
                and old_result["source_sha256"] == DEPENDENCIES["row-completion-preflight.py"],
                "old preflight source/result linkage changed")
        geometry = load("row_geometry_delta_model", "row-geometry-model.py")
        history = load("row_geometry_delta_history", "row-geometry-history.py")
        model = load("row_geometry_delta_frozen_model", "row-cone-model.py")
        instance = geometry.formula()
        require(instance["variables"] == 1188 and len(instance["clauses"]) == 4075,
                "unexpected strengthened formula size")
        old_base = (HERE / "row-completion-pilot-base.cnf").read_text().splitlines()
        require(old_base[0] == "p cnf 1188 4008", "historical base header changed")
        require(old_base[1:] == [" ".join(map(str, clause)) + " 0"
                                for clause in instance["clauses"][:4008]],
                "a retained base clause changed")
        pair_clauses, pair_specs, star_clause, star_spec = expected_geometry(instance)
        clauses = pair_clauses + (star_clause,)
        require(len(pair_clauses) == 66 and tuple(instance["clauses"][4008:]) == clauses,
                "new suffix differs from the independent 67-clause specification")
        require(tuple(instance["geometry_pair_clauses"]) == pair_clauses
                and tuple(instance["geometry_star_clause"]) == star_clause
                and tuple(instance["geometry_clauses"]) == clauses,
                "geometry clause metadata mismatch")

        pair_controls = []
        for index, (r, s, cross, a, c) in enumerate(pair_specs):
            lowered = (a - 1, c) if a else (a, c - 1)
            for variant, b, ar, cs, expected_failures in (
                    ("cross_below", cross - 1, a, c, []),
                    ("diagonal_below", cross, *lowered, []),
                    ("minimal_violation", cross, a, c, [index])):
                matrix = [[0] * 4 for _ in range(4)]
                matrix[r][r], matrix[s][s] = ar, cs
                matrix[r][s] = matrix[s][r] = b
                values = threshold_values(instance, matrix)
                failures = [j for j, clause in enumerate(clauses)
                            if not any(literal(lit, values) for lit in clause)]
                require(failures == expected_failures, "pair boundary/index/sign mismatch")
                expected_reasons = ([] if not expected_failures else
                                    [{"kind": "joint_pair", "rows": [r, s],
                                      "cross_value": b, "cross_minimum": cross,
                                      "diagonal_sum": ar + cs, "bound": a + c - 1}])
                require(geometry.structural_reasons(matrix) == expected_reasons,
                        "direct pair predicate disagrees with its independent boundary oracle")
                pair_controls.append({"clause_index": index, "rows": [r, s],
                                      "variant": variant, "cross": b, "diagonals": [ar, cs],
                                      "failed_clause_indices": failures})
        star_controls = []
        for lowered_index in (None, *range(6)):
            matrix = [[0] * 4 for _ in range(4)]
            for index, (r, s, minimum) in enumerate(star_spec):
                matrix[r][s] = matrix[s][r] = minimum - (index == lowered_index)
            values = threshold_values(instance, matrix)
            failures = [j for j, clause in enumerate(clauses)
                        if not any(literal(lit, values) for lit in clause)]
            require(failures == ([66] if lowered_index is None else []),
                    "star premise boundary/index/sign mismatch")
            expected_reasons = ([] if lowered_index is not None else
                                [{"kind": "star_012", "values": [4, 4, 4, 6, 6, 5],
                                  "minimum": [4, 4, 4, 6, 6, 5]}])
            require(geometry.structural_reasons(matrix) == expected_reasons,
                    "direct star predicate disagrees with its independent boundary oracle")
            star_controls.append({"lowered_premise": lowered_index, "row_matrix": matrix,
                                  "failed_clause_indices": failures})
        require(len(pair_controls) == 198 and len(star_controls) == 7, "control scope changed")

        retained = history.load_history(instance)
        profiles = stream_records("row-completion-pilot-profiles.jsonl")
        seed_clauses = tuple(tuple(item["cut"]["clause"]) for item in profiles)
        require(tuple(tuple(clause) for clause in retained["clauses"]) == seed_clauses,
                "history loader returned different seed clauses")
        for record, clause in zip(profiles, seed_clauses):
            require(record["kind"] == "verified_cone"
                    and record["verification"]["status"] == "CONE_VERIFIED", "unverified historical premise")
            expected = tuple(instance["thresholds"][item["rows"][0], item["rows"][1], item["minimum"]]
                             for item in record["verification"]["clause_specification"])
            require(expected == clause, "historical cone threshold mapping changed")
        old_replay = (HERE / "row-completion-pilot-replay.cnf").read_text().splitlines()
        require(old_replay[0] == "p cnf 1188 4136" and old_replay[1:4009] == old_base[1:]
                and old_replay[4009:] == [" ".join(map(str, clause)) + " 0" for clause in seed_clauses],
                "historical replay does not equal retained base plus 128 cuts")
        original_profiles = stream_records("row-cone-pilot-profiles.jsonl")
        original_cuts = [tuple(item["cut"]["clause"]) for item in original_profiles]
        require(len(old_result["completion_controls"]) == 5, "historical control count changed")
        controls = []
        for record in old_result["completion_controls"]:
            require(record["kind"] == "verified_cone"
                    and record["verification"]["status"] == "CONE_VERIFIED", "old final is not certified")
            count = record["prior_cone_count"]
            require(type(count) is int and count in (0, 127), "unexpected old control prefix")
            final = record["completion"]["final_primary"]
            controls.append(("retained_final_" + record["name"], final, final,
                             original_cuts[:count], None, record["certificate"]))
        for index in (0, 127):
            record = profiles[index]
            controls.append(("prior_pilot_raw_" + str(index + 1),
                             record["completion"]["initial_primary"], record["completion"]["final_primary"],
                             list(seed_clauses[:index]), record["completion"], record["certificate"]))

        actual_controls = []
        for name, initial, expected_final, prefix, expected_record, certificate in controls:
            require(actual_primary(initial) and actual_primary(expected_final), "historical primary type changed")
            initial_values = model.canonical(instance, initial)
            require(model.checked_primary(instance, initial_values, prefix) == initial,
                    name + ": initial full CNF failed")
            completed = geometry.complete(instance, initial, extra_clauses=prefix)
            require(completed["initial_primary"] == initial and completed["final_primary"] == expected_final,
                    name + ": known completion changed")
            if expected_record is None:
                require(completed["accepted_additions"] == [] and completed["accepted_count"] == 0,
                        name + ": retained maximal final gained an addition")
            else:
                require(completed == expected_record, name + ": deterministic historical record changed")
            additions = completed["accepted_additions"]
            require(all(type(index) is int and 0 <= index < 78 for index in additions)
                    and additions == sorted(set(additions)), name + ": addition indices malformed")
            rebuilt = list(initial)
            for index in additions:
                require(not rebuilt[index], name + ": added an already selected bit")
                rebuilt[index] = True
            require(rebuilt == expected_final, name + ": addition provenance failed")
            initial_matrix = direct_matrix(instance["pairs"], initial)
            final_matrix = direct_matrix(instance["pairs"], expected_final)
            require(completed["initial_row_matrix"] == initial_matrix
                    and completed["final_row_matrix"] == final_matrix
                    and completed["initial_unit_score"] == sum(map(sum, initial_matrix))
                    and completed["final_unit_score"] == sum(map(sum, final_matrix)),
                    name + ": independently recounted matrix/score mismatch")
            require(all(initial_matrix[r][s] <= final_matrix[r][s] for r in range(4) for s in range(4)),
                    name + ": completion failed upward dominance")
            require(certificate["primary"] == expected_final and certificate["row_matrix"] == final_matrix,
                    name + ": cached certificate identifies a different final anchor")
            final_values = model.canonical(instance, expected_final)
            require(model.checked_primary(instance, final_values, prefix) == expected_final
                    and holds(clauses, final_values), name + ": final strengthened CNF failed")
            actual_controls.append({"name": name, "prior_cone_count": len(prefix),
                                    "completion": completed, "cached_certificate_reused": True})

        report = {"status": "PASS", "source_sha256": digest(__file__), "dependency_sha256": DEPENDENCIES,
                  "old_preflight_prerequisite": "PASS", "old_preflight_replays": 0,
                  "full_formula_generations": 1, "cnf_variables": 1188, "cnf_clauses": 4075,
                  "unchanged_prefix_clauses": 4008, "new_pair_clauses": 66, "new_star_clauses": 1,
                  "synthetic_pair_controls": pair_controls, "synthetic_star_controls": star_controls,
                  "synthetic_clause_truth_checks": (198 + 7) * 67,
                  "structural_predicate_boundary_checks": 198 + 7,
                  "synthetic_scope": "Signed threshold semantics only; no legal-candidate or full-CNF claim.",
                  "history_loader_calls": 1, "history": retained["summary"], "historical_seed_clauses": 128,
                  "historical_seed_threshold_mappings_checked": 128,
                  "historical_replay_clause_count": 4136, "warm_start_clause_count": 4203,
                  "completion_calls": 7, "retained_final_noop_controls": 5,
                  "historical_raw_completion_controls": 2, "completion_controls": actual_controls,
                  "independent_endpoint_canonical_checks": 14,
                  "old_omitted_addition_checks": 0, "support_arithmetic_checker_calls": 0,
                  "historical_cone_certificate_replays": 0,
                  "strict_candidates": [], "positive_template_decoder_invocations": 0,
                  "literal_receiver_invocations": 0, "native_solver_instances": 0,
                  "native_solve_calls": 0, "native_proof_checker_invocations": 0,
                  "process_cpu_seconds_before_export": time.process_time() - started}
        json.dump(report, stream, indent=2)
        stream.write("\n")
        return report
