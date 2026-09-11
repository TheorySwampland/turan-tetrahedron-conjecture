#!/usr/bin/env python3
"""Symmetry-first seven-label classification with four missing pairs."""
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
import seven_label_three_missing as PRIOR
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
EXPECTED = {}
TRIPLES = BASE.TRIPLES
TINDEX = BASE.TINDEX
ELIGIBLE_TEST = [(e, [(a, sum(1 << b for b in e if b != a)) for a in e]) for e in TRIPLES]
H_TABLE = [[sum(1 << BASE.INDEX[TRIPLES[5 * block + j]] for j in range(5) if word >> j & 1)
            for word in range(32)] for block in range(7)]


def encoded_h(mask):
    return sum(H_TABLE[block][(mask >> (5 * block)) & 31] for block in range(7))


def bit_tables(mapping):
    return [[sum(1 << mapping[6 * block + j] for j in range(min(6, len(mapping)-6*block)) if word >> j & 1)
             for word in range(64)] for block in range(3)]


def prepare(kind):
    missing = FAMILY[kind]
    pairs = [p for p in combinations(range(7), 2) if p not in missing]
    index = {p: i for i, p in enumerate(pairs)}
    group = [p for p in permutations(range(7))
             if {tuple(sorted((p[a], p[b]))) for a, b in missing} == missing]
    actions = []
    for p in group:
        mapping = [index[tuple(sorted((p[a], p[b])))] for a, b in pairs]
        flip = sum(1 << mapping[i] for i, (a, b) in enumerate(pairs) if p[a] > p[b])
        actions.append((flip, bit_tables(mapping)))
    forward = sum(1 << BASE.RINDEX[a, b] for a, b in pairs)
    r_tables = [[sum((1 << BASE.RINDEX[a, b]) | (1 << BASE.RINDEX[b, a])
                     for j, (a, b) in enumerate(pairs[6 * block:6 * block + 6]) if word >> j & 1)
                 for word in range(64)] for block in range(3)]
    return pairs, group, actions, forward, r_tables


