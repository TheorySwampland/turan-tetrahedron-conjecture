#!/usr/bin/env python3
"""Exact rational certificates for the heavy-part score-box upper bound."""

from __future__ import annotations

import argparse
from fractions import Fraction as F
import hashlib
from itertools import combinations
import json
from pathlib import Path

from missing_pair_search import MissingSpace
from template import inspect


def clip_minimum(weights, lower, upper, target):
    """Return a rational minimizer and verify its global quadratic certificate."""
    points = sorted(set(lower + upper))
    if all(lo == hi for lo, hi in zip(lower, upper)):
        values = list(lower)
        assert sum(w * d for w, d in zip(weights, values)) == target
        return F(0), values, sum(w * d * d for w, d in zip(weights, values))
    for left, right in zip(points, points[1:]):
        midpoint = (left + right) / 2
        fixed = F(0)
        free = F(0)
        for mass, lo, hi in zip(weights, lower, upper):
            if midpoint <= lo:
                fixed += mass * lo
            elif midpoint >= hi:
                fixed += mass * hi
            else:
                free += mass
        if free:
            lam = (target - fixed) / free
            if not left <= lam <= right:
                continue
        elif fixed == target:
            lam = midpoint
        else:
            continue
        values = [min(hi, max(lo, lam)) for lo, hi in zip(lower, upper)]
        assert sum(w * d for w, d in zip(weights, values)) == target
        energy = sum(w * d * d for w, d in zip(weights, values))
        # Each value minimizes (d-lambda)^2 on its interval. The weighted
        # linear term is fixed by the target, certifying global minimality.
        dual = 2 * lam * target + sum(
            w * (d * d - 2 * lam * d) for w, d in zip(weights, values))
        assert dual == energy
        return lam, values, energy
    raise AssertionError('No feasible clipped-score certificate found.')


def bound(certificate):
    checked = inspect(certificate)
    assert checked['valid']
    z = certificate['weights']
    assert min(z) > 0
    total = sum(z)
    w = [F(x, total) for x in z]
    arcs = set()
    for a, b, c in certificate['edges']:
        if a == b:
            arcs.add((a, c))
        elif b == c:
            arcs.add((b, a))
    missing = [(a, b) for a, b in combinations(range(len(z)), 2)
               if (a, b) not in arcs and (b, a) not in arcs]
    assert all(sum(v in p for p in missing) <= 1 for v in range(len(z)))
    covered = {i for p in missing for i in p}
    parts = missing + [(i,) for i in range(len(z)) if i not in covered]
    mass = [sum(w[i] for i in p) for p in parts]
    heavy = [p for p, s in zip(parts, mass) if s > F(1, 3)]
    assert len(heavy) == 2
    first, second = heavy
    a, b = (sum(w[i] for i in p) for p in heavy)
    c = 1 - a - b
    labels = list(first + second)
    tail = [s for p, s in zip(parts, mass) if p not in heavy]
    delta = c * c - sum(s * s for s in tail)
    epsilon = c ** 3 - sum(s ** 3 for s in tail)
    assert 0 <= epsilon <= F(3, 2) * c * delta
    lower = [sum(w[j] for j in labels if (i, j) in arcs) for i in labels]
    upper = [lo + c for lo in lower]
    weights = [w[i] for i in labels]
    target = a * b + c * (a + b)
    if c:
        weights += [c]
        lower += [F(0)]
        upper += [a + b]
    lam, values, energy = clip_minimum(weights, lower, upper, target)
    if c:
        assert c < lam <= max(a, b)
        assert values[-1] == lam
    cycles = []
    penalty = F(0)
    heavy_penalty = F(0)
    for p, q in combinations(missing, 2):
        quad = p + q
        if all(sum((i, j) in arcs for j in quad if i != j) == 1 for i in quad):
            cost = 6 * min(
                w[quad[0]] * w[quad[1]] * w[quad[2]],
                w[quad[0]] * w[quad[1]] * w[quad[3]],
                w[quad[0]] * w[quad[2]] * w[quad[3]],
                w[quad[1]] * w[quad[2]] * w[quad[3]])
            penalty += cost
            if set(quad) == set(labels):
                heavy_penalty += cost
            cycles.append(list(quad))
    collapsed = 1 - a ** 3 - b ** 3 - c ** 3 - 3 * energy
    corrected = collapsed + epsilon - 3 * lam * delta - penalty
    exact_density = F(checked['K'], total ** 3)
    assert exact_density <= corrected <= collapsed - penalty
    # Independently keep the actual tail moment and its shifted interval.
    if c:
        actual_lower = lower[:-1] + [delta / (2 * c)]
        actual_upper = upper[:-1] + [a + b + delta / (2 * c)]
        direct_lam, direct_values, direct_energy = clip_minimum(
            weights, actual_lower, actual_upper, target + delta / 2)
    else:
        direct_lam, direct_values, direct_energy = lam, values, energy
    direct_bound = 1 - sum(s ** 3 for s in mass) - 3 * direct_energy - penalty
    assert exact_density <= direct_bound <= corrected
    return {
        'heavy_label_parts': [list(p) for p in heavy],
        'a_b_c': list(map(str, (a, b, c))),
        'delta': str(delta), 'epsilon': str(epsilon),
        'heavy_cross_outmasses': list(map(str, lower[:len(labels)])),
        'collapsed_lambda': str(lam), 'collapsed_scores': list(map(str, values)),
        'collapsed_energy': str(energy), 'cycle_penalty': str(penalty),
        'heavy_cycle_penalty': str(heavy_penalty), 'cycles': cycles,
        'collapsed_bound_with_heavy_cycle_only': str(collapsed - heavy_penalty),
        'collapsed_bound_with_all_cycles': str(collapsed - penalty),
        'collapsed_gap_below_five_ninths': str(F(5, 9) - collapsed + penalty),
        'bound_after_tail_correction': str(corrected),
        'direct_lambda': str(direct_lam), 'direct_scores': list(map(str, direct_values)),
        'direct_box_bound': str(direct_bound),
        'actual_density': str(exact_density),
        'full_multiset_checker': checked,
    }


