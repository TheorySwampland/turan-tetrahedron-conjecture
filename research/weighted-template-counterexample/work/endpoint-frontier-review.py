"""Independent finite replay of endpoint-frontier; no campaign or grid."""

import time
START_WALL = time.monotonic()
import resource
resource.setrlimit(resource.RLIMIT_CPU, (1, 1))
import hashlib
import importlib.util
import json
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import traceback

HERE = Path(__file__).resolve().parent
STATE = {"status": "INITIALIZING", "failures": []}
SOURCE = "3171a1b6a52f3ffe12ca9286c509127f96051210699dfe02506a4d7419ac5c0a"
RESULT = "fa570d36f626886a5187f17ec31ea71566b022946eb5c0f25f3e77be71cc92bd"


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE/filename)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def scalar_check(s, z, p, u, record, counts, qlo=0, qhi=None, rlo=0, rhi=None, one_heavy=False):
    s, z, p, u = map(F, (s, z, p, u))
    h, n = p+u, s+z+p+u
    b, m, large = n-s, min(p, u), max(p, u)
    qa, qb = max(F(0), F(qlo)), min(p*p+u*u, F(qhi) if qhi is not None else p*p+u*u)
    ra, rb = max(F(0), F(rlo)), min(h, F(rhi) if rhi is not None else h)
    A = s*u+z*h+h*h/2
    cuts = sorted({qa, qb} | {x for x in (m*h, 2*(A-b*ra), 2*(A-b*rb)) if qa < x < qb})
    intervals = list(zip(cuts, cuts[1:])) or [(qa, qb)]
    assert list(map(F, record["q_interval"])) == [qa, qb]
    assert list(map(F, record["r_interval"])) == [ra, rb]
    expected_methods = ["split_moment", "one_heavy_moment"] if one_heavy else ["split_moment"]
    assert list(record["component"]) == expected_methods
    minima = []
    for method in expected_methods:
        component = record["component"][method]
        assert len(component["pieces"]) == len(intervals)
        checked_pieces = []
        for saved, (lo, hi) in zip(component["pieces"], intervals):
            assert list(map(F, saved["q_interval"])) == [lo, hi]
            mid = (lo+hi)/2
            center = (A-mid/2)/b
            active = ra if center < ra else rb if center > rb else None
            def value(q):
                if method == "one_heavy_moment":
                    rt = n*(s*s+z*z+q)-2*n**3/9-s**3-z**3
                elif mid <= m*h:
                    rt = q*q/h
                else:
                    rt = m**3+(q-m*m)**2/large
                r = (A-q/2)/b if active is None else active
                W = (n*n-s*s-z*z-q)/2
                K = W-s*(z+p)-z*r
                return s**3+z**3+rt+3*(s*(z+p)**2+z*r*r+K*K/h)-4*n**3/9-3*z*p*p
            # Polynomial continuation only: these three interpolation points
            # need not be realizable moments or belong to the current cell.
            v0, v1, v2 = (value(lo+j) for j in range(3))
            a = (v2-2*v1+v0)/2
            c = v1-v0-a*(2*lo+1)
            d = v0-a*lo*lo-c*lo
            assert a > 0 and list(map(F, saved["coeff"])) == [a, c, d]
            critical = max(lo, min(hi, -c/(2*a)))
            expected_q = min((lo, hi, critical), key=value)
            expected_r = max(ra, min(rb, (A-expected_q/2)/b))
            assert F(saved["q"]) == expected_q and F(saved["r"]) == expected_r
            assert F(saved["value"]) == value(expected_q)
            checked_pieces.append(saved)
            counts["scalar_quadratic_pieces"] += 1
        winner = min(checked_pieces, key=lambda row: F(row["value"]))
        assert component["winner"] == winner and F(component["minimum"]) == F(winner["value"])
        minima.append(F(winner["value"]))
    assert F(record["lower_gap"]) == max(minima)
    counts["scalar_domain_replays"] += 1


