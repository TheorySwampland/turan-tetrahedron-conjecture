"""Independent exact review of the five-label classification and certificates.

No implementation is imported from maximal_template.py or five-label-bound.py.
The classification reverses their enumeration order; matrix construction uses
directional derivatives; copositivity uses principal matrices and determinants.
"""

import argparse
from collections import Counter
from fractions import Fraction
from functools import cache
from hashlib import sha256
from itertools import combinations, combinations_with_replacement, permutations
import json
from pathlib import Path
from time import monotonic


HERE = Path(__file__).resolve().parent
POSITIONS = tuple(e for e in combinations_with_replacement(range(5), 3)
                  if len(set(e)) > 1)
INDEX = {e: i for i, e in enumerate(POSITIONS)}


def ordinary_clauses():
    labels = tuple(i for i in range(5) for _ in range(2))
    clauses = set()
    for quad in combinations(range(10), 4):
        edges = {tuple(sorted(labels[v] for v in triple))
                 for triple in combinations(quad, 3)}
        if all(edge in INDEX for edge in edges):
            clauses.add(sum(1 << INDEX[e] for e in edges))
    assert len(clauses) == 45
    return tuple(sorted(clauses))


def load_data():
    paths = (HERE / "five-label-class.json", HERE / "five-label-bound-result.json")
    raw = [p.read_bytes() for p in paths]
    classification, bounds = map(json.loads, raw)
    rows = classification["representative"]
    assert len(rows) == 254
    assert len({row["mask"] for row in rows}) == 254
    clauses = ordinary_clauses()
    for row in rows:
        edges = [tuple(e) for e in row["edges"]]
        assert len(edges) == len(set(edges))
        assert all(edge in INDEX for edge in edges)
        mask = sum(1 << INDEX[e] for e in edges)
        assert mask == row["mask"]
        assert not any(mask & clause == clause for clause in clauses)
        for i in range(30):
            if not mask >> i & 1:
                extended = mask | (1 << i)
                assert any(extended & clause == clause for clause in clauses)
    assert set(map(int, bounds["bound_by_mask"])) == {row["mask"] for row in rows}
    assert not bounds["unresolved_mask"]
    hashes = {p.name: sha256(content).hexdigest() for p, content in zip(paths, raw)}
    return classification, bounds, hashes


def maximal_cliques(neighbors):
    """Bron--Kerbosch with a pivot, on integer vertex masks."""
    def visit(selected, possible, excluded):
        if not possible and not excluded:
            yield selected
            return
        union = possible | excluded
        pivot = max((i for i in range(len(neighbors)) if union >> i & 1),
                    key=lambda i: (possible & neighbors[i]).bit_count())
        branches = possible & ~neighbors[pivot]
        while branches:
            bit = branches & -branches
            vertex = bit.bit_length() - 1
            yield from visit(selected | bit, possible & neighbors[vertex],
                             excluded & neighbors[vertex])
            possible ^= bit
            excluded |= bit
            branches ^= bit

    yield from visit(0, (1 << len(neighbors)) - 1, 0)


def classification_audit(classification):
    """Choose distinct edges first, then maximal compatible repeated edges."""
    clauses = ordinary_clauses()
    repeated = [i for i, edge in enumerate(POSITIONS) if len(set(edge)) == 2]
    distinct = [i for i, edge in enumerate(POSITIONS) if len(set(edge)) == 3]
    repeat_index = {global_index: i for i, global_index in enumerate(repeated)}
    all_distinct = sum(1 << i for i in distinct)
    incident = {i: [clause ^ (1 << i) for clause in clauses if clause >> i & 1]
                for i in distinct}
    maximal = set()
    legal_distinct_count = candidate_count = 0
    for subset in range(1 << len(distinct)):
        hypergraph = sum(1 << position for i, position in enumerate(distinct)
                         if subset >> i & 1)
        active = [clause for clause in clauses
                  if clause & all_distinct & ~hypergraph == 0]
        if any(clause & ~all_distinct == 0 for clause in active):
            continue
        legal_distinct_count += 1
        conflict = [0] * len(repeated)
        for clause in active:
            arc_positions = [repeat_index[i] for i in repeated if clause >> i & 1]
            assert len(arc_positions) == 2
            a, b = arc_positions
            conflict[a] |= 1 << b
            conflict[b] |= 1 << a
        neighbors = [((1 << 20) - 1) & ~(conflict[i] | (1 << i))
                     for i in range(20)]
        for arcs in maximal_cliques(neighbors):
            candidate_count += 1
            mask = hypergraph | sum(1 << position for i, position in enumerate(repeated)
                                    if arcs >> i & 1)
            if any(not any(mask & rest == rest for rest in incident[i])
                   for i in distinct if not mask >> i & 1):
                continue
            assert not any(mask & clause == clause for clause in clauses)
            assert mask not in maximal
            maximal.add(mask)

    expected = set()
    for row in classification["representative"]:
        edges = [tuple(e) for e in row["edges"]]
        orbit = {sum(1 << INDEX[tuple(sorted(p[v] for v in edge))] for edge in edges)
                 for p in permutations(range(5))}
        assert min(orbit) == row["mask"]
        assert len(orbit) == row["orbit_size"]
        assert not expected.intersection(orbit)
        expected.update(orbit)
    assert maximal == expected, (len(maximal), len(expected),
                                 sorted(maximal ^ expected)[:5])
    assert len(maximal) == 27589
    return {"distinct_edge_subsets_considered": 1024,
            "legal_distinct_edge_sets": legal_distinct_count,
            "maximal_compatible_arc_candidates": candidate_count,
            "maximal_labeled_templates": len(maximal), "isomorphism_classes": 254}


