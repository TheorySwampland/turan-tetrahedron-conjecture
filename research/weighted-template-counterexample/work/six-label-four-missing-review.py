"""Independent bounded review of all six-label, four-missing-pair families.

The prior independent reviewer supplies generic deletion and exact arithmetic.
No primary classification or certificate-generation implementation is imported.
"""

import argparse
from collections import Counter
from functools import lru_cache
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
# Keep the same exact determinant primitive with a smaller in-memory cache.
# The local matrix-result table prevents eviction from causing repeated audits.
BASE.determinant = lru_cache(maxsize=40000)(BASE.determinant.__wrapped__)
FAMILY = {
    "path5": ((0, 1), (1, 2), (2, 3), (3, 4)),
    "star4": ((0, 1), (0, 2), (0, 3), (0, 4)),
    "fork": ((0, 1), (0, 2), (0, 3), (3, 4)),
    "cycle4": ((0, 1), (0, 3), (1, 2), (2, 3)),
    "paw": ((0, 1), (0, 2), (1, 2), (2, 3)),
    "triangle_pair": ((0, 1), (0, 2), (1, 2), (3, 4)),
    "star_pair": ((0, 1), (0, 2), (0, 3), (4, 5)),
    "path_pair": ((0, 1), (1, 2), (2, 3), (4, 5)),
    "two_path": ((0, 1), (0, 2), (3, 4), (3, 5)),
}


def graph_catalog():
    """Discover graph orbits by starting from every labeled four-edge graph."""
    pair_index = {p: i for i, p in enumerate(BASE.PAIRS)}
    remaining = {sum(1 << pair_index[p] for p in edges)
                 for edges in combinations(BASE.PAIRS, 4)}
    assert len(remaining) == 1365
    labeled = set(remaining)
    orbits = []
    for_representative = {}
    while remaining:
        canonical = min(remaining)
        edges = [p for i, p in enumerate(BASE.PAIRS) if canonical & (1 << i)]
        orbit = {sum(1 << pair_index[tuple(sorted((p[a], p[b])))] for a, b in edges)
                 for p in permutations(BASE.LABELS)}
        assert orbit <= remaining
        remaining.difference_update(orbit)
        for graph in orbit:
            for_representative[graph] = canonical
        orbits.append((canonical, len(orbit)))
    assert len(orbits) == 9
    named = {name: for_representative[sum(1 << pair_index[p] for p in edges)]
             for name, edges in FAMILY.items()}
    assert len(set(named.values())) == 9
    sizes = dict(orbits)
    expected = dict(path5=2, star4=24, fork=2, cycle4=16, paw=4,
                    triangle_pair=12, star_pair=12, path_pair=4, two_path=8)
    actual = {name: 720 // sizes[canonical] for name, canonical in named.items()}
    assert actual == expected
    return {"unlabeled_graph_count": 9, "labeled_graph_count": len(labeled),
            "all_graphs_covered": True, "automorphism_count": actual}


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
    primary_path = HERE / f"six-label-four-missing-{name}-class.json"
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


def audit_certificate(name, classification, deadline, suffix="bound", expected_masks=None):
    started = process_time()
    class_path = HERE / f"six-label-four-missing-{name}-class.json"
    assert sha256(class_path.read_bytes()).hexdigest() == classification["classification_sha256"]
    bound_path = HERE / f"six-label-four-missing-{name}-{suffix}.json"
    if not bound_path.exists():
        return {"status": "bound_file_missing", "all_classes_covered_and_audited": False}
    raw = bound_path.read_bytes()
    bound_digest = sha256(raw).hexdigest()
    bound = json.loads(raw)
    del raw
    certified = {int(mask): value for mask, value in bound["certificate_by_mask"].items()}
    unresolved, unexamined = set(bound["unresolved_mask"]), set(bound["unexamined_mask"])
    all_masks = {row["mask"] for row in classification["representative"]}
    if expected_masks is not None:
        assert expected_masks <= all_masks
        all_masks = expected_masks
    assert not (set(certified) & unresolved or set(certified) & unexamined or unresolved & unexamined)
    assert set(certified) | unresolved | unexamined == all_masks
    assert len(certified) == bound["covered_class_count"]
    assert bound["all_classes_covered"] == (not unresolved and not unexamined)
    method_count, subset_size, quadratic_method = Counter(), Counter(), Counter()
    audited = []
    matrices = {}
    checked_quadratic_ids = set()
    nonuniform_rays = 0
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
            nonuniform_rays += len({value for value in v if value}) > 1
            remainders = certificate["remainder"]
            assert sorted(r["minimum_label"] for r in remainders) == [i for i in BASE.LABELS if v[i]]
            for row in remainders:
                quadratic = bound["quadratic_certificate_by_id"][str(row["matrix_id"])]
                matrix = tuple(map(tuple, quadratic["matrix_twice"]))
                assert matrix == BASE.expanded_remainder(edges, v, row["minimum_label"])
                # Comma-separated canonical integers give an exact compact
                # encoding, not a hash with a possible collision.
                matrix_key = ",".join(str(value) for line in matrix for value in line).encode()
                if matrix_key not in matrices:
                    matrices[matrix_key] = BASE.copositive_by_principal_systems(matrix)
                kind = quadratic["method"]
                quadratic_method[kind] += 1
                if row["matrix_id"] in checked_quadratic_ids:
                    continue
                checked_quadratic_ids.add(row["matrix_id"])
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
        "bound_sha256": bound_digest,
        "primary_covered_class_count": len(certified),
        "primary_unresolved_mask": sorted(unresolved),
        "primary_unexamined_mask": sorted(unexamined),
        "audited_class_count": len(audited),
        "unaudited_certificate_mask": unaudited,
        "all_classes_covered_and_audited": not unresolved and not unexamined and not unaudited,
        "method_count": dict(method_count),
        "ray_support_size_count": dict(sorted(subset_size.items())),
        "nonuniform_ray_class_count": nonuniform_rays,
        "quadratic_method_count": dict(quadratic_method),
        "remainder_count": sum(quadratic_method.values()),
        "unique_remainder_matrix_count": len(matrices),
        "singular_principal_face_count": sum(count[0] for count in matrices.values()),
        "nonsingular_principal_face_count": sum(count[1] for count in matrices.values()),
        "negative_principal_face_count": 0,
        "cpu_seconds": round(process_time() - started, 6),
    }


