"""Symmetry-first enumeration of six-label templates with designated sinks."""

from __future__ import annotations

import argparse
from functools import lru_cache
import hashlib
from itertools import combinations, permutations, product
import json
from math import factorial
from pathlib import Path
import resource
import runpy
import time

from template import validate
from six_label_three_missing import minimal_covers as old_covers

HERE = Path(__file__).resolve().parent
SINK = runpy.run_path(str(HERE / 'sink-template.py'))
minimal_covers = lru_cache(maxsize=4096)(old_covers.__wrapped__)


def transport(mask, mapping):
    result = 0
    while mask:
        bit = mask & -mask
        result |= mapping[bit.bit_length() - 1]
        mask ^= bit
    return result


def classify(m, marked, deadline):
    started = time.process_time()
    alphabet = SINK['alphabet'](m)
    index = {e: i for i, e in enumerate(alphabet)}
    triples = tuple(combinations(range(m), 3))
    tid = {e: i for i, e in enumerate(triples)}
    pairs = tuple(combinations(range(m), 2))
    forbidden = tuple(sum(1 << tid[e] for e in combinations(q, 3))
                      for q in combinations(range(m), 4))
    arcbit = {(a, b): 1 << index[tuple(sorted((a, a, b)))]
              for a in range(m) for b in range(m) if a != b}

    def mapping(p):
        return tuple(1 << index[tuple(sorted(p[v] for v in e))] for e in alphabet)

    group = [mapping(left + right) for left in permutations(range(marked))
             for right in permutations(range(marked, m))]
    tail_group = [mapping(tuple(range(marked)) + right)
                  for right in permutations(range(marked, m))]
    tail_pairs = tuple(combinations(range(marked, m), 2))
    tails = {sum(arcbit[(a, b) if state == 1 else (b, a)]
                 for (a, b), state in zip(tail_pairs, states) if state)
             for states in product(range(3), repeat=len(tail_pairs))}
    cross_bits = [arcbit[a, b] for a in range(marked, m) for b in range(marked)]
    crosses = {sum(bit for j, bit in enumerate(cross_bits) if code >> j & 1)
               for code in range(1 << len(cross_bits))}
    representatives = {}
    orientation_count = orientation_classes = tail_classes = pruned_classes = 0
    weighted_candidates = labeled_count = generated_candidates = 0
    while tails:
        if time.process_time() >= deadline:
            raise TimeoutError('Incomplete family: classification CPU cap reached')
        tail = min(tails)
        tail_orbit = {transport(tail, p) for p in tail_group}
        assert tail_orbit <= tails
        tails.difference_update(tail_orbit)
        tail_classes += 1
        cross_group = [p for p in group if transport(tail, p) == tail]
        remaining_cross = set(crosses)
        while remaining_cross:
            if time.process_time() >= deadline:
                raise TimeoutError('Incomplete family: classification CPU cap reached')
            cross = min(remaining_cross)
            cross_orbit = {transport(cross, p) for p in cross_group}
            assert cross_orbit <= remaining_cross
            remaining_cross.difference_update(cross_orbit)
            directed = tail | cross
            stabilizer = [p for p in cross_group if transport(cross, p) == cross]
            orbit_size = len(group) // len(stabilizer)
            assert orbit_size * len(stabilizer) == len(group)
            orientation_count += orbit_size
            orientation_classes += 1
            outgoing = [set() for _ in range(m)]
            for (a, b), bit in arcbit.items():
                if directed & bit:
                    outgoing[a].add(b)
            # Any unmarked zero-outdegree vertex has a missing marked neighbor.
            # Adding its first outgoing arc creates neither a fan nor an opposite arc.
            if any(not outgoing[a] for a in range(marked, m)):
                pruned_classes += 1
                continue
            allowed = sum(1 << j for j, e in enumerate(triples)
                          if not any(set(e) - {a} <= outgoing[a] for a in e))
            clauses = tuple(q for q in forbidden if q & allowed == q)
            blockers = []
            for a, b in pairs:
                if b in outgoing[a] or a in outgoing[b]:
                    continue
                for source, target in ((a, b), (b, a)):
                    if source >= marked:
                        blockers.append(sum(1 << tid[tuple(sorted((source, target, c)))]
                                            for c in outgoing[source]))
            kept_templates = set()
            for cover in minimal_covers(clauses):
                generated_candidates += 1
                weighted_candidates += orbit_size
                assert cover & allowed == cover
                kept = allowed ^ cover
                if not all(kept & b for b in blockers):
                    continue
                assert all(kept & q != q for q in forbidden)
                complete = directed | sum(1 << index[e] for j, e in enumerate(triples)
                                          if kept >> j & 1)
                kept_templates.add(complete)
            labeled_count += orbit_size * len(kept_templates)
            while kept_templates:
                template = min(kept_templates)
                orbit = {transport(template, p) for p in stabilizer}
                assert orbit <= kept_templates
                kept_templates.difference_update(orbit)
                canonical = min(transport(template, p) for p in group)
                assert canonical not in representatives
                edges = [list(e) for i, e in enumerate(alphabet) if canonical >> i & 1]
                assert validate({'weights': [1] * m, 'edges': edges})['valid']
                representatives[canonical] = orbit_size * len(orbit)
    expected_orientations = 2 ** (marked * (m - marked)) * 3 ** len(tail_pairs)
    assert orientation_count == expected_orientations
    assert sum(representatives.values()) == labeled_count
    assert len(group) == factorial(marked) * factorial(m - marked)
    return {'m': m, 'marked': marked, 'orientation_count': orientation_count,
            'orientation_class_count': orientation_classes, 'tail_class_count': tail_classes,
            'pruned_zero_out_orientation_classes': pruned_classes,
            'generated_maximal_H_candidates': generated_candidates,
            'weighted_maximal_H_candidates_after_orientation_pruning': weighted_candidates,
            'labeled_count': labeled_count, 'class_count': len(representatives),
            'representative': [{'mask': mask, 'orbit_size': representatives[mask]}
                               for mask in sorted(representatives)],
            'canonical_convention': 'minimum alphabet mask under S_marked x S_unmarked',
            'maximality_scope': 'all distinct edges and arcs sourced outside the marked set',
            'all_representatives_literal_checked': True,
            'cpu_seconds': time.process_time() - started}


