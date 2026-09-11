"""Search legal marked-sink bases using the finite T3-substitution objective."""

from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction
import hashlib
from itertools import combinations, combinations_with_replacement
import json
from math import exp, isqrt
from pathlib import Path
import platform
import random
import resource
import runpy
import sys
import time

from template import inspect

HERE = Path(__file__).resolve().parent
ExchangeSpace = runpy.run_path(str(HERE / "overlap-search.py"))["ExchangeSpace"]


def expand(base, marked):
    """Use Q'=3Q: marked clones weigh zi, unmarked labels weigh3zi."""
    parent, weights, groups = [], [], {}
    for label, weight in enumerate(base["weights"]):
        groups[label] = []
        for _ in range(3 if label in marked else 1):
            groups[label].append(len(parent))
            parent.append(label)
            weights.append(weight if label in marked else 3*weight)
    old = set(map(tuple, base["edges"]))
    edges = {triple for triple in combinations_with_replacement(range(len(parent)), 3)
             if triple[0] != triple[2] and tuple(sorted(parent[v] for v in triple)) in old}
    for label in marked:
        a, b, c = groups[label]
        edges.update(((a, a, b), (b, b, c), (a, c, c), (a, b, c)))
    return {"weights": weights, "edges": [list(e) for e in sorted(edges)]}


