"""Independent marked-sink classification, augmented-cubic and substitution audit.

Choose distinct edges before maximal compatible repeated edges. No producer
classification, derivative, or certificate routine is imported. The only
arithmetic helper is the previously independent principal-face checker.
"""

from __future__ import annotations

import argparse
from collections import Counter
from hashlib import sha256
from itertools import combinations, combinations_with_replacement, permutations, product
import json
from pathlib import Path
import random
import resource
import runpy
import sys
import time

from template import inspect


HERE = Path(__file__).resolve().parent


def alphabet(m):
    return tuple(e for e in combinations_with_replacement(range(m), 3)
                 if len(set(e)) > 1)


def clauses_from_actual_vertices(m, positions):
    """Pull ordinary four-vertex obstructions back from two vertices per label."""
    index = {e: i for i, e in enumerate(positions)}
    labels = [i for i in range(m) for _ in range(2)]
    clauses = set()
    for vertices in combinations(range(2 * m), 4):
        faces = {tuple(sorted(labels[v] for v in face))
                 for face in combinations(vertices, 3)}
        if all(face in index for face in faces):
            clauses.add(sum(1 << index[face] for face in faces))
    return tuple(sorted(clauses))


def repeated_source(edge):
    counts = Counter(edge)
    return next(label for label, count in counts.items() if count == 2)


def maximal_cliques(neighbors):
    """Pivoted Bron--Kerbosch on the compatibility graph of allowed arcs."""
    def recurse(selected, possible, excluded):
        if not possible and not excluded:
            yield selected
            return
        union = possible | excluded
        pivot = max((v for v in range(len(neighbors)) if union >> v & 1),
                    key=lambda v: (possible & neighbors[v]).bit_count())
        branches = possible & ~neighbors[pivot]
        while branches:
            bit = branches & -branches
            v = bit.bit_length() - 1
            yield from recurse(selected | bit, possible & neighbors[v],
                               excluded & neighbors[v])
            possible ^= bit
            excluded |= bit
            branches ^= bit
    yield from recurse(0, (1 << len(neighbors)) - 1, 0)


def classify_independently(m, marked):
    positions = alphabet(m)
    index = {edge: i for i, edge in enumerate(positions)}
    clauses = clauses_from_actual_vertices(m, positions)
    distinct = [i for i, e in enumerate(positions) if len(set(e)) == 3]
    repeated = [i for i, e in enumerate(positions)
                if len(set(e)) == 2 and repeated_source(e) >= marked]
    allowed = sum(1 << i for i in distinct + repeated)
    active_clauses = [c for c in clauses if c & ~allowed == 0]
    distinct_mask = sum(1 << i for i in distinct)
    repeat_index = {position: i for i, position in enumerate(repeated)}
    incident = {i: [c ^ (1 << i) for c in active_clauses if c >> i & 1]
                for i in distinct}
    masks = set()
    legal_distinct = candidates = 0
    for subset in range(1 << len(distinct)):
        hypergraph = sum(1 << i for j, i in enumerate(distinct) if subset >> j & 1)
        active = [c for c in active_clauses if c & distinct_mask & ~hypergraph == 0]
        if any(c & ~distinct_mask == 0 for c in active):
            continue
        legal_distinct += 1
        conflicts = [0] * len(repeated)
        for clause in active:
            endpoints = [repeat_index[i] for i in repeated if clause >> i & 1]
            assert len(endpoints) == 2
            a, b = endpoints
            conflicts[a] |= 1 << b
            conflicts[b] |= 1 << a
        neighbors = [((1 << len(repeated)) - 1) & ~(conflicts[i] | (1 << i))
                     for i in range(len(repeated))]
        for selected in maximal_cliques(neighbors):
            candidates += 1
            mask = hypergraph | sum(1 << position for j, position in enumerate(repeated)
                                    if selected >> j & 1)
            if any(not any(mask & rest == rest for rest in incident[i])
                   for i in distinct if not mask >> i & 1):
                continue
            assert mask not in masks
            assert not any(mask & c == c for c in clauses)
            for i in distinct + repeated:
                if not mask >> i & 1:
                    enlarged = mask | (1 << i)
                    assert any(enlarged & c == c for c in clauses)
            masks.add(mask)
    maps = []
    for permutation in permutations(range(m)):
        if set(permutation[:marked]) != set(range(marked)):
            continue
        maps.append(tuple(index[tuple(sorted(permutation[v] for v in e))]
                          for e in positions))
    remaining = set(masks)
    representatives = []
    while remaining:
        mask = min(remaining)
        selected = [i for i in range(len(positions)) if mask >> i & 1]
        orbit = {sum(1 << mapping[i] for i in selected) for mapping in maps}
        assert orbit <= remaining
        remaining.difference_update(orbit)
        representatives.append({'mask': mask, 'orbit_size': len(orbit)})
    return {'m': m, 'marked': marked,
            'literal_clause_count': len(clauses),
            'distinct_subsets_considered': 1 << len(distinct),
            'legal_distinct_sets': legal_distinct,
            'maximal_compatible_arc_candidates': candidates,
            'labeled_count': len(masks), 'class_count': len(representatives),
            'marked_permutation_count': len(maps),
            'sorted_labeled_mask_sha256': sha256(''.join(f'{s}\n' for s in sorted(masks)).encode()).hexdigest(),
            'representative': representatives}


