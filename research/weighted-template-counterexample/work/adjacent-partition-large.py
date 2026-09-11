"""Bounded lazy evaluation of every partition on five through eight tail types."""

from collections import Counter
import hashlib
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations
import json
from math import sqrt
from pathlib import Path
from random import Random
import resource
import time
import argparse

HERE = Path(__file__).resolve().parent
SPEC = spec_from_file_location('large_partition_baseline', HERE / 'adjacent-partition-probe.py')
BASE = module_from_spec(SPEC)
SPEC.loader.exec_module(BASE)
PARTITIONS = {k: tuple(tuple(sum(1 << i for i in block) for block in p)
                       for p in BASE.exact.partitions(range(k))) for k in range(5, 9)}
BASE.PARTITIONS.update({k: tuple(BASE.exact.partitions(range(k))) for k in range(5, 9)})


class Point:
    def __init__(self, types, masses, ratios, parameters):
        self.k = k = len(types)
        assert len(masses) == k + 3 and min(masses) > 0 and abs(sum(masses) - 1) < 1e-10
        assert len(ratios) == k and all(0 < r <= 1 for r in ratios)
        assert len(parameters) == k * (k - 1) // 2 and all(-1 <= f <= 1 for f in parameters)
        self.h = h = masses[3:]
        self.q = q = [a * a * r for a, r in zip(h, ratios)]
        self.flow = flow = [[0.0] * k for _ in range(k)]
        for p, (i, j) in zip(parameters, combinations(range(k), 2)):
            half = (1 - sqrt(max(0.0, 2 * ratios[i] * ratios[j] - 1))) / 2
            f = half * (p + 1) if p < 0 else 1 - half + half * p
            flow[i][j] = h[i] * h[j] * f
            flow[j][i] = h[i] * h[j] - flow[i][j]
        x, y, z = masses[:3]
        ell = [sum(masses[j] for j in range(3) if not s >> (2 - j) & 1) for s in types]
        score = [sum(h[i] for i, s in enumerate(types) if s >> (2 - j) & 1) for j in range(3)]
        score[1] += z
        core_r = (x + y + z) ** 3 - 3 * y * z * (2 * x + y + z)
        core_energy = sum(masses[j] * score[j] ** 2 for j in range(3))
        repair = 6 * min(x * y * z, min(x * y, x * z, y * z) * (h[types.index(5)] if 5 in types else 0))
        offset = sum(6 * ell[i] * ((h[i] ** 2 - q[i]) / 2 + sum(flow[i]))
                     + 3 * h[i] * ell[i] ** 2 for i in range(k))
        self.constant = 1 - core_r - 3 * core_energy - repair - offset
        self.total, self.total_q = sum(h), sum(q)
        self.block_cache, self.pair_cache = {}, {}

    def block(self, mask):
        if mask in self.block_cache:
            return self.block_cache[mask]
        inside = [i for i in range(self.k) if mask >> i & 1]
        outside = [i for i in range(self.k) if not mask >> i & 1]
        h = sum(self.h[i] for i in inside)
        q = sum(self.q[i] for i in inside)
        a = sum(self.flow[i][j] for i in inside for j in outside)
        external_h = sum(self.h[j] for j in outside)
        external_q = sum(self.q[j] for j in outside)
        m = max(q * q / h, (3 * h * q - h ** 3) / 2)
        internal = max(4 * h ** 3 / 9, m + 3 * (h * h - q) ** 2 / (4 * h))
        l = (h * h - q) / 2 + a
        psi = max(a * a / h, external_h * a - h * (external_h ** 2 - external_q) / 2)
        gamma = 3 * max(0.0, a * a / external_h - external_h * q) if outside else 0.0
        result = (inside, h, q, m + 3 * l * l / h, internal + gamma, psi)
        self.block_cache[mask] = result
        return result

    def pair(self, left, right):
        key = (left, right)
        if key not in self.pair_cache:
            ii, h, *_ = self.block(left)
            jj, other_h, other_q, *_ = self.block(right)
            a = sum(self.flow[i][j] for i in ii for j in jj)
            self.pair_cache[key] = max(a * a / h, other_h * a - h * (other_h ** 2 - other_q) / 2)
        return self.pair_cache[key]

    def upper(self, partition):
        energy = 0.0
        for block in partition:
            _, _, _, jensen, expanded, psi = self.block(block)
            individual = sum(self.pair(block, other) for other in partition if other != block)
            energy += max(jensen, expanded + 3 * max(psi, individual))
        return self.constant - energy

    def evaluate(self, order, counts, cutoff=None, deadline=None):
        best, active = float('inf'), None
        for partition in order:
            if deadline is not None and time.process_time() >= deadline:
                counts['incomplete_due_to_cpu'] += 1
                return None, None, False
            value = self.upper(partition)
            counts['partition_evaluations'] += 1
            if value < best:
                best, active = value, partition
            if cutoff is not None and value <= cutoff:
                counts['lazy_rejections'] += 1
                return None, partition, False
        counts['fully_evaluated_points'] += 1
        return best, active, True


