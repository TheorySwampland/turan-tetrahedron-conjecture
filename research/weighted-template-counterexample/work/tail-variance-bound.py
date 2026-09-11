"""Partition energy bounds retaining score variance between original tail types."""

from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path
import resource
import sys
import time

HERE = Path(__file__).resolve().parent


def module(name, filename):
    spec = spec_from_file_location(name, HERE / filename)
    result = module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


OLD = module('variance_old_moment', 'tail-moment-bound.py')
FRONTIER = module('variance_frontier', 'tournament-moment-frontier.py')


def block_variance(block, h, q, flow):
    """Conditional score variance in the tournament induced on a type block."""
    h, q, flow = (dict((key, F(value)) for key, value in data.items()) for data in (h, q, flow))
    mass = sum(h[s] for s in block)
    moment = sum(q[s] for s in block)
    if not mass:
        return F(0)
    numerators = {s: (h[s] ** 2 - q[s]) / 2
                    + sum(flow[s, r] for r in block if r != s) for s in block}
    assert sum(numerators.values()) == (mass ** 2 - moment) / 2
    answer = sum(numerators[s] ** 2 / h[s] for s in block)
    answer -= (mass ** 2 - moment) ** 2 / (4 * mass)
    assert answer >= 0
    return answer


def joint_lower(h, q, variance):
    h, q, variance = F(h), F(q), F(variance)
    assert h >= 0 and 0 <= q <= h * h and variance >= 0
    if not h:
        assert q == variance == 0
        return F(0)
    return 4 * h ** 3 / 9 + 3 * (q - h ** 2 / 3) ** 2 / (4 * h) + F(15, 8) * variance


def type_bounds(h, q, ell, flow, variances=None):
    h, q, ell, flow = (dict((key, F(value)) for key, value in data.items()) for data in (h, q, ell, flow))
    rows = OLD.type_bounds(h, q, ell, flow)
    for s, mass in h.items():
        row = rows[s]
        internal = FRONTIER.internal_lower(mass, q[s])
        if variances is not None:
            internal = max(internal, joint_lower(mass, q[s], variances[s]))
        assert internal >= row['I']
        row['expanded'] += internal - row['I']
        row['I'] = internal
        row['B'] = max(row['jensen'], row['expanded'])
    return rows


def partition_bounds(h, q, ell, flow, use_variance=True):
    """Each output bounds the same full tail energy, including core scores."""
    if not h:
        return [((), F(0))]
    h, q, ell, flow = (dict((key, F(value)) for key, value in data.items()) for data in (h, q, ell, flow))
    assert all(h[s] > 0 and 0 <= q[s] <= h[s] ** 2 for s in h)
    offset = sum(6 * ell[s] * ((h[s] ** 2 - q[s]) / 2
                              + sum(flow[s, r] for r in h if r != s))
                 + 3 * h[s] * ell[s] ** 2 for s in h)
    cache = {}
    result = []
    for partition in OLD.PARTITION.partitions(sorted(h)):
        mass = {i: sum(h[s] for s in block) for i, block in enumerate(partition)}
        moment = {i: sum(q[s] for s in block) for i, block in enumerate(partition)}
        transfer = {(i, j): sum(flow[s, r] for s in left for r in right)
                    for i, left in enumerate(partition)
                    for j, right in enumerate(partition) if i != j}
        variances = None
        if use_variance:
            for block in partition:
                if block not in cache:
                    cache[block] = block_variance(block, h, q, flow)
            variances = {i: cache[block] for i, block in enumerate(partition)}
        rows = type_bounds(mass, moment, {i: F(0) for i in mass}, transfer, variances)
        result.append((partition, offset + sum(row['B'] for row in rows.values())))
    return result


def density_upper(weights, arcs, energy_bound):
    weights = list(map(F, weights))
    x, y, z = weights[:3]
    s = x + y + z
    scores = [sum(weights[j] for a, j in arcs if a == i) for i in range(len(weights))]
    h, _, _, _, _ = OLD.PARTITION.actual_data(weights, arcs)
    core_r = s ** 3 - 3 * y * z * (s + x)
    penalty = 6 * min(x * y * z, min(x * y, x * z, y * z) * h.get(5, 0))
    return 1 - (core_r + 3 * sum(weights[i] * scores[i] ** 2 for i in range(3))
                + penalty + energy_bound) / sum(weights) ** 3