def all_cut(gg, counts):
    groups = list(gg.values())
    n = len(groups)
    def mass(mask):
        return sum(groups[i]["h"] for i in range(n) if mask >> i & 1)
    def lower(mask):
        chosen = [groups[i] for i in range(n) if mask >> i & 1]
        a = sum(g["h"] for g in chosen)
        return sum(F(g["h"]*g["L"])+F(g["h"]**2-g["q"], 2) for g in chosen)+sum(
            F(g["h"]*j["h"]) for g, j in combinations(chosen, 2))
    remaining, prefix, prefix_mass = (1 << n)-1, 0, 0
    xx, blocks, rates, prefixes = [F(0)]*n, [], [], []
    while remaining:
        choices = [mask for mask in range(1, 1 << n) if mask & remaining == mask]
        chosen = max(choices, key=lambda mask: (lower(mask)/mass(mask)+prefix_mass, mask.bit_count()))
        rate = lower(chosen)/mass(chosen)+prefix_mass
        for i in range(n):
            if chosen >> i & 1:
                xx[i] = groups[i]["h"]*rate
        prefix |= chosen
        prefixes.append(prefix)
        blocks.append(chosen)
        rates.append(rate)
        remaining ^= chosen
        prefix_mass += mass(chosen)
    assert all(a >= b for a, b in zip(rates, rates[1:]))
    for mask in range(1, 1 << n):
        actual = sum(xx[i] for i in range(n) if mask >> i & 1)
        assert actual >= lower(mask)
        if mask in prefixes:
            assert actual == lower(mask)
    dual = [a-b for a, b in zip(rates, rates[1:])]
    for i, g in enumerate(groups):
        assert xx[i]/g["h"] == rates[-1]+sum(lam for lam, mask in zip(dual, prefixes) if mask >> i & 1)
    energy = sum(x*x/g["h"] for x, g in zip(xx, groups))
    counts["all_cut_kkt_certificates"] += 1
    return energy, {"scores": list(map(str, xx)), "prefixes": prefixes,
                    "base_mean": str(rates[-1]), "multipliers": list(map(str, dual)), "energy": str(energy)}


