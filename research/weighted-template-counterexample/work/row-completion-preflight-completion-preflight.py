"""One bounded delta preflight for legal upward completion.

The frozen row-cone PASS is a prerequisite, not a program to run again.
This module defines checks only on import. run_preflight builds one strengthened
instance, checks the new nine-triple cut and five actual completion controls,
then writes one exclusive result. It makes no native solver call.

New actual completions are not assumed safe. A positive support is received
exactly and retained in strict_candidates while correctness status remains
PASS; the controller must promote that outcome and skip the pilot.
"""

from collections import Counter
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations
from pathlib import Path
import json
import time


HERE = Path(__file__).resolve().parent
DEPENDENCIES = {
    "row-completion.py": "fdabfff206255abdc083bbae369390f2a708c3526261bf7221adcc210014996c",
    "row-triple-cover.md": "daed7d284cac39e902b0c3da7ef07da61bd64aa62417f6b7a83ec7bad7c743c7",
    "row-triple-cover-review.md": "516305fff24ca480c3b470a4eb3f411695076bbdaf16494411a054187af8b7eb",
    "row-cone-model.py": "88cf97410882c9b0b1ffb5b5a217b63884c4a8074d429ad27f38c46b142653d9",
    "row-cone-certificate.py": "211fcd1813d8b1cee14f38c739e2076bb8642500916eef3d76060d25020a1702",
    "row-cone-preflight.py": "99217c729854b356b77f92f54cfb7d3f72afcc566bbe3f508802b419945627d3",
    "row-cone-preflight-result.json": "e04e052cc96501dc3b9faa19c64b20cd4e0559d51035b511b3bc4643146a7e10",
    "row-cone-preflight-run.json": "4ca38800bf42588d7062650a9499970708cfacd7e61f67dd4ff0b475a5fac029",
    "row-cone-source.json": "72494b93af964d9dc65721edef5cb7532db3e278efa720d8767a532a29c96959",
    "row-cone-pilot-profiles.jsonl": "bf599efb4167837a4149ac71b060318a02dc809e9239b6851b970c9e5210f16d",
    "row-cone-pilot-base.cnf": "ba0a8fcb58fc497ddc6a2ef14d1f5b1ca7e9c356e825199df3a7e81a845b81b8",
}
OLD_TRIPLES = ((2, 6, 9), (0, 8, 9), (0, 6, 11),
               (0, 7, 10), (1, 6, 10), (1, 7, 9),
               (1, 8, 11), (2, 7, 11), (2, 8, 10))


