"""Independent exact review of seven labels with missing pairs 01 and 02."""

import argparse
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from hashlib import sha256
from itertools import combinations, combinations_with_replacement, permutations, product
import json
from math import gcd
from pathlib import Path
import random
import resource
import sys
from time import process_time


HERE = Path(__file__).resolve().parent
LABELS = tuple(range(7))
POSITIONS = tuple(e for e in combinations_with_replacement(LABELS, 3) if len(set(e)) > 1)
POSITION = {e: i for i, e in enumerate(POSITIONS)}
TRIPLES = tuple(combinations(LABELS, 3))
TINDEX = {e: i for i, e in enumerate(TRIPLES)}
DISTINCT = tuple(POSITION[e] for e in TRIPLES)
PAIRS = tuple(combinations(LABELS, 2))
MISSING = ((0, 1), (0, 2))
TAIL = tuple(combinations(range(3, 7), 2))
CROSS = tuple((i, j) for i in range(3) for j in range(3, 7))
CINDEX = {pair: i for i, pair in enumerate(CROSS)}
GROUP = tuple(tuple(range(3)) + p for p in permutations(range(3, 7)))
K4 = tuple(sum(1 << TINDEX[e] for e in combinations(q, 3)) for q in combinations(LABELS, 4))
CLAUSES = tuple(sorted({sum(1 << POSITION[e] for e in {q[:i] + q[i+1:] for i in range(4)})
                        for q in combinations_with_replacement(LABELS, 4)
                        if all(q[:i] + q[i+1:] in POSITION for i in range(4))}))
assert len(POSITIONS) == 77 and len(CLAUSES) == 161


def transform(mask, mapping):
    result = 0
    while mask:
        bit = mask & -mask
        mask ^= bit
        result |= 1 << mapping[bit.bit_length() - 1]
    return result


def literal(mask):
    return not any(mask & clause == clause for clause in CLAUSES)


def repeated_bit(a, b):
    return 1 << POSITION[tuple(sorted((a, a, b)))]


def tail_catalog():
    remaining = set(range(64))
    result = []
    while remaining:
        code = min(remaining)
        arcs = {(b, a) if code & (1 << i) else (a, b) for i, (a, b) in enumerate(TAIL)}
        images = [{(p[a], p[b]) for a, b in arcs} for p in GROUP]
        orbit = {sum(1 << i for i, (a, b) in enumerate(TAIL) if (b, a) in image) for image in images}
        assert orbit <= remaining
        remaining.difference_update(orbit)
        autos = [p for p, image in zip(GROUP, images) if image == arcs]
        assert len(autos) * len(orbit) == 24
        result.append({"code": code, "arcs": arcs, "automorphisms": autos, "orbit_size": len(orbit)})
    assert sorted(row["orbit_size"] for row in result) == [8, 8, 24, 24]
    return result


@lru_cache(maxsize=25000)
def maximal_h(eligible):
    conflict = next((quad for quad in K4 if quad & eligible == quad), None)
    if conflict is None:
        return (eligible,)
    candidates = set()
    while conflict:
        bit = conflict & -conflict
        conflict ^= bit
        candidates.update(maximal_h(eligible ^ bit))
    maximal = []
    for mask in sorted(candidates, key=lambda mask: (-mask.bit_count(), mask)):
        if not any(mask & larger == mask for larger in maximal):
            maximal.append(mask)
    return tuple(maximal)


def legal_extensions(mask):
    result = []
    for a, b in MISSING:
        assert not mask & (repeated_bit(a, b) | repeated_bit(b, a))
        for i, j in ((a, b), (b, a)):
            if literal(mask | repeated_bit(i, j)):
                result.append((i, j))
    return result


