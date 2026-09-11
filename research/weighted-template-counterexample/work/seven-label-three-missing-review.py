"""Bounded independent review of the seven-label three-missing-pair layer."""

import argparse
from collections import Counter
from functools import lru_cache
from hashlib import sha256
import importlib.util
from itertools import combinations, permutations, product
import json
from pathlib import Path
import resource
import sys
from time import process_time


HERE = Path(__file__).resolve().parent
HELPER = HERE / "seven-label-adjacent-review.py"
SPEC = importlib.util.spec_from_file_location("independent_seven_review", HELPER)
BASE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(BASE)
FAMILY = {"triangle": ((0, 1), (0, 2), (1, 2)),
          "star": ((0, 1), (0, 2), (0, 3)),
          "path": ((0, 1), (1, 2), (2, 3)),
          "path_pair": ((0, 1), (0, 2), (3, 4))}
EXPECTED = {"triangle": (144, 2208), "star": (36, 7360), "path": (12, 21888), "path_pair": (8, 33792)}
ARC_CLAUSES = {(a, b): tuple(clause for clause in BASE.CLAUSES if clause & BASE.repeated_bit(a, b))
               for a in BASE.LABELS for b in BASE.LABELS if a != b}
assert all(len(row) == 6 for row in ARC_CLAUSES.values())


def legal_extensions(mask, missing):
    result = []
    for a, b in missing:
        assert not mask & (BASE.repeated_bit(a, b) | BASE.repeated_bit(b, a))
        for i, j in ((a, b), (b, a)):
            augmented = mask | BASE.repeated_bit(i, j)
            if not any(augmented & clause == clause for clause in ARC_CLAUSES[i, j]):
                result.append((i, j))
    return result


def actions(missing):
    pairs = [pair for pair in BASE.PAIRS if pair not in missing]
    index = {pair: i for i, pair in enumerate(pairs)}
    group = [p for p in permutations(BASE.LABELS)
             if {tuple(sorted((p[a], p[b]))) for a, b in missing} == set(missing)]
    maps = []
    fixed_sum = 0
    for p in group:
        mapping = [index[tuple(sorted((p[a], p[b])))] for a, b in pairs]
        flips = [p[a] > p[b] for a, b in pairs]
        reversal = sum(1 << mapping[i] for i in range(18) if flips[i])
        tables = tuple(tuple(BASE.transform(word << (6 * block), mapping) for word in range(64)) for block in range(3))
        maps.append((reversal, tables))
        remaining = set(range(18))
        cycles, consistent = 0, True
        while remaining:
            first = min(remaining)
            position, parity = first, False
            while position in remaining:
                remaining.remove(position)
                parity ^= flips[position]
                position = mapping[position]
            assert position == first
            cycles += 1
            consistent &= not parity
        fixed_sum += (1 << cycles) if consistent else 0
    assert fixed_sum % len(group) == 0
    return pairs, group, maps, fixed_sum // len(group)


