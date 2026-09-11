#!/usr/bin/env python3
"""Bounded feasibility sample, with exact candidate search on exhausted rays."""
from collections import Counter
import json
from pathlib import Path
import resource
import runpy
import time

import seven_label_three_missing as C
BASE = C.BASE
HERE = Path(__file__).resolve().parent


def merge(mask, missing):
    for a, b in sorted(missing):
        if all(((mask >> BASE.RINDEX[a, k]) & 1) + ((mask >> BASE.RINDEX[b, k]) & 1)
               >= 2 * ((mask >> BASE.INDEX[tuple(sorted((a, b, k)))]) & 1)
               for k in range(7) if k not in (a, b)):
            return [a, b]


def main():
    started = time.process_time()
    deadline = started + 16
    reserve = 10.0
    BASE.ARITHMETIC = runpy.run_path(str(HERE / 'six-label-sparse-review.py'))
    BASE.PSD = runpy.run_path(str(HERE / 'five-label-bound.py'))['psd']
    pool = BASE.directions()
    result = {'scope': 'Complete merge counts and evenly spaced128-class ray sample per family; no full continuous theorem', 'family': {}}
    for kind, missing in C.FAMILY.items():
        family_started = time.process_time()
        classification = json.loads((HERE / f'seven-label-three-missing-{kind}-class.json').read_text())
        assert classification['all_classes_examined']
        remaining = []
        merges = 0
        for mask, _, extension in classification['record']:
            if extension:
                continue
            if merge(mask, missing):
                merges += 1
            else:
                remaining.append(mask)
        samples = [remaining[len(remaining) * i // 128] for i in range(128)]
        rows = []
        searches = []
        counts = Counter()
        ray_started = time.process_time()
        for mask in samples:
            status, proof = BASE.ray_search(mask, pool, deadline - reserve, counts)
            rows.append({'mask': mask, 'status': status, 'proof': proof})
            counts[status] += 1
            if proof and proof[0] == 'ray' and 2 in proof[1:]:
                counts['non_zero_one_ray'] += 1
            if status == 'strict_candidate':
                candidate = BASE.direct_candidate(mask, proof)
                assert candidate['margin_9K_minus_5Q3'] > 0
                result['strict_candidate'] = candidate
                print(json.dumps({'STRICT_CANDIDATE': candidate}), flush=True)
                break
            if status == 'pool_exhausted':
                print(json.dumps({'GENUINELY_EXHAUSTED_POOL': mask, 'family': kind}), flush=True)
                if reserve > 0:
                    search_started = time.process_time()
                    search = BASE.candidate_search(mask, min(deadline, search_started + reserve))
                    reserve = max(0, reserve - (time.process_time() - search_started))
                    searches.append(search)
                    if search.get('best', {}).get('margin_9K_minus_5Q3', 0) > 0:
                        result['strict_candidate'] = search['best']
                        print(json.dumps({'STRICT_CANDIDATE': search['best']}), flush=True)
                        break
            if status == 'unexamined':
                break
        family = {'survivor_count': classification['survivor_class_count'], 'merge_count': merges,
                  'nonmerge_count': len(remaining), 'sample_requested': len(samples),
                  'sample_examined': len(rows), 'sample': rows, 'count': dict(counts),
                  'candidate_search': searches, 'ray_cpu_seconds': round(time.process_time() - ray_started, 6),
                  'cpu_seconds': round(time.process_time() - family_started, 6)}
        result['family'][kind] = family
        print(json.dumps({'family': kind, **{k: v for k, v in family.items() if k not in ('sample', 'candidate_search')}}), flush=True)
        BASE.copositive.cache_clear()
        BASE.ARITHMETIC['copositive_by_principal_systems'].cache_clear()
        BASE.ARITHMETIC['determinant'].cache_clear()
        if 'strict_candidate' in result or counts['unexamined']:
            break
    result['cpu_seconds'] = round(time.process_time() - started, 6)
    result['max_rss_bytes'] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    (HERE / 'seven-label-three-missing-probe.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({k: v for k, v in result.items() if k != 'family'}), flush=True)


if __name__ == '__main__':
    main()
