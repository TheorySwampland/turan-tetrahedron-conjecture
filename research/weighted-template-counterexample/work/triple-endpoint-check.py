"""Exact boundary identities and six fixed actual tournaments; no search."""
from fractions import Fraction as F
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations
import json
from pathlib import Path
import resource
import sys

dependency = Path(__file__).with_name("quantitative-pair-check.py")
spec = spec_from_file_location("triple_final_helper", dependency)
module = module_from_spec(spec); spec.loader.exec_module(module)
P = module.Poly
p, k, r, z, a, b = (P.var(i) for i in range(6))
u, s, q = 2*p+k, p+r, p+k
cycle = 5*(r+q+z)**3-27*(r*r*z+r*q*q+q*z*z+2*r*q*z)
extra = 6*q*r*(q+z)-k*(r+q+z)**2
gap = (9*(u+p)*(s**3+z**3+u**3+p**3+3*s*(z+p)**2+3*z*u*u-3*z*p*p)
       +27*(u*s+p*z+u*p)**2-4*(u+p)*(s+z+u+p)**3)
edge_top = (6*p+2*k)*r*(r+3*p+k)-k*(3*p+k)**2
checks = {
    "alternating_edge_ternary_identity": gap-(u+p)*cycle-9*p*extra,
    "alternating_edge_z_zero_lower_endpoint":
        3*q*k*q-k*(F(1,2)*k+q)**2-k*(2*p*p+3*p*k+F(3,4)*k*k),
    "alternating_edge_z_top":
        6*q*r*(q+r+2*p)-k*(2*r+q+2*p)**2-edge_top,
    "alternating_edge_top_lower_endpoint":
        (6*p+2*k)*F(1,2)*k*(F(3,2)*k+3*p)-k*(3*p+k)**2-F(1,2)*k*k*(3*p+k),
}
assert all(not value.c for value in checks.values())


def atom_energy(s, z, u, p, x, v):
    return (s**3+z**3+u**3+p**3+3*s*(z+p)**2+3*z*(u+p-v)**2
            +3*u*(s+x/u)**2+3*p*(u+(z*v-x)/p)**2)


def rectangle_min(s, z, u, p):
    s, z, u, p = map(F, (s, z, u, p))
    assert u > 0 and p > 0 and z > 0
    clip = lambda t, high: max(F(0), min(t, high))
    points = [(x, v) for x in (F(0), u*p) for v in (F(0), p)]
    points += [(F(0), clip(p*p/(p+z), p)),
               (u*p, clip(p*(u+p)/(p+z), p)),
               (clip(u*p*(u-s)/(u+p), u*p), F(0)),
               (clip(u*p*(z+u-s)/(u+p), u*p), p)]
    lam = (z*(u+p)+u*(s+p))/(u+p+z)
    x, v = u*(lam-s), u+p-lam
    if 0 <= x <= u*p and 0 <= v <= p:
        points.append((x, v))
    return min((atom_energy(s, z, u, p, x, v), x, v) for x, v in points)


