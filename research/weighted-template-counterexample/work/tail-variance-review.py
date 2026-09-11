#!/usr/bin/env python3
"""Independent exact review of the variance lift to tail partitions."""
import argparse
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations
import json
from pathlib import Path
import resource
import sys
import time

HERE = Path(__file__).resolve().parent


def module(name, filename):
    spec = spec_from_file_location(name, HERE / filename)
    value = module_from_spec(spec)
    spec.loader.exec_module(value)
    return value


PRIMARY = module('tail_variance_primary_review', 'tail-variance-bound.py')
FRONTIER = module('tail_variance_frontier_review', 'tournament-moment-frontier.py')


def partitions(labels):
    """Choose the complete block containing the first remaining label."""
    if not labels:
        yield ()
        return
    first, *rest = labels
    for size in range(len(rest) + 1):
        for selected in combinations(rest, size):
            block = (first, *selected)
            remaining = tuple(i for i in rest if i not in selected)
            for tail in partitions(remaining):
                yield (block, *tail)


def canonical(partition):
    return tuple(sorted(tuple(sorted(block)) for block in partition))


def joint(mass, moment, variance):
    if not mass:
        assert moment == variance == 0
        return F(0)
    # Expanded equivalent form, independent of the producer's joint formula.
    return mass ** 3 * F(19, 36) - mass * moment / 2 + 3 * moment ** 2 / (4 * mass) + F(15, 8) * variance


def data(weights, types, code, core=(1, 2, 3)):
    weights = list(map(F, weights))
    core = tuple(map(F, core))
    arcs = {(a, b) if code >> j & 1 else (b, a)
            for j, (a, b) in enumerate(combinations(range(len(weights)), 2))}
    active = tuple(i for i, w in enumerate(weights) if w > 0)
    groups = {s: tuple(i for i in active if types[i] == s) for s in sorted(set(types))}
    groups = {s: group for s, group in groups.items() if group}
    h = {s: sum(weights[i] for i in group) for s, group in groups.items()}
    q = {s: sum(weights[i] ** 2 for i in group) for s, group in groups.items()}
    ell = {s: sum(core[j] for j in range(3) if not s >> (2 - j) & 1) for s in h}
    flow = {(s, t): sum(weights[i] * weights[j] for i in groups[s] for j in groups[t] if (i, j) in arcs)
            for s in h for t in h if s != t}
    scores = {i: sum(weights[j] for j in active if (i, j) in arcs) for i in active}
    actual = sum(weights[i] ** 3 + 3 * weights[i] * (scores[i] + ell[types[i]]) ** 2 for i in active)
    offset = sum(3 * weights[i] * ((scores[i] + ell[types[i]]) ** 2 - scores[i] ** 2) for i in active)
    aggregate_offset = sum(6 * ell[s] * ((h[s] ** 2 - q[s]) / 2 + sum(flow[s, t] for t in h if t != s))
                           + 3 * h[s] * ell[s] ** 2 for s in h)
    assert offset == aggregate_offset
    return weights, arcs, groups, h, q, ell, flow, actual, offset