def classify(kind, deadline):
    started = process_time()
    missing = FAMILY[kind]
    pairs, group, maps, burnside = actions(missing)
    assert (len(group), burnside) == EXPECTED[kind]
    requirements = [tuple(clause ^ (1 << position) for clause in BASE.CLAUSES
                          if clause.bit_count() == 3 and clause & (1 << position)) for position in BASE.DISTINCT]
    assert all(len(row) == 3 for row in requirements)
    arc_bits = [(BASE.repeated_bit(a, b), BASE.repeated_bit(b, a)) for a, b in pairs]
    h_maps = [tuple(BASE.TINDEX[tuple(sorted(p[i] for i in edge))] for edge in BASE.TRIPLES) for p in group]
    seen = bytearray(1 << 18)
    records = []
    orientation_histogram, conflict_histogram = Counter(), Counter()
    for code in range(1 << 18):
        if seen[code]:
            continue
        assert process_time() < deadline, "Independent classification CPU limit reached"
        low, middle, high = code & 63, (code >> 6) & 63, code >> 12
        images = [flip ^ tables[0][low] ^ tables[1][middle] ^ tables[2][high] for flip, tables in maps]
        orbit = set(images)
        assert min(orbit) == code and not any(seen[image] for image in orbit)
        for image in orbit:
            seen[image] = 1
        stabilizer = [i for i, image in enumerate(images) if image == code]
        assert len(stabilizer) * len(orbit) == len(group)
        orientation_histogram[len(orbit)] += 1
        repeated = sum(bits[(code >> i) & 1] for i, bits in enumerate(arc_bits))
        eligible = sum(1 << i for i, row in enumerate(requirements)
                       if all(repeated & condition != condition for condition in row))
        conflict_histogram[sum(eligible & q == q for q in BASE.K4)] += len(orbit)
        for kept in BASE.maximal_h(eligible):
            assert not any(kept & q == q for q in BASE.K4)
            absent = eligible ^ kept
            while absent:
                bit = absent & -absent
                absent ^= bit
                assert any((kept | bit) & q == q for q in BASE.K4)
            h_orbit = {BASE.transform(kept, h_maps[i]) for i in stabilizer}
            if kept != min(h_orbit):
                continue
            size = len(group) * len(h_orbit) // len(stabilizer)
            mask = repeated | sum(1 << position for i, position in enumerate(BASE.DISTINCT) if kept & (1 << i))
            assert BASE.literal(mask)
            extensions = legal_extensions(mask, missing)
            records.append([mask, size, ["extend", *extensions[0]] if extensions else None])
    assert all(seen)
    assert sum(orientation_histogram.values()) == burnside
    assert sum(size * number for size, number in orientation_histogram.items()) == 1 << 18
    records.sort()
    assert len({row[0] for row in records}) == len(records)
    path = HERE / f"seven-label-three-missing-{kind}-class.json"
    raw = path.read_bytes()
    primary = json.loads(raw)
    assert primary["schema"] == "compact-seven-three-missing-class-v1"
    assert primary["family"] == kind and primary["m"] == 7 and primary["all_classes_examined"]
    assert primary["missing_pair"] == list(map(list, missing))
    assert primary["automorphism_count"] == len(group)
    assert primary["orientation_class_count"] == primary["orientation_class_total"] == burnside
    assert primary["record"] == records
    assert primary["orientation_orbit_size_histogram"] == {str(k): v for k, v in orientation_histogram.items()}
    assert primary["labeled_conflict_count_histogram"] == {str(k): v for k, v in conflict_histogram.items()}
    digest = sha256(json.dumps(records, separators=(",", ":")).encode()).hexdigest()
    assert digest == primary["record_sha256"]
    extension_count = sum(row[2] is not None for row in records)
    assert primary["class_count"] == len(records)
    assert primary["extension_class_count"] == extension_count
    assert primary["survivor_class_count"] == len(records) - extension_count
    assert primary["maximal_H_labeled_count"] == sum(row[1] for row in records)
    BASE.maximal_h.cache_clear()
    return {"classification_sha256": sha256(raw).hexdigest(), "record_sha256": digest,
            "missing_pair": list(map(list, missing)), "automorphism_count": len(group),
            "burnside_orientation_class_count": burnside, "orientation_orbit_size_histogram": dict(orientation_histogram),
            "labeled_conflict_count_histogram": dict(conflict_histogram),
            "class_count": len(records), "extension_class_count": extension_count,
            "survivor_class_count": len(records) - extension_count,
            "maximal_H_labeled_count": sum(row[1] for row in records),
            "all_class_masks_orbits_and_extension_proofs_exactly_match": True,
            "all_representatives_literal_checked": True,
            "all_H_sets_independently_checked_maximal": True,
            "all_six_missing_arc_additions_literal_checked": True,
            "cpu_seconds": round(process_time() - started, 6)}


def expanded_full_remainder(edges, direction):
    """Direct cubic expansion once in (r,x0,...,x6), before choosing x_k=0."""
    total = sum(direction)
    matrix = [[30 * total for _ in range(8)] for _ in range(8)]
    matrix[0][0] = 10 * total ** 3
    for i in range(1, 8):
        matrix[0][i] = matrix[i][0] = 15 * total ** 2
    forms = {i: ([(0, direction[i])] if direction[i] else []) + [(i + 1, 1)] for i in BASE.LABELS}
    for edge in edges:
        factor = -54 if len(set(edge)) == 3 else -27
        for terms in product(*(forms[i] for i in edge)):
            indices = sorted(index for index, value in terms)
            if indices[0] != 0:
                continue
            coefficient = factor
            for index, value in terms:
                coefficient *= value
            i, j = indices[1:]
            if i == j:
                matrix[i][i] += 2 * coefficient
            else:
                matrix[i][j] += coefficient
                matrix[j][i] += coefficient
    return tuple(map(tuple, matrix))


MATRIX_EXECUTION = Counter()


