#!/usr/bin/env python3
"""Compact classification of seven-label templates with two adjacent missing pairs."""
import argparse
from collections import Counter
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, permutations, product
import hashlib
import json
from pathlib import Path
import random
import resource
import runpy
import time

HERE = Path(__file__).resolve().parent
M = 7
MISSING = {(0, 1), (0, 2)}
ALPHABET = [e for e in combinations_with_replacement(range(M), 3) if len(set(e)) > 1]
INDEX = {e: i for i, e in enumerate(ALPHABET)}
TRIPLES = list(combinations(range(M), 3))
TINDEX = {e: i for i, e in enumerate(TRIPLES)}
TAIL_PAIRS = list(combinations(range(3, 7), 2))
CROSS = [(a, b) for a in range(3) for b in range(3, 7)]
CROSS_INDEX = {e: i for i, e in enumerate(CROSS)}
QUADS = [(q, sum(1 << TINDEX[e] for e in combinations(q, 3))) for q in combinations(range(M), 4)]
CLAUSES = tuple(sorted({sum(1 << INDEX[e] for e in set(q[:i] + q[i+1:] for i in range(4)))
                        for q in combinations_with_replacement(range(M), 4)
                        if all(len(set(q[:i] + q[i+1:])) > 1 for i in range(4))}))
RINDEX = {(a, b): INDEX[tuple(sorted((a, a, b)))] for a in range(M) for b in range(M) if a != b}
ARITHMETIC = None
PSD = None


def literal(mask):
    return all(mask & clause != clause for clause in CLAUSES)


def transform_arcs(arcs, p):
    return {(p[a], p[b]) for a, b in arcs}


def tail_catalog():
    group = [tuple(range(3)) + p for p in permutations(range(3, 7))]
    remaining = set(range(64))
    result = []
    while remaining:
        code = min(remaining)
        arcs = {(b, a) if code >> j & 1 else (a, b) for j, (a, b) in enumerate(TAIL_PAIRS)}
        images = [transform_arcs(arcs, p) for p in group]
        orbit = {sum(1 << j for j, (a, b) in enumerate(TAIL_PAIRS) if (b, a) in image) for image in images}
        assert orbit <= remaining
        remaining.difference_update(orbit)
        automorphisms = [p for p, image in zip(group, images) if image == arcs]
        result.append({'code': code, 'arcs': arcs, 'automorphisms': automorphisms,
                       'labeled_tail_tournament_count': len(orbit)})
    assert len(result) == 4 and sorted(len(f['automorphisms']) for f in result) == [1, 1, 3, 3]
    assert sum(f['labeled_tail_tournament_count'] for f in result) == 64
    return result


def extension(mask):
    for i, j in sorted(MISSING):
        assert not mask >> RINDEX[i, j] & 1 and not mask >> RINDEX[j, i] & 1
        for a, b in ((i, j), (j, i)):
            if literal(mask | 1 << RINDEX[a, b]):
                return ['extend', a, b]
    return None