def file_digest(path):
    digest = sha256()
    with path.open("rb") as stream:
        while block := stream.read(1024 * 1024):
            digest.update(block)
    return digest.hexdigest()


def audit_coverage_manifest(result):
    path = HERE / "six-label-four-missing-coverage.json"
    raw = path.read_bytes()
    manifest = json.loads(raw)
    assert set(manifest["family"]) == set(FAMILY)
    for name in FAMILY:
        row = manifest["family"][name]
        classification = result["family"][name]
        initial = result["certificate_review"][name]
        expected = [(f"six-label-four-missing-{name}-bound.json", initial)]
        if name in result.get("resume_review", {}):
            resumed = result["resume_review"][name]
            expected.append((f"six-label-four-missing-{name}-resume-bound.json", resumed))
            coverage = result["coverage_union"][name]
            assert coverage["all_classes_covered_and_audited"]
            covered_count = coverage["certified_union_class_count"]
        else:
            assert initial["all_classes_covered_and_audited"]
            covered_count = initial["audited_class_count"]
        assert row["classification_file"] == f"six-label-four-missing-{name}-class.json"
        assert file_digest(HERE / row["classification_file"]) == classification["classification_sha256"]
        assert row["classified_class_count"] == classification["class_count"]
        assert row["covered_class_count"] == covered_count == classification["class_count"]
        assert not row["remaining_mask"]
        assert len(row["certificate_source"]) == len(expected)
        for source, (filename, audit) in zip(row["certificate_source"], expected):
            assert source["file"] == filename
            assert source["sha256"] == audit["bound_sha256"] == file_digest(HERE / filename)
            assert source["certified_class_count"] == audit["primary_covered_class_count"]
    total = sum(row["class_count"] for row in result["family"].values())
    assert manifest["all_classes_covered"]
    assert manifest["covered_class_count"] == manifest["classified_class_count"] == total
    return {"primary_manifest_exactly_matches": True,
            "manifest_sha256": sha256(raw).hexdigest(),
            "all_input_hashes_rechecked": True,
            "classified_class_count": total, "covered_and_audited_class_count": total,
            "all_classes_covered_and_audited": True}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cpu-limit", type=float, default=150,
                        help="Cumulative CPU limit for a fresh or continued review campaign")
    parser.add_argument("--phase", choices=("all", "classification", "certificate", "resume", "manifest"), default="all")
    parser.add_argument("--family", nargs="+", choices=tuple(FAMILY))
    parser.add_argument("--output", type=Path, default=HERE / "six-label-four-missing-review.json")
    args = parser.parse_args()
    started = process_time()
    result = {"m": 6, "scope": "All nine exact four-missing-pair graphs on six labels",
              "independent_helper_sha256": sha256(HELPER.read_bytes()).hexdigest(),
              "arithmetic_fixture": BASE.arithmetic_fixture(), "graph_catalog": graph_catalog(),
              "family": {}, "run_history": []}
    if args.phase in ("certificate", "resume", "manifest") or (args.family and args.output.exists()):
        result = json.loads(args.output.read_text())
        assert result["independent_helper_sha256"] == sha256(HELPER.read_bytes()).hexdigest()
    spent = sum(run["cpu_seconds"] for run in result["run_history"])
    deadline = started + max(0, args.cpu_limit - spent)
    selected = args.family or list(FAMILY)
    if args.phase in ("all", "classification"):
        for name in selected:
            result["family"][name] = classify(name, deadline)
            result.get("certificate_review", {}).pop(name, None)
            print(json.dumps({"classification": name,
                              **{k: v for k, v in result["family"][name].items()
                                 if k != "representative"}}), flush=True)
    if args.phase in ("all", "certificate"):
        result.setdefault("certificate_review", {})
        for name in selected:
            result["certificate_review"][name] = audit_certificate(name, result["family"][name], deadline)
            audit = result["certificate_review"][name]
            summary = {k: v for k, v in audit.items() if not k.endswith("_mask")}
            summary.update({k + "_count": len(v) for k, v in audit.items() if k.endswith("_mask")})
            print(json.dumps({"certificate": name, **summary}), flush=True)
    if args.phase == "resume":
        result.setdefault("resume_review", {})
        result.setdefault("coverage_union", {})
        for name in selected:
            initial_path = HERE / f"six-label-four-missing-{name}-bound.json"
            initial_raw = initial_path.read_bytes()
            assert sha256(initial_raw).hexdigest() == result["certificate_review"][name]["bound_sha256"]
            initial = json.loads(initial_raw)
            del initial_raw
            initial_masks = {int(mask) for mask in initial["certificate_by_mask"]}
            expected = set(initial["unresolved_mask"]) | set(initial["unexamined_mask"])
            del initial
            audit = audit_certificate(name, result["family"][name], deadline,
                                      suffix="resume-bound", expected_masks=expected)
            result["resume_review"][name] = audit
            if audit["status"] == "bound_file_missing":
                result["coverage_union"][name] = {"all_classes_covered_and_audited": False}
                continue
            residual = set(audit["primary_unresolved_mask"]) | set(audit["primary_unexamined_mask"])
            resumed_masks = expected - residual
            assert not initial_masks & resumed_masks
            all_masks = {row["mask"] for row in result["family"][name]["representative"]}
            assert initial_masks | resumed_masks | residual == all_masks
            initial_audit = result["certificate_review"][name]
            unaudited = set(initial_audit["unaudited_certificate_mask"]) | set(audit["unaudited_certificate_mask"])
            result["coverage_union"][name] = {
                "classification_class_count": len(all_masks),
                "initial_certified_class_count": len(initial_masks),
                "resume_certified_class_count": len(resumed_masks),
                "certified_union_class_count": len(initial_masks | resumed_masks),
                "initial_and_resume_certified_masks_disjoint": True,
                "residual_mask": sorted(residual),
                "unaudited_certificate_mask": sorted(unaudited),
                "all_classes_covered_and_audited": not residual and not unaudited,
            }
            summary = {k: v for k, v in audit.items() if not k.endswith("_mask")}
            summary.update({k + "_count": len(v) for k, v in audit.items() if k.endswith("_mask")})
            print(json.dumps({"resume_certificate": name, **summary,
                              "coverage_union": {k: v for k, v in result["coverage_union"][name].items()
                                                 if not k.endswith("_mask")}}), flush=True)
    if args.phase == "manifest":
        result["final_coverage_audit"] = audit_coverage_manifest(result)
        print(json.dumps({"coverage_manifest": result["final_coverage_audit"]}), flush=True)
    result["last_run_cpu_seconds"] = round(process_time() - started, 6)
    maximum = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    result["last_run_max_rss_bytes"] = maximum if sys.platform == "darwin" else 1024 * maximum
    result["run_history"].append({"phase": args.phase, "family": selected,
                                  "cpu_seconds": result["last_run_cpu_seconds"],
                                  "max_rss_bytes": result["last_run_max_rss_bytes"]})
    result["campaign_cpu_seconds"] = round(spent + result["last_run_cpu_seconds"], 6)
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"cpu_seconds": result["last_run_cpu_seconds"],
                      "max_rss_bytes": result["last_run_max_rss_bytes"]}), flush=True)


if __name__ == "__main__":
    main()