def density(edges, weights):
    return sum((6 if len(set(e)) == 3 else 3) * weights[e[0]] * weights[e[1]] * weights[e[2]]
               for e in edges)


def augmented(edges, weights, marked):
    return 9 * density(edges, weights) + 5 * sum(w ** 3 for w in weights[:marked])


def deficit_polynomial(m, marked, edges):
    polynomial = Counter()
    for triple in product(range(m), repeat=3):
        polynomial[tuple(sorted(triple))] += 5
    for edge in edges:
        polynomial[edge] -= 54 if len(set(edge)) == 3 else 27
    for label in range(marked):
        polynomial[(label,) * 3] -= 5
    return {monomial: value for monomial, value in polynomial.items() if value}


def expanded_remainder(m, polynomial, direction, minimum):
    rest = [i for i in range(m) if i != minimum]
    rest_index = {i: j + 1 for j, i in enumerate(rest)}
    forms = {i: ([(0, direction[i])] if direction[i] else [])
             + ([(rest_index[i], 1)] if i != minimum else []) for i in range(m)}
    substituted = Counter()
    for monomial, coefficient in polynomial.items():
        for terms in product(*(forms[i] for i in monomial)):
            value = coefficient
            for _, factor in terms:
                value *= factor
            substituted[tuple(sorted(index for index, _ in terms))] += value
    boundary = {tuple(rest_index[i] for i in monomial): coefficient
                for monomial, coefficient in polynomial.items() if minimum not in monomial}
    assert {key: value for key, value in substituted.items() if 0 not in key and value} == boundary
    matrix = [[0] * m for _ in range(m)]
    for monomial, coefficient in substituted.items():
        if monomial[0] != 0:
            continue
        i, j = monomial[1:]
        if i == j:
            matrix[i][i] += 2 * coefficient
        else:
            matrix[i][j] += coefficient
            matrix[j][i] += coefficient
    return tuple(map(tuple, matrix))


def boundary_check(m, marked, edges):
    for removed in range(m):
        labels = [i for i in range(m) if i != removed]
        rename = {old: new for new, old in enumerate(labels)}
        restricted = {tuple(rename[i] for i in edge) for edge in edges if removed not in edge}
        smaller_marked = marked - int(removed < marked)
        assert all(repeated_source(e) >= smaller_marked for e in restricted if len(set(e)) == 2)
        for quad in combinations_with_replacement(range(m - 1), 4):
            assert not all(quad[:j] + quad[j + 1:] in restricted for j in range(4))
    return m