@lru_cache(maxsize=40000)
def bounded_copositive(matrix):
    result = BASE.copositive(matrix)
    MATRIX_EXECUTION[result[0]] += 1
    MATRIX_EXECUTION["singular_principal_face"] += result[1]
    MATRIX_EXECUTION["nonsingular_principal_face"] += result[2]
    return result


def audit_bound(kind, classification, deadline, previous=None):
    started = process_time()
    bounded_copositive.cache_clear()
    BASE.determinant.cache_clear()
    MATRIX_EXECUTION.clear()
    class_path = HERE / f"seven-label-three-missing-{kind}-class.json"
    raw = class_path.read_bytes()
    assert sha256(raw).hexdigest() == classification["classification_sha256"]
    classes = json.loads(raw)
    extension = {row[0] for row in classes["record"] if row[2] is not None}
    survivors = {row[0] for row in classes["record"] if row[2] is None}
    assert not extension & survivors
    assert len(extension) == classification["extension_class_count"]
    assert len(survivors) == classification["survivor_class_count"]
    del raw, classes
    path = HERE / f"seven-label-three-missing-{kind}-bound.json"
    raw = path.read_bytes()
    digest = sha256(raw).hexdigest()
    bound = json.loads(raw)
    del raw
    assert bound["schema"] == "compact-seven-three-missing-bound-v1" and bound["family"] == kind
    assert bound["class_sha256"] == classification["classification_sha256"]
    assert bound["class_file"] == class_path.name
    for name, expected in bound["dependency_sha256"].items():
        assert sha256((HERE / name).read_bytes()).hexdigest() == expected
    assert sha256((HERE / "seven_label_three_missing.py").read_bytes()).hexdigest() == bound["source_sha256"]
    encoded = bound.pop("proof_by_mask")
    proofs = {int(mask): proof for mask, proof in encoded.items()}
    assert len(proofs) == len(encoded)
    del encoded
    unresolved, unexamined = set(bound["true_unresolved_mask"]), set(bound["unexamined_mask"])
    assert len(unresolved) == len(bound["true_unresolved_mask"]) and len(unexamined) == len(bound["unexamined_mask"])
    assert not (set(proofs) & unresolved or set(proofs) & unexamined or unresolved & unexamined)
    assert set(proofs) | unresolved | unexamined == survivors
    for key, expected in (("class_count", len(extension) + len(survivors)), ("extension_class_count", len(extension)),
                          ("survivor_class_count", len(survivors)), ("certified_survivor_count", len(proofs))):
        assert bound[key] == expected
    assert bound["all_classes_covered"] == (not unresolved and not unexamined)
    if previous is not None:
        assert previous["bound_sha256"] == digest
        remaining = set(previous["unaudited_proof_mask"])
        assert remaining <= set(proofs)
    else:
        remaining = set(proofs)
        previous = {}
    methods = Counter(previous.get("method_count", {}))
    supports = Counter({int(k): v for k, v in previous.get("ray_support_size_count", {}).items()})
    maxima = Counter({int(k): v for k, v in previous.get("ray_maximum_coordinate_count", {}).items()})
    occurrence_methods = Counter(previous.get("remainder_method_occurrence_count", {}))
    occurrences = previous.get("remainder_count", 0)
    fixture_count = previous.get("shared_expansion_comparison_count", 0)
    audited_now = 0
    for mask, proof in proofs.items():
        if mask not in remaining:
            continue
        if process_time() >= deadline:
            break
        edges = [edge for i, edge in enumerate(BASE.POSITIONS) if mask & (1 << i)]
        method = proof[0]
        if method == "merge":
            assert len(proof) == 3
            _, i, j = proof
            assert type(i) is int and type(j) is int and i in BASE.LABELS and j in BASE.LABELS and i != j
            assert not mask & (BASE.repeated_bit(i, j) | BASE.repeated_bit(j, i))
            direction = [int(a == i) - int(a == j) for a in BASE.LABELS]
            assert BASE.density(edges, direction) == 0
            for k in BASE.LABELS:
                if k in (i, j):
                    continue
                base = [int(a == k) for a in BASE.LABELS]
                plus = [a + b for a, b in zip(base, direction)]
                minus = [a - b for a, b in zip(base, direction)]
                assert BASE.density(edges, plus) + BASE.density(edges, minus) - 2 * BASE.density(edges, base) >= 0
        else:
            assert method == "ray" and len(proof) == 8
            direction = proof[1:]
            assert all(type(value) is int and value >= 0 for value in direction) and any(direction)
            supports[sum(value > 0 for value in direction)] += 1
            maxima[max(direction)] += 1
            full = expanded_full_remainder(edges, direction)
            for minimum, value in enumerate(direction):
                if not value:
                    continue
                indices = [i for i in range(8) if i != minimum + 1]
                matrix = tuple(tuple(full[i][j] for j in indices) for i in indices)
                if audited_now % 5000 == 0:
                    assert matrix == BASE.expanded_remainder(edges, direction, minimum)
                    BASE.expansion_fixture(edges, direction, minimum, matrix)
                    fixture_count += 1
                certificate = bounded_copositive(matrix)
                occurrence_methods[certificate[0]] += 1
                occurrences += 1
        methods[method] += 1
        remaining.remove(mask)
        audited_now += 1
        if audited_now % 10000 == 0:
            rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
            print(json.dumps({"family": kind, "new_audited_survivors": audited_now, "remaining": len(remaining),
                              "remainder_count": occurrences, "cpu_seconds": round(process_time() - started, 6),
                              "max_rss_bytes": rss if sys.platform == "darwin" else rss * 1024}), flush=True)
    if not remaining:
        assert dict(methods) == bound["method_count"]
    assert sum(methods.values()) == len(proofs) - len(remaining)
    cache = bounded_copositive.cache_info()
    execution = {name: MATRIX_EXECUTION[name] for name in ("nonnegative", "psd", "psd_plus_nonnegative", "principal_system")}
    assert sum(execution.values()) == cache.misses
    assert MATRIX_EXECUTION["singular_principal_face"] + MATRIX_EXECUTION["nonsingular_principal_face"] == 127 * execution["principal_system"]
    segment = {"new_audited_survivor_count": audited_now,
               "matrix_check_cache_limit": cache.maxsize, "matrix_check_cache_hits": cache.hits,
               "matrix_check_cache_misses": cache.misses, "matrix_check_cache_final_size": cache.currsize,
               "copositivity_execution_method_count": execution,
               "singular_principal_face_execution_count": MATRIX_EXECUTION["singular_principal_face"],
               "nonsingular_principal_face_execution_count": MATRIX_EXECUTION["nonsingular_principal_face"],
               "cpu_seconds": round(process_time() - started, 6)}
    bounded_copositive.cache_clear()
    BASE.determinant.cache_clear()
    return {"bound_sha256": digest, "source_sha256": bound["source_sha256"], "dependency_sha256": bound["dependency_sha256"],
            "extension_survivor_and_proof_residual_partitions_exactly_match": True,
            "audited_survivor_count": len(proofs) - len(remaining),
            "covered_and_audited_class_count": len(extension) + len(proofs) - len(remaining),
            "method_count": dict(methods), "ray_support_size_count": dict(sorted(supports.items())),
            "ray_maximum_coordinate_count": dict(sorted(maxima.items())),
            "remainder_count": occurrences, "remainder_method_occurrence_count": dict(occurrence_methods),
            "shared_expansion_comparison_count": fixture_count, "negative_principal_face_count": 0,
            "true_unresolved_mask": sorted(unresolved), "unexamined_mask": sorted(unexamined),
            "unaudited_proof_mask": sorted(remaining),
            "all_classes_covered_and_audited": not unresolved and not unexamined and not remaining,
            "audit_segment": previous.get("audit_segment", []) + [segment]}


