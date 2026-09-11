"""Independent enumeration audit for fixed six-label missing-pair graphs.

No search, classification, or certificate implementation is imported. All
arithmetic is integer arithmetic, and direct multiset clauses check legality.
"""

import argparse
from collections import Counter
from functools import cache, lru_cache
from hashlib import sha256
from itertools import combinations, combinations_with_replacement, permutations, product
import json
from pathlib import Path
import resource
import sys
from time import perf_counter, process_time


HERE = Path(__file__).resolve().parent
LABELS = tuple(range(6))
POSITIONS = tuple(e for e in combinations_with_replacement(LABELS, 3)
                  if e[0] != e[2])
POSITION = {e: i for i, e in enumerate(POSITIONS)}
TRIPLES = tuple(combinations(LABELS, 3))
TRIPLE_INDEX = {e: i for i, e in enumerate(TRIPLES)}
PAIRS = tuple(combinations(LABELS, 2))
DISTINCT_POSITION = tuple(POSITION[e] for e in TRIPLES)
K4 = tuple(sum(1 << TRIPLE_INDEX[e] for e in combinations(q, 3))
           for q in combinations(LABELS, 4))
FAMILIES = {
    "adjacent": ((0, 1), (0, 2)),
    "matching": ((0, 1), (2, 3), (4, 5)),
    "disjoint": ((0, 1), (2, 3)),
}


def literal_clauses():
    result = set()
    for q in combinations_with_replacement(LABELS, 4):
        faces = {q[:i] + q[i + 1:] for i in range(4)}
        if all(e in POSITION for e in faces):
            result.add(sum(1 << POSITION[e] for e in faces))
    assert len(result) == 90
    return tuple(sorted(result))


CLAUSES = literal_clauses()


@cache
def maximal_h(eligible):
    """Delete a face of the first remaining K4, then retain maximal leaves."""
    conflict = next((q for q in K4 if q & eligible == q), None)
    if conflict is None:
        return (eligible,)
    found = set()
    pending = conflict
    while pending:
        low = pending & -pending
        pending ^= low
        found.update(maximal_h(eligible ^ low))
    result = []
    for mask in sorted(found, key=lambda x: (-x.bit_count(), x)):
        if not any(mask & larger == mask for larger in result):
            result.append(mask)
    return tuple(result)


def digest_masks(masks):
    return sha256("".join(f"{mask}\n" for mask in sorted(masks)).encode()).hexdigest()


def transform(mask, mapping):
    result = 0
    while mask:
        bit = mask & -mask
        mask ^= bit
        result |= 1 << mapping[bit.bit_length() - 1]
    return result