def fixture(name, s, z, iw, vw, ww, mode="pattern"):
    weights = list(map(F, [s, z]+iw+vw+ww))
    ni, nv = len(iw), len(vw)
    il = list(range(2, 2+ni)); vl = list(range(2+ni, 2+ni+nv))
    wl = list(range(2+ni+nv, len(weights))); pl = vl+wl
    arcs = {(0, 1)}
    arcs.update((1, i) for i in il); arcs.update((i, 0) for i in il)
    arcs.update((0, i) for i in pl); arcs.update((i, 1) for i in vl)
    arcs.update((1, i) for i in wl)
    for i, j in combinations(il+pl, 2):
        if mode == "switch" and i in il and j in pl:
            arc = (j, i)
        elif mode == "switch" and i in vl and j in wl:
            arc = (j, i)
        elif mode == "clamp" and i in il and j in pl:
            arc = (i, j)
        else:
            arc = (i, j) if (i+j) % 3 else (j, i)
        arcs.add(arc)
    assert len(arcs) == len(weights)*(len(weights)-1)//2
    s, z, u, p, v = F(s), F(z), sum(map(F, iw)), sum(map(F, vw+ww)), sum(map(F, vw))
    n = sum(weights)
    scores = module.score_record(weights, arcs)
    energy = sum(w**3+3*w*d*d for w, d in zip(weights, scores))
    x = sum(weights[i]*weights[j] for i in il for j in pl if (i, j) in arcs)
    converted_weights = [int(p), int(s-p), int(z)]+[int(w) for w in weights[2:]]
    converted_arcs = {(1, 2)}
    for i, j in arcs:
        if {i, j} == {0, 1}:
            continue
        left = [0, 1] if i == 0 else [i+1]
        right = [0, 1] if j == 0 else [j+1]
        converted_arcs.update((a, b) for a in left for b in right)
    direct = module.direct_template(converted_weights, converted_arcs)
    assert direct["ordered_numerator"] == n**3-energy+3*z*p*p
    actual_gap = energy-F(4, 9)*n**3-3*z*p*p
    assert actual_gap > 0
    record = {"name": name, "weights": weights, "arcs": sorted(arcs), "scores": scores,
              "s": s, "z": z, "u": u, "p": p, "v": v, "X": x,
              "S": energy, "target_gap": actual_gap, "converted_template": direct}
    if u >= p/2:
        lower, xmin, vmin = rectangle_min(s, z, u, p)
        phi = u*(5*u-9*s)**2/45 if u > 2*s else F(0)
        assert energy >= lower-phi
        if u <= 2*s or z >= 5*p/12:
            assert lower-phi >= F(4, 9)*n**3+3*z*p*p
        record["rectangle"] = {"min_B": lower, "X": xmin, "v": vmin,
                               "Phi": phi, "actual_bridge_slack": energy-lower+phi}
    if mode == "switch":
        alternatives = {}
        for target in ("all_sink", "all_alternating"):
            changed = {edge for edge in arcs if 1 not in edge or (0 in edge) or any(i in il for i in edge)}
            changed.update((1, i) if target == "all_sink" else (i, 1) for i in pl)
            other_scores = module.score_record(weights, changed)
            alternatives[target] = sum(w**3+3*w*d*d for w, d in zip(weights, other_scores))
        assert energy == 363 and alternatives == {"all_sink": F(369), "all_alternating": F(369)}
        record["uniform_incidence_comparison"] = alternatives
        record["interpretation"] = "Both uniform c-incidence changes increase S; this is not a target counterexample."
    if mode == "clamp":
        bp = u+(z*v-x)/p
        assert bp < p/2
        record["actual_P_external_mean"] = bp
    return record


fixtures = [
    fixture("small_incoming", 10, 3, [1], [2], [3]),
    fixture("middle_distributed", 9, 5, [3, 4], [1, 2], [1, 2]),
    fixture("large_incoming", 5, 7, [8, 9], [1], [2]),
    fixture("uniform_switch_obstruction", 3, 1, [3], [1], [1], "switch"),
    fixture("large_incoming_small_c", 5, 1, [8, 9], [1], [2]),
    fixture("outgoing_atom_threshold_fails", 10, 1, [4, 5], [1], [2, 2], "clamp"),
]
usage = resource.getrusage(resource.RUSAGE_SELF)
result = {
    "status": "PASS exact identities and six prescribed actual tournaments; no search",
    "source_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
    "dependency_sha256": sha256(dependency.read_bytes()).hexdigest(),
    "identity": list(checks), "fixture": fixtures,
    "four_multisets_checked": sum(f["converted_template"]["four_multisets_checked"] for f in fixtures),
    "previous_process_cpu_seconds_before_export": [.023488, .023289, .026493, .028250, .022356, .026343, .026856],
    "process_cpu_seconds_before_export": usage.ru_utime+usage.ru_stime,
    "peak_rss_bytes": usage.ru_maxrss if sys.platform == "darwin" else usage.ru_maxrss*1024,
    "failed_mathematical_invocations": 0,
}
assert result["process_cpu_seconds_before_export"]+.177075 < 5
assert result["peak_rss_bytes"] < 200_000_000
Path(__file__).with_name("triple-endpoint-check-result.json").write_text(json.dumps(module.encode(result), indent=2)+"\n")
print(json.dumps({key: result[key] for key in ("status", "four_multisets_checked", "process_cpu_seconds_before_export", "peak_rss_bytes")}))
