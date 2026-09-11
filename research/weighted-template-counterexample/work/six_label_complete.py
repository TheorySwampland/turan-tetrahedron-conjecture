#!/usr/bin/env python3
"""Compact complete six-label classification of fully edge-maximal survivors."""
import argparse
from collections import Counter
from itertools import combinations, permutations
import hashlib
import json
from pathlib import Path
import resource
import time

import six_label_five_missing as PRIOR

HERE = Path(__file__).resolve().parent
PAIRS, PAIR_INDEX = PRIOR.PAIRS, PRIOR.PAIR_INDEX
ALPHABET, INDEX, TRIPLES = PRIOR.ALPHABET, PRIOR.INDEX, PRIOR.TRIPLES


def catalog():
    families = []
    for count in range(6, 10):
        remaining = {sum(1 << i for i in selected) for selected in combinations(range(15), count)}
        labeled_count = len(remaining)
        found = []
        while remaining:
            mask = min(remaining)
            missing = [p for i, p in enumerate(PAIRS) if mask >> i & 1]
            orbit = {sum(1 << PAIR_INDEX[tuple(sorted((p[a], p[b])))] for a, b in missing)
                     for p in permutations(range(6))}
            assert orbit <= remaining
            remaining.difference_update(orbit)
            found.append({'graph_mask': mask, 'missing_pair_count': count,
                          'missing_pair': missing, 'labeled_graph_count': len(orbit),
                          'automorphism_count': 720 // len(orbit)})
        assert sum(row['labeled_graph_count'] for row in found) == labeled_count
        families.extend(found)
    assert Counter(f['missing_pair_count'] for f in families) == {6: 21, 7: 24, 8: 24, 9: 21}
    return {'m': 6, 'missing_pair_count_range': [6, 9], 'family': families}


def classify(family, deadline):
    started = time.process_time()
    missing = set(map(tuple, family['missing_pair']))
    pairs = [p for p in PAIRS if p not in missing]
    missing_vertices = {a for p in missing for a in p}
    masks = set()
    counts = Counter()
    PRIOR.minimal_covers.cache_clear()
    for code in range(1 << len(pairs)):
        assert time.process_time() < deadline, 'Classification CPU limit reached'
        arcs = {(b, a) if code >> j & 1 else (a, b) for j, (a, b) in enumerate(pairs)}
        sources = {a for a, _ in arcs}
        if missing_vertices - sources:
            counts['orientation_pruned_zero_outdegree'] += 1
            continue
        counts['orientation_enumerated'] += 1
        eligible = sum(1 << j for j, e in enumerate(TRIPLES)
                       if not any(all((a, b) in arcs for b in e if b != a) for a in e))
        clauses = tuple(q for q in PRIOR.FORBIDDEN if q & eligible == q)
        repeated = sum(1 << PRIOR.RINDEX[a, b] for a, b in arcs)
        blocked = [sum(1 << PRIOR.TINDEX[tuple(sorted((a, b, c)))]
                       for c in range(6) if c not in (a, b) and (a, c) in arcs)
                   for i, j in missing for a, b in ((i, j), (j, i))]
        assert all(blocked)
        for cover in PRIOR.minimal_covers(clauses):
            counts['maximal_H_examined_after_orientation_prune'] += 1
            kept = eligible ^ cover
            if not all(kept & q for q in blocked):
                counts['maximal_H_rejected_by_arc_extension'] += 1
                continue
            mask = repeated | sum(1 << INDEX[e] for j, e in enumerate(TRIPLES) if kept >> j & 1)
            assert mask not in masks
            masks.add(mask)
    automorphisms = [p for p in permutations(range(6))
                     if {tuple(sorted((p[a], p[b]))) for a, b in missing} == missing]
    assert len(automorphisms) == family['automorphism_count']
    maps = [[INDEX[tuple(sorted(p[a] for a in e))] for e in ALPHABET] for p in automorphisms]
    remaining = set(masks)
    records = []
    for mask in sorted(masks):
        if mask not in remaining:
            continue
        assert time.process_time() < deadline, 'Classification CPU limit reached'
        selected = [i for i in range(50) if mask >> i & 1]
        orbit = {sum(1 << mapping[i] for i in selected) for mapping in maps}
        assert min(orbit) == mask and orbit <= remaining
        remaining.difference_update(orbit)
        assert PRIOR.literal(mask)
        assert all(not PRIOR.literal(mask | 1 << i) for i in range(50) if not mask >> i & 1)
        records.append([mask, len(orbit)])
    assert not remaining
    assert sum(row[1] for row in records) == len(masks)
    assert counts['orientation_enumerated'] + counts['orientation_pruned_zero_outdegree'] == 1 << len(pairs)
    assert counts['maximal_H_examined_after_orientation_prune'] - counts['maximal_H_rejected_by_arc_extension'] == len(masks)
    return {**family, 'schema': 'compact-fully-maximal-class-v1',
            'record_schema': ['mask', 'fixed_graph_orbit_size'], 'record': records,
            'orientation_total': 1 << len(pairs), 'screening_count': dict(counts),
            'screening_scope': 'No H enumeration or H count for zero-outdegree-pruned orientations',
            'fully_maximal_labeled_count': len(masks), 'fully_maximal_class_count': len(records),
            'sorted_labeled_mask_sha256': hashlib.sha256((''.join(str(mask) + '\n' for mask in sorted(masks))).encode()).hexdigest(),
            'cpu_seconds': round(time.process_time() - started, 6)}


def certify(classification, deadline):
    compatible = {'graph_mask': classification['graph_mask'],
                  'arc_maximal_survivor_count': classification['fully_maximal_class_count'],
                  'record': [[mask, size, None] for mask, size in classification['record']]}
    result = PRIOR.certify(compatible, deadline)
    result['scope'] = 'All fully edge-maximal classes in this fixed missing graph'
    return result


def coverage(directory):
    files = [directory / 'six-label-complete-catalog.json']
    counts = Counter()
    report = {'schema': 'compact-six-label-coverage-v1', 'family': [], 'all_classes_covered': True}
    for r in range(6, 10):
        cp = directory / f'six-label-complete-r{r}-class.json'
        bp = directory / f'six-label-complete-r{r}-bound.json'
        files.extend([cp, bp])
        classes = json.loads(cp.read_text())
        bounds = json.loads(bp.read_text())
        assert set(classes) == set(bounds)
        for key, data in classes.items():
            bound = bounds[key]
            expected = {row[0] for row in data['record']}
            proved = set(map(int, bound['proof_by_mask']))
            unresolved, unexamined = map(set, (bound['true_unresolved_mask'], bound['unexamined_mask']))
            assert len(expected) == len(data['record'])
            assert not proved & unresolved and not proved & unexamined and not unresolved & unexamined
            assert proved | unresolved | unexamined == expected
            assert bound['all_classes_covered'] == (not unresolved and not unexamined)
            methods = Counter(p[0] for p in bound['proof_by_mask'].values())
            counts.update(methods)
            counts['fully_maximal_labeled'] += data['fully_maximal_labeled_count']
            counts['fully_maximal_class'] += len(expected)
            counts['true_unresolved'] += len(unresolved)
            counts['unexamined'] += len(unexamined)
            report['family'].append({'graph_mask': int(key), 'missing_pair_count': r,
                                     'class_count': len(expected), 'method_count': dict(methods),
                                     'true_unresolved_mask': sorted(unresolved), 'unexamined_mask': sorted(unexamined)})
            report['all_classes_covered'] &= not unresolved and not unexamined
    report['count'] = dict(counts)
    report['input_sha256'] = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in files}
    report['dependency_sha256'] = {Path(module.__file__).name: hashlib.sha256(Path(module.__file__).read_bytes()).hexdigest()
                                   for module in (PRIOR, PRIOR.BASE)}
    PRIOR.write(directory / 'six-label-complete-coverage.json', report)
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--phase', choices=('all', 'classify', 'certify', 'coverage'), default='all')
    parser.add_argument('--cpu-limit', type=float, default=150)
    parser.add_argument('--output-directory', type=Path, default=HERE)
    args = parser.parse_args()
    directory = args.output_directory.resolve()
    directory.mkdir(parents=True, exist_ok=True)
    started = time.process_time()
    deadline = started + args.cpu_limit
    if args.phase == 'coverage':
        print(json.dumps(coverage(directory)['count']), flush=True)
        return
    campaign = {'phase': args.phase, 'cpu_limit_seconds': args.cpu_limit, 'family': {}}
    if args.phase in ('all', 'classify'):
        graphs = catalog()
        PRIOR.write(directory / 'six-label-complete-catalog.json', graphs)
        for r in range(6, 10):
            layer = {}
            for family in graphs['family']:
                if family['missing_pair_count'] != r:
                    continue
                data = classify(family, deadline - 10)
                layer[family['graph_mask']] = data
            PRIOR.write(directory / f'six-label-complete-r{r}-class.json', layer)
            print(json.dumps({'phase': 'classify', 'missing_pair_count': r,
                              'graph_count': len(layer),
                              'fully_maximal_labeled_count': sum(x['fully_maximal_labeled_count'] for x in layer.values()),
                              'fully_maximal_class_count': sum(x['fully_maximal_class_count'] for x in layer.values()),
                              'cpu_seconds_so_far': round(time.process_time() - started, 6)}), flush=True)
    if args.phase in ('all', 'certify'):
        for r in range(6, 10):
            classes = json.loads((directory / f'six-label-complete-r{r}-class.json').read_text())
            layer = {}
            for key, classification in classes.items():
                result = certify(classification, deadline - 10)
                layer[key] = result
                campaign['family'][key] = {k: result[k] for k in ('survivor_class_count', 'certified_survivor_count', 'method_count', 'all_classes_covered', 'cpu_seconds')}
                if result['true_unresolved_mask']:
                    print(json.dumps({'TRUE_RAY_FAILURE': result['true_unresolved_mask'], 'graph_mask': key}), flush=True)
                    search = PRIOR.candidate_search(classification, result, deadline)
                    PRIOR.write(directory / f'six-label-complete-g{key}-search.json', search)
                print(json.dumps({'phase': 'certify', 'missing_pair_count': r, 'graph_mask': key,
                                  **campaign['family'][key]}), flush=True)
            PRIOR.write(directory / f'six-label-complete-r{r}-bound.json', layer)
        campaign['coverage'] = coverage(directory)['count']
    campaign['cpu_seconds'] = round(time.process_time() - started, 6)
    campaign['max_rss_bytes'] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    PRIOR.write(directory / f'six-label-complete-{args.phase}-campaign.json', campaign)
    print(json.dumps({k: v for k, v in campaign.items() if k != 'family'}), flush=True)


if __name__ == '__main__':
    main()
