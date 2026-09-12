"""Independent saved-fixture audit for the residual feasibility study.

No producer, seed generator, search, or bound optimizer is imported. All scalar
bounds are rebuilt with fractions; saved all-cut optima are checked by KKT.
"""

from collections import Counter
from fractions import Fraction as F
import hashlib
import importlib.util
from itertools import combinations
import json
from pathlib import Path
import time

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location("old_independent_receiver", HERE/"two-mark-exterior-review.py")
R = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(R)
SOURCE_HASH = "a3f9a67f39776ca446c45f8015b5c40ba36631d24632b42b61664586425395fe"
HELPER_HASH = "3a62180ae9b7a2d058d1c7dc893e599e6ef61d6141119c48ab9966340da6a204"


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def cubic_lower(h, q):
    h, q = F(h), F(q)
    if not h:
        assert not q
        return F(0)
    assert 0 < q <= h*h
    k = h*h//q
    return ((2*k+1)*h*q-h**3)/(k*(k+1))


def internal_lower(h, q):
    h, q = F(h), F(q)
    if not h:
        assert not q
        return F(0)
    result = max(cubic_lower(h, q)+3*(h*h-q)**2/(4*h),
                 4*h**3/9+5*(q-h*h/3)**2/(4*h))
    if 5*q >= 3*h*h:
        for t in (F(1, 2), F(2, 3), F(3, 4), F(4, 5), F(9, 10), F(1)):
            q0 = (1+t*t)/2
            phi = (5+3*t*t-3*t+3*t**3)/8
            derivative = 3*(3*t*t+2*t-1)/(8*t)
            result = max(result, h**3*phi+h*(q-h*h*q0)*derivative)
    return result


def data(w, rows, m, c):
    ds, S = R.energy(w, rows)
    n, s, z = sum(w), w[m], w[c]
    p, r = ds[m]-z, ds[c]
    gg = {}
    for i in range(len(w)):
        if i in (m, c):
            continue
        typ = 6*int(rows[m] >> i & 1)+int(rows[c] >> i & 1)
        g = gg.setdefault(typ, {"labels": [], "h": 0, "q": 0, "r": 0, "D": 0,
                                "L": {0: s+z, 1: s, 6: z, 7: 0}[typ]})
        g["labels"].append(i)
        g["h"] += w[i]
        g["q"] += w[i]**2
        g["r"] += w[i]**3
        g["D"] += w[i]*ds[i]
    for g in gg.values():
        g["J"] = g["D"]-g["h"]*g["L"]
        labels = set(g["labels"])
        g["A"] = sum(w[i]*w[j] for i in labels for j in range(len(w))
                     if j not in labels and j not in (m, c) and rows[i] >> j & 1)
        assert 2*g["J"] == g["h"]**2-g["q"]+2*g["A"]
    return ds, S, n, s, z, p, r, gg