def classify(kind, deadline):
    started = time.process_time()
    missing = FAMILY[kind]
    pairs, group, actions, forward, r_tables = prepare(kind)
    seen = bytearray(1 << 17)
    records = []
    counts = Counter()
    histogram = Counter()
    orientation_orbits = Counter()
    minimal_covers.cache_clear()
    complete = True
    last_code = None
    literal_samples = 0
    for code in range(1 << 17):
        if seen[code]:
            continue
        if time.process_time() >= deadline or resource.getrusage(resource.RUSAGE_SELF).ru_maxrss >= 280_000_000:
            complete = False
            break
        parts = (code & 63, (code >> 6) & 63, code >> 12)
        images = [flip ^ tables[0][parts[0]] ^ tables[1][parts[1]] ^ tables[2][parts[2]] for flip, tables in actions]
        orbit = set(images)
        assert min(orbit) == code and not any(seen[image] for image in orbit)
        for image in orbit:
            seen[image] = 1
        stabilizer = [j for j, image in enumerate(images) if image == code]
        assert len(orbit) * len(stabilizer) == len(group)
        orientation_orbits[len(orbit)] += 1
        arcs = [(b, a) if code >> j & 1 else (a, b) for j, (a, b) in enumerate(pairs)]
        outgoing = [sum(1 << b for a, b in arcs if a == i) for i in range(7)]
        eligible = sum(1 << j for j, (_, tests) in enumerate(ELIGIBLE_TEST)
                       if not any(outgoing[a] & need == need for a, need in tests))
        clauses = tuple(faces for _, faces in BASE.QUADS if faces & eligible == faces)
        histogram[len(clauses)] += len(orbit)
        repeated = forward ^ r_tables[0][parts[0]] ^ r_tables[1][parts[1]] ^ r_tables[2][parts[2]]
        blockers = [(a, b, sum(1 << TINDEX[tuple(sorted((a, b, c)))]
                              for c in range(7) if outgoing[a] >> c & 1))
                    for i, j in sorted(missing) for a, b in ((i, j), (j, i))]
        h_maps = [[TINDEX[tuple(sorted(group[s][a] for a in e))] for e in TRIPLES] for s in stabilizer] if len(stabilizer) > 1 else None
        for cover in minimal_covers(clauses):
            kept = eligible ^ cover
            h_orbit_size = 1
            if h_maps:
                selected = [j for j in range(35) if kept >> j & 1]
                h_orbit = {sum(1 << mapping[j] for j in selected) for mapping in h_maps}
                if min(h_orbit) != kept:
                    continue
                h_orbit_size = len(h_orbit)
            full_orbit_size = len(group) * h_orbit_size // len(stabilizer)
            mask = repeated | encoded_h(kept)
            proof = next((['extend', a, b] for a, b, blocked in blockers if not kept & blocked), None)
            if literal_samples < 64:
                assert BASE.literal(mask)
                assert all(not BASE.literal(mask | 1 << BASE.INDEX[e]) for e in TRIPLES if not mask >> BASE.INDEX[e] & 1)
                exact = next((['extend', a, b] for a, b, _ in blockers if BASE.literal(mask | 1 << BASE.RINDEX[a, b])), None)
                assert proof == exact
                literal_samples += 1
            records.append([mask, full_orbit_size, proof])
            counts['maximal_H_labeled_count'] += full_orbit_size
            counts['extension_class_count' if proof else 'survivor_class_count'] += 1
        last_code = code
        if minimal_covers.cache_info().currsize > 10000:
            minimal_covers.cache_clear()
    records.sort(key=lambda row: row[0])
    assert len({row[0] for row in records}) == len(records)
    if complete:
        assert all(seen)
        assert sum(size * number for size, number in orientation_orbits.items()) == 1 << 17
        assert sum(orientation_orbits.values()) == EXPECTED[kind][1]
    return {'schema': 'compact-seven-four-missing-class-v1', 'family': kind,
            'm': 7, 'missing_pair': sorted(missing), 'automorphism_count': len(group),
            'canonical_convention': 'Minimum signed orientation code under missing-graph automorphisms, then minimum H under the orientation stabilizer',
            'record_schema': ['mask', 'full_fixed_missing_graph_orbit_size', 'extension_or_null'],
            'record': records, 'class_count': len(records), **counts,
            'orientation_class_count': sum(orientation_orbits.values()),
            'orientation_class_total': EXPECTED[kind][1],
            'labeled_orientation_examined': sum(size * number for size, number in orientation_orbits.items()),
            'unexamined_orientation_count': (1 << 17) - sum(size * number for size, number in orientation_orbits.items()),
            'orientation_orbit_size_histogram': dict(orientation_orbits),
            'labeled_conflict_count_histogram': dict(sorted(histogram.items())),
            'all_classes_examined': complete, 'last_completed_orientation_code': last_code,
            'direct_literal_sample_count': literal_samples,
            'primary_legality_basis': 'Outgoing-fan eligibility, complete generic minimal K4-face covers, and missing-arc blocker criterion; literal sample is corroboration only',
            'record_sha256': hashlib.sha256(json.dumps(records, separators=(',', ':')).encode()).hexdigest(),
            'cpu_seconds': round(time.process_time() - started, 6),
            'max_rss_bytes': resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}


def merge(mask, missing):
    for a, b in sorted(missing):
        if all(((mask >> BASE.RINDEX[a, k]) & 1) + ((mask >> BASE.RINDEX[b, k]) & 1)
               >= 2 * ((mask >> BASE.INDEX[tuple(sorted((a, b, k)))]) & 1)
               for k in range(7) if k not in (a, b)):
            return [a, b]