def classify(cpu_limit):
    started = time.process_time()
    deadline = started + cpu_limit
    records = []
    families = []
    histogram = Counter()
    counts = Counter()
    orientation_orbits = Counter()
    common = 1 << TINDEX[(0, 1, 2)]
    for tail in tail_catalog():
        automorphisms = tail['automorphisms']
        cross_maps = [[CROSS_INDEX[(p[a], p[b])] for a, b in CROSS] for p in automorphisms]
        triple_maps = [[TINDEX[tuple(sorted(p[a] for a in e))] for e in TRIPLES] for p in automorphisms]
        family_count = Counter()
        for code in range(4096):
            assert time.process_time() < deadline, 'Classification CPU limit reached'
            active = [i for i in range(12) if code >> i & 1]
            images = [sum(1 << mapping[i] for i in active) for mapping in cross_maps]
            if min(images) != code:
                continue
            stabilizer = [j for j, image in enumerate(images) if image == code]
            orientation_orbit_size = 48 // len(stabilizer)
            orientation_orbits[orientation_orbit_size] += 1
            arcs = tail['arcs'] | {(1, 2)} | {(b, a) if code >> j & 1 else (a, b) for j, (a, b) in enumerate(CROSS)}
            eligible = sum(1 << j for j, e in enumerate(TRIPLES)
                           if not any(all((a, b) in arcs for b in e if b != a) for a in e))
            conflicts = [(q, faces) for q, faces in QUADS if faces & eligible == faces]
            assert all(q[:3] == (0, 1, 2) for q, _ in conflicts)
            assert [q[3] for q, _ in conflicts] == [d for d in range(3, 7)
                                                    if {(0, d), (2, d), (d, 1)} <= arcs]
            histogram[len(conflicts)] += orientation_orbit_size
            family_count['orientation_class_count'] += 1
            repeated = sum(1 << RINDEX[a, b] for a, b in arcs)
            if conflicts:
                private = [[1 << j for j in range(35) if (faces ^ common) >> j & 1] for _, faces in conflicts]
                assert all(len(options) == 3 for options in private)
                assert len({bit for options in private for bit in options}) == 3 * len(private)
                covers = [common] + [sum(choice) for choice in product(*private)]
                assert len(covers) == 1 + 3 ** len(conflicts)
            else:
                covers = [0]
            family_count['H_candidate_before_stabilizer_quotient'] += len(covers)
            for cover in covers:
                kept = eligible ^ cover
                selected = [j for j in range(35) if kept >> j & 1]
                orbit = {sum(1 << triple_maps[s][j] for j in selected) for s in stabilizer}
                if min(orbit) != kept:
                    continue
                full_orbit_size = 48 * len(orbit) // len(stabilizer)
                mask = repeated | sum(1 << INDEX[TRIPLES[j]] for j in selected)
                assert literal(mask)
                assert all(not literal(mask | 1 << INDEX[e]) for e in TRIPLES if not mask >> INDEX[e] & 1)
                proof = extension(mask)
                records.append([mask, full_orbit_size, proof])
                method = 'extension' if proof else 'fully_maximal_survivor'
                family_count[method + '_class_count'] += 1
                family_count['maximal_H_labeled_count'] += full_orbit_size
                counts[method + '_class_count'] += 1
                counts['maximal_H_labeled_count'] += full_orbit_size
        families.append({'tail_tournament_code': tail['code'], 'tail_arcs': sorted(tail['arcs']),
                         'tail_automorphism_count': len(automorphisms),
                         'labeled_tail_tournament_count': tail['labeled_tail_tournament_count'],
                         **family_count})
    assert sum(size * number for size, number in orientation_orbits.items()) == 1 << 19
    assert dict(orientation_orbits) == {48: 10880, 16: 128}
    records.sort(key=lambda row: row[0])
    assert len({row[0] for row in records}) == len(records)
    assert len(records) == counts['extension_class_count'] + counts['fully_maximal_survivor_class_count']
    assert sum(row[1] for row in records) == counts['maximal_H_labeled_count']
    return {'schema': 'compact-adjacent-maximal-H-v1', 'm': M, 'missing_pair': sorted(MISSING),
            'record_schema': ['mask', 'full_fixed_missing_graph_orbit_size', 'extension_or_null'],
            'canonical_convention': 'Fix 1->2; canonical tail tournament; minimum cross-bit orientation under tail automorphisms; minimum H under that orientation stabilizer',
            'fixed_missing_graph_automorphism_count': 48, 'full_labeled_orientation_count': 1 << 19,
            'orientation_class_count': sum(orientation_orbits.values()),
            'orientation_orbit_size_histogram': dict(orientation_orbits),
            'labeled_conflict_count_histogram': dict(sorted(histogram.items())),
            'class_count': len(records), **counts, 'family': families, 'record': records,
            'record_sha256': hashlib.sha256(json.dumps(records, separators=(',', ':')).encode()).hexdigest(),
            'all_classes_examined': True, 'cpu_seconds': round(time.process_time() - started, 6),
            'max_rss_bytes': resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}


def merge(mask):
    for a, b in sorted(MISSING):
        if all(((mask >> RINDEX[a, k]) & 1) + ((mask >> RINDEX[b, k]) & 1)
               >= 2 * ((mask >> INDEX[tuple(sorted((a, b, k)))]) & 1)
               for k in range(M) if k not in (a, b)):
            return [a, b]