class SinkSpace(ExchangeSpace):
    def __init__(self, n, marked_count):
        super().__init__(n)
        self.marked = frozenset(range(marked_count))
        self.coefficients = [6 if len(set(edge)) == 3 else 3 for edge in self.edges]
        self.allowed = []
        for index, edge in enumerate(self.edges):
            source = edge[0] if edge[0] == edge[1] else edge[1]
            if len(set(edge)) == 3 or source not in self.marked:
                self.allowed.append(index)
        self.allowed_mask = sum(1 << e for e in self.allowed)
        self.allowed_pair_states = [[None] + [e for e in pair if self.allowed_mask >> e & 1] for pair in self.pair_edges]

    def fill_allowed(self, mask, costs, rng, jitter):
        order = [e for e in self.allowed if not mask >> e & 1]
        order.sort(key=lambda e: costs[e]*(1+jitter*rng.random()), reverse=True)
        for e in order:
            if all(mask & other != other for other in self.by_edge[e]):
                mask |= 1 << e
        return mask

    def bonus(self, z):
        return 5*sum(z[i]**3 for i in self.marked)

    def augmented(self, mask, z):
        return 9*self.score(mask, self.costs(z)) + self.bonus(z)

    def coordinate(self, mask, z, a, b, minimum):
        affected = [e for e in self.selected(mask) if a in self.edges[e] or b in self.edges[e]]
        total = z[a]+z[b]
        def local(t):
            value = 5*(t**3 if a in self.marked else 0) + 5*((total-t)**3 if b in self.marked else 0)
            for e in affected:
                term = 9*self.coefficients[e]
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
            discriminant = bb*bb-3*aa*cc
            if discriminant >= 0:
                root = isqrt(discriminant)
                centers = [(-bb-root)//(3*aa), (-bb+root)//(3*aa)]
        elif bb:
            centers = [-cc//(2*bb)]
        for center in centers:
            points.update(t for t in range(center-2, center+3) if low <= t <= high)
        polynomial = lambda t: aa*t**3+bb*t*t+cc*t
        chosen = max(points, key=lambda t: (polynomial(t), -abs(t-z[a])))
        gain6 = polynomial(chosen)-polynomial(z[a])
        assert gain6 % 6 == 0
        out = z[:]
        out[a], out[b] = chosen, total-chosen
        return out, gain6//6

    def record(self, mask, z, with_expansion=False):
        assert not mask & ~self.allowed_mask and min(z) > 0
        base = self.artifact(mask, z, "marked-sink-search-base")
        checked = inspect(base)
        assert checked["valid"] and checked["K"] == self.score(mask, self.costs(z))
        s = sum(z[i]**3 for i in self.marked)
        augmented = 9*checked["K"]+5*s
        gap = augmented-5*sum(z)**3
        result = {"base_certificate": base, "base_inspection": checked, "marked": sorted(self.marked),
                  "sink_cube_sum": s, "augmented_numerator_A": augmented, "augmented_gap": gap,
                  "expanded_density": str(Fraction(augmented, 9*sum(z)**3)), "counterexample": gap > 0}
        if with_expansion or gap > 0:
            expanded = expand(base, self.marked)
            reception = inspect(expanded)
            assert reception["valid"] and reception["Q"] == 3*sum(z)
            assert reception["K"] == 3*augmented and reception["margin_9K_minus_5Q3"] == 27*gap
            result.update(expanded_certificate=expanded, expanded_inspection=reception)
        return result


def calibration():
    rng = random.Random(962000)
    counts = Counter()
    for n in range(2, 6):
        for k in range(1, min(3, n)+1):
            obj = SinkSpace(n, k)
            for _ in range(5):
                z = [rng.randrange(1, 7) for _ in range(n)]
                mask = obj.fill_allowed(0, obj.costs(z), rng, 2)
                rec = obj.record(mask, z, with_expansion=True)
                assert rec["augmented_gap"] <= 0  # Independently proved <=5-label base domain.
                counts["small_base_augmented_checks"] += 1
                counts["expanded_multisets"] += rec["expanded_inspection"]["checked_four_label_multisets"]
                for a, b in combinations(range(n), 2):
                    new_z, gain = obj.coordinate(mask, z, a, b, 1)
                    trial = z[:]
                    values = []
                    for t in range(1, z[a]+z[b]):
                        trial[a], trial[b] = t, z[a]+z[b]-t
                        values.append(obj.augmented(mask, trial))
                    assert obj.augmented(mask, new_z) == max(values) == obj.augmented(mask, z)+gain
                    counts["brute_augmented_coordinates"] += 1
    # Diagonal-only objective makes a dropped or unscaled sink bonus detectable.
    obj = SinkSpace(3, 1)
    z = [2, 3, 4]
    new_z, gain = obj.coordinate(0, z, 0, 1, 1)
    assert new_z == [4, 1, 4] and gain == 5*(4**3-2**3) == 280
    counts["diagonal_only_fixture"] += 1
    mixed = 1 << obj.index[1, 1, 2]
    new_z, gain = obj.coordinate(mixed, z, 0, 1, 1)
    assert new_z == [1, 4, 4] and gain == 721
    assert obj.augmented(mixed, z) == 1012 and obj.augmented(mixed, new_z) == 1733
    counts["mixed_edge_diagonal_fixture"] += 1
    # Illegal filling of a nonsink must fail actual expanded reception.
    bad = {"weights": [2, 1], "edges": [[0, 0, 1]]}
    assert not inspect(expand(bad, {0}))["valid"]
    counts["nonsink_negative_control"] += 1
    # Degenerate valid recursive baseline has exact equality, never strict gain.
    singleton = SinkSpace(1, 1).record(0, [3], with_expansion=True)
    assert singleton["augmented_gap"] == 0 and singleton["expanded_inspection"]["density"] == "5/9"
    counts["singleton_equality_fixture"] += 1
    return dict(counts)


def run(obj, seed, steps, q, minimum, cap, stop, positive_path):
    rng = random.Random(seed)
    counters = Counter()
    kind = ("cyclic_pruned", "random_legal", "sink_concentrated")[seed % 3]
    if kind == "cyclic_pruned":
        mask, z = obj.canonical(q)
        mask &= obj.allowed_mask
    elif kind == "sink_concentrated":
        z = [minimum]*obj.m
        z[rng.choice(sorted(obj.marked))] += q-sum(z)
        mask = 0
    else:
        raw = [rng.randrange(1, 100) for _ in range(obj.m)]
        free = q-minimum*obj.m
        z = [minimum+free*x//sum(raw) for x in raw]
        for i in range(q-sum(z)):
            z[i%obj.m] += 1
        mask = 0
    costs = obj.costs(z)
    mask = obj.fill_allowed(mask, costs, rng, 2)
    current = obj.augmented(mask, z)
    best = current, mask, z[:]
    completed = 0
    positive = None
    if current > 5*q**3:
        positive = obj.record(mask, z, with_expansion=True)
        positive_path.write_text(json.dumps(positive, indent=2)+"\n")
    for step in range(0 if positive is not None else steps):
        if step % 16 == 0 and stop():
            break
        completed += 1
        if step % 12 == 0:
            a, b = rng.sample(range(obj.m), 2)
            z, gain = obj.coordinate(mask, z, a, b, minimum)
            current += gain
            costs = obj.costs(z)
            counters["augmented_coordinates"] += 1
        else:
            base, protected = mask, 0
            mode = rng.randrange(3)
            if mode == 0:
                for p in rng.sample(range(len(obj.pairs)), rng.choice((1, 2, 3))):
                    e, f = obj.pair_edges[p]
                    old = e if base >> e & 1 else f if base >> f & 1 else None
                    options = [state for state in obj.allowed_pair_states[p] if state != old]
                    if not options:
                        continue
                    state = rng.choice(options)
                    base &= ~((1 << e) | (1 << f))
                    if state is not None:
                        protected |= 1 << state
            elif mode == 1:
                present = [e for e in obj.repeated if base >> e & 1]
                if present:
                    edge = rng.choice(present)
                    base &= ~(1 << edge)
                    pair = set(obj.edges[edge])
                    options = [e for e in obj.distinct if pair <= set(obj.edges[e]) and not base >> e & 1]
                    if options:
                        protected = 1 << rng.choice(options)
            else:
                absent = [e for e in obj.allowed if not base >> e & 1]
                if absent:
                    protected = sum(1 << e for e in rng.sample(absent, min(len(absent), rng.choice((1, 2, 3)))))
            assert not (base | protected) & ~obj.allowed_mask
            counters[f"proposal_mode_{mode}"] += 1
            proposed = obj.repair(base, protected, costs, cap, counters)
            if proposed is None:
                continue
            if step % 11 == 0:
                proposed = obj.fill_allowed(proposed, costs, rng, .3)
            value = 9*obj.score(proposed, costs)+obj.bonus(z)
            # Detect every positive feasible proposal before stochastic acceptance.
            if value > 5*q**3:
                positive = obj.record(proposed, z, with_expansion=True)
                positive_path.write_text(json.dumps(positive, indent=2)+"\n")
                best = value, proposed, z[:]
                break
            phase = ((3*step) % steps)/steps
            temperature = 9*(.0015*(1-phase)**2+.000002)
            if value >= current or rng.random() < exp(max(-700, (value-current)/(q**3*temperature))):
                current, mask = value, proposed
                counters["accepted_exchange"] += 1
        if current > best[0]:
            best = current, mask, z[:]
        if current > 5*q**3:
            positive = obj.record(mask, z, with_expansion=True)
            positive_path.write_text(json.dumps(positive, indent=2)+"\n")
            break
    return {"labels": obj.m, "marked_count": len(obj.marked), "seed": seed, "minimum_weight": minimum,
            "initialization": kind, "requested_steps": steps, "completed_steps": completed, "counter": dict(counters),
            "best": obj.record(best[1], best[2]), "positive_found": positive is not None}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sizes", type=int, nargs="+", default=[6, 7, 8, 9])
    parser.add_argument("--marked-counts", type=int, nargs="+", default=[1, 2, 3])
    parser.add_argument("--restarts", type=int, default=3)
    parser.add_argument("--steps", type=int, default=6000)
    parser.add_argument("--denominator", type=int, default=3600)
    parser.add_argument("--repair-node-cap", type=int, default=400)
    parser.add_argument("--cpu-limit", type=float, default=54)
    parser.add_argument("--wall-limit", type=float, default=85)
    parser.add_argument("--output", type=Path, default=HERE / "sink-search-result.json")
    args = parser.parse_args()
    cpu0, wall0 = time.process_time(), time.monotonic()
    stop = lambda: time.process_time()-cpu0 >= args.cpu_limit or time.monotonic()-wall0 >= args.wall_limit
    result = {"calibration": calibration(), "runs": []}
    spaces = {(n, k): SinkSpace(n, k) for n in args.sizes for k in args.marked_counts}
    positive_path = args.output.with_name("sink-search-counterexample.json")
    found = False
    for restart in range(args.restarts):
        for distributed in (False, True):
            for n in args.sizes:
                for k in args.marked_counts:
                    if stop() or found:
                        break
                    minimum = max(1, args.denominator//(12*n)) if distributed else 1
                    seed = 962100 + 1000*restart + 100*distributed + 10*n+k
                    rec = run(spaces[n, k], seed, args.steps, args.denominator, minimum,
                              args.repair_node_cap, stop, positive_path)
                    result["runs"].append(rec)
                    found = rec["positive_found"]
                if stop() or found:
                    break
            if stop() or found:
                break
        if stop() or found:
            break
    def maximum(records):
        return max(records, key=lambda rec: rec["augmented_gap"]) if records else None
    result["best"] = maximum([r["best"] for r in result["runs"]])
    result["best_distributed"] = maximum([r["best"] for r in result["runs"] if r["minimum_weight"] > 1])
    for key in ("best", "best_distributed"):
        if result[key] is not None:
            rec = result[key]
            expanded = expand(rec["base_certificate"], rec["marked"])
            reception = inspect(expanded)
            assert reception["valid"] and reception["K"] == 3*rec["augmented_numerator_A"]
            assert reception["margin_9K_minus_5Q3"] == 27*rec["augmented_gap"]
            result[key] = rec | {"expanded_certificate": expanded, "expanded_inspection": reception}
    result["counterexample_found"] = found
    result["resource_cutoff"] = stop()
    result["environment"] = {"python": sys.version, "platform": platform.platform(), "cpu_seconds": time.process_time()-cpu0,
                             "wall_seconds": time.monotonic()-wall0, "peak_rss_bytes": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}
    result["source_sha256"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    result["dependency_sha256"] = {name: hashlib.sha256((HERE/name).read_bytes()).hexdigest()
                                    for name in ("overlap-search.py", "search.py", "template.py")}
    result["arguments"] = vars(args) | {"output": str(args.output)}
    args.output.write_text(json.dumps(result, separators=(",", ":"))+"\n")
    print(json.dumps({"runs": len(result["runs"]), "environment": result["environment"], "cutoff": result["resource_cutoff"],
                      "counterexample": found, "best_gap": result["best"]["augmented_gap"] if result["best"] else None,
                      "expanded_density": result["best"]["expanded_density"] if result["best"] else None}, indent=2))


if __name__ == "__main__":
    main()
