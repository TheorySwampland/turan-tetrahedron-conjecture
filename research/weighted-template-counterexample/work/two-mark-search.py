"""Bounded exact search for the two-mark tournament gap; standard library only."""

from collections import Counter
from fractions import Fraction
import hashlib
from itertools import combinations, combinations_with_replacement
import json
from math import isqrt
from pathlib import Path
import random
import resource
import time

HERE = Path(__file__).resolve().parent
TOTAL = 720
SEED = 20260912027
MAX_RESTARTS = 384
MOVES_PER_RESTART = 512
SEARCH_CPU_LIMIT = 20.0
SEARCH_WALL_LIMIT = 45.0


def energy(weights, rows):
    scores = [sum(w for j, w in enumerate(weights) if row >> j & 1) for row in rows]
    S = sum(w**3 + 3*w*d*d for w, d in zip(weights, scores))
    return scores, S


def best_pair(weights, rows, scores, S):
    common = 9*S - 4*sum(weights)**3
    best = None
    for m, s in enumerate(weights):
        for c, z in enumerate(weights):
            if rows[m] >> c & 1:
                p = scores[m] - z
                if 0 < p < s:
                    point = (common - 27*z*p*p, m, c)
                    if best is None or point < best:
                        best = point
    return best


def flip(weights, rows, scores, S, a, b):
    if not rows[a] >> b & 1:
        a, b = b, a
    wa, wb = weights[a], weights[b]
    delta = wa*wb*(2*(scores[b] - scores[a]) + wa + wb)
    rows[a] ^= 1 << b
    rows[b] ^= 1 << a
    scores[a] -= wb
    scores[b] += wa
    return S + 3*delta