def derivative(arcs, triples, v):
    total = sum(v)
    d = 5 * total ** 3
    g = [15 * total ** 2] * M
    h = [[30 * total] * M for _ in range(M)]
    for a, b in arcs:
        x, y = v[a], v[b]
        d -= 27 * x * x * y
        g[a] -= 54 * x * y
        g[b] -= 27 * x * x
        h[a][a] -= 54 * y
        h[a][b] -= 54 * x
        h[b][a] -= 54 * x
    for a, b, c in triples:
        x, y, z = v[a], v[b], v[c]
        d -= 54 * x * y * z
        g[a] -= 54 * y * z
        g[b] -= 54 * x * z
        g[c] -= 54 * x * y
        h[a][b] -= 54 * z
        h[b][a] -= 54 * z
        h[a][c] -= 54 * y
        h[c][a] -= 54 * y
        h[b][c] -= 54 * x
        h[c][b] -= 54 * x
    return d, g, h


@lru_cache(maxsize=10000)
def copositive(matrix):
    if any(matrix[i][i] < 0 for i in range(len(matrix))):
        return False
    if all(x >= 0 for row in matrix for x in row):
        return True
    negative = [[x if i == j or x < 0 else 0 for j, x in enumerate(row)] for i, row in enumerate(matrix)]
    if PSD(negative) or PSD(matrix):
        return True
    try:
        ARITHMETIC['copositive_by_principal_systems'](matrix)
    except AssertionError as error:
        if error.args and isinstance(error.args[0], tuple) and error.args[0][0] == 'negative principal face':
            return False
        raise
    return True


def directions():
    vectors = [(1,) * M] + [tuple(int(i in s) for i in range(M)) for size in (3, 5, 2, 4, 6, 1)
                           for s in combinations(range(M), size)]
    vectors += sorted((v for v in product(range(3), repeat=M) if 1 in v and 2 in v),
                      key=lambda v: (sum(a > 0 for a in v), sum(v), v))
    return [(v, sum(v), sum(1 << i for i in range(M) if v[i]),
             sum(1 << i for i in range(M) if v[i] == 2)) for v in vectors]


def ray_search(mask, pool, deadline, count):
    arcs = [(a, b) for a, b in RINDEX if mask >> RINDEX[a, b] & 1]
    triples = [e for e in TRIPLES if mask >> INDEX[e] & 1]
    outgoing = [sum(1 << b for a, b in arcs if a == i) for i in range(M)]
    for v, total, support, doubled in pool:
        if time.process_time() >= deadline:
            return 'unexamined', None
        count['direction_considered'] += 1
        positions = range(M) if support.bit_count() > 1 else [i for i in range(M) if not support >> i & 1]
        if any(9 * ((outgoing[i] & support).bit_count() + (outgoing[i] & doubled).bit_count()) > 5 * total for i in positions):
            count['direction_diagonal_rejected'] += 1
            continue
        d, g, h = derivative(arcs, triples, v)
        if d < 0:
            return 'strict_candidate', list(v)
        success = True
        for k in range(M):
            if not v[k]:
                continue
            if time.process_time() >= deadline:
                return 'unexamined', None
            rest = [i for i in range(M) if i != k]
            matrix = tuple(tuple(row) for row in [[2*d] + [g[i] for i in rest]] +
                           [[g[i]] + [h[i][j] for j in rest] for i in rest])
            if not copositive(matrix):
                success = False
                break
        if success:
            return 'certified', ['ray', *v]
    return 'pool_exhausted', None


def direct_candidate(mask, weights):
    from template import inspect
    artifact = {'weights': list(weights), 'edges': [list(e) for j, e in enumerate(ALPHABET) if mask >> j & 1]}
    checked = inspect(artifact)
    assert checked['valid']
    return {'mask': mask, **artifact, 'direct_check': checked,
            'margin_9K_minus_5Q3': 9 * checked['K'] - 5 * sum(weights) ** 3}


def candidate_search(mask, deadline):
    from search import Space
    space = Space(M)
    rng = random.Random(73103 + mask)
    counter = Counter()
    best = None
    trials = 0
    while trials < 32 and time.process_time() < deadline:
        cuts = sorted([0, 3593] + [rng.randrange(3594) for _ in range(6)])
        weights = [1 + b - a for a, b in zip(cuts, cuts[1:])]
        rng.shuffle(weights)
        weights, score = space.optimize_weights(mask, weights, counter, minimum_weight=1)
        assert sum(weights) == 3600
        if best is None or score > best[0]:
            best = (score, weights)
        trials += 1
    result = {'mask': mask, 'trial_count': trials, 'counter': dict(counter),
              'scope': 'Bounded seeded positive-weight integer ascent, not an upper bound'}
    if best:
        result['best'] = direct_candidate(mask, best[1])
        assert result['best']['direct_check']['K'] == best[0]
    return result