def density(edges, weights):
    return sum((6 if len(set(edge)) == 3 else 3)
               * weights[edge[0]] * weights[edge[1]] * weights[edge[2]]
               for edge in edges)


def deficit(edges, weights):
    return 5 * sum(weights)**3 - 9 * density(edges, weights)


def derivative(edges, at, direction):
    result = 15 * sum(at)**2 * sum(direction)
    for edge in edges:
        coefficient = 6 if len(set(edge)) == 3 else 3
        for position in range(3):
            term = direction[edge[position]]
            for other in range(3):
                if other != position:
                    term *= at[edge[other]]
            result -= 9 * coefficient * term
    return result


def independent_remainder(edges, minimum, direction):
    rest = [i for i in range(5) if i != minimum]
    basis = [tuple(int(i == label) for i in range(5)) for label in rest]
    matrix = [[0] * 5 for _ in range(5)]
    matrix[0][0] = 2 * deficit(edges, direction)
    for i, vector in enumerate(basis, 1):
        matrix[0][i] = matrix[i][0] = derivative(edges, direction, vector)
        matrix[i][i] = 2 * derivative(edges, vector, direction)
    for i, j in combinations(range(1, 5), 2):
        total = tuple(a + b for a, b in zip(basis[i - 1], basis[j - 1]))
        coefficient = (derivative(edges, total, direction)
                       - derivative(edges, basis[i - 1], direction)
                       - derivative(edges, basis[j - 1], direction))
        matrix[i][j] = matrix[j][i] = coefficient
    return tuple(map(tuple, matrix))


@cache
def determinant(matrix):
    """Integer Bareiss elimination with row pivoting."""
    n = len(matrix)
    if n == 0:
        return 1
    a = list(map(list, matrix))
    previous = sign = 1
    for k in range(n - 1):
        if not a[k][k]:
            pivot = next((i for i in range(k + 1, n) if a[i][k]), None)
            if pivot is None:
                return 0
            a[k], a[pivot] = a[pivot], a[k]
            sign = -sign
        pivot = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                numerator = pivot * a[i][j] - a[i][k] * a[k][j]
                assert numerator % previous == 0
                a[i][j] = numerator // previous
            a[i][k] = 0
        previous = pivot
    return sign * a[-1][-1]


def principal(matrix, subset):
    return tuple(tuple(matrix[i][j] for j in subset) for i in subset)


@cache
def principal_psd(matrix):
    return all(determinant(principal(matrix, subset)) >= 0
               for size in range(1, len(matrix) + 1)
               for subset in combinations(range(len(matrix)), size))


@cache
def principal_copositivity(matrix):
    """Find positive solutions A z = -1 using Cramer's rule on every face.

    A negative minimum of least support must have nonsingular principal A.
    Such a minimum exists iff some nonsingular principal A has A^-1(-1)>0.
    This criterion does not use bordered systems or a stationary-point solver.
    """
    singular = nonsingular = 0
    for size in range(1, len(matrix) + 1):
        for subset in combinations(range(len(matrix)), size):
            a = principal(matrix, subset)
            denominator = determinant(a)
            if not denominator:
                singular += 1
                continue
            nonsingular += 1
            solution = []
            for column in range(size):
                replaced = tuple(tuple(-1 if j == column else row[j] for j in range(size))
                                 for row in a)
                numerator = determinant(replaced)
                solution.append(Fraction(numerator, denominator))
                if solution[-1] <= 0:
                    break
            if len(solution) == size and all(value > 0 for value in solution):
                raise AssertionError({"negative_face": subset,
                                      "positive_solution_Az_equals_minus_one": list(map(str, solution)),
                                      "matrix": matrix})
    return singular, nonsingular


