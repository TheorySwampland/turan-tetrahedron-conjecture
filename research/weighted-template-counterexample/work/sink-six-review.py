"""Independent H-first marked-sink enumeration; initially a bounded feasibility probe.

No producer classification or polynomial routines are imported. Distinct-edge
hypergraphs are quotiented by S6 first, then marked subsets by their stabilizer.
"""

from __future__ import annotations

import argparse
from array import array
from collections import Counter
from hashlib import sha256
from itertools import combinations, combinations_with_replacement, permutations
import json
from math import gcd
from pathlib import Path
import random
import resource
import runpy
import struct
import sys
import time


HERE = Path(__file__).resolve().parent
TRIPLES = tuple(combinations(range(6), 3))
TRIPLE_INDEX = {e: i for i, e in enumerate(TRIPLES)}
PERMUTATIONS = tuple(permutations(range(6)))
QUAD_CLAUSES = tuple(sum(1 << TRIPLE_INDEX[e] for e in combinations(q, 3))
                    for q in combinations(range(6), 4))
POSITIONS = tuple(e for e in combinations_with_replacement(range(6), 3) if len(set(e)) > 1)
POSITION_INDEX = {e: i for i, e in enumerate(POSITIONS)}


def bit_image(mask, mapping):
    value = 0
    while mask:
        bit = mask & -mask
        value |= 1 << mapping[bit.bit_length() - 1]
        mask ^= bit
    return value


def permutation_tables():
    tables = []
    for p in PERMUTATIONS:
        mapping = tuple(TRIPLE_INDEX[tuple(sorted(p[v] for v in e))] for e in TRIPLES)
        halves = []
        for offset in (0, 10):
            values = array('I', [0]) * 1024
            for mask in range(1, 1024):
                bit = mask & -mask
                values[mask] = values[mask ^ bit] | (1 << mapping[offset + bit.bit_length() - 1])
            halves.append(values)
        tables.append(tuple(halves))
    return tables


def distinct_orbits():
    """Exact full S6 orbits of every legal subset of the twenty distinct edges."""
    tables = permutation_tables()
    available = bytearray([1]) * (1 << 20)
    for clause in QUAD_CLAUSES:
        free = ((1 << 20) - 1) ^ clause
        subset = free
        while True:
            available[clause | subset] = 0
            if not subset:
                break
            subset = (subset - 1) & free
    legal_count = sum(available)
    representatives = []
    for mask in range(1 << 20):
        if not available[mask]:
            continue
        lo, hi = mask & 1023, mask >> 10
        images = [left[lo] | right[hi] for left, right in tables]
        orbit = set(images)
        assert min(orbit) == mask
        for image in orbit:
            assert available[image]
            available[image] = 0
        automorphisms = tuple(PERMUTATIONS[i] for i, image in enumerate(images) if image == mask)
        assert len(orbit) * len(automorphisms) == 720
        representatives.append((mask, len(orbit), automorphisms))
    assert sum(size for _, size, _ in representatives) == legal_count
    return representatives, legal_count


def colored_hypergraphs(hypergraph, automorphisms):
    """Represent all nonempty marked-subset orbits and move marks first."""
    remaining = set(range(1, 64))
    while remaining:
        marked_mask = min(remaining)
        orbit = {bit_image(marked_mask, p) for p in automorphisms}
        assert orbit <= remaining
        remaining.difference_update(orbit)
        labels = [v for v in range(6) if marked_mask >> v & 1]
        marked = len(labels)
        labels += [v for v in range(6) if not marked_mask >> v & 1]
        inverse = {v: i for i, v in enumerate(labels)}
        mapping = [TRIPLE_INDEX[tuple(sorted(inverse[v] for v in e))] for e in TRIPLES]
        renamed = bit_image(hypergraph, mapping)
        stabilizer = tuple(tuple(inverse[p[v]] for v in labels)
                           for p in automorphisms if bit_image(marked_mask, p) == marked_mask)
        yield marked, renamed, stabilizer


def maximal_cliques(neighbors):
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
            yield from recurse(selected | bit, possible & neighbors[v], excluded & neighbors[v])
            possible ^= bit
            excluded |= bit
            branches ^= bit
    yield from recurse(0, (1 << len(neighbors)) - 1, 0)


