"""Exact feasibility study beyond the current designated-arc certificates."""

import argparse
from collections import Counter
from fractions import Fraction as F
import hashlib
import importlib.util
from itertools import combinations
import json
import os
from pathlib import Path
import random
import resource
import time

HERE = Path(__file__).resolve().parent


def module(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE/filename)
    out = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(out)
    return out


E = module("exterior_base", "two-mark-exterior.py")
T = module("frontier_base", "tournament-moment-frontier.py")
B = module("endpoint_base", "two-endpoint-bound.py")
N = 720
SEED = 20260912040


def groups(weights, rows, scores, m, c):
    answer = {}
    s, z = weights[m], weights[c]
    for i, w in enumerate(weights):
        if i in (m, c):
            continue
        sigma = (6 if rows[m] >> i & 1 else 0)+(1 if rows[c] >> i & 1 else 0)
        g = answer.setdefault(sigma, {"labels": [], "h": 0, "q": 0, "r": 0, "D": 0,
                                      "L": {0: s+z, 1: s, 6: z, 7: 0}[sigma]})
        g["labels"].append(i)
        g["h"] += w
        g["q"] += w*w
        g["r"] += w**3
        g["D"] += w*scores[i]
    for g in answer.values():
        g["J"] = g["D"]-g["h"]*g["L"]
    return answer


def expanded_group(h, q, offset, other, other_q, flow):
    h, q, offset, other, other_q, flow = map(F, (h, q, offset, other, other_q, flow))
    if not other:
        assert flow == 0
        return T.internal_lower(h, q)+3*h*offset**2+3*offset*(h*h-q)
    weighted_score = h*offset+(h*h-q)/2+flow
    external = max(flow*flow/h, other*flow-h*(other*other-other_q)/2)
    mixed = 3*max(F(0), flow*flow/other-other*q)
    return max(T.moment_lower(h, q)+3*weighted_score**2/h,
               T.internal_lower(h, q)+3*h*offset**2+3*offset*(h*h-q)
               +6*offset*flow+3*external+mixed)


def bounds(weights, rows, scores, S, m, c, gg=None):
    n = sum(weights)
    s, z = weights[m], weights[c]
    p, r = scores[m]-z, scores[c]
    h = n-s-z
    q, R = sum(w*w for w in weights), sum(w**3 for w in weights)
    gg = groups(weights, rows, scores, m, c) if gg is None else gg
    qtail = q-s*s-z*z
    C = s*scores[m]**2+z*r*r
    K = (n*n-q)//2-s*scores[m]-z*r
    tail_mean = F(K*K, h)
    group_mean = sum(F(g["D"]**2, g["h"]) for g in gg.values())
    assert tail_mean <= group_mean <= sum(weights[i]*scores[i]**2 for i in range(len(weights)) if i not in (m, c))
    cubic_low = max(T.moment_lower(h, qtail),
                    sum(T.moment_lower(g["h"], g["q"]) for g in gg.values()))
    mu_energy = F((n*n-q)**2, 4*n)
    moment = F(4*n**3, 9)+F((3*q-n*n)**2, 12*n)
    base = s**3+z**3+3*C
    pooled_offset = sum(3*g["h"]*g["L"]**2+6*g["L"]*g["J"] for g in gg.values())
    expanded = 0
    for g in gg.values():
        flow = F(2*g["J"]-g["h"]**2+g["q"], 2)
        assert 0 <= flow <= g["h"]*(h-g["h"])
        expanded += expanded_group(g["h"], g["q"], g["L"], h-g["h"], qtail-g["q"], flow)
    threshold = F(4*n**3, 9)+3*z*p*p
    values = {
        "global_internal": T.internal_lower(n, q),
        "joint_endpoint": moment+F(15, 8)*(C+tail_mean-mu_energy),
        "cubic_endpoint": s**3+z**3+cubic_low+3*(C+tail_mean),
        "fixed_weights_endpoint": R+3*(C+tail_mean),
        "joint_actual_group": moment+F(15, 8)*(C+group_mean-mu_energy),
        "cubic_actual_group": s**3+z**3+cubic_low+3*(C+group_mean),
        "fixed_weights_actual_group": R+3*(C+group_mean),
        "pooled_tail": base+pooled_offset+T.internal_lower(h, qtail),
        "expanded_group": base+expanded,
    }
    assert all(v <= S for v in values.values()), (weights, m, c, values, S)
    return {key: value-threshold for key, value in values.items()}


