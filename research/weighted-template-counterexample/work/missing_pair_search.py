#!/usr/bin/env python3
"""Exact covers and bounded weight searches for two sparse missing-pair classes.

All template scores and cover choices use integers. Weight optimization is local,
so orientation enumeration does not turn the search into a weighted exclusion.
"""

from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction
from itertools import combinations
import json
from pathlib import Path
import random
import time

from search import Space
from template import inspect


class MissingSpace:
    def __init__(self, m, kind):
        self.m = m
        self.kind = kind
        self.space = Space(m)
        self.missing = ({(0, 1), (0, 2)} if kind == 'adjacent' else
                        {(i, i + 1) for i in range(0, m - 1, 2)})
        self.pairs = [p for p in combinations(range(m), 2) if p not in self.missing]
        self.triples = list(combinations(range(m), 3))
        self.quads = list(combinations(range(m), 4))

    def arcs(self, code):
        return {(b, a) if code >> i & 1 else (a, b)
                for i, (a, b) in enumerate(self.pairs)}

    def saturated(self, arcs):
        return {e for e in self.triples if not any(
            all((a, b) in arcs for b in e if b != a) for a in e)}

    def conflicts(self, triples):
        return [q for q in self.quads if all(e in triples for e in combinations(q, 3))]

    def best(self, arcs, z):
        triples = self.saturated(arcs)
        conflicts = self.conflicts(triples)
        cost = lambda e: z[e[0]] * z[e[1]] * z[e[2]]
        if self.kind == 'adjacent' and conflicts:
            common = (0, 1, 2)
            local = {min((e for e in combinations(q, 3) if e != common), key=cost)
                     for q in conflicts}
            deleted = {common} if cost(common) <= sum(map(cost, local)) else local
        else:
            deleted = {min(combinations(q, 3), key=cost) for q in conflicts}
        triples -= deleted
        edges = triples | {tuple(sorted((a, a, b))) for a, b in arcs}
        mask = sum(1 << self.space.index[e] for e in edges)
        k = self.space.score(mask, self.space.costs(z))
        return mask, k, deleted

    def identity_score(self, arcs, z):
        q = sum(z)
        score = q ** 3 - sum(a ** 3 for a in z)
        score -= 3 * sum(z[i] * sum(z[j] for a, j in arcs if a == i) ** 2
                         for i in range(self.m))
        score -= 3 * sum(z[a] * z[b] * (z[a] + z[b]) for a, b in self.missing)
        return score


def self_check():
    """Exhaust orientations and all eligible subgraphs through five labels."""
    result = Counter()
    rng = random.Random(181813)
    for m in (4, 5):
        for kind in ('adjacent', 'matching'):
            obj = MissingSpace(m, kind)
            for code in range(1 << len(obj.pairs)):
                arcs = obj.arcs(code)
                eligible = sorted(obj.saturated(arcs))
                conflicts = obj.conflicts(set(eligible))
                if kind == 'adjacent':
                    predicted = []
                    for d in range(3, m):
                        triangle = (1, 2, d)
                        if ((0, d) in arcs and
                            all(sum((a, b) in arcs for b in triangle if b != a) == 1
                                for a in triangle)):
                            predicted.append((0, 1, 2, d))
                else:
                    predicted = [q for q in obj.quads
                                 if sum(set(p) <= set(q) for p in obj.missing) == 2
                                 and all(sum((a, b) in arcs for b in q if b != a) == 1
                                         for a in q)]
                assert conflicts == predicted
                clause = [sum(1 << eligible.index(e) for e in combinations(q, 3))
                          for q in conflicts]
                legal = [mask for mask in range(1 << len(eligible))
                         if all(mask & c != c for c in clause)]
                for z in ([1] * m, [rng.randrange(8) for _ in range(m)]):
                    if not sum(z):
                        z[0] = 1
                    mask, actual, deleted = obj.best(arcs, z)
                    costs = [6 * z[a] * z[b] * z[c] for a, b, c in eligible]
                    repeated = 3 * sum(z[a] ** 2 * z[b] for a, b in arcs)
                    brute = repeated + max(sum(costs[i] for i in range(len(eligible))
                                               if chosen >> i & 1) for chosen in legal)
                    assert actual == brute
                    assert obj.identity_score(arcs, z) == repeated + sum(costs)
                    assert actual == obj.identity_score(arcs, z) - 6 * sum(
                        z[a] * z[b] * z[c] for a, b, c in deleted)
                    certificate = obj.space.artifact(mask, z, 'missing-pair-check')
                    checked = inspect(certificate)
                    assert checked['valid'] and checked['K'] == actual
                    result['exact_weight_cases'] += 1
                    result['enumerated_eligible_subgraphs'] += 1 << len(eligible)
                result['orientation_cases'] += 1
    return dict(result)


def run(m, kind, seed, samples, q, minimum_weight):
    started = time.process_time()
    rng = random.Random(seed)
    obj = MissingSpace(m, kind)
    total = 1 << len(obj.pairs)
    count = min(total, samples)
    codes = list(range(total)) if count == total else rng.sample(range(total), count)
    counter = Counter()
    best = None
    for index, code in enumerate(codes):
        arcs = obj.arcs(code)
        raw = [1] * m if index % 2 == 0 else [rng.randrange(1, 101) for _ in range(m)]
        free = q - m * minimum_weight
        z = [minimum_weight + free * x // sum(raw) for x in raw]
        for i in range(q - sum(z)):
            z[i % m] += 1
        for _ in range(3):
            mask, k, _ = obj.best(arcs, z)
            z, new_k = obj.space.optimize_weights(mask, z, counter, minimum_weight)
            if new_k == k:
                break
        mask, k, deleted = obj.best(arcs, z)
        assert obj.space.legal(mask)
        counter['orientation_weight_runs'] += 1
        counter['terminal_cover_deletions'] += len(deleted)
        if best is None or k > best[0]:
            best = (k, mask, list(z), code)
    k, mask, z, code = best
    certificate = obj.space.artifact(mask, z, f'missing-{kind}-m{m}-seed{seed}')
    checked = inspect(certificate)
    assert checked['valid'] and checked['K'] == k
    return {'m': m, 'missing_graph': kind, 'seed': seed, 'Q': q,
            'minimum_weight': minimum_weight,
            'all_orientation_count': total, 'searched_orientation_count': count,
            'all_orientations_visited': count == total,
            'weights_globally_optimized': False,
            'best_K': k, 'best_density': str(Fraction(k, q ** 3)),
            'best_margin': 9 * k - 5 * q ** 3,
            'best_orientation_code': code, 'best_certificate': certificate,
            'counter': dict(counter), 'cpu_seconds': round(time.process_time() - started, 6)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--self-check', action='store_true')
    parser.add_argument('--kind', choices=['adjacent', 'matching'], default='adjacent')
    parser.add_argument('--m', type=int, default=6)
    parser.add_argument('--seed', type=int, default=181813)
    parser.add_argument('--samples', type=int, default=8192)
    parser.add_argument('--denominator', type=int, default=360)
    parser.add_argument('--minimum-weight', type=int, default=0)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    result = self_check() if args.self_check else run(
        args.m, args.kind, args.seed, args.samples, args.denominator, args.minimum_weight)
    data = json.dumps(result, indent=2) + '\n'
    if args.output:
        args.output.write_text(data)
    print(data)


if __name__ == '__main__':
    main()
