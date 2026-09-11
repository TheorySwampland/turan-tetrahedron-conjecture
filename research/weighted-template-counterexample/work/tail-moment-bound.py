"""Exact moment supports and quantitative tournament-energy bounds."""

from collections import Counter
from fractions import Fraction as F
import hashlib
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations, combinations_with_replacement
import json
from math import isqrt
from pathlib import Path
import resource
import time
import argparse

HERE = Path(__file__).resolve().parent


def module(name, filename):
    spec = spec_from_file_location(name, HERE / filename)
    result = module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


ENERGY = module('tail_moment_old_energy', 'adjacent-type-energy-check.py')
PARTITION = module('tail_moment_old_partition', 'adjacent-flow-obstacle-check.py')
OLD_TYPE_BOUNDS = ENERGY.type_bounds


def cubic_support(h, q, k):
    h, q = F(h), F(q)
    assert h >= 0 and 0 <= q <= h * h and isinstance(k, int) and k >= 1
    return ((2 * k + 1) * h * q - h ** 3) / (k * (k + 1))


def cubic_lower(h, q):
    h, q = F(h), F(q)
    assert h >= 0 and 0 <= q <= h * h
    if not q:
        return F(0)
    return cubic_support(h, q, int(h * h // q))


def sharp_cubic_parameters(h, q):
    """Return k, base, coefficient, radicand for base-coefficient*sqrt(radicand)."""
    h, q = F(h), F(q)
    assert h > 0 and 0 < q <= h * h
    k = int(h * h // q)
    delta = (k + 1) * q / h ** 2 - 1
    return (k, h ** 3 * (3 * (k + 1) * q / h ** 2 - 2) / (k + 1) ** 2,
            h ** 3 * (k - 1) * delta / (k + 1) ** 2, delta / k)


def stability_lower(h, q):
    h, q = F(h), F(q)
    assert h >= 0 and 0 <= q <= h * h
    return F(0) if not h else F(4, 9) * h ** 3 + 3 * (q - h ** 2 / 3) ** 2 / (4 * h)


def internal_lower(h, q):
    h, q = F(h), F(q)
    if not h:
        assert not q
        return F(0)
    return max(stability_lower(h, q), cubic_lower(h, q) + 3 * (h * h - q) ** 2 / (4 * h))


def type_bounds(h, moment, core_out, flow):
    result = OLD_TYPE_BOUNDS(h, moment, core_out, flow)
    for sigma, mass in h.items():
        row = result[sigma]
        cubic = cubic_lower(mass, moment[sigma])
        internal = internal_lower(mass, moment[sigma])
        assert cubic >= row['M'] and internal >= row['I']
        row['jensen'] += cubic - row['M']
        row['expanded'] += internal - row['I']
        row['M'], row['I'] = cubic, internal
        row['B'] = max(row['jensen'], row['expanded'])
    return result


def partition_bounds(h, q, ell, flow):
    if not h:
        return [((), F(0))]
    offset = sum(6 * ell[s] * ((h[s] ** 2 - q[s]) / 2
                              + sum(flow[s, r] for r in h if r != s))
                 + 3 * h[s] * ell[s] ** 2 for s in h)
    result = []
    for partition in PARTITION.partitions(sorted(h)):
        mass = {i: sum(h[s] for s in block) for i, block in enumerate(partition)}
        moment = {i: sum(q[s] for s in block) for i, block in enumerate(partition)}
        transfer = {(i, j): sum(flow[s, r] for s in left for r in right)
                    for i, left in enumerate(partition) for j, right in enumerate(partition) if i != j}
        bounds = type_bounds(mass, moment, {i: F(0) for i in mass}, transfer)
        result.append((partition, offset + sum(row['B'] for row in bounds.values())))
    return result


def moment_fixtures():
    count = Counter()
    for k in range(1, 13):
        for a in range(1, 7):
            for b in range(a + 1):
                h, q, r = F(k * a + b), F(k * a * a + b * b), F(k * a ** 3 + b ** 3)
                active, base, coefficient, radicand = sharp_cubic_parameters(h, q)
                top, bottom = isqrt(radicand.numerator), isqrt(radicand.denominator)
                assert top * top == radicand.numerator and bottom * bottom == radicand.denominator
                assert base - coefficient * F(top, bottom) == r
                assert r - cubic_support(h, q, k) == F(k - 1, k + 1) * b * (a - b) ** 2
                assert cubic_lower(h, q) <= r
                count['exact_optimizer_fixtures'] += 1
    for n in range(1, 8):
        for weights in combinations_with_replacement(range(1, 7), n):
            h, q, r = F(sum(weights)), F(sum(w * w for w in weights)), F(sum(w ** 3 for w in weights))
            lower = cubic_lower(h, q)
            assert max(q * q / h, (3 * h * q - h ** 3) / 2) <= lower <= r
            for k in range(1, 25):
                assert cubic_support(h, q, k) <= lower
                count['global_support_checks'] += 1
            count['integer_weight_fixtures'] += 1
    assert cubic_lower(1, 0) == 0 and internal_lower(0, 0) == 0
    return dict(count)


def tournament_fixtures():
    count = Counter()
    for n in range(1, 7):
        pairs = list(combinations(range(n), 2))
        codes = range(1 << len(pairs)) if n <= 5 else [i * 137 % (1 << len(pairs)) for i in range(128)]
        weights_to_check = {tuple([1] * n), tuple(range(1, n + 1)),
                            tuple([7] + [1] * (n - 1)), tuple([7, 6] + [1] * (n - 2)) if n > 1 else (2,)}
        for code in codes:
            arcs = [(b, a) if code >> j & 1 else (a, b) for j, (a, b) in enumerate(pairs)]
            for weights in weights_to_check:
                h, q = sum(weights), sum(w * w for w in weights)
                scores = [sum(weights[b] for a, b in arcs if a == i) for i in range(n)]
                energy = sum(w ** 3 + 3 * w * score * score for w, score in zip(weights, scores))
                assert energy >= internal_lower(h, q) >= stability_lower(h, q)
                count['weighted_tournament_cases'] += 1
                count['stability_strictly_above_old_constant'] += int(q * 3 != h * h)
    return dict(count)


def adjacent_fixtures():
    count = Counter()
    original_check = ENERGY.check_actual

    def wrapped(weights, arcs, original_counts):
        original_check(weights, arcs, original_counts)
        h, q, ell, flow, actual = PARTITION.actual_data(weights, arcs)
        previous = dict(PARTITION.partition_bounds(h, q, ell, flow))
        improved = dict(partition_bounds(h, q, ell, flow))
        assert set(previous) == set(improved)
        for partition, bound in improved.items():
            assert previous[partition] <= bound <= actual
            count['partition_bounds_checked'] += 1
            count['partition_bounds_strictly_improved'] += int(bound > previous[partition])
        count['actual_adjacent_cases'] += 1

    ENERGY.type_bounds = type_bounds
    ENERGY.check_actual = wrapped
    try:
        original_counts = ENERGY.actual_cases()
    finally:
        ENERGY.type_bounds = OLD_TYPE_BOUNDS
        ENERGY.check_actual = original_check
    fixture = json.loads((HERE / 'adjacent-flow-obstacle-result.json').read_text())['exact_obstruction']
    template = fixture['realizing_template']
    weights = template['weights']
    arcs = {(edge[0], edge[2]) if edge[0] == edge[1] else (edge[1], edge[0])
            for edge in template['edges'] if len(set(edge)) == 2}
    h, q, ell, flow, actual = PARTITION.actual_data(weights, arcs)
    previous = dict(PARTITION.partition_bounds(h, q, ell, flow))
    improved = dict(partition_bounds(h, q, ell, flow))
    assert all(previous[p] <= improved[p] <= actual for p in previous)
    denominator = F(sum(weights) ** 3)
    gain = (max(improved.values()) - max(previous.values())) / denominator
    return {'counter': dict(count), 'full_type_energy_checks': original_counts,
            'earlier_obstruction_strongest_density_bound_decrease': str(gain),
            'earlier_obstruction_new_upper': str(F(fixture['one_block_bound_upper']) - gain)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=HERE / 'tail-moment-bound-result.json')
    args = parser.parse_args()
    started = time.process_time()
    result = {'scope': 'Sharp cubic moments, rational supports, and quantitative tournament energy',
              'moment_fixture': moment_fixtures(), 'tournament_fixture': tournament_fixtures(),
              'adjacent_fixture': adjacent_fixtures(),
              'universal_adjacent_pair_exclusion_claimed': False,
              'source_sha256': {name: hashlib.sha256((HERE / name).read_bytes()).hexdigest() for name in
                                ('tail-moment-bound.py', 'adjacent-type-energy-check.py',
                                 'adjacent-flow-obstacle-check.py', 'adjacent-flow-obstacle-result.json', 'template.py')},
              'cpu_seconds': time.process_time() - started,
              'peak_rss_bytes': resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}
    args.output.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2), flush=True)


if __name__ == '__main__':
    main()
