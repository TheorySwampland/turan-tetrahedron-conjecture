"""Bounded exact augmented-density certificates for six-label marked bases."""

from collections import Counter
from functools import lru_cache
import hashlib
from itertools import combinations, product
import json
from pathlib import Path
import resource
import runpy
import time
import argparse

HERE = Path(__file__).resolve().parent
SINK = runpy.run_path(str(HERE / 'sink-template.py'))
OLD = runpy.run_path(str(HERE / 'five-label-bound.py'))
REVIEW = runpy.run_path(str(HERE / 'six-label-sparse-review.py'))
M = 6


@lru_cache(maxsize=12000)
def copositive(matrix):
    if any(matrix[i][i] < 0 for i in range(len(matrix))):
        return False
    if all(x >= 0 for row in matrix for x in row):
        return True
    negative = [[x if i == j or x < 0 else 0 for j, x in enumerate(row)]
                for i, row in enumerate(matrix)]
    if OLD['psd'](negative) or OLD['psd'](matrix):
        return True
    try:
        REVIEW['copositive_by_principal_systems'](matrix)
    except AssertionError as error:
        if error.args and isinstance(error.args[0], tuple) and error.args[0][0] == 'negative principal face':
            return False
        raise
    return True


def derivative(marked, arcs, triples, v):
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
    for i in range(marked):
        d -= 5 * v[i] ** 3
        g[i] -= 15 * v[i] ** 2
        h[i][i] -= 30 * v[i]
    return d, g, h


def split(edges):
    return ([(e[0], e[2]) if e[0] == e[1] else (e[1], e[0])
             for e in edges if len(set(e)) == 2],
            [e for e in edges if len(set(e)) == 3])


def convex_pair(marked, arcs, triples):
    hessians = [derivative(marked, arcs, triples, tuple(int(i == k) for i in range(M)))[2]
                for k in range(M)]
    return next(([i, j] for i, j in combinations(range(M), 2)
                 if all(h[i][i] + h[j][j] - 2 * h[i][j] <= 0 for h in hessians)), None)


def directions():
    vectors = [(1,) * M] + [tuple(int(i in s) for i in range(M))
                            for size in (3, 5, 2, 4, 1) for s in combinations(range(M), size)]
    vectors += sorted((v for v in product(range(3), repeat=M) if 1 in v and 2 in v),
                      key=lambda v: (sum(x > 0 for x in v), sum(v), v))
    return [(v, sum(v), sum(1 << i for i in range(M) if v[i]),
             sum(1 << i for i in range(M) if v[i] == 2)) for v in vectors]


def certify(family, deadline):
    marked = family['marked']
    pool = directions()
    certificates, unresolved, unexamined = {}, [], []
    count = Counter()
    for item in family['representative']:
        mask = item['mask']
        if time.process_time() >= deadline:
            unexamined.append(mask)
            continue
        edges = SINK['edges_of'](M, mask)
        arcs, triples = split(edges)
        outgoing = [sum(1 << b for a, b in arcs if a == i) for i in range(M)]
        pair = convex_pair(marked, arcs, triples)
        certificate = {'method': 'convex_transfer', 'pair': pair} if pair is not None else None
        for v, total, support, doubled in pool if certificate is None else ():
            if time.process_time() >= deadline:
                break
            count['direction_considered'] += 1
            # H_ii=30S-54*out_i(v)-30*1_{i marked}*v_i.
            # Each i occurs in a remainder unless v is supported solely at i.
            positions = range(M) if support.bit_count() > 1 else [i for i in range(M) if not support >> i & 1]
            if any(9 * ((outgoing[i] & support).bit_count() + (outgoing[i] & doubled).bit_count())
                   + 5 * (v[i] if i < marked else 0) > 5 * total for i in positions):
                count['direction_diagonal_rejected'] += 1
                continue
            d, g, h = derivative(marked, arcs, triples, v)
            if d < 0:
                continue
            success = True
            for k in range(M):
                if not v[k]:
                    continue
                rest = [i for i in range(M) if i != k]
                matrix = tuple(tuple(row) for row in [[2 * d] + [g[i] for i in rest]] +
                               [[g[i]] + [h[i][j] for j in rest] for i in rest])
                if not copositive(matrix):
                    success = False
                    break
            if success:
                certificate = {'method': 'ray', 'direction': v}
                break
        if certificate is not None:
            certificates[str(mask)] = certificate
        elif time.process_time() >= deadline:
            unexamined.append(mask)
        else:
            unresolved.append(mask)
    return {'m': M, 'marked': marked, 'certificate_by_mask': certificates,
            'unresolved_mask': unresolved, 'unexamined_mask': unexamined,
            'method_count': dict(Counter(c['method'] for c in certificates.values())),
            'counter': dict(count), 'all_classes_covered': not unresolved and not unexamined}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--cpu-limit', type=float, default=85)
    args = parser.parse_args()
    started = time.process_time()
    path = HERE / 'sink-six-class.json'
    classes = json.loads(path.read_text())
    result = {'scope': 'Augmented sink bound for all six-label marked bases; incomplete coverage is not exclusion',
              'classification_sha256': hashlib.sha256(path.read_bytes()).hexdigest(),
              'dependency_sha256': {name: hashlib.sha256((HERE / name).read_bytes()).hexdigest()
                                    for name in ('sink-six-bound.py', 'sink-template.py',
                                                 'five-label-bound.py', 'six-label-sparse-review.py')},
              'family': {}}
    calibration = 0
    for family in classes['family'].values():
        for item in family['representative'][::max(1, family['class_count'] // 20)]:
            edges = SINK['edges_of'](M, item['mask'])
            arcs, triples = split(edges)
            for v in ((1,) * M, (0, 1, 2, 0, 2, 1)):
                assert derivative(family['marked'], arcs, triples, v) == SINK['deficit_derivative'](M, family['marked'], edges, v)
                calibration += 1
            assert convex_pair(family['marked'], arcs, triples) == SINK['convex_pair'](M, family['marked'], edges)
    result['direct_derivative_calibration_count'] = calibration
    for key, family in classes['family'].items():
        data = certify(family, started + args.cpu_limit)
        result['family'][key] = data
        copositive.cache_clear()
        REVIEW['determinant'].cache_clear()
        REVIEW['copositive_by_principal_systems'].cache_clear()
        print(json.dumps({k: (len(v) if k in ('unresolved_mask', 'unexamined_mask') else v)
                          for k, v in data.items() if k != 'certificate_by_mask'}), flush=True)
        (HERE / 'sink-six-bound.json').write_text(json.dumps(result, separators=(',', ':')) + '\n')
    result['all_classes_covered'] = all(d['all_classes_covered'] for d in result['family'].values())
    result['cpu_seconds'] = time.process_time() - started
    result['peak_rss_bytes'] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    (HERE / 'sink-six-bound.json').write_text(json.dumps(result, separators=(',', ':')) + '\n')
    print(json.dumps({k: v for k, v in result.items() if k not in ('family', 'dependency_sha256')}), flush=True)


if __name__ == '__main__':
    main()
