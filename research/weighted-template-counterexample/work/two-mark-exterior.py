"""Exact all-mark coordinate search outside proved two-mark regions."""

from collections import Counter
from fractions import Fraction
import hashlib
import importlib.util
from itertools import combinations
import json
from math import isqrt
from pathlib import Path
import random
import resource
import time

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location("frozen_two_mark", HERE/"two-mark-search.py")
OLD = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(OLD)
TOTAL = 720
SEED = 20260912031
SIZES = (7, 8, 9, 10, 11, 12)
RESTARTS_PER_SIZE = 8
MAX_SWEEPS = 14
SEARCH_CPU_LIMIT = 28.0
SEARCH_WALL_LIMIT = 60.0
COUNT = Counter()


def value(poly, t):
    result = 0
    for c in reversed(poly):
        result = result*t+c
    return result


def add(a, b):
    return [(a[i] if i < len(a) else 0)+(b[i] if i < len(b) else 0)
            for i in range(max(len(a), len(b)))]


def scale(a, c):
    return [c*x for x in a]


def mul(a, b):
    out = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] += x*y
    return out


def critical_centers(poly):
    pp = list(poly)+[0]*(4-len(poly))
    _, c, b, a = pp
    if a:
        disc = b*b-3*a*c
        if disc >= 0:
            r = isqrt(disc)
            return [(-b-r)//(3*a), (-b+r)//(3*a)]
    elif b:
        return [-c//(2*b)]
    return []


def merge(intervals):
    out = []
    for lo, hi in sorted(intervals):
        if lo > hi:
            continue
        if out and lo <= out[-1][1]+1:
            out[-1] = (out[-1][0], max(hi, out[-1][1]))
        else:
            out.append((lo, hi))
    return out


def intersect(a, b):
    return merge((max(x, u), min(y, v)) for x, y in a for u, v in b
                 if max(x, u) <= min(y, v))


def nonpositive(poly, lo, hi):
    """All integer t in [lo,hi] with a degree-at-most-three polynomial <= 0."""
    if lo > hi:
        return []
    cuts = {lo, hi}
    for center in critical_centers(poly):
        cuts.update(max(lo, min(hi, j)) for j in range(center-2, center+4))
    cuts = sorted(cuts)
    answer = []
    if len(cuts) == 1:
        return [(lo, hi)] if value(poly, lo) <= 0 else []
    for left, right in zip(cuts, cuts[1:]):
        pl, pr = value(poly, left), value(poly, right)
        if pl <= 0 and pr <= 0:
            answer.append((left, right))
        elif pl > 0 and pr > 0:
            continue
        else:
            a, b = left, right
            if pl <= 0:
                while b-a > 1:
                    mid = (a+b)//2
                    if value(poly, mid) <= 0:
                        a = mid
                    else:
                        b = mid
                answer.append((left, a))
            else:
                while b-a > 1:
                    mid = (a+b)//2
                    if value(poly, mid) <= 0:
                        b = mid
                    else:
                        a = mid
                answer.append((b, right))
    return merge(answer)


def cut_by(poly, intervals):
    return merge(piece for lo, hi in intervals for piece in nonpositive(poly, lo, hi))


def minimize(poly, intervals):
    options = []
    for lo, hi in intervals:
        points = {lo, hi}
        for c in critical_centers(poly):
            points.update(t for t in range(c-2, c+3) if lo <= t <= hi)
        if lo <= 0 <= hi:
            points.add(0)
        options.extend((value(poly, t), abs(t), t) for t in points)
    return min(options) if options else None


def lower_q_threshold(N):
    # Largest integer Q in the analytically excluded small-q interval.
    def excluded(q):
        a = 9*N*N-21*q
        return a >= 0 and a*a >= 32*N**4
    lo, hi = 0, N*N
    while hi-lo > 1:
        mid = (lo+hi)//2
        if excluded(mid):
            lo = mid
        else:
            hi = mid
    assert excluded(lo) and not excluded(lo+1)
    return lo


Q_CACHE = {}


def q_threshold(N):
    if N not in Q_CACHE:
        Q_CACHE[N] = lower_q_threshold(N)
    return Q_CACHE[N]


def cycles(rows):
    return [triple for triple in combinations(range(len(rows)), 3)
            if all(sum(rows[i] >> j & 1 for j in triple if j != i) == 1 for i in triple)]


def distance(weights, cycle_list):
    N = sum(weights)
    assert N % 3 == 0
    return min((2*(N-sum(min(weights[j], N//3) for j in tri)), tri)
               for tri in cycle_list) if cycle_list else (None, None)


def exterior_intervals(weights, cycle_list, a, b):
    N = sum(weights)
    lo, hi = 1-weights[a], weights[b]-1
    cap = N//3
    cuts = sorted({lo, hi, max(lo, min(hi, cap-weights[a])),
                   max(lo, min(hi, weights[b]-cap))})
    bad = []
    eta = {a: 1, b: -1}
    def D(t, tri):
        return 2*(N-sum(min(weights[j]+eta.get(j, 0)*t, cap) for j in tri))
    for tri in cycle_list:
        if len(cuts) == 1:
            if 30*D(lo, tri) <= N:
                bad.append((lo, hi))
            continue
        for left, right in zip(cuts, cuts[1:]):
            dl, dr = D(left, tri), D(right, tri)
            slope = (dr-dl)//(right-left)
            assert dl+slope*(right-left) == dr
            bad.extend(nonpositive([30*(dl-slope*left)-N, 30*slope], left, right))
    answer, next_lo = [], lo
    for left, right in merge(bad):
        if next_lo < left:
            answer.append((next_lo, left-1))
        next_lo = max(next_lo, right+1)
    if next_lo <= hi:
        answer.append((next_lo, hi))
    return answer


def status(weights, rows, scores, S, cycle_list=None):
    N = sum(weights)
    q = sum(w*w for w in weights)
    cycle_list = cycles(rows) if cycle_list is None else cycle_list
    dist, _ = distance(weights, cycle_list)
    reasons = []
    if dist is not None and 30*dist <= N:
        reasons.append("cycle_ball")
    if 9*S >= 5*N**3:
        reasons.append("energy")
    if q <= q_threshold(N):
        reasons.append("small_q")
    if 5*q >= 3*N*N:
        reasons.append("large_q")
    return reasons


def pair_reason(weights, rows, scores, m, c):
    s, z = weights[m], weights[c]
    p = scores[m]-z
    if not rows[m] >> c & 1 or not 0 < p < s:
        return "ineligible"
    if scores[m]+s == sum(weights):
        return "source"
    u = s-p
    if 5*u**3+27*z*(s*(z-2*scores[c])-u*u) >= 0:
        return "marked_reversal"
    return None


def select(weights, rows, scores, S, cycle_list=None, filtered=True):
    if filtered and status(weights, rows, scores, S, cycle_list):
        return None
    N = sum(weights)
    answer = []
    for m, s in enumerate(weights):
        for c, z in enumerate(weights):
            p = scores[m]-z
            if rows[m] >> c & 1 and 0 < p < s:
                if not filtered or pair_reason(weights, rows, scores, m, c) is None:
                    answer.append((9*S-4*N**3-27*z*p*p, m, c))
    return min(answer) if answer else None


def state(weights, rows):
    scores, S = OLD.energy(weights, rows)
    cc = cycles(rows)
    return (weights, rows, scores, S, cc, select(weights, rows, scores, S, cc))


def transfer_polynomial(weights, rows, scores, S, a, b):
    eta = [int(i == a)-int(i == b) for i in range(len(weights))]
    eps = [((row >> a) & 1)-((row >> b) & 1) for row in rows]
    e1 = sum(e*d*d+2*w*d*f for w, d, e, f in zip(weights, scores, eta, eps))
    e2 = sum(2*e*d*f+w*f*f for w, d, e, f in zip(weights, scores, eta, eps))
    e3 = sum(e*f*f for e, f in zip(eta, eps))
    poly = [9*S, 27*(weights[a]**2-weights[b]**2+e1),
            27*(weights[a]+weights[b]+e2), 27*e3]
    return poly, eta, eps


def line_best(point, a, b, details=False):
    weights, rows, scores, S, cc, _ = point
    N = sum(weights)
    base, eta, eps = transfer_polynomial(weights, rows, scores, S, a, b)
    q = [sum(w*w for w in weights), 2*(weights[a]-weights[b]), 2]
    intervals = [(1-weights[a], weights[b]-1)]
    intervals = cut_by(add(base, [1-5*N**3]), intervals)
    intervals = cut_by(add(scale(q, -1), [q_threshold(N)+1]), intervals)
    intervals = cut_by(add(scale(q, 5), [1-3*N*N]), intervals)
    if intervals:
        intervals = intersect(intervals, exterior_intervals(weights, cc, a, b))
    if not intervals:
        return None, [] if details else None
    answer = None
    retained = []
    allmask = (1 << len(weights))-1
    for m, s in enumerate(weights):
        if rows[m] == allmask ^ (1 << m):
            continue
        for c, z in enumerate(weights):
            if not rows[m] >> c & 1:
                continue
            p = [scores[m]-z, eps[m]-eta[c]]
            sp = [s, eta[m]]
            zp = [z, eta[c]]
            u = add(sp, scale(p, -1))
            domain = cut_by(add(scale(p, -1), [1]), intervals)
            domain = cut_by(add(scale(u, -1), [1]), domain)
            if not domain:
                continue
            dc = [scores[c], eps[c]]
            reversal = add(scale(mul(mul(u, u), u), 5),
                           scale(mul(zp, add(mul(sp, add(zp, scale(dc, -2))),
                                             scale(mul(u, u), -1))), 27))
            domain = cut_by(add(reversal, [1]), domain)
            if not domain:
                continue
            poly = add(add(base, [-4*N**3]), scale(mul(zp, mul(p, p)), -27))
            minimum = minimize(poly, domain)
            candidate = (minimum[0], minimum[1], minimum[2], m, c)
            if answer is None or candidate < answer:
                answer = candidate
            if details:
                retained.append({"mark": m, "target": c, "intervals": domain,
                                 "polynomial": poly, "minimum": minimum})
    return answer, retained if details else None


def transfer_state(point, a, b, chosen):
    weights, rows = point[:2]
    ww = weights.copy()
    ww[a] += chosen[2]
    ww[b] -= chosen[2]
    new = state(ww, rows)
    assert new[-1] is not None and new[-1][0] == chosen[0]
    return new


def neighborhood(point, deadline=None, detailed=False):
    weights, rows, scores, S, cc, best = point
    answer, move = point, {"kind": "stay"}
    line_data, arc_data = [], []
    for a, b in combinations(range(len(weights)), 2):
        if deadline:
            deadline()
        chosen, pieces = line_best(point, a, b, detailed)
        COUNT["coordinate_lines"] += 1
        if detailed:
            line_data.append({"labels": [a, b], "minimum": chosen, "pieces": pieces})
        if chosen is not None and chosen[0] < answer[-1][0]:
            answer = transfer_state(point, a, b, chosen)
            move = {"kind": "coordinate", "labels": [a, b], "transfer": chosen[2],
                    "selected_mark": answer[-1][1:]}
    for a, b in combinations(range(len(weights)), 2):
        if deadline:
            deadline()
        rr, ds = rows.copy(), scores.copy()
        ss = OLD.flip(weights, rr, ds, S, a, b)
        candidate = state(weights, rr)
        assert candidate[2] == ds and candidate[3] == ss
        COUNT["single_arc_neighbors"] += 1
        chosen = candidate[-1]
        if detailed:
            raw = select(weights, rr, ds, ss, filtered=False)
            reasons = status(weights, rr, ds, ss, candidate[4])
            arc_data.append({"labels": [a, b], "minimum": chosen,
                             "raw_minimum": raw, "global_rejection": reasons,
                             "raw_pair_rejection": pair_reason(weights, rr, ds, raw[1], raw[2])
                             if raw else "no_eligible_pair"})
        if chosen is not None and chosen[0] < answer[-1][0]:
            answer, move = candidate, {"kind": "single_arc", "labels": [a, b]}
    return answer, move, {"coordinates": line_data, "arc_flips": arc_data}


def calibration():
    start = time.process_time()
    rng = random.Random(SEED-1)
    counts = Counter()
    for _ in range(900):
        poly = [rng.randrange(-50, 51) for _ in range(4)]
        lo, hi = -rng.randrange(1, 30), rng.randrange(1, 30)
        actual = {t for a, b in nonpositive(poly, lo, hi) for t in range(a, b+1)}
        assert actual == {t for t in range(lo, hi+1) if value(poly, t) <= 0}
        best = minimize(poly, [(lo, hi)])
        assert best[0] == min(value(poly, t) for t in range(lo, hi+1))
        counts["general_polynomial"] += 1
    for n in range(4, 8):
        N = 60*n
        for fixture in range(4):
            if fixture == 0:
                small = n-3
                base, rem = divmod(N-small, 3)
                weights = [base+int(i < rem) for i in range(3)]+[1]*small
            else:
                cuts = [0]+sorted(rng.sample(range(1, N), n-1))+[N]
                weights = [cuts[j+1]-cuts[j] for j in range(n)]
            rows = OLD.orientation(n, rng)
            if fixture == 0:
                for a, b in ((0, 1), (1, 2), (2, 0)):
                    OLD.direct_arc(rows, a, b)
            point = state(weights, rows)
            counts["actual_tournament"] += 1
            for a, b in combinations(range(n), 2):
                chosen, detail = line_best(point, a, b, True)
                pred = {(d["mark"], d["target"], t)
                        for d in detail or [] for lo, hi in d["intervals"] for t in range(lo, hi+1)}
                brute, membership = [], set()
                ball_flags = set()
                for t in range(1-weights[a], weights[b]):
                    ww = weights.copy()
                    ww[a] += t
                    ww[b] -= t
                    ds, ss = OLD.energy(ww, rows)
                    dist, _ = distance(ww, point[4])
                    ball_flags.add(dist is not None and 30*dist <= N)
                    if status(ww, rows, ds, ss, point[4]):
                        counts["screened_integer_point"] += 1
                        continue
                    for m in range(n):
                        for c in range(n):
                            if pair_reason(ww, rows, ds, m, c) is None:
                                membership.add((m, c, t))
                                brute.append((9*ss-4*N**3-27*ww[c]*(ds[m]-ww[c])**2, abs(t), t, m, c))
                                if not (rows[m] >> c & 1 and 0 < point[2][m]-weights[c] < weights[m]):
                                    counts["newly_eligible_pair_point"] += 1
                    counts["unscreened_integer_point"] += 1
                assert pred == membership
                assert chosen == (min(brute) if brute else None)
                counts["complete_coordinate_line"] += 1
                counts["cycle_cap_crossing_line"] += int(len(ball_flags) == 2)
    assert counts["newly_eligible_pair_point"] > 0 and counts["cycle_cap_crossing_line"] > 0
    return {"passed": True, "counts": dict(counts), "cpu_seconds": time.process_time()-start}


def serialize(point, origin, use_raw=False):
    weights, rows, scores, S, cc, best = point
    raw = select(weights, rows, scores, S, cc, filtered=False)
    selected = raw if use_raw else best or raw
    dist, tri = distance(weights, cc)
    return {"weights": weights.copy(), "rows": rows.copy(), "scores": scores, "S": S,
            "N": sum(weights), "best_pair": selected, "filtered_best_pair": best,
            "global_rejection": status(weights, rows, scores, S, cc),
            "pair_rejection": pair_reason(weights, rows, scores, selected[1], selected[2])
            if selected else "no_eligible_pair", "minimum_cycle_distance": dist,
            "closest_cycle": tri, "q_numerator": sum(w*w for w in weights),
            "origin": origin}


class StopSearch(Exception):
    pass


def main():
    process_start, wall_start = time.process_time(), time.monotonic()
    calibration_data = calibration()
    assert calibration_data["cpu_seconds"] < 6
    print(json.dumps({"calibration": calibration_data}), flush=True)
    rng = random.Random(SEED)
    campaign_start, campaign_wall = time.process_time(), time.monotonic()
    records, raw_records, history = {}, {}, []
    stop_reason = None

    def deadline():
        if time.process_time()-campaign_start >= SEARCH_CPU_LIMIT:
            raise StopSearch("cpu_limit")
        if time.monotonic()-campaign_wall >= SEARCH_WALL_LIMIT:
            raise StopSearch("wall_limit")

    def remember(point, origin):
        n = len(point[0])
        raw = select(*point[:4], point[4], filtered=False)
        exterior = distance(point[0], point[4])[0]
        if raw and (exterior is None or 30*exterior > sum(point[0])):
            if n not in raw_records or raw[0] < raw_records[n]["best_pair"][0]:
                raw_records[n] = serialize(point, origin, use_raw=True)
        if point[-1] is not None:
            if n not in records or point[-1][0] < records[n]["best_pair"][0]:
                records[n] = serialize(point, origin)
                if point[-1][0] < 0:
                    cert = OLD.convert(point[0], point[1], point[-1])
                    print(json.dumps({"strict_counterexample": records[n], "template": cert}), flush=True)
                    raise StopSearch("strict_counterexample")

    try:
        for restart in range(RESTARTS_PER_SIZE*len(SIZES)):
            deadline()
            n = SIZES[restart % len(SIZES)]
            row = {"restart": restart, "n": n, "seed_attempts": 0, "completed_sweeps": 0,
                   "accepted_moves": [], "completed": False}
            history.append(row)
            point = None
            for attempt in range(160):
                deadline()
                rows = OLD.orientation(n, rng)
                if restart//len(SIZES) % 2 == 0:
                    outside = rng.randrange(max(n-3, 14), 111)
                    cuts = [0]+sorted(rng.sample(range(1, outside), n-4))+[outside]
                    small = [cuts[j+1]-cuts[j] for j in range(n-3)]
                    mass, rem = divmod(TOTAL-outside, 3)
                    weights = [mass+int(j < rem) for j in range(3)]+small
                    for a, b in ((0, 1), (1, 2), (2, 0)):
                        OLD.direct_arc(rows, a, b)
                else:
                    cuts = [0]+sorted(rng.sample(range(1, TOTAL), n-1))+[TOTAL]
                    weights = [cuts[j+1]-cuts[j] for j in range(n)]
                trial = state(weights, rows)
                row["seed_attempts"] += 1
                remember(trial, {"restart": restart, "seed_attempt": attempt})
                if trial[-1] is not None:
                    point = trial
                    break
                COUNT["rejected_seed"] += 1
            if point is None:
                row["completed"] = True
                row["termination"] = "no_screen_passing_seed"
                continue
            for sweep in range(MAX_SWEEPS):
                row["active_sweep"] = sweep
                updated, move, _ = neighborhood(point, deadline)
                row["completed_sweeps"] += 1
                if updated[-1][0] < point[-1][0]:
                    point = updated
                    row["accepted_moves"].append(move)
                    remember(point, {"restart": restart, "sweep": sweep})
                else:
                    row["termination"] = "exact_coordinate_and_single_arc_stationary"
                    break
            else:
                row["termination"] = "sweep_limit"
            row["completed"] = True
    except StopSearch as exc:
        stop_reason = str(exc)
        if history and not history[-1]["completed"]:
            history[-1]["termination"] = "censored_"+stop_reason
    campaign_cpu = time.process_time()-campaign_start
    campaign_elapsed = time.monotonic()-campaign_wall
    campaign_count = dict(COUNT)
    final_start = time.process_time()
    full_count = 0
    for n, data in records.items():
        point = state(data["weights"], data["rows"])
        assert point[-1] == tuple(data["best_pair"])
        data["template"] = OLD.convert(point[0], point[1], point[-1])
        full_count += data["template"]["four_multiset_count"]
        neighbor, move, detailed = neighborhood(point, detailed=True)
        data["stationarity"] = {"minimum_neighbor_H": neighbor[-1][0],
                                "minimum_delta": neighbor[-1][0]-point[-1][0],
                                "best_move": move, "complete": True,
                                "coordinate_and_single_arc_stationary": neighbor[-1][0] == point[-1][0],
                                **detailed}
        assert time.process_time()-process_start < 36
    for n, data in raw_records.items():
        if data["best_pair"] is not None:
            data["template"] = OLD.convert(data["weights"], data["rows"], data["best_pair"])
            full_count += data["template"]["four_multiset_count"]
    dependencies = ("two-mark-search.py", "two-mark-collapse-reduction.md",
                    "two-mark-review.md", "two-mark-local.md", "two-mark-local-review.md")
    result = {"passed": True, "counterexample_found": any(d["best_pair"][0] < 0 for d in records.values()),
              "seed": SEED, "N": TOTAL, "sizes": SIZES,
              "planned_restarts": RESTARTS_PER_SIZE*len(SIZES),
              "started_restarts": len(history), "completed_restarts": sum(h["completed"] for h in history),
              "history": history, "stop_reason": stop_reason or "planned_work_completed",
              "calibration": calibration_data, "campaign_count": campaign_count,
              "records": records, "raw_records": raw_records,
              "exact_saved_four_multiset_count": full_count,
              "search_cpu_seconds": campaign_cpu, "search_wall_seconds": campaign_elapsed,
              "final_check_cpu_seconds": time.process_time()-final_start,
              "cpu_seconds": time.process_time()-process_start,
              "wall_seconds": time.monotonic()-wall_start,
              "peak_rss_bytes": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
              "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              "dependencies": {name: hashlib.sha256((HERE/name).read_bytes()).hexdigest() for name in dependencies},
              "resource_snapshot": {"logical_cpu": 8, "load": [6.74, 6.84, 6.06],
                                    "one_process": True, "escalation": False}}
    (HERE/"two-mark-exterior-result.json").write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps({k: v for k, v in result.items() if k not in ("records", "raw_records", "history")}, indent=2))


if __name__ == "__main__":
    main()