def audit_family(name, missing):
    start = perf_counter()
    missing_set = set(missing)
    oriented_pairs = [p for p in PAIRS if p not in missing_set]
    permutations_preserving = [p for p in permutations(LABELS)
                              if {tuple(sorted((p[a], p[b]))) for a, b in missing}
                              == missing_set]
    maps = [tuple(POSITION[tuple(sorted(p[i] for i in e))] for e in POSITIONS)
            for p in permutations_preserving]
    fixed_masks = set()
    globally_maximal = set()
    eligible_histogram = Counter()
    candidate_histogram = Counter()
    triple_histogram = Counter()
    eligible_with_k4 = 0
    distinct_eligible = set()
    arc_bits = [(1 << POSITION[a, a, b], 1 << POSITION[a, b, b])
                for a, b in oriented_pairs]
    for orientation in range(1 << len(oriented_pairs)):
        repeated = sum(arc_bits[j][(orientation >> j) & 1]
                       for j in range(len(oriented_pairs)))
        # Each tentative distinct edge is checked against the literal
        # four-label-multiset clauses; no outgoing-fan routine is reused.
        eligible = 0
        for j, position in enumerate(DISTINCT_POSITION):
            tentative = repeated | (1 << position)
            if not any(tentative & clause == clause for clause in CLAUSES):
                eligible |= 1 << j
        distinct_eligible.add(eligible)
        eligible_histogram[eligible.bit_count()] += 1
        eligible_with_k4 += any(eligible & q == q for q in K4)
        candidates = maximal_h(eligible)
        candidate_histogram[len(candidates)] += 1
        for distinct in candidates:
            assert distinct & eligible == distinct
            assert not any(distinct & q == q for q in K4)
            # Every missing but eligible triple must create a K4 if added.
            for j in range(len(TRIPLES)):
                bit = 1 << j
                if eligible & bit and not distinct & bit:
                    augmented = distinct | bit
                    assert any(augmented & q == q for q in K4)
            complete = repeated | sum(1 << position
                                      for j, position in enumerate(DISTINCT_POSITION)
                                      if distinct & (1 << j))
            assert complete not in fixed_masks
            assert not any(complete & clause == clause for clause in CLAUSES)
            fixed_masks.add(complete)
            triple_histogram[distinct.bit_count()] += 1
            addable = False
            for a, b in missing:
                for edge in ((a, a, b), (a, b, b)):
                    augmented = complete | (1 << POSITION[edge])
                    if not any(augmented & clause == clause for clause in CLAUSES):
                        addable = True
            if not addable:
                globally_maximal.add(complete)
    # The recursion is compared with direct submask enumeration on every
    # encountered eligible mask. Six-label sparse graphs keep these small.
    direct_submask_checks = 0
    for eligible in distinct_eligible:
        direct = set()
        submask = eligible
        while True:
            direct_submask_checks += 1
            if not any(submask & q == q for q in K4):
                absent = eligible ^ submask
                maximal = True
                while absent:
                    bit = absent & -absent
                    absent ^= bit
                    augmented = submask | bit
                    if not any(augmented & q == q for q in K4):
                        maximal = False
                        break
                if maximal:
                    direct.add(submask)
            if not submask:
                break
            submask = (submask - 1) & eligible
        assert direct == set(maximal_h(eligible))
    remaining = set(fixed_masks)
    representatives = []
    full_classes = 0
    while remaining:
        representative = min(remaining)
        orbit = {transform(representative, mapping) for mapping in maps}
        assert orbit <= remaining
        assert all((m in globally_maximal) == (representative in globally_maximal)
                   for m in orbit)
        remaining.difference_update(orbit)
        full_classes += representative in globally_maximal
        representatives.append({
            "mask": representative,
            "orbit_size": len(orbit),
            "fully_maximal": representative in globally_maximal,
        })
    return {
        "name": name,
        "missing_pair": [list(p) for p in missing],
        "orientation_count": 1 << len(oriented_pairs),
        "missing_graph_automorphism_count": len(maps),
        "eligible_triple_count_histogram": dict(sorted(eligible_histogram.items())),
        "orientation_with_eligible_k4_count": eligible_with_k4,
        "maximal_h_count_per_orientation_histogram": dict(sorted(candidate_histogram.items())),
        "maximal_h_triple_count_histogram": dict(sorted(triple_histogram.items())),
        "fixed_graph_maximal_h_labeled_count": len(fixed_masks),
        "fixed_graph_maximal_h_class_count": len(representatives),
        "fully_maximal_labeled_count": len(globally_maximal),
        "fully_maximal_class_count": full_classes,
        "sorted_labeled_mask_sha256": digest_masks(fixed_masks),
        "direct_submask_check_count": direct_submask_checks,
        "distinct_eligible_mask_count": len(distinct_eligible),
        "representative": representatives,
        "elapsed_seconds": round(perf_counter() - start, 6),
    }


def expanded_remainder(edges, direction, minimum):
    """Expand D(x + rv) monomial by monomial, then divide r-containing terms by r."""
    rest = [i for i in LABELS if i != minimum]
    forms = {i: ([(0, direction[i])] if direction[i] else [])
             + ([(rest.index(i) + 1, 1)] if i != minimum else []) for i in LABELS}
    # The homogeneous total is |S| r + sum(x_i), so its cube can be
    # expanded directly without differentiating the density polynomial.
    total_form = [(0, sum(direction))] + [(i, 1) for i in range(1, 6)]
    cubic = Counter()

    def expand(factors, coefficient):
        for terms in product(*factors):
            key = tuple(sorted(index for index, value in terms))
            value = coefficient
            for index, factor in terms:
                value *= factor
            cubic[key] += value

    expand([total_form] * 3, 5)
    for edge in edges:
        expand([forms[i] for i in edge], -54 if len(set(edge)) == 3 else -27)
    matrix = [[0] * 6 for _ in LABELS]
    for monomial, coefficient in cubic.items():
        if monomial[0] != 0:
            continue
        i, j = monomial[1:]
        if i == j:
            matrix[i][i] += 2 * coefficient
        else:
            matrix[i][j] += coefficient
            matrix[j][i] += coefficient
    return tuple(map(tuple, matrix))


@lru_cache(maxsize=100000)
def determinant(matrix):
    """Fraction-free elimination, with exact divisions and row pivoting."""
    if not matrix:
        return 1
    a = list(map(list, matrix))
    previous = sign = 1
    for k in range(len(a) - 1):
        if not a[k][k]:
            pivot = next((i for i in range(k + 1, len(a)) if a[i][k]), None)
            if pivot is None:
                return 0
            a[k], a[pivot] = a[pivot], a[k]
            sign = -sign
        pivot = a[k][k]
        for i in range(k + 1, len(a)):
            for j in range(k + 1, len(a)):
                numerator = pivot * a[i][j] - a[i][k] * a[k][j]
                assert numerator % previous == 0
                a[i][j] = numerator // previous
            a[i][k] = 0
        previous = pivot
    return sign * a[-1][-1]


