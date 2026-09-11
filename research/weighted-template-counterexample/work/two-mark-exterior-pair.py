"""Fresh exterior campaign beyond the new missing-pair second-moment theorem."""

from collections import Counter
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import random
import resource
import time

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location("exterior", HERE/"two-mark-exterior.py")
E = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(E)
BASE_LINE = E.line_best
BASE_PAIR_REASON = E.pair_reason
SEED = 20260912033
MAX_SWEEPS = 80
CPU_LIMIT = 10.0
WALL_LIMIT = 35.0


def pair_reason(weights, rows, scores, m, c):
    reason = BASE_PAIR_REASON(weights, rows, scores, m, c)
    if reason is not None:
        return reason
    N = sum(weights)
    Q = sum(w*w for w in weights)
    if 3*(Q+2*weights[m]*weights[c]) <= N*N:
        return "pair_moment"
    return None


def line_best(point, a, b, details=False):
    _, old_pieces = BASE_LINE(point, a, b, True)
    weights = point[0]
    N = sum(weights)
    qpoly = [sum(w*w for w in weights), 2*(weights[a]-weights[b]), 2]
    eta = [int(i == a)-int(i == b) for i in range(len(weights))]
    answer, pieces = None, []
    for old in old_pieces or []:
        m, c = old["mark"], old["target"]
        pairq = E.add(qpoly, E.scale(E.mul([weights[m], eta[m]], [weights[c], eta[c]]), 2))
        strict = E.add(E.scale(pairq, -3), [N*N+1])
        intervals = E.cut_by(strict, old["intervals"])
        if not intervals:
            continue
        minimum = E.minimize(old["polynomial"], intervals)
        chosen = (minimum[0], minimum[1], minimum[2], m, c)
        if answer is None or chosen < answer:
            answer = chosen
        if details:
            pieces.append({"mark": m, "target": c, "intervals": intervals,
                           "polynomial": old["polynomial"], "pair_moment_polynomial": pairq,
                           "minimum": minimum})
    return answer, pieces if details else None


# These substitutions affect only this process's imported module namespace.
# All on-disk sources and all previous results remain untouched.
E.pair_reason = pair_reason
E.line_best = line_best


def calibration():
    start = time.process_time()
    rng = random.Random(SEED-1)
    counts = Counter()
    fixtures = []
    for n in (4, 5, 6):
        N = 60*n
        for _ in range(4):
            cuts = [0]+sorted(rng.sample(range(1, N), n-1))+[N]
            fixtures.append(([cuts[j+1]-cuts[j] for j in range(n)], E.OLD.orientation(n, rng)))
    for _ in range(6):
        rows = E.OLD.orientation(5, rng)
        for a, b in ((0, 1), (0, 2), (3, 0), (4, 0)):
            E.OLD.direct_arc(rows, a, b)
        fixtures.append(([40, 20, 20, 20, 20], rows))
    for weights, rows in fixtures:
        point = E.state(weights, rows)
        N = sum(weights)
        counts["actual_tournament"] += 1
        for a, b in E.combinations(range(len(weights)), 2):
            chosen, pieces = line_best(point, a, b, True)
            predicted = {(v["mark"], v["target"], t) for v in pieces
                         for lo, hi in v["intervals"] for t in range(lo, hi+1)}
            direct, options, flags = set(), [], {}
            for t in range(1-weights[a], weights[b]):
                ww = weights.copy()
                ww[a] += t
                ww[b] -= t
                ds, S = E.OLD.energy(ww, rows)
                if E.status(ww, rows, ds, S, point[4]):
                    continue
                Q = sum(w*w for w in ww)
                for m in range(len(weights)):
                    for c in range(len(weights)):
                        if BASE_PAIR_REASON(ww, rows, ds, m, c) is not None:
                            continue
                        test = 3*(Q+2*ww[m]*ww[c])-N*N
                        flags.setdefault((m, c), set()).add((test > 0)-(test < 0))
                        counts["threshold_equality"] += int(test == 0)
                        if test > 0:
                            H = 9*S-4*N**3-27*ww[c]*(ds[m]-ww[c])**2
                            direct.add((m, c, t))
                            options.append((H, abs(t), t, m, c))
                counts["globally_unscreened_point"] += 1
            assert predicted == direct
            assert chosen == (min(options) if options else None)
            counts["coordinate_line"] += 1
            counts["pair_threshold_crossing_domain"] += sum(-1 in f and 1 in f for f in flags.values())
    assert counts["threshold_equality"] and counts["pair_threshold_crossing_domain"]
    return {"passed": True, "counts": dict(counts), "cpu_seconds": time.process_time()-start}