def certify(class_path, cpu_limit):
    global ARITHMETIC, PSD
    started = time.process_time()
    deadline = started + cpu_limit
    ARITHMETIC = runpy.run_path(str(HERE / 'six-label-sparse-review.py'))
    PSD = runpy.run_path(str(HERE / 'five-label-bound.py'))['psd']
    classification = json.loads(class_path.read_text())
    pool = directions()
    count = Counter()
    proofs = {}
    unresolved = []
    unexamined = []
    searches = []
    strict = None
    reserve_remaining = 10.0
    for ordinal, (mask, _, ext) in enumerate(classification['record']):
        if ext:
            continue
        if time.process_time() >= deadline - reserve_remaining or strict is not None:
            unexamined.append(mask)
            continue
        pair = merge(mask)
        if pair is not None:
            status, proof = 'certified', ['merge', *pair]
        else:
            status, proof = ray_search(mask, pool, deadline - reserve_remaining, count)
        if status == 'certified':
            proofs[mask] = proof
        elif status == 'unexamined':
            unexamined.append(mask)
        elif status == 'strict_candidate':
            strict = direct_candidate(mask, proof)
            assert strict['margin_9K_minus_5Q3'] > 0
            unresolved.append(mask)
            print(json.dumps({'STRICT_CANDIDATE': strict}), flush=True)
        else:
            unresolved.append(mask)
            print(json.dumps({'TRUE_RAY_POOL_EXHAUSTED': mask}), flush=True)
            if reserve_remaining > 0:
                search_started = time.process_time()
                search = candidate_search(mask, min(deadline, search_started + reserve_remaining))
                reserve_remaining = max(0, reserve_remaining - (time.process_time() - search_started))
                searches.append(search)
                if search.get('best', {}).get('margin_9K_minus_5Q3', 0) > 0:
                    strict = search['best']
                    print(json.dumps({'STRICT_CANDIDATE': strict}), flush=True)
        if ordinal % 1000 == 0:
            print(json.dumps({'class_position': ordinal, 'certified_survivor_count': len(proofs),
                              'true_unresolved_count': len(unresolved), 'cpu_seconds': round(time.process_time() - started, 6)}), flush=True)
    expected = {mask for mask, _, ext in classification['record'] if not ext}
    assert set(proofs) | set(unresolved) | set(unexamined) == expected
    assert not set(proofs) & set(unresolved) and not set(proofs) & set(unexamined) and not set(unresolved) & set(unexamined)
    methods = Counter(proof[0] for proof in proofs.values())
    return {'schema': 'compact-adjacent-weight-bound-v1',
            'scope': 'Arbitrary nonnegative real weights on seven-label templates with exactly two adjacent missing pairs',
            'class_file': class_path.name, 'class_sha256': hashlib.sha256(class_path.read_bytes()).hexdigest(),
            'class_count': classification['class_count'], 'extension_class_count': classification['extension_class_count'],
            'survivor_class_count': len(expected), 'certified_survivor_count': len(proofs),
            'proof_by_mask': proofs, 'method_count': dict(methods),
            'true_unresolved_mask': unresolved, 'unexamined_mask': unexamined,
            'all_classes_covered': not unresolved and not unexamined,
            'direction_pool_size': len(pool), 'screening_count': dict(count),
            'candidate_search': searches, 'strict_candidate': strict,
            'dependency_sha256': {name: hashlib.sha256((HERE / name).read_bytes()).hexdigest()
                                  for name in ('five-label-bound.py', 'six-label-sparse-review.py')},
            'cpu_seconds': round(time.process_time() - started, 6),
            'max_rss_bytes': resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--phase', choices=('classify', 'certify'), default='classify')
    parser.add_argument('--cpu-limit', type=float, default=20)
    parser.add_argument('--input', type=Path, default=HERE / 'seven-label-adjacent-class.json')
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    result = classify(args.cpu_limit) if args.phase == 'classify' else certify(args.input, args.cpu_limit)
    output = args.output or HERE / ('seven-label-adjacent-class.json' if args.phase == 'classify' else 'seven-label-adjacent-bound.json')
    with output.open('w') as stream:
        json.dump(result, stream, separators=(',', ':'))
        stream.write('\n')
    print(json.dumps({k: v for k, v in result.items() if k not in ('record', 'proof_by_mask', 'candidate_search')}, indent=2))


if __name__ == '__main__':
    main()
