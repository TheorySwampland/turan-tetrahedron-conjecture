"""Exact marked-sink template classification and substitution-density bounds."""

from __future__ import annotations

import argparse
from collections import Counter
from functools import cache, lru_cache
import hashlib
from itertools import combinations, combinations_with_replacement, permutations, product
import json
from pathlib import Path
import resource
import runpy
import time

from template import validate

HERE = Path(__file__).resolve().parent
QUADRATIC = runpy.run_path(str(HERE / 'five-label-bound.py'))['quadratic_certificate']


def alphabet(m):
    return tuple(e for e in combinations_with_replacement(range(m), 3) if e[0] != e[2])


def edges_of(m, mask):
    return tuple(e for i, e in enumerate(alphabet(m)) if mask >> i & 1)


def classify(m, marked):
    started = time.process_time()
    positions = alphabet(m)
    index = {e: i for i, e in enumerate(positions)}
    triples = tuple(combinations(range(m), 3))
    tid = {e: i for i, e in enumerate(triples)}
    pairs = tuple(combinations(range(m), 2))
    forbidden = [sum(1 << tid[e] for e in combinations(q, 3)) for q in combinations(range(m), 4)]

    @cache
    def maximal_distinct(mask):
        violation = next((q for q in forbidden if mask & q == q), None)
        if violation is None:
            return (mask,)
        candidates = set()
        for j in range(len(triples)):
            if violation >> j & 1:
                candidates.update(maximal_distinct(mask ^ (1 << j)))
        maximal = []
        for candidate in sorted(candidates, key=lambda s: (-s.bit_count(), s)):
            if not any(candidate & other == candidate for other in maximal):
                maximal.append(candidate)
        return tuple(maximal)

    states = [(0,) if b < marked else (0, 2) if a < marked else (0, 1, 2) for a, b in pairs]
    masks = set()
    candidate_count = orientation_count = 0
    for choice in product(*states):
        orientation_count += 1
        outgoing = [set() for _ in range(m)]
        repeated = 0
        missing = []
        for (a, b), state in zip(pairs, choice):
            if state == 0:
                missing.append((a, b))
            else:
                source, target = (a, b) if state == 1 else (b, a)
                outgoing[source].add(target)
                repeated |= 1 << index[tuple(sorted((source, source, target)))]
        allowed = sum(1 << j for j, triple in enumerate(triples)
                      if not any(set(triple) - {a} <= outgoing[a] for a in triple))
        for distinct in maximal_distinct(allowed):
            candidate_count += 1
            if any(source >= marked and not any(
                    distinct >> tid[tuple(sorted((source, target, c)))] & 1 for c in outgoing[source])
                   for a, b in missing for source, target in ((a, b), (b, a))):
                continue
            masks.add(repeated | sum(1 << index[e] for j, e in enumerate(triples) if distinct >> j & 1))
    maps = []
    for left in permutations(range(marked)):
        for right in permutations(range(marked, m)):
            p = left + right
            maps.append([index[tuple(sorted(p[v] for v in edge))] for edge in positions])
    remaining = set(masks)
    representatives = []
    while remaining:
        canonical = min(remaining)
        selected = [i for i in range(len(positions)) if canonical >> i & 1]
        orbit = {sum(1 << mapping[i] for i in selected) for mapping in maps}
        assert orbit <= remaining
        remaining.difference_update(orbit)
        edges = [list(positions[i]) for i in selected]
        assert validate({'weights': [1] * m, 'edges': edges})['valid']
        for edge in positions:
            if list(edge) in edges:
                continue
            if len(set(edge)) == 2:
                source = edge[0] if edge[0] == edge[1] else edge[1]
                if source < marked:
                    continue
            assert not validate({'weights': [1] * m, 'edges': edges + [list(edge)]})['valid']
        representatives.append({'mask': canonical, 'orbit_size': len(orbit)})
    assert sum(item['orbit_size'] for item in representatives) == len(masks)
    return {'m': m, 'marked': marked, 'orientation_count': orientation_count,
            'maximal_distinct_candidates': candidate_count, 'labeled_count': len(masks),
            'class_count': len(representatives), 'representative': representatives,
            'cpu_seconds': time.process_time() - started}


def deficit_derivative(m, marked, edges, v):
    total = sum(v)
    value = 5 * total ** 3
    gradient = [15 * total ** 2] * m
    hessian = [[30 * total] * m for _ in range(m)]
    terms = [(e, 54 if len(set(e)) == 3 else 27) for e in edges]
    terms += [((i, i, i), 5) for i in range(marked)]
    for edge, coefficient in terms:
        value -= coefficient * v[edge[0]] * v[edge[1]] * v[edge[2]]
        for p in range(3):
            other = [q for q in range(3) if q != p]
            gradient[edge[p]] -= coefficient * v[edge[other[0]]] * v[edge[other[1]]]
            for q in other:
                r = 3 - p - q
                hessian[edge[p]][edge[q]] -= coefficient * v[edge[r]]
    return value, gradient, hessian


