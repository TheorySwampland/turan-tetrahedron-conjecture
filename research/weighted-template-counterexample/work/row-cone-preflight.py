"""Prescribed bounded controls for the count model and independent cone checker.

Import performs no model generation, certificate check, or native work.
run_preflight exclusively reserves its result path, generates the model once,
and runs the fixed controls below. Its only native work is four tiny calls in
one Minisat22 context; it never asks SAT to solve the row-count model.
Abstract count/matrix controls are not legal candidate claims. The strict
positive decoder and literal receiver are not executed by this preflight.
"""

from copy import deepcopy
from hashlib import sha256
from importlib.metadata import version
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations, combinations_with_replacement
from pathlib import Path
import json
import time


HERE = Path(__file__).resolve().parent
DEPENDENCIES = {
    "row-cone-model.py": "88cf97410882c9b0b1ffb5b5a217b63884c4a8074d429ad27f38c46b142653d9",
    "row-cone-certificate.py": "211fcd1813d8b1cee14f38c739e2076bb8642500916eef3d76060d25020a1702",
}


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


def literal(lit, values):
    return values[abs(lit)] if lit > 0 else not values[abs(lit)]


def clauses_hold(clauses, values):
    return all(any(literal(lit, values) for lit in clause) for clause in clauses)


def unsigned(word, values):
    return sum(int(literal(lit, values)) * (2 ** bit) for bit, lit in enumerate(word))


def expected_counts(pairs, primary):
    """Expand to a 12x12 link first, independently of the producer's counts."""
    link = [[False] * 12 for _ in range(12)]
    for (i, j), chosen in zip(pairs, primary):
        link[i][j] = link[j][i] = chosen
    matrix = [[sum(link[i][j] for i in range(3 * r, 3 * r + 3)
                   for j in range(3 * s, 3 * s + 3))
               for s in range(4)] for r in range(4)]
    return matrix, link


def expected_cuts(matrix):
    """Direct integer expectations, without the model's cut predicate."""
    diagonal = [matrix[r][r] for r in range(4)]
    if any(value > 5 for value in diagonal) or sum(diagonal) > 17:
        return False
    if sum(sum(row) for row in matrix) > 79:
        return False
    if any(diagonal[r] + matrix[r][s] > 10 for r in range(4)
           for s in range(4) if r != s):
        return False
    for support in combinations(range(4), 3):
        bound = 21 if support == (0, 2, 3) else 18
        if sum(matrix[r][s] for r, s in combinations(support, 2)) > bound:
            return False
    return True


def rejected(call, error_type, label):
    try:
        call()
    except error_type as error:
        return {"name": label, "rejected": True, "reason": str(error)}
    raise AssertionError(label + " unexpectedly passed")


def zero_matrix():
    return [[0] * 4 for _ in range(4)]


def raw_primary(matrix, entries):
    return [bool((matrix[r][s] >> bit) & 1) for r, s in entries for bit in range(4)]