def expand_t3(m, marked, edges, weights):
    parents, local, enlarged_weights = [], [], []
    for i in range(m):
        for j in range(3 if i < marked else 1):
            parents.append(i)
            local.append(j)
            enlarged_weights.append(weights[i] if i < marked else 3 * weights[i])
    internal = {(0, 0, 1), (1, 1, 2), (0, 2, 2), (0, 1, 2)}
    enlarged_edges = []
    for edge in alphabet(len(parents)):
        projection = tuple(sorted(parents[v] for v in edge))
        if len(set(projection)) == 1:
            present = projection[0] < marked and tuple(sorted(local[v] for v in edge)) in internal
        else:
            present = projection in edges
        if present:
            enlarged_edges.append(list(edge))
    return {'weights': enlarged_weights, 'edges': enlarged_edges}


def audit(classification, bounds, copositive):
    family_results = {}
    matrix_ids = {}
    matrix_records = []
    method_total = Counter()
    substitution_cases = multiset_count = boundary_cases = remainders = 0
    rng = random.Random(20260913)
    for key, family in classification['family'].items():
        m, marked = family['m'], family['marked']
        independent = classify_independently(m, marked)
        assert independent['representative'] == family['representative'], key
        assert independent['labeled_count'] == family['labeled_count']
        assert independent['class_count'] == family['class_count']
        bound = bounds['family'][key]
        assert (bound['m'], bound['marked']) == (m, marked)
        assert bound['all_classes_covered'] and not bound['unresolved_mask'] and not bound['unexamined_mask']
        certificates = {int(mask): certificate for mask, certificate in bound['certificate_by_mask'].items()}
        assert set(certificates) == {r['mask'] for r in independent['representative']}
        method_counts = Counter()
        reviewed = []
        positions = alphabet(m)
        for representative in independent['representative']:
            mask = representative['mask']
            edges = {edge for i, edge in enumerate(positions) if mask >> i & 1}
            boundary_cases += boundary_check(m, marked, edges)
            polynomial = deficit_polynomial(m, marked, edges)
            if m == 1:
                assert marked == 1 and not edges and not polynomial
            certificate = certificates[mask]
            method = certificate['method']
            method_counts[method] += 1
            row = {'mask': mask, 'method': method}
            if method == 'convex_transfer':
                i, j = certificate['pair']
                assert type(i) is int and type(j) is int and 0 <= i < j < m
                direction = [int(k == i) - int(k == j) for k in range(m)]
                coefficients = []
                for label in range(m):
                    center = [int(k == label) for k in range(m)]
                    plus = [a + b for a, b in zip(center, direction)]
                    minus = [a - b for a, b in zip(center, direction)]
                    coefficient = augmented(edges, plus, marked) + augmented(edges, minus, marked) - 2 * augmented(edges, center, marked)
                    assert coefficient >= 0, (key, mask, (i, j), label, coefficient)
                    coefficients.append(coefficient)
                row.update(pair=[i, j], augmented_second_derivative_coefficients=coefficients)
            else:
                assert method == 'ray'
                direction = certificate['direction']
                assert len(direction) == m and all(type(v) is int and v >= 0 for v in direction) and any(direction)
                row.update(direction=direction, remainder=[])
                for minimum in range(m):
                    if not direction[minimum]:
                        continue
                    matrix = expanded_remainder(m, polynomial, direction, minimum)
                    if matrix not in matrix_ids:
                        singular, nonsingular = copositive(matrix)
                        matrix_ids[matrix] = len(matrix_records)
                        matrix_records.append({'matrix': matrix, 'singular_principal_faces': singular,
                                               'nonsingular_principal_faces': nonsingular})
                    row['remainder'].append({'minimum_label': minimum, 'matrix_id': matrix_ids[matrix]})
                    remainders += 1
            reviewed.append(row)
            for zero_allowed in (False, True):
                weights = [rng.randrange(0 if zero_allowed else 1, 10) for _ in range(m)]
                if not any(weights):
                    weights[rng.randrange(m)] = 1
                expanded = expand_t3(m, marked, edges, weights)
                reception = inspect(expanded)
                assert reception['valid'], (key, mask, reception)
                expected = 27 * density(edges, weights) + 15 * sum(w ** 3 for w in weights[:marked])
                assert reception['K'] == expected and reception['Q'] == 3 * sum(weights)
                assert len(expanded['weights']) == m + 2 * marked
                assert not reception['counterexample']
                substitution_cases += 1
                multiset_count += reception['checked_four_label_multisets']
        assert dict(method_counts) == bound['method_count']
        method_total.update(method_counts)
        independent['certificate_review'] = reviewed
        independent['method_count'] = dict(method_counts)
        family_results[key] = independent
    # Filling a nonsink creates the expected mixed tetrahedron.
    invalid = expand_t3(2, 1, {(0, 0, 1)}, [1, 1])
    assert not inspect(invalid)['valid']
    return {'family': family_results, 'matrix_record': matrix_records,
            'all_classifications_match': True, 'all_certificates_pass': True,
            'class_count': sum(v['class_count'] for v in family_results.values()),
            'labeled_count': sum(v['labeled_count'] for v in family_results.values()),
            'method_count': dict(method_total), 'quadratic_remainder_count': remainders,
            'unique_matrix_count': len(matrix_records),
            'singular_principal_faces': sum(row['singular_principal_faces'] for row in matrix_records),
            'nonsingular_principal_faces': sum(row['nonsingular_principal_faces'] for row in matrix_records),
            'boundary_restriction_cases': boundary_cases,
            't3_substitution_cases': substitution_cases, 't3_full_multisets_checked': multiset_count,
            'nonsink_substitution_negative_control': True,
            'one_label_marked_identity_checked': True}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=HERE / 'sink-template-review.json')
    parser.add_argument('--cpu-limit', type=int, default=30)
    args = parser.parse_args()
    resource.setrlimit(resource.RLIMIT_CPU, (args.cpu_limit, args.cpu_limit))
    started = time.process_time()
    paths = [HERE / 'sink-template-class.json', HERE / 'sink-template-bound.json']
    raw = [path.read_bytes() for path in paths]
    classification, bounds = map(json.loads, raw)
    source_path = HERE / 'sink-template.py'
    source_hash = sha256(source_path.read_bytes()).hexdigest()
    assert classification['source_sha256'] == bounds['source_sha256'] == source_hash
    assert sha256(raw[0]).hexdigest() == bounds['classification_sha256']
    expected = {f'{m}:{marked}' for m in range(1, 6) for marked in range(1, m + 1)}
    assert set(classification['family']) == set(bounds['family']) == expected
    assert bounds['all_classes_covered']
    helper_path = HERE / 'six-label-sparse-review.py'
    helper = runpy.run_path(str(helper_path))
    fixture = helper['arithmetic_fixture']()
    result = audit(classification, bounds, helper['copositive_by_principal_systems'])
    assert result['class_count'] == 658 and result['labeled_count'] == 10631
    assert result['method_count'] == {'ray': 562, 'convex_transfer': 96}
    assert result['quadratic_remainder_count'] == 1898
    result['arithmetic_fixture'] = fixture
    result['source_sha256'] = sha256(Path(__file__).read_bytes()).hexdigest()
    result['producer_source_sha256'] = source_hash
    result['input_sha256'] = {path.name: sha256(data).hexdigest() for path, data in zip(paths, raw)}
    result['independent_helper_sha256'] = sha256(helper_path.read_bytes()).hexdigest()
    result['receiver_sha256'] = sha256((HERE / 'template.py').read_bytes()).hexdigest()
    result['cpu_limit_seconds'] = args.cpu_limit
    result['cpu_seconds'] = time.process_time() - started
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    result['peak_rss_bytes'] = rss if sys.platform == 'darwin' else rss * 1024
    assert result['peak_rss_bytes'] < 300_000_000
    result['memory_limit_bytes'] = 300_000_000
    result['native_solves'] = 0
    result['status'] = 'passed'
    args.output.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({k: v for k, v in result.items() if k not in ('family', 'matrix_record')}, indent=2))


if __name__ == '__main__':
    main()