def convex_pair(m, marked, edges):
    # G=5S^3-D; along a transfer S is fixed, so G''=-D''.
    hessians = [deficit_derivative(m, marked, edges, tuple(int(i == k) for i in range(m)))[2]
                for k in range(m)]
    for i, j in combinations(range(m), 2):
        if all(h[i][i] + h[j][j] - 2 * h[i][j] <= 0 for h in hessians):
            return [i, j]


@lru_cache(maxsize=15000)
def quadratic(matrix):
    return QUADRATIC([list(row) for row in matrix]) is not None


def ray(m, marked, edges, v):
    d, g, h = deficit_derivative(m, marked, edges, v)
    if d < 0:
        return False
    for k in range(m):
        if not v[k]:
            continue
        rest = [i for i in range(m) if i != k]
        matrix = tuple(tuple(row) for row in [[2 * d] + [g[i] for i in rest]] +
                       [[g[i]] + [h[i][j] for j in rest] for i in rest])
        if not quadratic(matrix):
            return False
    return True


def certify(classification, deadline):
    m, marked = classification['m'], classification['marked']
    directions = [(1,) * m] + [tuple(int(i in subset) for i in range(m))
                    for size in range(1, m) for subset in combinations(range(m), size)]
    directions += sorted((v for v in product(range(3), repeat=m) if 1 in v and 2 in v),
                         key=lambda v: (sum(x > 0 for x in v), sum(v), v))
    certificates, unresolved, unexamined = {}, [], []
    for item in classification['representative']:
        mask = item['mask']
        if time.process_time() >= deadline:
            unexamined.append(mask)
            continue
        edges = edges_of(m, mask)
        pair = convex_pair(m, marked, edges)
        certificate = {'method': 'convex_transfer', 'pair': pair} if pair is not None else None
        for v in directions if certificate is None else ():
            if ray(m, marked, edges, v):
                certificate = {'method': 'ray', 'direction': v}
                break
            if time.process_time() >= deadline:
                break
        if certificate is not None:
            certificates[str(mask)] = certificate
        elif time.process_time() >= deadline:
            unexamined.append(mask)
        else:
            unresolved.append(mask)
    return {'m': m, 'marked': marked, 'certificate_by_mask': certificates,
            'unresolved_mask': unresolved, 'unexamined_mask': unexamined,
            'method_count': dict(Counter(c['method'] for c in certificates.values())),
            'all_classes_covered': not unresolved and not unexamined}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--phase', choices=('classify', 'certify'), required=True)
    parser.add_argument('--max-m', type=int, choices=range(1, 6), default=5)
    parser.add_argument('--cpu-limit', type=float, default=60)
    parser.add_argument('--output-directory', type=Path, default=HERE)
    args = parser.parse_args()
    started = time.process_time()
    args.output_directory.mkdir(parents=True, exist_ok=True)
    source_hash = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    if args.phase == 'classify':
        result = {'scope': 'All maximal templates with m<=5 and a nonempty designated sink set',
                  'source_sha256': source_hash, 'family': {}}
        for m in range(1, args.max_m + 1):
            for marked in range(1, m + 1):
                assert time.process_time() - started < args.cpu_limit
                data = classify(m, marked)
                result['family'][f'{m}:{marked}'] = data
                print(json.dumps({k: v for k, v in data.items() if k != 'representative'}), flush=True)
        name = 'sink-template-class.json'
    else:
        source = args.output_directory / 'sink-template-class.json'
        classes = json.loads(source.read_text())
        result = {'scope': 'Augmented sink substitution bound; incomplete families are not exclusions',
                  'source_sha256': source_hash, 'classification_sha256': hashlib.sha256(source.read_bytes()).hexdigest(),
                  'family': {}}
        for key, classification in classes['family'].items():
            data = certify(classification, started + args.cpu_limit)
            result['family'][key] = data
            quadratic.cache_clear()
            print(json.dumps({k: v for k, v in data.items() if k != 'certificate_by_mask'}), flush=True)
        result['all_classes_covered'] = all(d['all_classes_covered'] for d in result['family'].values())
        name = 'sink-template-bound.json'
    result['cpu_seconds'] = time.process_time() - started
    result['peak_rss_bytes'] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    (args.output_directory / name).write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({'output': name, 'cpu_seconds': result['cpu_seconds'], 'peak_rss_bytes': result['peak_rss_bytes']}))


if __name__ == '__main__':
    main()