def principal(matrix, subset):
    return tuple(tuple(matrix[i][j] for j in subset) for i in subset)


@lru_cache(maxsize=10000)
def copositive_by_principal_systems(matrix):
    """Reject a positive solution A z = -1 on any nonsingular principal face."""
    singular = nonsingular = 0
    for size in range(1, len(matrix) + 1):
        for subset in combinations(range(len(matrix)), size):
            a = principal(matrix, subset)
            denominator = determinant(a)
            if not denominator:
                singular += 1
                continue
            nonsingular += 1
            all_positive = True
            for column in range(size):
                replaced = tuple(tuple(-1 if j == column else a[i][j]
                                       for j in range(size)) for i in range(size))
                numerator = determinant(replaced)
                if numerator * denominator <= 0:
                    all_positive = False
                    break
            assert not all_positive, ("negative principal face", subset, matrix)
    return singular, nonsingular


def principal_psd(matrix):
    return all(determinant(principal(matrix, subset)) >= 0
               for size in range(1, len(matrix) + 1)
               for subset in combinations(range(len(matrix)), size))


def density(edges, weights):
    return sum((6 if len(set(e)) == 3 else 3)
               * weights[e[0]] * weights[e[1]] * weights[e[2]] for e in edges)


def compare_primary_and_certify(independent, names):
    review = {}
    for name in names:
        class_path = HERE / f"six-label-sparse-{name}-class.json"
        bound_path = HERE / f"six-label-sparse-{name}-bound.json"
        raw_class, raw_bound = class_path.read_bytes(), bound_path.read_bytes()
        classification, bound = json.loads(raw_class), json.loads(raw_bound)
        actual = {r["mask"]: (r["orbit_size"], [list(e) for i, e in enumerate(POSITIONS)
                                              if r["mask"] & (1 << i)])
                  for r in independent["family"][name]["representative"]}
        primary = {r["mask"]: (r["fixed_pattern_orbit_size"], r["edges"])
                   for r in classification["representative"]}
        assert actual == primary
        assert len(primary) == len(classification["representative"])
        assert classification["maximal_H_template_count"] == sum(v[0] for v in actual.values())
        certificates = {int(mask): value for mask, value in bound["certificate_by_mask"].items()}
        unresolved = set(bound["unresolved_mask"])
        unexamined = set(bound["unexamined_mask"])
        assert not (set(certificates) & unresolved or set(certificates) & unexamined or unresolved & unexamined)
        assert set(certificates) | unresolved | unexamined == set(actual)
        assert bound["all_classes_covered"] == (not unresolved and not unexamined)
        methods, subset_sizes, quadratic_methods = Counter(), Counter(), Counter()
        matrices = set()
        for mask, certificate in certificates.items():
            edges = set(map(tuple, actual[mask][1]))
            method = certificate["method"]
            methods[method] += 1
            if method == "convex_merge":
                i, j = certificate["pair"]
                assert i in LABELS and j in LABELS and i != j
                assert tuple(sorted((i, i, j))) not in edges
                assert tuple(sorted((i, j, j))) not in edges
                direction = [int(k == i) - int(k == j) for k in LABELS]
                assert density(edges, direction) == 0
                for k in LABELS:
                    if k in (i, j):
                        continue
                    center = [int(a == k) for a in LABELS]
                    plus = [a + b for a, b in zip(center, direction)]
                    minus = [a - b for a, b in zip(center, direction)]
                    assert density(edges, plus) + density(edges, minus) - 2 * density(edges, center) >= 0
                continue
            assert method == "ray_subtraction"
            v = certificate["direction"]
            assert len(v) == 6 and all(type(value) is int and value >= 0 for value in v) and any(v)
            subset_sizes[sum(value > 0 for value in v)] += 1
            remainders = certificate["remainder"]
            assert sorted(r["minimum_label"] for r in remainders) == [i for i in LABELS if v[i]]
            for row in remainders:
                quadratic = bound["quadratic_certificate_by_id"][str(row["matrix_id"])]
                matrix = tuple(map(tuple, quadratic["matrix_twice"]))
                assert matrix == expanded_remainder(edges, v, row["minimum_label"])
                matrices.add(matrix)
                copositive_by_principal_systems(matrix)
                kind = quadratic["method"]
                quadratic_methods[kind] += 1
                if kind == "nonnegative_coefficient":
                    assert all(value >= 0 for line in matrix for value in line)
                elif kind == "negative_part_psd":
                    part = tuple(map(tuple, quadratic["psd_part_twice"]))
                    assert len(part) == 6 and all(len(row) == 6 for row in part)
                    assert all(part[i][j] == part[j][i] and part[i][j] <= matrix[i][j]
                               for i in LABELS for j in LABELS)
                    assert principal_psd(part)
                elif kind == "psd":
                    assert principal_psd(matrix)
                else:
                    assert kind == "copositive_face_stationarity"
        assert dict(methods) == bound["method_count"]
        assert len(certificates) == bound["covered_class_count"]
        review[name] = {
            "primary_classification_exactly_matches": True,
            "classification_sha256": sha256(raw_class).hexdigest(),
            "bound_sha256": sha256(raw_bound).hexdigest(),
            "all_classes_covered": bound["all_classes_covered"],
            "unresolved_count": len(unresolved),
            "unexamined_count": len(unexamined),
            "method_count": dict(methods),
            "direction_support_size_count": dict(sorted(subset_sizes.items())),
            "remainder_count": sum(quadratic_methods.values()),
            "unique_remainder_matrix_count": len(matrices),
            "quadratic_method_count": dict(quadratic_methods),
            "singular_principal_face_count": sum(copositive_by_principal_systems(m)[0] for m in matrices),
            "nonsingular_principal_face_count": sum(copositive_by_principal_systems(m)[1] for m in matrices),
            "negative_principal_face_count": 0,
        }
    return review


