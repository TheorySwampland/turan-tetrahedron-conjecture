"""Independent fixed-assignment and small-degree audit of canonical exact deletion."""

from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from pathlib import Path
import resource
import tempfile
import time

from eleven_label_review import auxiliary_extension, direct_legal, direct_template, expected_lex, run_native


def main() -> None:
    from eleven_label_exact_defect import build_formula
    from eleven_label_restriction import build_formula as base_formula

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("eleven-label-exact-defect-review-result.json"))
    parser.add_argument("--result", type=Path, action="append", default=[])
    parser.add_argument("--replay-native-budget", type=float, default=5)
    args = parser.parse_args()
    if args.result:
        from eleven_label_restriction_review import retained_result_audit

        result = json.loads(args.output.read_text())
        source = Path(__file__).with_name("eleven_label_exact_defect.py")
        assert result["encoder_sha256"] == hashlib.sha256(source.read_bytes()).hexdigest()
        result.setdefault("retained_result_review", []).append(
            retained_result_audit(args.result, args.replay_native_budget, "eleven_label_exact_defect"))
        args.output.write_text(json.dumps(result, indent=2) + "\n")
        return
    started = time.monotonic()
    self_start = resource.getrusage(resource.RUSAGE_SELF)
    native_start = resource.getrusage(resource.RUSAGE_CHILDREN)
    ordinary = {1: 0, 2: 0, 3: 0, 4: 1, 5: 3}
    full = {1: 0, 2: 0, 3: 1, 4: 5, 5: 11}
    pair = {1: 0, 2: 0, 3: 0, 4: 0, 5: 1}
    cached = {}
    prefix_checks = 0

    def formula_for(degrees: tuple[int, ...], limit: int, symmetry: bool, mode: str = "all") -> dict:
        nonlocal prefix_checks
        key = (degrees, limit, symmetry, mode)
        if key not in cached:
            n = len(degrees)
            formula = build_formula(list(degrees), limit, ordinary[n], full[n], symmetry=symmetry,
                                    ordinary_pair_bound=pair[n], pair_selection=mode)
            base = base_formula(list(degrees), limit, ordinary[n], full[n], symmetry=symmetry,
                                ordinary_pair_bound=pair[n], pair_selection=mode)
            assert formula["clauses"][:len(base["clauses"])] == base["clauses"]
            assert len(formula["clauses"]) == len(base["clauses"]) + formula["canonical_extra_clauses"] + formula["exact_extra_clauses"]
            assert formula["canonical_extra_clauses"] == 3 * len(formula["triples"])
            cached[key] = formula
            prefix_checks += 1
        return cached[key]

    fixed_cases = 0
    exact_feasible = set()
    native_cases = []
    with tempfile.TemporaryDirectory(prefix="eleven-label-exact-defect-review-") as temporary:
        directory = Path(temporary)
        for n in range(1, 5):
            pairs = list(itertools.combinations(range(n), 2))
            triples = list(itertools.combinations(range(n), 3))
            for states in itertools.product(range(3), repeat=len(pairs)):
                selected = {(a, b) if state == 1 else (b, a)
                            for (a, b), state in zip(pairs, states) if state}
                degrees = tuple(sum(a == row for a, b in selected) for row in range(n))
                saturated = direct_template(n, selected)
                for mask in range(1 << len(triples)):
                    extra = {triple for i, triple in enumerate(triples) if mask & (1 << i)}
                    canonical = extra <= saturated
                    legal = direct_legal(n, saturated - extra)
                    if canonical and legal:
                        exact_feasible.add((tuple(sorted(degrees)), len(extra)))
                    for limit in sorted({len(extra), min(len(triples), len(extra) + 1)}):
                        for symmetry in (False, True):
                            formula = formula_for(degrees, limit, symmetry)
                            fixed = {i + 1: arc in selected for i, arc in enumerate(formula["arcs"])}
                            fixed.update({variable: triple in extra for triple, variable in formula["deleted_id"].items()})
                            expected = canonical and legal and len(extra) == limit
                            expected = expected and (not symmetry or expected_lex(formula["arcs"], degrees, selected))
                            assert auxiliary_extension(formula["clauses"], fixed) == expected
                            fixed_cases += 1
            for degrees in itertools.combinations_with_replacement(range(n), n):
                for limit in range(min(6, len(triples)) + 1):
                    for symmetry in (False, True):
                        actual = run_native(formula_for(degrees, limit, symmetry), directory, "cadical")
                        expected = (degrees, limit) in exact_feasible
                        assert actual == expected, (degrees, limit, symmetry)
                        native_cases.append({"degrees": degrees, "limit": limit, "symmetry": symmetry,
                                             "pair_selection": "all", "status": "SAT" if actual else "UNSAT"})
        # These five-label profiles are single-row orientations, with hand-checked
        # minimum deletion counts and exactly 10-S eligible triples.
        for degrees, minimum in [((0, 0, 0, 0, 0), 3), ((0, 0, 0, 0, 2), 2), ((0, 0, 0, 0, 3), 1)]:
            maximum = 10 - sum(d * (d - 1) // 2 for d in degrees)
            for limit in range(7):
                for symmetry in (False, True):
                    for mode in ("all", "degree-representative"):
                        actual = run_native(formula_for(degrees, limit, symmetry, mode), directory, "cadical")
                        assert actual == (minimum <= limit <= maximum)
                        native_cases.append({"degrees": degrees, "limit": limit, "symmetry": symmetry,
                                             "pair_selection": mode, "status": "SAT" if actual else "UNSAT"})
        negative_target = formula_for((0, 1, 2), 1, False)
        assert negative_target["minimum_distinct_edges"] == -1
        assert not run_native(negative_target, directory, "cadical")
        native_cases.append({"degrees": (0, 1, 2), "limit": 1, "symmetry": False,
                             "pair_selection": "all", "status": "UNSAT", "negative_target_regression": True})

    self_end = resource.getrusage(resource.RUSAGE_SELF)
    native_end = resource.getrusage(resource.RUSAGE_CHILDREN)
    source = Path(__file__).with_name("eleven_label_exact_defect.py")
    result = {"status": "passed", "encoder_sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
              "fixed_assignment_cases": fixed_cases, "preserved_base_prefix_checks": prefix_checks,
              "native_case_count": len(native_cases), "native_cases": native_cases,
              "wall_seconds": time.monotonic() - started,
              "review_python_cpu_seconds": self_end.ru_utime + self_end.ru_stime - self_start.ru_utime - self_start.ru_stime,
              "native_cpu_seconds": native_end.ru_utime + native_end.ru_stime - native_start.ru_utime - native_start.ru_stime}
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({k: v for k, v in result.items() if k != "native_cases"}, indent=2))


if __name__ == "__main__":
    main()
