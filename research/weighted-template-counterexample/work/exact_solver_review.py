"""Independent small-instance audit of the fixed-weight SAT encoding.

Enumerates every template through four labels. It computes score coefficients
by ordered triples, checks legality by all four-label multisets, and compares
native SAT answers with the resulting exact optima. No third-party Python
package is required. Temporary solver artifacts are discarded automatically.
"""

from __future__ import annotations

import argparse
import gzip
import hashlib
import itertools
import json
from pathlib import Path
import random
import shutil
import subprocess
import tempfile
import time

import exact_solver


def direct_data(m: int) -> tuple[list[tuple[int, ...]], list[int], list[int]]:
    edges = sorted(set(tuple(sorted(x)) for x in itertools.product(range(m), repeat=3)
                       if len(set(x)) > 1))
    index = {edge: i for i, edge in enumerate(edges)}
    forbidden = set()
    for labels in itertools.combinations_with_replacement(range(m), 4):
        faces = [tuple(labels[j] for j in range(4) if j != i) for i in range(4)]
        if all(face in index for face in faces):
            forbidden.add(sum(1 << index[face] for face in set(faces)))
    legal = [mask for mask in range(1 << len(edges))
             if all(mask & f != f for f in forbidden)]
    return edges, sorted(forbidden), legal


def ordered_coefficients(edges: list[tuple[int, ...]], weights: list[int]) -> list[int]:
    index = {edge: i for i, edge in enumerate(edges)}
    coefficients = [0] * len(edges)
    for a, b, c in itertools.product(range(len(weights)), repeat=3):
        edge = tuple(sorted((a, b, c)))
        if edge in index:
            coefficients[index[edge]] += weights[a] * weights[b] * weights[c]
    return coefficients


def score(mask: int, coefficients: list[int]) -> int:
    return sum(c for i, c in enumerate(coefficients) if (mask >> i) & 1)


def least_totalizer_extension(formula: dict, edge_mask: int) -> bool:
    """Decide the Horn auxiliary constraints after fixing all edge variables."""
    edge_count = len(formula["edges"])
    values = [False] + [bool((edge_mask >> i) & 1) for i in range(edge_count)]
    values.extend([False] * (formula["variables"] - edge_count))
    score_clauses = formula["clauses"][formula["legality_clauses"]:]
    # Every implication is emitted after its child implications; the resulting
    # least auxiliary assignment is therefore obtained in one forward pass.
    for clause in score_clauses:
        if any(values[abs(lit)] == (lit > 0) for lit in clause):
            continue
        outputs = [lit for lit in clause if lit > edge_count]
        assert len(outputs) <= 1
        if not outputs:
            return False
        values[outputs[0]] = True
    return all(any(values[abs(lit)] == (lit > 0) for lit in clause)
               for clause in score_clauses)


def symmetry_respected(weights: list[int], edges: list[tuple[int, ...]], mask: int,
                       outdegrees: list[int] | None = None) -> bool:
    index = {edge: i for i, edge in enumerate(edges)}
    vector = tuple((mask >> i) & 1 for i in range(len(edges)))
    for a, b in itertools.combinations(range(len(weights)), 2):
        if weights[a] != weights[b]:
            continue
        if outdegrees is not None and outdegrees[a] != outdegrees[b]:
            continue
        permutation = list(range(len(weights)))
        permutation[a], permutation[b] = b, a
        image = tuple((mask >> index[tuple(sorted(permutation[i] for i in edge))]) & 1
                      for edge in edges)
        if vector > image:
            return False
    return True