def classify(deadline):
    started = process_time()
    requirements = [tuple(clause ^ (1 << position) for clause in CLAUSES
                          if clause.bit_count() == 3 and clause & (1 << position)) for position in DISTINCT]
    assert all(len(row) == 3 for row in requirements)
    records, families = [], []
    orientation_orbits, conflicts_labeled = Counter(), Counter()
    common = 1 << TINDEX[(0, 1, 2)]
    for tail in tail_catalog():
        autos = tail["automorphisms"]
        cross_maps = [tuple(CINDEX[(p[a], p[b])] for a, b in CROSS) for p in autos]
        triple_maps = [tuple(TINDEX[tuple(sorted(p[i] for i in edge))] for edge in TRIPLES) for p in autos]
        tally = Counter()
        for code in range(4096):
            assert process_time() < deadline, "Classification CPU limit reached"
            images = [transform(code, mapping) for mapping in cross_maps]
            if code != min(images):
                continue
            stabilizer = [i for i, image in enumerate(images) if image == code]
            orientation_size = 48 // len(stabilizer)
            orientation_orbits[orientation_size] += 1
            arcs = tail["arcs"] | {(1, 2)} | {(b, a) if code & (1 << i) else (a, b) for i, (a, b) in enumerate(CROSS)}
            repeated = sum(repeated_bit(a, b) for a, b in arcs)
            eligible = sum(1 << i for i, row in enumerate(requirements)
                           if all(repeated & condition != condition for condition in row))
            conflicts = [q for q in K4 if q & eligible == q]
            assert all(q & common for q in conflicts)
            assert len(conflicts) == sum({(0, d), (2, d), (d, 1)} <= arcs for d in range(3, 7))
            candidates = maximal_h(eligible)
            assert len(candidates) == (1 + 3 ** len(conflicts) if conflicts else 1)
            conflicts_labeled[len(conflicts)] += orientation_size
            tally["orientation_class_count"] += 1
            tally["H_candidate_before_stabilizer_quotient"] += len(candidates)
            for kept in candidates:
                assert not any(kept & q == q for q in K4)
                missing = eligible ^ kept
                while missing:
                    bit = missing & -missing
                    missing ^= bit
                    assert any((kept | bit) & q == q for q in K4)
                orbit = {transform(kept, triple_maps[i]) for i in stabilizer}
                if kept != min(orbit):
                    continue
                size = 48 * len(orbit) // len(stabilizer)
                mask = repeated | sum(1 << position for i, position in enumerate(DISTINCT) if kept & (1 << i))
                assert literal(mask)
                extensions = legal_extensions(mask)
                proof = ["extend", *extensions[0]] if extensions else None
                records.append([mask, size, proof])
                tally["extension_class_count" if extensions else "fully_maximal_survivor_class_count"] += 1
                tally["maximal_H_labeled_count"] += size
        families.append({"tail_tournament_code": tail["code"], "tail_arcs": sorted(map(list, tail["arcs"])),
                         "tail_automorphism_count": len(autos), "labeled_tail_tournament_count": tail["orbit_size"], **tally})
    records.sort()
    assert len({row[0] for row in records}) == len(records)
    assert orientation_orbits == {48: 10880, 16: 128}
    assert sum(size * count for size, count in orientation_orbits.items()) == 1 << 19
    raw = (HERE / "seven-label-adjacent-class.json").read_bytes()
    primary = json.loads(raw)
    assert primary["schema"] == "compact-adjacent-maximal-H-v1" and primary["m"] == 7
    assert primary["missing_pair"] == list(map(list, MISSING))
    assert primary["record"] == records
    assert primary["family"] == families
    assert primary["orientation_orbit_size_histogram"] == {str(k): v for k, v in orientation_orbits.items()}
    assert primary["labeled_conflict_count_histogram"] == {str(k): v for k, v in conflicts_labeled.items()}
    digest = sha256(json.dumps(records, separators=(",", ":")).encode()).hexdigest()
    assert digest == primary["record_sha256"]
    extensions = sum(row[2] is not None for row in records)
    assert primary["class_count"] == len(records)
    assert primary["extension_class_count"] == extensions
    assert primary["fully_maximal_survivor_class_count"] == len(records) - extensions
    assert primary["maximal_H_labeled_count"] == sum(row[1] for row in records)
    maximal_h.cache_clear()
    return {"m": 7, "scope": "Exactly two adjacent missing pairs, arbitrary nonnegative real weights",
            "classification_sha256": sha256(raw).hexdigest(), "record_sha256": digest,
            "all_classes_independently_regenerated": True, "all_legal_extensions_literal_checked": True,
            "all_survivors_literal_checked_arc_maximal": True, "family": families,
            "orientation_orbit_size_histogram": dict(orientation_orbits),
            "labeled_conflict_count_histogram": dict(conflicts_labeled),
            "class_count": len(records), "extension_class_count": extensions,
            "survivor_class_count": len(records) - extensions,
            "maximal_H_labeled_count": sum(row[1] for row in records),
            "classification_cpu_seconds": round(process_time() - started, 6)}


