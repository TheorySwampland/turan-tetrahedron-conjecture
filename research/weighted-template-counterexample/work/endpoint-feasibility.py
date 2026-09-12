"""Purposeful exact endpoint-envelope feasibility; no random seed generator."""

import time
START_WALL = time.monotonic()
import argparse
from bisect import bisect_left, bisect_right
from collections import Counter
from fractions import Fraction as F
import hashlib
import importlib.util
from itertools import combinations
import json
import math
import os
from pathlib import Path
import resource
import signal
import sys
import traceback

HERE = Path(__file__).resolve().parent
STATE = {"status": "INITIALIZING", "phase": "profile", "count": {}}
OUT = HERE/"endpoint-feasibility-profile-result.json"


def load(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE/filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


P = load("frozen_residual", "two-mark-residual.py")
T = P.T
OLD = P.E.OLD
N = 720


def serial(value):
    if isinstance(value, F):
        return str(value)
    if isinstance(value, dict):
        return {str(key): serial(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [serial(item) for item in value]
    return value


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def checkpoint():
    STATE["total_process_cpu_seconds"] = time.process_time()
    STATE["wall_seconds_since_first_import"] = time.monotonic()-START_WALL
    STATE["peak_rss_bytes"] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    STATE["source_sha256"] = digest(Path(__file__))
    OUT.write_text(json.dumps(serial(STATE), indent=2)+"\n")


def less(a, b):
    return a[0]*b[1] < b[0]*a[1]


def maximum(values):
    best = values[0]
    for value in values[1:]:
        if less(best, value):
            best = value
    return best


def subset_table(tail):
    masses, witness = [0], {0: [0]}
    for i, w in enumerate(tail):
        old = len(masses)
        masses.extend(value+w for value in masses[:old])
        for mask in range(old, 2*old):
            witness.setdefault(masses[mask], []).append(mask)
    return masses, witness, sorted(witness)


def parameters(weights, beta):
    total = sum(weights)
    s, z = weights[:2]
    h = total-s-z
    Q = sum(w*w for w in weights)
    R = sum(w**3 for w in weights)
    Qp = Q+2*s*z
    Rp = R+3*s*z*(s+z)
    return {"N": total, "s": s, "z": z, "h": h, "Q": Q, "R": R,
            "Qp": Qp, "Rp": Rp, "W": (total*total-Q)//2, "beta": beta}


def endpoint_numerators(param, p, r):
    n, s, z, h, Q, R, Qp, W = (param[key] for key in ("N", "s", "z", "h", "Q", "R", "Qp", "W"))
    beta = param["beta"]
    K = W-s*(p+z)-z*r
    E = h*(s*(p+z)**2+z*r*r)+K*K
    Ep = h*(s*p*p+z*r*r)+K*K
    J = 9*h*R+27*E-4*h*n**3-27*h*z*p*p
    joint = 24*h*(3*Q-n*n)**2+540*n*E-135*h*(n*n-Q)**2-864*n*h*z*p*p
    pair = (24*h*(3*Qp-n*n)**2
            +int(288*beta)*n*Ep-int(72*beta)*h*(n*n-Qp)**2
            -864*n*h*z*(s-p)**2)
    return {"actual_cubic_endpoint": 32*n*J,
            "joint_endpoint": joint, "pair_endpoint": pair}, 288*n*h


def mass_bounds(param, p, global_bound, heavy_part_count):
    n, s, z, h, Qp, Rp = (param[key] for key in ("N", "s", "z", "h", "Qp", "Rp"))
    u, y = h-p, s-p
    beta = param["beta"]
    a, b = beta.numerator, beta.denominator
    square = (3*Qp-n*n)**2
    target9 = 4*n**3+27*z*p*p
    values = {
        "global_internal": (9*global_bound.numerator-global_bound.denominator*target9,
                            9*global_bound.denominator),
        "pair_incoming": (b*(s+u)*square+12*n*a*s*u*y*y-36*n*b*z*(s+u)*y*y,
                          12*n*b*(s+u)),
        "exact_part_incoming": (36*n*(s+u)*(Rp-n*Qp)+8*n**4*(s+u)+3*(s+u)*square
                                +108*n*(s*u-z*(s+u))*y*y, 36*n*(s+u)),
    }
    if heavy_part_count <= 1:
        values["capped_part_incoming"] = ((s+u)*square+36*n*(s*u-z*(s+u))*y*y, 12*n*(s+u))
    return values


def nearest(sums, numerator, denominator, lower_index=0):
    if lower_index >= len(sums):
        return []
    index = bisect_left(sums, (numerator+denominator-1)//denominator, lo=lower_index)
    options = []
    if index < len(sums):
        options.append(sums[index])
    if index > lower_index:
        options.append(sums[index-1])
    return options


def evaluate_profile(weights, beta, constraints=True):
    param = parameters(weights, beta)
    n, s, z, h, Q, Qp, W = (param[key] for key in ("N", "s", "z", "h", "Q", "Qp", "W"))
    mass, witness, sums = subset_table(weights[2:])
    heavy = [i for i, w in enumerate(weights) if 3*w > n]
    if constraints:
        if 3*Qp <= n*n:
            return {"rejected": "small_pair_moment"}
        if Q <= P.E.q_threshold(n) or 5*Q >= 3*n*n:
            return {"rejected": "outer_individual_moment"}
        if len(heavy) == 2 and 0 not in heavy:
            return {"rejected": "two_heavy_mark_excluded"}
    forced = sum(1 << (i-2) for i in heavy if i >= 2) if constraints else 0
    part_heavy = sum(3*w > n for w in weights[2:])+int(3*(s+z) > n)
    global_bound = T.internal_lower(n, Q)
    best, rows_tested, p_tested, eligible_p_masks = None, 0, 0, 0
    for p in sums:
        if not 0 < p < min(s, h):
            continue
        pmasks = [mask for mask in witness[p] if mask & forced == forced]
        if not pmasks:
            continue
        eligible_p_masks += len(pmasks)
        p_tested += 1
        lower_index = 0
        if constraints:
            if s-p >= 2*(z+p):
                continue
            # Both necessary r inequalities are strict.
            minimum_r = z//2+1
            reversal_constant = 5*(s-p)**3+27*z*(s*z-(s-p)**2)
            minimum_r = max(minimum_r, reversal_constant//(54*z*s)+1)
            lower_index = bisect_left(sums, minimum_r)
        r_options = nearest(sums, W-s*(p+z), n-s, lower_index)
        mb = mass_bounds(param, p, global_bound, part_heavy) if constraints else {}
        for r in r_options:
            rows_tested += 1
            nums, den = endpoint_numerators(param, p, r)
            entries = {key: (value, den) for key, value in nums.items()}
            if constraints:
                entries.update(mb)
            else:
                entries = {"actual_cubic_endpoint": entries["actual_cubic_endpoint"]}
            envelope = maximum(list(entries.values()))
            if best is None or less(envelope, best["score"]):
                pmask = pmasks[0]
                # Keep a cyclic-intermediary witness when a tied r permits it.
                cmask = next((mask for mask in witness[r] if mask & ~pmask), witness[r][0])
                best = {"weights": list(weights), "p": p, "r": r, "P_mask": pmask, "C_mask": cmask,
                        "score": envelope, "margins": entries, "attainable_sum_count": len(sums),
                        "P_witness_count": len(pmasks), "C_witness_count": len(witness[r]),
                        "beta": str(beta), "row_selection": "nearest attainable r for the complete stated envelope"}
    if best is None:
        return {"rejected": "no_eligible_endpoint_rows", "p_sums_examined": p_tested}
    best["endpoint_pairs_evaluated"] = rows_tested
    best["p_sums_examined"] = p_tested
    best["eligible_P_masks"] = eligible_p_masks
    return best


def orientation(weights, pmask, cmask):
    n, k = len(weights), len(weights)-2
    rows = [0]*n
    OLD.direct_arc(rows, 0, 1)
    for bit in range(k):
        i = bit+2
        OLD.direct_arc(rows, 0, i) if pmask >> bit & 1 else OLD.direct_arc(rows, i, 0)
        OLD.direct_arc(rows, 1, i) if cmask >> bit & 1 else OLD.direct_arc(rows, i, 1)
    for a, b in combinations(range(k), 2):
        if 2*((b-a) % k) <= k:
            OLD.direct_arc(rows, a+2, b+2)
        else:
            OLD.direct_arc(rows, b+2, a+2)
    return rows


def finish_candidate(entry):
    w = entry["weights"]
    rows = orientation(w, entry["P_mask"], entry["C_mask"])
    scores, S = OLD.energy(w, rows)
    p = scores[0]-w[1]
    assert p == entry["p"] and scores[1] == entry["r"]
    H = 9*S-4*sum(w)**3-27*w[1]*p*p
    template = OLD.convert(w, rows, (H, 0, 1))
    return {**entry, "rows": rows, "scores": scores, "S": S, "H": H,
            "template": template, "completion": "deterministic cyclic-order tail; no tail optimization",
            "global_exterior_rejection": P.E.status(w, rows, scores, S),
            "cheap_screen_rejection": [name for name, applies in P.cheap_screens(w, rows, scores, S, 0, 1)[0] if applies],
            "full_rational_margins": P.bounds(w, rows, scores, S, 0, 1),
            "actual_counterexample": H < 0}


def calibration(beta):
    started = time.process_time()
    count = Counter()
    profiles = ([3, 1, 1, 2, 2], [5, 2, 1, 1, 2, 3], [7, 1, 2, 2, 3, 4],
                [4, 3, 1, 2, 3, 4, 5], [8, 3, 2, 2, 2, 2, 2])
    for w in profiles:
        param = parameters(w, beta)
        mass, witness, sums = subset_table(w[2:])
        for p in sums:
            if not 0 < p < min(w[0], sum(w[2:])):
                continue
            pred = nearest(sums, param["W"]-w[0]*(p+w[1]), sum(w)-w[0])
            for objective in ("actual_cubic_endpoint", "all_three"):
                def value(r):
                    num, den = endpoint_numerators(param, p, r)
                    return num["actual_cubic_endpoint"] if objective == "actual_cubic_endpoint" else max(num.values())
                assert min(map(value, pred)) == min(map(value, sums))
                count["nearest_sum_minimum"] += 1
            for pmask in witness[p]:
                for cmask in range(len(mass)):
                    r = mass[cmask]
                    rr = orientation(w, pmask, cmask)
                    ds, S = OLD.energy(w, rr)
                    nums, den = endpoint_numerators(param, p, r)
                    n, s, z, h = sum(w), w[0], w[1], sum(w[2:])
                    K = sum(w[i]*ds[i] for i in range(2, len(w)))
                    endpoint = F(sum(x**3 for x in w))+3*(s*ds[0]**2+z*ds[1]**2+F(K*K, h))
                    target = F(4*n**3, 9)+3*z*p*p
                    assert F(nums["actual_cubic_endpoint"], den) == endpoint-target
                    variance = sum(F(w[i])*(ds[i]-F(K, h))**2 for i in range(2, len(w)))
                    assert F(S)-target == endpoint-target+3*variance
                    qp = sum(x*x for x in w)+2*s*z
                    mu = F(n*n-qp, 2*n)
                    pair_endpoint = F((3*qp-n*n)**2, 12*n)+beta*(s*p*p+z*r*r+F(K*K, h)-n*mu*mu)-3*z*(s-p)**2
                    assert pair_endpoint == F(nums["pair_endpoint"], den)
                    count["actual_row_assignment"] += 1
                    count["variance_identity"] += 1
                    count["pair_endpoint_identity"] += 1
    fixture = evaluate_profile([2, 1, 450, 450, 100, 1], beta, constraints=False)
    assert fixture["p"] == 1 and fixture["r"] == 450
    assert F(*fixture["score"]) == F(-29420697250, 9*1001)
    assert evaluate_profile([2, 1, 450, 450, 100, 1], beta)["rejected"] == "two_heavy_mark_excluded"
    count["known_negative_excluded_fixture"] += 1
    return {"passed": True, "count": dict(count), "cpu_seconds": time.process_time()-started}


def distribute(total, count):
    q, r = divmod(total, count)
    return [q+int(i < r) for i in range(count)]


def profiles():
    for n in range(7, 13):
        for paired in range(240, 481, 30):
            for big in range(180, 361, 30):
                light = N-paired-big
                if light < n-3:
                    continue
                for numerator in (1, 2, 3, 4, 5):
                    s = paired*numerator//6
                    yield [s, paired-s, big]+distribute(light, n-3), {"family": "paired_mass_redistribution", "n": n}
        for s in range(250, 401, 30):
            for big in range(250, s, 30):
                for z in (5, 15, 30, 60):
                    light = N-s-big-z
                    if light >= n-3:
                        yield [s, z, big]+distribute(light, n-3), {"family": "heavy_mark_outneighbor", "n": n}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--cpu", type=float, default=12)
    parser.add_argument("--wall", type=float, default=45)
    parser.add_argument("--beta", choices=("15/8", "2"), default="15/8")
    parser.add_argument("--sweeps", type=int, default=8)
    args = parser.parse_args()
    resource.setrlimit(resource.RLIMIT_CPU, (math.ceil(args.cpu)+1, math.ceil(args.cpu)+2))
    beta = F(args.beta)
    dependencies = {name: digest(HERE/name) for name in
                    ("two-mark-residual.py", "two-mark-exterior.py", "two-mark-search.py",
                     "tournament-moment-frontier.py", "pair-variance-extension.md",
                     "pair-heavy-bound.md")}
    if beta == 2:
        dependencies["pair-variance-coefficient.md"] = digest(HERE/"pair-variance-coefficient.md")
        assert dependencies["pair-variance-coefficient.md"] == "e6f97de3e308a75b03e0d309dee56fe795c9f22502237c0e1c1145206b277fae"
    STATE.update(status="RUNNING", configuration=vars(args), N=N, beta=str(beta),
                 resource_snapshot={"logical_cpu": os.cpu_count(), "load": os.getloadavg()},
                 calibration=None, candidates={}, completed_coarse=False, completed_coordinate_sweeps=0,
                 candidate_scope="assignment envelope only; complete retained templates are diagnostic completions",
                 dependencies=dependencies)
    checkpoint()
    STATE["calibration"] = calibration(beta)
    print(json.dumps({"calibration": STATE["calibration"]}), flush=True)
    count, cache, best = Counter(), {}, {}
    STATE["count"] = count
    began = time.process_time()
    def exhausted():
        if time.process_time() >= args.cpu:
            STATE["limit_kind"] = "total_process_cpu"
            return True
        if time.monotonic()-START_WALL >= args.wall:
            STATE["limit_kind"] = "wall"
            return True
        if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss > 200_000_000:
            STATE["limit_kind"] = "resident_memory"
            return True
        return False
    def assess(weights, origin):
        key = tuple(weights[:2])+tuple(sorted(weights[2:], reverse=True))
        count["profile_requests"] += 1
        if key in cache:
            count["cache_hit"] += 1
            return cache[key]
        count["unique_profile_evaluations"] += 1
        entry = evaluate_profile(key, beta)
        if len(cache) < 12000:
            cache[key] = entry
        if "rejected" in entry:
            count["profile_rejected_"+entry["rejected"]] += 1
            return entry
        count["profile_with_endpoint_assignment"] += 1
        count["endpoint_pairs_evaluated"] += entry["endpoint_pairs_evaluated"]
        count["p_sums_examined"] += entry["p_sums_examined"]
        entry = {**entry, "origin": origin}
        if entry["score"][0] < 0:
            count["negative_envelope_profiles"] += 1
        n = len(key)
        if n not in best or less(entry["score"], best[n]["score"]):
            best[n] = entry
            STATE["candidates"] = best
            count["incumbent_updates"] += 1
            checkpoint()
        return entry
    stop = None
    for index, (w, origin) in enumerate(profiles()):
        if exhausted():
            stop = "limit_during_coarse_profiles"
            break
        count["coarse_profiles_started"] += 1
        assess(w, {**origin, "index": index})
        count["coarse_profiles_completed"] += 1
    else:
        STATE["completed_coarse"] = True
    if stop is None:
        for sweep in range(args.sweeps):
            changed = False
            for n in sorted(best):
                incumbent = best[n]
                w = incumbent["weights"]
                for a in range(n):
                    for b in range(n):
                        if a == b:
                            continue
                        for delta in (1, 4, 16, 64):
                            if delta >= w[b]:
                                continue
                            if exhausted():
                                stop = "limit_during_coordinate_sweep"
                                break
                            moved = w.copy()
                            moved[a] += delta
                            moved[b] -= delta
                            count["coordinate_proposals_completed"] += 1
                            candidate = assess(moved, {"family": "exact_weight_transfer", "sweep": sweep, "donor": b, "receiver": a, "amount": delta})
                            if "score" in candidate and less(candidate["score"], incumbent["score"]):
                                incumbent, changed = candidate, True
                        if stop:
                            break
                    if stop:
                        break
                if stop:
                    break
            if stop:
                STATE["censored_coordinate_sweep"] = sweep
                break
            STATE["completed_coordinate_sweeps"] += 1
            if not changed:
                stop = "coordinate_menu_stationary"
                break
    STATE["profile_cpu_seconds"] = time.process_time()-began
    STATE["stop_reason"] = stop or "planned_sweeps_completed"
    STATE["candidate_envelope_negative_count"] = sum(row["score"][0] < 0 for row in best.values())
    STATE["candidates"] = {n: finish_candidate(row) for n, row in sorted(best.items())}
    STATE["checked_four_multisets"] = sum(row["template"]["four_multiset_count"] for row in STATE["candidates"].values())
    assert all(digest(HERE/name) == value for name, value in dependencies.items())
    STATE["status"] = "COMPLETED"
    checkpoint()
    print(json.dumps(serial({key: value for key, value in STATE.items() if key != "candidates"}), indent=2))


def interrupted(signum, frame):
    raise InterruptedError(f"received signal {signum}")


if __name__ == "__main__":
    signal.signal(signal.SIGXCPU, interrupted)
    signal.signal(signal.SIGTERM, interrupted)
    try:
        main()
    except BaseException as exc:
        STATE["status"] = "FAILED"
        STATE["exception"] = repr(exc)
        STATE["traceback"] = traceback.format_exc()
        checkpoint()
        raise
