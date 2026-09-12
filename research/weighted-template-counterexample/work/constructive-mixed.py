"""One bounded exact balanced-weight pilot for a nine-insertion mixed cycle."""

from __future__ import annotations

import resource
import signal

resource.setrlimit(resource.RLIMIT_CPU, (7, 8))

import argparse
import hashlib
import json
import os
import platform
import sys
import time
from itertools import combinations_with_replacement
from pathlib import Path

from template import inspect, score


ROOT = Path(__file__).resolve().parent
MACRO = (0, 0, 0, 1, 1, 1, 2, 2, 2)
CYCLIC = {(0, 0, 1), (1, 1, 2), (0, 2, 2), (0, 1, 2)}
OLD = frozenset(
    e for e in combinations_with_replacement(range(9), 3)
    if tuple(sorted(MACRO[i] for i in e)) in CYCLIC
)


def edge(*labels):
    return tuple(sorted(labels))


INSERTED = frozenset(
    edge(*e) for e in (
        (0, 0, 6), (3, 3, 0), (6, 6, 3),
        (1, 1, 0), (4, 4, 3), (7, 7, 6),
        (0, 1, 6), (3, 4, 0), (6, 7, 3),
    )
)
FORCED = frozenset(edge(*e) for e in ((6, 6, 0), (0, 0, 3), (3, 3, 6)))
ARMS = ((0, 1, 3, 4, 5, 6), (3, 4, 6, 7, 8, 0), (6, 7, 0, 1, 2, 3))


def delta(weights, details=False):
    a, p, alpha, b, q, beta, c, r, gamma = weights
    add = 3 * (a*a*c + b*b*a + c*c*b + p*p*a + q*q*b + r*r*c)
    add += 6 * (a*p*c + b*q*a + c*r*b)
    reciprocal = 3 * (c*c*a + a*a*b + b*b*c)
    shared = 6*a*b*c
    yes_cost = shared
    no_cost = 0
    residual = 0
    arms = []
    for x, t, y, u, rest, z in (
        (a, p, b, q, beta, c),
        (b, q, c, r, gamma, a),
        (c, r, a, p, alpha, b),
    ):
        h, j, v, spoke, other = 3*x*x, 3*t*t, 6*x*t, 6*x*z, 6*t*z
        left = spoke + min(j, v)
        right = h + min(v, j + other)
        d, jc = 6*y*u*z, 3*u*u*z
        rr = min(jc, d)
        aa, bb = u*left, u*right
        yes_cost += min(aa, bb) + rr
        no_cost += min(aa + rr, bb + d)
        residual += rest * min(left, right)
        if details:
            arms.append(dict(left=left, right=right, A=aa, B=bb, D=d, Jc=jc, R=rr))
    result = add - reciprocal - min(yes_cost, no_cost) - residual
    if not details:
        return result
    return dict(delta=result, inserted_gain=add, reciprocal_cost=reciprocal,
                core_abc_deleted=yes_cost <= no_cost,
                core_costs=[yes_cost, no_cost], residual_cost=residual, arms=arms)


def cost(e, weights):
    a, b, c = e
    return (6 if a < b < c else 3) * weights[a]*weights[b]*weights[c]


def cheaper(first, second, weights):
    return first if sum(cost(e, weights) for e in first) <= sum(cost(e, weights) for e in second) else second


def build(weights):
    data = delta(weights, True)
    deleted = set(FORCED)
    take_t = data["core_abc_deleted"]
    if take_t:
        deleted.add(edge(0, 3, 6))
    for a, p, b, q, residual, c in ARMS:
        def choices(target):
            h, j = edge(a, a, target), edge(p, p, target)
            u, v, w = edge(a, c, target), edge(a, p, target), edge(p, c, target)
            left = {u} | cheaper({j}, {v}, weights)
            right = {h} | cheaper({v}, {j, w}, weights)
            return left, right
        left, right = choices(residual)
        deleted.update(cheaper(left, right, weights))
        left, right = choices(q)
        jc, d = edge(q, q, c), edge(b, q, c)
        rr = cheaper({jc}, {d}, weights)
        if take_t:
            deleted.update(cheaper(left, right, weights))
            deleted.update(rr)
        else:
            deleted.update(cheaper(left | rr, right | {d}, weights))
    assert deleted <= OLD and not (INSERTED & OLD)
    certificate = {"weights": list(weights), "edges": [list(e) for e in sorted((OLD-deleted) | INSERTED)]}
    baseline = {"weights": list(weights), "edges": [list(e) for e in sorted(OLD)]}
    received = inspect(certificate)
    assert received["valid"], received
    assert received["K"] - score(baseline)["K"] == data["delta"]
    return dict(certificate=certificate, inspection=received,
                deleted=[list(e) for e in sorted(deleted)], formula=data)