def maximal_arc_orbits(hypergraph, marked, automorphisms):
    arcs = tuple((a, b) for a in range(marked, 6) for b in range(6) if a != b)
    arc_index = {edge: i for i, edge in enumerate(arcs)}
    conflicts = [0] * len(arcs)
    for i, (a, b) in enumerate(arcs):
        for j in range(i):
            c, d = arcs[j]
            if (a, b) == (d, c) or (a == c and hypergraph >> TRIPLE_INDEX[tuple(sorted((a, b, d)))] & 1):
                conflicts[i] |= 1 << j
                conflicts[j] |= 1 << i
    all_arcs = (1 << len(arcs)) - 1
    neighbors = [all_arcs & ~(conflict | (1 << i)) for i, conflict in enumerate(conflicts)]
    unblocked = [i for i in range(20) if not hypergraph >> i & 1
                 and not any((hypergraph | (1 << i)) & q == q for q in QUAD_CLAUSES)]
    fans = {}
    for i in unblocked:
        e = TRIPLES[i]
        fans[i] = [sum(1 << arc_index[(a, b)] for b in e if b != a) for a in e if a >= marked]
    maps = [tuple(arc_index[(p[a], p[b])] for a, b in arcs) for p in automorphisms]
    candidates = accepted = 0
    representatives = []
    seen = set()
    for selected in maximal_cliques(neighbors):
        candidates += 1
        if any(not any(selected & fan == fan for fan in fans[i]) for i in unblocked):
            continue
        accepted += 1
        if selected in seen:
            continue
        orbit = {bit_image(selected, mapping) for mapping in maps}
        seen.update(orbit)
        representatives.append((min(orbit), len(orbit)))
    assert len(seen) == accepted
    return candidates, representatives, arcs


def probe(seconds):
    started = time.process_time()
    hypergraphs, legal_count = distinct_orbits()
    quotient_cpu = time.process_time() - started
    colored = [item for h, _, aut in hypergraphs for item in colored_hypergraphs(h, aut)]
    counts = Counter(k for k, _, _ in colored)
    results = []
    # Spread sampled H across density; an empty-first prefix alone is misleading.
    ordered = sorted(colored, key=lambda row: (row[1].bit_count(), row[1], row[0]))
    stride = 251
    visited = set()
    index = 0
    while len(visited) < len(ordered) and time.process_time() - started < seconds:
        while index in visited:
            index = (index + 1) % len(ordered)
        visited.add(index)
        marked, h, aut = ordered[index]
        before = time.process_time()
        candidates, representatives, _ = maximal_arc_orbits(h, marked, aut)
        results.append({'marked': marked, 'hypergraph': h, 'distinct_edges': h.bit_count(),
                        'candidates': candidates, 'classes': len(representatives),
                        'cpu_seconds': time.process_time() - before})
        index = (index + stride) % len(ordered)
    return {'status': 'feasibility_only', 'legal_distinct_hypergraphs': legal_count,
            'distinct_hypergraph_orbits': len(hypergraphs), 'quotient_cpu_seconds': quotient_cpu,
            'colored_hypergraph_count': len(colored), 'colored_counts_by_marked': dict(counts),
            'sample_count': len(results), 'sample': results,
            'total_cpu_seconds': time.process_time() - started,
            'peak_rss_bytes': resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}


def marked_tables(marked):
    tables = []
    for p in PERMUTATIONS:
        if set(p[:marked]) != set(range(marked)):
            continue
        mapping = tuple(POSITION_INDEX[tuple(sorted(p[v] for v in e))] for e in POSITIONS)
        chunks = []
        for offset in range(0, 50, 10):
            values = array('Q', [0]) * 1024
            for mask in range(1, 1024):
                bit = mask & -mask
                values[mask] = values[mask ^ bit] | (1 << mapping[offset + bit.bit_length() - 1])
            chunks.append(values)
        tables.append(tuple(chunks))
    return tables


def canonical(mask, tables):
    a, b, c, d, e = ((mask >> offset) & 1023 for offset in range(0, 50, 10))
    return min(t[0][a] | t[1][b] | t[2][c] | t[3][d] | t[4][e] for t in tables)


