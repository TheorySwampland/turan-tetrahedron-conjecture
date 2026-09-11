"""Independent exhaustive audit of bounded extra-deletion template clauses."""

from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from pathlib import Path
import resource
import tempfile
import time

from eleven_label_review import auxiliary_extension, direct_legal, direct_score, direct_template, expected_lex, run_native


def decoder_audit() -> dict:
    from eleven_label_defect import build_formula, decode_template

    started = time.monotonic()
    usage_start = resource.getrusage(resource.RUSAGE_SELF)
    count = 0
    cached = {}
    for m in range(1, 5):
        pairs = list(itertools.combinations(range(m), 2))
        triples = list(itertools.combinations(range(m), 3))
        for states in itertools.product(range(3), repeat=len(pairs)):
            selected = {(a, b) if state == 1 else (b, a)
                        for (a, b), state in zip(pairs, states) if state}
            degrees = tuple(sum(a == row for a, b in selected) for row in range(m))
            saturated = direct_template(m, selected)
            for mask in range(1 << len(triples)):
                extra = {triple for i, triple in enumerate(triples) if mask & (1 << i)}
                edges = saturated - extra
                if not direct_legal(m, edges):
                    continue
                key = (degrees, len(extra))
                if key not in cached:
                    cached[key] = build_formula(list(degrees), len(extra))
                formula = cached[key]
                literals = {i + 1 for i, arc in enumerate(formula["arcs"]) if arc in selected}
                literals.update(formula["deleted_id"][triple] for triple in extra)
                literals.update(variable for triple, variable in formula["absent_id"].items() if triple not in edges)
                decoded = decode_template(formula, literals)
                assert {tuple(e) for e in decoded["template"]["edges"]} == edges
                assert decoded["reception"]["K"] == direct_score(m, edges)
                expected_extra = {t for t in triples if t in saturated and t not in edges}
                assert {tuple(t) for t in decoded["extra_missing_triples"]} == expected_extra
                count += 1
    usage_end = resource.getrusage(resource.RUSAGE_SELF)
    return {"status": "passed", "decoder_cases": count, "wall_seconds": time.monotonic() - started,
            "python_cpu_seconds": usage_end.ru_utime + usage_end.ru_stime - usage_start.ru_utime - usage_start.ru_stime}


