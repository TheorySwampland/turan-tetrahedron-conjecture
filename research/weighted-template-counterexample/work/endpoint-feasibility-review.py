"""Independent retained-profile audit, with no producer or campaign import."""

import time
START_WALL = time.monotonic()
import hashlib
import importlib.util
import json
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import resource
import traceback

HERE = Path(__file__).resolve().parent
STATE = {"status": "INITIALIZING", "failures": [], "counts": {}}
SOURCE = "70b11665f8153b4017485df3f352dd994247b203a5bd619bdb968b78b2f99e01"


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def save():
    STATE.update(total_process_cpu_seconds=time.process_time(),
                 wall_seconds_since_first_import=time.monotonic()-START_WALL,
                 peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
                 review_source_sha256=digest(Path(__file__)))
    Path(__file__).with_suffix(".json").write_text(json.dumps(STATE, indent=2)+"\n")


def moments(w):
    n, s, z = sum(w), w[0], w[1]
    h = n-s-z
    q, cube = sum(x*x for x in w), sum(x**3 for x in w)
    return n, s, z, h, q, cube, q+2*s*z, cube+3*s*z*(s+z), (n*n-q)//2


def scalar(w, p, r):
    n, s, z, h, q, cube, qp, rp, W = moments(w)
    K = W-s*(p+z)-z*r
    target = F(4*n**3, 9)+3*z*p*p
    endpoint = s*(p+z)**2+z*r*r+F(K*K, h)
    part_endpoint = s*p*p+z*r*r+F(K*K, h)
    mu, mup = F(n*n-q, 2*n), F(n*n-qp, 2*n)
    square, u, y = F((3*qp-n*n)**2, 12*n), h-p, s-p
    values = {
        "actual_cubic_endpoint": cube+3*endpoint-target,
        "joint_endpoint": F((3*q-n*n)**2, 12*n)+F(15, 8)*(endpoint-n*mu*mu)-3*z*p*p,
        "pair_endpoint": square+2*(part_endpoint-n*mup*mup)-3*z*y*y,
        "global_internal": I.internal_lower(n, q)-target,
        "pair_incoming": square+F(2*s*u*y*y, s+u)-3*z*y*y,
        "exact_part_incoming": rp-n*qp+F(2*n**3, 9)+square+F(3*s*u*y*y, s+u)-3*z*y*y,
    }
    heavy = int(3*(s+z) > n)+sum(3*x > n for x in w[2:])
    if heavy <= 1:
        values["capped_part_incoming"] = square+F(3*s*u*y*y, s+u)-3*z*y*y
    return values


def subsets(tail):
    answer = defaultdict(list)
    for mask in range(1 << len(tail)):
        answer[sum(x for i, x in enumerate(tail) if mask >> i & 1)].append(mask)
    return dict(answer)


def rows_allowed(w, p, r):
    n, s, z, h, *_ = moments(w)
    y = s-p
    return (0 < p < min(s, h) and y < 2*(z+p) and z < 2*r
            and 5*y**3+27*z*(s*(z-2*r)-y*y) < 0)


def exhaustive(w, forced, counts):
    table = subsets(w[2:])
    pcount, maskcount, nearest_count = 0, 0, 0
    best, minimizers, pairs = None, [], 0
    n, s, z, h, _, _, _, _, W = moments(w)
    for p, pm in sorted(table.items()):
        if not 0 < p < min(s, h):
            continue
        pm = [mask for mask in pm if mask & forced == forced]
        if not pm:
            continue
        pcount += 1
        maskcount += len(pm)
        eligible = [r for r in sorted(table) if rows_allowed(w, p, r)]
        # Count the producer's two neighbor checks, without using them to minimize.
        center = F(W-s*(p+z), n-s)
        nearest_count += int(any(r >= center for r in eligible))+int(any(r < center for r in eligible))
        for r in eligible:
            values = scalar(w, p, r)
            value = max(values.values())
            pairs += 1
            if best is None or value < best:
                best, minimizers = value, [(p, r)]
            elif value == best:
                minimizers.append((p, r))
    counts["all_attainable_mass_pairs"] += pairs
    return best, minimizers, table, pcount, maskcount, nearest_count