@lru_cache(maxsize=40000)
def determinant(matrix):
    """Integer Gaussian elimination with gcd row multipliers, not Bareiss."""
    n = len(matrix)
    if not n:
        return 1
    rows = [list(row) for row in matrix]
    scale = 1
    sign = 1
    for column in range(n - 1):
        pivot = next((i for i in range(column, n) if rows[i][column]), None)
        if pivot is None:
            return 0
        if pivot != column:
            rows[pivot], rows[column] = rows[column], rows[pivot]
            sign = -sign
        value = rows[column][column]
        for i in range(column + 1, n):
            lower = rows[i][column]
            if not lower:
                continue
            common = gcd(value, lower)
            multiplier, subtract = value // common, lower // common
            rows[i] = [multiplier * a - subtract * b for a, b in zip(rows[i], rows[column])]
            scale *= multiplier
    numerator = sign
    for i in range(n):
        numerator *= rows[i][i]
    assert numerator % scale == 0
    return numerator // scale


def rational_determinant(matrix):
    rows = [list(map(Fraction, row)) for row in matrix]
    result = Fraction(1)
    for k in range(len(rows)):
        pivot = next((i for i in range(k, len(rows)) if rows[i][k]), None)
        if pivot is None:
            return 0
        if pivot != k:
            rows[k], rows[pivot] = rows[pivot], rows[k]
            result = -result
        value = rows[k][k]
        result *= value
        for i in range(k + 1, len(rows)):
            factor = rows[i][k] / value
            rows[i] = [a - factor * b for a, b in zip(rows[i], rows[k])]
    assert result.denominator == 1
    return result.numerator