def digest(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def load(name, filename):
    spec = spec_from_file_location(name, HERE / filename)
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def literal(value, assignment):
    return assignment[abs(value)] if value > 0 else not assignment[abs(value)]


def holds(clauses, assignment):
    return all(any(literal(value, assignment) for value in clause) for clause in clauses)


def direct_matrix(pairs, primary):
    """Recount through a 12x12 symmetric link, not incremental row updates."""
    link = [[False] * 12 for _ in range(12)]
    for (i, j), value in zip(pairs, primary):
        link[i][j] = link[j][i] = value
    return [[sum(link[i][j] for i in range(3 * r, 3 * r + 3)
                 for j in range(3 * s, 3 * s + 3))
             for s in range(4)] for r in range(4)]


def actual_primary(value):
    return type(value) is list and len(value) == 78 and all(type(v) is bool for v in value)


def run_preflight(output):
    started = time.process_time()
    with Path(output).open("x", encoding="utf-8") as stream:
        for filename, expected in DEPENDENCIES.items():
            require(digest(HERE / filename) == expected, "changed dependency: " + filename)
        old_result = json.loads((HERE / "row-cone-preflight-result.json").read_text())
        old_run = json.loads((HERE / "row-cone-preflight-run.json").read_text())
        require(old_result["status"] == old_run["status"] == "PASS", "old preflight prerequisite failed")
        require(old_run["final_resource_guard_pass"] is True, "old preflight resource guard failed")
        require(old_run["result_sha256"] == DEPENDENCIES["row-cone-preflight-result.json"],
                "old result linkage mismatch")
        require(old_run["source_manifest_sha256"] == DEPENDENCIES["row-cone-source.json"],
                "old source linkage mismatch")
        require(old_result["source_sha256"] == DEPENDENCIES["row-cone-preflight.py"],
                "old prescribed source mismatch")
        helper = load("row_completion_delta_helper", "row-completion.py")
        model = load("row_completion_delta_model", "row-cone-model.py")
        checker = load("row_completion_delta_checker", "row-cone-certificate.py")
        instance = helper.formula()
        require(instance["variables"] == 1188 and len(instance["clauses"]) == 4008,
                "unexpected strengthened formula size")
        base_lines = (HERE / "row-cone-pilot-base.cnf").read_text().splitlines()
        require(base_lines[0] == "p cnf 1188 3963", "old base header changed")
        require(base_lines[1:] == [" ".join(map(str, clause)) + " 0"
                                  for clause in instance["clauses"][:3963]],
                "strengthening changed an old base clause")

        partition = Counter(pair for triple in OLD_TRIPLES for pair in combinations(triple, 2))
        expected_pairs = {(i, j) for r, s in ((0, 2), (0, 3), (2, 3))
                          for i in range(3 * r, 3 * r + 3) for j in range(3 * s, 3 * s + 3)}
        require(all(checker.old_edge(triple) for triple in OLD_TRIPLES), "new covering triple is not old")
        require(set(partition) == expected_pairs and all(count == 1 for count in partition.values()),
                "nine triples do not partition all 27 cross pairs")
        bounds = [(a, b, c) for a in range(1, 10) for b in range(1, 10)
                  for c in range(1, 10) if a + b + c == 19]
        expected_clauses = tuple((-instance["thresholds"][0, 2, a],
                                  -instance["thresholds"][0, 3, b],
                                  -instance["thresholds"][2, 3, c]) for a, b, c in bounds)
        require(len(bounds) == 45 and tuple(instance["clauses"][3963:]) == expected_clauses,
                "new clauses differ from the exact threshold specification")
        require(tuple(instance["completion_triple_clauses"]) == expected_clauses,
                "helper strengthening metadata mismatch")
        cut_records = []
        for counts in ((0, 0, 0), (6, 6, 6), (7, 6, 6), (7, 7, 7)):
            primary = [False] * 78
            for pair_rows, count in zip(((0, 2), (0, 3), (2, 3)), counts):
                indices = [index for index, (i, j) in enumerate(instance["pairs"])
                           if (i // 3, j // 3) == pair_rows]
                for index in indices[:count]:
                    primary[index] = True
            values = model.canonical(instance, primary)
            matrix = direct_matrix(instance["pairs"], primary)
            require((matrix[0][2], matrix[0][3], matrix[2][3]) == counts, "cut control mapping failed")
            for clause, minimum in zip(expected_clauses, bounds):
                expected = not all(value >= target for value, target in zip(counts, minimum))
                require(any(literal(lit, values) for lit in clause) == expected, "new clause truth mismatch")
            require(holds(expected_clauses, values) == (sum(counts) <= 18), "new triple boundary mismatch")
            cut_records.append({"cross_counts": list(counts), "sum": sum(counts),
                                "clauses_satisfied": sum(counts) <= 18})

        empty = [False] * 78
        cross02 = [i // 3 == 0 and j // 3 == 2 for i, j in instance["pairs"]]
        cross13 = [i // 3 == 1 and j // 3 == 3 for i, j in instance["pairs"]]
        hand_records = []
        hand_controls = (("empty_loop0", empty, (0, 0), True, None),
                         ("cross02_loop3", cross02, (3, 3), True, None),
                         ("cross13_loop0", cross13, (0, 0), True, None),
                         ("cross02_forbidden_loop0", cross02, (0, 0), False, (0, 0, 8)),
                         ("cross13_forbidden_loop3", cross13, (3, 3), False, (3, 3, 10)))
        for name, initial, pair, accepted, witness in hand_controls:
            trial = list(initial)
            trial[instance["pairs"].index(pair)] = True
            matrix = direct_matrix(instance["pairs"], trial)
            require(not helper.integer_guard_reasons(matrix), name + ": unexpected integer obstruction")
            values = model.canonical(instance, trial)
            require(holds(instance["clauses"], values) == accepted, name + ": hand legality mismatch")
            if witness is not None:
                require(checker.old_edge(witness), name + ": absent obstruction triple")
                require(all(trial[instance["pairs"].index(tuple(sorted(edge)))]
                            for edge in combinations(witness, 2)), name + ": incomplete obstruction link")
            hand_records.append({"name": name, "added_pair": list(pair), "accepted": accepted,
                                 "unit_score": sum(map(sum, matrix)), "old_edge_witness": witness})
        score_records = []
        for score in (79, 80):
            matrix = [[5] * 4 for _ in range(4)]
            for r, value in enumerate((5, 4, 4, 4) if score == 79 else (4, 4, 4, 4)):
                matrix[r][r] = value
            matrix[2][3] = matrix[3][2] = 6
            if score == 80:
                matrix[1][3] = matrix[3][1] = 6
            require(sum(map(sum, matrix)) == score, "score guard control malformed")
            expected = [] if score == 79 else [{"kind": "unit_score", "value": 80, "bound": 79}]
            reasons = helper.integer_guard_reasons(matrix)
            require(reasons == expected, "score guard boundary mismatch")
            score_records.append({"unit_score": score, "reasons": reasons})

        old_payload = (HERE / "row-cone-pilot-profiles.jsonl").read_bytes()
        old_profiles = [json.loads(line) for line in old_payload.splitlines()]
        require(old_payload.endswith(b"\n") and len(old_profiles) == 128, "old stream shape changed")
        require([item["profile"] for item in old_profiles] == list(range(1, 129)), "old stream order changed")
        prior_cuts = [tuple(item["cut"]["clause"]) for item in old_profiles]
        controls = (("empty", empty, []), ("cross02", cross02, []), ("cross13", cross13, []),
                    ("old_first", old_profiles[0]["certificate"]["primary"], []),
                    ("old_last", old_profiles[-1]["certificate"]["primary"], prior_cuts[:127]))
        control_records, strict_candidates = [], []
        canonical_checks = omitted_checks = 0
        positive_decoder_calls = receiver_calls = 0
        for name, primary, prefix in controls:
            require(actual_primary(primary), name + ": invalid initial primary")
            raw_values = model.canonical(instance, primary)
            require(model.checked_primary(instance, raw_values, prefix) == primary, name + ": initial CNF failed")
            canonical_checks += 1
            completed = helper.complete(instance, primary, extra_clauses=prefix)
            require(completed["schema"] == "row-completion-v1"
                    and completed["strategy"] == "lexicographic-greedy-upward-v1", name + ": wrong completion schema")
            final = completed["final_primary"]
            require(actual_primary(final) and completed["initial_primary"] == primary, name + ": primary provenance failed")
            additions = completed["accepted_additions"]
            require(all(type(i) is int and 0 <= i < 78 for i in additions)
                    and additions == sorted(set(additions)), name + ": invalid added indices")
            attempts = completed["attempts"]
            expected_indices = [i for i, value in enumerate(primary) if not value]
            require([a["index"] for a in attempts] == expected_indices
                    and all(type(a["index"]) is int and type(a["accepted"]) is bool for a in attempts),
                    name + ": invalid attempt order or types")
            require([a["index"] for a in attempts if a["accepted"]] == additions, name + ": inconsistent acceptance log")
            rebuilt = list(primary)
            for attempt in attempts:
                index = attempt["index"]
                require(attempt["pair"] == list(instance["pairs"][index]), name + ": attempt pair mismatch")
                trial = list(rebuilt)
                trial[index] = True
                trial_score = sum(map(sum, direct_matrix(instance["pairs"], trial)))
                require(type(attempt["trial_unit_score"]) is int
                        and attempt["trial_unit_score"] == trial_score, name + ": trial score mismatch")
                require(bool(attempt["reasons"]) != attempt["accepted"], name + ": reason/acceptance mismatch")
                if attempt["accepted"]:
                    values = model.canonical(instance, trial)
                    require(model.checked_primary(instance, values, prefix) == trial, name + ": accepted addition failed CNF")
                    canonical_checks += 1
                    rebuilt = trial
            require(rebuilt == final and all(not a or b for a, b in zip(primary, final)), name + ": upward replay failed")
            for field, expected in (("attempted_count", len(attempts)), ("accepted_count", len(additions)),
                                    ("rejected_count", len(attempts) - len(additions)),
                                    ("skipped_initial_true_count", sum(primary)), ("extra_clause_count", len(prefix)),
                                    ("canonical_audits", 2), ("per_addition_canonical_audits", 0)):
                require(type(completed[field]) is int and completed[field] == expected, name + ": counter mismatch " + field)
            initial_matrix = direct_matrix(instance["pairs"], primary)
            final_matrix = direct_matrix(instance["pairs"], final)
            require(completed["initial_row_matrix"] == initial_matrix
                    and completed["final_row_matrix"] == final_matrix, name + ": direct matrix mismatch")
            require(completed["initial_unit_score"] == sum(map(sum, initial_matrix))
                    and completed["final_unit_score"] == sum(map(sum, final_matrix)), name + ": final score mismatch")
            require(all(initial_matrix[r][s] <= final_matrix[r][s] for r in range(4) for s in range(4)),
                    name + ": row dominance failed")
            final_values = model.canonical(instance, final)
            require(model.checked_primary(instance, final_values, prefix) == final, name + ": final CNF failed")
            canonical_checks += 1
            omitted = []
            for index, chosen in enumerate(final):
                if chosen:
                    continue
                trial = list(final)
                trial[index] = True
                values = model.canonical(instance, trial)
                require(not (holds(instance["clauses"], values) and holds(prefix, values)),
                        name + ": completed link has a further feasible one-bit addition")
                omitted.append(index)
                omitted_checks += 1
            certificate = model.support_record(instance, final)
            item = {"name": name, "prior_cone_count": len(prefix), "completion": completed,
                    "omitted_addition_checks": omitted, "certificate": certificate}
            try:
                verified = checker.verify_certificate(certificate)
            except checker.PositiveSupportError as positive:
                positive_decoder_calls += 1
                received = model.strict_candidate(instance, final_values, prefix)
                receiver_calls += 1
                require(received is not None
                        and received["strict_extension"]["inspection"]["valid"]
                        and received["strict_extension"]["inspection"]["counterexample"],
                        name + ": positive support failed exact candidate reception")
                item.update({"kind": "positive_support", "verification": positive.details})
                strict_candidates.append({"control": name, "candidate": received})
            else:
                require(verified["status"] == "CONE_VERIFIED", name + ": independent cone check failed")
                clause = model.clause_above(instance, final_matrix)
                expected = tuple(instance["thresholds"][spec["rows"][0], spec["rows"][1], spec["minimum"]]
                                 for spec in verified["clause_specification"])
                require(clause == expected and not any(literal(lit, final_values) for lit in clause)
                        and not any(literal(lit, raw_values) for lit in clause), name + ": completed cone lost raw dominance")
                item.update({"kind": "verified_cone", "verification": verified, "clause": list(clause)})
            control_records.append(item)

        report = {"status": "PASS", "source_sha256": digest(__file__), "dependency_sha256": DEPENDENCIES,
                  "old_preflight_prerequisite": "PASS", "old_preflight_replays": 0,
                  "prior_certificate_replays": 0, "full_formula_generations": 1,
                  "cnf_variables": instance["variables"], "cnf_clauses": len(instance["clauses"]),
                  "new_covering_triples_checked": 9, "partitioned_cross_pairs": 27,
                  "strengthening_clauses": 45, "strengthening_control_records": cut_records,
                  "strengthening_clause_truth_checks": 4 * 45,
                  "hand_addition_controls": hand_records, "unit_score_guard_controls": score_records,
                  "completion_controls": control_records, "completion_calls": 5,
                  "accepted_step_and_endpoint_canonical_checks": canonical_checks,
                  "final_omitted_addition_checks": omitted_checks,
                  "strict_candidates": strict_candidates,
                  "positive_template_decoder_invocations": positive_decoder_calls,
                  "literal_receiver_invocations": receiver_calls,
                  "native_solver_instances": 0, "native_solve_calls": 0,
                  "native_proof_checker_invocations": 0,
                  "synthetic_scope": "Four threshold controls and two score-guard matrices are arithmetic fixtures, not legal candidate claims.",
                  "process_cpu_seconds_before_export": time.process_time() - started}
        json.dump(report, stream, indent=2)
        stream.write("\n")
        return report