def arithmetic_fixture():
    positive = [((0, 1), (1, 0)), ((1, -1, 0), (-1, 1, 0), (0, 0, 0))]
    negative = [((-1,),), ((0, -1), (-1, 0)),
                ((4, -3, -3, 0), (-3, 4, -3, 0), (-3, -3, 4, 0), (0, 0, 0, 0))]
    for a in positive:
        copositive_by_principal_systems(a)
    for a in negative:
        try:
            copositive_by_principal_systems(a)
        except AssertionError as error:
            assert error.args[0][0] == "negative principal face"
        else:
            raise AssertionError("Negative fixture accepted")
    for a in positive + negative + [((0, 2, 3), (4, 5, 6), (7, 8, 10))]:
        total = 0
        for p in permutations(range(len(a))):
            inversions = sum(p[i] > p[j] for i in range(len(a)) for j in range(i + 1, len(a)))
            value = (-1) ** inversions
            for i, j in enumerate(p):
                value *= a[i][j]
            total += value
        assert determinant(a) == total
    return {"positive_matrix_count": len(positive), "negative_matrix_count": len(negative),
            "direct_determinant_expansion_count": len(positive) + len(negative) + 1}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=HERE / "six-label-sparse-review.json")
    parser.add_argument("--phase", choices=("enumeration", "certificate", "all"), default="all")
    parser.add_argument("--family", choices=("all", *FAMILIES), default="all")
    args = parser.parse_args()
    start = process_time()
    result = {
        "m": 6,
        "scope": "All maximal eligible distinct-edge sets for each exact missing-pair graph",
        "edge_position_count": len(POSITIONS),
        "literal_four_multiset_clause_count": len(CLAUSES),
        "mask_encoding": "combinations_with_replacement(range(6),3), excluding aaa",
        "digest_encoding": "sorted decimal masks, each followed by newline, encoded UTF-8",
    }
    names = list(FAMILIES) if args.family == "all" else [args.family]
    if args.family != "all" and args.output.exists():
        result = json.loads(args.output.read_text())
    if args.phase in ("enumeration", "all"):
        result.setdefault("family", {}).update({name: audit_family(name, FAMILIES[name]) for name in names})
        for name in names:
            result.get("certificate_review", {}).pop(name, None)
        result["enumeration_cpu_seconds"] = round(
            (result.get("enumeration_cpu_seconds", 0) if args.family != "all" else 0)
            + process_time() - start, 6)
    else:
        result = json.loads(args.output.read_text())
    if args.phase in ("certificate", "all"):
        certificate_start = process_time()
        result["arithmetic_fixture"] = arithmetic_fixture()
        result.setdefault("certificate_review", {}).update(compare_primary_and_certify(result, names))
        result["certificate_cpu_seconds"] = round(
            (result.get("certificate_cpu_seconds", 0) if args.family != "all" else 0)
            + process_time() - certificate_start, 6)
    result["last_run_cpu_seconds"] = round(process_time() - start, 6)
    max_rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    result["max_rss_bytes"] = max(result.get("max_rss_bytes", 0),
                                  max_rss if sys.platform == "darwin" else max_rss * 1024)
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({k: v for k, v in result.items() if k != "family"}, indent=2))


if __name__ == "__main__":
    main()