def main() -> None:
    from eleven_label_defect import build_formula

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("eleven-label-defect-review-result.json"))
    parser.add_argument("--decoder-only", action="store_true")
    args = parser.parse_args()
    if args.decoder_only:
        result = json.loads(args.output.read_text())
        source = Path(__file__).with_name("eleven_label_defect.py")
        assert result["encoder_sha256"] == hashlib.sha256(source.read_bytes()).hexdigest()
        result["decoder_review"] = decoder_audit()
        args.output.write_text(json.dumps(result, indent=2) + "\n")
        print(json.dumps(result["decoder_review"], indent=2))
        return
    started = time.monotonic()
    self_start = resource.getrusage(resource.RUSAGE_SELF)
    native_start = resource.getrusage(resource.RUSAGE_CHILDREN)
    cached = {}

    def formula_for(degrees: tuple[int, ...], limit: int, symmetry: bool) -> dict:
        key = (degrees, limit, symmetry)
        if key not in cached:
            cached[key] = build_formula(list(degrees), limit, symmetry=symmetry)
        return cached[key]

    def fixed_check(degrees: tuple[int, ...], selected: set[tuple[int, int]],
                    extra: set[tuple[int, int, int]], limit: int, symmetry: bool) -> None:
        formula = formula_for(degrees, limit, symmetry)
        arcs = [tuple(arc) for arc in formula["arcs"]]
        fixed = {i + 1: arc in selected for i, arc in enumerate(arcs)}
        fixed.update({variable: triple in extra for triple, variable in formula["deleted_id"].items()})
        independent_edges = direct_template(len(degrees), selected) - extra
        expected = direct_legal(len(degrees), independent_edges) and len(extra) <= limit
        expected = expected and (not symmetry or expected_lex(arcs, degrees, selected))
        actual = auxiliary_extension(formula["clauses"], fixed)
        assert actual == expected, (degrees, selected, extra, limit, symmetry, actual, expected)

    fixed_count = 0
    native_cases = []
    summary = []
    with tempfile.TemporaryDirectory(prefix="eleven-label-defect-review-") as temporary:
        directory = Path(temporary)
        for m in range(1, 5):
            pairs = list(itertools.combinations(range(m), 2))
            triples = list(itertools.combinations(range(m), 3))
            best = {}
            state_count = 0
            for states in itertools.product(range(3), repeat=len(pairs)):
                selected = {(a, b) if state == 1 else (b, a)
                            for (a, b), state in zip(pairs, states) if state}
                degrees = tuple(sum(a == row for a, b in selected) for row in range(m))
                saturated = direct_template(m, selected)
                for mask in range(1 << len(triples)):
                    extra = {triple for i, triple in enumerate(triples) if mask & (1 << i)}
                    state_count += 1
                    if direct_legal(m, saturated - extra):
                        key = tuple(sorted(degrees))
                        best[key] = min(best.get(key, len(triples) + 1), len(extra))
                    for limit in sorted({len(extra), max(0, len(extra) - 1)}):
                        for symmetry in (False, True):
                            fixed_check(degrees, selected, extra, limit, symmetry)
                            fixed_count += 1
            for degrees in itertools.combinations_with_replacement(range(m), m):
                for limit in range(min(6, len(triples)) + 1):
                    for symmetry in (False, True):
                        actual = run_native(formula_for(degrees, limit, symmetry), directory, "cadical")
                        expected = degrees in best and best[degrees] <= limit
                        assert actual == expected, (degrees, limit, symmetry, actual, expected)
                        native_cases.append({"degrees": degrees, "limit": limit, "symmetry": symmetry,
                                             "status": "SAT" if actual else "UNSAT"})
            summary.append({"m": m, "orientation_and_extra_assignments": state_count,
                            "realizable_sorted_degree_profiles": len(best)})

        # Ten deletion variables exercise the counter beyond the four-label size.
        m = 5
        degrees = (0,) * m
        triples = list(itertools.combinations(range(m), 3))
        for mask in range(1 << len(triples)):
            extra = {triple for i, triple in enumerate(triples) if mask & (1 << i)}
            for limit in sorted({min(6, len(extra)), min(6, max(0, len(extra) - 1))}):
                for symmetry in (False, True):
                    fixed_check(degrees, set(), extra, limit, symmetry)
                    fixed_count += 1
        # These single-outgoing-row profiles have exact hand-checkable deficits.
        calibration = [((0, 0, 0, 0, 0), 3), ((0, 0, 0, 0, 2), 2), ((0, 0, 0, 0, 3), 1)]
        for degrees, minimum in calibration:
            for limit in range(7):
                for symmetry in (False, True):
                    actual = run_native(formula_for(degrees, limit, symmetry), directory, "cadical")
                    assert actual == (limit >= minimum), (degrees, limit, symmetry, minimum)
                    native_cases.append({"degrees": degrees, "limit": limit, "symmetry": symmetry,
                                         "status": "SAT" if actual else "UNSAT", "exact_minimum_extra": minimum})

    self_end = resource.getrusage(resource.RUSAGE_SELF)
    native_end = resource.getrusage(resource.RUSAGE_CHILDREN)
    source = Path(__file__).with_name("eleven_label_defect.py")
    result = {"status": "passed", "encoder_sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
              "summary": summary, "fixed_assignment_cases": fixed_count,
              "native_case_count": len(native_cases), "native_cases": native_cases,
              "wall_seconds": time.monotonic() - started,
              "review_python_cpu_seconds": self_end.ru_utime + self_end.ru_stime - self_start.ru_utime - self_start.ru_stime,
              "native_cpu_seconds": native_end.ru_utime + native_end.ru_stime - native_start.ru_utime - native_start.ru_stime}
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({k: v for k, v in result.items() if k != "native_cases"}, indent=2))


if __name__ == "__main__":
    main()