def classify():
    started = time.process_time()
    hypergraphs, legal_count = distinct_orbits()
    colored = [[] for _ in range(7)]
    for h, _, aut in hypergraphs:
        for marked, renamed, stabilizer in colored_hypergraphs(h, aut):
            colored[marked].append((renamed, stabilizer))
    families = {}
    for marked in range(1, 7):
        before = time.process_time()
        tables = marked_tables(marked)
        representatives = {}
        candidates = 0
        for h, aut in colored[marked]:
            count, arc_reps, arcs = maximal_arc_orbits(h, marked, aut)
            candidates += count
            h_full = sum(1 << POSITION_INDEX[e] for i, e in enumerate(TRIPLES) if h >> i & 1)
            arc_positions = [POSITION_INDEX[tuple(sorted((a, a, b)))] for a, b in arcs]
            h_orbit = len(tables) // len(aut)
            assert h_orbit * len(aut) == len(tables)
            for selected, arc_orbit in arc_reps:
                full = h_full | sum(1 << position for i, position in enumerate(arc_positions)
                                    if selected >> i & 1)
                representative = canonical(full, tables)
                assert representative not in representatives
                representatives[representative] = h_orbit * arc_orbit
        row = {'m': 6, 'marked': marked, 'colored_hypergraph_orbits': len(colored[marked]),
               'maximal_compatible_arc_candidates': candidates,
               'class_count': len(representatives), 'labeled_count': sum(representatives.values()),
               'representative': [{'mask': mask, 'orbit_size': representatives[mask]}
                                  for mask in sorted(representatives)],
               'cpu_seconds': time.process_time() - before}
        families[f'6:{marked}'] = row
        print(json.dumps({key: value for key, value in row.items() if key != 'representative'}), flush=True)
    return {'status': 'independent_classification_complete_producer_comparison_pending',
            'legal_distinct_hypergraphs': legal_count, 'distinct_hypergraph_orbits': len(hypergraphs),
            'family': families, 'class_count': sum(f['class_count'] for f in families.values()),
            'labeled_count': sum(f['labeled_count'] for f in families.values()),
            'total_cpu_seconds': time.process_time() - started,
            'peak_rss_bytes': resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}


