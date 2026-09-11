#!/usr/bin/env python3
"""Symmetry-first seven-label classification with three missing pairs."""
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
FAMILY = {'triangle': {(0, 1), (0, 2), (1, 2)},
          'star': {(0, 1), (0, 2), (0, 3)},
          'path': {(0, 1), (1, 2), (2, 3)},
          'path_pair': {(0, 1), (0, 2), (3, 4)}}
EXPECTED = {'triangle': (144, 2208), 'star': (36, 7360), 'path': (12, 21888), 'path_pair': (8, 33792)}
TRIPLES = BASE.TRIPLES
TINDEX = BASE.TINDEX
ELIGIBLE_TEST = [(e, [(a, sum(1 << b for b in e if b != a)) for a in e]) for e in TRIPLES]
H_TABLE = [[sum(1 << BASE.INDEX[TRIPLES[5 * block + j]] for j in range(5) if word >> j & 1)
            for word in range(32)] for block in range(7)]


def encoded_h(mask):
    return sum(H_TABLE[block][(mask >> (5 * block)) & 31] for block in range(7))


def bit_tables(mapping):
    return [[sum(1 << mapping[6 * block + j] for j in range(6) if word >> j & 1)
             for word in range(64)] for block in range(3)]


def prepare(kind):
    missing = FAMILY[kind]
    pairs = [p for p in combinations(range(7), 2) if p not in missing]
    index = {p: i for i, p in enumerate(pairs)}
    group = [p for p in permutations(range(7))
             if {tuple(sorted((p[a], p[b]))) for a, b in missing} == missing]
    assert len(group) == EXPECTED[kind][0]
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
    seen = bytearray(1 << 18)
    records = []
    counts = Counter()
    histogram = Counter()
    orientation_orbits = Counter()
    minimal_covers.cache_clear()
    complete = True
    last_code = None
    literal_samples = 0
    for code in range(1 << 18):
        if seen[code]:
            continue
        if time.process_time() >= deadline:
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
    records.sort(key=lambda row: row[0])
    assert len({row[0] for row in records}) == len(records)
    if complete:
        assert all(seen)
        assert sum(size * number for size, number in orientation_orbits.items()) == 1 << 18
        assert sum(orientation_orbits.values()) == EXPECTED[kind][1]
    return {'schema': 'compact-seven-three-missing-class-v1', 'family': kind,
            'm': 7, 'missing_pair': sorted(missing), 'automorphism_count': len(group),
            'canonical_convention': 'Minimum signed orientation code under missing-graph automorphisms, then minimum H under the orientation stabilizer',
            'record_schema': ['mask', 'full_fixed_missing_graph_orbit_size', 'extension_or_null'],
            'record': records, 'class_count': len(records), **counts,
            'orientation_class_count': sum(orientation_orbits.values()),
            'orientation_class_total': EXPECTED[kind][1],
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


def certify(kind, budget, family_cap):
    started = time.process_time()
    family_deadline = min(budget['deadline'], started + family_cap)
    path = HERE / f'seven-label-three-missing-{kind}-class.json'
    classification = json.loads(path.read_text())
    assert classification['all_classes_examined']
    assert set(map(tuple, classification['missing_pair'])) == FAMILY[kind]
    BASE.copositive.cache_clear()
    BASE.ARITHMETIC['copositive_by_principal_systems'].cache_clear()
    BASE.ARITHMETIC['determinant'].cache_clear()
    pool = BASE.directions()
    proofs = {}
    unresolved = []
    unexamined = []
    searches = []
    strict = None
    count = Counter()
    search_started_total = budget['search_used']
    for ordinal, (mask, _, extension) in enumerate(classification['record']):
        if extension:
            continue
        proof_deadline = min(family_deadline, budget['deadline'] - budget['search_remaining'])
        if strict is not None or time.process_time() >= proof_deadline:
            unexamined.append(mask)
            continue
        pair = merge(mask, FAMILY[kind])
        if pair is not None:
            status, proof = 'certified', ['merge', *pair]
        else:
            status, proof = BASE.ray_search(mask, pool, proof_deadline, count)
        if status == 'certified':
            proofs[mask] = proof
        elif status == 'unexamined':
            unexamined.append(mask)
        elif status == 'strict_candidate':
            strict = BASE.direct_candidate(mask, proof)
            assert strict['margin_9K_minus_5Q3'] > 0
            unresolved.append(mask)
            print(json.dumps({'STRICT_VERIFIED_CANDIDATE': strict, 'family': kind}), flush=True)
        else:
            unresolved.append(mask)
            print(json.dumps({'GENUINELY_EXHAUSTED_POOL': mask, 'family': kind}), flush=True)
            if budget['search_remaining'] > 0:
                search_started = time.process_time()
                search = BASE.candidate_search(mask, min(family_deadline, budget['deadline'], search_started + budget['search_remaining']))
                spent = time.process_time() - search_started
                budget['search_used'] += spent
                budget['search_remaining'] = max(0, budget['search_remaining'] - spent)
                searches.append(search)
                if search.get('best', {}).get('margin_9K_minus_5Q3', 0) > 0:
                    strict = search['best']
                    print(json.dumps({'STRICT_VERIFIED_CANDIDATE': strict, 'family': kind}), flush=True)
        if ordinal % 10000 == 0:
            print(json.dumps({'family': kind, 'class_position': ordinal,
                              'certified_survivor_count': len(proofs), 'true_unresolved_count': len(unresolved),
                              'cpu_seconds': round(time.process_time() - started, 6)}), flush=True)
    expected = {mask for mask, _, ext in classification['record'] if not ext}
    assert set(proofs) | set(unresolved) | set(unexamined) == expected
    assert not set(proofs) & set(unresolved) and not set(proofs) & set(unexamined) and not set(unresolved) & set(unexamined)
    methods = Counter(proof[0] for proof in proofs.values())
    return {'schema': 'compact-seven-three-missing-bound-v1', 'family': kind,
            'scope': 'Arbitrary nonnegative real weights on the classified seven-label missing graph',
            'class_file': path.name, 'class_sha256': hashlib.sha256(path.read_bytes()).hexdigest(),
            'class_count': classification['class_count'], 'extension_class_count': classification['extension_class_count'],
            'survivor_class_count': len(expected), 'certified_survivor_count': len(proofs),
            'proof_by_mask': proofs, 'method_count': dict(methods),
            'true_unresolved_mask': unresolved, 'unexamined_mask': unexamined,
            'all_classes_covered': not unresolved and not unexamined,
            'direction_pool_size': len(pool), 'screening_count': dict(count),
            'candidate_search': searches, 'strict_candidate': strict,
            'family_cpu_cap_seconds': family_cap, 'candidate_search_cpu_seconds': round(budget['search_used'] - search_started_total, 6),
            'dependency_sha256': {name: hashlib.sha256((HERE / name).read_bytes()).hexdigest()
                                  for name in ('seven_label_adjacent.py', 'five-label-bound.py', 'six-label-sparse-review.py')},
            'source_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            'cpu_seconds': round(time.process_time() - started, 6),
            'max_rss_bytes': resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--phase', choices=('classify', 'certify'), default='classify')
    parser.add_argument('--cpu-limit', type=float)
    parser.add_argument('--family', nargs='+', choices=tuple(FAMILY), default=list(FAMILY))
    parser.add_argument('--run-id', default='campaign')
    parser.add_argument('--search-reserve', type=float, default=30)
    args = parser.parse_args()
    started = time.process_time()
    cpu_limit = args.cpu_limit if args.cpu_limit is not None else 15 if args.phase == 'classify' else 600
    deadline = started + cpu_limit
    if args.phase == 'certify':
        BASE.ARITHMETIC = runpy.run_path(str(HERE / 'six-label-sparse-review.py'))
        BASE.PSD = runpy.run_path(str(HERE / 'five-label-bound.py'))['psd']
        budget = {'deadline': deadline, 'search_remaining': args.search_reserve, 'search_used': 0.0}
        caps = dict(triangle=80, star=140, path=220, path_pair=220)
        campaign = {'scope': 'Bounded exact continuous certificate campaign', 'family': {},
                    'requested_family': args.family, 'cpu_limit_seconds': cpu_limit,
                    'initial_search_reserve_seconds': args.search_reserve}
        for kind in args.family:
            result = certify(kind, budget, caps[kind])
            output = HERE / f'seven-label-three-missing-{kind}-bound.json'
            with output.open('w') as stream:
                json.dump(result, stream, separators=(',', ':'))
                stream.write('\n')
            brief = {k: result[k] for k in ('class_count', 'extension_class_count', 'survivor_class_count',
                                          'certified_survivor_count', 'method_count', 'all_classes_covered',
                                          'candidate_search_cpu_seconds', 'cpu_seconds', 'max_rss_bytes')}
            brief['true_unresolved_count'] = len(result['true_unresolved_mask'])
            brief['unexamined_count'] = len(result['unexamined_mask'])
            campaign['family'][kind] = brief
            print(json.dumps({'FAMILY_CHECKPOINT': kind, **brief}), flush=True)
            if result['strict_candidate']:
                campaign['strict_candidate'] = result['strict_candidate']
                break
            del result
        campaign['cpu_seconds'] = round(time.process_time() - started, 6)
        campaign['search_used_seconds'] = budget['search_used']
        campaign['search_reserve_remaining_seconds'] = budget['search_remaining']
        campaign['max_rss_bytes'] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        (HERE / f'seven-label-three-missing-certify-{args.run_id}.json').write_text(json.dumps(campaign, indent=2) + '\n')
        print(json.dumps({k: v for k, v in campaign.items() if k != 'family'}), flush=True)
        return
    campaign = {'scope': 'Initial complete-classification feasibility campaign; no continuous bound claimed', 'family': {}}
    for kind in args.family:
        result = classify(kind, deadline)
        path = HERE / f'seven-label-three-missing-{kind}-class.json'
        with path.open('w') as stream:
            json.dump(result, stream, separators=(',', ':'))
            stream.write('\n')
        brief = {k: result[k] for k in ('class_count', 'maximal_H_labeled_count', 'extension_class_count',
                                      'survivor_class_count', 'orientation_class_count', 'orientation_class_total',
                                      'all_classes_examined', 'cpu_seconds', 'max_rss_bytes')}
        campaign['family'][kind] = brief
        print(json.dumps({'family': kind, **brief}), flush=True)
        if not result['all_classes_examined']:
            break
    campaign['cpu_seconds'] = round(time.process_time() - started, 6)
    campaign['max_rss_bytes'] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    campaign['all_families_complete'] = len(campaign['family']) == 4 and all(f['all_classes_examined'] for f in campaign['family'].values())
    (HERE / 'seven-label-three-missing-classify-campaign.json').write_text(json.dumps(campaign, indent=2) + '\n')
    print(json.dumps({k: v for k, v in campaign.items() if k != 'family'}), flush=True)


if __name__ == '__main__':
    main()