def template(entry, counts):
    w, rows, cert = entry["weights"], entry["rows"], entry["template"]
    n, N = len(w), sum(w)
    assert len(rows) == n and all(0 <= row < 1 << n and not row >> i & 1 for i, row in enumerate(rows))
    assert all((rows[i] >> j & 1)+(rows[j] >> i & 1) == 1 for i, j in combinations(range(n), 2))
    ds, S, _, s, z, p, r, gg = I.data(w, rows, 0, 1)
    assert ds == entry["scores"] and S == entry["S"] and p == entry["p"] and r == entry["r"]
    assert rows[0] >> 1 & 1
    assert sum(1 << (i-2) for i in range(2, n) if rows[0] >> i & 1) == entry["P_mask"]
    assert sum(1 << (i-2) for i in range(2, n) if rows[1] >> i & 1) == entry["C_mask"]
    H = 9*S-4*N**3-27*z*p*p
    assert H == entry["H"] and (H < 0) == entry["actual_counterexample"]
    assert cert["weights"] == [p, s-p, z]+w[2:]
    parent = [0, 0, 1]+list(range(2, n))
    arcs = {(1, 2)}
    for a, b in combinations(range(n+1), 2):
        if a < 3 and b < 3:
            continue
        arcs.add((a, b) if rows[parent[a]] >> parent[b] & 1 else (b, a))
    assert arcs == set(map(tuple, cert["arcs"])) and len(arcs) == len(cert["arcs"])
    edges = {tuple(sorted((a, a, b))) for a, b in arcs}
    edges |= {tri for tri in combinations(range(n+1), 3)
              if all(sum((a, b) in arcs for b in tri) <= 1 for a in tri)}
    assert edges == set(map(tuple, cert["edges"])) and len(edges) == len(cert["edges"])
    received = I.R.inspect({"weights": cert["weights"], "edges": cert["edges"]})
    assert received["valid"] == cert["valid"] is True
    assert received["Q"] == cert["N"] == N
    assert received["K"] == cert["K"] == N**3-S+3*z*p*p
    assert received["margin_9K_minus_5Q3"] == cert["margin"] == -H
    assert received["density"] == cert["density"]
    assert received["checked_four_label_multisets"] == cert["four_multiset_count"]
    values, _ = I.bound_values(w, ds, 0, 1, gg)
    assert {key: str(value) for key, value in values.items()} == entry["full_rational_margins"]
    assert all(value <= F(H, 9) for value in values.values())
    assert I.R.global_reasons(w, S, I.R.triangles(rows)) == entry["global_exterior_rejection"]
    y, u, h = s-p, N-s-z-p, N-s-z
    Q, cube = sum(x*x for x in w), sum(x**3 for x in w)
    qp, rp = Q+2*s*z, cube+3*s*z*(s+z)
    outside = sum(3*x > N for x in w[2:])
    part_heavy = outside+int(3*(s+z) > N)
    incoming = 36*N*(s*u-z*(s+u))*y*y+(s+u)*(3*qp-N*N)**2
    exact_part = rp-N*qp+F(2*N**3, 9)+F((3*qp-N*N)**2, 12*N)+F(3*(s*u-z*(s+u))*y*y, s+u)
    switches = {}
    for name, types in (("unanimous", (1, 6)), ("sink", (1, 7))):
        moved = rows[:]
        for typ in types:
            for i in gg.get(typ, {}).get("labels", []):
                moved[1] ^= 1 << i
                moved[i] ^= 1 << 1
        switches[name] = S-I.R.energy(w, moved)[1]
    tests = {
        "source": u == 0, "elementary_c_completion": z >= 2*r,
        "elementary_b_completion": y >= 2*(z+p), "unanimous_type_family": set(gg) <= {0, 7},
        "all_vertex_marked": 5*max(max(x-d, 0)**3 for x, d in zip(w, ds)) >= 27*z*p*p,
        "marked_reversal": 5*y**3+27*z*(s*(z-2*r)-y*y) >= 0,
        "small_pair_moment": 3*qp <= N*N, "two_heavy_singleton_parts": outside >= 2,
        "full_incoming_variance": part_heavy <= 1 and incoming >= 0,
        "exact_part_cubic_incoming": exact_part >= 0,
        "partial_type_compression": sum(1 if 2*g["L"] >= h else len(g["labels"]) for g in gg.values()) <= 4,
        "c_switch_to_unanimous": switches["unanimous"] >= 0,
        "c_switch_to_sink": switches["sink"] >= 0,
        "global_stability": 5*(3*Q-N*N)**2 >= 108*N*z*p*p,
    }
    if set(gg) == {1, 6}:
        u0, p0, A = gg[1]["h"], gg[6]["h"], gg[1]["A"]
        tests.update(alternating_strip=p0 <= u0 <= 2*p0 and 2*z >= p0,
                     alternating_uniform_P_to_I=A == 0 and u0 >= p0,
                     alternating_uniform_I_to_P=A == u0*p0 and z*(2*s-p) >= s*s)
    assert [key for key, value in tests.items() if value] == entry["cheap_screen_rejection"]
    counts["retained_templates"] += 1
    counts["four_multisets"] += received["checked_four_label_multisets"]
    counts["completed_scalar_bounds"] += len(values)
    counts["completed_cheap_predicates"] += len(tests)
    counts["orientation_switch_identities"] += 2


