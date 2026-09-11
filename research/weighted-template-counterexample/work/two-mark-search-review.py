#!/usr/bin/env python3
"""Independent calibration and retained-certificate audit; never reruns search."""
import argparse
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations, product
import json
from pathlib import Path
import resource
import sys
import time

from template import inspect

HERE = Path(__file__).resolve().parent
SPEC = spec_from_file_location('two_mark_search_reviewed_primary', HERE / 'two-mark-search.py')
PRIMARY = module_from_spec(SPEC)
SPEC.loader.exec_module(PRIMARY)


def arcs_from_rows(rows):
    n = len(rows)
    assert all(type(row) is int and 0 <= row < 1 << n and not row >> i & 1 for i, row in enumerate(rows))
    assert all(((rows[a] >> b) & 1) + ((rows[b] >> a) & 1) == 1 for a, b in combinations(range(n), 2))
    return {(i, j) for i, row in enumerate(rows) for j in range(n) if row >> j & 1}


def direct(weights, arcs):
    scores = [sum(weights[j] for j in range(len(weights)) if (i, j) in arcs) for i in range(len(weights))]
    energy = sum(weights[i] ** 3 + 3 * weights[i] * scores[i] ** 2 for i in range(len(weights)))
    return scores, energy


def hinge(weights, arcs, mark, target):
    assert (mark, target) in arcs
    scores, energy = direct(weights, arcs)
    p, s, z = scores[mark] - weights[target], weights[mark], weights[target]
    return 9 * energy - 4 * sum(weights) ** 3 - 27 * z * (p * p - max(p - s, 0) ** 2)


def choose_pair(weights, arcs):
    scores, energy = direct(weights, arcs)
    candidates = [(hinge(weights, arcs, m, c), m, c) for m, c in arcs
                  if 0 < scores[m] - weights[c] < weights[m]]
    return min(candidates) if candidates else None


def independent_split(weights, arcs, mark, target):
    scores, energy = direct(weights, arcs)
    p, s, z = scores[mark] - weights[target], weights[mark], weights[target]
    x = min(p, s)
    old_label = [mark, mark, target] + [j for j in range(len(weights)) if j not in (mark, target)]
    split_weight = [x, s - x, z] + [weights[j] for j in old_label[3:]]
    new_arcs = set()
    for a, b in combinations(range(len(split_weight)), 2):
        if (a, b) in ((0, 1), (0, 2)):
            continue
        new_arcs.add((a, b) if (old_label[a], old_label[b]) in arcs else (b, a))
    edges = {tuple(sorted((a, a, b))) for a, b in new_arcs}
    for triple in combinations(range(len(split_weight)), 3):
        if not any(all((a, b) in new_arcs for b in triple if b != a) for a in triple):
            edges.add(triple)
    template = {'weights': split_weight, 'edges': [list(e) for e in sorted(edges)]}
    checked = inspect(template)
    assert checked['valid']
    expected_gain = 3 * z * (p * p - max(p - s, 0) ** 2)
    assert checked['K'] == sum(weights) ** 3 - energy + expected_gain
    assert checked['margin_9K_minus_5Q3'] == -hinge(weights, arcs, mark, target)
    assert {(a, b) for a, b in combinations(range(len(split_weight)), 2)
            if (a, b) not in new_arcs and (b, a) not in new_arcs} == {(0, 1), (0, 2)}
    types = {sum(int((core, j) in new_arcs) << (2 - core) for core in range(3))
             for j in range(3, len(split_weight)) if split_weight[j] > 0}
    assert types <= {0, 1, 6, 7}
    return template, new_arcs, checked, sorted(types)


def rows_from_code(n, code):
    rows = [0] * n
    for bit, (a, b) in enumerate(combinations(range(n), 2)):
        source, target = (a, b) if code >> bit & 1 else (b, a)
        rows[source] |= 1 << target
    return rows


def check_line(weights, rows, mark, target, a, b, count):
    arcs = arcs_from_rows(rows)
    scores, energy = direct(weights, arcs)
    poly, lo, hi = PRIMARY.coefficient(weights, rows, scores, energy, mark, target, a, b)
    feasible = []
    values = {}
    for shift in range(1 - weights[a], weights[b]):
        changed = weights.copy()
        changed[a] += shift
        changed[b] -= shift
        new_scores, _ = direct(changed, arcs)
        p = new_scores[mark] - changed[target]
        if 0 < p < changed[mark]:
            feasible.append(shift)
            value = hinge(changed, arcs, mark, target)
            assert value == sum(coefficient * shift ** degree for degree, coefficient in enumerate(poly))
            values[shift] = value
            count['independent_coordinate_point'] += 1
    assert feasible == list(range(lo, hi + 1))
    selected = PRIMARY.integer_minimum(poly, lo, hi)
    assert values[selected] == min(values.values())
    count['independent_coordinate_line'] += 1