def audit_certificate(path: Path) -> dict:
    result = json.loads(path.read_text())
    formula = exact_solver.build_formula(result["weights"], result["minimum_K"], result.get("symmetry", False),
                                         result.get("distinct_only", False), result.get("outdegrees"))
    cnf_bytes = (f"p cnf {formula['variables']} {len(formula['clauses'])}\n" + "".join(
        " ".join(map(str, clause)) + " 0\n" for clause in formula["clauses"])).encode()
    cnf = path.parent / result["cnf"]
    assert cnf_bytes == cnf.read_bytes()
    assert hashlib.sha256(cnf_bytes).hexdigest() == result["cnf_sha256"]
    raw_proof = gzip.decompress((path.parent / result["proof"]).read_bytes())
    expected_digest = result.get("retained_proof_sha256", result["proof_sha256"])
    assert hashlib.sha256(raw_proof).hexdigest() == expected_digest
    checker = shutil.which("drat-trim")
    if checker is None:
        raise SystemExit("drat-trim is required")
    with tempfile.TemporaryDirectory(prefix="weighted-template-proof-review-") as directory:
        proof = Path(directory) / "retained.drat"
        proof.write_bytes(raw_proof)
        process = subprocess.run([checker, str(cnf), str(proof), "-t", "20"], text=True,
                                 stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=25)
        assert process.returncode == 0 and "s VERIFIED" in process.stdout, process.stdout
    candidate = result["baseline"]["template"]
    edges = {tuple(e) for e in candidate["edges"]}
    assert candidate["weights"] == result["weights"]
    for labels in itertools.combinations_with_replacement(range(len(result["weights"])), 4):
        assert any(tuple(labels[j] for j in range(4) if j != i) not in edges for i in range(4))
    independent_k = sum(result["weights"][a] * result["weights"][b] * result["weights"][c]
                        for a, b, c in itertools.product(range(len(result["weights"])), repeat=3)
                        if tuple(sorted((a, b, c))) in edges)
    assert independent_k == result["baseline"]["reception"]["K"]
    return {"manifest": str(path), "formula_regenerated": True, "retained_proof_verified": True,
            "cnf_sha256": result["cnf_sha256"], "retained_proof_sha256": expected_digest,
            "baseline_K": independent_k}


def audit_degrees() -> dict:
    """Compare exact outdegree branches and their symmetries with enumeration."""
    profiles = [([1], [0]), ([1, 1], [0, 0]), ([1, 1], [1, 0]),
                ([1, 1], [1, 1]), ([1, 1, 1], [1, 1, 1]),
                ([1, 1, 1], [2, 0, 0]), ([1, 2, 1], [1, 0, 1]),
                ([1, 1, 1, 1], [1, 1, 1, 1]),
                ([1, 1, 1, 1], [2, 2, 1, 1]),
                ([1, 1, 1, 1], [3, 0, 0, 0]),
                ([0, 1, 1, 2], [1, 1, 0, 0])]
    data = {m: direct_data(m) for m in range(1, 5)}
    solver = shutil.which("cadical")
    assert solver is not None
    rng = random.Random(117406)
    cases = assignments = 0
    with tempfile.TemporaryDirectory(prefix="weighted-template-degree-review-") as directory:
        cnf = Path(directory) / "degree.cnf"
        for weights, prescribed in profiles:
            edges, _, legal = data[len(weights)]
            coefficients = ordered_coefficients(edges, weights)

            def matches(mask: int) -> bool:
                observed = [0] * len(weights)
                for i, edge in enumerate(edges):
                    if ((mask >> i) & 1) and len(set(edge)) == 2:
                        repeated = next(v for v in set(edge) if edge.count(v) == 2)
                        observed[repeated] += 1
                return observed == prescribed

            restricted = [mask for mask in legal if matches(mask)]
            optimum = max((score(mask, coefficients) for mask in restricted), default=None)
            thresholds = [-1, 0, 1] if optimum is None else sorted({0, optimum, optimum + 1})
            for symmetry in (False, True):
                for minimum in thresholds:
                    formula = exact_solver.build_formula(weights, minimum, symmetry=symmetry,
                                                         outdegrees=prescribed)
                    masks = range(1 << len(edges)) if len(weights) <= 3 else sorted(
                        {0, (1 << len(edges)) - 1} | {rng.randrange(1 << len(edges)) for _ in range(128)})
                    for mask in masks:
                        expected_assignment = matches(mask) and score(mask, coefficients) >= minimum and (
                            not symmetry or symmetry_respected(weights, edges, mask, prescribed))
                        assert least_totalizer_extension(formula, mask) == expected_assignment
                        assignments += 1
                    with cnf.open("w") as output:
                        output.write(f"p cnf {formula['variables']} {len(formula['clauses'])}\n")
                        for clause in formula["clauses"]:
                            output.write(" ".join(map(str, clause)) + " 0\n")
                    process = subprocess.run([solver, "-t", "5", str(cnf)], stdout=subprocess.PIPE,
                                             stderr=subprocess.STDOUT, timeout=10)
                    expected = 10 if optimum is not None and optimum >= minimum else 20
                    assert process.returncode == expected, (weights, prescribed, minimum, process.stdout)
                    cases += 1
    return {"degree_profiles": profiles, "native_cases": cases, "fixed_assignment_cases": assignments}