def check_scalars(w, rows, ds, S, m, c, gg, entry):
    n, s, z = sum(w), w[m], w[c]
    p, r = ds[m]-z, ds[c]
    y, u, t = s-p, n-s-z-p, n-s-z
    Q, cube = sum(x*x for x in w), sum(x**3 for x in w)
    pairq, partcube = Q+2*s*z, cube-s**3-z**3+(s+z)**3
    outside_heavy = sum(3*x > n for i, x in enumerate(w) if i not in (m, c))
    heavy = outside_heavy+int(3*(s+z) > n)
    incoming = 36*n*(s*u-z*(s+u))*y*y+(s+u)*(3*pairq-n*n)**2
    exact_part = partcube-n*pairq+F(2*n**3, 9)+F((3*pairq-n*n)**2, 12*n)+F(3*(s*u-z*(s+u))*y*y, s+u)
    compressed = sum(1 if 2*g["L"] >= t else len(g["labels"]) for g in gg.values())
    switches = {}
    for mode, flipped in (("unanimous", (1, 6)), ("c_sink", (1, 7))):
        changed = rows[:]
        for typ in flipped:
            for i in gg.get(typ, {}).get("labels", []):
                changed[c] ^= 1 << i
                changed[i] ^= 1 << c
        difference = S-R.energy(w, changed)[1]
        assert difference % (3*z) == 0
        switches[mode] = difference//(3*z)
    detail = {"part_second_moment": pairq, "part_cube_moment": partcube,
              "heavy_part_count": heavy, "outside_heavy_count": outside_heavy,
              "incoming_variance_numerator": incoming,
              "exact_part_cubic_incoming_margin": str(exact_part),
              "compressed_tail_count": compressed,
              "switch_unanimous_bracket": switches["unanimous"],
              "switch_c_sink_bracket": switches["c_sink"]}
    assert entry["detail"] == detail
    tests = {
        "source": u == 0,
        "elementary_c_completion": z >= 2*r,
        "elementary_b_completion": y >= 2*(z+p),
        "unanimous_type_family": set(gg) <= {0, 7},
        "all_vertex_marked": 5*max(max(x-d, 0)**3 for x, d in zip(w, ds)) >= 27*z*p*p,
        "marked_reversal": 5*y**3+27*z*(s*(z-2*r)-y*y) >= 0,
        "small_pair_moment": 3*pairq <= n*n,
        "two_heavy_singleton_parts": outside_heavy >= 2,
        "full_incoming_variance": heavy <= 1 and incoming >= 0,
        "exact_part_cubic_incoming": exact_part >= 0,
        "partial_type_compression": compressed <= 4,
        "c_switch_to_unanimous": switches["unanimous"] >= 0,
        "c_switch_to_sink": switches["c_sink"] >= 0,
        "global_stability": 5*(3*Q-n*n)**2 >= 108*n*z*p*p,
    }
    if set(gg) == {1, 6}:
        mi, mp, A = gg[1]["h"], gg[6]["h"], gg[1]["A"]
        tests.update(alternating_strip=mp <= mi <= 2*mp and 2*z >= mp,
                     alternating_uniform_P_to_I=A == 0 and mi >= mp,
                     alternating_uniform_I_to_P=A == mi*mp and z*(2*s-p) >= s*s)
    assert list(tests) == entry["all_cheap_checks"] and not any(tests.values())
    return detail


def bound_values(w, ds, m, c, gg):
    n, s, z = sum(w), w[m], w[c]
    p, r, h = ds[m]-z, ds[c], n-s-z
    Q, cube = sum(x*x for x in w), sum(x**3 for x in w)
    qt = Q-s*s-z*z
    C = s*ds[m]**2+z*r*r
    K = sum(g["D"] for g in gg.values())
    assert 2*K == n*n-Q-2*s*ds[m]-2*z*r
    endpoint, group = F(K*K, h), sum(F(g["D"]**2, g["h"]) for g in gg.values())
    lowercube = max(cubic_lower(h, qt), sum(cubic_lower(g["h"], g["q"]) for g in gg.values()))
    mean_energy = F((n*n-Q)**2, 4*n)
    moment = F(4*n**3, 9)+F((3*Q-n*n)**2, 12*n)
    base = s**3+z**3+3*C
    expanded, offsets = F(0), 0
    for g in gg.values():
        a, q, L, A = map(F, (g["h"], g["q"], g["L"], g["A"]))
        b, otherq = h-a, qt-q
        offset = 3*a*L*L+3*L*(a*a-q)+6*L*A
        offsets += offset
        if not b:
            expanded += internal_lower(a, q)+offset
        else:
            external = max(A*A/a, b*A-a*(b*b-otherq)/2)
            mixed = 3*max(F(0), A*A/b-b*q)
            expanded += max(cubic_lower(a, q)+3*F(g["D"]**2, g["h"]),
                            internal_lower(a, q)+offset+3*external+mixed)
    values = {"global_internal": internal_lower(n, Q),
              "joint_endpoint": moment+F(15, 8)*(C+endpoint-mean_energy),
              "cubic_endpoint": s**3+z**3+lowercube+3*(C+endpoint),
              "fixed_weights_endpoint": cube+3*(C+endpoint),
              "joint_actual_group": moment+F(15, 8)*(C+group-mean_energy),
              "cubic_actual_group": s**3+z**3+lowercube+3*(C+group),
              "fixed_weights_actual_group": cube+3*(C+group),
              "pooled_tail": base+offsets+internal_lower(h, qt),
              "expanded_group": base+expanded}
    target = F(4*n**3, 9)+3*z*p*p
    return {key: value-target for key, value in values.items()}, (C, endpoint, group, lowercube, mean_energy, moment, target)