def calibration(count, deadline):
    settings = [(3, list(range(8)), [2, 3, 5]),
                (4, list(range(64)), [1, 2, 4, 7]),
                (5, [0, 1, 137, 341, 511, 682, 911, 1023], [1, 3, 4, 6, 9]),
                (6, [0, 1, 2731, 16383, 32767], [1, 2, 3, 5, 8, 13])]
    for n, codes, weights in settings:
        for code in codes:
            assert time.process_time() < deadline
            rows = rows_from_code(n, code)
            arcs = arcs_from_rows(rows)
            scores, energy = direct(weights, arcs)
            assert PRIMARY.energy(weights, rows) == (scores, energy)
            pair = choose_pair(weights, arcs)
            assert PRIMARY.best_pair(weights, rows, scores, energy) == pair
            count['independent_tournament_fixture'] += 1
            count['pair_reselection_check'] += 1
            for a, b in combinations(range(n), 2):
                changed_arcs = arcs ^ {(a, b), (b, a)}
                changed_rows, changed_scores = rows.copy(), scores.copy()
                changed_energy = PRIMARY.flip(weights, changed_rows, changed_scores, energy, a, b)
                assert arcs_from_rows(changed_rows) == changed_arcs
                assert (changed_scores, changed_energy) == direct(weights, changed_arcs)
                count['independent_arc_flip'] += 1
            for mark, target in sorted(arcs):
                p = scores[mark] - weights[target]
                if n <= 4:
                    _, _, checked, _ = independent_split(weights, arcs, mark, target)
                    count['general_hinge_split_check'] += 1
                    count['general_split_multiset_check'] += checked['checked_four_label_multisets']
                    count['split_strict_interior' if 0 < p < weights[mark] else 'split_boundary'] += 1
                if 0 < p < weights[mark]:
                    for a, b in combinations(range(n), 2):
                        check_line(weights, rows, mark, target, a, b, count)
            if pair:
                for a, b in combinations(range(n), 2):
                    changed, ds, new_energy, selected, shift = PRIMARY.coordinate(weights, rows, scores, energy, pair, a, b)
                    assert changed[a] == weights[a] + shift and changed[b] == weights[b] - shift
                    assert sum(changed) == sum(weights) and min(changed) >= 1
                    assert (ds, new_energy) == direct(changed, arcs)
                    assert selected == choose_pair(changed, arcs) and selected[0] <= pair[0]
                    count['coordinate_reselection_check'] += 1
    # Exhaust a deterministic small coefficient cube, with every leading sign.
    for a, b, c in product(range(-4, 5), repeat=3):
        poly, lo, hi = [17, c, b, a], -7, 9
        shift = PRIMARY.integer_minimum(poly, lo, hi)
        assert sum(v * shift ** j for j, v in enumerate(poly)) == min(
            sum(v * t ** j for j, v in enumerate(poly)) for t in range(lo, hi + 1))
        count['independent_integer_cubic'] += 1


