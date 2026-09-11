"""Legal joint-edge exchange search with changing overlapping missing graphs."""

from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction
import hashlib
from itertools import combinations
import json
from math import exp, isqrt
from pathlib import Path
import platform
import random
import resource
import sys
import time

from search import Space
from template import inspect


class Capped(Exception):
    pass


class ExchangeSpace(Space):
    def __init__(self, n):
        super().__init__(n)
        self.clause_mask = [sum(1 << e for e in clause) for clause in self.constraints]
        self.pairs = list(combinations(range(n), 2))
        self.pair_edges = [(self.index[a, a, b], self.index[a, b, b]) for a, b in self.pairs]
        self.distinct = [i for i, e in enumerate(self.edges) if len(set(e)) == 3]
        self.repeated = [i for i, e in enumerate(self.edges) if len(set(e)) == 2]

    def missing(self, mask):
        return [pair for pair, (e, f) in zip(self.pairs, self.pair_edges) if not (mask >> e & 1 or mask >> f & 1)]

    def target(self, mask):
        missing = self.missing(mask)
        return len(missing) >= 3 and max(Counter(v for pair in missing for v in pair).values(), default=0) >= 2

    def fill_distinct(self, mask, costs, rng):
        order = [e for e in self.distinct if not mask >> e & 1]
        order.sort(key=lambda e: costs[e] * (1 + .4*rng.random()), reverse=True)
        for e in order:
            if all(mask & other != other for other in self.by_edge[e]):
                mask |= 1 << e
        return mask

    def repair(self, old, protected, costs, cap, counters):
        union = old | protected
        clauses = set()
        for clause in self.clause_mask:
            if union & clause == clause:
                removable = clause & ~protected
                if not removable:
                    counters["protected_infeasible"] += 1
                    return None
                clauses.add(removable)
        ordered = sorted(clauses, key=int.bit_count)
        minimal = []
        for clause in ordered:
            if not any(clause & small == small for small in minimal):
                minimal.append(clause)
        if not minimal:
            counters["exact_repair_solved"] += 1
            return union
        # Greedy supplies a feasible upper bound; branch search must prove it.
        remaining, greedy = minimal[:], 0
        while remaining:
            hits = Counter(e for clause in remaining for e in self.selected(clause))
            chosen = min(hits, key=lambda e: (Fraction(costs[e], hits[e]), e))
            bit = 1 << chosen
            greedy |= bit
            remaining = [clause for clause in remaining if not clause & bit]
        best_cost, best_deleted = self.score(greedy, costs), greedy
        nodes = 0

        def visit(todo, deleted, spent):
            nonlocal best_cost, best_deleted, nodes
            nodes += 1
            if nodes > cap:
                raise Capped
            if not todo:
                if spent < best_cost:
                    best_cost, best_deleted = spent, deleted
                return
            disjoint, lower = 0, 0
            for clause in sorted(todo, key=int.bit_count):
                if not disjoint & clause:
                    disjoint |= clause
                    lower += min(costs[e] for e in self.selected(clause))
            if spent + lower >= best_cost:
                return
            clause = min(todo, key=int.bit_count)
            for e in sorted(self.selected(clause), key=lambda edge: costs[edge]):
                new_spent = spent + costs[e]
                if new_spent < best_cost:
                    bit = 1 << e
                    visit([other for other in todo if not other & bit], deleted | bit, new_spent)

        try:
            visit(minimal, 0, 0)
        except Capped:
            counters["repair_capped"] += 1
            counters["repair_nodes"] += nodes
            return None
        counters["exact_repair_solved"] += 1
        counters["repair_nodes"] += nodes
        return union & ~best_deleted

    def coordinate(self, mask, z, a, b, minimum):
        active = list(self.selected(mask))
        affected = [e for e in active if a in self.edges[e] or b in self.edges[e]]
        total = z[a] + z[b]
        def local(t):
            value = 0
            for e in affected:
                term = 6 if e in self.distinct else 3
                for v in self.edges[e]:
                    term *= t if v == a else total-t if v == b else z[v]
                value += term
            return value
        v0, v1, v2, v3 = [local(t) for t in range(4)]
        aa = v3-3*v2+3*v1-v0
        bb = 3*(v2-2*v1+v0)-3*aa
        cc = 6*(v1-v0)-aa-bb
        low, high = minimum, total-minimum
        points = {low, high, z[a]}
        centers = []
        if aa:
            delta = bb*bb-3*aa*cc
            if delta >= 0:
                root = isqrt(delta)
                centers = [(-bb-root)//(3*aa), (-bb+root)//(3*aa)]
        elif bb:
            centers = [-cc//(2*bb)]
        for center in centers:
            points.update(t for t in range(center-2, center+3) if low <= t <= high)
        polynomial = lambda t: aa*t**3 + bb*t*t + cc*t
        chosen = max(points, key=lambda t: (polynomial(t), -abs(t-z[a])))
        gain6 = polynomial(chosen)-polynomial(z[a])
        assert gain6 % 6 == 0
        out = z[:]
        out[a], out[b] = chosen, total-chosen
        return out, gain6//6

    def known_cyclic(self, mask):
        # Recognize the ordinary cyclic three-part template, including splits.
        groups = []
        unseen = set(range(self.m))
        missing = set(self.missing(mask))
        while unseen:
            a = min(unseen)
            group = {a} | {b for b in unseen if tuple(sorted((a, b))) in missing}
            groups.append(group)
            unseen -= group
        if len(groups) != 3:
            return False
        color = {v: i for i, group in enumerate(groups) for v in group}
        for direction in (1, 2):
            expected = 0
            for index, edge in enumerate(self.edges):
                c = [color[v] for v in edge]
                count = Counter(c)
                if len(count) == 3 or (len(count) == 2 and (next(k for k,v in count.items() if v == 1)-next(k for k,v in count.items() if v == 2))%3 == direction):
                    expected |= 1 << index
            if expected == mask:
                return True
        return False

    def record(self, mask, z):
        cert = self.artifact(mask, z, "overlapping-missing-graph-search")
        checked = inspect(cert)
        assert checked["valid"] and checked["K"] == self.score(mask, self.costs(z))
        assert min(z) > 0 and self.target(mask)
        return {"certificate": cert, "inspection": checked, "missing_pairs": self.missing(mask), "known_cyclic_three_part": self.known_cyclic(mask)}


def calibration():
    rng = random.Random(96012)
    counters = Counter()
    for n in (4, 5):
        obj = ExchangeSpace(n)
        for _ in range(40):
            z = [rng.randrange(1, 6) for _ in range(n)]
            costs = obj.costs(z)
            old = obj.fill(0, costs, rng, 2)
            absent = [e for e in range(len(obj.edges)) if not old >> e & 1]
            protected = sum(1 << e for e in rng.sample(absent, min(3, len(absent))))
            local = Counter()
            repaired = obj.repair(old, protected, costs, 10000, local)
            union = old | protected
            violated = [c for c in obj.clause_mask if c & union == c]
            removable = 0
            for clause in violated:
                removable |= clause & ~protected
            positions = list(obj.selected(removable))
            if len(positions) <= 12:
                best = None
                for bits in range(1 << len(positions)):
                    deleted = sum(1 << e for i, e in enumerate(positions) if bits >> i & 1)
                    trial = union & ~deleted
                    if obj.legal(trial):
                        value = obj.score(trial, costs)
                        best = value if best is None else max(best, value)
                assert (repaired is None) == (best is None)
                if repaired is not None:
                    assert obj.score(repaired, costs) == best
                counters["brute_joint_repair_cases"] += 1
            if repaired is not None:
                check = inspect(obj.artifact(repaired, z, "calibration"))
                assert check["valid"] and check["K"] == obj.score(repaired, costs)
                counters["full_multiset_repairs"] += 1
            a, b = rng.sample(range(n), 2)
            new_z, gain = obj.coordinate(old, z, a, b, 1)
            values = []
            for t in range(1, z[a]+z[b]):
                trial = z[:]
                trial[a], trial[b] = t, z[a]+z[b]-t
                values.append(obj.score(old, obj.costs(trial)))
            assert obj.score(old, obj.costs(new_z)) == max(values)
            assert obj.score(old, obj.costs(z)) + gain == max(values)
            counters["brute_coordinate_cases"] += 1
    return dict(counters)


def run(obj, seed, steps, q, minimum, cap, stop):
    rng = random.Random(seed)
    counters = Counter()
    canonical, z = obj.canonical(q)
    if seed % 3 == 0:
        mask = canonical
        for e in list(obj.selected(mask)):
            if rng.random() < .12:
                mask ^= 1 << e
        kind = "perturbed_cyclic"
    else:
        raw = [rng.randrange(1, 100) for _ in range(obj.m)] if seed % 3 == 2 else [1]*obj.m
        free = q-minimum*obj.m
        z = [minimum+free*x//sum(raw) for x in raw]
        for i in range(q-sum(z)):
            z[i%obj.m] += 1
        mask = obj.fill(0, obj.costs(z), rng, 4)
        kind = "random_weight" if seed % 3 == 2 else "uniform_weight"
    while not obj.target(mask):
        available = [e for e in obj.repeated if mask >> e & 1]
        mask ^= 1 << rng.choice(available)
    costs = obj.costs(z)
    mask = obj.fill_distinct(mask, costs, rng)
    current = obj.score(mask, costs)
    best = (current, mask, z[:])
    best_other = best if not obj.known_cyclic(mask) else None
    missing_hist = Counter()
    completed = 0
    for step in range(steps):
        if step % 16 == 0 and stop():
            break
        completed += 1
        if step % 16 == 0:
            a, b = rng.sample(range(obj.m), 2)
            z, gain = obj.coordinate(mask, z, a, b, minimum)
            current += gain
            costs = obj.costs(z)
            counters["exact_weight_coordinates"] += 1
        else:
            base = mask
            mode = rng.randrange(3)
            protected = 0
            if mode == 0:
                for pair_index in rng.sample(range(len(obj.pairs)), rng.choice((1, 2, 3))):
                    e, f = obj.pair_edges[pair_index]
                    old_state = e if base >> e & 1 else f if base >> f & 1 else None
                    options = [state for state in (None, e, f) if state != old_state]
                    state = rng.choice(options)
                    base &= ~((1 << e) | (1 << f))
                    if state is not None:
                        protected |= 1 << state
            elif mode == 1:
                present = [e for e in obj.repeated if base >> e & 1]
                if present:
                    old = rng.choice(present)
                    base &= ~(1 << old)
                    a, b, c = obj.edges[old]
                    pair = {a, b, c}
                    candidates = [e for e in obj.distinct if pair <= set(obj.edges[e]) and not base >> e & 1]
                    if candidates:
                        protected = 1 << rng.choice(candidates)
            else:
                absent = [e for e in range(len(obj.edges)) if not base >> e & 1]
                if absent:
                    protected = sum(1 << e for e in rng.sample(absent, min(len(absent), rng.choice((1, 2, 3)))))
            counters[f"proposal_mode_{mode}"] += 1
            proposed = obj.repair(base, protected, costs, cap, counters)
            if proposed is None:
                continue
            if not obj.target(proposed):
                counters["outside_missing_scope"] += 1
                continue
            if step % 11 == 0:
                proposed = obj.fill_distinct(proposed, costs, rng)
            value = obj.score(proposed, costs)
            # The secondary incumbent must include a rejected noncyclic proposal
            # that improves it while scoring below a current cyclic template.
            if (best_other is None or value > best_other[0]) and not obj.known_cyclic(proposed):
                best_other = value, proposed, z[:]
            phase = ((3*step) % steps)/steps
            temperature = .0015*(1-phase)**2 + .000002
            if value >= current or rng.random() < exp(max(-700, (value-current)/(q**3*temperature))):
                mask, current = proposed, value
                counters["accepted_exchange"] += 1
                missing_hist[len(obj.missing(mask))] += 1
        if current > best[0]:
            best = current, mask, z[:]
        if (best_other is None or current > best_other[0]) and not obj.known_cyclic(mask):
            best_other = current, mask, z[:]
    # Always preserve exact reception data, including an interrupted restart.
    return {"labels": obj.m, "seed": seed, "minimum_weight": minimum, "initialization": kind, "requested_steps": steps, "completed_steps": completed, "counter": dict(counters), "accepted_missing_count_histogram": dict(missing_hist), "best": obj.record(best[1], best[2]), "best_noncyclic": obj.record(best_other[1], best_other[2]) if best_other else None}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sizes", type=int, nargs="+", default=[7, 8, 9, 10])
    parser.add_argument("--restarts", type=int, default=12)
    parser.add_argument("--steps", type=int, default=2000)
    parser.add_argument("--denominator", type=int, default=3600)
    parser.add_argument("--repair-node-cap", type=int, default=400)
    parser.add_argument("--cpu-limit", type=float, default=58)
    parser.add_argument("--wall-limit", type=float, default=90)
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("overlap-search-result.json"))
    args = parser.parse_args()
    cpu0, wall0 = time.process_time(), time.monotonic()
    stop = lambda: time.process_time()-cpu0 >= args.cpu_limit or time.monotonic()-wall0 >= args.wall_limit
    result = {"calibration": calibration(), "runs": []}
    # Interleave sizes so a resource cutoff does not omit the larger supports.
    spaces = {n: ExchangeSpace(n) for n in args.sizes}
    for restart in range(args.restarts):
        for n in args.sizes:
            if stop():
                break
            minimum = 1 if restart % 2 == 0 else max(1, args.denominator//(12*n))
            result["runs"].append(run(spaces[n], 961100 + 100*restart+n, args.steps, args.denominator, minimum, args.repair_node_cap, stop))
        if stop():
            break
    winners = [r["best"] for r in result["runs"]]
    result["best"] = max(winners, key=lambda r: Fraction(r["inspection"]["density"])) if winners else None
    interior = [r["best_noncyclic"] for r in result["runs"] if r["minimum_weight"] > 1 and r["best_noncyclic"] is not None]
    result["best_distributed_noncyclic"] = max(interior, key=lambda r: Fraction(r["inspection"]["density"])) if interior else None
    result["resource_cutoff"] = stop()
    result["environment"] = {"python": sys.version, "platform": platform.platform(), "cpu_seconds": time.process_time()-cpu0, "wall_seconds": time.monotonic()-wall0, "peak_rss_raw": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}
    result["source_sha256"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    result["arguments"] = vars(args) | {"output": str(args.output)}
    result["counterexample_found"] = any(r["inspection"]["counterexample"] for r in winners)
    args.output.write_text(json.dumps(result, separators=(",", ":"))+"\n")
    print(json.dumps({"runs": len(result["runs"]), "environment": result["environment"], "cutoff": result["resource_cutoff"], "best": result["best"]["inspection"] if result["best"] else None}, indent=2))


if __name__ == "__main__":
    main()