def check_qp(entry, w, ds, m, c, gg, aux, counts):
    cut = entry["endpoint_all_cut_check"]
    C, endpoint, group, lowercube, mean_energy, moment, target = aux
    # The evaluator orders by incoming bits, opposite to our outgoing type bits.
    ordered = [gg[k] for k in sorted(gg, reverse=True)]
    assert [(tuple(g["incoming_bits"]), list(map(F, g["mass_moment_offset"]))) for g in cut["groups"]] == [
        ((1-int(typ >= 6), 1-(typ & 1)), [gg[typ]["h"], gg[typ]["q"], gg[typ]["L"]])
        for typ in sorted(gg, reverse=True)]
    qp = cut["qp"]
    xx, lam = list(map(F, qp["scores"])), list(map(F, qp["multipliers"]))
    masks, intercept = qp["active_cut_masks"], F(qp["dual_base"])
    assert len(xx) == len(ordered) and len(lam) == len(masks) and all(x >= 0 for x in lam)
    expected_score = sum(g["D"] for g in ordered)
    assert sum(xx) == F(qp["total_score"]) == expected_score
    for i, g in enumerate(ordered):
        assert xx[i]/g["h"] == intercept+sum(l for l, mask in zip(lam, masks) if mask >> i & 1)
    for mask in range(1, (1 << len(ordered))-1):
        take = [i for i in range(len(ordered)) if mask >> i & 1]
        mass, q = sum(ordered[i]["h"] for i in take), sum(ordered[i]["q"] for i in take)
        minimum = sum(ordered[i]["h"]*ordered[i]["L"] for i in take)+F(mass*mass-q, 2)
        actual = sum(xx[i] for i in take)
        assert actual >= minimum
        if mask in masks:
            assert actual == minimum
    assert qp["cut_count"] == (1 << len(ordered))-2
    energy = sum(x*x/g["h"] for x, g in zip(xx, ordered))
    assert endpoint <= energy <= group and energy == F(qp["energy"])
    assert F(cut["endpoint_tail_energy"]) == endpoint and F(cut["cut_improvement"]) == energy-endpoint
    s, z = w[m], w[c]
    cube = sum(x**3 for x in w)
    actualS = R.energy(w, entry["rows"])[1]
    expected = {"joint_endpoint": moment+F(15, 8)*(C+endpoint-mean_energy)-target,
                "joint_all_cuts": moment+F(15, 8)*(C+energy-mean_energy)-target,
                "cubic_endpoint": s**3+z**3+lowercube+3*(C+endpoint)-target,
                "cubic_all_cuts": s**3+z**3+lowercube+3*(C+energy)-target,
                "fixed_weights_all_cuts": cube+3*(C+energy)-target}
    assert {key: str(value) for key, value in expected.items()} == cut["bound_minus_target"]
    assert all(value <= actualS-target for value in expected.values())
    assert F(cut["actual_minus_target"]) == actualS-target
    assert cut["new_summary_bound_certifies"] == (max(expected["joint_all_cuts"], expected["cubic_all_cuts"]) >= 0)
    assert cut["old_endpoint_bound_certifies"] == (max(expected["joint_endpoint"], expected["cubic_endpoint"]) >= 0)
    counts["qp_kkt_certificates"] += 1


