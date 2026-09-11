#!/usr/bin/env python3
"""Two contiguous512-class timing windows per family, with explicit coverage."""
from collections import Counter
import json
from pathlib import Path
import resource
import runpy
import time

import seven_label_three_missing as C
HERE = Path(__file__).resolve().parent
P = runpy.run_path(str(HERE / 'seven-label-three-missing-probe.py'))
BASE = C.BASE


def main():
    started = time.process_time()
    deadline = started + 12
    reserve = 3.0
    BASE.ARITHMETIC = runpy.run_path(str(HERE / 'six-label-sparse-review.py'))
    BASE.PSD = runpy.run_path(str(HERE / 'five-label-bound.py'))['psd']
    pool = BASE.directions()
    result = {'scope': 'Two contiguous512-class windows per family; timing pilot only, not complete coverage', 'family': {}}
    for kind, missing in C.FAMILY.items():
        classification = json.loads((HERE / f'seven-label-three-missing-{kind}-class.json').read_text())
        remaining = [mask for mask, _, ext in classification['record'] if not ext and not P['merge'](mask, missing)]
        starts = [len(remaining) // 3, 2 * len(remaining) // 3]
        samples = [mask for start in starts for mask in remaining[start:start + 512]]
        family_started = time.process_time()
        rows = []
        searches = []
        counts = Counter()
        for mask in samples:
            status, proof = BASE.ray_search(mask, pool, deadline - reserve, counts)
            rows.append([mask, status, proof])
            counts[status] += 1
            if status == 'strict_candidate':
                result['strict_candidate'] = BASE.direct_candidate(mask, proof)
                assert result['strict_candidate']['margin_9K_minus_5Q3'] > 0
                print(json.dumps({'STRICT_CANDIDATE': result['strict_candidate']}), flush=True)
                break
            if status == 'pool_exhausted':
                print(json.dumps({'GENUINELY_EXHAUSTED_POOL': mask, 'family': kind}), flush=True)
                search_started = time.process_time()
                search = BASE.candidate_search(mask, min(deadline, search_started + reserve))
                reserve = max(0, reserve - (time.process_time() - search_started))
                searches.append(search)
                if search.get('best', {}).get('margin_9K_minus_5Q3', 0) > 0:
                    result['strict_candidate'] = search['best']
                    break
            if status == 'unexamined':
                break
        family = {'nonmerge_count': len(remaining), 'window_start_indices': starts,
                  'window_length': 512, 'sample_requested': len(samples), 'sample_examined': len(rows),
                  'sample': rows, 'candidate_search': searches, 'count': dict(counts),
                  'ray_cpu_seconds': round(time.process_time() - family_started, 6)}
        result['family'][kind] = family
        print(json.dumps({'family': kind, **{k: v for k, v in family.items() if k not in ('sample', 'candidate_search')}}), flush=True)
        BASE.copositive.cache_clear()
        BASE.ARITHMETIC['copositive_by_principal_systems'].cache_clear()
        BASE.ARITHMETIC['determinant'].cache_clear()
        if 'strict_candidate' in result or counts['unexamined']:
            break
    result['cpu_seconds'] = round(time.process_time() - started, 6)
    result['max_rss_bytes'] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    (HERE / 'seven-label-three-missing-window-probe.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({k: v for k, v in result.items() if k != 'family'}), flush=True)


if __name__ == '__main__':
    main()