def calibrate(counts):
    fixtures = ([3, 1, 1, 2, 2], [5, 2, 1, 1, 2, 3], [7, 1, 2, 2, 3, 4],
                [4, 3, 1, 2, 3, 4, 5], [8, 3, 2, 2, 2, 2, 2])
    eligible_p, assignments = 0, 0
    for w in fixtures:
        table = subsets(w[2:])
        n, s, z, h, q, cube, qp, rp, W = moments(w)
        for p, pmasks in table.items():
            if not 0 < p < min(s, h):
                continue
            eligible_p += 1
            A = W-s*(p+z)
            best_distance = min(abs((n-s)*r-A) for r in table)
            nearest_rows = [r for r in table if abs((n-s)*r-A) == best_distance]
            for selected in (("actual_cubic_endpoint",), ("actual_cubic_endpoint", "joint_endpoint", "pair_endpoint")):
                exhaustive_min = min(max(scalar(w, p, r)[name] for name in selected) for r in table)
                assert all(max(scalar(w, p, r)[name] for name in selected) == exhaustive_min for r in nearest_rows)
            for r, cmasks in table.items():
                values = scalar(w, p, r)
                K = W-s*(p+z)-z*r
                E = h*(s*(p+z)**2+z*r*r)+K*K
                Ep = h*(s*p*p+z*r*r)+K*K
                den = 288*n*h
                expanded = {
                    "actual_cubic_endpoint": 32*n*(9*h*cube+27*E-4*h*n**3-27*h*z*p*p),
                    "joint_endpoint": 24*h*(3*q-n*n)**2+540*n*E-135*h*(n*n-q)**2-864*n*h*z*p*p,
                    "pair_endpoint": 24*h*(3*qp-n*n)**2+576*n*Ep-144*h*(n*n-qp)**2-864*n*h*z*(s-p)**2,
                }
                assert all(F(value, den) == values[name] for name, value in expanded.items())
                assignments += len(pmasks)*len(cmasks)
                counts["calibration_distinct_mass_pairs"] += 1
    assert eligible_p == 17 and assignments == 1256
    counts["calibration_nearest_minima"] = 2*eligible_p
    counts["calibration_endpoint_mask_pairs_represented"] = assignments
    w = [2, 1, 450, 450, 100, 1]
    table = subsets(w[2:])
    minimum = min((scalar(w, p, r)["actual_cubic_endpoint"], p, r)
                  for p in table if 0 < p < 2 for r in table)
    assert minimum == (F(-29420697250, 9*1001), 1, 450)
    assert len(table[450]) == 2 and [i for i, x in enumerate(w) if 3*x > sum(w)] == [2, 3]
    counts["negative_excluded_calibration"] = 1
    # The frozen source incorrectly forces the sole heavy tail atom into P.
    omitted = [230, 230, 250, 3, 3, 2, 2]
    assert sum(omitted) == 720 and [i for i, x in enumerate(omitted) if 3*x > 720] == [2]
    omtable = subsets(omitted[2:])
    assert 30 in omtable[10] and 1 in omtable[250]
    assert rows_allowed(omitted, 10, 250)
    assert not any(0 < p < 230 and mask & 1 for p, masks in omtable.items() for mask in masks)
    assert 3*moments(omitted)[6] > 720**2 and not I.R.small_q(moments(omitted)[4], 720)
    assert 5*moments(omitted)[4] < 3*720**2
    small = [7, 1, 6, 1, 1]
    assert [i for i, x in enumerate(small) if 3*x > sum(small)] == [0, 2]
    stable = subsets(small[2:])
    assert [(p, mask) for p, masks in stable.items() for mask in masks
            if 0 < p < 7 and mask & 1] == [(6, 1)]
    assert rows_allowed(small, 6, 2)
    counts["forced_membership_scope_fixtures"] = 2
    return {"omitted_single_heavy_profile": omitted, "p": 10, "r": 250, "P_mask": 30, "C_mask": 1,
            "omitted_profile_envelope": str(max(scalar(omitted, 10, 250).values())),
            "two_heavy_forced_fixture": small, "forced_p": 6, "forced_P_mask": 1}