def review_fixture(weights, types, code, count, deadline, selected_only=False, compare_baseline=True):
    assert time.process_time() < deadline, 'review budget before next fixture'
    weights, arcs, groups, h, q, ell, flow, actual, offset = data(weights, types, code)
    labels = tuple(sorted(h))
    if selected_only:
        # All two-block partitions, together with the one-block and singleton cases.
        choices = [p for p in partitions(labels) if len(p) in (1, 2, len(labels))]
        primary = None
        baseline = None
    else:
        choices = list(partitions(labels))
        primary = {canonical(p): value for p, value in PRIMARY.partition_bounds(h, q, ell, flow)}
        assert set(primary) == {canonical(p) for p in choices}
        baseline = ({canonical(p): value for p, value in PRIMARY.partition_bounds(h, q, ell, flow, False)}
                    if compare_baseline else None)
    active = tuple(i for group in groups.values() for i in group)
    blocks = {}
    for block in {block for partition in choices for block in partition}:
        members = tuple(i for s in block for i in groups[s])
        outside = tuple(i for i in active if i not in members)
        mass, moment = sum(h[s] for s in block), sum(q[s] for s in block)
        mu = (mass * mass - moment) / (2 * mass)
        inside = {i: sum(weights[j] for j in members if (i, j) in arcs) for i in members}
        external = {i: sum(weights[j] for j in outside if (i, j) in arcs) for i in members}
        numerators = {s: sum(weights[i] * inside[i] for i in groups[s]) for s in block}
        assert numerators == {s: (h[s] ** 2 - q[s]) / 2 + sum(flow[s, t] for t in block if t != s) for s in block}
        assert sum(numerators.values()) == mass * mu
        between = sum(h[s] * (numerators[s] / h[s] - mu) ** 2 for s in block)
        within = sum(weights[i] * (inside[i] - numerators[s] / h[s]) ** 2 for s in block for i in groups[s])
        variance = sum(weights[i] * (inside[i] - mu) ** 2 for i in members)
        assert variance == between + within
        assert PRIMARY.block_variance(block, h, q, flow) == between
        assert PRIMARY.joint_lower(mass, moment, between) == joint(mass, moment, between)
        cubic = sum(weights[i] ** 3 for i in members)
        internal_actual = cubic + 3 * sum(weights[i] * inside[i] ** 2 for i in members)
        old_internal = FRONTIER.internal_lower(mass, moment)
        internal = max(old_internal, joint(mass, moment, between))
        assert old_internal <= internal <= internal_actual
        k = int(mass * mass // moment)
        mstar = ((2 * k + 1) * mass * moment - mass ** 3) / (k * (k + 1))
        outward = sum(weights[i] * external[i] for i in members)
        external_mass = sum(weights[i] for i in outside)
        external_q = sum(weights[i] ** 2 for i in outside)
        outside_actual = sum(weights[i] * external[i] ** 2 for i in members)
        mixed_actual = 6 * sum(weights[i] * inside[i] * external[i] for i in members)
        gamma = 3 * max(F(0), outward ** 2 / external_mass - external_mass * moment) if external_mass else F(0)
        assert gamma <= mixed_actual
        base_jensen = mstar + 3 * (mass * mu + outward) ** 2 / mass
        actual_block = cubic + 3 * sum(weights[i] * (inside[i] + external[i]) ** 2 for i in members)
        blocks[block] = dict(mass=mass, moment=moment, variance=between, I=internal, old_I=old_internal,
                             outward=outward, ext_h=external_mass, ext_q=external_q, outside_actual=outside_actual,
                             Gamma=gamma, M=mstar, jensen=base_jensen, actual=actual_block)
        count['block_anova_checks'] += 1
        count['positive_between_variance'] += int(between > 0)
        count['positive_within_type_variance'] += int(within > 0)
    improvements = []
    new_values, old_values = [], []
    for partition in choices:
        new_sum = old_sum = offset
        new_rows = {}
        for block in partition:
            row = blocks[block]
            targets = [other for other in partition if other != block]
            individual = F(0)
            for other in targets:
                target = blocks[other]
                transfer = sum(flow[s, t] for s in block for t in other)
                individual += max(transfer ** 2 / row['mass'], target['mass'] * transfer
                                  - row['mass'] * (target['mass'] ** 2 - target['moment']) / 2)
            psi = max(row['outward'] ** 2 / row['mass'], row['ext_h'] * row['outward']
                      - row['mass'] * (row['ext_h'] ** 2 - row['ext_q']) / 2, individual)
            assert psi <= row['outside_actual']
            old_expanded = row['old_I'] + 3 * psi + row['Gamma']
            expanded = row['I'] + 3 * psi + row['Gamma']
            value, old_value = max(row['jensen'], expanded), max(row['jensen'], old_expanded)
            assert old_value <= value <= row['actual']
            new_sum += value
            old_sum += old_value
            new_rows[block] = dict(M=row['M'], I=row['I'], Psi=psi, Gamma=row['Gamma'], jensen=row['jensen'], expanded=expanded, B=value)
            count['external_branch_checks'] += 1
        if selected_only:
            aggregate_h = {j: blocks[b]['mass'] for j, b in enumerate(partition)}
            aggregate_q = {j: blocks[b]['moment'] for j, b in enumerate(partition)}
            aggregate_a = {(i, j): sum(flow[s, t] for s in left for t in right)
                           for i, left in enumerate(partition) for j, right in enumerate(partition) if i != j}
            zero_offset = {j: F(0) for j in aggregate_h}
            between = {j: blocks[b]['variance'] for j, b in enumerate(partition)}
            got = PRIMARY.type_bounds(aggregate_h, aggregate_q, zero_offset, aggregate_a, between)
            for j, block in enumerate(partition):
                assert all(got[j][key] == value for key, value in new_rows[block].items())
            assert offset + sum(row['B'] for row in got.values()) == new_sum
        else:
            assert primary[canonical(partition)] == new_sum
            if baseline is not None:
                assert baseline[canonical(partition)] == old_sum
        assert old_sum <= new_sum <= actual
        count['partition_comparisons'] += 1
        count['variance_partition_improvements'] += int(new_sum > old_sum)
        if new_sum > old_sum:
            improvements.append((partition, new_sum - old_sum))
        new_values.append(new_sum)
        old_values.append(old_sum)
    count['max_partition_improvements'] += int(max(new_values) > max(old_values))
    count['fixtures'] += 1
    count['selected_partition_fixtures' if selected_only else 'all_partition_fixtures'] += 1
    count['zero_tail_fixtures'] += int(not h)
    return {'types': labels, 'partition_count': len(choices), 'gain': str(max(new_values) - max(old_values)),
            'max_new': str(max(new_values)), 'max_frontier': str(max(old_values)),
            'actual_energy': str(actual), 'improved_partition_count': len(improvements)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--cpu-limit', type=float, default=14)
    parser.add_argument('--output', type=Path, default=HERE / 'tail-variance-review.json')
    args = parser.parse_args()
    started = time.process_time()
    deadline = started + args.cpu_limit
    counts = Counter()
    expected_bell = (1, 1, 2, 5, 15, 52, 203, 877, 4140)
    assert tuple(sum(1 for _ in partitions(tuple(range(n)))) for n in range(9)) == expected_bell
    records = []
    records.append(review_fixture([], [], 0, counts, deadline))
    for size in range(1, 5):
        for code in range(1 << (size * (size - 1) // 2)):
            profiles = [(tuple([1] * size), tuple(range(size)))]
            if size > 1:
                profiles.append((tuple(range(1, size + 1)), tuple(i % 2 for i in range(size))))
            for weights, types in profiles:
                review_fixture(weights, types, code, counts, deadline)
    for weights, types, code in [([0, 1, 2, 3], [7, 0, 1, 2], 37),
                                 ([1, 0, 0], [0, 1, 7], 6),
                                 ([0, 0, 0], [0, 1, 7], 3),
                                 ([1, 2, 3, 4, 5], [0, 0, 3, 7, 7], 341)]:
        records.append(review_fixture(weights, types, code, counts, deadline))
    for size in (5, 6, 7):
        code = sum(1 << j for j, (a, b) in enumerate(combinations(range(size), 2)) if (a + b) % 3)
        records.append(review_fixture(list(range(1, size + 1)), list(range(size)), code, counts, deadline, compare_baseline=False))
    records.append(review_fixture(list(range(1, 9)), list(range(8)), 19088743, counts, deadline, selected_only=True))
    assert PRIMARY.partition_bounds({}, {}, {}, {}) == [((), F(0))]
    assert PRIMARY.block_variance((), {}, {}, {}) == PRIMARY.joint_lower(0, 0, 0) == 0
    _, _, _, h, q, ell, flow, _, _ = data([1, 2, 3], [0, 1, 1], 5)
    integer_data = [{key: int(value) for key, value in row.items()} for row in (h, q, ell, flow)]
    expected = dict(PRIMARY.partition_bounds(h, q, ell, flow))
    assert dict(PRIMARY.partition_bounds(*integer_data)) == expected
    assert all(isinstance(value, F) for _, value in PRIMARY.partition_bounds(*integer_data))
    integer_h, integer_q, integer_ell, integer_flow = integer_data
    assert PRIMARY.block_variance(tuple(h), integer_h, integer_q, integer_flow) == PRIMARY.block_variance(tuple(h), h, q, flow)
    assert isinstance(PRIMARY.block_variance(tuple(h), integer_h, integer_q, integer_flow), F)
    integer_rows = PRIMARY.type_bounds(*integer_data)
    assert integer_rows == PRIMARY.type_bounds(h, q, ell, flow)
    assert all(isinstance(value, F) for row in integer_rows.values() for value in row.values())
    scale = F(3, 2)
    scaled = ({key: scale ** power * value for key, value in row.items()}
              for row, power in zip((h, q, ell, flow), (1, 2, 1, 2)))
    assert dict(PRIMARY.partition_bounds(*scaled)) == {partition: scale ** 3 * value for partition, value in expected.items()}
    primary_record = json.loads((HERE / 'tail-variance-bound-result.json').read_text())
    for name, digest in primary_record['source_sha256'].items():
        assert sha256((HERE / name).read_bytes()).hexdigest() == digest, name
    result = {'status': 'PASS', 'counter': dict(counts), 'large_and_boundary_fixture': records,
              'independent_partition_counts_through_eight': expected_bell,
              'scope': 'Analytic partition lift; independent actual atom fixtures, all partitions through seven types and one/two/singleton partitions on eight types; no optimization search',
              'eight_type_partition_count': records[-1]['partition_count'],
              'integer_dictionary_interfaces_checked': 3,
              'homogeneous_partition_checks': len(expected),
              'source_sha256': {name: sha256((HERE / name).read_bytes()).hexdigest() for name in
                                ('tail-variance-review.py', 'tail-variance-bound.py', 'tail-variance-bound-result.json',
                                 'marked-variance.py', 'marked-variance.md', 'tournament-moment-frontier.py',
                                 'tail-moment-bound.py', 'adjacent-type-energy-check.py', 'adjacent-flow-obstacle-check.py')},
              'primary_record_counter': primary_record['counter'],
              'cpu_seconds': round(time.process_time() - started, 6),
              'max_rss_bytes': resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}
    if sys.platform != 'darwin':
        result['max_rss_bytes'] *= 1024
    assert result['cpu_seconds'] < args.cpu_limit and result['max_rss_bytes'] < 200000000
    args.output.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