def calibrate():
    counts = Counter()
    rng = Random(730871)
    largest = 0.0
    for k in range(5, 9):
        types = tuple(range(k))
        masses = [i + 1 for i in range(k + 3)]
        masses = [x / sum(masses) for x in masses]
        ratios = [rng.choice((1., .5, 1 / 3, .7)) for _ in range(k)]
        params = [rng.choice((-1., -.4, .2, 1.)) for _ in combinations(range(k), 2)]
        point = Point(types, masses, ratios, params)
        eager, _, _, values = BASE.evaluate(types, masses, ratios, params)
        actual = [point.upper(p) for p in PARTITIONS[k]]
        difference = max(abs(a - b) for a, b in zip(actual, values))
        assert difference < 2e-14
        largest = max(largest, difference)
        assert abs(min(actual) - eager) < 2e-14
        for cutoff in (eager - .01, eager + .01):
            value, _, complete = point.evaluate(PARTITIONS[k], counts, cutoff=cutoff)
            assert complete == (cutoff < eager)
            if complete:
                assert abs(value - eager) < 2e-14
    return {'partition_comparisons': sum(len(p) for p in PARTITIONS.values()),
            'maximum_float_difference': largest, 'lazy_fixtures': dict(counts)}


def initial(types, rng, serial):
    k, floor = len(types), 1e-5
    if serial % 3 == 0 and 1 in types and 7 in types:
        masses = [floor] * (k + 3)
        for i in (0, 3 + types.index(1), 3 + types.index(7)):
            masses[i] += (1 - (k + 3) * floor) / 3
        ratios = [1.0] * k
    else:
        raw = [rng.random() ** 2 + .001 for _ in range(k + 3)]
        if serial % 3 == 1:
            raw[:3] = [r * .02 for r in raw[:3]]
        masses = [floor + (1 - (k + 3) * floor) * r / sum(raw) for r in raw]
        ratios = [rng.choice((1., .5, 1 / 3, .25)) for _ in range(k)]
    params = [rng.choice((-1., 1.)) for _ in combinations(range(k), 2)]
    return masses, ratios, params


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--search-cpu', type=float, default=20)
    parser.add_argument('--output', type=Path, default=HERE / 'adjacent-partition-large-result.json')
    args = parser.parse_args()
    start, wall = time.process_time(), time.monotonic()
    calibration = calibrate()
    search_start = time.process_time()
    deadline = search_start + args.search_cpu
    rng = Random(973041)
    families = [s for k in (8, 7, 6, 5) for s in combinations(range(8), k)]
    best, per_family, counts = {}, {}, Counter()
    restarts = 0
    while time.process_time() < deadline:
        types = families[restarts % len(families)]
        k = len(types)
        family = per_family.setdefault(str(types), {'started': 0, 'completed': 0, 'proposals': 0})
        family['started'] += 1
        old = best.get(types)
        if old and rng.random() < .6:
            masses, ratios, params = [list(old[key]) for key in ('masses', 'ratios', 'parameters')]
        else:
            masses, ratios, params = initial(types, rng, restarts)
        order = sorted(PARTITIONS[k], key=lambda p: (len(p) not in (1, k), len(p)))
        value, active, complete = Point(types, masses, ratios, params).evaluate(order, counts, deadline=deadline)
        if not complete:
            break
        if types not in best or value > best[types]['upper_value']:
            best[types] = {'types': list(types), 'masses': masses[:], 'ratios': ratios[:],
                           'parameters': params[:], 'upper_value': value}
        order.remove(active)
        order.insert(0, active)
        finished = True
        for step in range(360):
            if time.process_time() >= deadline:
                finished = False
                break
            mm, rr, ff = masses[:], ratios[:], params[:]
            scale = .06 * (.00001 / .06) ** ((step % 180) / 179)
            category = rng.randrange(5)
            if category < 3:
                i, j = rng.sample(range(k + 3), 2)
                lower, upper = 1e-5 - mm[i], mm[j] - 1e-5
                assert lower <= upper + 1e-14
                delta = max(lower, min(upper, rng.uniform(-scale, scale)))
                mm[i] += delta
                mm[j] -= delta
            elif category == 3:
                i = rng.randrange(k)
                rr[i] = min(1., max(1e-5, rr[i] + rng.uniform(-2 * scale, 2 * scale)))
            else:
                i = rng.randrange(len(ff))
                ff[i] = min(1., max(-1., ff[i] + rng.uniform(-4 * scale, 4 * scale)))
                if rng.random() < .04:
                    ff[i] *= -1
            proposed, witness, complete = Point(types, mm, rr, ff).evaluate(order, counts, cutoff=value, deadline=deadline)
            family['proposals'] += 1
            counts['proposals'] += 1
            if witness is None:
                finished = False
                break
            order.remove(witness)
            order.insert(0, witness)
            if not complete:
                continue
            assert proposed > value
            masses, ratios, params, value = mm, rr, ff, proposed
            counts['accepted_proposals'] += 1
            if value > best[types]['upper_value']:
                best[types] = {'types': list(types), 'masses': masses[:], 'ratios': ratios[:],
                               'parameters': params[:], 'upper_value': value}
        family['completed'] += int(finished)
        restarts += 1
        if not finished:
            break
    search_cpu = time.process_time() - search_start
    winners = [max((r for r in best.values() if len(r['types']) == k), key=lambda r: r['upper_value'])
               for k in (5, 6, 7, 8) if any(len(r['types']) == k for r in best.values())]
    exact = [BASE.verify(*BASE.rationalize(row)) for row in winners]
    result = {'scope': 'Bounded continuous search with complete partition evaluation only for accepted points',
              'seed': 973041, 'calibration': calibration, 'counter': dict(counts),
              'possible_type_supports': len(families), 'started_type_supports': len(per_family),
              'fully_evaluated_type_supports': len(best), 'per_family_count': per_family,
              'floating_winners': winners, 'exact_winners': exact,
              'positive_exact_count': sum(r['positive_relaxation_gap'] for r in exact),
              'source_sha256': {name: hashlib.sha256((HERE / name).read_bytes()).hexdigest() for name in
                                ('adjacent-partition-large.py', 'adjacent-partition-probe.py',
                                 'adjacent-flow-obstacle-check.py', 'adjacent-type-energy-check.py')},
              'search_cpu_seconds': search_cpu, 'cpu_seconds': time.process_time() - start,
              'wall_seconds': time.monotonic() - wall,
              'peak_rss_bytes': resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}
    args.output.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({k: v for k, v in result.items() if k not in
                     ('floating_winners', 'exact_winners', 'per_family_count', 'source_sha256')}, indent=2), flush=True)


if __name__ == '__main__':
    main()