def hashes():
    return {name: hashlib.sha256((HERE / name).read_bytes()).hexdigest() for name in
            ('sink-six.py', 'sink-template.py', 'six_label_three_missing.py',
             'five-label-bound.py', 'template.py')}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--phase', choices=('classify', 'certify', 'calibrate'), required=True)
    parser.add_argument('--cpu-limit', type=float, default=120)
    args = parser.parse_args()
    started = time.process_time()
    deadline = started + args.cpu_limit
    if args.phase == 'calibrate':
        frozen = json.loads((HERE / 'sink-template-class.json').read_text())
        checked = 0
        for m in range(1, 6):
            for k in range(1, m + 1):
                actual = classify(m, k, deadline)
                expected = frozen['family'][f'{m}:{k}']
                assert actual['representative'] == expected['representative']
                assert actual['labeled_count'] == expected['labeled_count']
                checked += 1
        print(json.dumps({'calibration': 'PASS', 'family_count': checked,
                          'cpu_seconds': time.process_time() - started,
                          'peak_rss_bytes': resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}))
        return
    result = {'scope': 'Six-label templates with a nonempty designated sink set',
              'dependency_sha256': hashes(), 'family': {}}
    if args.phase == 'classify':
        name = 'sink-six-class.json'
        for k in range(6, 0, -1):
            data = classify(6, k, deadline)
            result['family'][f'6:{k}'] = data
            print(json.dumps({key: value for key, value in data.items() if key != 'representative'}), flush=True)
            (HERE / name).write_text(json.dumps(result, separators=(',', ':')) + '\n')
    else:
        name = 'sink-six-bound.json'
        path = HERE / 'sink-six-class.json'
        classes = json.loads(path.read_text())
        result['classification_sha256'] = hashlib.sha256(path.read_bytes()).hexdigest()
        for key, classification in classes['family'].items():
            data = SINK['certify'](classification, deadline)
            result['family'][key] = data
            SINK['quadratic'].cache_clear()
            print(json.dumps({k: v for k, v in data.items() if k != 'certificate_by_mask'}), flush=True)
            (HERE / name).write_text(json.dumps(result, separators=(',', ':')) + '\n')
        result['all_classes_covered'] = all(d['all_classes_covered'] for d in result['family'].values())
    result['cpu_seconds'] = time.process_time() - started
    result['peak_rss_bytes'] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    (HERE / name).write_text(json.dumps(result, separators=(',', ':')) + '\n')
    print(json.dumps({'output': name, 'cpu_seconds': result['cpu_seconds'],
                      'peak_rss_bytes': result['peak_rss_bytes']}), flush=True)


if __name__ == '__main__':
    main()