def check_counts(result):
    cc = result["count"]
    assert cc["seed_started"] == result["seed_completed"] == sum(c["started"] for c in result["coverage"])
    assert cc["seed_started"] == cc["seed_global_pass"]+sum(v for k, v in cc.items() if k.startswith("global_"))
    assert cc["oriented_arc_examined"] == cc["interior_arc"]+cc["ineligible_arc"]
    assert cc["interior_arc"] == cc.get("cheap_conjunction_pass", 0)+sum(v for k, v in cc.items() if k.startswith("cheap_") and k != "cheap_conjunction_pass")
    assert cc.get("cheap_conjunction_pass", 0) == cc.get("analytic_bound_rejected", 0)+cc.get("full_conjunction_pair", 0)
    assert cc.get("analytic_bound_rejected", 0) == sum(v for k, v in cc.items() if k.startswith("dominant_"))
    assert all(0 <= v <= cc.get("cheap_conjunction_pass", 0) for v in result["bound_closure_count_among_cheap_survivors"].values())
    assert result["calibration"]["count"]["bound_values"] == 9*result["calibration"]["count"]["actual_marked_fixture"]
    assert result["calibration"]["count"]["orientation_switch"] == 2*result["calibration"]["count"]["actual_marked_fixture"]


def check_retrospective(counts):
    path = HERE/"two-mark-residual-retrospective.json"
    result = json.loads(path.read_text())
    for name, expected in result["sha256"].items():
        assert digest(HERE/name) == expected
    assert result["sha256"]["two-mark-residual-retrospective.py"] == "c572338114eed7ac18db9573bf563ca6a2001542ceec2e2d8c5fabb5dd8a9b62"
    inputs = {phase: json.loads((HERE/f"two-mark-residual-{phase}-result.json").read_text())
              for phase in ("probe", "guided")}
    totals = Counter()
    seen = set()
    for saved in result["record"]:
        phase, n = saved["phase"], saved["n"]
        assert (phase, n) not in seen
        seen.add((phase, n))
        entry = inputs[phase]["boundary_fixtures"][str(n)]
        w, rows, m, c = entry["weights"], entry["rows"], entry["mark"], entry["target"]
        ds, S, N, s, z, p, r, gg = data(w, rows, m, c)
        u, delta, h, k = N-s-z-p, s-p, s+z, s+z-p
        samples = []
        for v in range(4):
            trial = w[:]
            trial[m], trial[c] = h-v, v
            samples.append(9*R.energy(trial, rows)[1]-4*N**3-27*v*p*p)
        polynomial = R.cubic(samples)
        ell = F(polynomial[1], 27)
        assert ell.denominator == 1
        b, cyc = gg.get(6, {}).get("h", 0), gg.get(1, {}).get("h", 0)
        assert polynomial[2] == 27*(2*k+b+cyc) and polynomial[3] == -27
        coefficient = {"h": h, "k": k, "p": p, "r": r, "b": b, "q": cyc,
                       "J_B": gg.get(6, {}).get("J", 0), "J_C": gg.get(1, {}).get("J", 0), "L": int(ell)}
        envelope = F(5*k**3, 9)+sum(F(polynomial[i], 9)*z**i for i in range(1, 4))
        actual = F(entry["H"], 9)
        slack = F(polynomial[0]-5*k**3, 9)
        assert slack >= 0 and actual == envelope+slack and envelope < 0
        heavy = [i for i, x in enumerate(w) if 3*x > N]
        heavy_applies = len(heavy) == 2 and (m not in heavy or any(i != m and rows[i] >> m & 1 for i in heavy))
        heavy_margin = None
        if heavy_applies:
            heavy_margin = F(7*N, 36)*(sum(w[i] for i in heavy)-F(2*N, 3))**2
            assert actual > heavy_margin > 0
        B = sum(w[i]*(ds[i]-s) for i in range(len(w)) if i != c and rows[i] >> m & 1)
        endpoint = w[:]
        endpoint[m] = p
        endpoint_gap = F(R.energy(endpoint, rows)[1])-F(4*sum(endpoint)**3, 9)-3*z*p*p
        shift = actual-endpoint_gap
        G = 3*(shift-6*(B-u*z)*delta)/delta
        small_cyclic = G-18*z*cyc
        assert endpoint_gap > 0 and shift < 0 and shift >= F(delta, 3)*small_cyclic
        alternating = set(gg) == {1, 6} and ((2*s >= u+p and 2*z >= p) or (2*z >= u+p and 2*s >= u))
        uniform_ip = uniform_pi = False
        if set(gg) == {1, 7}:
            flow = sum(w[i]*w[j] for i in gg[1]["labels"] for j in gg[7]["labels"] if rows[i] >> j & 1)
            uniform_ip = flow == u*p and u <= 2*(s+p)
            uniform_pi = flow == 0 and u <= 2*s and p <= 2*u
        predicates = {"transfer_envelope": envelope >= 0,
                      "transfer_uniform_condition": 10*ell >= -11*k*k,
                      "full_heavy_vertex_region": heavy_applies,
                      "dominating_arc": cyc == 0,
                      "small_cyclic_shift_region": u <= s and small_cyclic >= 0,
                      "nonnegative_actual_shift_from_matching_endpoint": shift >= 0,
                      "alternating_sequential_compression": alternating,
                      "001_111_uniform_I_to_P_region": uniform_ip,
                      "001_111_uniform_P_to_I_region": uniform_pi}
        expected = {"phase": phase, "n": n, "mark": m, "target": c, "weights": w, "rows": rows,
                    "tail_types": sorted(gg), "s": s, "z": z, "p": p, "u": u,
                    "original_margin_9K_minus_5N3": -entry["H"], "actual_energy_gap": str(actual),
                    "cubic_endpoint_gap": entry["bound_minus_target"]["cubic_endpoint"],
                    "maximum_as_run_bound_gap": entry["maximum_bound_margin"],
                    "transfer_coefficient": coefficient, "transfer_gap": str(envelope),
                    "merged_marked_slack": str(slack), "heavy_vertices": heavy,
                    "heavy_gap_lower": str(heavy_margin) if heavy_margin is not None else None,
                    "cyclic_intermediate_mass": cyc, "G": str(G), "small_cyclic_shift_bracket": str(small_cyclic),
                    "actual_B": B, "actual_shift": str(shift), "matching_endpoint_gap": str(endpoint_gap),
                    "classification": predicates}
        assert saved == expected, (phase, n, [(key, saved.get(key), value) for key, value in expected.items() if saved.get(key) != value])
        assert not any(predicates.values()) and F(expected["cubic_endpoint_gap"]) > 0
        totals.update({name: int(applies) for name, applies in predicates.items()})
        counts["retrospective_records"] += 1
        counts["retrospective_predicates"] += len(predicates)
        counts["retrospective_transfer_identities"] += 2
    assert seen == {(phase, n) for phase in ("probe", "guided") for n in range(7, 13)}
    assert dict(totals) == result["count"]
    assert result["passed"] and not result["changed_as_run_filters"] and not result["numerical_search"]
    return {"result_sha256": digest(path), "dependency_sha256": result["sha256"], "count": dict(totals)}


