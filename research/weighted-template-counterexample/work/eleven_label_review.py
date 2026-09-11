"""Independent small-instance audit of the saturated orientation encoding.

Enumerate partial orientations, construct their full edge sets independently,
check every four-label multiset, and compare with the encoded formula. Native
CaDiCaL checks all sorted degree profiles through four labels, including profiles
that cannot be realized. No eleven-label solve is run by this review.
"""

from __future__ import annotations

import argparse
from collections import Counter
import gzip
import hashlib
import itertools
import json
from pathlib import Path
import resource
import subprocess
import tempfile
import time


def direct_template(m: int, selected: set[tuple[int, int]]) -> set[tuple[int, int, int]]:
    edges = {tuple(sorted((a, a, b))) for a, b in selected}
    for edge in itertools.combinations(range(m), 3):
        rejected = any(all((a, b) in selected for b in edge if b != a) for a in edge)
        if not rejected:
            edges.add(edge)
    return edges


def direct_legal(m: int, edges: set[tuple[int, int, int]]) -> bool:
    return not any(
        all(four[:i] + four[i + 1:] in edges for i in range(4))
        for four in itertools.combinations_with_replacement(range(m), 4)
    )


def direct_score(m: int, edges: set[tuple[int, int, int]]) -> int:
    return sum(tuple(sorted(ordered)) in edges for ordered in itertools.product(range(m), repeat=3))


def expected_lex(arcs: list[tuple[int, int]], degrees: tuple[int, ...],
                 selected: set[tuple[int, int]]) -> bool:
    original = tuple(arc in selected for arc in arcs)
    for a, b in itertools.combinations(range(len(degrees)), 2):
        if degrees[a] != degrees[b]:
            continue
        permutation = list(range(len(degrees)))
        permutation[a], permutation[b] = b, a
        renamed = tuple((permutation[x], permutation[y]) in selected for x, y in arcs)
        if original > renamed:
            return False
    return True


def auxiliary_extension(clauses: list[list[int]], fixed: dict[int, bool]) -> bool:
    """Unit-propagate, then verify that false completes any unforced auxiliary.

    For this encoding, after fixing all arcs each star is forced and the prefix
    implications have their least solution. The final explicit clause check
    makes that structural assumption testable instead of silently relying on it.
    """
    assignment = dict(fixed)
    remaining = [tuple(c) for c in clauses]
    while True:
        simplified = []
        changed = False
        for clause in remaining:
            unresolved = []
            satisfied = False
            for literal in clause:
                if abs(literal) in assignment:
                    if assignment[abs(literal)] == (literal > 0):
                        satisfied = True
                        break
                else:
                    unresolved.append(literal)
            if satisfied:
                continue
            if not unresolved:
                return False
            if len(unresolved) == 1:
                assignment[abs(unresolved[0])] = unresolved[0] > 0
                changed = True
            else:
                simplified.append(tuple(unresolved))
        remaining = simplified
        if not changed:
            break
    assert all(any(assignment.get(abs(literal), False) == (literal > 0)
                   for literal in clause) for clause in clauses), "unforced auxiliaries need a general SAT check"
    return True


def run_native(formula: dict, directory: Path, cadical: str) -> bool:
    cnf = directory / "case.cnf"
    with cnf.open("w") as out:
        out.write(f"p cnf {formula['variables']} {len(formula['clauses'])}\n")
        for clause in formula["clauses"]:
            out.write(" ".join(map(str, clause)) + " 0\n")
    solved = subprocess.run([cadical, "-q", "-t", "2", str(cnf)], capture_output=True, text=True, timeout=5)
    assert solved.returncode in (10, 20), (solved.returncode, solved.stdout, solved.stderr)
    return solved.returncode == 10


def replay_certificate(path: Path, directory: Path, build_formula) -> dict:
    manifest = json.loads(path.read_text())
    assert manifest["status"] == "UNSAT" and manifest["proof_verified"]
    formula = build_formula(manifest["degrees"], symmetry=manifest["symmetry"])
    regenerated = f"p cnf {formula['variables']} {len(formula['clauses'])}\n"
    regenerated += "".join(" ".join(map(str, clause)) + " 0\n" for clause in formula["clauses"])
    actual_cnf = (path.parent / manifest["cnf"]).read_bytes()
    assert actual_cnf == regenerated.encode()
    assert hashlib.sha256(actual_cnf).hexdigest() == manifest["cnf_sha256"]
    proof = gzip.decompress((path.parent / manifest["proof"]).read_bytes())
    assert hashlib.sha256(proof).hexdigest() == manifest["retained_proof_sha256"]
    proof_path = directory / "retained.drat"
    proof_path.write_bytes(proof)
    replay = subprocess.run(["drat-trim", str(path.parent / manifest["cnf"]), str(proof_path), "-t", "5"],
                            capture_output=True, text=True, timeout=8)
    assert replay.returncode == 0 and "s VERIFIED" in replay.stdout, (replay.returncode, replay.stdout, replay.stderr)
    return {"manifest": str(path), "status": "verified", "cnf_sha256": manifest["cnf_sha256"],
            "retained_proof_sha256": manifest["retained_proof_sha256"], "checker_output": replay.stdout}


