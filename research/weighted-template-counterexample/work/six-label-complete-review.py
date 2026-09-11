"""Independent finite classification and exact weighted audit on six labels."""

import argparse
from collections import Counter
from hashlib import sha256
import importlib.util
from itertools import combinations, permutations
import json
from math import comb
from pathlib import Path
import resource
import sys
from time import process_time


HERE = Path(__file__).resolve().parent
HELPER = HERE / "six-label-five-missing-review.py"
SPEC = importlib.util.spec_from_file_location("independent_five_review", HELPER)
FIVE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(FIVE)
BASE = FIVE.BASE
DISTINCT_MASK = sum(1 << position for position in BASE.DISTINCT_POSITION)
OUTGOING = {a: sum(1 << BASE.POSITION[tuple(sorted((a, a, b)))]
                   for b in BASE.LABELS if b != a) for a in BASE.LABELS}


def graph_catalog():
    pairs = BASE.PAIRS
    index = {pair: i for i, pair in enumerate(pairs)}
    result = []
    layers = Counter()
    for count in range(16):
        remaining = {sum(1 << i for i in indices)
                     for indices in combinations(range(15), count)}
        while remaining:
            canonical = min(remaining)
            edges = tuple(pair for i, pair in enumerate(pairs) if canonical & (1 << i))
            orbit = {sum(1 << index[tuple(sorted((p[a], p[b])))] for a, b in edges)
                     for p in permutations(BASE.LABELS)}
            assert orbit <= remaining
            remaining.difference_update(orbit)
            result.append({"graph_mask": canonical, "missing_pair_count": count,
                           "missing_pair": [list(p) for p in edges],
                           "labeled_graph_count": len(orbit),
                           "automorphism_count": 720 // len(orbit)})
            layers[count] += 1
        assert sum(row["labeled_graph_count"] for row in result
                   if row["missing_pair_count"] == count) == comb(15, count)
    assert sum(row["labeled_graph_count"] for row in result) == 1 << 15
    return {"labeled_graph_count": 1 << 15, "unlabeled_graph_count": len(result),
            "graph_count_by_missing_pair_count": dict(sorted(layers.items())),
            "representative": result}


def local_star_audit():
    checks = 0
    for sink in BASE.LABELS:
        leaves = [i for i in BASE.LABELS if i != sink]
        repeated = sum(1 << BASE.POSITION[tuple(sorted((i, i, sink)))] for i in leaves)
        for i in leaves:
            for j in leaves:
                if i == j:
                    continue
                bit = 1 << BASE.POSITION[tuple(sorted((i, i, j)))]
                possible = [clause ^ bit for clause in BASE.CLAUSES if clause & bit
                            and (repeated | DISTINCT_MASK) & (clause ^ bit) == clause ^ bit]
                expected = ((1 << BASE.POSITION[tuple(sorted((i, i, sink)))])
                            | (1 << BASE.POSITION[tuple(sorted((i, j, sink)))]))
                assert possible == [expected]
                checks += 1
        star = repeated | sum(1 << BASE.POSITION[tuple(sorted((sink, i, j)))]
                              for i, j in combinations(leaves, 2))
        assert not any(star & clause == clause for clause in BASE.CLAUSES)
        for triple in combinations(leaves, 3):
            augmented = star | (1 << BASE.POSITION[triple])
            assert any(augmented & clause == clause for clause in BASE.CLAUSES)
        assert not any(FIVE.legal_extension(star, i, j)
                       for i in leaves for j in leaves if i != j)
    return {"incoming_star_labelings_checked": 6, "directed_missing_arc_checks": checks,
            "all_leaf_triples_blocked_by_star_K4": True,
            "star_templates_literal_checked_and_fully_maximal": True}


def classify(graph, deadline):
    started = process_time()
    missing = set(map(tuple, graph["missing_pair"]))
    pairs = [pair for pair in BASE.PAIRS if pair not in missing]
    arc_bits = [(1 << BASE.POSITION[a, a, b], 1 << BASE.POSITION[a, b, b]) for a, b in pairs]
    requirements = [tuple(clause ^ (1 << position) for clause in BASE.CLAUSES
                          if clause.bit_count() == 3 and clause & (1 << position))
                    for position in BASE.DISTINCT_POSITION]
    masks = set()
    conflicts, candidates_by_orientation = Counter(), Counter()
    skipped = candidates_seen = extendible = 0
    for orientation in range(1 << len(pairs)):
        assert process_time() < deadline, "Independent classification CPU cap reached"
        repeated = sum(bits[(orientation >> j) & 1] for j, bits in enumerate(arc_bits))
        prune = next(((i, j) for a, b in sorted(missing) for i, j in ((a, b), (b, a))
                      if not repeated & OUTGOING[i]), None)
        if prune is not None:
            i, j = prune
            bit = 1 << BASE.POSITION[tuple(sorted((i, i, j)))]
            # Verify the extension for every possible distinct-edge subset,
            # by checking only literal clauses containing the new edge.
            upper = repeated | DISTINCT_MASK | bit
            assert not any(upper & clause == clause for clause in BASE.CLAUSES if clause & bit)
            skipped += 1
            continue
        eligible = sum(1 << j for j, required in enumerate(requirements)
                       if all(repeated & clause != clause for clause in required))
        conflicts[sum(eligible & q == q for q in BASE.K4)] += 1
        candidates = BASE.maximal_h(eligible)
        candidates_by_orientation[len(candidates)] += 1
        for distinct in candidates:
            candidates_seen += 1
            assert distinct & eligible == distinct
            assert not any(distinct & q == q for q in BASE.K4)
            absent = eligible ^ distinct
            while absent:
                bit = absent & -absent
                absent ^= bit
                assert any((distinct | bit) & q == q for q in BASE.K4)
            complete = repeated | sum(1 << position for j, position in enumerate(BASE.DISTINCT_POSITION)
                                      if distinct & (1 << j))
            assert not any(complete & clause == clause for clause in BASE.CLAUSES)
            if any(FIVE.legal_extension(complete, i, j) for a, b in sorted(missing)
                   for i, j in ((a, b), (b, a))):
                extendible += 1
                continue
            assert complete not in masks
            masks.add(complete)
    automorphisms = [p for p in permutations(BASE.LABELS)
                    if {tuple(sorted((p[a], p[b]))) for a, b in missing} == missing]
    assert len(automorphisms) == graph["automorphism_count"]
    maps = [tuple(BASE.POSITION[tuple(sorted(p[i] for i in edge))] for edge in BASE.POSITIONS)
            for p in automorphisms]
    remaining = set(masks)
    representatives = []
    for representative in sorted(masks):
        if representative not in remaining:
            continue
        orbit = {BASE.transform(representative, mapping) for mapping in maps}
        assert orbit <= remaining
        remaining.difference_update(orbit)
        representatives.append([representative, len(orbit)])
    assert not remaining
    assert candidates_seen == extendible + len(masks)
    return {"graph_mask": graph["graph_mask"], "missing_pair_count": len(missing),
            "missing_pair": graph["missing_pair"], "orientation_count": 1 << len(pairs),
            "automorphism_count": len(maps), "skipped_orientation_count": skipped,
            "processed_orientation_count": (1 << len(pairs)) - skipped,
            "processed_maximal_H_count": candidates_seen, "extendible_H_count": extendible,
            "fully_maximal_labeled_count": len(masks), "class_count": len(representatives),
            "processed_conflict_count_histogram": dict(sorted(conflicts.items())),
            "processed_H_count_per_orientation_histogram": dict(sorted(candidates_by_orientation.items())),
            "sorted_labeled_mask_sha256": BASE.digest_masks(masks),
            "all_skipped_orientations_have_universally_legal_extension": True,
            "all_generated_templates_literal_checked": True,
            "all_H_sets_directly_checked_maximal_with_arcs_fixed": True,
            "all_survivors_literal_checked_arc_maximal": True,
            "representative": representatives, "cpu_seconds": round(process_time() - started, 6)}


def compare_classification(result):
    raw = (HERE / "six-label-complete-catalog.json").read_bytes()
    primary = json.loads(raw)
    expected = [row for row in result["graph_catalog"]["representative"]
                if row["missing_pair_count"] in range(6, 10)]
    assert primary == {"m": 6, "missing_pair_count_range": [6, 9], "family": expected}
    hashes = {"six-label-complete-catalog.json": sha256(raw).hexdigest()}
    total = 0
    for count in range(6, 10):
        name = f"six-label-complete-r{count}-class.json"
        raw = (HERE / name).read_bytes()
        primary = json.loads(raw)
        families = {key: row for key, row in result["family"].items()
                    if row["missing_pair_count"] == count}
        assert set(primary) == set(families)
        for key, row in families.items():
            actual = primary[key]
            assert actual["schema"] == "compact-fully-maximal-class-v1"
            assert actual["record_schema"] == ["mask", "fixed_graph_orbit_size"]
            assert actual["record"] == row["representative"]
            for field in ("graph_mask", "missing_pair_count", "missing_pair", "automorphism_count",
                          "fully_maximal_labeled_count", "sorted_labeled_mask_sha256"):
                assert actual[field] == row[field]
            assert actual["fully_maximal_class_count"] == row["class_count"]
            assert actual["orientation_total"] == row["orientation_count"]
            counts = actual["screening_count"]
            for supplied, independent in (("orientation_pruned_zero_outdegree", "skipped_orientation_count"),
                                           ("orientation_enumerated", "processed_orientation_count"),
                                           ("maximal_H_examined_after_orientation_prune", "processed_maximal_H_count"),
                                           ("maximal_H_rejected_by_arc_extension", "extendible_H_count")):
                assert counts.get(supplied, 0) == row[independent]
            total += row["class_count"]
        hashes[name] = sha256(raw).hexdigest()
    assert total == sum(row["class_count"] for row in result["family"].values())
    return {"all_classifications_exactly_match": True, "all_screening_counts_exactly_match": True,
            "class_count": total, "input_sha256": hashes}


def audit_bound(family, bound, deadline):
    started = process_time()
    assert bound["schema"] == "compact-weighted-bound-v1"
    assert bound["graph_mask"] == family["graph_mask"]
    proofs = {int(mask): proof for mask, proof in bound["proof_by_mask"].items()}
    assert len(proofs) == len(bound["proof_by_mask"])
    expected = {row[0] for row in family["representative"]}
    assert proofs.keys() == expected
    assert not bound["true_unresolved_mask"] and not bound["unexamined_mask"]
    assert bound["all_classes_covered"]
    assert bound["survivor_class_count"] == bound["certified_survivor_count"] == len(expected)
    methods, supports = Counter(), Counter()
    matrices = {}
    remainders = nonuniform = 0
    for mask, proof in proofs.items():
        assert process_time() < deadline, "Independent certificate CPU cap reached"
        edges = {edge for i, edge in enumerate(BASE.POSITIONS) if mask & (1 << i)}
        method = proof[0]
        if method == "merge":
            assert len(proof) == 3
            _, i, j = proof
            assert type(i) is int and type(j) is int and i in BASE.LABELS and j in BASE.LABELS and i != j
            assert tuple(sorted((i, i, j))) not in edges and tuple(sorted((i, j, j))) not in edges
            direction = [int(a == i) - int(a == j) for a in BASE.LABELS]
            assert BASE.density(edges, direction) == 0
            for k in BASE.LABELS:
                if k in (i, j):
                    continue
                center = [int(a == k) for a in BASE.LABELS]
                plus = [a + b for a, b in zip(center, direction)]
                minus = [a - b for a, b in zip(center, direction)]
                assert BASE.density(edges, plus) + BASE.density(edges, minus) - 2 * BASE.density(edges, center) >= 0
        else:
            assert method == "ray" and len(proof) == 7
            direction = proof[1:]
            assert all(type(value) is int and value >= 0 for value in direction) and any(direction)
            supports[sum(value > 0 for value in direction)] += 1
            nonuniform += len({value for value in direction if value}) > 1
            for minimum, value in enumerate(direction):
                if not value:
                    continue
                matrix = BASE.expanded_remainder(edges, direction, minimum)
                key = ",".join(str(entry) for line in matrix for entry in line).encode()
                if key not in matrices:
                    matrices[key] = BASE.copositive_by_principal_systems(matrix)
                remainders += 1
        methods[method] += 1
    assert dict(methods) == bound["method_count"]
    return {"all_classes_covered_and_audited": True, "class_count": len(expected),
            "method_count": dict(methods), "ray_support_size_count": dict(sorted(supports.items())),
            "nonuniform_ray_count": nonuniform, "remainder_count": remainders,
            "unique_matrix_count": len(matrices),
            "singular_principal_face_count": sum(count[0] for count in matrices.values()),
            "nonsingular_principal_face_count": sum(count[1] for count in matrices.values()),
            "negative_principal_face_count": 0, "cpu_seconds": round(process_time() - started, 6)}


def audit_certificates(result, deadline):
    result["certificate_review"] = {}
    hashes = {}
    for count in range(6, 10):
        name = f"six-label-complete-r{count}-bound.json"
        raw = (HERE / name).read_bytes()
        bounds = json.loads(raw)
        families = {key: row for key, row in result["family"].items()
                    if row["missing_pair_count"] == count}
        assert set(bounds) == set(families)
        for key, family in families.items():
            audit = audit_bound(family, bounds[key], deadline)
            result["certificate_review"][key] = audit
        hashes[name] = sha256(raw).hexdigest()
        print(json.dumps({"certificate_layer": count,
                          "audited_class_count": sum(result["certificate_review"][key]["class_count"] for key in families)}), flush=True)
    return hashes


def audit_manifest(result, bound_hashes):
    path = HERE / "six-label-complete-coverage.json"
    raw = path.read_bytes()
    manifest = json.loads(raw)
    assert manifest["schema"] == "compact-six-label-coverage-v1"
    hashes = {**result["classification_review"]["input_sha256"], **bound_hashes}
    assert manifest["input_sha256"] == hashes
    assert all(sha256((HERE / name).read_bytes()).hexdigest() == digest for name, digest in hashes.items())
    assert all(sha256((HERE / name).read_bytes()).hexdigest() == digest
               for name, digest in manifest["dependency_sha256"].items())
    sources = {"six_label_complete.py", "six_label_five_missing.py", "six_label_sparse.py",
               "six-label-complete-review.py", HELPER.name, FIVE.HELPER.name}
    source_hashes = {name: sha256((HERE / name).read_bytes()).hexdigest() for name in sorted(sources)}
    assert source_hashes[HELPER.name] == result["helper_sha256"]
    assert source_hashes[FIVE.HELPER.name] == result["literal_helper_sha256"]
    for name in bound_hashes:
        bounds = json.loads((HERE / name).read_bytes())
        assert all(set(proof[1:]) <= {0, 1} for family in bounds.values()
                   for proof in family["proof_by_mask"].values() if proof[0] == "ray")
    assert set(result["family"]) == set(result["certificate_review"])
    expected_rows = []
    counts = Counter()
    for key, family in result["family"].items():
        audit = result["certificate_review"][key]
        assert audit["all_classes_covered_and_audited"]
        expected_rows.append({"graph_mask": int(key), "missing_pair_count": family["missing_pair_count"],
                              "class_count": family["class_count"], "method_count": audit["method_count"],
                              "true_unresolved_mask": [], "unexamined_mask": []})
        counts.update(audit["method_count"])
        counts["fully_maximal_labeled"] += family["fully_maximal_labeled_count"]
        counts["fully_maximal_class"] += family["class_count"]
        counts["true_unresolved"] += 0
        counts["unexamined"] += 0
    assert manifest["family"] == expected_rows
    assert manifest["count"] == dict(counts) and manifest["all_classes_covered"]
    audits = result["certificate_review"].values()
    totals = {field: sum(row[field] for row in audits)
              for field in ("remainder_count", "unique_matrix_count", "singular_principal_face_count",
                            "nonsingular_principal_face_count", "negative_principal_face_count", "nonuniform_ray_count")}
    assert totals["singular_principal_face_count"] + totals["nonsingular_principal_face_count"] == 63 * totals["unique_matrix_count"]
    return {"manifest_sha256": sha256(raw).hexdigest(), "all_classes_covered_and_audited": True,
            "all_classification_and_bound_input_hashes_rechecked": True,
            "all_primary_dependency_hashes_rechecked": True,
            "proof_and_residual_partition_checked": True, "all_stored_rays_are_zero_one": True,
            "source_sha256": source_hashes, "count": dict(counts), **totals}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--phase", choices=("catalog", "classification", "certificate", "manifest", "all"), default="all")
    parser.add_argument("--cpu-limit", type=float, default=100)
    parser.add_argument("--output", type=Path, default=HERE / "six-label-complete-review.json")
    args = parser.parse_args()
    started = process_time()
    if args.phase in ("certificate", "manifest"):
        result = json.loads(args.output.read_text())
        result.setdefault("classification_cpu_seconds", result["cpu_seconds"])
        assert result["helper_sha256"] == sha256(HELPER.read_bytes()).hexdigest()
        assert result["literal_helper_sha256"] == sha256(FIVE.HELPER.read_bytes()).hexdigest()
        result.pop("final_coverage_review", None)
    else:
        result = {"scope": "Complete six-label exclusion: independent final-layer review",
                  "m": 6, "helper_sha256": sha256(HELPER.read_bytes()).hexdigest(),
                  "literal_helper_sha256": sha256(FIVE.HELPER.read_bytes()).hexdigest(),
                  "graph_catalog": graph_catalog(), "star_review": local_star_audit()}
        print(json.dumps({"catalog_counts": result["graph_catalog"]["graph_count_by_missing_pair_count"],
                          "star_review": result["star_review"]}), flush=True)
    if args.phase in ("classification", "all"):
        result["family"] = {}
        for graph in result["graph_catalog"]["representative"]:
            if graph["missing_pair_count"] not in range(6, 10):
                continue
            row = classify(graph, started + args.cpu_limit)
            result["family"][str(graph["graph_mask"])] = row
            print(json.dumps({key: row[key] for key in ("graph_mask", "missing_pair_count", "class_count",
                                                       "fully_maximal_labeled_count", "cpu_seconds")}), flush=True)
        result["classification_cpu_seconds"] = round(process_time() - started, 6)
    if args.phase in ("certificate", "all"):
        certificate_start = process_time()
        result["classification_review"] = compare_classification(result)
        result["arithmetic_fixture"] = BASE.arithmetic_fixture()
        bound_hashes = audit_certificates(result, started + args.cpu_limit)
        result["final_coverage_review"] = audit_manifest(result, bound_hashes)
        result["certificate_cpu_seconds"] = round(process_time() - certificate_start, 6)
        print(json.dumps(result["final_coverage_review"]), flush=True)
    if args.phase == "manifest":
        assert compare_classification(result) == result["classification_review"]
        previous = json.loads((HERE / "six-label-complete-coverage.json").read_bytes())
        bound_hashes = {name: digest for name, digest in previous["input_sha256"].items() if "-bound." in name}
        result["final_coverage_review"] = audit_manifest(result, bound_hashes)
        result["manifest_cpu_seconds"] = round(process_time() - started, 6)
        print(json.dumps(result["final_coverage_review"]), flush=True)
    result["cpu_seconds"] = round(process_time() - started, 6)
    result["campaign_cpu_seconds"] = round(result.get("classification_cpu_seconds", result["cpu_seconds"])
                                            + result.get("certificate_cpu_seconds", 0)
                                            + result.get("manifest_cpu_seconds", 0), 6)
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    result["max_rss_bytes"] = max(result.get("max_rss_bytes", 0), rss if sys.platform == "darwin" else 1024 * rss)
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"cpu_seconds": result["cpu_seconds"], "max_rss_bytes": result["max_rss_bytes"]}), flush=True)


if __name__ == "__main__":
    main()