def main():
    start = time.process_time()
    assert digest(HERE/"two-mark-residual.py") == SOURCE_HASH
    assert digest(HERE/"two-mark-exterior-review.py") == HELPER_HASH
    files = [HERE/"two-mark-residual-probe-result.json"]
    guided = HERE/"two-mark-residual-guided-result.json"
    if guided.exists():
        files.append(guided)
    counts, studies, records = Counter(), [], []
    for path in files:
        result = json.loads(path.read_text())
        assert result["source_sha256"] == SOURCE_HASH
        for name, expected in result["dependencies"].items():
            assert digest(HERE/name) == expected
        check_counts(result)
        before = counts["retained_four_multisets"]
        for collection in ("survivors", "boundary_fixtures"):
            for key, entry in result[collection].items():
                assert time.process_time()-start < 2.70
                w, rows, m, c = entry["weights"], entry["rows"], entry["mark"], entry["target"]
                ds, S, n, s, z, p, r, gg = data(w, rows, m, c)
                assert n == 720 and len(w) == int(key) and min(w) > 0
                assert ds == entry["scores"] and S == entry["S"] and p == entry["p"]
                assert rows[m] >> c & 1 and 0 < p < s
                H = 9*S-4*n**3-27*z*p*p
                assert H == entry["H"]
                assert not R.global_reasons(w, S, R.triangles(rows))
                check_scalars(w, rows, ds, S, m, c, gg, entry)
                margins, aux = bound_values(w, ds, m, c, gg)
                assert {k: str(v) for k, v in margins.items()} == entry["bound_minus_target"]
                assert all(gap <= F(H, 9) for gap in margins.values())
                maxgap = max(margins.values())
                assert str(maxgap) == entry["maximum_bound_margin"]
                assert (maxgap < 0) == entry["full_conjunction_pass"] == (collection == "survivors")
                dist, tri = R.distance(w, R.triangles(rows))
                wrapper = dict(entry, N=n, best_pair=[H, m, c],
                               filtered_best_pair=R.as_list(R.selection(w, rows, ds, S, True)),
                               q_numerator=sum(x*x for x in w), global_rejection=[],
                               pair_rejection=R.pair_reason(w, rows, ds, m, c),
                               minimum_cycle_distance=dist, closest_cycle=R.as_list(tri))
                R.check_record(wrapper, counts)
                check_qp(entry, w, ds, m, c, gg, aux, counts)
                counts["independent_bound_values"] += len(margins)
                counts["direct_orientation_switches"] += 2
                records.append({"phase": result["phase"], "collection": collection, "labels": int(key),
                                "H": H, "maximum_bound_margin": str(maxgap), "full_conjunction_pass": maxgap < 0})
        assert counts["retained_four_multisets"]-before == result["exact_saved_four_multiset_count"]
        studies.append({"result": path.name, "sha256": digest(path), "count": result["count"],
                        "cpu_seconds": result["cpu_seconds"], "stop_reason": result["stop_reason"]})
    retrospective = check_retrospective(counts)
    ledger_path = HERE/"two-mark-residual-failure.json"
    ledger = json.loads(ledger_path.read_text())
    own_ledger = HERE/"two-mark-residual-review-failure.json"
    answer = {"passed": True, "count": dict(counts), "records": records, "studies": studies,
              "source_sha256": SOURCE_HASH, "independent_helper_sha256": HELPER_HASH,
              "review_source_sha256": digest(Path(__file__)),
              "heavy_screen_proof_sha256": digest(HERE/"pair-heavy-bound.md"),
              "failure_ledger_sha256": digest(ledger_path), "recorded_setup_failures": len(ledger["failures"]),
              "setup_failure_cpu_fully_recorded": all(f.get("cpu_seconds") is not None for f in ledger["failures"]),
              "retrospective": retrospective,
              "review_failure_ledger_sha256": digest(own_ledger),
              "review_failed_invocations": len(json.loads(own_ledger.read_text())["failures"]),
              "cpu_seconds": time.process_time()-start, "numerical_search_performed": False,
              "producer_routines_imported": False, "qp_optimizer_called": False,
              "scope": "Every retained fixture, complete template, cheap screen, scalar bound, orientation-switch identity, all-cut KKT certificate, and retrospective field/predicate; aggregate counter consistency only for unsaved seeds. No seed campaign, energy-repair trajectory, or calibration rerun."}
    Path(__file__).with_suffix(".json").write_text(json.dumps(answer, indent=2)+"\n")
    print(json.dumps(answer, indent=2))


if __name__ == "__main__":
    invocation_start = time.process_time()
    try:
        main()
    except Exception as error:
        failure_path = HERE/"two-mark-residual-review-failure.json"
        ledger = json.loads(failure_path.read_text())
        ledger["failures"].append({"exception": repr(error),
                                  "cpu_seconds": time.process_time()-invocation_start,
                                  "source_sha256": digest(Path(__file__)),
                                  "timing_scope": "post-import invocation body"})
        failure_path.write_text(json.dumps(ledger, indent=2)+"\n")
        raise