def raw_clauses():
    present = OLD | INSERTED
    result = []
    for four in combinations_with_replacement(range(9), 4):
        faces = frozenset(four[:i] + four[i+1:] for i in range(4))
        if faces <= present:
            old = faces & OLD
            assert old
            result.append({"four": list(four), "old_faces": [list(e) for e in sorted(old)]})
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "constructive-mixed-result.json")
    args = parser.parse_args()
    started = time.monotonic()
    record = dict(status="running", scope="one exact positive balanced grid, nine prescribed insertions",
                  resource_plan=dict(cpu_soft_seconds=7, cpu_hard_seconds=8, memory_allowance_bytes=200000000,
                                     worker_count=1, grid_class_total=12, planned_states=166375),
                  python=sys.version, platform=platform.platform(), load_average=os.getloadavg(),
                  source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                  receiver_sha256=hashlib.sha256((ROOT / "template.py").read_bytes()).hexdigest(),
                  invocation=list(sys.argv), visited_states=0, attempted_pilots=1)
    def stop(signum, frame):
        raise TimeoutError("process CPU soft guard reached")
    signal.signal(signal.SIGXCPU, stop)
    try:
        record["literal_raw_clauses"] = raw_clauses()
        record["fixed_presearch_checks"] = [build(w) for w in (
            (1,1,1,1,1,1,1,1,1),
            (1,4,1,3,1,2,2,3,1),
            (4,1,1,1,2,3,2,1,3),
        )]
        rows = [(x, y, 12-x-y) for x in range(1,11) for y in range(1,12-x)]
        incumbents = {}
        best = None
        improvement_count = 0
        search_started = time.process_time()
        for aa in rows:
            for bb in rows:
                for cc in rows:
                    weights = aa + bb + cc
                    change = delta(weights)
                    record["visited_states"] += 1
                    if change > 0:
                        improvement_count += 1
                        record["positive_delta_state_count"] = improvement_count
                    if best is None or change > best[0]:
                        best = (change, weights)
                        record["best_seen"] = {"delta": change, "weights": list(weights)}
                    # Preserve the optimum for each center-weight ordering as a
                    # small deterministic set spanning asymmetric regions.
                    centers = weights[0], weights[3], weights[6]
                    key = tuple(sorted(range(3), key=lambda i: (centers[i], i)))
                    if key not in incumbents or change > incumbents[key][0]:
                        incumbents[key] = (change, weights)
                    if record["visited_states"] % 4096 == 0:
                        if time.process_time() - search_started > 5:
                            raise TimeoutError("five process CPU second pilot guard reached")
        record["search_cpu_seconds"] = time.process_time() - search_started
        record["positive_delta_state_count"] = improvement_count
        record["best"] = build(best[1])
        record["ordering_incumbents"] = [dict(ordering=list(k), **build(v[1])) for k,v in sorted(incumbents.items())]
        record["status"] = "complete"
        assert record["visited_states"] == record["resource_plan"]["planned_states"]
    except BaseException as error:
        record["status"] = "failed_or_censored"
        record["error"] = f"{type(error).__name__}: {error}"
        raise
    finally:
        record["process_cpu_seconds_before_export"] = time.process_time()
        record["wall_seconds_before_export"] = time.monotonic() - started
        record["peak_rss_bytes"] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        args.output.write_text(json.dumps(record, indent=2) + "\n")
        print(json.dumps({k: record[k] for k in ("status", "visited_states", "process_cpu_seconds_before_export", "peak_rss_bytes")}))


if __name__ == "__main__":
    main()
