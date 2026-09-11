#!/usr/bin/env python3
"""Streaming bounded pilot for completed seven-label four-missing families."""
import argparse
from collections import Counter
from itertools import combinations, permutations
import hashlib
import json
from pathlib import Path
import resource
import runpy
import time

import seven_label_adjacent as BASE
from six_label_three_missing import minimal_covers

HERE = Path(__file__).resolve().parent
FAMILY = {
    'star4': {(0,1),(0,2),(0,3),(0,4)},
    'fork': {(0,1),(0,2),(0,3),(3,4)},
    'path5': {(0,1),(1,2),(2,3),(3,4)},
    'cycle4': {(0,1),(1,2),(2,3),(0,3)},
    'paw': {(0,1),(0,2),(1,2),(0,3)},
    'triangle_pair': {(0,1),(0,2),(1,2),(3,4)},
    'star_pair': {(0,1),(0,2),(0,3),(4,5)},
    'path_pair': {(0,1),(1,2),(2,3),(4,5)},
    'two_paths': {(0,1),(0,2),(3,4),(3,5)},
    'path_two_pairs': {(0,1),(0,2),(3,4),(5,6)},
}
def merge(mask, missing):
    for a, b in sorted(missing):
        if all(((mask >> BASE.RINDEX[a, k]) & 1) + ((mask >> BASE.RINDEX[b, k]) & 1)
               >= 2 * ((mask >> BASE.INDEX[tuple(sorted((a, b, k)))]) & 1)
               for k in range(7) if k not in (a, b)):
            return [a, b]


def streamed_record_hash(records):
    digest = hashlib.sha256(b'[')
    for i, row in enumerate(records):
        if i:
            digest.update(b',')
        digest.update(json.dumps(row, separators=(',', ':')).encode())
    digest.update(b']')
    return digest.hexdigest()


def file_hash(path):
    digest = hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(65536), b''):
            digest.update(block)
    return digest.hexdigest()


def class_metadata(path):
    with path.open('rb') as stream:
        stream.seek(max(0, path.stat().st_size - 8192))
        tail = stream.read().decode()
    return json.loads('{"class_count":' + tail.rsplit('],"class_count":', 1)[1])