def main() -> None:
    started = time.monotonic()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--symmetry-only", action="store_true",
                        help="test the optional equal-weight lexicographic constraint")
    parser.add_argument("--distinct-only", action="store_true",
                        help="test the optional restriction to distinct-label edges")
    parser.add_argument("--degree-only", action="store_true",
                        help="test prescribed outdegree branches and degree-preserving symmetry")
    parser.add_argument("--certificate", type=Path, action="append",
                        help="regenerate and recheck a retained UNSAT certificate instead of tiny cases")
    args = parser.parse_args()
    if args.certificate:
        print(json.dumps([audit_certificate(path) for path in args.certificate], indent=2))
        return
    if args.degree_only:
        print(json.dumps(audit_degrees(), indent=2))
        return
    solver = shutil.which("cadical")
    if solver is None:
        raise SystemExit("cadical is required")
    profiles = [[1], [1, 1], [1, 2], [0, 3], [1, 1, 1], [1, 2, 3],
                [0, 1, 4], [1, 1, 1, 1], [1, 1, 2, 3], [0, 1, 2, 4],
                [0, 0, 1, 2], [2, 3, 5, 7]]
    if args.symmetry_only or args.distinct_only:
        profiles = profiles[:-1]  # The largest profile has no repeated weights.
    data = {m: direct_data(m) for m in range(1, 5)}
    summary = {"encoder_sha256": hashlib.sha256(Path(exact_solver.__file__).read_bytes()).hexdigest(),
               "helper_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
               "solver_version": subprocess.check_output([solver, "--version"], text=True).strip(),
               "symmetry": args.symmetry_only,
               "distinct_only": args.distinct_only,
               "template_count": {}, "profiles": [], "native_cases": 0,
               "totalizer_assignment_cases": 0}
    for m, (edges, forbidden, legal) in data.items():
        formula = exact_solver.build_formula([1] * m, 0)
        assert formula["edges"] == edges
        observed = sorted(sum(1 << (-lit - 1) for lit in clause)
                          for clause in formula["clauses"][:formula["legality_clauses"]])
        assert observed == forbidden
        summary["template_count"][m] = {"all": 1 << len(edges), "legal": len(legal)}
    rng = random.Random(731942)
    with tempfile.TemporaryDirectory(prefix="weighted-template-sat-review-") as directory:
        cnf = Path(directory) / "case.cnf"
        for weights in profiles:
            m = len(weights)
            edges, _, legal = data[m]
            if args.distinct_only:
                repeated_mask = sum(1 << i for i, edge in enumerate(edges) if len(set(edge)) == 2)
                legal = [mask for mask in legal if not mask & repeated_mask]
            coefficients = ordered_coefficients(edges, weights)
            optimum = max(score(mask, coefficients) for mask in legal)
            target = 5 * sum(weights) ** 3 // 9 + 1
            thresholds = sorted({-1, 0, optimum - 1, optimum, optimum + 1,
                                 target, sum(coefficients), sum(coefficients) + 1})
            profile = {"weights": weights, "optimum_K": optimum, "thresholds": thresholds,
                       "status": []}
            for minimum in thresholds:
                formula = exact_solver.build_formula(weights, minimum, symmetry=args.symmetry_only,
                                                     distinct_only=args.distinct_only)
                assert formula["edges"] == edges
                assert formula["coefficients"] == coefficients
                sample_count = 128 if sum(coefficients) <= 1000 else 16
                masks = range(1 << len(edges)) if m <= 3 else sorted(
                    {0, (1 << len(edges)) - 1} | {rng.randrange(1 << len(edges)) for _ in range(sample_count)})
                for mask in masks:
                    expected_assignment = score(mask, coefficients) >= minimum and (
                        not args.symmetry_only or symmetry_respected(weights, edges, mask)) and (
                        not args.distinct_only or not mask & repeated_mask)
                    assert least_totalizer_extension(formula, mask) == expected_assignment, (weights, minimum, mask)
                    summary["totalizer_assignment_cases"] += 1
                with cnf.open("w") as output:
                    output.write(f"p cnf {formula['variables']} {len(formula['clauses'])}\n")
                    for clause in formula["clauses"]:
                        output.write(" ".join(map(str, clause)) + " 0\n")
                process = subprocess.run([solver, "-t", "5", str(cnf)], text=True,
                                         stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=10)
                expected = 10 if optimum >= minimum else 20
                assert process.returncode == expected, (weights, minimum, process.stdout)
                if expected == 10:
                    literals = {int(item) for line in process.stdout.splitlines() if line.startswith("v ")
                                for item in line.split()[1:]}
                    mask = sum(1 << i for i in range(len(edges)) if i + 1 in literals)
                    assert mask in legal and score(mask, coefficients) >= minimum
                profile["status"].append("SAT" if expected == 10 else "UNSAT")
                summary["native_cases"] += 1
            summary["profiles"].append(profile)
    summary["wall_seconds"] = time.monotonic() - started
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
