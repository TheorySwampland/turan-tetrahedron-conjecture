"""Independent bounded review of four six-label, three-missing-pair families.

The prior independent reviewer supplies generic deletion and exact arithmetic.
No primary classification or certificate-generation implementation is imported.
"""

import argparse
from collections import Counter
from hashlib import sha256
import importlib.util
from itertools import combinations, permutations
import json
from pathlib import Path
import resource
import sys
from time import process_time


HERE = Path(__file__).resolve().parent
HELPER = HERE / "six-label-sparse-review.py"
SPEC = importlib.util.spec_from_file_location("independent_sparse_review", HELPER)
BASE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(BASE)
FAMILY = {
    "triangle": ((0, 1), (0, 2), (1, 2)),
    "star": ((0, 1), (0, 2), (0, 3)),
    "path": ((0, 1), (1, 2), (2, 3)),
    "path_pair": ((0, 1), (0, 2), (3, 4)),
}


def classify(name, deadline):
    started = process_time()
    missing = set(FAMILY[name])
    pairs = [p for p in BASE.PAIRS if p not in missing]
    arc_bits = [(1 << BASE.POSITION[a, a, b], 1 << BASE.POSITION[a, b, b]) for a, b in pairs]
    # Derive repeated-edge requirements from literal multiset clauses,
    # independently of the primary generator's outgoing-fan criterion.
    requirements = [tuple(clause ^ (1 << position) for clause in BASE.CLAUSES
                          if clause.bit_count() == 3 and clause & (1 << position))
                    for position in BASE.DISTINCT_POSITION]
    assert all(len(required) == 3 for required in requirements)
    masks = set()
    conflict_histogram, maximal_histogram = Counter(), Counter()
    for orientation in range(1 << len(pairs)):
        assert process_time() < deadline, "Independent enumeration CPU budget exhausted"
        repeated = sum(bits[(orientation >> j) & 1] for j, bits in enumerate(arc_bits))
        eligible = sum(1 << j for j, required in enumerate(requirements)
                       if all(repeated & clause != clause for clause in required))
        conflict_histogram[sum(eligible & q == q for q in BASE.K4)] += 1
        candidates = BASE.maximal_h(eligible)
        maximal_histogram[len(candidates)] += 1
        for distinct in candidates:
            assert distinct & eligible == distinct
            assert not any(distinct & q == q for q in BASE.K4)
            absent = eligible ^ distinct
            while absent:
                bit = absent & -absent
                absent ^= bit
                assert any((distinct | bit) & q == q for q in BASE.K4)
            complete = repeated | sum(1 << position
                                      for j, position in enumerate(BASE.DISTINCT_POSITION)
                                      if distinct & (1 << j))
            assert complete not in masks
            assert not any(complete & clause == clause for clause in BASE.CLAUSES)
            masks.add(complete)
    automorphisms = [p for p in permutations(BASE.LABELS)
                     if {tuple(sorted((p[a], p[b]))) for a, b in missing} == missing]
    maps = [tuple(BASE.POSITION[tuple(sorted(p[i] for i in e))] for e in BASE.POSITIONS)
            for p in automorphisms]
    remaining = set(masks)
    representatives = []
    while remaining:
        assert process_time() < deadline, "Independent canonicalization CPU budget exhausted"
        representative = min(remaining)
        orbit = {BASE.transform(representative, mapping) for mapping in maps}
        assert orbit <= remaining
        remaining.difference_update(orbit)
        representatives.append({"mask": representative, "orbit_size": len(orbit)})
    primary_path = HERE / f"six-label-three-missing-{name}-class.json"
    raw = primary_path.read_bytes()
    primary = json.loads(raw)
    actual = {row["mask"]: (row["orbit_size"], [list(e) for i, e in enumerate(BASE.POSITIONS)
                                               if row["mask"] & (1 << i)])
              for row in representatives}
    expected = {row["mask"]: (row["fixed_pattern_orbit_size"], row["edges"])
                for row in primary["representative"]}
    assert len(expected) == len(primary["representative"])
    assert actual == expected
    assert len(masks) == primary["maximal_H_template_count"]
    assert len(representatives) == primary["isomorphism_class_count"]
    assert {str(k): v for k, v in conflict_histogram.items()} == primary["conflict_count_histogram"]
    assert {str(k): v for k, v in maximal_histogram.items()} == primary["minimal_cover_count_histogram"]
    assert BASE.digest_masks(masks) == primary["sorted_labeled_mask_sha256"]
    return {
        "missing_pair": [list(p) for p in FAMILY[name]],
        "orientation_count": 1 << len(pairs),
        "automorphism_count": len(automorphisms),
        "maximal_H_labeled_count": len(masks),
        "class_count": len(representatives),
        "conflict_count_histogram": dict(sorted(conflict_histogram.items())),
        "maximal_H_count_per_orientation_histogram": dict(sorted(maximal_histogram.items())),
        "sorted_labeled_mask_sha256": BASE.digest_masks(masks),
        "classification_sha256": sha256(raw).hexdigest(),
        "primary_classification_exactly_matches": True,
        "all_labeled_templates_literal_checked": True,
        "all_H_sets_directly_checked_maximal_with_arcs_fixed": True,
        "representative": representatives,
        "cpu_seconds": round(process_time() - started, 6),
    }