def certificate_audit(classification, bounds):
    methods, quadratic_methods = Counter(), Counter()
    orbit_counts, subset_sizes = Counter(), Counter()
    matrices = set()
    for row in classification["representative"]:
        edges = set(map(tuple, row["edges"]))
        certificate = bounds["bound_by_mask"][str(row["mask"])]
        method = certificate["method"]
        methods[method] += 1
        orbit_counts[method] += row["orbit_size"]
        if method == "convex_merge":
            i, j = certificate["pair"]
            assert 0 <= i < j < 5
            assert tuple(sorted((i, i, j))) not in edges
            assert tuple(sorted((i, j, j))) not in edges
            direction = tuple(int(v == i) - int(v == j) for v in range(5))
            assert density(edges, direction) == 0
            for k in range(5):
                if k in (i, j):
                    continue
                center = tuple(int(v == k) for v in range(5))
                plus = tuple(a + b for a, b in zip(center, direction))
                minus = tuple(a - b for a, b in zip(center, direction))
                assert density(edges, plus) + density(edges, minus) - 2 * density(edges, center) >= 0
        elif method == "tournament":
            for i, j in combinations(range(5), 2):
                assert sum(tuple(sorted(e)) in edges for e in ((i, i, j), (i, j, j))) == 1
        else:
            assert method in ("minimum_subtraction", "ray_subtraction")
            direction = tuple(certificate.get("direction", [1] * 5))
            assert len(direction) == 5 and set(direction) <= {0, 1} and any(direction)
            if method == "ray_subtraction":
                subset_sizes[sum(direction)] += 1
            items = certificate["remainder_certificate"]
            assert sorted(item["minimum_label"] for item in items) == [i for i in range(5) if direction[i]]
            for item in items:
                matrix = tuple(map(tuple, item["matrix_twice"]))
                assert matrix == independent_remainder(edges, item["minimum_label"], direction), row["mask"]
                matrices.add(matrix)
                principal_copositivity(matrix)
                kind = item["method"]
                quadratic_methods[kind] += 1
                if kind == "nonnegative_coefficient":
                    assert all(value >= 0 for line in matrix for value in line)
                elif kind == "negative_part_psd":
                    part = tuple(map(tuple, item["psd_part_twice"]))
                    assert len(part) == 5 and all(len(line) == 5 for line in part)
                    assert all(part[i][j] == part[j][i] and matrix[i][j] >= part[i][j]
                               for i in range(5) for j in range(5))
                    assert principal_psd(part)
                elif kind == "psd":
                    assert principal_psd(matrix)
                else:
                    assert kind == "copositive_face_stationarity"
    assert dict(methods) == bounds["class_count_by_method"]
    assert dict(orbit_counts) == bounds["orbit_count_by_method"]
    assert subset_sizes == {2: 6, 3: 103}
    singular = sum(principal_copositivity(matrix)[0] for matrix in matrices)
    nonsingular = sum(principal_copositivity(matrix)[1] for matrix in matrices)
    return {"class_count_by_method": dict(methods),
            "orbit_count_by_method": dict(orbit_counts),
            "ray_subset_size_count": dict(subset_sizes),
            "quadratic_count_by_method": dict(quadratic_methods),
            "remainder_count": sum(quadratic_methods.values()),
            "distinct_remainder_matrices": len(matrices),
            "singular_principal_faces": singular,
            "nonsingular_principal_faces": nonsingular,
            "negative_principal_solution_count": 0}


def checker_fixture():
    # The last negative example has a singular full matrix, while the
    # negative minimum lives on a nonsingular proper face of size three.
    positive = (
        ((0, 1), (1, 0)),
        ((1, -1, 0), (-1, 1, 0), (0, 0, 0)),
    )
    negative = (
        ((-1,),),
        ((0, -1), (-1, 0)),
        ((4, -3, -3, 0), (-3, 4, -3, 0),
         (-3, -3, 4, 0), (0, 0, 0, 0)),
    )
    for matrix in positive:
        principal_copositivity(matrix)
    for matrix in negative:
        try:
            principal_copositivity(matrix)
        except AssertionError as error:
            assert isinstance(error.args[0], dict) and "negative_face" in error.args[0]
        else:
            raise AssertionError(("negative fixture accepted", matrix))
    # Direct permutation expansion independently checks the determinant
    # primitive on nonsymmetric, pivoting, and singular integer examples.
    determinant_examples = positive + negative + (
        ((0, 2, 3), (4, 5, 6), (7, 8, 10)),
        ((2, -3, 1, 5), (7, 0, -2, 4), (1, 6, 3, 0), (-1, 2, 8, 9)),
    )
    for matrix in determinant_examples:
        exact = 0
        for permutation in permutations(range(len(matrix))):
            inversions = sum(permutation[i] > permutation[j]
                             for i in range(len(matrix)) for j in range(i + 1, len(matrix)))
            term = -1 if inversions % 2 else 1
            for i, j in enumerate(permutation):
                term *= matrix[i][j]
            exact += term
        assert determinant(matrix) == exact
    return {"copositivity_fixture_count": len(positive) + len(negative),
            "determinant_fixture_count": len(determinant_examples)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--part", choices=("all", "classification", "certificate"), default="all")
    args = parser.parse_args()
    started = monotonic()
    classification, bounds, hashes = load_data()
    result = {"status": "passed", "input_sha256": hashes}
    if args.part in ("all", "classification"):
        result["classification"] = classification_audit(classification)
    if args.part in ("all", "certificate"):
        result["checker_fixture"] = checker_fixture()
        result["certificate"] = certificate_audit(classification, bounds)
    result["elapsed_seconds"] = round(monotonic() - started, 6)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