def shape_catalog():
    """Partition all 5,985 labeled four-edge graphs; Burnside the orientations."""
    started = time.process_time()
    all_pairs = list(combinations(range(7), 2))
    edge_index = {e: i for i, e in enumerate(all_pairs)}
    graphs = {sum(1 << i for i in s) for s in combinations(range(21), 4)}
    initial = len(graphs)
    named = {sum(1 << edge_index[e] for e in missing): name for name, missing in FAMILY.items()}
    catalog = {}
    while graphs:
        representative = min(graphs)
        edges = [e for j, e in enumerate(all_pairs) if representative >> j & 1]
        orbit = {sum(1 << edge_index[tuple(sorted((p[a], p[b])))] for a, b in edges)
                 for p in permutations(range(7))}
        assert orbit <= graphs
        graphs.difference_update(orbit)
        matches = [(mask, name) for mask, name in named.items() if mask in orbit]
        assert len(matches) == 1
        _, name = matches[0]
        pairs, group, _, _, _ = prepare(name)
        index = {e: j for j, e in enumerate(pairs)}
        fixed_histogram = Counter()
        for p in group:
            mapping = [index[tuple(sorted((p[a], p[b])))] for a, b in pairs]
            flips = [int(p[a] > p[b]) for a, b in pairs]
            unseen = set(range(17))
            cycles = 0
            consistent = True
            while unseen:
                start = next(iter(unseen))
                j = start
                parity = 0
                while j in unseen:
                    unseen.remove(j)
                    parity ^= flips[j]
                    j = mapping[j]
                assert j == start
                cycles += 1
                consistent &= not parity
            fixed_histogram[(1 << cycles) if consistent else 0] += 1
        fixed_sum = sum(k * n for k, n in fixed_histogram.items())
        assert fixed_sum % len(group) == 0
        EXPECTED[name] = (len(group), fixed_sum // len(group))
        assert len(group) * len(orbit) == 5040
        catalog[name] = {'missing_pair': sorted(FAMILY[name]), 'missing_graph_orbit_size': len(orbit),
                         'automorphism_count': len(group), 'orientation_class_count': EXPECTED[name][1],
                         'signed_action_fixed_count_histogram': dict(sorted(fixed_histogram.items()))}
    assert set(catalog) == set(FAMILY) and sum(v['missing_graph_orbit_size'] for v in catalog.values()) == initial == 5985
    return {'all_graphs_classified': True, 'labeled_four_edge_graph_count': initial,
            'missing_graph_class_count': len(catalog), 'family': catalog,
            'cpu_seconds': round(time.process_time() - started, 6)}


def pilot(kind, classification, deadline, reserve):
    started = time.process_time()
    remaining = []
    merge_proofs = {}
    scan_complete = True
    scanned = 0
    for mask, _, extension in classification['record']:
        if time.process_time() >= deadline - reserve:
            scan_complete = False
            break
        scanned += 1
        if extension:
            continue
        pair = merge(mask, FAMILY[kind])
        if pair:
            merge_proofs[str(mask)] = pair
        else:
            remaining.append(mask)
    sample_count = min(64, len(remaining))
    sample = [remaining[len(remaining) * i // sample_count] for i in range(sample_count)]
    rows, searches = [], []
    counts = Counter()
    pool = BASE.directions()
    ray_started = time.process_time()
    strict = None
    for mask in sample:
        status, proof = BASE.ray_search(mask, pool, deadline - reserve, counts)
        rows.append([mask, status, proof])
        counts[status] += 1
        if proof and proof[0] == 'ray':
            counts['remainder_count'] += sum(bool(a) for a in proof[1:])
            counts['direction_with_two'] += int(2 in proof[1:])
        if status == 'strict_candidate':
            strict = BASE.direct_candidate(mask, proof)
            assert strict['margin_9K_minus_5Q3'] > 0
        elif status == 'pool_exhausted':
            print(json.dumps({'GENUINELY_EXHAUSTED_POOL': mask, 'family': kind}), flush=True)
            search = BASE.candidate_search(mask, deadline)
            searches.append(search)
            if search.get('best', {}).get('margin_9K_minus_5Q3', 0) > 0:
                strict = search['best']
        if strict or status in ('unexamined', 'pool_exhausted'):
            break
    elapsed_ray = time.process_time() - ray_started
    for name in ('copositive_by_principal_systems', 'determinant'):
        BASE.ARITHMETIC[name].cache_clear()
    BASE.copositive.cache_clear()
    return {'class_scan_complete': scan_complete, 'class_count_scanned': scanned,
            'merge_count': len(merge_proofs), 'nonmerge_count': len(remaining),
            'merge_proof_by_mask': merge_proofs, 'sample_requested': sample_count,
            'sample': rows, 'count': dict(counts), 'candidate_search': searches,
            'strict_candidate': strict, 'ray_cpu_seconds': round(elapsed_ray, 6),
            'linear_full_ray_cpu_estimate': round(elapsed_ray * len(remaining) / len(rows), 3) if rows else None,
            'cpu_seconds': round(time.process_time() - started, 6)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--cpu-limit', type=float, default=35)
    parser.add_argument('--classify-limit', type=float, default=25)
    parser.add_argument('--search-reserve', type=float, default=2)
    args = parser.parse_args()
    started = time.process_time()
    deadline = started + args.cpu_limit
    catalog = shape_catalog()
    campaign = {'schema': 'seven-four-missing-feasibility-v1', 'scope': 'Classification and small exact pilots only; no whole-family weighted theorem',
                'source_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                'dependency_sha256': {name: hashlib.sha256((HERE/name).read_bytes()).hexdigest() for name in
                                      ('seven_label_adjacent.py', 'seven_label_three_missing.py', 'six_label_three_missing.py', 'six-label-sparse-review.py', 'five-label-bound.py')},
                'catalog': catalog, 'classification': {}, 'pilot': {},
                'cpu_limit_seconds': args.cpu_limit, 'classification_cpu_limit_seconds': args.classify_limit,
                'candidate_search_reserve_seconds': args.search_reserve}
    print(json.dumps({'CATALOG': catalog}), flush=True)
    classification_deadline = min(deadline - args.search_reserve, started + args.classify_limit)
    for kind in FAMILY:
        result = classify(kind, classification_deadline)
        path = HERE / f'seven-label-four-missing-{kind}-class.json'
        with path.open('w') as stream:
            json.dump(result, stream, separators=(',', ':'))
            stream.write('\n')
        brief = {key: value for key, value in result.items() if key != 'record'}
        brief['file_bytes'] = path.stat().st_size
        brief['file_sha256'] = hashlib.sha256(path.read_bytes()).hexdigest()
        campaign['classification'][kind] = brief
        print(json.dumps({'CLASS_CHECKPOINT': kind, **{k: brief[k] for k in
                         ('class_count', 'maximal_H_labeled_count', 'extension_class_count', 'survivor_class_count', 'all_classes_examined', 'cpu_seconds', 'max_rss_bytes', 'file_bytes')}}), flush=True)
        completed = result['all_classes_examined']
        del result
        if not completed:
            break
    campaign['classification_complete'] = len(campaign['classification']) == len(FAMILY) and all(x['all_classes_examined'] for x in campaign['classification'].values())
    campaign['classification_phase_cpu_seconds'] = round(time.process_time() - started, 6)
    print(json.dumps({'CLASSIFICATION_DONE': campaign['classification_complete'], 'cpu_seconds': campaign['classification_phase_cpu_seconds']}), flush=True)
    minimal_covers.cache_clear()
    BASE.ARITHMETIC = runpy.run_path(str(HERE / 'six-label-sparse-review.py'))
    BASE.PSD = runpy.run_path(str(HERE / 'five-label-bound.py'))['psd']
    for kind, brief in campaign['classification'].items():
        if not brief['all_classes_examined'] or time.process_time() >= deadline - args.search_reserve:
            break
        classification = json.loads((HERE / f'seven-label-four-missing-{kind}-class.json').read_text())
        result = pilot(kind, classification, deadline, args.search_reserve)
        campaign['pilot'][kind] = result
        print(json.dumps({'PILOT_CHECKPOINT': kind, **{k: result[k] for k in ('merge_count', 'nonmerge_count', 'count', 'linear_full_ray_cpu_estimate', 'cpu_seconds')}}), flush=True)
        del classification
        if result['strict_candidate'] or result['candidate_search']:
            break
    campaign['cpu_seconds'] = round(time.process_time() - started, 6)
    campaign['max_rss_bytes'] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    output = HERE / 'seven-label-four-missing-feasibility.json'
    output.write_text(json.dumps(campaign, separators=(',', ':')) + '\n')
    print(json.dumps({'FINAL': {k: campaign[k] for k in ('classification_complete', 'cpu_seconds', 'max_rss_bytes')}}), flush=True)


if __name__ == '__main__':
    main()
