"""Exact gradient and transfer checks for a local designated-arc exclusion."""

from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path
import random
import resource
import sys
import time

HERE = Path(__file__).resolve().parent
RADIUS = F(1, 30)


def score(weights, arcs):
    return [sum(weights[j] for j in range(len(weights)) if (i, j) in arcs)
            for i in range(len(weights))]


def energy(weights, arcs):
    return sum(w ** 3 + 3 * w * d ** 2 for w, d in zip(weights, score(weights, arcs)))


def gradient(weights, arcs):
    scores = score(weights, arcs)
    return [3 * weights[i] ** 2 + 3 * scores[i] ** 2
            + 6 * sum(weights[k] * scores[k] for k in range(len(weights)) if (k, i) in arcs)
            for i in range(len(weights))]


def hessian(weights, arcs):
    scores = score(weights, arcs)
    n = len(weights)
    rows = []
    for i in range(n):
        row = []
        for j in range(n):
            if i == j:
                value = 6 * (weights[i] + sum(weights[k] for k in range(n) if (k, i) in arcs))
            else:
                source = i if (i, j) in arcs else j
                value = 6 * (scores[source] + sum(weights[k] for k in range(n)
                                                  if (k, i) in arcs and (k, j) in arcs))
            row.append(value)
        rows.append(row)
    return rows


def distance(weights, base):
    return sum(abs(w - v) for w, v in zip(weights, base))


def objective(weights, arcs, mark, target):
    s, z = weights[mark], weights[target]
    p = score(weights, arcs)[mark] - z
    return sum(weights) ** 3 - energy(weights, arcs) + 3 * z * (p ** 2 - max(p - s, F(0)) ** 2)


def transfer_path(weights, arcs, mark, target, counts):
    weights = list(weights)
    base = [F(1, 3)] * 3 + [F(0)] * (len(weights) - 3)
    initial = objective(weights, arcs, mark, target)
    while True:
        s, z = weights[mark], weights[target]
        scores = score(weights, arcs)
        p = scores[mark] - z
        if not (0 < p < s and z > 0):
            assert objective(weights, arcs, mark, target) <= F(5, 9)
            counts['closed_boundary_endpoints'] += 1
            break
        donors = [i for i in range(3, len(weights)) if weights[i] > 0 and i != target]
        if not donors:
            assert sum(w > 0 for w in weights) <= 4
            assert objective(weights, arcs, mark, target) <= F(5, 9)
            counts['small_support_endpoints'] += 1
            break
        i, j = donors[0], counts['transfer_steps'] % 3
        eta = distance(weights, base)
        g = gradient(weights, arcs)
        alpha = [int((mark, k) in arcs and k != target) for k in range(len(weights))]
        gain_gradient = [3 * p ** 2 * int(k == target) + 6 * z * p * alpha[k]
                         for k in range(len(weights))]
        assert g[i] - g[j] >= F(1, 3) - 6 * eta
        assert abs(gain_gradient[i] - gain_gradient[j]) <= 3 * eta
        derivative = g[i] - g[j] + gain_gradient[j] - gain_gradient[i]
        assert derivative >= F(1, 3) - 9 * eta >= F(1, 30)
        end = weights[i]
        dp = alpha[j] - alpha[i]
        ds = int(j == mark) - int(i == mark)
        for intercept, slope in ((p, dp), (s - p, ds - dp)):
            if slope < 0:
                end = min(end, -intercept / slope)
        assert end > 0
        previous = objective(weights, arcs, mark, target)
        weights[i] -= end
        weights[j] += end
        assert sum(weights) == 1 and min(weights) >= 0
        assert distance(weights, base) <= eta <= RADIUS
        assert objective(weights, arcs, mark, target) >= previous + end / 30
        counts['transfer_steps'] += 1
    assert initial <= objective(weights, arcs, mark, target) <= F(5, 9)
    counts['designated_arc_paths'] += 1


