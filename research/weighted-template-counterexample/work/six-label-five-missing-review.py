"""Independent review of compact six-label, five-missing-pair certificates."""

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
BASE.determinant = lru_cache(maxsize=40000)(BASE.determinant.__wrapped__)


def graph_catalog():
    pairs = BASE.PAIRS
    index = {pair: i for i, pair in enumerate(pairs)}
    remaining = {sum(1 << i for i in indices) for indices in combinations(range(15), 5)}
    assert len(remaining) == 3003
    result = []
    while remaining:
        canonical = min(remaining)
        edges = tuple(pair for i, pair in enumerate(pairs) if canonical & (1 << i))
        orbit = {sum(1 << index[tuple(sorted((p[a], p[b])))] for a, b in edges)
                 for p in permutations(BASE.LABELS)}
        assert orbit <= remaining
        remaining.difference_update(orbit)
        result.append({"mask": canonical, "missing_pair": [list(p) for p in edges],
                       "labeled_graph_count": len(orbit), "automorphism_count": 720 // len(orbit)})
    assert sum(row["labeled_graph_count"] for row in result) == 3003
    return {"labeled_graph_count": 3003, "unlabeled_graph_count": len(result), "representative": result}


def classify(graph, deadline):
    started = process_time()
    missing = set(map(tuple, graph["missing_pair"]))
    pairs = [pair for pair in BASE.PAIRS if pair not in missing]
    assert len(pairs) == 10
    arc_bits = [(1 << BASE.POSITION[a, a, b], 1 << BASE.POSITION[a, b, b]) for a, b in pairs]
    requirements = [tuple(clause ^ (1 << position) for clause in BASE.CLAUSES
                          if clause.bit_count() == 3 and clause & (1 << position))
                    for position in BASE.DISTINCT_POSITION]
    assert all(len(required) == 3 for required in requirements)
    masks = set()
    conflicts, candidates_by_orientation = Counter(), Counter()
    for orientation in range(1 << len(pairs)):
        assert process_time() < deadline, "Independent classification CPU cap reached"
        repeated = sum(bits[(orientation >> j) & 1] for j, bits in enumerate(arc_bits))
        eligible = sum(1 << j for j, required in enumerate(requirements)
                       if all(repeated & clause != clause for clause in required))
        conflicts[sum(eligible & q == q for q in BASE.K4)] += 1
        candidates = BASE.maximal_h(eligible)
        candidates_by_orientation[len(candidates)] += 1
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
    permutations_preserving = [p for p in permutations(BASE.LABELS)
                              if {tuple(sorted((p[a], p[b]))) for a, b in missing} == missing]
    assert len(permutations_preserving) == graph["automorphism_count"]
    maps = [tuple(BASE.POSITION[tuple(sorted(p[i] for i in e))] for e in BASE.POSITIONS)
            for p in permutations_preserving]
    remaining = set(masks)
    representatives = []
    # A sorted traversal has the same minimum-orbit convention as repeatedly
    # taking min(remaining), while avoiding quadratic rescanning of the set.
    for representative in sorted(masks):
        assert process_time() < deadline, "Independent canonicalization CPU cap reached"
        if representative not in remaining:
            continue
        orbit = {BASE.transform(representative, mapping) for mapping in maps}
        assert orbit <= remaining
        remaining.difference_update(orbit)
        representatives.append([representative, len(orbit)])
    assert not remaining
    assert sum(row[1] for row in representatives) == len(masks)
    return {"graph_mask": graph["mask"], "missing_pair": graph["missing_pair"],
            "orientation_count": 1024, "automorphism_count": len(maps),
            "maximal_H_labeled_count": len(masks), "class_count": len(representatives),
            "conflict_count_histogram": dict(sorted(conflicts.items())),
            "maximal_H_count_per_orientation_histogram": dict(sorted(candidates_by_orientation.items())),
            "sorted_labeled_mask_sha256": BASE.digest_masks(masks),
            "all_labeled_templates_literal_checked": True,
            "all_H_sets_directly_checked_maximal_with_arcs_fixed": True,
            "representative": representatives, "cpu_seconds": round(process_time() - started, 6)}


def compare_catalog(result):
    path = HERE / "six-label-five-missing-catalog.json"
    raw = path.read_bytes()
    primary = json.loads(raw)
    expected = [{"graph_mask": row["mask"], **{k: v for k, v in row.items() if k != "mask"}}
                for row in result["graph_catalog"]["representative"]]
    assert primary["family"] == expected
    assert primary["m"] == 6 and primary["missing_pair_count"] == 5
    assert primary["isomorphism_class_count"] == len(expected) == 15
    assert primary["labeled_graph_count"] == 3003
    return {"primary_catalog_exactly_matches": True, "catalog_sha256": sha256(raw).hexdigest()}


def legal_extension(mask, source, target):
    assert type(source) is int and type(target) is int
    assert source in BASE.LABELS and target in BASE.LABELS and source != target
    bit = 1 << BASE.POSITION[tuple(sorted((source, source, target)))]
    opposite = 1 << BASE.POSITION[tuple(sorted((source, target, target)))]
    assert not mask & (bit | opposite)
    augmented = mask | bit
    return not any(augmented & clause == clause for clause in BASE.CLAUSES)


def compare_and_extend(graph_mask, family, deadline):
    started = process_time()
    path = HERE / f"six-label-five-missing-g{graph_mask}-class.json"
    raw = path.read_bytes()
    primary = json.loads(raw)
    assert primary["schema"] == "compact-maximal-H-class-v1"
    assert primary["record_schema"] == ["mask", "fixed_graph_orbit_size", "extension_or_null"]
    assert [row[:2] for row in primary["record"]] == family["representative"]
    for key in ("graph_mask", "missing_pair", "orientation_count", "automorphism_count",
                "maximal_H_labeled_count", "class_count", "sorted_labeled_mask_sha256"):
        assert primary[key] == family[key]
    assert primary["conflict_count_histogram"] == {str(k): v for k, v in family["conflict_count_histogram"].items()}
    missing = set(map(tuple, family["missing_pair"]))
    survivors = []
    extension_count = 0
    for mask, orbit, proof in primary["record"]:
        assert process_time() < deadline, "Extension audit CPU cap reached"
        if proof is None:
            assert not any(legal_extension(mask, i, j) for a, b in missing
                           for i, j in ((a, b), (b, a)))
            survivors.append(mask)
        else:
            assert len(proof) == 3 and proof[0] == "extend"
            _, i, j = proof
            assert tuple(sorted((i, j))) in missing
            assert legal_extension(mask, i, j)
            extension_count += 1
    assert extension_count == primary["extension_class_count"]
    assert len(survivors) == primary["arc_maximal_survivor_count"]
    assert extension_count + len(survivors) == family["class_count"]
    return {"primary_classification_exactly_matches": True,
            "classification_sha256": sha256(raw).hexdigest(),
            "all_recorded_extensions_literal_checked": True,
            "all_survivors_checked_arc_maximal": True,
            "extension_class_count": extension_count,
            "arc_maximal_survivor_count": len(survivors), "survivor_mask": survivors,
            "cpu_seconds": round(process_time() - started, 6)}


def audit_survivor(graph_mask, family, comparison, deadline):
    started = process_time()
    class_path = HERE / f"six-label-five-missing-g{graph_mask}-class.json"
    assert sha256(class_path.read_bytes()).hexdigest() == comparison["classification_sha256"]
    path = HERE / f"six-label-five-missing-g{graph_mask}-bound.json"
    if not path.exists():
        return {"status": "bound_file_missing", "all_classes_covered_and_audited": False}
    raw = path.read_bytes()
    bound = json.loads(raw)
    assert bound["schema"] == "compact-weighted-bound-v1"
    assert bound["graph_mask"] == int(graph_mask)
    proofs = {int(mask): proof for mask, proof in bound["proof_by_mask"].items()}
    assert len(proofs) == len(bound["proof_by_mask"])
    unresolved, unexamined = set(bound["true_unresolved_mask"]), set(bound["unexamined_mask"])
    assert len(unresolved) == len(bound["true_unresolved_mask"])
    assert len(unexamined) == len(bound["unexamined_mask"])
    assert not (set(proofs) & unresolved or set(proofs) & unexamined or unresolved & unexamined)
    survivors = set(comparison["survivor_mask"])
    assert set(proofs) | unresolved | unexamined == survivors
    assert bound["survivor_class_count"] == len(survivors)
    assert bound["certified_survivor_count"] == len(proofs)
    assert bound["all_classes_covered"] == (not unresolved and not unexamined)
    methods, support_sizes = Counter(), Counter()
    nonuniform = remainders = 0
    matrices = {}
    audited = []
    for mask, proof in proofs.items():
        if process_time() >= deadline:
            break
        edges = {e for i, e in enumerate(BASE.POSITIONS) if mask & (1 << i)}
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
            support_sizes[sum(value > 0 for value in direction)] += 1
            nonuniform += len({value for value in direction if value}) > 1
            # Every possible minimizing label is checked directly; compact
            # input cannot omit a difficult remainder or provide its own matrix.
            for minimum, value in enumerate(direction):
                if not value:
                    continue
                matrix = BASE.expanded_remainder(edges, direction, minimum)
                key = ",".join(str(value) for line in matrix for value in line).encode()
                if key not in matrices:
                    matrices[key] = BASE.copositive_by_principal_systems(matrix)
                remainders += 1
        audited.append(mask)
        methods[method] += 1
    unaudited = sorted(set(proofs) - set(audited))
    if not unaudited:
        assert dict(methods) == bound["method_count"]
    covered = comparison["extension_class_count"] + len(audited)
    assert covered <= family["class_count"]
    return {"status": "passed" if not unaudited else "audit_cpu_cap_reached",
            "bound_sha256": sha256(raw).hexdigest(),
            "primary_certified_survivor_count": len(proofs), "audited_survivor_count": len(audited),
            "method_count": dict(methods), "ray_support_size_count": dict(sorted(support_sizes.items())),
            "nonuniform_ray_count": nonuniform, "remainder_count": remainders,
            "unique_matrix_count": len(matrices),
            "singular_principal_face_count": sum(count[0] for count in matrices.values()),
            "nonsingular_principal_face_count": sum(count[1] for count in matrices.values()),
            "negative_principal_face_count": 0,
            "true_unresolved_mask": sorted(unresolved), "unexamined_mask": sorted(unexamined),
            "unaudited_proof_mask": unaudited,
            "covered_and_audited_class_count": covered,
            "all_classes_covered_and_audited": not unresolved and not unexamined and not unaudited,
            "cpu_seconds": round(process_time() - started, 6)}


def audit_manifest(result):
    path = HERE / "six-label-five-missing-coverage.json"
    raw = path.read_bytes()
    manifest = json.loads(raw)
    assert manifest["schema"] == "compact-proof-coverage-v1"
    assert set(manifest["family"]) == set(result["family"]) == set(result["survivor_review"])
    assert compare_catalog(result) == result["catalog_review"]
    methods = Counter()
    total_classes = 0
    for key, family in result["family"].items():
        comparison = result["classification_review"][key]
        survivor = result["survivor_review"][key]
        row = manifest["family"][key]
        assert survivor["all_classes_covered_and_audited"]
        assert row["class_file"] == f"six-label-five-missing-g{key}-class.json"
        assert row["bound_file"] == f"six-label-five-missing-g{key}-bound.json"
        assert row["class_sha256"] == comparison["classification_sha256"] == sha256((HERE / row["class_file"]).read_bytes()).hexdigest()
        bound_raw = (HERE / row["bound_file"]).read_bytes()
        assert row["bound_sha256"] == survivor["bound_sha256"] == sha256(bound_raw).hexdigest()
        bound = json.loads(bound_raw)
        all_masks = {record[0] for record in family["representative"]}
        survivor_masks = set(comparison["survivor_mask"])
        extension_masks = all_masks - survivor_masks
        proof_masks = {int(mask) for mask in bound["proof_by_mask"]}
        assert proof_masks == survivor_masks
        assert not extension_masks & proof_masks
        assert extension_masks | proof_masks == all_masks
        assert all(set(proof[1:]) <= {0, 1} for proof in bound["proof_by_mask"].values() if proof[0] == "ray")
        expected = Counter(survivor["method_count"])
        expected["extend"] = comparison["extension_class_count"]
        assert dict(expected) == row["method_count"]
        assert row["class_count"] == family["class_count"] == survivor["covered_and_audited_class_count"]
        assert not row["remaining_mask"]
        methods.update(expected)
        total_classes += family["class_count"]
    assert manifest["method_count"] == dict(methods)
    assert manifest["classified_class_count"] == manifest["covered_class_count"] == total_classes
    assert manifest["all_classes_covered"]
    audits = list(result["survivor_review"].values())
    return {"manifest_sha256": sha256(raw).hexdigest(), "primary_manifest_exactly_matches": True,
            "all_primary_input_hashes_rechecked": True,
            "extension_and_survivor_masks_disjoint_and_exhaustive": True,
            "class_count": total_classes, "method_count": dict(methods),
            "all_classes_covered_and_audited": True, "all_stored_rays_are_zero_one": True,
            "remainder_count": sum(row["remainder_count"] for row in audits),
            "unique_matrix_count_summed_within_families": sum(row["unique_matrix_count"] for row in audits),
            "singular_principal_face_count": sum(row["singular_principal_face_count"] for row in audits),
            "nonsingular_principal_face_count": sum(row["nonsingular_principal_face_count"] for row in audits),
            "negative_principal_face_count": 0}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--phase", choices=("catalog", "classification", "comparison", "certificate", "manifest", "all"), default="all")
    parser.add_argument("--graph", nargs="+", type=int)
    parser.add_argument("--cpu-limit", type=float, default=150)
    parser.add_argument("--output", type=Path, default=HERE / "six-label-five-missing-review.json")
    args = parser.parse_args()
    started = process_time()
    result = {"m": 6, "missing_pair_count": 5,
              "independent_helper_sha256": sha256(HELPER.read_bytes()).hexdigest(),
              "graph_catalog": graph_catalog()}
    if args.phase in ("comparison", "certificate", "manifest"):
        result = json.loads(args.output.read_text())
        assert result["independent_helper_sha256"] == sha256(HELPER.read_bytes()).hexdigest()
    if args.phase in ("comparison", "certificate"):
        result.pop("final_coverage_review", None)
    spent = result.get("campaign_cpu_seconds", result.get("cpu_seconds", 0))
    deadline = started + max(0, args.cpu_limit - spent)
    selected = [str(mask) for mask in args.graph] if args.graph else [str(row["mask"]) for row in result["graph_catalog"]["representative"]]
    if args.phase in ("classification", "all"):
        result["family"] = {}
        for graph in result["graph_catalog"]["representative"]:
            row = classify(graph, deadline)
            result["family"][str(graph["mask"])] = row
            print(json.dumps({k: v for k, v in row.items() if k != "representative"}), flush=True)
    if args.phase in ("comparison", "all"):
        result["catalog_review"] = compare_catalog(result)
        result.setdefault("classification_review", {})
        for graph_mask in selected:
            audit = compare_and_extend(graph_mask, result["family"][graph_mask], deadline)
            result["classification_review"][graph_mask] = audit
            print(json.dumps({"comparison_graph": graph_mask,
                              **{k: v for k, v in audit.items() if not k.endswith("_mask")}}), flush=True)
    if args.phase in ("certificate", "all"):
        result["arithmetic_fixture"] = BASE.arithmetic_fixture()
        result.setdefault("survivor_review", {})
        for graph_mask in selected:
            audit = audit_survivor(graph_mask, result["family"][graph_mask],
                                   result["classification_review"][graph_mask], deadline)
            result["survivor_review"][graph_mask] = audit
            brief = {k: v for k, v in audit.items() if not k.endswith("_mask")}
            brief.update({k + "_count": len(v) for k, v in audit.items() if k.endswith("_mask")})
            print(json.dumps({"certificate_graph": graph_mask, **brief}), flush=True)
    if args.phase == "manifest" or (args.phase == "all"
                                     and set(result["survivor_review"]) == set(result["family"])
                                     and all(row.get("all_classes_covered_and_audited") for row in result["survivor_review"].values())):
        result["final_coverage_review"] = audit_manifest(result)
        print(json.dumps({"final_coverage_review": result["final_coverage_review"]}), flush=True)
    previous_run_cpu = result.get("cpu_seconds")
    result["cpu_seconds"] = round(process_time() - started, 6)
    if args.phase == "all":
        result["full_review_cpu_seconds"] = result["cpu_seconds"]
    elif args.phase == "manifest" and "full_review_cpu_seconds" not in result:
        result["full_review_cpu_seconds"] = previous_run_cpu
    result["campaign_cpu_seconds"] = round(spent + result["cpu_seconds"], 6)
    maximum = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    result["max_rss_bytes"] = max(result.get("max_rss_bytes", 0), maximum if sys.platform == "darwin" else 1024 * maximum)
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"cpu_seconds": result["cpu_seconds"], "campaign_cpu_seconds": result["campaign_cpu_seconds"],
                      "max_rss_bytes": result["max_rss_bytes"]}), flush=True)


if __name__ == "__main__":
    main()