def cheap_screens(weights, rows, scores, S, m, c):
    n = sum(weights)
    s, z = weights[m], weights[c]
    p, r = scores[m]-z, scores[c]
    q = sum(w*w for w in weights)
    y, u = s-p, n-s-z-p
    pairq = q+2*s*z
    gain27 = 27*z*p*p
    gg = groups(weights, rows, scores, m, c)
    h = n-s-z
    supported = set(gg)
    marked = max(max(w-d, 0) for w, d in zip(weights, scores))
    heavy = sum(3*w > n for i, w in enumerate(weights) if i not in (m, c))+(3*(s+z) > n)
    outside_heavy = sum(3*w > n for i, w in enumerate(weights) if i not in (m, c))
    incoming_numerator = 36*n*(s*u-z*(s+u))*y*y+(s+u)*(3*pairq-n*n)**2
    part_r = (s+z)**3+sum(w**3 for i, w in enumerate(weights) if i not in (m, c))
    exact_part = F(part_r)-n*pairq+F(2*n**3, 9)+F((3*pairq-n*n)**2, 12*n)+F(3*(s*u-z*(s+u))*y*y, s+u)
    switch_unanimous = r*r-p*p-2*gg.get(1, {}).get("D", 0)+2*gg.get(6, {}).get("D", 0)-z*(gg.get(1, {}).get("h", 0)+gg.get(6, {}).get("h", 0))
    switch_c_sink = r*r-2*(gg.get(1, {}).get("D", 0)+gg.get(7, {}).get("D", 0))-z*r
    compressed_tail_count = sum(1 if 2*g["L"] >= h else len(g["labels"]) for g in gg.values())
    checks = [
        ("source", u == 0),
        ("elementary_c_completion", z >= 2*r),
        ("elementary_b_completion", y >= 2*(z+p)),
        ("unanimous_type_family", supported <= {0, 7}),
        ("all_vertex_marked", 5*marked**3 >= gain27),
        ("marked_reversal", 5*y**3+27*z*(s*(z-2*r)-y*y) >= 0),
        ("small_pair_moment", 3*pairq <= n*n),
        ("two_heavy_singleton_parts", outside_heavy >= 2),
        ("full_incoming_variance", heavy <= 1 and incoming_numerator >= 0),
        ("exact_part_cubic_incoming", exact_part >= 0),
        ("partial_type_compression", compressed_tail_count <= 4),
        ("c_switch_to_unanimous", switch_unanimous >= 0),
        ("c_switch_to_sink", switch_c_sink >= 0),
        ("global_stability", 5*(3*q-n*n)**2 >= 108*n*z*p*p),
    ]
    if supported == {1, 6}:
        gi, gp = gg[1], gg[6]
        massi, massp = gi["h"], gp["h"]
        flow = F(2*gi["J"]-massi*massi+gi["q"], 2)
        checks.extend([
            ("alternating_strip", massp <= massi <= 2*massp and 2*z >= massp),
            ("alternating_uniform_P_to_I", flow == 0 and massi >= massp),
            ("alternating_uniform_I_to_P", flow == massi*massp and z*(2*s-p) >= s*s),
        ])
    return checks, gg, {
        "part_second_moment": pairq, "part_cube_moment": part_r,
        "heavy_part_count": heavy, "outside_heavy_count": outside_heavy,
        "incoming_variance_numerator": incoming_numerator,
        "exact_part_cubic_incoming_margin": str(exact_part),
        "compressed_tail_count": compressed_tail_count,
        "switch_unanimous_bracket": switch_unanimous,
        "switch_c_sink_bracket": switch_c_sink}