def main() -> None:
    from eleven_label_solver import build_formula, decode_template

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("eleven-label-review-result.json"))
    parser.add_argument("--cadical", default="cadical")
    parser.add_argument("--certificate", type=Path, action="append", default=[])
    args = parser.parse_args()
    start = time.monotonic()
    usage_start = resource.getrusage(resource.RUSAGE_CHILDREN)
    self_start = resource.getrusage(resource.RUSAGE_SELF)
    summary = []
    native_cases = []
    fixed_cases = 0
    wrong_degree_cases = 0
    reciprocal_cases = 0
    decoder_cases = 0
    cache = {}

    def formula_for(degrees: tuple[int, ...], symmetry: bool) -> dict:
        key = (degrees, symmetry)
        if key not in cache:
            cache[key] = build_formula(list(degrees), symmetry=symmetry)
        return cache[key]

    with tempfile.TemporaryDirectory(prefix="eleven-label-review-") as temporary:
        directory = Path(temporary)
        for m in range(1, 5):
            pairs = list(itertools.combinations(range(m), 2))
            legal_degrees = Counter()
            legal_count = 0
            maximum_k = -1
            total = 0
            for states in itertools.product(range(3), repeat=len(pairs)):
                total += 1
                selected = {(a, b) if state == 1 else (b, a)
                            for (a, b), state in zip(pairs, states) if state}
                degrees = tuple(sum(a == row for a, b in selected) for row in range(m))
                edges = direct_template(m, selected)
                legal = direct_legal(m, edges)
                if legal:
                    legal_count += 1
                    legal_degrees[tuple(sorted(degrees))] += 1
                    maximum_k = max(maximum_k, direct_score(m, edges))
                    decoded = decode_template(list(degrees), selected)
                    assert {tuple(e) for e in decoded["template"]["edges"]} == edges
                    assert decoded["reception"]["K"] == direct_score(m, edges)
                    decoder_cases += 1
                for symmetry in (False, True):
                    formula = formula_for(degrees, symmetry)
                    arcs = [tuple(a) for a in formula["arcs"]]
                    assert len(arcs) == m * (m - 1) and set(arcs) == set(itertools.permutations(range(m), 2))
                    fixed = {i + 1: arc in selected for i, arc in enumerate(arcs)}
                    expected = legal and (not symmetry or expected_lex(arcs, degrees, selected))
                    actual = auxiliary_extension(formula["clauses"], fixed)
                    assert actual == expected, (m, states, degrees, symmetry, actual, expected)
                    fixed_cases += 1
                    if m > 1:
                        wrong = (degrees[0] + (1 if degrees[0] < m - 1 else -1),) + degrees[1:]
                        assert not auxiliary_extension(formula_for(wrong, symmetry)["clauses"], fixed)
                        wrong_degree_cases += 1
            all_arcs = list(itertools.permutations(range(m), 2))
            for mask in range(1 << len(all_arcs)):
                selected = {arc for i, arc in enumerate(all_arcs) if mask & (1 << i)}
                if not any((b, a) in selected for a, b in selected):
                    continue
                degrees = tuple(sum(a == row for a, b in selected) for row in range(m))
                assert not direct_legal(m, direct_template(m, selected))
                for symmetry in (False, True):
                    formula = formula_for(degrees, symmetry)
                    fixed = {i + 1: arc in selected for i, arc in enumerate(formula["arcs"])}
                    assert not auxiliary_extension(formula["clauses"], fixed)
                    reciprocal_cases += 1
            for degrees in itertools.combinations_with_replacement(range(m), m):
                for symmetry in (False, True):
                    formula = formula_for(degrees, symmetry)
                    actual = run_native(formula, directory, args.cadical)
                    expected = legal_degrees[degrees] > 0
                    assert actual == expected, (degrees, symmetry, actual, expected)
                    native_cases.append({"degrees": degrees, "symmetry": symmetry, "status": "SAT" if actual else "UNSAT"})
            summary.append({"m": m, "partial_orientations": total, "legal_saturations": legal_count,
                            "maximum_K": maximum_k, "feasible_sorted_degree_profiles": len(legal_degrees)})
        replayed = [replay_certificate(path, directory, build_formula) for path in args.certificate]
    child_end = resource.getrusage(resource.RUSAGE_CHILDREN)
    self_end = resource.getrusage(resource.RUSAGE_SELF)
    source = Path(__file__).with_name("eleven_label_solver.py")
    result = {"status": "passed", "encoder_sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
              "summary": summary, "fixed_assignment_cases": fixed_cases,
              "wrong_degree_assignment_cases": wrong_degree_cases,
              "reciprocal_assignment_cases": reciprocal_cases,
              "independent_decoder_cases": decoder_cases,
              "native_cases": native_cases, "native_case_count": len(native_cases),
              "replayed_certificates": replayed,
              "wall_seconds": time.monotonic() - start,
              "review_python_cpu_seconds": self_end.ru_utime + self_end.ru_stime - self_start.ru_utime - self_start.ru_stime,
              "native_cpu_seconds": child_end.ru_utime + child_end.ru_stime - usage_start.ru_utime - usage_start.ru_stime}
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({k: v for k, v in result.items() if k not in ("native_cases", "replayed_certificates")}, indent=2))


if __name__ == "__main__":
    main()