def run_preflight(output):
    """Run exactly the prescribed controls and export one exclusive JSON result."""
    started = time.process_time()
    with Path(output).open("x", encoding="utf-8") as stream:
        for filename, expected in DEPENDENCIES.items():
            require(digest(HERE / filename) == expected, "changed dependency: " + filename)
        model = load("row_cone_preflight_model", "row-cone-model.py")
        checker = load("row_cone_preflight_checker", "row-cone-certificate.py")
        candidate = model.base()
        old_edges = {tuple(edge) for edge in candidate["edges"]}
        old_edge_controls = 0
        for triple in combinations_with_replacement(range(12), 3):
            require(checker.old_edge(triple) == (triple in old_edges),
                    "independent old-edge predicate mismatch: " + str(triple))
            old_edge_controls += 1
        require(old_edge_controls == 364, "wrong old-edge predicate control count")
        illegal_link_rejection = rejected(
            lambda: checker.reconstruct_link([True] * 78),
            checker.CertificateError, "all_true_old_link")
        instance = model.formula()
        require(len(instance["pairs"]) == 78 and len(instance["legality"]) == 184,
                "original link model dimensions changed")
        require(len(instance["thresholds"]) == 74, "wrong threshold count")
        require(tuple(model.SUPPORTS) == tuple(checker.SUPPORTS), "support order mismatch")

        empty = [False] * 78
        cross02 = [i // 3 == 0 and j // 3 == 2 for i, j in instance["pairs"]]
        cross13 = [i // 3 == 1 and j // 3 == 3 for i, j in instance["pairs"]]
        clone = model.cofactor.original.clone_link(candidate, 0)
        controls = [("onehot_" + str(index), [i == index for i in range(78)])
                    for index in range(78)]
        controls += [("empty", empty), ("cross02", cross02), ("clone0", clone),
                     ("all_true", [True] * 78),
                     ("alternating", [i % 2 == 0 for i in range(78)])]
        primary_records = []
        checked_assignments = 0
        for name, primary in controls:
            matrix, link = expected_counts(instance["pairs"], primary)
            values = model.canonical(instance, primary)
            actual = [[unsigned(word, values) for word in row] for row in instance["counts"]]
            require(actual == matrix, name + ": ordered row count mismatch")
            require(model.reconstructed_matrix(instance, primary) == matrix,
                    name + ": reconstructed count mismatch")
            score = sum(sum(row) for row in matrix)
            require(unsigned(instance["score"], values) == score, name + ": score mismatch")
            for (r, s, minimum), gate in instance["thresholds"].items():
                require(literal(gate, values) == (matrix[r][s] >= minimum),
                        name + ": threshold mismatch")
            legal = all(not (link[a][b] and link[a][c] and link[b][c])
                        for a, b, c in candidate["edges"])
            expected = legal and expected_cuts(matrix)
            require(clauses_hold(instance["clauses"], values) == expected,
                    name + ": full CNF differs from direct legality and integer cuts")
            if expected:
                require(model.checked_primary(instance, values) == primary,
                        name + ": checked canonical assignment mismatch")
                checked_assignments += 1
            primary_records.append({"name": name, "unit_score": score,
                                    "legal": legal, "full_cnf_satisfied": expected})
        require(len(primary_records) == 83, "wrong primary control count")
        require(expected_counts(instance["pairs"], clone)[0] == [[5] * 4 for _ in range(4)],
                "clone matrix is not 5J")

        # The synthetic circuit receives ten independent unsigned words.
        # Its cut clauses are evaluated separately so rejecting controls need
        # not satisfy those clauses; gate clauses must hold in every control.
        raw = model.Circuit(40)
        counts, offset = [[None] * 4 for _ in range(4)], 1
        for r, s in model.ENTRIES:
            counts[r][s] = counts[s][r] = tuple(range(offset, offset + 4))
            offset += 4
        score = model.cofactor.sum_words(
            raw, [counts[r][r] for r in range(4)]
            + [(raw.false,) + counts[r][s] for r, s in model.PAIRS], 8)
        thresholds = model.threshold_literals(raw, counts)
        cuts = model.count_constraints(raw, counts, score)
        raw_controls = []
        for r, s in model.ENTRIES:
            for value in range(10):
                matrix = zero_matrix()
                matrix[r][s] = matrix[s][r] = value
                raw_controls.append((f"entry_{r}_{s}_{value}", matrix, None))
        for value in (5, 6):
            matrix = zero_matrix()
            matrix[0][0] = 5
            matrix[0][1] = matrix[1][0] = value
            raw_controls.append(("pair_" + str(5 + value), matrix, value == 5))
        for value in (6, 7):
            matrix = zero_matrix()
            for r, s in ((0, 1), (0, 2), (1, 2)):
                matrix[r][s] = matrix[s][r] = 6
            matrix[0][1] = matrix[1][0] = value
            raw_controls.append(("triple012_" + str(12 + value), matrix, value == 6))
        for value in (7, 8):
            matrix = zero_matrix()
            for r, s in ((0, 2), (0, 3), (2, 3)):
                matrix[r][s] = matrix[s][r] = 7
            matrix[0][2] = matrix[2][0] = value
            raw_controls.append(("triple023_" + str(14 + value), matrix, value == 7))
        for diagonal in ((5, 4, 4, 4), (5, 5, 4, 4)):
            matrix = zero_matrix()
            for r, value in enumerate(diagonal):
                matrix[r][r] = value
            raw_controls.append(("diagonal_" + str(sum(diagonal)), matrix, sum(diagonal) == 17))
        for target in (79, 80):
            matrix = [[5] * 4 for _ in range(4)]
            for r, value in enumerate((5, 4, 4, 4) if target == 79 else (4, 4, 4, 4)):
                matrix[r][r] = value
            matrix[2][3] = matrix[3][2] = 6
            if target == 80:
                matrix[1][3] = matrix[3][1] = 6
            require(sum(map(sum, matrix)) == target, "mis-specified score boundary")
            raw_controls.append(("score_" + str(target), matrix, target == 79))
        raw_records = []
        for name, matrix, prescribed in raw_controls:
            values = raw.evaluate(raw_primary(matrix, model.ENTRIES))
            require(clauses_hold(raw.clauses, values), name + ": gate CNF failure")
            require([[unsigned(word, values) for word in row] for row in counts] == matrix,
                    name + ": raw matrix mapping failure")
            require(unsigned(score, values) == sum(map(sum, matrix)), name + ": raw score failure")
            for (r, s, minimum), gate in thresholds.items():
                require(literal(gate, values) == (matrix[r][s] >= minimum),
                        name + ": raw threshold mismatch")
            expected = expected_cuts(matrix)
            require(clauses_hold(cuts, values) == expected, name + ": cut mismatch")
            if prescribed is not None:
                require(expected == prescribed, name + ": incorrect boundary expectation")
            raw_records.append({"name": name, "cuts_satisfied": expected})
        require(len(raw_records) == 110, "wrong raw count control count")

        cone_records, dominance_records = [], []
        certificates = {}
        for name, primary in (("empty", empty), ("cross02", cross02), ("cross13", cross13)):
            values = model.canonical(instance, primary)
            require(model.checked_primary(instance, values) == primary, name + ": invalid anchor CNF")
            certificate = model.support_record(instance, primary)
            verified = checker.verify_certificate(certificate)
            require(verified["status"] == "CONE_VERIFIED", name + ": cone verification failed")
            certificates[name] = certificate
            clause = model.clause_above(instance, certificate["row_matrix"])
            expected_clause = tuple(instance["thresholds"][item["rows"][0], item["rows"][1], item["minimum"]]
                                    for item in verified["clause_specification"])
            require(clause == expected_clause, name + ": independent clause mapping mismatch")
            require(not any(literal(lit, values) for lit in clause), name + ": anchor not removed")
            cone_records.append({"name": name, "certificate": certificate,
                                 "verification": verified, "clause": list(clause)})
            anchor = certificate["row_matrix"]
            above = deepcopy(anchor)
            above[0][0] += 1
            raw_clause = model.clause_above({"thresholds": thresholds}, anchor)
            for relation, matrix in (("down", zero_matrix()), ("equal", anchor), ("up", above)):
                raw_values = raw.evaluate(raw_primary(matrix, model.ENTRIES))
                actual = any(literal(lit, raw_values) for lit in raw_clause)
                expected = any(matrix[r][s] > anchor[r][s] for r, s in model.ENTRIES)
                require(actual == expected == (relation == "up"), name + ": dominance mismatch")
                dominance_records.append({"anchor": name, "relation": relation,
                                          "clause_satisfied": actual})

        assignment = model.canonical(instance, cross02)
        signed = [index if assignment[index] else -index for index in range(1, instance["variables"] + 1)]
        require(model.checked_primary(instance, signed) == cross02, "signed SAT assignment mismatch")
        missing = dict(assignment)
        missing.pop(instance["variables"])
        wrong = dict(assignment)
        wrong[instance["circuit"].true] = False
        assignment_rejections = [
            rejected(lambda: model.checked_primary(instance, missing), ValueError, "missing_assignment"),
            rejected(lambda: model.checked_primary(instance, signed + [signed[0]]), ValueError, "duplicate_literal"),
            rejected(lambda: model.checked_primary(instance, wrong), ValueError, "wrong_constant"),
            rejected(lambda: model.checked_primary(instance, assignment, [cone_records[1]["clause"]]),
                     ValueError, "violated_extra_cone"),
        ]
        corruptions = []
        for kind in ("determinant", "matrix", "primary", "schema", "accepted_type"):
            damaged = deepcopy(certificates["empty"])
            if kind == "determinant":
                damaged["support_records"][0]["determinant"] += 1
            elif kind == "matrix":
                damaged["row_matrix"][0][0] += 1
            elif kind == "primary":
                damaged["primary"][0] = True
            elif kind == "schema":
                damaged["schema"] = "row-cone-invalid"
            else:
                damaged["support_records"][0]["accepted"] = 0
            corruptions.append(rejected(lambda: checker.verify_certificate(damaged),
                                        checker.CertificateError, kind))
        clone_record = deepcopy(certificates["empty"])
        clone_record.update(primary=list(clone), row_matrix=[[5] * 4 for _ in range(4)], unit_score=80)
        scope_rejections = [
            rejected(lambda: model.support_record(instance, clone), ValueError, "producer_clone80"),
            rejected(lambda: checker.verify_certificate(clone_record), checker.CertificateError, "checker_clone80"),
        ]
        require("unit_score" in scope_rejections[1]["reason"], "clone rejection did not check score scope")

        gaussian_records = []
        matrices = [
            ("identity", [[int(r == s) for s in range(4)] for r in range(4)], 1, [1] * 4, False),
            ("negative_determinant", [[2 * int(r == s) - 1 for s in range(4)] for r in range(4)],
             -16, [8] * 4, True),
            ("singular_nonzero_adjugate", [[1 - 4 * int(r == s) for s in range(4)] for r in range(4)],
             0, [-64] * 4, False),
        ]
        for name, matrix, det, sums, accepted in matrices:
            expected = {"determinant": det, "adjugate_row_sum": sums, "accepted": accepted}
            require(checker.support_oracle(matrix) == expected, name + ": Gaussian oracle mismatch")
            require(model.cofactor.integer_oracle(matrix) == (det, sums, accepted),
                    name + ": Leibniz/Cramer oracle mismatch")
            gaussian_records.append({"name": name, "matrix": matrix, **expected})

        # Four prescribed backend calls; none contains a row-model clause.
        from pysat.solvers import Minisat22
        calibration = []
        with Minisat22(bootstrap_with=[[1, 2]]) as solver:
            calibration.append(solver.solve())
            require(calibration[-1] is True, "calibration initial SAT failed")
            solver.add_clause([-1])
            calibration.append(solver.solve())
            require(calibration[-1] is True, "calibration incremental SAT failed")
            answer = solver.get_model()
            require(-1 in answer and 2 in answer, "calibration incremental model is wrong")
            solver.add_clause([-2])
            calibration.append(solver.solve())
            require(calibration[-1] is False, "calibration incremental UNSAT failed")
            calibration.append(solver.solve())
            require(calibration[-1] is False, "calibration retained UNSAT failed")

        report = {
            "status": "PASS", "source_sha256": digest(__file__),
            "dependency_sha256": DEPENDENCIES, "model_dependency_sha256": model.DEPENDENCIES,
            "full_formula_generations": 1, "cnf_variables": instance["variables"],
            "cnf_clauses": len(instance["clauses"]), "circuit_gates": len(instance["circuit"].gates),
            "primary_variables": 78, "legality_clauses": 184, "threshold_literals": 74,
            "old_edge_predicate_controls": old_edge_controls,
            "illegal_link_rejection_controls": 1, "illegal_link_rejection": illegal_link_rejection,
            "primary_count_controls": 83, "primary_threshold_checks": 83 * 74,
            "valid_canonical_assignment_checks": checked_assignments,
            "primary_control_records": primary_records,
            "raw_count_controls": 110, "raw_threshold_checks": 110 * 74,
            "raw_control_records": raw_records, "cone_certificates": cone_records,
            "dominance_controls": dominance_records, "assignment_rejections": assignment_rejections,
            "certificate_corruption_rejections": corruptions, "scope_rejections": scope_rejections,
            "gaussian_controls": gaussian_records,
            "native_solver_instances": 1, "native_solve_calls": 4,
            "native_proof_checker_invocations": 0, "full_model_sat_calls": 0,
            "backend": "Minisat22", "backend_calibration": calibration,
            "python_sat_version": version("python-sat"), "six_version": version("six"),
            "literal_receiver_objects": 0, "positive_sat_decoder_executions": 0,
            "fixture_scope": "Raw count and Gaussian matrices are arithmetic controls, not legal candidates.",
            "process_cpu_seconds_before_export": time.process_time() - started,
        }
        json.dump(report, stream, indent=2)
        stream.write("\n")
        return report