def exact_psd(matrix):
    """Integer Schur complements, with positive gcd rescaling at each step."""
    a = tuple(map(tuple, matrix))
    assert all(a[i][j] == a[j][i] for i in range(len(a)) for j in range(len(a)))
    while a:
        pivot = a[0][0]
        if pivot < 0:
            return False
        if pivot == 0:
            if any(a[0][1:]):
                return False
            a = tuple(tuple(row[1:]) for row in a[1:])
            continue
        smaller = tuple(tuple(pivot * a[i][j] - a[i][0] * a[0][j]
                              for j in range(1, len(a))) for i in range(1, len(a)))
        divisor = 0
        for row in smaller:
            for value in row:
                divisor = gcd(divisor, value)
        a = tuple(tuple(value // (divisor or 1) for value in row) for row in smaller)
    return True


def positive_negative_unit_solution(matrix):
    """Return whether Az=-1 has z>0; return None for a singular A.

    Fraction-free elimination of one augmented system followed by back
    substitution at the product-of-pivots integer scale. This does not use
    determinants or the producer's repeated-column Cramer solver.
    """
    n = len(matrix)
    a = [list(row) + [-1] for row in matrix]
    previous = 1
    for column in range(n):
        row = next((i for i in range(column, n) if a[i][column]), None)
        if row is None:
            return None
        a[column], a[row] = a[row], a[column]
        pivot = a[column][column]
        for i in range(column + 1, n):
            entry = a[i][column]
            for j in range(column + 1, n + 1):
                numerator = pivot * a[i][j] - entry * a[column][j]
                assert numerator % previous == 0
                a[i][j] = numerator // previous
            a[i][column] = 0
        previous = pivot
    scale = 1
    for i in range(n):
        scale *= a[i][i]
    solution = [0] * n
    for i in reversed(range(n)):
        numerator = scale * a[i][n] - sum(a[i][j] * solution[j] for j in range(i + 1, n))
        assert numerator % a[i][i] == 0
        solution[i] = numerator // a[i][i]
    assert all(sum(matrix[i][j] * solution[j] for j in range(n)) == -scale for i in range(n))
    return all(value * scale > 0 for value in solution)


def independent_principal_faces(matrix):
    singular = nonsingular = 0
    for size in range(1, len(matrix) + 1):
        for subset in combinations(range(len(matrix)), size):
            a = tuple(tuple(matrix[i][j] for j in subset) for i in subset)
            verdict = positive_negative_unit_solution(a)
            assert verdict is not True, ('negative principal face', subset, matrix)
            singular += verdict is None
            nonsingular += verdict is not None
    return singular, nonsingular


def simultaneous_remainders(polynomial, direction):
    """Expand the seven nonconstant-in-t terms of each cubic monomial once.

    The resulting 7x7 matrix represents (D(x+tv)-D(x))/t, multiplied by
    two. Restricting x_k=0 deletes row/column k+1, yielding each required
    6x6 remainder without repeating the symbolic expansion.
    """
    matrix = [[0] * 7 for _ in range(7)]
    for (a, b, c), coefficient in polynomial.items():
        matrix[0][0] += 2 * coefficient * direction[a] * direction[b] * direction[c]
        for remaining, u, v in ((a, b, c), (b, a, c), (c, a, b)):
            # The t^2*x_remaining term chooses the other two monomial slots.
            value = coefficient * direction[u] * direction[v]
            matrix[0][remaining + 1] += value
            matrix[remaining + 1][0] += value
            # The t*x_u*x_v term chooses the remaining monomial slot.
            value = coefficient * direction[remaining]
            if u == v:
                matrix[u + 1][u + 1] += 2 * value
            else:
                matrix[u + 1][v + 1] += value
                matrix[v + 1][u + 1] += value
    result = {}
    for minimum in range(6):
        if direction[minimum]:
            indices = [i for i in range(7) if i != minimum + 1]
            result[minimum] = tuple(tuple(matrix[i][j] for j in indices) for i in indices)
    return result


def audit_certificates(independent, minimum_marked=1):
    started = time.process_time()
    class_path, bound_path = HERE / 'sink-six-class.json', HERE / 'sink-six-bound.json'
    raw_class, raw_bound = class_path.read_bytes(), bound_path.read_bytes()
    primary, bounds = json.loads(raw_class), json.loads(raw_bound)
    expected_keys = {f'6:{k}' for k in range(1, 7)}
    assert set(primary['family']) == set(bounds['family']) == set(independent['family']) == expected_keys
    producer_hash = sha256((HERE / 'sink-six.py').read_bytes()).hexdigest()
    assert primary['dependency_sha256']['sink-six.py'] == producer_hash
    for record in (primary, bounds):
        for name, expected in record['dependency_sha256'].items():
            assert sha256((HERE / name).read_bytes()).hexdigest() == expected, name
    assert bounds['classification_sha256'] == sha256(raw_class).hexdigest()
    old_path, arithmetic_path = HERE / 'sink-template-review.py', HERE / 'six-label-sparse-review.py'
    old = runpy.run_path(str(old_path))
    arithmetic = runpy.run_path(str(arithmetic_path))
    arithmetic_fixture = arithmetic['arithmetic_fixture']()
    rng = random.Random(20260914)
    psd_fixtures = system_fixtures = expansion_fixtures = 0
    for size in range(1, 7):
        for _ in range(30):
            matrix = [[rng.randrange(-4, 7) for _ in range(size)] for _ in range(size)]
            matrix = tuple(tuple(matrix[min(i, j)][max(i, j)] for j in range(size)) for i in range(size))
            assert exact_psd(matrix) == arithmetic['principal_psd'](matrix)
            psd_fixtures += 1
            denominator = arithmetic['determinant'](matrix)
            if denominator:
                expected = all(arithmetic['determinant'](tuple(tuple(-1 if j == column else matrix[i][j]
                                     for j in range(size)) for i in range(size))) * denominator > 0
                               for column in range(size))
            else:
                expected = None
            assert positive_negative_unit_solution(matrix) == expected
            system_fixtures += 1
    for marked in range(1, 7):
        items = independent['family'][f'6:{marked}']['representative']
        for item in items[::max(1, len(items) // 10)]:
            edges = {e for i, e in enumerate(POSITIONS) if item['mask'] >> i & 1}
            polynomial = old['deficit_polynomial'](6, marked, edges)
            for direction in ((1,) * 6, (0, 1, 2, 0, 2, 1)):
                for minimum, matrix in simultaneous_remainders(polynomial, direction).items():
                    assert matrix == old['expanded_remainder'](6, polynomial, direction, minimum)
                    expansion_fixtures += 1
    matrix_methods = {}
    face_counts = Counter()
    family_results = {}
    remainder_count = substitution_cases = multiset_count = 0
    class_comparison_cpu = 0.0
    selected_keys = sorted(key for key in expected_keys if int(key.split(':')[1]) >= minimum_marked)
    for key in selected_keys:
        before = time.process_time()
        actual, given, bound = independent['family'][key], primary['family'][key], bounds['family'][key]
        assert actual['representative'] == given['representative'], key
        for field in ('m', 'marked', 'class_count', 'labeled_count'):
            assert actual[field] == given[field], (key, field)
        assert (bound['m'], bound['marked']) == (6, actual['marked'])
        class_comparison_cpu += time.process_time() - before
        certificates = {int(mask): record for mask, record in bound['certificate_by_mask'].items()}
        unresolved, unexamined = set(bound['unresolved_mask']), set(bound['unexamined_mask'])
        masks = {r['mask'] for r in actual['representative']}
        assert not (set(certificates) & unresolved or set(certificates) & unexamined or unresolved & unexamined)
        assert set(certificates) | unresolved | unexamined == masks
        assert bound['all_classes_covered'] == (not unresolved and not unexamined)
        marked, methods = actual['marked'], Counter()
        direction_supports = Counter()
        nonuniform_directions = 0
        clauses = old['clauses_from_actual_vertices'](6, POSITIONS)
        for mask, certificate in certificates.items():
            assert not any(mask & clause == clause for clause in clauses)
            edges = {e for i, e in enumerate(POSITIONS) if mask >> i & 1}
            assert all(old['repeated_source'](e) >= marked for e in edges if len(set(e)) == 2)
            method = certificate['method']
            methods[method] += 1
            if method == 'convex_transfer':
                i, j = certificate['pair']
                assert type(i) is int and type(j) is int and 0 <= i < j < 6
                direction = [int(k == i) - int(k == j) for k in range(6)]
                for label in range(6):
                    center = [int(k == label) for k in range(6)]
                    plus = [a + b for a, b in zip(center, direction)]
                    minus = [a - b for a, b in zip(center, direction)]
                    assert old['augmented'](edges, plus, marked) + old['augmented'](edges, minus, marked) >= 2 * old['augmented'](edges, center, marked)
                continue
            assert method == 'ray'
            direction = certificate['direction']
            assert len(direction) == 6 and all(type(v) is int and v >= 0 for v in direction) and any(direction)
            direction_supports[sum(v > 0 for v in direction)] += 1
            nonuniform_directions += len({v for v in direction if v}) > 1
            polynomial = old['deficit_polynomial'](6, marked, edges)
            for minimum, matrix in simultaneous_remainders(polynomial, direction).items():
                remainder_count += 1
                matrix_key = struct.pack('<36q', *(v for row in matrix for v in row))
                if matrix_key in matrix_methods:
                    continue
                if all(v >= 0 for row in matrix for v in row):
                    verdict = 'nonnegative'
                else:
                    negative_part = tuple(tuple(v if i == j or v < 0 else 0 for j, v in enumerate(row))
                                          for i, row in enumerate(matrix))
                    if exact_psd(negative_part):
                        verdict = 'negative_part_psd'
                    elif exact_psd(matrix):
                        verdict = 'psd'
                    else:
                        singular, nonsingular = independent_principal_faces(matrix)
                        face_counts.update(singular=singular, nonsingular=nonsingular)
                        verdict = 'principal_face'
                matrix_methods[matrix_key] = verdict
        assert dict(methods) == bound['method_count']
        # Existing substitution implementation, recalibrated at the new size and every k.
        for mask in (min(masks), max(masks)):
            edges = {e for i, e in enumerate(POSITIONS) if mask >> i & 1}
            old['boundary_check'](6, marked, edges)
            weights = [rng.randrange(10) for _ in range(6)]
            if not any(weights):
                weights[0] = 1
            reception = old['inspect'](old['expand_t3'](6, marked, edges, weights))
            assert reception['valid']
            assert reception['K'] == 27 * old['density'](edges, weights) + 15 * sum(w ** 3 for w in weights[:marked])
            assert reception['Q'] == 3 * sum(weights)
            substitution_cases += 1
            multiset_count += reception['checked_four_label_multisets']
        family_results[key] = {'classification_exactly_matches': True, 'class_count': len(masks),
                               'labeled_count': actual['labeled_count'], 'method_count': dict(methods),
                               'unresolved_count': len(unresolved), 'unexamined_count': len(unexamined),
                               'all_classes_covered': bound['all_classes_covered'],
                               'direction_support_size_count': dict(direction_supports),
                               'nonuniform_direction_class_count': nonuniform_directions,
                               'cpu_seconds': time.process_time() - before}
        checkpoint = {'status': 'partial_checkpoint', 'completed_family': family_results,
                      'certificate_cpu_seconds': time.process_time() - started,
                      'quadratic_remainder_count': remainder_count,
                      'unique_matrix_count': len(matrix_methods),
                      'matrix_method_count': dict(Counter(matrix_methods.values())),
                      'source_sha256': sha256(Path(__file__).read_bytes()).hexdigest(),
                      'input_sha256': {class_path.name: sha256(raw_class).hexdigest(),
                                       bound_path.name: sha256(raw_bound).hexdigest()},
                      'peak_rss_bytes': resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}
        (HERE / 'sink-six-review-checkpoint.json').write_text(json.dumps(checkpoint, indent=2) + '\n')
        print(json.dumps({'family': key, **family_results[key]}), flush=True)
    covered = all(f['all_classes_covered'] for f in family_results.values())
    assert bounds['all_classes_covered'] == covered
    matrix_digest = sha256()
    for matrix_key in sorted(matrix_methods):
        matrix_digest.update(matrix_key)
    return {'status': ('passed' if minimum_marked == 1 else 'passed_selected_families') if covered else 'reviewed_partial_certificate_coverage',
            'family': family_results, 'all_classifications_match': True,
            'all_supplied_certificates_pass': True, 'all_classes_covered': covered,
            'scope': selected_keys,
            'class_count': sum(f['class_count'] for f in family_results.values()),
            'labeled_count': sum(f['labeled_count'] for f in family_results.values()),
            'quadratic_remainder_count': remainder_count, 'unique_matrix_count': len(matrix_methods),
            'matrix_method_count': dict(Counter(matrix_methods.values())),
            'sorted_matrix_key_sha256': matrix_digest.hexdigest(),
            'fallback_principal_face_count': dict(face_counts), 'psd_comparison_fixture_count': psd_fixtures,
            'independent_system_comparison_fixture_count': system_fixtures,
            'literal_expansion_comparison_fixture_count': expansion_fixtures,
            'arithmetic_fixture': arithmetic_fixture, 't3_substitution_cases': substitution_cases,
            't3_full_multisets_checked': multiset_count, 'class_comparison_cpu_seconds': class_comparison_cpu,
            'input_sha256': {class_path.name: sha256(raw_class).hexdigest(),
                             bound_path.name: sha256(raw_bound).hexdigest()},
            'producer_source_sha256': producer_hash,
            'certificate_source_sha256': bounds['dependency_sha256']['sink-six-bound.py'],
            'independent_helper_sha256': {p.name: sha256(p.read_bytes()).hexdigest() for p in (old_path, arithmetic_path)},
            'certificate_cpu_seconds': time.process_time() - started,
            'classification_cpu_seconds': independent['total_cpu_seconds'],
            'prior_comparison_cpu_seconds': 0.057419,
            'capped_attempt_record': 'sink-six-review-capped.json',
            'additional_optimized_replay_cpu_allocation': 60,
            'total_cpu_seconds': independent['total_cpu_seconds'] + time.process_time() - started,
            'peak_rss_bytes': resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
            'native_solves': 0}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--mode', choices=('probe', 'classify', 'certificate'), default='probe')
    parser.add_argument('--probe-seconds', type=float, default=8)
    parser.add_argument('--cpu-limit', type=int, default=10)
    parser.add_argument('--minimum-marked', type=int, choices=range(1, 7), default=1)
    parser.add_argument('--output', type=Path, default=HERE / 'sink-six-review-probe.json')
    args = parser.parse_args()
    resource.setrlimit(resource.RLIMIT_CPU, (args.cpu_limit, args.cpu_limit))
    if args.mode == 'probe':
        result = probe(args.probe_seconds)
    elif args.mode == 'classify':
        result = classify()
    else:
        independent = json.loads((HERE / 'sink-six-review-class.json').read_text())
        result = audit_certificates(independent, args.minimum_marked)
    result['source_sha256'] = sha256(Path(__file__).read_bytes()).hexdigest()
    if sys.platform != 'darwin':
        result['peak_rss_bytes'] *= 1024
    assert result['peak_rss_bytes'] < 400_000_000
    args.output.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({key: value for key, value in result.items() if key not in ('sample', 'family')}, sort_keys=True))


if __name__ == '__main__':
    main()