def positive_semidefinite(matrix):
    """Exact successive Schur complements, with explicit zero-pivot handling."""
    a = matrix
    while a:
        pivot = a[0][0]
        if pivot < 0:
            return False
        if not pivot:
            if any(a[0][j] for j in range(1, len(a))):
                return False
            a = tuple(tuple(row[1:]) for row in a[1:])
            continue
        a = tuple(tuple(pivot * a[i][j] - a[i][0] * a[0][j]
                        for j in range(1, len(a))) for i in range(1, len(a)))
        common = 0
        for row in a:
            for value in row:
                common = gcd(common, value)
        if common > 1:
            a = tuple(tuple(value // common for value in row) for row in a)
    return True


def copositive(matrix):
    assert all(matrix[i][j] == matrix[j][i] for i in range(len(matrix)) for j in range(len(matrix)))
    if all(value >= 0 for row in matrix for value in row):
        return "nonnegative", 0, 0
    if positive_semidefinite(matrix):
        return "psd", 0, 0
    negative_part = tuple(tuple(value if i == j else min(value, 0) for j, value in enumerate(row))
                          for i, row in enumerate(matrix))
    if positive_semidefinite(negative_part):
        return "psd_plus_nonnegative", 0, 0
    singular = nonsingular = 0
    for count in range(1, len(matrix) + 1):
        for subset in combinations(range(len(matrix)), count):
            face = tuple(tuple(matrix[i][j] for j in subset) for i in subset)
            denominator = determinant(face)
            if denominator == 0:
                singular += 1
                continue
            nonsingular += 1
            all_positive = True
            for column in range(count):
                replaced = tuple(tuple(-1 if j == column else face[i][j] for j in range(count)) for i in range(count))
                numerator = determinant(replaced)
                if numerator * denominator <= 0:
                    all_positive = False
                    break
            assert not all_positive, ("negative principal face", subset, matrix)
    return "principal_system", singular, nonsingular


def arithmetic_fixture():
    rng = random.Random(711008)
    checked = 0
    for size in range(1, 8):
        for _ in range(12):
            matrix = tuple(tuple(rng.randrange(-7, 8) for _ in range(size)) for _ in range(size))
            assert determinant(matrix) == rational_determinant(matrix)
            checked += 1
    positive = [((0, 1), (1, 0)), ((1, -1, 0), (-1, 1, 0), (0, 0, 0))]
    negative = [((-1,),), ((0, -1), (-1, 0)), ((4, -3, -3), (-3, 4, -3), (-3, -3, 4))]
    for matrix in positive:
        copositive(matrix)
    for matrix in negative:
        try:
            copositive(matrix)
        except AssertionError as error:
            assert error.args[0][0] == "negative principal face"
        else:
            raise AssertionError("Negative matrix accepted")
    return {"rational_determinant_comparison_count": checked,
            "positive_copositivity_fixture_count": len(positive), "negative_copositivity_fixture_count": len(negative)}


def density(edges, weights):
    return sum((6 if len(set(edge)) == 3 else 3) * weights[edge[0]] * weights[edge[1]] * weights[edge[2]]
               for edge in edges)


def expanded_remainder(edges, direction, minimum):
    rest = [i for i in LABELS if i != minimum]
    forms = {i: ([(0, direction[i])] if direction[i] else [])
             + ([(rest.index(i) + 1, 1)] if i != minimum else []) for i in LABELS}
    total = sum(direction)
    # Direct expansion of 5 (total*r + sum(x))^3, retaining r terms.
    matrix = [[30 * total for _ in LABELS] for _ in LABELS]
    matrix[0][0] = 10 * total ** 3
    for i in range(1, 7):
        matrix[0][i] = matrix[i][0] = 15 * total ** 2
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


def expansion_fixture(edges, direction, minimum, matrix):
    rest = [i for i in LABELS if i != minimum]
    for shift in range(3):
        z = [((i + shift) % 4) + 1 for i in LABELS]
        base = [0] * 7
        for i, value in zip(rest, z[1:]):
            base[i] = value
        weights = [base[i] + z[0] * direction[i] for i in LABELS]
        before = 5 * sum(base) ** 3 - 9 * density(edges, base)
        after = 5 * sum(weights) ** 3 - 9 * density(edges, weights)
        assert 2 * (after - before) == z[0] * sum(z[i] * matrix[i][j] * z[j] for i in LABELS for j in LABELS)


def audit_certificates(result, deadline):
    started = process_time()
    class_path = HERE / "seven-label-adjacent-class.json"
    raw_class = class_path.read_bytes()
    assert sha256(raw_class).hexdigest() == result["classification_sha256"]
    classes = json.loads(raw_class)
    raw = (HERE / "seven-label-adjacent-bound.json").read_bytes()
    bound = json.loads(raw)
    assert bound["schema"] == "compact-adjacent-weight-bound-v1"
    assert bound["class_sha256"] == result["classification_sha256"]
    records = {row[0]: row for row in classes["record"]}
    extension = {mask for mask, row in records.items() if row[2] is not None}
    survivors = set(records) - extension
    proofs = {int(mask): proof for mask, proof in bound["proof_by_mask"].items()}
    assert len(proofs) == len(bound["proof_by_mask"])
    unresolved, unexamined = set(bound["true_unresolved_mask"]), set(bound["unexamined_mask"])
    assert len(unresolved) == len(bound["true_unresolved_mask"])
    assert len(unexamined) == len(bound["unexamined_mask"])
    assert not (set(proofs) & unresolved or set(proofs) & unexamined or unresolved & unexamined)
    assert set(proofs) | unresolved | unexamined == survivors
    for key, value in (("class_count", len(records)), ("extension_class_count", len(extension)),
                       ("survivor_class_count", len(survivors)), ("certified_survivor_count", len(proofs))):
        assert bound[key] == value
    assert bound["all_classes_covered"] == (not unresolved and not unexamined)
    methods, supports, ray_maxima = Counter(), Counter(), Counter()
    matrices = {}
    occurrences, fixture_count = 0, 0
    audited = []
    for mask, proof in proofs.items():
        if process_time() >= deadline:
            break
        edges = [edge for i, edge in enumerate(POSITIONS) if mask & (1 << i)]
        method = proof[0]
        if method == "merge":
            assert len(proof) == 3
            _, i, j = proof
            assert type(i) is int and type(j) is int and i in LABELS and j in LABELS and i != j
            assert not mask & (repeated_bit(i, j) | repeated_bit(j, i))
            direction = [int(a == i) - int(a == j) for a in LABELS]
            assert density(edges, direction) == 0
            for k in LABELS:
                if k in (i, j):
                    continue
                base = [int(a == k) for a in LABELS]
                plus = [a + b for a, b in zip(base, direction)]
                minus = [a - b for a, b in zip(base, direction)]
                assert density(edges, plus) + density(edges, minus) - 2 * density(edges, base) >= 0
        else:
            assert method == "ray" and len(proof) == 8
            direction = proof[1:]
            assert all(type(value) is int and value >= 0 for value in direction) and any(direction)
            supports[sum(value > 0 for value in direction)] += 1
            ray_maxima[max(direction)] += 1
            for minimum, value in enumerate(direction):
                if not value:
                    continue
                matrix = expanded_remainder(edges, direction, minimum)
                if len(audited) % 500 == 0:
                    expansion_fixture(edges, direction, minimum, matrix)
                    fixture_count += 3
                key = ",".join(str(entry) for row in matrix for entry in row).encode()
                if key not in matrices:
                    matrices[key] = copositive(matrix)
                occurrences += 1
        methods[method] += 1
        audited.append(mask)
        if len(audited) % 2000 == 0:
            print(json.dumps({"audited_survivors": len(audited), "remainders": occurrences,
                              "unique_matrices": len(matrices), "cpu_seconds": round(process_time() - started, 6)}), flush=True)
    unaudited = sorted(set(proofs) - set(audited))
    if not unaudited:
        assert dict(methods) == bound["method_count"]
    covered = len(extension) + len(audited)
    return {"bound_sha256": sha256(raw).hexdigest(), "proof_residual_partition_exactly_matches": True,
            "audited_survivor_count": len(audited), "covered_and_audited_class_count": covered,
            "method_count": dict(methods), "ray_support_size_count": dict(sorted(supports.items())),
            "ray_maximum_coordinate_count": dict(sorted(ray_maxima.items())),
            "remainder_count": occurrences, "unique_matrix_count": len(matrices),
            "unique_matrix_method_count": dict(Counter(value[0] for value in matrices.values())),
            "singular_principal_face_count": sum(value[1] for value in matrices.values()),
            "nonsingular_principal_face_count": sum(value[2] for value in matrices.values()),
            "negative_principal_face_count": 0, "direct_cubic_evaluation_fixture_count": fixture_count,
            "true_unresolved_mask": sorted(unresolved), "unexamined_mask": sorted(unexamined),
            "unaudited_proof_mask": unaudited,
            "all_classes_covered_and_audited": not unresolved and not unexamined and not unaudited,
            "certificate_cpu_seconds": round(process_time() - started, 6)}


def final_reconciliation(result):
    class_path = HERE / "seven-label-adjacent-class.json"
    bound_path = HERE / "seven-label-adjacent-bound.json"
    assert sha256(class_path.read_bytes()).hexdigest() == result["classification_sha256"]
    assert sha256(bound_path.read_bytes()).hexdigest() == result["certificate_review"]["bound_sha256"]
    bound = json.loads(bound_path.read_bytes())
    assert all(sha256((HERE / name).read_bytes()).hexdigest() == digest
               for name, digest in bound["dependency_sha256"].items())
    assert result["certificate_review"]["all_classes_covered_and_audited"]
    assert result["certificate_review"]["covered_and_audited_class_count"] == result["class_count"]
    names = ["seven_label_adjacent.py", "seven-label-adjacent-review.py", *bound["dependency_sha256"]]
    return {"all_source_and_data_hashes_rechecked": True,
            "source_sha256": {name: sha256((HERE / name).read_bytes()).hexdigest() for name in names},
            "all_classes_covered_and_audited": True}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--phase", choices=("classification", "certificate", "all"), default="all")
    parser.add_argument("--cpu-limit", type=float, default=120)
    parser.add_argument("--output", type=Path, default=HERE / "seven-label-adjacent-review.json")
    args = parser.parse_args()
    started = process_time()
    if args.phase == "certificate":
        result = json.loads(args.output.read_text())
        result.pop("final_reconciliation", None)
    else:
        result = classify(started + args.cpu_limit)
    result["arithmetic_fixture"] = arithmetic_fixture()
    if args.phase in ("certificate", "all"):
        result["certificate_review"] = audit_certificates(result, started + args.cpu_limit)
        if result["certificate_review"]["all_classes_covered_and_audited"]:
            result["final_reconciliation"] = final_reconciliation(result)
    result["last_run_cpu_seconds"] = round(process_time() - started, 6)
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    result["max_rss_bytes"] = max(result.get("max_rss_bytes", 0), rss if sys.platform == "darwin" else rss * 1024)
    result["campaign_cpu_seconds"] = round(result["classification_cpu_seconds"]
                                            + result.get("certificate_review", {}).get("certificate_cpu_seconds", 0), 6)
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2), flush=True)


if __name__ == "__main__":
    main()