def pair_obstruction():
    obj = MissingSpace(4, 'matching')
    arcs = {(0, 2), (2, 1), (1, 3), (3, 0)}
    cases = []
    for z in ([1, 3, 2, 2], [0, 4, 2, 2], [4, 0, 2, 2],
              [1, 3, 0, 4], [1, 3, 4, 0], [2, 2, 2, 2]):
        mask, k, _ = obj.best(arcs, z)
        certificate = obj.space.artifact(mask, z, 'fixed-pair-transfer-obstruction')
        checked = inspect(certificate)
        assert checked['valid'] and checked['K'] == k
        cases.append({'weights': z, 'density': str(F(k, 8 ** 3))})
    assert cases[0]['density'] == '63/128'
    assert all(F(case['density']) < F(63, 128) for case in cases[1:])
    # Check the cubic identity on a 4x4 rational interpolation grid.
    # The fixed deletion branch is polynomial of degree at most three
    # separately in x and u, so these 16 equalities prove the identity.
    _, _, removed = obj.best(arcs, [1, 3, 2, 2])
    assert removed == {(0, 2, 3)}
    triples = obj.saturated(arcs) - removed
    for i in range(4):
        for j in range(4):
            x, u = F(i, 8), F(j, 8)
            v = [x, F(1, 2) - x, u, F(1, 2) - u]
            density = 3 * sum(v[a] ** 2 * v[b] for a, b in arcs)
            density += 6 * sum(v[a] * v[b] * v[c] for a, b, c in triples)
            p, q = x - F(1, 8), u - F(1, 4)
            assert density == F(63, 128) - F(3, 2) * p * p - (F(3, 4) - 6 * p) * q * q
    return {'cases': cases, 'cubic_identity_interpolation_points': 16}


def moment_corollary():
    """Degree-four identity, certified by a 5x5 exact interpolation grid."""
    for i in range(5):
        for j in range(5):
            x, y = F(i, 24), F(j, 24)
            a, b, c = F(1, 3) + x, F(1, 3) + y, F(1, 3) - x - y
            mu = a * b + c * (a + b)
            s, p = x + y, x * y
            left = F(4, 9) - (a ** 3 + b ** 3 + c ** 3 + 3 * mu * mu)
            assert left == 3 * (p * s - (s * s - p) ** 2)
    assert F(3, 16) * F(1, 3) ** 3 * (4 - 9 * F(1, 3)) == F(1, 144)
    assert F(9, 16) - F(1, 144) == F(5, 9)
    return {'quartic_identity_interpolation_points': 25,
            'formal_saturation_bound': '9/16',
            'sufficient_total_cycle_penalty': '1/144'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    root = Path(__file__).resolve().parent
    source = root / 'matching_survivor-result.json'
    inputs = json.loads(source.read_text())
    cases = []
    for run in inputs['runs']:
        for label, certificate in (
            ('basic', run['best_screened_certificate']),
            ('post_cover_moment', run['best_beyond_post_cover_moment_bound']['certificate']),
        ):
            result = bound(certificate)
            assert F(result['collapsed_bound_with_all_cycles']) < F(5, 9)
            cases.append({'m': run['m'], 'incumbent': label, **result})
    result = {
        'source_sha256': {
            path.name: hashlib.sha256(path.read_bytes()).hexdigest()
            for path in (Path(__file__), source, root / 'missing_pair_search.py',
                         root / 'search.py', root / 'template.py')
        },
        'all_six_incumbents_excluded_by_exact_box_bound': True,
        'case': cases,
        'pair_transfer_obstruction': pair_obstruction(),
        'global_penalty_corollary': moment_corollary(),
        'universal_box_inequality_proved': False,
    }
    data = json.dumps(result, indent=2) + '\n'
    if args.output:
        args.output.write_text(data)
    print(data)


if __name__ == '__main__':
    main()
