"""Exact flip identities and prescribed actual templates, with no search."""

import resource
resource.setrlimit(resource.RLIMIT_CPU, (5, 5))
from fractions import Fraction as F
from hashlib import sha256
import importlib.util
from itertools import combinations
import json
from pathlib import Path
import sys
from time import process_time
import traceback

HERE = Path(__file__).resolve().parent
STATE = {"status": "INITIALIZING", "search_runs": 0, "prior_failed_invocations": []}


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def identities(Poly):
    s, p, z, v, J, Q = [Poly.var(i) for i in range(6)]
    change_S = 3*s*(2*(z+p)*v+v*v)-3*(2*s*(z*v+J)+s*s*v)
    gain = 3*(v*(s*s-s*v-2*p*(s-z))+2*s*J)
    tests = {
        "energy_change": change_S-3*s*(v*(2*p+v-s)-2*J),
        "first_flip": -change_S+6*p*z*v-gain,
    }
    s, p, z, v, Q, A = [Poly.var(i) for i in range(6)]
    tests["first_flow_form"] = 3*(v*(s*s-s*v-2*p*(s-z))+s*(v*v-Q)+2*s*A)-3*(v*(s*s-2*p*(s-z))-s*Q+2*s*A)
    s, z, v, J, q, rP = [Poly.var(i) for i in range(6)]
    c_change = 3*z*(2*(q+rP)*v+v*v)-3*(2*z*(s*v+J)+z*z*v)
    tests["second_flip"] = -c_change-3*z*(v*(2*s+z-2*(q+rP)-v)+2*J)
    d, r, b = [Poly.var(i) for i in range(3)]
    f = 2*d-1+2*(1-d)*r
    denominator = b*(d+r)**2-3*r*d*d
    tests["exact_overlap"] = f*denominator-3*r*d*d-(b*f*(d+r)**2-6*r*d*d*(d+(1-d)*r))
    tests["amgm_overlap"] = f*(4*b-3*d)-3*d-2*((1-d)*(4*b-3*d)*r-(3*d*d-4*b*d+2*b))
    C = 3*d**3-7*d*d+6*d-1
    P = 2*(1-d)*r**3+C*r*r-d*(5*d*d-6*d+2)*r+d*d*(2*d-1)
    tests["coefficient_two_cubic"] = f*(d+r)**2-3*r*d*d*(d+(1-d)*r)-P
    K = -d**3-8*d*d+20*d-8
    tests["quadratic_discriminant"] = d*d*(5*d*d-6*d+2)**2-4*C*d*d*(2*d-1)+d**3*K
    assert all(not p.c for p in tests.values()), [k for k, p in tests.items() if p.c]
    value = -F(13, 25)**3-8*F(13, 25)**2+20*F(13, 25)-8
    assert value == F(1503, 15625) > 0
    return list(tests), value


def inverse(weights, arcs, p, helper, receiver):
    s, z = weights[:2]
    result_arcs = {(1, 2)}
    for i, j in arcs-{(0, 1)}:
        if i == 0:
            result_arcs.update(((0, j+1), (1, j+1)))
        elif j == 0:
            result_arcs.update(((i+1, 0), (i+1, 1)))
        else:
            result_arcs.add((i+1, j+1))
    # Keep original p as the a-weight in all three constructions.
    return helper.receive([p, s-p, z]+weights[2:], result_arcs, receiver)


def fixture(name, s, z, dw, cw, pw, mode, helper, receiver):
    weights = list(map(F, [s, z]+dw+cw+pw))
    s, z = weights[:2]
    D = list(range(2, 2+len(dw)))
    C = list(range(2+len(dw), 2+len(dw)+len(cw)))
    P = list(range(2+len(dw)+len(cw), len(weights)))
    arcs = {(0, 1)} | {(i, 0) for i in D+C} | {(0, i) for i in P}
    arcs.update((i, 1) for i in D)
    arcs.update((1, i) for i in C)
    # Alternate the two outgoing types, starting with 110.
    arcs.update((i, 1) if k % 2 == 0 else (1, i) for k, i in enumerate(P))
    for i, j in combinations(D+C+P, 2):
        if i in D and j not in D and mode == "D_sink":
            arcs.add((j, i))
        elif i in D and j not in D and mode == "D_source":
            arcs.add((i, j))
        else:
            arcs.add((i, j) if (i+j) % 2 else (j, i))
    p, v, q = (sum((weights[i] for i in group), F(0)) for group in (P, D, C))
    assert s > p > 0 and z > 0
    assert all(((i, j) in arcs)+((j, i) in arcs) == 1 for i, j in combinations(range(len(weights)), 2))
    rP = sum((weights[i] for i in P if (1, i) in arcs), F(0))
    QD = sum((weights[i]**2 for i in D), F(0))
    AD = sum((weights[i]*weights[j] for i in D for j in C+P if (i, j) in arcs), F(0))
    JD = sum((weights[i]*sum(weights[j] for j in D+C+P if (i, j) in arcs) for i in D), F(0))
    assert JD == (v*v-QD)/2+AD >= 0
    first = arcs-{(i, 0) for i in D} | {(0, i) for i in D}
    second = arcs-{(i, 1) for i in D} | {(1, i) for i in D}
    records = [inverse(weights, a, p, helper, receiver) for a in (arcs, first, second)]
    energies = [helper.complete_energy(weights, a)[1] for a in (arcs, first, second)]
    N, delta = sum(weights), s-p
    assert records[0]["numerator"] == N**3-energies[0]+3*z*p*p
    assert records[1]["numerator"] == N**3-energies[1]+3*p*z*(p+2*v)
    assert records[2]["numerator"] == N**3-energies[2]+3*z*p*p
    gainM = 3*(v*(s*s-s*v-2*p*(s-z))+2*s*JD)
    gainC = 3*z*(v*(2*s+z-2*(q+rP)-v)+2*JD)
    assert records[1]["numerator"]-records[0]["numerator"] == gainM
    assert records[2]["numerator"]-records[0]["numerator"] == gainC
    assert energies[1]-energies[0] == 3*s*(v*(2*p+v-s)-2*JD)
    d, r, t = delta/s, z/s, v/s
    f = 2*d-1+2*(1-d)*r
    L = 3*r*d*d/(2*(d+r)**2-3*r*d*d)
    variance = s*v*(delta+z)**2/(s+v)
    variance_screen = 2*variance >= 3*z*delta*delta
    assert variance_screen == (t >= L)
    uniform_region = p <= F(12, 25)*s or z >= s/2
    if uniform_region:
        assert f >= L and (not v or t <= f or variance_screen)
    if v and t <= f:
        assert gainM >= 0
    if 2*q+v+2*rP <= 2*s+z:
        assert gainC >= 0
    return {"name": name, "weights": weights, "arcs": sorted(arcs), "p": p, "q": q, "v": v,
            "r_P": rP, "Q_D": QD, "A_D": AD, "J_D": JD, "energies": energies,
            "gain_M": gainM, "gain_c": gainC, "flip_mass_threshold": s*f,
            "variance_mass_threshold": s*L, "variance_floor": variance,
            "variance_screen": variance_screen, "uniform_region": uniform_region,
            "new_outgoing_at_least_s": p+v >= s, "template": records}