def fixtures():
    count = Counter()
    best_witness = None
    original_check = OLD.ENERGY.check_actual

    def compare(weights, arcs, fixture_kind):
        nonlocal best_witness
        h, q, ell, flow, actual = OLD.PARTITION.actual_data(weights, arcs)
        old = dict(OLD.partition_bounds(h, q, ell, flow))
        frontier = dict(partition_bounds(h, q, ell, flow, use_variance=False))
        variance = dict(partition_bounds(h, q, ell, flow))
        assert set(old) == set(frontier) == set(variance)
        # Check the conditional-variance step directly on each actual block.
        for block in set(block for partition in variance for block in partition):
            members = [i for i in range(3, len(weights)) if weights[i] > 0
                       and sum(int((core, i) in arcs) << (2 - core) for core in range(3)) in block]
            mass = F(sum(weights[i] for i in members))
            q_block = sum(F(weights[i]) ** 2 for i in members)
            mean = (mass ** 2 - q_block) / (2 * mass)
            scores = {i: sum(weights[j] for j in members if (i, j) in arcs) for i in members}
            actual_variance = sum(weights[i] * (scores[i] - mean) ** 2 for i in members)
            between = block_variance(block, h, q, flow)
            assert 0 <= between <= actual_variance
            assert joint_lower(mass, q_block, between) <= sum(
                weights[i] ** 3 + 3 * weights[i] * scores[i] ** 2 for i in members)
            count['actual_block_variance_checks'] += 1
        for partition in variance:
            assert old[partition] <= frontier[partition] <= variance[partition] <= actual
            count['partition_bounds_checked'] += 1
            count['frontier_improvement_over_old'] += int(frontier[partition] > old[partition])
            count['variance_improvement_over_frontier'] += int(variance[partition] > frontier[partition])
        count[fixture_kind] += 1
        gain = (max(variance.values()) - max(frontier.values())) / F(sum(weights) ** 3)
        count['strongest_partition_improved_by_variance'] += int(gain > 0)
        if gain > 0 and (best_witness is None or gain > F(best_witness['density_bound_decrease'])):
            best_witness = {'weights': list(weights), 'arcs': [list(arc) for arc in sorted(arcs)],
                            'density_bound_decrease': str(gain),
                            'frontier_upper': str(density_upper(weights, arcs, max(frontier.values()))),
                            'variance_upper': str(density_upper(weights, arcs, max(variance.values()))),
                            'actual_density': str(density_upper(weights, arcs, actual))}
        return {name: str(density_upper(weights, arcs, max(bounds.values()))) for name, bounds in
                [('old_upper', old), ('frontier_upper', frontier), ('variance_upper', variance)]}

    def wrapped(weights, arcs, original_counts):
        original_check(weights, arcs, original_counts)
        compare(weights, arcs, 'existing_actual_adjacent_cases')

    OLD.ENERGY.check_actual = wrapped
    try:
        original_counts = OLD.ENERGY.actual_cases()
    finally:
        OLD.ENERGY.check_actual = original_check
    template = json.loads((HERE / 'adjacent-flow-obstacle-result.json').read_text())[
        'exact_obstruction']['realizing_template']
    arcs = {(edge[0], edge[2]) if edge[0] == edge[1] else (edge[1], edge[0])
            for edge in template['edges'] if len(set(edge)) == 2}
    obstruction = compare(template['weights'], arcs, 'earlier_obstruction_case')
    return {'counter': dict(count), 'full_type_energy_checks': original_counts,
            'earlier_obstruction': obstruction, 'best_variance_witness': best_witness}


def main():
    resource.setrlimit(resource.RLIMIT_CPU, (20, 20))
    started = time.process_time()
    result = {'status': 'passed', **fixtures(),
              'arithmetic': 'fractions.Fraction', 'numerical_search_used': False,
              'universal_adjacent_pair_exclusion_claimed': False,
              'source_sha256': {name: sha256((HERE / name).read_bytes()).hexdigest() for name in (
                  'tail-variance-bound.py', 'tail-moment-bound.py', 'tournament-moment-frontier.py',
                  'adjacent-type-energy-check.py', 'adjacent-flow-obstacle-check.py',
                  'adjacent-flow-obstacle-result.json', 'template.py')},
              'cpu_seconds': time.process_time() - started,
              'peak_rss_bytes': resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}
    if sys.platform != 'darwin':
        result['peak_rss_bytes'] *= 1024
    assert result['peak_rss_bytes'] < 250000000
    Path(__file__).with_name('tail-variance-bound-result.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