def coefficient(weights, rows, scores, S, mark, target, a, b):
    n = len(weights)
    eta = [int(j == a) - int(j == b) for j in range(n)]
    eps = [((row >> a) & 1) - ((row >> b) & 1) for row in rows]
    E1 = sum(e*d*d + 2*w*d*f for w, d, e, f in zip(weights, scores, eta, eps))
    E2 = sum(2*e*d*f + w*f*f for w, d, e, f in zip(weights, scores, eta, eps))
    E3 = sum(e*f*f for e, f in zip(eta, eps))
    z, s = weights[target], weights[mark]
    p = scores[mark] - z
    k, u = eps[mark] - eta[target], eta[target]
    poly = [9*S - 4*sum(weights)**3 - 27*z*p*p,
            27*(weights[a]**2 - weights[b]**2 + E1 - u*p*p - 2*z*p*k),
            27*(weights[a] + weights[b] + E2 - 2*u*p*k - z*k*k),
            27*(E3 - u*k*k)]
    lo, hi = 1 - weights[a], weights[b] - 1
    for alpha, beta in ((p, k), (s-p, eta[mark]-k)):
        if beta > 0:
            lo = max(lo, -((alpha-1)//beta))
        elif beta < 0:
            hi = min(hi, (1-alpha)//beta)
        else:
            assert alpha >= 1
    assert lo <= 0 <= hi
    return poly, lo, hi


def evaluate(poly, t):
    c0, c1, c2, c3 = poly
    return ((c3*t + c2)*t + c1)*t + c0


def integer_minimum(poly, lo, hi):
    _, c, b, a = poly
    candidates = {lo, hi, 0}
    centers = []
    if a:
        discriminant = b*b - 3*a*c
        if discriminant >= 0:
            root = isqrt(discriminant)
            centers = [(-b-root)//(3*a), (-b+root)//(3*a)]
    elif b:
        centers = [-c//(2*b)]
    for center in centers:
        candidates.update(range(center-2, center+3))
    return min((evaluate(poly, t), abs(t), t) for t in candidates if lo <= t <= hi)[2]


def coordinate(weights, rows, scores, S, best, a, b):
    poly, lo, hi = coefficient(weights, rows, scores, S, best[1], best[2], a, b)
    t = integer_minimum(poly, lo, hi)
    changed = weights.copy()
    changed[a] += t
    changed[b] -= t
    ds, newS = energy(changed, rows)
    selected = best_pair(changed, rows, ds, newS)
    assert selected is not None and selected[0] <= evaluate(poly, t) <= best[0]
    return changed, ds, newS, selected, t


def orientation(n, rng):
    rows = [0]*n
    for a, b in combinations(range(n), 2):
        if rng.randrange(2):
            a, b = b, a
        rows[a] |= 1 << b
    return rows


def direct_arc(rows, a, b):
    rows[a] |= 1 << b
    rows[b] &= ~(1 << a)


def seed_state(n, regime, rng):
    rows = orientation(n, rng)
    if regime == 0:
        major, rem = divmod(TOTAL - (n-3), 3)
        weights = [major + int(j < rem) for j in range(3)] + [1]*(n-3)
        for a, b in ((0, 1), (1, 2), (2, 0), (0, 3)):
            direct_arc(rows, a, b)
    elif regime == 1:
        mass, rem = divmod(360, n-2)
        weights = [240, 120] + [mass + int(j < rem) for j in range(n-2)]
        direct_arc(rows, 0, 1)
        for j in range(2, n):
            direct_arc(rows, 0, j) if j == 2 else direct_arc(rows, j, 0)
    else:
        cuts = [0] + sorted(rng.sample(range(1, TOTAL), n-1)) + [TOTAL]
        weights = [cuts[j+1] - cuts[j] for j in range(n)]
    scores, S = energy(weights, rows)
    best = best_pair(weights, rows, scores, S)
    if best is None:
        replacement, _ = seed_state(n, 1, rng)
        return replacement, True
    return (weights, rows, scores, S, best), False


def convert(weights, rows, best):
    H, m, c = best
    scores, S = energy(weights, rows)
    s, z = weights[m], weights[c]
    p = scores[m] - z
    assert rows[m] >> c & 1 and 0 < p < s
    tail = [i for i in range(len(weights)) if i not in (m, c)]
    newweights = [p, s-p, z] + [weights[j] for j in tail]
    index = {j: k+3 for k, j in enumerate(tail)}
    arcs = {(1, 2)}
    for j in tail:
        for new, old in ((0, m), (1, m), (2, c)):
            arcs.add((new, index[j]) if rows[old] >> j & 1 else (index[j], new))
    for i, j in combinations(tail, 2):
        arcs.add((index[i], index[j]) if rows[i] >> j & 1 else (index[j], index[i]))
    n, N = len(newweights), sum(newweights)
    edges = {tuple(sorted((i, i, j))) for i, j in arcs}
    edges |= {e for e in combinations(range(n), 3)
              if all(sum((i, j) in arcs for j in e if i != j) < 2 for i in e)}
    K = sum((6 if len(set(e)) == 3 else 3)*newweights[e[0]]*newweights[e[1]]*newweights[e[2]]
            for e in edges)
    count = 0
    for four in combinations_with_replacement(range(n), 4):
        assert any(four[:j] + four[j+1:] not in edges for j in range(4)), four
        count += 1
    assert N == sum(weights) and min(newweights) > 0
    assert K == N**3 - S + 3*z*p*p
    assert 9*K - 5*N**3 == -H
    return {'weights': newweights, 'arcs': sorted(arcs), 'edges': sorted(edges),
            'N': N, 'K': K, 'density': str(Fraction(K, N**3)), 'margin': -H,
            'valid': True, 'four_multiset_count': count}


def calibration():
    started = time.process_time()
    rng = random.Random(SEED-1)
    counts = Counter()
    # Exhaust each feasible coordinate, independently recomputing scores and energy.
    for n in range(3, 7):
        for _ in range(18):
            weights = [rng.randrange(1, 8) for _ in range(n)]
            rows = orientation(n, rng)
            scores, S = energy(weights, rows)
            for a, b in combinations(range(n), 2):
                rr, dd = rows.copy(), scores.copy()
                newS = flip(weights, rr, dd, S, a, b)
                assert (dd, newS) == energy(weights, rr)
                counts['arc_flip'] += 1
            for m in range(n):
                for c in range(n):
                    p = scores[m]-weights[c]
                    if not (rows[m] >> c & 1 and 0 < p < weights[m]):
                        continue
                    fixed = (9*S-4*sum(weights)**3-27*weights[c]*p*p, m, c)
                    convert(weights, rows, fixed)
                    counts['conversion'] += 1
                    for a, b in combinations(range(n), 2):
                        poly, lo, hi = coefficient(weights, rows, scores, S, m, c, a, b)
                        brute = []
                        for t in range(lo, hi+1):
                            ww = weights.copy()
                            ww[a] += t
                            ww[b] -= t
                            ds, ss = energy(ww, rows)
                            pp = ds[m]-ww[c]
                            direct = 9*ss-4*sum(ww)**3-27*ww[c]*pp*pp
                            assert 0 < pp < ww[m] and direct == evaluate(poly, t)
                            brute.append(direct)
                            counts['coordinate_point'] += 1
                        assert evaluate(poly, integer_minimum(poly, lo, hi)) == min(brute)
                        counts['coordinate_line'] += 1
    # General cubic cases include nonzero diagonal terms and both leading signs.
    for _ in range(300):
        poly = [rng.randrange(-20, 21) for _ in range(4)]
        lo, hi = -rng.randrange(1, 30), rng.randrange(1, 30)
        assert evaluate(poly, integer_minimum(poly, lo, hi)) == min(evaluate(poly, t) for t in range(lo, hi+1))
        counts['artificial_cubic'] += 1
    return {'passed': True, 'counts': dict(counts), 'cpu_seconds': time.process_time()-started}


def main():
    process_started, wall_started = time.process_time(), time.monotonic()
    checked = calibration()
    assert checked['cpu_seconds'] < 3.0
    print(json.dumps({'calibration': checked}), flush=True)
    rng = random.Random(SEED)
    campaign_started, campaign_wall = time.process_time(), time.monotonic()
    counts = Counter()
    coverage = []
    records = {}
    stopped = None

    def remember(state, restart, step, regime):
        weights, rows, scores, S, best = state
        n = len(weights)
        categories = [f'best_{n}']
        if min(weights) >= TOTAL//(4*n):
            categories.append(f'distributed_{n}')
        for category in categories:
            if category not in records or best[0] < records[category]['gap_H']:
                records[category] = {'gap_H': best[0], 'weights': weights.copy(),
                                     'rows': rows.copy(), 'mark': best[1], 'target': best[2],
                                     'restart': restart, 'step': step, 'regime': regime}

    for restart in range(MAX_RESTARTS):
        n, regime = 7 + restart % 6, (restart//6) % 3
        state, fallback = seed_state(n, regime, rng)
        row = {'restart': restart, 'n': n, 'regime': regime, 'fallback_to_heavy': fallback,
               'moves': 0, 'accepted': 0, 'completed': False}
        coverage.append(row)
        remember(state, restart, -1, regime)
        pairs = list(combinations(range(n), 2))
        for step in range(MOVES_PER_RESTART):
            if time.process_time()-campaign_started >= SEARCH_CPU_LIMIT:
                stopped = 'cpu_limit'
                break
            if time.monotonic()-campaign_wall >= SEARCH_WALL_LIMIT:
                stopped = 'wall_limit'
                break
            weights, rows, scores, S, best = state
            if rng.randrange(2):
                a, b = rng.choice(pairs)
                ww, ds, ss, selected, t = coordinate(weights, rows, scores, S, best, a, b)
                proposed = (ww, rows, ds, ss, selected)
                counts['coordinate_move'] += 1
                counts['coordinate_noop'] += int(t == 0)
            else:
                rr, ds, ss = rows.copy(), scores.copy(), S
                flips = 1 if rng.randrange(10) else 2 + rng.randrange(2)
                for a, b in rng.sample(pairs, flips):
                    ss = flip(weights, rr, ds, ss, a, b)
                selected = best_pair(weights, rr, ds, ss)
                proposed = (weights, rr, ds, ss, selected)
                counts[f'arc_move_{flips}'] += 1
            counts['proposals'] += 1
            row['moves'] += 1
            if selected is None:
                counts['ineligible_proposal'] += 1
                continue
            delta = selected[0]-best[0]
            temperature = TOTAL**3*(MOVES_PER_RESTART-step)//(400*MOVES_PER_RESTART)
            accept = delta <= 0 or rng.randrange(temperature+delta) < temperature
            if accept:
                state = proposed
                counts['accepted'] += 1
                counts['accepted_worse'] += int(delta > 0)
                row['accepted'] += 1
                remember(state, restart, step, regime)
                if selected[0] < 0:
                    verified = convert(proposed[0], proposed[1], selected)
                    print(json.dumps({'strict_candidate': {'weights': proposed[0], 'rows': proposed[1],
                                                           'best': selected, 'template': verified}}), flush=True)
                    stopped = 'strict_counterexample'
                    break
        if stopped:
            break
        row['completed'] = True
    campaign_cpu = time.process_time()-campaign_started
    campaign_elapsed = time.monotonic()-campaign_wall
    # Recompute all final saved data after the numerical campaign has stopped.
    four_count = 0
    for category, point in records.items():
        w, rows = point['weights'], point['rows']
        scores, S = energy(w, rows)
        best = best_pair(w, rows, scores, S)
        assert best == (point['gap_H'], point['mark'], point['target'])
        point['scores'] = scores
        point['energy_S'] = S
        point['normalized_H'] = str(Fraction(point['gap_H'], TOTAL**3))
        point['p'] = scores[point['mark']]-w[point['target']]
        point['arcs'] = [(i, j) for i in range(len(w)) for j in range(len(w)) if rows[i] >> j & 1]
        point['template'] = convert(w, rows, best)
        four_count += point['template']['four_multiset_count']
        if category.startswith('distributed'):
            assert min(w) >= TOTAL//(4*len(w))
    result = {'passed': True, 'counterexample_found': any(p['gap_H'] < 0 for p in records.values()),
              'seed': SEED, 'integer_total': TOTAL, 'size_range': [7, 12],
              'planned_restarts': MAX_RESTARTS, 'moves_per_restart': MOVES_PER_RESTART,
              'started_restarts': len(coverage), 'completed_restarts': sum(r['completed'] for r in coverage),
              'completed_six_size_rounds': sum(r['completed'] for r in coverage)//6,
              'stop_reason': stopped or 'planned_work_completed', 'counts': dict(counts),
              'coverage': coverage, 'calibration': checked, 'records': records,
              'distributed_rule': 'every weight >= floor(720/(4*n))',
              'exact_saved_four_multiset_count': four_count,
              'search_cpu_seconds': campaign_cpu, 'search_wall_seconds': campaign_elapsed,
              'cpu_seconds': time.process_time()-process_started,
              'wall_seconds': time.monotonic()-wall_started,
              'peak_rss_bytes': resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
              'source_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              'resource_snapshot': {'logical_cpu': 8, 'physical_gib': 24, 'parent_load': 4.2,
                                    'local_uptime_load': [3.96, 3.99, 4.10],
                                    'local_ps_and_sysctl': 'sandbox denied; no escalation'}}
    assert result['cpu_seconds'] < 24.0
    (HERE/'two-mark-search-result.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps({k: v for k, v in result.items() if k not in ('records', 'coverage')}, indent=2), flush=True)


if __name__ == '__main__':
    main()