def check_fixture(row, counts):
    w, rows = row["weights"], row["rows"]
    ds, S, n, s, z, p, r, gg = I.data(w, rows, 0, 1)
    assert min(w) > 0 and 0 < p < s and n % 3 == 0
    arcs = {(i, j) for i in range(len(w)) for j in range(len(w)) if rows[i] >> j & 1}
    assert arcs == set(map(tuple, row["arcs"]))
    h, u, delta = n-s-z, n-s-z-p, s-p
    q, rt = sum(x*x for x in w[2:]), sum(x**3 for x in w[2:])
    Q, cube = sum(x*x for x in w), sum(x**3 for x in w)
    qp, rp = Q+2*s*z, cube+3*s*z*(s+z)
    assert (p, r, q, rt, sorted(gg)) == (row["p"], row["r"], row["q_tail"], row["R_tail"], row["tail_type"])
    actual = F(S)-F(4*n**3, 9)-3*z*p*p
    oldbounds, aux = I.bound_values(w, ds, 0, 1, gg)
    endpoint = oldbounds["fixed_weights_endpoint"]
    assert (str(actual), str(endpoint)) == (row["actual_gap"], row["actual_cubic_endpoint_gap"])
    Ktail = sum(w[i]*ds[i] for i in range(2, len(w)))
    variance = sum(F(w[i])*(ds[i]-F(Ktail, h))**2 for i in range(2, len(w)))
    assert actual == endpoint+3*variance
    partmu = F((n*n-qp)**2, 4*n)
    part_square = F((3*qp-n*n)**2, 12*n)
    incoming = part_square+F(2*s*u*delta*delta, s+u)-3*z*delta*delta
    pair_end = part_square+2*(s*p*p+z*r*r+F(Ktail*Ktail, h)-partmu)-3*z*delta*delta
    pair_actual = part_square+2*(s*p*p+sum(w[i]*ds[i]**2 for i in range(1, len(w)))-partmu)-3*z*delta*delta
    shifted = w[:]
    shifted[0] = p
    shifted_gap = F(I.R.energy(shifted, rows)[1])-F(4*sum(shifted)**3, 9)-3*z*p*p
    assert shifted_gap >= 0
    shift = actual-shifted_gap
    a = s+z
    endpoint_mean = F(s*p+z*r, a)
    lo = F(n*n-a*a-sum(g["h"]**2 for g in gg.values()), 2*n)
    hi = F(n*n-a*a, 2*n)
    center = F(h*n+2*a*endpoint_mean, 3*h+2*a)
    mu = max(lo, min(hi, center))
    conditioned = F(2*s*z*(p-r)**2, a)+3*n*(mu-F(n, 3))**2+F(2*a*n, h)*(endpoint_mean-mu)**2-3*z*delta*delta
    group_cyclic, group_b = gg.get(1, {}), gg.get(6, {})
    cyc, bmass = group_cyclic.get("h", 0), group_b.get("h", 0)
    k = a-p
    ell = -a*a+2*a*p-2*p*p+r*r+2*(group_b.get("J", 0)-group_cyclic.get("J", 0))-2*a*cyc
    transfer = F(5*k**3, 9)+3*ell*z+3*(2*k+bmass+cyc)*z*z-3*z**3
    gaps = {"coefficient_2_incoming_gap": incoming, "coefficient_2_pair_endpoint_gap": pair_end,
            "coefficient_2_actual_variance_gap": pair_actual, "conditioned_mass_gap": conditioned,
            "arc_transfer_gap": transfer, "actual_shift_gap": shift}
    assert all(str(value) == row[key] for key, value in gaps.items())
    assert all(value <= actual for value in gaps.values())
    energy, kkt = all_cut(gg, counts)
    C, end, group, lowercube, mean, moment, target = aux
    fullbounds = {"joint_endpoint": moment+F(15, 8)*(C+end-mean)-target,
                  "joint_all_cuts": moment+F(15, 8)*(C+energy-mean)-target,
                  "cubic_endpoint": s**3+z**3+lowercube+3*(C+end)-target,
                  "cubic_all_cuts": s**3+z**3+lowercube+3*(C+energy)-target,
                  "fixed_weights_all_cuts": cube+3*(C+energy)-target}
    assert {key: str(v) for key, v in fullbounds.items()} == row["bounds"]
    heavy = [i for i, x in enumerate(w) if 3*x > n]
    outside = sum(3*x > n for x in w[2:])
    part_heavy = outside+int(3*a > n)
    incoming_num = 36*n*(s*u-z*(s+u))*delta*delta+(s+u)*(3*qp-n*n)**2
    exact_part = rp-n*qp+F(2*n**3, 9)+part_square+F(3*(s*u-z*(s+u))*delta*delta, s+u)
    switched = {}
    for name, types in (("unanimous", (1, 6)), ("sink", (1, 7))):
        changed = rows[:]
        for typ in types:
            for i in gg.get(typ, {}).get("labels", []):
                changed[1] ^= 1 << i
                changed[i] ^= 1 << 1
        switched[name] = F(S-I.R.energy(w, changed)[1], 3*z)
        assert switched[name].denominator == 1
    compressed = sum(1 if 2*g["L"] >= h else len(g["labels"]) for g in gg.values())
    detail = {"part_second_moment": qp, "part_cube_moment": rp, "heavy_part_count": part_heavy,
              "outside_heavy_count": outside, "incoming_variance_numerator": incoming_num,
              "exact_part_cubic_incoming_margin": str(exact_part), "compressed_tail_count": compressed,
              "switch_unanimous_bracket": int(switched["unanimous"]), "switch_c_sink_bracket": int(switched["sink"])}
    assert detail == row["cheap_detail"]
    tests = {
        "source": u == 0, "elementary_c_completion": z >= 2*r, "elementary_b_completion": delta >= 2*(z+p),
        "unanimous_type_family": set(gg) <= {0, 7},
        "all_vertex_marked": 5*max(max(x-d, 0)**3 for x, d in zip(w, ds)) >= 27*z*p*p,
        "marked_reversal": 5*delta**3+27*z*(s*(z-2*r)-delta*delta) >= 0,
        "small_pair_moment": 3*qp <= n*n, "two_heavy_singleton_parts": outside >= 2,
        "full_incoming_variance": part_heavy <= 1 and incoming_num >= 0,
        "exact_part_cubic_incoming": exact_part >= 0, "partial_type_compression": compressed <= 4,
        "c_switch_to_unanimous": switched["unanimous"] >= 0, "c_switch_to_sink": switched["sink"] >= 0,
        "global_stability": 5*(3*Q-n*n)**2 >= 108*n*z*p*p}
    if set(gg) == {1, 6}:
        ui, pp, flow = gg[1]["h"], gg[6]["h"], gg[1]["A"]
        tests.update(alternating_strip=pp <= ui <= 2*pp and 2*z >= pp,
                     alternating_uniform_P_to_I=flow == 0 and ui >= pp,
                     alternating_uniform_I_to_P=flow == ui*pp and z*(2*s-p) >= s*s)
    old_tests = dict(tests)
    shift_bracket = 2*p*p+2*p*z+5*z*z+(p-4*z)*delta+F(5*delta*delta, 3)+u*(2*p+10*z+5*delta)-4*u*u-18*z*cyc
    support = set(gg)
    v3 = F(s*z*u*u, a)+F(a*u, a+u)*max(F(0), delta-F(z*u, a))**2 if support <= {1, 7} else None
    tests.update({
        "full_heavy_vertex": len(heavy) == 2 and (0 not in heavy or any(i != 0 and (i, 0) in arcs for i in heavy)),
        "dominating_arc": cyc == 0, "small_cyclic_shift": u <= s and shift_bracket >= 0,
        "complete_alternating_001_110": support <= {1, 6}, "complete_unanimous_000_111": support <= {0, 7},
        "001_111_uniform_I_to_P": support <= {1, 7} and all((i, j) in arcs for i in gg.get(1, {}).get("labels", []) for j in gg.get(7, {}).get("labels", [])) and u <= 2*(s+p),
        "001_111_uniform_P_to_I": support <= {1, 7} and all((j, i) in arcs for i in gg.get(1, {}).get("labels", []) for j in gg.get(7, {}).get("labels", [])) and u <= 2*s and p <= 2*u,
        "001_111_conditioned_variance": v3 is not None and 2*v3 >= 3*z*delta*delta,
        "coefficient_2_incoming": incoming >= 0, "coefficient_2_pair_endpoint": pair_end >= 0,
        "coefficient_2_actual_variance": pair_actual >= 0, "actual_shift_from_matching": shift >= 0,
        "conditioned_mass": conditioned >= 0, "arc_transfer_envelope": transfer >= 0})
    tests.update({"old_bound_"+key: v >= 0 for key, v in oldbounds.items()})
    tests.update({"all_cut_"+key: v >= 0 for key, v in fullbounds.items()})
    assert tests == row["classification"]
    reasons = I.R.global_reasons(w, S, I.R.triangles(rows))
    assert reasons == row["exterior_rejection"]
    assert (not any(tests.values()) and not reasons) == row["survives_current_conjunction"]
    normalized_template = {**row["template"], "margin": F(row["template"]["margin"])}
    wrapper = {"weights": w, "rows": rows, "template": normalized_template, "scores": ds, "S": S,
               "p": p, "r": r, "P_mask": sum(1 << (i-2) for i in range(2, len(w)) if rows[0] >> i & 1),
               "C_mask": sum(1 << (i-2) for i in range(2, len(w)) if rows[1] >> i & 1),
               "H": 9*actual, "actual_counterexample": actual < 0,
               "full_rational_margins": {key: str(v) for key, v in oldbounds.items()},
               "global_exterior_rejection": reasons, "cheap_screen_rejection": [key for key, v in old_tests.items() if v]}
    R.template(wrapper, counts)
    lower_r = max(F(0), F(z, 2), F(5*delta**3+27*z*(s*z-delta*delta), 54*z*s))
    scalar_check(s, z, p, u, row["scalar_fixed_q"], counts, qlo=q, qhi=q, rlo=min(lower_r, h), one_heavy=len(heavy) <= 1)
    assert r >= lower_r and F(row["scalar_fixed_q"]["lower_gap"]) <= endpoint
    counts["classification_predicates"] += len(tests)
    counts["saved_all_cut_bounds"] += len(fullbounds)
    counts["new_numeric_gaps"] += len(gaps)
    return {"name": row["name"], "actual_gap": str(actual), "endpoint_gap": str(endpoint),
            "incoming_gap": str(incoming), "survives": row["survives_current_conjunction"],
            "kkt_certificate": kkt}


