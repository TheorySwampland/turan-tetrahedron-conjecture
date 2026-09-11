#!/usr/bin/env python3
"""Bounded standard-library proposal search in the reviewed type relaxation."""

import argparse
from itertools import combinations
import json
from math import sqrt
from pathlib import Path
from random import Random
import time


def evaluate(types, masses, ratios, parameters):
    x, y, z = masses[:3]
    h = masses[3:]
    q = [a * a * v for a, v in zip(h, ratios)]
    k = len(h)
    flows = [[0.0] * k for _ in range(k)]
    for parameter, (i, j) in zip(parameters, combinations(range(k), 2)):
        half = (1 - sqrt(max(0, 2 * ratios[i] * ratios[j] - 1))) / 2
        fraction = half * (parameter + 1) if parameter < 0 else 1 - half + half * parameter
        flows[i][j] = h[i] * h[j] * fraction
        flows[j][i] = h[i] * h[j] - flows[i][j]
    p = [sum(h[j] for j, sigma in enumerate(types) if sigma >> (2 - i) & 1)
         for i in range(3)]
    core_r = (x + y + z) ** 3 - 3 * y * z * (2 * x + y + z)
    core_e = x * p[0] ** 2 + y * (z + p[1]) ** 2 + z * p[2] ** 2
    penalty = 6 * min(x * y * z, min(x * y, x * z, y * z) *
                      (h[types.index(5)] if 5 in types else 0))
    bound = 0.0
    for i, sigma in enumerate(types):
        ell = sum(w for j, w in enumerate((x, y, z)) if not (sigma >> (2 - j) & 1))
        outgoing = sum(flows[i])
        other = [j for j in range(k) if j != i]
        ext_h = sum(h[j] for j in other)
        ext_q = sum(q[j] for j in other)
        L = h[i] * ell + (h[i] * h[i] - q[i]) / 2 + outgoing
        M = max(q[i] * q[i] / h[i], (3 * h[i] * q[i] - h[i] ** 3) / 2)
        I = max(4 * h[i] ** 3 / 9, M + 3 * (h[i] * h[i] - q[i]) ** 2 / (4 * h[i]))
        individual = sum(max(flows[i][j] ** 2 / h[i],
                             h[j] * flows[i][j] - h[i] * (h[j] ** 2 - q[j]) / 2)
                         for j in other)
        psi = max(outgoing * outgoing / h[i],
                  ext_h * outgoing - h[i] * (ext_h * ext_h - ext_q) / 2,
                  individual)
        gamma = 3 * max(0, outgoing * outgoing / ext_h - ext_h * q[i]) if ext_h else 0
        bound += max(M + 3 * L * L / h[i],
                     I + 3 * h[i] * ell * ell + 3 * ell * (h[i] * h[i] - q[i])
                     + 6 * ell * outgoing + 3 * psi + gamma)
    return 1 - core_r - 3 * core_e - penalty - bound, q, flows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--cpu-seconds', type=float, default=14)
    parser.add_argument('--seed', type=int, default=732991)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    rng = Random(args.seed)
    started = time.process_time()
    families = [types for k in (1, 2, 3) for types in combinations(range(8), k)]
    best = {}
    evaluations = 0
    restarts = 0
    while time.process_time() - started < args.cpu_seconds:
        types = families[restarts % len(families)]
        k = len(types)
        old = best.get(types)
        if old and rng.random() < 0.7:
            masses, ratios, parameters = [list(old[key]) for key in ('masses', 'ratios', 'parameters')]
        else:
            masses = [rng.random() ** 2 + 0.001 for _ in range(3 + k)]
            total = sum(masses)
            masses = [w / total for w in masses]
            ratios = [rng.choice((1.0, 0.5, 1 / 3, rng.random())) for _ in range(k)]
            parameters = [rng.choice((-1.0, 1.0)) for _ in combinations(range(k), 2)]
        value, _, _ = evaluate(types, masses, ratios, parameters)
        evaluations += 1
        for step in range(900):
            scale = 0.1 * (0.0001 / 0.1) ** ((step % 300) / 299)
            mm, qq, ff = list(masses), list(ratios), list(parameters)
            category = rng.randrange(5)
            if category < 3:
                i, j = rng.sample(range(3 + k), 2)
                change = rng.uniform(-scale, scale)
                change = max(0.00001 - mm[i], min(mm[j] - 0.00001, change))
                mm[i] += change
                mm[j] -= change
            elif category == 3:
                i = rng.randrange(k)
                qq[i] = max(0.00001, min(1, qq[i] + rng.uniform(-2 * scale, 2 * scale)))
            elif ff:
                i = rng.randrange(len(ff))
                ff[i] = max(-1, min(1, ff[i] + rng.uniform(-4 * scale, 4 * scale)))
                if rng.random() < 0.04:
                    ff[i] *= -1
            candidate, _, _ = evaluate(types, mm, qq, ff)
            evaluations += 1
            if candidate > value:
                masses, ratios, parameters, value = mm, qq, ff, candidate
            if types not in best or value > best[types]['upper_value']:
                best[types] = dict(types=list(types), masses=list(masses), ratios=list(ratios),
                                   parameters=list(parameters), upper_value=value)
            if evaluations % 256 == 0 and time.process_time() - started >= args.cpu_seconds:
                break
        restarts += 1
    winners = sorted(best.values(), key=lambda row: row['upper_value'], reverse=True)
    for row in winners[:12]:
        _, row['moments'], row['flows'] = evaluate(row['types'], row['masses'],
                                                  row['ratios'], row['parameters'])
    result = {'seed': args.seed, 'cpu_seconds': time.process_time() - started,
              'evaluations': evaluations, 'restarts': restarts,
              'family_count': len(best), 'winner': winners[:12],
              'scope': 'Floating proposals only; no exact certificate claimed.'}
    data = json.dumps(result, indent=2) + '\n'
    if args.output:
        args.output.write_text(data)
    print(data)


if __name__ == '__main__':
    main()
