#!/usr/bin/env python3
"""Deterministic, bounded heuristic search over fully legal weighted templates.

No dependencies beyond Python's standard library. Every objective evaluation is
integer arithmetic; floating point only proposes random priorities/acceptance.
"""

from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction
from itertools import combinations, combinations_with_replacement
import json
import math
from pathlib import Path
import random
import sys
import time


class Space:
    def __init__(self, m: int):
        self.m = m
        self.edges = [e for e in combinations_with_replacement(range(m), 3) if e[0] != e[2]]
        self.index = {e: i for i, e in enumerate(self.edges)}
        self.constraints = []
        for a, b in combinations(range(m), 2):
            self.constraints.append((self.index[a, a, b], self.index[a, b, b]))
        for a in range(m):
            for b, c in combinations([i for i in range(m) if i != a], 2):
                self.constraints.append(tuple(self.index[tuple(sorted(e))] for e in
                                              [(a, a, b), (a, a, c), (a, b, c)]))
        for quad in combinations(range(m), 4):
            self.constraints.append(tuple(self.index[e] for e in combinations(quad, 3)))
        self.by_edge = [[] for _ in self.edges]
        for clause in self.constraints:
            mask = sum(1 << e for e in clause)
            for e in clause:
                self.by_edge[e].append(mask ^ (1 << e))
        self.incident = [{n for n, e in enumerate(self.edges) if i in e} for i in range(m)]

    def legal(self, mask):
        return all(any(not (mask >> i & 1) for i in c) for c in self.constraints)

    def costs(self, z):
        return [(6 if len(set(e)) == 3 else 3) * z[e[0]] * z[e[1]] * z[e[2]]
                for e in self.edges]

    @staticmethod
    def selected(mask):
        while mask:
            low = mask & -mask
            yield low.bit_length() - 1
            mask ^= low

    def score(self, mask, costs):
        return sum(costs[e] for e in self.selected(mask))

    def fill(self, mask, costs, rng, jitter):
        order = [e for e in range(len(self.edges)) if not (mask >> e & 1)]
        # Random multiplication changes only proposal order, never certificates.
        order.sort(key=lambda e: costs[e] * (1 + jitter * rng.random()), reverse=True)
        for e in order:
            if all(mask & others != others for others in self.by_edge[e]):
                mask |= 1 << e
        return mask

    def add_repair(self, mask, e, costs, rng):
        conflicts = [others for others in self.by_edge[e] if mask & others == others]
        deleted = 0
        while conflicts:
            cover = Counter(v for c in conflicts for v in self.selected(c))
            # The small perturbation gives distinct choices among near ties.
            chosen = min(cover, key=lambda v: costs[v] * (1 + .15 * rng.random()) / cover[v])
            bit = 1 << chosen
            deleted |= bit
            conflicts = [c for c in conflicts if not c & bit]
        return (mask & ~deleted) | (1 << e), costs[e] - self.score(deleted, costs)

    def optimize_weights(self, mask, z, counter, minimum_weight=0):
        """Pair-coordinate ascent, testing exact integers near cubic stationary points.

        The objective restricted to z_i <- z_i+x, z_j <- z_j-x is cubic.
        Endpoint and real-stationary-point proposals are evaluated exactly.
        This is a local optimizer, not a global Lagrangian bound.
        """
        z = list(z)
        active = set(self.selected(mask))
        k = self.score(mask, self.costs(z))
        for _ in range(5):
            changed = False
            for i, j in combinations(range(self.m), 2):
                affected = active & (self.incident[i] | self.incident[j])

                def local(x):
                    total = 0
                    for e in affected:
                        edge = self.edges[e]
                        value = 6 if len(set(edge)) == 3 else 3
                        for a in edge:
                            value *= z[a] + (x if a == i else -x if a == j else 0)
                        total += value
                    return total

                y0, yp, ym, y2 = (local(x) for x in (0, 1, -1, 2))
                a = (y2 - 3 * yp + 3 * y0 - ym) // 6
                b = (yp + ym - 2 * y0) // 2
                c = (yp - ym) // 2 - a
                # Odd cubic coefficients can make (yp-ym)/2 nonintegral only
                # when coefficients themselves are nonintegral; here all are integers.
                lower, upper = minimum_weight - z[i], z[j] - minimum_weight
                points = {lower, upper, 0}
                roots = []
                if a:
                    disc = 4 * b * b - 12 * a * c
                    if disc >= 0:
                        root = math.sqrt(disc)
                        roots = [(-2 * b + root) / (6 * a), (-2 * b - root) / (6 * a)]
                elif b:
                    roots = [-c / (2 * b)]
                for root in roots:
                    if lower - 2 <= root <= upper + 2:
                        points.update(max(lower, min(upper, n))
                                      for n in range(math.floor(root) - 1, math.floor(root) + 3))
                # Exact comparison with zero retained prevents floating proposals
                # from degrading the incumbent or yielding false improvements.
                best = max(points, key=lambda x: (a * x**3 + b * x**2 + c * x, -abs(x)))
                gain = a * best**3 + b * best**2 + c * best
                counter['weight_proposals'] += len(points)
                if gain > 0:
                    z[i] += best
                    z[j] -= best
                    k += gain
                    changed = True
                    counter['weight_improvements'] += 1
            if not changed:
                break
        assert k == self.score(mask, self.costs(z))
        return z, k

    def canonical(self, q):
        group = [i % 3 for i in range(self.m)]
        counts = Counter(group)
        z = [q // (3 * counts[g]) for g in group]
        assert sum(z) == q
        mask = 0
        for e, edge in enumerate(self.edges):
            labels = [group[i] for i in edge]
            types = Counter(labels)
            if len(types) == 3:
                mask |= 1 << e
            elif len(types) == 2:
                doubled = next(a for a in types if types[a] == 2)
                singleton = next(a for a in types if types[a] == 1)
                if singleton == (doubled + 1) % 3:
                    mask |= 1 << e
        return mask, z

    def artifact(self, mask, z, name):
        return {'name': name, 'weights': z,
                'edges': [list(self.edges[e]) for e in self.selected(mask)]}


def run(m, seed, restarts, steps, q, minimum_weight=0):
    started = time.process_time()
    rng = random.Random(seed)
    space = Space(m)
    canonical, canonical_z = space.canonical(q)
    assert min(canonical_z) >= minimum_weight >= 0
    canonical_k = space.score(canonical, space.costs(canonical_z))
    assert space.legal(canonical) and 9 * canonical_k == 5 * q**3
    best_mask, best_z, best_k = canonical, canonical_z, canonical_k
    counter = Counter()
    terminal = []
    for restart in range(restarts):
        if restart % 3 == 0:
            mask, z = canonical, list(canonical_z)
            for edge in list(space.selected(mask)):
                if rng.random() < .1 + .025 * (restart % 7):
                    mask ^= 1 << edge
            kind = 'perturbed_canonical'
        else:
            mask = 0
            raw = [rng.randrange(1, 101) if restart % 3 == 2 else 1 for _ in range(m)]
            total = sum(raw)
            free = q - minimum_weight * m
            z = [minimum_weight + free * a // total for a in raw]
            for i in range(q - sum(z)):
                z[i % m] += 1
            kind = 'random_weight' if restart % 3 == 2 else 'uniform_weight'
        costs = space.costs(z)
        mask = space.fill(mask, costs, rng, 4)
        k = space.score(mask, costs)
        counter['evaluated_states'] += 1
        if k > best_k:
            best_mask, best_z, best_k = mask, list(z), k
        for step in range(steps):
            edge = rng.randrange(len(space.edges))
            if mask >> edge & 1:
                continue
            new_mask, delta = space.add_repair(mask, edge, costs, rng)
            counter['edge_proposals'] += 1
            temperature = .0025 * q**3 * (1 - step / steps)**2
            if delta >= 0 or rng.random() < math.exp(max(-700, delta / max(temperature, 1))):
                mask = new_mask
                k += delta
                counter['accepted_edge_moves'] += 1
                if step % 19 == 0:
                    mask = space.fill(mask, costs, rng, .75)
                    k = space.score(mask, costs)
                counter['evaluated_states'] += 1
                if k > best_k:
                    best_mask, best_z, best_k = mask, list(z), k
        mask = space.fill(mask, costs, rng, .25)
        z, k = space.optimize_weights(mask, z, counter, minimum_weight)
        costs = space.costs(z)
        # Greedy local ascent once weights move; two scans make the endpoint
        # more informative without claiming any exhaustive neighborhood result.
        for _ in range(2):
            order = list(range(len(space.edges)))
            rng.shuffle(order)
            for edge in order:
                if mask >> edge & 1:
                    continue
                new_mask, delta = space.add_repair(mask, edge, costs, rng)
                counter['edge_proposals'] += 1
                if delta > 0:
                    mask = new_mask
                    k += delta
                    counter['accepted_edge_moves'] += 1
                    counter['evaluated_states'] += 1
            z, k = space.optimize_weights(mask, z, counter, minimum_weight)
            costs = space.costs(z)
        assert space.legal(mask)
        assert k == space.score(mask, costs)
        counter['terminal_validated_states'] += 1
        if k > best_k:
            best_mask, best_z, best_k = mask, list(z), k
        terminal.append({'restart': restart, 'initialization': kind, 'K': k,
                         'density': str(Fraction(k, q**3)), 'margin': 9 * k - 5 * q**3,
                         'positive_weights': sum(a > 0 for a in z),
                         'selected_edge_types': mask.bit_count()})
    assert space.legal(best_mask)
    result = {'m': m, 'seed': seed, 'restarts': restarts, 'steps_per_restart': steps,
              'Q': q, 'minimum_weight': minimum_weight,
              'available_edge_types': len(space.edges),
              'constraint_count': len(space.constraints), 'counters': dict(counter),
              'best_K': best_k, 'best_density': str(Fraction(best_k, q**3)),
              'best_margin': 9 * best_k - 5 * q**3, 'terminal': terminal,
              'cpu_seconds': round(time.process_time() - started, 6)}
    return result, space.artifact(best_mask, best_z, f'search-best-m{m}-seed{seed}')


def self_check():
    """Compare reduced constraints and search moves with the independent checker."""
    from template import inspect

    rng = random.Random(739)
    counts = Counter()
    for m in range(3, 9):
        space = Space(m)
        for trial in range(60):
            z = [rng.randrange(1, 20) for _ in range(m)]
            mask = rng.getrandbits(len(space.edges))
            data = space.artifact(mask, z, 'random-legality-crosscheck')
            assert space.legal(mask) == inspect(data)['valid']
            counts['direct_legality_comparisons'] += 1
            costs = space.costs(z)
            mask = space.fill(0, costs, rng, 3)
            for _ in range(10):
                e = rng.randrange(len(space.edges))
                if not mask >> e & 1:
                    old = space.score(mask, costs)
                    mask, delta = space.add_repair(mask, e, costs, rng)
                    checked = inspect(space.artifact(mask, z, 'repaired-crosscheck'))
                    assert checked['valid'] and checked['K'] == old + delta
                    counts['accepted_repair_comparisons'] += 1
            if trial < 3:
                old = space.score(mask, costs)
                z, k = space.optimize_weights(mask, z, Counter())
                checked = inspect(space.artifact(mask, z, 'weight-crosscheck'))
                assert checked['valid'] and checked['K'] == k >= old
                counts['weight_ascent_comparisons'] += 1
    print(json.dumps({'valid': True, 'seed': 739, **counts}, indent=2))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--sizes', type=int, nargs='+', default=[4, 5, 6, 8, 12, 30])
    parser.add_argument('--seed', type=int, default=20260911)
    parser.add_argument('--restarts', type=int, default=120)
    parser.add_argument('--large-restarts', type=int, default=6)
    parser.add_argument('--positive-restarts', type=int, default=6,
                        help='additional m=30 restarts with every weight at least Q/60')
    parser.add_argument('--steps', type=int, default=8000)
    parser.add_argument('--denominator', type=int, default=3600)
    parser.add_argument('--output', type=Path, default=Path(__file__).with_name('search-result.json'))
    parser.add_argument('--candidate', type=Path, default=Path(__file__).with_name('search-candidate.json'))
    parser.add_argument('--self-check', action='store_true')
    args = parser.parse_args()
    if args.self_check:
        self_check()
        return
    results = []
    best = None
    best_density = Fraction(-1)
    tasks = []
    for m in args.sizes:
        # The original m=30 space receives fewer restarts to keep one-worker
        # computation bounded on the shared research machine.
        count = args.restarts if m < 30 else args.large_restarts
        tasks.append((m, args.seed + m, count, 0))
    if 30 in args.sizes and args.positive_restarts:
        tasks.append((30, args.seed + 10030, args.positive_restarts, args.denominator // 60))
    for m, seed, count, floor in tasks:
        result, candidate = run(m, seed, count, args.steps, args.denominator, floor)
        results.append(result)
        density = Fraction(result['best_K'], args.denominator**3)
        if density > best_density:
            best, best_density = candidate, density
        print(json.dumps({k: v for k, v in result.items() if k != 'terminal'}), flush=True)
        args.output.write_text(json.dumps({'method': 'seeded edge-add/delete-repair annealing and exact pair weight ascent',
                                          'arithmetic': 'integer objective; float proposal priorities and stationary-root locations',
                                          'python': sys.version,
                                          'results': results}, indent=2) + '\n')
        args.candidate.write_text(json.dumps(best, indent=2) + '\n')


if __name__ == '__main__':
    main()