def audit_certificate(name, classification, deadline):
    started = process_time()
    class_path = HERE / f"six-label-three-missing-{name}-class.json"
    assert sha256(class_path.read_bytes()).hexdigest() == classification["classification_sha256"]
    bound_path = HERE / f"six-label-three-missing-{name}-bound.json"
    if not bound_path.exists():
        return {"status": "bound_file_missing", "all_classes_covered_and_audited": False}
    raw = bound_path.read_bytes()
    bound = json.loads(raw)
    certified = {int(mask): value for mask, value in bound["certificate_by_mask"].items()}
    unresolved, unexamined = set(bound["unresolved_mask"]), set(bound["unexamined_mask"])
    all_masks = {row["mask"] for row in classification["representative"]}
    assert not (set(certified) & unresolved or set(certified) & unexamined or unresolved & unexamined)
    assert set(certified) | unresolved | unexamined == all_masks
    assert len(certified) == bound["covered_class_count"]
    assert bound["all_classes_covered"] == (not unresolved and not unexamined)
    method_count, subset_size, quadratic_method = Counter(), Counter(), Counter()
    audited = []
    matrices = set()
    for mask, certificate in certified.items():
        if process_time() >= deadline:
            break
        edges = {e for i, e in enumerate(BASE.POSITIONS) if mask & (1 << i)}
        method = certificate["method"]
        if method == "convex_merge":
            i, j = certificate["pair"]
            assert i in BASE.LABELS and j in BASE.LABELS and i != j
            assert tuple(sorted((i, i, j))) not in edges
            assert tuple(sorted((i, j, j))) not in edges
            direction = [int(k == i) - int(k == j) for k in BASE.LABELS]
            assert BASE.density(edges, direction) == 0
            for k in BASE.LABELS:
                if k in (i, j):
                    continue
                center = [int(a == k) for a in BASE.LABELS]
                plus = [a + b for a, b in zip(center, direction)]
                minus = [a - b for a, b in zip(center, direction)]
                assert BASE.density(edges, plus) + BASE.density(edges, minus) - 2 * BASE.density(edges, center) >= 0
        else:
            assert method == "ray_subtraction"
            v = certificate["direction"]
            assert len(v) == 6 and all(type(value) is int and value >= 0 for value in v) and any(v)
            subset_size[sum(value > 0 for value in v)] += 1
            remainders = certificate["remainder"]
            assert sorted(r["minimum_label"] for r in remainders) == [i for i in BASE.LABELS if v[i]]
            for row in remainders:
                quadratic = bound["quadratic_certificate_by_id"][str(row["matrix_id"])]
                matrix = tuple(map(tuple, quadratic["matrix_twice"]))
                assert matrix == BASE.expanded_remainder(edges, v, row["minimum_label"])
                BASE.copositive_by_principal_systems(matrix)
                matrices.add(matrix)
                kind = quadratic["method"]
                quadratic_method[kind] += 1
                if kind == "nonnegative_coefficient":
                    assert all(value >= 0 for line in matrix for value in line)
                elif kind == "negative_part_psd":
                    part = tuple(map(tuple, quadratic["psd_part_twice"]))
                    assert len(part) == 6 and all(len(line) == 6 for line in part)
                    assert all(part[i][j] == part[j][i] and part[i][j] <= matrix[i][j]
                               for i in BASE.LABELS for j in BASE.LABELS)
                    assert BASE.principal_psd(part)
                elif kind == "psd":
                    assert BASE.principal_psd(matrix)
                else:
                    assert kind == "copositive_face_stationarity"
        audited.append(mask)
        method_count[method] += 1
    unaudited = sorted(set(certified) - set(audited))
    if not unaudited:
        assert dict(method_count) == bound["method_count"]
    return {
        "status": "passed" if not unaudited else "audit_cpu_cap_reached",
        "bound_sha256": sha256(raw).hexdigest(),
        "primary_covered_class_count": len(certified),
        "primary_unresolved_mask": sorted(unresolved),
        "primary_unexamined_mask": sorted(unexamined),
        "audited_class_count": len(audited),
        "unaudited_certificate_mask": unaudited,
        "all_classes_covered_and_audited": not unresolved and not unexamined and not unaudited,
        "method_count": dict(method_count),
        "ray_support_size_count": dict(sorted(subset_size.items())),
        "quadratic_method_count": dict(quadratic_method),
        "remainder_count": sum(quadratic_method.values()),
        "unique_remainder_matrix_count": len(matrices),
        "singular_principal_face_count": sum(BASE.copositive_by_principal_systems(m)[0] for m in matrices),
        "nonsingular_principal_face_count": sum(BASE.copositive_by_principal_systems(m)[1] for m in matrices),
        "negative_principal_face_count": 0,
        "cpu_seconds": round(process_time() - started, 6),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cpu-limit", type=float, default=60)
    parser.add_argument("--phase", choices=("all", "classification", "certificate"), default="all")
    parser.add_argument("--output", type=Path, default=HERE / "six-label-three-missing-review.json")
    args = parser.parse_args()
    started = process_time()
    deadline = started + args.cpu_limit
    result = {"m": 6, "scope": "Exact three-missing-pair graphs: triangle, star, path, path_pair",
              "independent_helper_sha256": sha256(HELPER.read_bytes()).hexdigest(),
              "arithmetic_fixture": BASE.arithmetic_fixture(), "family": {}}
    if args.phase == "certificate":
        result = json.loads(args.output.read_text())
        assert result["independent_helper_sha256"] == sha256(HELPER.read_bytes()).hexdigest()
    else:
        for name in FAMILY:
            result["family"][name] = classify(name, deadline)
            print(json.dumps({"classification": name,
                              **{k: v for k, v in result["family"][name].items()
                                 if k != "representative"}}), flush=True)
    if args.phase != "classification":
        result["certificate_review"] = {}
        for name, classification in result["family"].items():
            result["certificate_review"][name] = audit_certificate(name, classification, deadline)
            print(json.dumps({"certificate": name, **result["certificate_review"][name]}), flush=True)
    result["last_run_cpu_seconds"] = round(process_time() - started, 6)
    maximum = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    result["last_run_max_rss_bytes"] = maximum if sys.platform == "darwin" else 1024 * maximum
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"cpu_seconds": result["last_run_cpu_seconds"],
                      "max_rss_bytes": result["last_run_max_rss_bytes"]}), flush=True)


if __name__ == "__main__":
    main()