def reconcile(result):
    if set(result["classification"]) != set(FAMILY) or set(result.get("certificate", {})) != set(FAMILY):
        return {"all_families_covered_and_audited": False}
    methods = Counter()
    occurrences = Counter()
    executions = Counter()
    remainders = singular = nonsingular = fixtures = 0
    for kind in FAMILY:
        classification, audit = result["classification"][kind], result["certificate"][kind]
        if not audit["all_classes_covered_and_audited"]:
            return {"all_families_covered_and_audited": False}
        assert sha256((HERE / f"seven-label-three-missing-{kind}-class.json").read_bytes()).hexdigest() == classification["classification_sha256"]
        assert sha256((HERE / f"seven-label-three-missing-{kind}-bound.json").read_bytes()).hexdigest() == audit["bound_sha256"]
        assert audit["source_sha256"] == sha256((HERE / "seven_label_three_missing.py").read_bytes()).hexdigest()
        assert all(sha256((HERE / name).read_bytes()).hexdigest() == digest for name, digest in audit["dependency_sha256"].items())
        assert audit["covered_and_audited_class_count"] == classification["class_count"]
        methods.update(audit["method_count"])
        methods["extend"] += classification["extension_class_count"]
        occurrences.update(audit["remainder_method_occurrence_count"])
        remainders += audit["remainder_count"]
        fixtures += audit["shared_expansion_comparison_count"]
        for segment in audit["audit_segment"]:
            executions.update(segment["copositivity_execution_method_count"])
            singular += segment["singular_principal_face_execution_count"]
            nonsingular += segment["nonsingular_principal_face_execution_count"]
    assert sum(methods.values()) == sum(row["class_count"] for row in result["classification"].values())
    assert sum(occurrences.values()) == remainders
    assert singular + nonsingular == 127 * executions["principal_system"]
    assert sha256(HELPER.read_bytes()).hexdigest() == result["helper_sha256"]
    return {"all_families_covered_and_audited": True, "all_source_and_data_hashes_rechecked": True,
            "review_source_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
            "method_count": dict(methods), "remainder_count": remainders,
            "remainder_method_occurrence_count": dict(occurrences),
            "copositivity_execution_method_count": dict(executions),
            "singular_principal_face_execution_count": singular,
            "nonsingular_principal_face_execution_count": nonsingular,
            "shared_expansion_comparison_count": fixtures,
            "global_unique_matrix_count_not_tracked": True}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--phase", choices=("classification", "certificate", "reconcile", "all"), default="all")
    parser.add_argument("--family", nargs="+", choices=tuple(FAMILY), default=list(FAMILY))
    parser.add_argument("--cpu-limit", type=float, default=350)
    parser.add_argument("--total-cpu-limit", type=float, default=350)
    parser.add_argument("--output", type=Path, default=HERE / "seven-label-three-missing-review.json")
    args = parser.parse_args()
    started = process_time()
    if args.output.exists():
        result = json.loads(args.output.read_text())
        assert result["helper_sha256"] == sha256(HELPER.read_bytes()).hexdigest()
    else:
        result = {"scope": "Seven-label templates with exactly three missing pairs: four nonmatching graphs",
                  "helper_sha256": sha256(HELPER.read_bytes()).hexdigest(), "classification": {}, "run": [],
                  "initial_analytic_burnside_cpu_seconds": 0.017121}
    remaining_cpu = args.total_cpu_limit - result.get("campaign_cpu_seconds", 0.017121)
    assert remaining_cpu > 0, "Total independent review CPU limit exhausted"
    deadline = started + min(args.cpu_limit, remaining_cpu) - 1
    if args.phase in ("classification", "all"):
        for kind in args.family:
            row = classify(kind, deadline)
            result["classification"][kind] = row
            print(json.dumps({"family": kind, **{key: row[key] for key in ("class_count", "extension_class_count", "survivor_class_count", "cpu_seconds")}}), flush=True)
            result.get("certificate", {}).pop(kind, None)
            result.pop("final_reconciliation", None)
            args.output.write_text(json.dumps(result, indent=2) + "\n")
    if args.phase in ("certificate", "all"):
        result["arithmetic_fixture"] = BASE.arithmetic_fixture()
        for kind in args.family:
            if process_time() >= deadline:
                break
            path = HERE / f"seven-label-three-missing-{kind}-bound.json"
            if not path.exists():
                print(json.dumps({"family": kind, "status": "bound_file_not_available"}), flush=True)
                continue
            previous = result.setdefault("certificate", {}).get(kind)
            if previous is not None and previous["all_classes_covered_and_audited"]:
                continue
            audit = audit_bound(kind, result["classification"][kind], deadline, previous)
            result["certificate"][kind] = audit
            print(json.dumps({"family": kind, "all_classes_covered_and_audited": audit["all_classes_covered_and_audited"],
                              "audited_survivor_count": audit["audited_survivor_count"],
                              "remainder_count": audit["remainder_count"], "segment": audit["audit_segment"][-1]}), flush=True)
            args.output.write_text(json.dumps(result, indent=2) + "\n")
    result["final_reconciliation"] = reconcile(result)
    elapsed = round(process_time() - started, 6)
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    rss = rss if sys.platform == "darwin" else rss * 1024
    result["run"].append({"phase": args.phase, "family": args.family, "cpu_seconds": elapsed, "max_rss_bytes": rss})
    result["campaign_cpu_seconds"] = round(sum(row["cpu_seconds"] for row in result["run"]) + 0.017121, 6)
    result["max_rss_bytes"] = max(row["max_rss_bytes"] for row in result["run"])
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"campaign_cpu_seconds": result["campaign_cpu_seconds"], "max_rss_bytes": result["max_rss_bytes"]}), flush=True)


if __name__ == "__main__":
    main()