def main():
    global I, R
    failure_path = HERE/"endpoint-frontier-review-failure.json"
    prior = json.loads(failure_path.read_text())
    assert prior["status"] == "FAILED" and len(prior["failures"]) == 1
    assert digest(HERE/"endpoint-frontier-review-initial.py") == prior["review_source_sha256"]
    STATE.update(prior_failed_replay_sha256=digest(failure_path),
                 prior_failed_replay_source_sha256=prior["review_source_sha256"],
                 prior_failed_replay_process_cpu=prior["process_cpu_before_export"])
    assert digest(HERE/"endpoint-frontier.py") == SOURCE
    assert digest(HERE/"endpoint-frontier-result.json") == RESULT
    result = json.loads((HERE/"endpoint-frontier-result.json").read_text())
    for name, expected in result["sha256"].items():
        assert digest(HERE/name) == expected
    helpers = {"endpoint-feasibility-review.py": "c9bbe2966d9d6ac67a94890fbe93eb411e56788f3ac7ba06d83eabe1418fae99",
               "two-mark-residual-review.py": "f99a24d06a3e8f8b22eb5d86b4a853ed625e1401215f85030111cc194ba4a848",
               "two-mark-exterior-review.py": "3a62180ae9b7a2d058d1c7dc893e599e6ef61d6141119c48ab9966340da6a204",
               "template.py": "49c8a5263b4f00841aaa710c3155489fd2cefbecd481e4929114d8b52b1972db"}
    assert all(digest(HERE/name) == value for name, value in helpers.items())
    I = load("independent_frontier_scalar", "two-mark-residual-review.py")
    R = load("independent_frontier_receiver", "endpoint-feasibility-review.py")
    R.I = I
    counts, records = Counter(), []
    STATE.update(status="RUNNING", counts=counts, records=records)
    for row in result["fixture"]:
        assert time.process_time() < 0.80
        records.append(check_fixture(row, counts))
    assert len(records) == 5 and counts["four_multisets"] == result["multisets_checked"] == 926
    assert sum(F(r["endpoint_gap"]) < 0 for r in records) == result["negative_endpoint_fixture_count"] == 1
    assert result["survivor_count"] == 0 and not any(r["survives"] for r in records)
    assert records[0]["endpoint_gap"] == "-91/33" and records[0]["incoming_gap"] == "480771/4975"
    # Only the standalone scalar API is called; producer main, calibration,
    # fixture constructor, and earlier campaigns are never invoked.
    producer = load("frozen_frontier_scalar_api", "endpoint-frontier.py")
    data = ((F(3), F(2), F(1), F(4)), (F(2), F(1), F(1), F(2)),
            (F(7, 3), F(2, 3), F(4, 3), F(5, 3)), (F(5), F(8), F(3), F(2)))
    for s, z, p, u in data:
        h = p+u
        for rlo, rhi in ((F(0), h), (h/3, 2*h/3), (h/2, h/2)):
            scalar_check(s, z, p, u, producer.scalar_lower(s, z, p, u, rlo=rlo, rhi=rhi), counts, rlo=rlo, rhi=rhi)
            counts["additional_api_domains"] += 1
        options = {"qlo": (p*p+u*u)/5, "qhi": 4*(p*p+u*u)/5,
                   "rlo": h/4, "rhi": 3*h/4, "one_heavy": True}
        scalar_check(s, z, p, u, producer.scalar_lower(s, z, p, u, **options), counts, **options)
        counts["additional_api_domains"] += 1
    assert result["calibration"] == {"scalar_fixture": 12, "rational_q_r_point": 3900,
        "near_cycle_identity": 16, "equal_atom_profile": 64, "equal_endpoint_polynomial_identity": 15}
    STATE.update(status="PASS", producer_source_sha256=SOURCE, producer_result_sha256=RESULT,
                 dependencies=result["sha256"], independent_helpers=helpers,
                 producer_process_cpu_before_export=result["process_cpu_before_export"],
                 producer_calibration_reexecuted=False, numerical_campaign_executed=False,
                 producer_scalar_api_called=True, cpu_hard_limit_seconds=1,
                 scope="All five fixed records, full multiset receivers, every recorded classification/numeric bound, independent all-cut KKT certificates, saved scalar pieces and sixteen extra finite API domains. API quadratics are independently reconstructed by polynomial interpolation. No producer calibration, fixture construction, or campaign rerun.")


if __name__ == "__main__":
    try:
        main()
    except BaseException as exc:
        STATE["status"] = "FAILED"
        STATE["failures"].append({"exception": repr(exc), "traceback": traceback.format_exc(),
                                  "process_cpu": time.process_time()})
        raise
    finally:
        STATE.update(process_cpu_before_export=time.process_time(),
                     wall_before_export=time.monotonic()-START_WALL,
                     peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
                     review_source_sha256=digest(Path(__file__)),
                     timing_scope="Process CPU including startup through finally measurement; export and teardown follow.")
        Path(__file__).with_suffix(".json").write_text(json.dumps(STATE, indent=2)+"\n")
        print(json.dumps({key: value for key, value in STATE.items() if key not in
                          ("records", "dependencies", "independent_helpers")}, indent=2))