def retained(result, count, deadline):
    reviewed = {}
    for category, point in result['records'].items():
        assert time.process_time() < deadline
        weights, rows = point['weights'], point['rows']
        assert all(type(w) is int and w > 0 for w in weights) and sum(weights) == 720
        n = len(weights)
        assert 7 <= n <= 12 and category in (f'best_{n}', f'distributed_{n}')
        arcs = arcs_from_rows(rows)
        assert arcs == set(map(tuple, point['arcs'])) and len(point['arcs']) == len(arcs)
        scores, energy = direct(weights, arcs)
        assert scores == point['scores'] and energy == point['energy_S']
        expected = choose_pair(weights, arcs)
        assert expected == (point['gap_H'], point['mark'], point['target'])
        assert F(point['normalized_H']) == F(expected[0], 720 ** 3)
        mark, target = point['mark'], point['target']
        assert point['p'] == scores[mark] - weights[target] and 0 < point['p'] < weights[mark]
        template, new_arcs, checked, types = independent_split(weights, arcs, mark, target)
        saved = point['template']
        assert saved['weights'] == template['weights'] and set(map(tuple, saved['edges'])) == set(map(tuple, template['edges']))
        assert len(saved['edges']) == len(template['edges'])
        assert set(map(tuple, saved['arcs'])) == new_arcs and len(saved['arcs']) == len(new_arcs)
        assert all(saved[key] == value for key, value in {'N': checked['Q'], 'K': checked['K'],
                   'density': checked['density'], 'margin': checked['margin_9K_minus_5Q3'],
                   'valid': checked['valid'], 'four_multiset_count': checked['checked_four_label_multisets']}.items())
        # Receiver parses the saved certificate separately as well.
        assert inspect({'weights': saved['weights'], 'edges': saved['edges']}) == checked
        assert checked['margin_9K_minus_5Q3'] == -point['gap_H'] < 0
        if category.startswith('distributed_'):
            assert min(weights) >= 720 // (4 * n)
        restart = result['coverage'][point['restart']]
        assert restart['n'] == n and restart['regime'] == point['regime']
        assert -1 <= point['step'] < restart['moves']
        coordinate_pairs = {(min(mark, target), max(mark, target)), (0, n - 1), (n // 2, n - 1)}
        for a, b in coordinate_pairs:
            check_line(weights, rows, mark, target, a, b, count)
        reviewed[category] = {'n': n, 'gap_H': point['gap_H'], 'normalized_H': point['normalized_H'],
                              'split_positive_label_count': len(saved['weights']), 'receiver': checked,
                              'tail_types': [format(t, '03b') for t in types],
                              'mark_is_source': all((mark, j) in arcs for j in range(n) if j != mark)}
        count['retained_candidate'] += 1
        count['retained_multisets_per_receiver_pass'] += checked['checked_four_label_multisets']
    assert set(reviewed) == {f'{kind}_{n}' for kind in ('best', 'distributed') for n in range(7, 13)}
    assert count['retained_multisets_per_receiver_pass'] == result['exact_saved_four_multiset_count']
    return reviewed


def accounting(result):
    assert result['source_sha256'] == sha256((HERE / 'two-mark-search.py').read_bytes()).hexdigest()
    assert result['passed'] and not result['counterexample_found']
    assert result['seed'] == PRIMARY.SEED and result['integer_total'] == PRIMARY.TOTAL == 720
    assert result['size_range'] == [7, 12]
    assert result['planned_restarts'] == result['started_restarts'] == result['completed_restarts'] == 384
    assert result['moves_per_restart'] == 512 and result['completed_six_size_rounds'] == 64
    assert result['stop_reason'] == 'planned_work_completed'
    assert len(result['coverage']) == 384
    for index, row in enumerate(result['coverage']):
        assert row['restart'] == index and row['n'] == 7 + index % 6 and row['regime'] == (index // 6) % 3
        assert row['completed'] and row['moves'] == 512 and 0 <= row['accepted'] <= row['moves']
    counts = result['counts']
    assert sum(row['moves'] for row in result['coverage']) == counts['proposals'] == 196608
    assert sum(row['accepted'] for row in result['coverage']) == counts['accepted']
    assert counts['coordinate_move'] + sum(counts[f'arc_move_{k}'] for k in (1, 2, 3)) == counts['proposals']
    assert 0 <= counts['coordinate_noop'] <= counts['coordinate_move']
    assert 0 <= counts['accepted_worse'] <= counts['accepted'] <= counts['proposals'] - counts['ineligible_proposal']
    assert result['calibration']['passed']
    assert 0 < result['calibration']['cpu_seconds'] < 3
    assert 0 < result['search_cpu_seconds'] < PRIMARY.SEARCH_CPU_LIMIT
    assert result['search_wall_seconds'] < PRIMARY.SEARCH_WALL_LIMIT
    assert result['calibration']['cpu_seconds'] + result['search_cpu_seconds'] <= result['cpu_seconds'] < 25
    assert result['peak_rss_bytes'] < 200000000
    return {'coverage_records_reconciled': 384, 'proposals_reconciled': counts['proposals'],
            'source_calibration_record': result['calibration'], 'producer_cpu_seconds': result['cpu_seconds'],
            'producer_search_cpu_seconds': result['search_cpu_seconds'], 'producer_peak_rss_bytes': result['peak_rss_bytes'],
            'trajectory_replayed': False}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=HERE / 'two-mark-search-review.json')
    parser.add_argument('--cpu-limit', type=float, default=7)
    args = parser.parse_args()
    started = time.process_time()
    deadline = started + args.cpu_limit
    source = HERE / 'two-mark-search-result.json'
    result = json.loads(source.read_text())
    count = Counter()
    resource_record = accounting(result)
    calibration(count, deadline)
    records = retained(result, count, deadline)
    report = {'status': 'PASS', 'scope': 'Independent exact objective/move calibration and all retained inverse-split certificates; no full search rerun or continuous exclusion',
              'counter': dict(count), 'retained': records, 'campaign_accounting': resource_record,
              'source_sha256': {name: sha256((HERE / name).read_bytes()).hexdigest() for name in
                                ('two-mark-search-review.py', 'two-mark-search.py', 'two-mark-search-result.json', 'template.py')},
              'cpu_seconds': round(time.process_time() - started, 6),
              'max_rss_bytes': resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}
    if sys.platform != 'darwin':
        report['max_rss_bytes'] *= 1024
    assert report['cpu_seconds'] < args.cpu_limit and report['max_rss_bytes'] < 200000000
    args.output.write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
