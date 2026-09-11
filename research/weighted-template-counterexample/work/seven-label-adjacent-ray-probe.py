#!/usr/bin/env python3
"""Bounded direction-pool pilot; incomplete samples remain explicitly unexamined."""
from itertools import combinations, product
import json
from pathlib import Path
import resource
import runpy
import time

P = runpy.run_path(str(Path(__file__).with_name('seven-label-adjacent-probe.py')))
C = P['C']


def main():
    started = time.process_time()
    deadline = started + 12
    classification = json.loads((C.HERE / 'seven-label-adjacent-class.json').read_text())
    remaining = [mask for mask, _, ext in classification['record'] if not ext and not P['merge'](mask)]
    sample = [remaining[len(remaining) * i // 16] for i in range(16)]
    binary = [(1,) * 7] + [tuple(int(i in s) for i in range(7)) for size in (3, 5, 2, 4, 6, 1)
                          for s in combinations(range(7), size)]
    ternary = sorted((v for v in product(range(3), repeat=7) if 1 in v and 2 in v),
                     key=lambda v: (sum(a > 0 for a in v), sum(v), v))
    rows = []
    for mask in sample:
        found = None
        directions_tried = 0
        finished = True
        for v in binary + ternary:
            if time.process_time() >= deadline:
                finished = False
                break
            directions_tried += 1
            d, g, h = P['derivative'](mask, v)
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
        rows.append({'mask': mask, 'direction': found, 'directions_tried': directions_tried,
                     'status': 'certified' if found else 'pool_exhausted' if finished else 'unexamined'})
        print(json.dumps(rows[-1]), flush=True)
        if not finished:
            break
    result = {'scope': 'Evenly spaced 16-class direction-pool timing pilot; no complete class bound',
              'sample_requested': len(sample), 'sample_examined': len(rows), 'sample': rows,
              'direction_pool_size': len(binary) + len(ternary),
              'cpu_seconds': round(time.process_time() - started, 6),
              'max_rss_bytes': resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}
    (C.HERE / 'seven-label-adjacent-ray-probe.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({k: v for k, v in result.items() if k != 'sample'}), flush=True)


if __name__ == '__main__':
    main()