def main():
    started, wall = time.process_time(), time.monotonic()
    snapshot = {"logical_cpu": os.cpu_count(), "load": os.getloadavg(),
                "one_process": True, "escalation": False}
    checked = calibration()
    print(json.dumps({"calibration": checked}), flush=True)
    rng = random.Random(SEED)
    history, records = [], {}
    search_started, search_wall = time.process_time(), time.monotonic()
    stop = None
    for n in (7, 8, 9, 10, 11, 12):
        row = {"n": n, "seed_attempts": 0, "completed_sweeps": 0, "moves": []}
        history.append(row)
        point = None
        for attempt in range(256):
            if time.process_time()-search_started >= CPU_LIMIT or time.monotonic()-search_wall >= WALL_LIMIT:
                stop = "resource_limit_between_complete_operations"
                break
            rows = E.OLD.orientation(n, rng)
            small = [rng.randrange(1, 5) for _ in range(n-4)]
            s, z = rng.randrange(220, 281), rng.randrange(90, 141)
            rest = 720-s-z-sum(small)
            first = rest//2+rng.randrange(-25, 26)
            weights = [s, z, first, rest-first]+small
            for a, b in ((0, 1), (0, 2), (3, 0)):
                E.OLD.direct_arc(rows, a, b)
            trial = E.state(weights, rows)
            row["seed_attempts"] += 1
            if trial[-1] is not None:
                point = trial
                break
        if stop:
            row["termination"] = stop
            break
        if point is None:
            row["termination"] = "no_screen_passing_seed"
            continue
        row["initial_H"] = point[-1][0]
        records[str(n)] = E.serialize(point, {"seed_attempt": attempt})
        for sweep in range(MAX_SWEEPS):
            if time.process_time()-search_started >= CPU_LIMIT or time.monotonic()-search_wall >= WALL_LIMIT:
                stop = "resource_limit_between_complete_neighborhoods"
                break
            improved, move, _ = E.neighborhood(point)
            row["completed_sweeps"] += 1
            if improved[-1][0] == point[-1][0]:
                row["termination"] = "exact_coordinate_and_single_arc_stationary"
                break
            assert improved[-1][0] < point[-1][0]
            point = improved
            row["moves"].append({"H": point[-1][0], "move": move})
            records[str(n)] = E.serialize(point, {"sweep": sweep})
            if point[-1][0] < 0:
                cert = E.OLD.convert(point[0], point[1], point[-1])
                (HERE/"two-mark-exterior-pair-strict-candidate.json").write_text(
                    json.dumps({"record": records[str(n)], "template": cert}, indent=2)+"\n")
                print(json.dumps({"strict_counterexample": records[str(n)], "template": cert}), flush=True)
                stop = "strict_counterexample"
                break
        else:
            row["termination"] = "sweep_limit"
        row["final_H"] = point[-1][0]
        if stop:
            row["termination"] = stop
            break
    search_cpu, search_elapsed = time.process_time()-search_started, time.monotonic()-search_wall
    search_counts = dict(E.COUNT)
    final_started = time.process_time()
    full_count = 0
    for n, data in records.items():
        point = E.state(data["weights"], data["rows"])
        assert point[-1] == tuple(data["best_pair"])
        _, m, c = point[-1]
        data["pair_q_numerator"] = sum(w*w for w in point[0])+2*point[0][m]*point[0][c]
        assert 3*data["pair_q_numerator"] > sum(point[0])**2
        data["template"] = E.OLD.convert(point[0], point[1], point[-1])
        full_count += data["template"]["four_multiset_count"]
        neighbor, move, detail = E.neighborhood(point, detailed=True)
        data["stationarity"] = {"complete": True, "minimum_neighbor_H": neighbor[-1][0],
                                "minimum_delta": neighbor[-1][0]-point[-1][0],
                                "best_move": move,
                                "coordinate_and_single_arc_stationary": neighbor[-1][0] == point[-1][0],
                                **detail}
    result = {"passed": True, "counterexample_found": any(r["best_pair"][0] < 0 for r in records.values()),
              "new_required_region": "3*(sum(w_i^2)+2*w_mark*w_target) > N^2",
              "seed": SEED, "N": 720, "planned_seed_slots": 6,
              "started_seed_slots": len(history), "screen_passing_starts": len(records),
              "maximum_sweeps_per_start": MAX_SWEEPS, "history": history,
              "stop_reason": stop or "planned_points_completed", "records": records,
              "calibration": checked, "search_count": search_counts,
              "exact_saved_four_multiset_count": full_count, "partial_neighborhoods": 0,
              "search_cpu_seconds": search_cpu, "search_wall_seconds": search_elapsed,
              "final_check_cpu_seconds": time.process_time()-final_started,
              "cpu_seconds": time.process_time()-started, "wall_seconds": time.monotonic()-wall,
              "peak_rss_bytes": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
              "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              "exterior_source_sha256": hashlib.sha256((HERE/"two-mark-exterior.py").read_bytes()).hexdigest(),
              "resource_snapshot": snapshot}
    (HERE/"two-mark-exterior-pair-result.json").write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps({k: v for k, v in result.items() if k not in ("records", "history")}, indent=2))


if __name__ == "__main__":
    main()