def main():
    poly = load("flip_poly", HERE/"quantitative-pair-check.py").Poly
    helper = load("flip_receiver_helper", HERE/"incoming-profile.py")
    receiver = load("flip_direct_receiver", HERE/"template.py")
    names, K = identities(poly)
    STATE.update(status="RUNNING", identities=names, K_at_13_over_25=K)
    specs = [
        ("empty_common_group", 6, 3, [], [1], [2, 2], "mixed"),
        ("large_c_first_flip", 6, 3, [1], [3], [2, 2], "D_sink"),
        ("large_c_variance_and_crossed_split", 6, 3, [4], [3], [2, 2], "D_sink"),
        ("uniform_ratio_first_flip", 25, 1, [1], [9], [6, 6], "D_sink"),
        ("uniform_ratio_variance", 25, 1, [5], [9], [6, 6], "D_sink"),
        ("amgm_overlap_boundary", 6, F(15, 7), [F(6, 7)], [3], [2, 2], "D_sink"),
        ("actual_flow_rescues_first_flip", 5, 1, [1], [2], [2, 2], "D_source"),
        ("second_flip_beyond_first_mass_screen", 5, 1, [F(1, 10)], [1], [2, 2], "D_sink"),
        ("both_simple_flips_fail", 5, 1, [F(1, 10)], [6], [2, 2], "D_sink"),
        ("distributed_common_group", 8, 4, [1, 2, 1], [1, 2], [2, 3], "mixed"),
    ]
    rows = [fixture(*spec, helper, receiver) for spec in specs]
    by_name = {r["name"]: r for r in rows}
    assert by_name["large_c_first_flip"]["gain_M"] > 0
    assert by_name["large_c_variance_and_crossed_split"]["new_outgoing_at_least_s"]
    assert by_name["large_c_variance_and_crossed_split"]["variance_screen"]
    boundary = by_name["amgm_overlap_boundary"]
    assert boundary["gain_M"] == 0 and boundary["variance_screen"]
    rescued = by_name["actual_flow_rescues_first_flip"]
    assert rescued["flip_mass_threshold"] < 0 and rescued["gain_M"] > 0
    second = by_name["second_flip_beyond_first_mass_screen"]
    assert second["gain_M"] < 0 < second["gain_c"] and not second["variance_screen"]
    bad = by_name["both_simple_flips_fail"]
    assert bad["gain_M"] < 0 and bad["gain_c"] < 0 and not bad["variance_screen"]
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    rss = rss if sys.platform == "darwin" else rss*1024
    assert rss < 200_000_000 and process_time() < 5
    STATE.update(status="PASS", fixture=rows, fixture_count=len(rows), receiver_objects=3*len(rows),
                 four_label_multisets=sum(t["receiver"]["checked_four_label_multisets"]
                                          for row in rows for t in row["template"]))


if __name__ == "__main__":
    output = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE/"common-incoming-flip-result.json"
    try:
        main()
    except BaseException:
        STATE["status"] = "FAIL"
        STATE["traceback"] = traceback.format_exc()
        raise
    finally:
        rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        STATE.update(process_cpu_before_export=process_time(),
                     peak_rss_bytes=rss if sys.platform == "darwin" else rss*1024,
                     source_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                     dependency_sha256={name: sha256((HERE/name).read_bytes()).hexdigest() for name in
                                        ("quantitative-pair-check.py", "incoming-profile.py", "template.py",
                                         "incoming-profile.md", "pair-variance-optimal.md",
                                         "two-mark-collapse-reduction.md", "triple-endpoint.md")},
                     resource_limit={"process_cpu_seconds": 5, "rss_bytes": 200_000_000, "workers": 1},
                     timing_scope="Total process CPU through snapshot, before export and teardown")
        def encode(value):
            if isinstance(value, F):
                return str(value)
            if isinstance(value, dict):
                return {str(k): encode(v) for k, v in value.items()}
            if isinstance(value, (tuple, list)):
                return [encode(v) for v in value]
            return value
        output.write_text(json.dumps(encode(STATE), indent=2)+"\n")
        print(json.dumps({k: STATE.get(k) for k in ("status", "fixture_count", "receiver_objects",
                                                   "four_label_multisets", "process_cpu_before_export",
                                                   "peak_rss_bytes")}))