def class_records(path):
    """Read a single-line compact JSON record array with bounded working memory."""
    decoder = json.JSONDecoder()
    with path.open() as stream:
        buffer = stream.read(65536)
        position = buffer.index('"record":[') + len('"record":[')
        while True:
            while position < len(buffer) and buffer[position] in ' ,\n\r\t':
                position += 1
            if position < len(buffer) and buffer[position] == ']':
                return
            try:
                row, position = decoder.raw_decode(buffer, position)
            except json.JSONDecodeError:
                buffer = buffer[position:] + stream.read(65536)
                position = 0
                if not buffer:
                    raise ValueError('Truncated class record')
                continue
            yield row


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--cpu-limit', type=float, default=9)
    parser.add_argument('--search-reserve', type=float, default=2)
    args = parser.parse_args()
    started = time.process_time()
    deadline = started + args.cpu_limit
    BASE.ARITHMETIC = runpy.run_path(str(HERE / 'six-label-sparse-review.py'))
    BASE.PSD = runpy.run_path(str(HERE / 'five-label-bound.py'))['psd']
    campaign = {'schema': 'seven-four-missing-pilot-v1',
                'scope': 'Streaming reconciliation, complete merge scans, and small ray samples of two completed families only; no four-missing theorem',
                'source_sha256': file_hash(Path(__file__)), 'cpu_limit_seconds': args.cpu_limit,
                'search_reserve_seconds': args.search_reserve, 'family': {}}
    for kind in ('star4', 'fork'):
        family_started = time.process_time()
        path = HERE / f'seven-label-four-missing-{kind}-class.json'
        metadata = class_metadata(path)
        assert metadata['all_classes_examined']
        record_count = extension_count = labeled = merge_count = nonmerge_count = 0
        digest = hashlib.sha256(b'[')
        sample = []
        # Deterministic evenly spaced survivor ordinals; merging is then tested.
        targets = {metadata['survivor_class_count'] * i // 128 for i in range(128)}
        survivor_ordinal = 0
        scan_complete = True
        for row in class_records(path):
            if time.process_time() >= deadline - args.search_reserve:
                scan_complete = False
                break
            if record_count:
                digest.update(b',')
            digest.update(json.dumps(row, separators=(',', ':')).encode())
            record_count += 1
            mask, orbit, extension = row
            labeled += orbit
            if extension:
                extension_count += 1
                continue
            pair = merge(mask, FAMILY[kind])
            if pair:
                merge_count += 1
            else:
                nonmerge_count += 1
            if survivor_ordinal in targets:
                sample.append([mask, pair])
            survivor_ordinal += 1
        digest.update(b']')
        if scan_complete:
            assert record_count == metadata['class_count']
            assert extension_count == metadata['extension_class_count']
            assert labeled == metadata['maximal_H_labeled_count']
            assert digest.hexdigest() == metadata['record_sha256']
            assert merge_count + nonmerge_count == metadata['survivor_class_count']
        scan_cpu = time.process_time() - family_started
        rows, searches = [], []
        counts = Counter()
        strict = None
        ray_started = time.process_time()
        pool = BASE.directions()
        for mask, pair in sample:
            if pair:
                rows.append([mask, 'certified', ['merge', *pair]])
                counts['merge'] += 1
                continue
            status, proof = BASE.ray_search(mask, pool, deadline - args.search_reserve, counts)
            rows.append([mask, status, proof])
            counts[status] += 1
            if proof and proof[0] == 'ray':
                counts['remainder_count'] += sum(bool(x) for x in proof[1:])
                counts['direction_with_two'] += int(2 in proof[1:])
            if status == 'strict_candidate':
                strict = BASE.direct_candidate(mask, proof)
                assert strict['margin_9K_minus_5Q3'] > 0
            elif status == 'pool_exhausted':
                print(json.dumps({'GENUINELY_EXHAUSTED_POOL': mask, 'family': kind}), flush=True)
                searches.append(BASE.candidate_search(mask, deadline))
                if searches[-1].get('best', {}).get('margin_9K_minus_5Q3', 0) > 0:
                    strict = searches[-1]['best']
            if strict or status in ('unexamined', 'pool_exhausted'):
                break
        ray_cpu = time.process_time() - ray_started
        family = {'class_metadata': metadata, 'class_sha256': file_hash(path), 'class_file_bytes': path.stat().st_size,
                  'record_scan_complete': scan_complete, 'record_scanned': record_count,
                  'extension_count': extension_count, 'merge_count': merge_count, 'nonmerge_count': nonmerge_count,
                  'sample_selection': '128 evenly spaced survivor ordinals; merges retained as sampled proofs',
                  'sample': rows, 'sample_requested': len(sample), 'count': dict(counts),
                  'candidate_search': searches, 'strict_candidate': strict,
                  'linear_full_ray_cpu_estimate': round(ray_cpu * nonmerge_count / counts['certified'], 3) if counts['certified'] else None,
                  'scan_cpu_seconds': round(scan_cpu, 6), 'ray_cpu_seconds': round(ray_cpu, 6),
                  'cpu_seconds': round(time.process_time() - family_started, 6)}
        campaign['family'][kind] = family
        print(json.dumps({'FAMILY_PILOT': kind, **{k: family[k] for k in ('record_scan_complete', 'record_scanned', 'merge_count', 'nonmerge_count', 'count', 'linear_full_ray_cpu_estimate', 'cpu_seconds')}}), flush=True)
        BASE.copositive.cache_clear()
        BASE.ARITHMETIC['copositive_by_principal_systems'].cache_clear()
        BASE.ARITHMETIC['determinant'].cache_clear()
        if not scan_complete or strict or searches or counts['unexamined']:
            break
    campaign['cpu_seconds'] = round(time.process_time() - started, 6)
    campaign['max_rss_bytes'] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    (HERE / 'seven-label-four-missing-pilot.json').write_text(json.dumps(campaign, separators=(',', ':')) + '\n')
    print(json.dumps({'FINAL': {k: campaign[k] for k in ('cpu_seconds', 'max_rss_bytes')}}), flush=True)


if __name__ == '__main__':
    main()