def composition(total, count, rng):
    cuts = [0]+sorted(rng.sample(range(1, total), count-1))+[total]
    return [cuts[j+1]-cuts[j] for j in range(count)]


def seed(index, rng):
    n, regime = 7+index % 6, (index//6) % 4
    rows = E.OLD.orientation(n, rng)
    if regime == 0:
        weights = composition(N, n, rng)
    elif regime == 1:
        outside = rng.randrange(max(14, n-3), 181)
        main, rem = divmod(N-outside, 3)
        weights = [main+int(i < rem) for i in range(3)]+composition(outside, n-3, rng)
        for a, b in ((0, 1), (1, 2), (2, 0)):
            E.OLD.direct_arc(rows, a, b)
    elif regime == 2:
        small = [rng.randrange(1, 9) for _ in range(n-4)]
        weights = composition(N-sum(small), 4, rng)+small
    else:
        weights = [0]*n
        for group in range(3):
            labels = list(range(group, n, 3))
            for i, w in zip(labels, composition(N//3, len(labels), rng)):
                weights[i] = w
        for a, b in combinations(range(n), 2):
            if a % 3 != b % 3:
                E.OLD.direct_arc(rows, a, b) if (b-a) % 3 == 1 else E.OLD.direct_arc(rows, b, a)
    return weights, rows, n, regime


def energy_repair(weights, rows, maximum):
    scores, S = E.OLD.energy(weights, rows)
    flips = 0
    for _ in range(maximum):
        options = []
        for a, b in combinations(range(len(weights)), 2):
            if not rows[a] >> b & 1:
                a, b = b, a
            delta = 3*weights[a]*weights[b]*(2*(scores[b]-scores[a])+weights[a]+weights[b])
            options.append((delta, a, b))
        delta, a, b = min(options)
        if delta >= 0:
            break
        S = E.OLD.flip(weights, rows, scores, S, a, b)
        flips += 1
    return flips


def calibration():
    started = time.process_time()
    rng, counts = random.Random(SEED-1), Counter()
    for index in range(24):
        weights, rows, n, regime = seed(index, rng)
        assert len(weights) == n and min(weights) > 0 and sum(weights) == N
        assert all(((rows[a] >> b) & 1)+((rows[b] >> a) & 1) == 1 for a, b in combinations(range(n), 2))
        counts["seed_regime_size_fixture"] += 1
    for n in range(4, 8):
        for _ in range(6):
            weights = composition(60*n, n, rng)
            rows = E.OLD.orientation(n, rng)
            scores, S = E.OLD.energy(weights, rows)
            for m in range(n):
                for c in range(n):
                    p = scores[m]-weights[c]
                    if not (rows[m] >> c & 1 and 0 < p < weights[m]):
                        continue
                    margins = bounds(weights, rows, scores, S, m, c)
                    checks, gg, detail = cheap_screens(weights, rows, scores, S, m, c)
                    actual = F(S)-F(4*sum(weights)**3, 9)-3*weights[c]*p*p
                    assert all(gap <= actual for gap in margins.values())
                    assert F(detail["exact_part_cubic_incoming_margin"]) <= actual
                    for mode in ("unanimous", "sink"):
                        rr = rows.copy()
                        changed = {1, 6} if mode == "unanimous" else {1, 7}
                        for sigma in changed:
                            for i in gg.get(sigma, {}).get("labels", []):
                                rr[c] ^= 1 << i
                                rr[i] ^= 1 << c
                        _, newS = E.OLD.energy(weights, rr)
                        bracket = detail["switch_unanimous_bracket" if mode == "unanimous" else "switch_c_sink_bracket"]
                        assert S-newS == 3*weights[c]*bracket
                        counts["orientation_switch"] += 1
                    exact = B.evaluate(weights, [(i, j) for i in range(n) for j in range(n) if rows[i] >> j & 1], m, c)
                    assert margins["joint_endpoint"] == exact["bound_minus_target"]["joint_endpoint"]
                    assert margins["cubic_endpoint"] == exact["bound_minus_target"]["cubic_endpoint"]
                    assert margins["joint_actual_group"] >= exact["bound_minus_target"]["joint_all_cuts"]
                    assert margins["cubic_actual_group"] >= exact["bound_minus_target"]["cubic_all_cuts"]
                    assert margins["fixed_weights_actual_group"] >= exact["bound_minus_target"]["fixed_weights_all_cuts"]
                    counts["actual_marked_fixture"] += 1
                    counts["bound_values"] += len(margins)
    return {"passed": True, "count": dict(counts), "cpu_seconds": time.process_time()-started}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--phase", choices=("probe", "guided"), default="probe")
    parser.add_argument("--seeds", type=int, default=12000)
    parser.add_argument("--cpu", type=float, default=5)
    parser.add_argument("--wall", type=float, default=15)
    parser.add_argument("--energy-flips", type=int, default=0)
    args = parser.parse_args()
    started, wall = time.process_time(), time.monotonic()
    snapshot = {"logical_cpu": os.cpu_count(), "load": os.getloadavg()}
    checked = calibration()
    print(json.dumps({"calibration": checked}), flush=True)
    rng = random.Random(SEED+(0 if args.phase == "probe" else 1))
    counts, coverage, bound_closure = Counter(), Counter(), Counter()
    survivors, boundary = {}, {}
    study_start, study_wall = time.process_time(), time.monotonic()
    stop = None
    completed_seeds = 0
    for index in range(args.seeds):
        if time.process_time()-study_start >= args.cpu:
            stop = "cpu_limit"
            break
        if time.monotonic()-study_wall >= args.wall:
            stop = "wall_limit"
            break
        weights, rows, n, regime = seed(index, rng)
        counts["seed_started"] += 1
        coverage[(n, regime)] += 1
        if args.energy_flips:
            counts["energy_repair_flips"] += energy_repair(weights, rows, args.energy_flips)
        scores, S = E.OLD.energy(weights, rows)
        global_reasons = E.status(weights, rows, scores, S)
        if global_reasons:
            counts["global_"+global_reasons[0]] += 1
            completed_seeds += 1
            continue
        counts["seed_global_pass"] += 1
        for m in range(n):
            for c in range(n):
                if not rows[m] >> c & 1:
                    continue
                counts["oriented_arc_examined"] += 1
                p = scores[m]-weights[c]
                if not 0 < p < weights[m]:
                    counts["ineligible_arc"] += 1
                    continue
                H = 9*S-4*N**3-27*weights[c]*p*p
                counts["interior_arc"] += 1
                checks, gg, detail = cheap_screens(weights, rows, scores, S, m, c)
                rejection = next((name for name, applies in checks if applies), None)
                passed = next((i for i, (_, applies) in enumerate(checks) if applies), len(checks))
                if rejection:
                    counts["cheap_"+rejection] += 1
                    assert H >= 0
                    continue
                counts["cheap_conjunction_pass"] += 1
                margins = bounds(weights, rows, scores, S, m, c, gg)
                maxgap = max(margins.values())
                for name, gap in margins.items():
                    bound_closure[name] += int(gap >= 0)
                entry = {"weights": weights.copy(), "rows": rows.copy(), "scores": scores,
                         "S": S, "mark": m, "target": c, "p": p, "H": H,
                         "origin": {"index": index, "regime": regime},
                         "all_cheap_checks": [name for name, _ in checks],
                         "detail": detail, "bound_minus_target": {k: str(v) for k, v in margins.items()},
                         "maximum_bound_margin": str(maxgap),
                         "full_conjunction_pass": maxgap < 0}
                if n not in boundary or maxgap < F(boundary[n]["maximum_bound_margin"]):
                    boundary[n] = entry
                if maxgap >= 0:
                    counts["analytic_bound_rejected"] += 1
                    counts["dominant_"+max(margins, key=margins.get)] += 1
                    assert H >= 0
                else:
                    counts["full_conjunction_pair"] += 1
                    if n not in survivors or H < survivors[n]["H"]:
                        survivors[n] = entry
                    if H < 0:
                        entry["template"] = E.OLD.convert(weights, rows, (H, m, c))
                        (HERE/"two-mark-residual-strict-candidate.json").write_text(json.dumps(entry, indent=2)+"\n")
                        print(json.dumps({"strict_counterexample": entry}), flush=True)
                        stop = "strict_counterexample"
                        break
            if stop:
                break
        completed_seeds += 1
        if stop:
            break
    study_cpu, study_elapsed = time.process_time()-study_start, time.monotonic()-study_wall
    full_multisets = 0
    for collection in (survivors, boundary):
        for entry in collection.values():
            entry["template"] = E.OLD.convert(entry["weights"], entry["rows"], (entry["H"], entry["mark"], entry["target"]))
            full_multisets += entry["template"]["four_multiset_count"]
            w, rr = entry["weights"], entry["rows"]
            arcs = [(i, j) for i in range(len(w)) for j in range(len(w)) if rr[i] >> j & 1]
            cut = B.evaluate(w, arcs, entry["mark"], entry["target"])
            entry["endpoint_all_cut_check"] = B.serializable(cut)
            if entry["full_conjunction_pass"]:
                assert max(cut["bound_minus_target"].values()) < 0
    dependencies = ("two-mark-exterior.py", "two-mark-search.py", "tournament-moment-frontier.py",
                    "two-endpoint-bound.py", "quantitative-pair-incoming.md", "type-compression.md",
                    "alternating-group-hard.md")
    result = {"passed": True, "phase": args.phase, "seed": SEED+(args.phase == "guided"),
              "N": N, "configuration": vars(args), "count": dict(counts),
              "seed_completed": completed_seeds, "stop_reason": stop or "seed_count_completed",
              "coverage": [{"n": n, "regime": regime, "started": value} for (n, regime), value in sorted(coverage.items())],
              "bound_closure_count_among_cheap_survivors": dict(bound_closure),
              "survivors": survivors, "boundary_fixtures": boundary,
              "calibration": checked, "study_cpu_seconds": study_cpu, "study_wall_seconds": study_elapsed,
              "exact_saved_four_multiset_count": full_multisets,
              "cpu_seconds": time.process_time()-started, "wall_seconds": time.monotonic()-wall,
              "peak_rss_bytes": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
              "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              "dependencies": {name: hashlib.sha256((HERE/name).read_bytes()).hexdigest() for name in dependencies},
              "resource_snapshot": snapshot,
              "timing_scope": "main body, including calibration and final receivers; excludes interpreter/import startup",
              "all_cut_screen_reason": "actual-group mean bounds dominate corresponding all-cut bounds; retained objects also evaluated directly"}
    output = HERE/("two-mark-residual-"+args.phase+"-result.json")
    output.write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps({k: v for k, v in result.items() if k not in ("survivors", "boundary_fixtures")}, indent=2))


if __name__ == "__main__":
    invocation_start = time.process_time()
    try:
        main()
    except Exception as exc:
        failure_path = HERE/"two-mark-residual-failure.json"
        ledger = json.loads(failure_path.read_text()) if failure_path.exists() else {"failures": []}
        ledger["failures"].append({"exception": repr(exc), "cpu_seconds": time.process_time()-invocation_start,
                                  "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                                  "timing_scope": "post-import invocation body"})
        failure_path.write_text(json.dumps(ledger, indent=2)+"\n")
        raise