def fixtures():
    counts = Counter()
    rng = random.Random(20260912031)
    for n in range(4, 9):
        base = [F(1, 3)] * 3 + [F(0)] * (n - 3)
        for code in range(8):
            arcs = {(0, 1), (1, 2), (2, 0)}
            for i, j in combinations(range(n), 2):
                if j < 3:
                    continue
                arcs.add((i, j) if rng.randrange(2) else (j, i))
            g0 = gradient(base, arcs)
            assert g0[:3] == [F(4, 3)] * 3
            for i in range(3, n):
                k = sum((i, j) in arcs for j in range(3))
                assert g0[i] == F(k * k - 2 * k + 6, 3) >= F(5, 3)
                counts['baseline_outside_patterns'] += 1
            for profile in range(2):
                outside_total = n - 3 if profile == 0 else 100
                a, b = divmod(outside_total, n - 3)
                integers = [2000 - outside_total, 2000, 2000] + [a + int(i < b) for i in range(n - 3)]
                weights = [F(w, 6000) for w in integers]
                eta = distance(weights, base)
                assert eta <= RADIUS
                assert sum(weights[3:]) <= eta / 2
                g = gradient(weights, arcs)
                assert all(abs(a - b) <= 3 * eta for a, b in zip(g, g0))
                for point in (base, weights, [(a + b) / 2 for a, b in zip(base, weights)]):
                    h = hessian(point, arcs)
                    assert all(0 <= value <= 6 for row in h for value in row)
                    assert all(h[i][j] == h[j][i] for i in range(n) for j in range(n))
                    counts['hessian_point_checks'] += 1
                # Independent cubic finite difference for the energy gradient.
                step = F(1, 100000)
                values = []
                for multiple in range(4):
                    changed = list(weights)
                    changed[0] += multiple * step
                    changed[3] -= multiple * step
                    assert min(changed) >= 0
                    values.append(energy(changed, arcs))
                exact_derivative = (-11 * values[0] + 18 * values[1] - 9 * values[2] + 2 * values[3]) / (6 * step)
                assert exact_derivative == g[0] - g[3]
                counts['gradient_finite_difference_checks'] += 1
                for mark, target in sorted(arcs):
                    assert objective(weights, arcs, mark, target) <= F(5, 9)
                    transfer_path(weights, arcs, mark, target, counts)
                counts['actual_tournament_fixtures'] += 1
    return dict(counts)


def retained_distances():
    record = json.loads((HERE / 'two-mark-search-result.json').read_text())
    answer = {}
    for name, row in record['records'].items():
        weights = [F(w, sum(row['weights'])) for w in row['weights']]
        arcs = set(map(tuple, row['arcs']))
        candidates = []
        for cycle in combinations(range(len(weights)), 3):
            if all(sum((i, j) in arcs for j in cycle if j != i) == 1 for i in cycle):
                base = [F(1, 3) if i in cycle else F(0) for i in range(len(weights))]
                candidates.append((distance(weights, base), cycle))
        if candidates:
            eta, cycle = min(candidates)
            answer[name] = {'minimum_l1_distance': str(eta), 'cycle': cycle, 'inside_proved_radius': eta <= RADIUS}
        else:
            answer[name] = {'minimum_l1_distance': None, 'cycle': None, 'inside_proved_radius': False}
    return answer


def main():
    resource.setrlimit(resource.RLIMIT_CPU, (10, 10))
    started = time.process_time()
    result = {'status': 'PASS', 'radius': str(RADIUS), 'counter': fixtures(),
              'retained_search_distance': retained_distances(),
              'scope': 'Exact checks of an analytic local theorem, plus read-only classification of saved search points; no new search',
              'source_sha256': {name: sha256((HERE / name).read_bytes()).hexdigest() for name in
                                ('two-mark-local-check.py', 'two-mark-search-result.json')},
              'cpu_seconds': time.process_time() - started,
              'peak_rss_bytes': resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}
    if sys.platform != 'darwin':
        result['peak_rss_bytes'] *= 1024
    assert result['peak_rss_bytes'] < 200000000
    Path(__file__).with_name('two-mark-local-result.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
