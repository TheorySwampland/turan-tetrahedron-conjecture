#!/usr/bin/env python3
"""Bounded pilot using necessary Hessian diagonal screening before exact rays."""
from collections import Counter
from itertools import combinations, product
import json
from pathlib import Path
import resource
import runpy
import time

P = runpy.run_path(str(Path(__file__).with_name('seven-label-adjacent-probe.py')))
C = P['C']


def derivative(arcs, triples, v):
    total = sum(v)
    d = 5 * total ** 3
    g = [15 * total ** 2] * 7
    h = [[30 * total] * 7 for _ in range(7)]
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


def directions():
    vectors = [(1,) * 7] + [tuple(int(i in s) for i in range(7)) for size in (3, 5, 2, 4, 6, 1)
                           for s in combinations(range(7), size)]
    vectors += sorted((v for v in product(range(3), repeat=7) if 1 in v and 2 in v),
                      key=lambda v: (sum(a > 0 for a in v), sum(v), v))
    return [(v, sum(v), sum(1 << i for i in range(7) if v[i]),
             sum(1 << i for i in range(7) if v[i] == 2)) for v in vectors]


def main():
    started = time.process_time()
    deadline = started + 12
    classification = json.loads((C.HERE / 'seven-label-adjacent-class.json').read_text())
    remaining = [mask for mask, _, ext in classification['record'] if not ext and not P['merge'](mask)]
    sample = [remaining[len(remaining) * i // 256] for i in range(256)]
    pool = directions()
    rows = []
    counts = Counter()
    for mask in sample:
        arcs = [(a, b) for a, b in C.RINDEX if mask >> C.RINDEX[a, b] & 1]
        triples = [e for e in C.TRIPLES if mask >> C.INDEX[e] & 1]
        outgoing = [sum(1 << b for a, b in arcs if a == i) for i in range(7)]
        found = None
        finished = True
        for v, total, support, doubled in pool:
            if time.process_time() >= deadline:
                finished = False
                break
            counts['direction_considered'] += 1
            positions = range(7) if support.bit_count() > 1 else [i for i in range(7) if not support >> i & 1]
            if any(9 * ((outgoing[i] & support).bit_count() + (outgoing[i] & doubled).bit_count()) > 5 * total for i in positions):
                counts['direction_diagonal_rejected'] += 1
                continue
            counts['direction_derivative_computed'] += 1
            d, g, h = derivative(arcs, triples, v)
            if len(rows) < 2:
                assert (d, g, h) == P['derivative'](mask, v)
            success = True
            for k in range(7):
                if not v[k]:
                    continue
                rest = [i for i in range(7) if i != k]
                matrix = tuple(tuple(row) for row in [[2*d] + [g[i] for i in rest]] +
                               [[g[i]] + [h[i][j] for j in rest] for i in rest])
                if not P['copositive'](matrix):
                    success = False
                    break
            if success:
                found = v
                break
        rows.append({'mask': mask, 'direction': found,
                     'status': 'certified' if found else 'pool_exhausted' if finished else 'unexamined'})
        counts[rows[-1]['status']] += 1
        if found and 2 in found:
            counts['nonuniform_ray'] += 1
        if not found:
            print(json.dumps(rows[-1]), flush=True)
        if not finished:
            break
    result = {'scope': 'Evenly spaced 256-class optimized ray timing pilot, not complete family coverage',
              'sample_requested': len(sample), 'sample_examined': len(rows), 'sample': rows,
              'direction_pool_size': len(pool), 'count': dict(counts),
              'cpu_seconds': round(time.process_time() - started, 6),
              'max_rss_bytes': resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}
    (C.HERE / 'seven-label-adjacent-fast-probe.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({k: v for k, v in result.items() if k != 'sample'}, indent=2), flush=True)


if __name__ == '__main__':
    main()