def main():
    global I
    resource.setrlimit(resource.RLIMIT_CPU, (4, 5))
    result_path = HERE/"endpoint-feasibility-profile-result.json"
    result = json.loads(result_path.read_text())
    assert result["source_sha256"] == digest(HERE/"endpoint-feasibility.py") == SOURCE
    deps = {name: digest(HERE/name) for name in result["dependencies"]}
    assert deps == result["dependencies"]
    spec = importlib.util.spec_from_file_location("frozen_independent_scalar_review", HERE/"two-mark-residual-review.py")
    I = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(I)
    assert digest(HERE/"two-mark-residual-review.py") == "f99a24d06a3e8f8b22eb5d86b4a853ed625e1401215f85030111cc194ba4a848"
    assert digest(HERE/"two-mark-exterior-review.py") == I.HELPER_HASH
    counts, records = Counter(), []
    STATE.update(status="RUNNING", counts=counts, records=records)
    c = result["count"]
    assert c["profile_requests"] == c["coarse_profiles_completed"]+c["coordinate_proposals_completed"] == 9109
    assert c["profile_requests"] == c["unique_profile_evaluations"]+c["cache_hit"]
    assert c["unique_profile_evaluations"] == c["profile_with_endpoint_assignment"]+sum(v for k, v in c.items() if k.startswith("profile_rejected_"))
    assert result["completed_coarse"] and c["coarse_profiles_started"] == c["coarse_profiles_completed"] == 1696
    assert result["completed_coordinate_sweeps"] == result["configuration"]["sweeps"] == 8
    assert result["status"] == "COMPLETED" and result["stop_reason"] == "planned_sweeps_completed"
    assert result["beta"] == result["configuration"]["beta"] == "2"
    for key, entry in result["candidates"].items():
        assert time.process_time() < 3.7
        w = entry["weights"]
        assert len(w) == int(key) and min(w) > 0 and sum(w) == 720
        n, s, z, h, q, cube, qp, rp, W = moments(w)
        assert 3*qp > n*n and not I.R.small_q(q, n) and 5*q < 3*n*n
        heavy = [i for i, x in enumerate(w) if 3*x > n]
        assert not(len(heavy) == 2 and 0 not in heavy)
        forced = sum(1 << (i-2) for i in heavy if i >= 2)
        best, minimizers, table, pc, mc, nc = exhaustive(w, forced, counts)
        assert best == F(*entry["score"]) and (entry["p"], entry["r"]) in minimizers
        assert entry["P_mask"] in table[entry["p"]] and entry["C_mask"] in table[entry["r"]]
        assert entry["P_mask"] & forced == forced
        assert entry["attainable_sum_count"] == len(table)
        assert entry["P_witness_count"] == sum(mask & forced == forced for mask in table[entry["p"]])
        assert entry["C_witness_count"] == len(table[entry["r"]])
        assert (entry["p_sums_examined"], entry["eligible_P_masks"], entry["endpoint_pairs_evaluated"]) == (pc, mc, nc)
        values = scalar(w, entry["p"], entry["r"])
        assert values == {name: F(*value) for name, value in entry["margins"].items()}
        template(entry, counts)
        counts["saved_envelope_bounds"] += len(values)
        records.append({"labels": int(key), "weights": w, "p": entry["p"], "r": entry["r"],
                        "exact_minimum_under_as_run_restriction": str(best), "minimizing_mass_pairs": minimizers,
                        "forced_heavy_tail_mask": forced, "full_template_H": entry["H"],
                        "global_rejection": entry["global_exterior_rejection"], "cheap_rejection": entry["cheap_screen_rejection"]})
    assert counts["retained_templates"] == 6 and counts["four_multisets"] == result["checked_four_multisets"] == 5726
    assert result["candidate_envelope_negative_count"] == c.get("negative_envelope_profiles", 0) == 0
    fixture = calibrate(counts)
    STATE.update(status="PASS_WITH_SCOPE_DEFECT", passed_retained_checks=True,
                 producer_source_sha256=SOURCE, producer_result_sha256=digest(result_path), dependencies=deps,
                 independent_helper_sha256={name: digest(HERE/name) for name in
                                           ("two-mark-residual-review.py", "two-mark-exterior-review.py", "template.py")},
                 producer_count=c, scope_defect=fixture,
                 producer_total_process_cpu_seconds=result["total_process_cpu_seconds"],
                 numerical_profile_campaign_rerun=False, producer_routines_imported=False,
                 scope="All six saved profiles: every attainable mass pair satisfying actual extra forced-heavy restriction; all saved envelope and completed-template bounds, exact full receivers and predicates. Aggregate stream counts checked for consistency only. Single-heavy forcing is an unjustified search restriction, not a theorem consequence.")
    save()
    print(json.dumps({key: value for key, value in STATE.items() if key not in ("records", "dependencies", "producer_count")}, indent=2))


if __name__ == "__main__":
    try:
        main()
    except BaseException as exc:
        STATE["status"] = "FAILED"
        STATE["failures"].append({"exception": repr(exc), "traceback": traceback.format_exc(),
                                  "total_process_cpu_seconds": time.process_time()})
        save()
        raise
