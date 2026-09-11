#!/usr/bin/env python3
"""Bounded exact-score heuristic inside the surviving missing-matching region."""

from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction
from itertools import combinations
import json
import math
from pathlib import Path
import random
import time

from missing_pair_search import MissingSpace
from template import inspect


class StopSearch(Exception):
    pass


class Search:
    def __init__(self, m, q, seed):
        self.m, self.q = m, q
        self.rng = random.Random(seed)
        self.obj = MissingSpace(m, 'matching')
        self.parts = [(i, i + 1) for i in range(0, m, 2)]
        self.pairs = self.obj.pairs
        self.counter = Counter()
        self.best = None
        self.best_moment = None
        self.require_moment = False
        self.topology_cache = {}
        self.deadline = math.inf
        self.evaluation_limit = math.inf

    def topology(self, code):
        if code not in self.topology_cache:
            if len(self.topology_cache) >= 32768:
                self.topology_cache.clear()
            arcs = self.obj.arcs(code)
            out = [tuple(j for a, j in arcs if a == i) for i in range(self.m)]
            cycles = []
            for a, b in combinations(self.parts, 2):
                quad = tuple(a + b)
                if all(sum((i, j) in arcs for j in quad if j != i) == 1 for i in quad):
                    cycles.append(quad)
            self.topology_cache[code] = (out, tuple(cycles))
        return self.topology_cache[code]

    def evaluate(self, code, z):
        """Every call updates the best screened state, accepted or rejected."""
        if (self.counter['evaluations'] >= self.evaluation_limit or
            time.process_time() >= self.deadline):
            raise StopSearch
        assert min(z) >= 1 and sum(z) == self.q
        out, cycles = self.topology(code)
        masses = [sum(z[i] for i in p) for p in self.parts]
        scores = [sum(z[j] for j in out[i]) for i in range(self.m)]
        heavy = [i for i, mass in enumerate(masses) if 3 * mass > self.q]
        q2 = sum(s * s for s in masses)
        reason = None
        if len(heavy) != 2:
            reason = 'not_two_heavy_parts'
        elif 3 * q2 <= self.q ** 2:
            reason = 'small_part_second_moment'
        elif not cycles:
            reason = 'no_directed_four_cycle'
        else:
            a, b = heavy
            cross = masses[a] * masses[b]
            if (sum(z[i] * scores[i] for i in self.parts[a]) >= cross or
                sum(z[i] * scores[i] for i in self.parts[b]) >= cross):
                reason = 'heavy_part_mean_score_bound'
        r3 = sum(s ** 3 for s in masses)
        saturated = self.q ** 3 - r3
        saturated -= 3 * sum(z[i] * scores[i] ** 2 for i in range(self.m))
        penalty = 6 * sum(math.prod(z[i] for i in quad) // max(z[i] for i in quad)
                          for quad in cycles)
        k = saturated - penalty
        mu2 = (self.q ** 2 - q2) // 2
        upper_num = self.q ** 4 - self.q * r3 - 3 * mu2 ** 2 - self.q * penalty
        beyond_moment = reason is None and 9 * upper_num > 5 * self.q ** 4
        self.counter['evaluations'] += 1
        self.counter[reason or 'screen_passes'] += 1
        if reason is None and (self.best is None or k > self.best[0]):
            self.best = (k, code, tuple(z))
            self.counter['screened_incumbent_improvements'] += 1
        if beyond_moment:
            self.counter['post_cover_moment_screen_passes'] += 1
            if self.best_moment is None or k > self.best_moment[0]:
                self.best_moment = (k, code, tuple(z))
                self.counter['moment_survivor_improvements'] += 1
        return k, reason is None, beyond_moment

    def initialize(self):
        """Give the first two parts heavy mass and cross them by a directed C4."""
        while True:
            lo = self.q // 3 + 1
            tail_min = self.m - 4
            a = self.rng.randrange(lo, self.q - lo - tail_min + 1)
            b = self.rng.randrange(lo, self.q - a - tail_min + 1)
            rest = self.q - a - b
            raw = [self.rng.randrange(1, 101) for _ in self.parts[2:]]
            free = rest - 2 * len(raw)
            masses = [a, b] + [2 + free * t // sum(raw) for t in raw]
            for i in range(self.q - sum(masses)):
                masses[2 + i % len(raw)] += 1
            z = []
            for mass in masses:
                first = self.rng.randrange(1, mass)
                z.extend((first, mass - first))
            code = self.rng.randrange(1 << len(self.pairs))
            prescribed = {(0, 2), (2, 1), (1, 3), (3, 0)}
            for index, (i, j) in enumerate(self.pairs):
                if (i, j) in prescribed:
                    code &= ~(1 << index)
                elif (j, i) in prescribed:
                    code |= 1 << index
            k, passed, beyond_moment = self.evaluate(code, z)
            if passed and (not self.require_moment or beyond_moment):
                return code, z, k

    def proposal(self, code, z):
        new_z = list(z)
        mode = self.rng.randrange(10)
        if mode <= 3 or mode >= 8:
            flips = 1 if mode <= 2 else self.rng.choice((2, 3))
            for edge in self.rng.sample(range(len(self.pairs)), flips):
                code ^= 1 << edge
        if mode >= 4:
            i, j = self.rng.sample(range(self.m), 2)
            if new_z[j] > 1:
                scale = self.rng.choice((1, 3, 10, 30, 100, self.q))
                amount = self.rng.randrange(1, min(scale, new_z[j] - 1) + 1)
                new_z[i] += amount
                new_z[j] -= amount
        return code, new_z

    def polish(self, code, z, k):
        """Cubic coordinate proposals for a legal fixed cover, scored by exact cover."""
        space = self.obj.space
        for _ in range(2):
            changed = False
            order = list(combinations(range(self.m), 2))
            self.rng.shuffle(order)
            for i, j in order:
                mask, _, _ = self.obj.best(self.obj.arcs(code), z)
                active = set(space.selected(mask))
                affected = active & (space.incident[i] | space.incident[j])

                def local(x):
                    total = 0
                    for edge_index in affected:
                        edge = space.edges[edge_index]
                        term = 6 if len(set(edge)) == 3 else 3
                        for v in edge:
                            term *= z[v] + (x if v == i else -x if v == j else 0)
                        total += term
                    return total

                y0, yp, ym, y2 = (local(x) for x in (0, 1, -1, 2))
                cubic = (y2 - 3 * yp + 3 * y0 - ym) // 6
                quad = (yp + ym - 2 * y0) // 2
                linear = (yp - ym) // 2 - cubic
                lower, upper = 1 - z[i], z[j] - 1
                points = {lower, upper, 0}
                roots = []
                if cubic:
                    disc = 4 * quad * quad - 12 * cubic * linear
                    if disc >= 0:
                        root = math.sqrt(disc)
                        roots.extend(((-2 * quad + root) / (6 * cubic),
                                      (-2 * quad - root) / (6 * cubic)))
                elif quad:
                    roots.append(-linear / (2 * quad))
                # Add part-mass and changing-cover boundaries as useful proposals.
                for a, b in self.parts:
                    shift = int(i in (a, b)) - int(j in (a, b))
                    if shift:
                        roots.append((self.q / 3 - z[a] - z[b]) / shift)
                roots.extend((z[j] - z[i], (z[j] - z[i]) / 2))
                roots.extend(z[v] - z[i] for v in range(self.m) if v != i)
                roots.extend(z[j] - z[v] for v in range(self.m) if v != j)
                for root in roots:
                    if lower - 2 <= root <= upper + 2:
                        points.update(max(lower, min(upper, t))
                                      for t in range(math.floor(root) - 1, math.floor(root) + 3))
                best = (k, z)
                for amount in points:
                    new_z = list(z)
                    new_z[i] += amount
                    new_z[j] -= amount
                    new_k, passed, beyond_moment = self.evaluate(code, new_z)
                    if (passed and (not self.require_moment or beyond_moment)
                        and new_k > best[0]):
                        best = new_k, new_z
                if best[0] > k:
                    k, z = best
                    changed = True
            if not changed:
                break
        return code, z, k

    def artifact(self, state=None):
        k, code, z = state or self.best
        arcs = self.obj.arcs(code)
        mask, direct, deleted = self.obj.best(arcs, z)
        assert k == direct
        certificate = self.obj.space.artifact(mask, list(z), 'matching-survivor')
        checked = inspect(certificate)
        assert checked['valid'] and checked['K'] == k
        out, cycles = self.topology(code)
        masses = [sum(z[i] for i in p) for p in self.parts]
        scores = [sum(z[j] for j in out[i]) for i in range(self.m)]
        part_scores = [sum(z[i] * scores[i] for i in p) for p in self.parts]
        q2 = sum(s * s for s in masses)
        r3 = sum(s ** 3 for s in masses)
        mu2 = (self.q ** 2 - q2) // 2
        penalty = 6 * sum(math.prod(z[i] for i in e) for e in deleted)
        moment_upper = Fraction(self.q ** 4 - self.q * r3 - 3 * mu2 ** 2, self.q ** 4)
        twin_pairs = [list(part) for part in self.parts
                      if set(out[part[0]]) == set(out[part[1]])]
        detail = {
            'K': k, 'Q': self.q, 'density': str(Fraction(k, self.q ** 3)),
            'margin': 9 * k - 5 * self.q ** 3,
            'orientation_code': code, 'part_integer_masses': masses,
            'heavy_parts': [i for i, mass in enumerate(masses) if 3 * mass > self.q],
            'part_second_moment': str(Fraction(q2, self.q ** 2)),
            'part_mean_outscores': [str(Fraction(score, mass * self.q))
                                    for score, mass in zip(part_scores, masses)],
            'integer_outscores': scores, 'directed_four_cycles': cycles,
            'deleted_triples': sorted(deleted), 'C4_penalty_K': penalty,
            'C4_penalty_density': str(Fraction(penalty, self.q ** 3)),
            'saturated_density': str(Fraction(k + penalty, self.q ** 3)),
            'moment_upper_before_cover': str(moment_upper),
            'moment_upper_after_cover': str(moment_upper - Fraction(penalty, self.q ** 3)),
            'three_times_score_variance': str(moment_upper -
                                              Fraction(k + penalty, self.q ** 3)),
            'threshold_gap': str(Fraction(5, 9) - Fraction(k, self.q ** 3)),
            'true_twin_pairs': twin_pairs,
            'support_after_merging_true_twins': self.m - len(twin_pairs),
            'full_multiset_checker_valid': True,
        }
        return detail, certificate


def run(m, q, seed, evaluations, cpu_limit):
    started = time.process_time()
    search = Search(m, q, seed)
    search.deadline = started + cpu_limit
    search.evaluation_limit = evaluations
    restart = 0
    try:
        while True:
            search.require_moment = restart % 2 == 1
            code, z, k = search.initialize()
            for step in range(768):
                trial_code, trial_z = search.proposal(code, z)
                trial_k, passed, beyond_moment = search.evaluate(trial_code, trial_z)
                temperature = q ** 3 * (.0015 * (1 - step / 768) ** 2 + .000002)
                if (passed and (not search.require_moment or beyond_moment) and
                    (trial_k >= k or search.rng.random() <
                     math.exp(max(-700, (trial_k - k) / temperature)))):
                    code, z, k = trial_code, trial_z, trial_k
                    search.counter['accepted_moves'] += 1
            code, z, k = search.polish(code, z, k)
            restart += 1
    except StopSearch:
        pass
    if search.best is None:
        raise RuntimeError('Budget ended before any screened candidate was found.')
    best, certificate = search.artifact()
    stronger = None
    if search.best_moment is not None:
        detail, candidate = search.artifact(search.best_moment)
        stronger = {'detail': detail, 'certificate': candidate}
    return {
        'm': m, 'Q': q, 'seed': seed, 'requested_evaluations': evaluations,
        'cpu_limit_seconds': cpu_limit, 'restarts': restart,
        'cpu_seconds': round(time.process_time() - started, 6),
        'counter': dict(search.counter), 'best_screened': best,
        'best_beyond_post_cover_moment_bound': stronger,
        'restart_policy': 'alternate basic screen and additional post-cover moment screen',
        'weight_optimization': 'heuristic; no global bound',
    }, certificate


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--m', type=int, required=True, choices=[6, 8, 10])
    parser.add_argument('--denominator', type=int, default=3600)
    parser.add_argument('--seed', type=int, default=602331)
    parser.add_argument('--evaluations', type=int, default=1000000)
    parser.add_argument('--cpu-limit', type=float, default=55)
    parser.add_argument('--result', type=Path, required=True)
    parser.add_argument('--candidate', type=Path, required=True)
    args = parser.parse_args()
    if args.denominator < 12 * args.m or args.evaluations < 1 or args.cpu_limit <= 0:
        parser.error('Use Q >= 12m, positive evaluation count, and positive CPU limit.')
    result, certificate = run(args.m, args.denominator, args.seed,
                              args.evaluations, args.cpu_limit)
    args.result.write_text(json.dumps(result, indent=2) + '\n')
    args.candidate.write_text(json.dumps(certificate, indent=2) + '\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
