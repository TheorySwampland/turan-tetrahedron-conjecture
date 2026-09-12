"""Exact endpoint identities and seven prescribed all-four-type tournaments."""
from fractions import Fraction as F
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations
import json
from pathlib import Path
import resource
import sys

dependency = Path(__file__).with_name("quantitative-pair-check.py")
spec = spec_from_file_location("endpoint_cube_fixed_helper", dependency)
module = module_from_spec(spec); spec.loader.exec_module(module)
P = module.Poly
s, p, u, z, y, t = (P.var(i) for i in range(6))
D = u+p+z
K = z*(u+p)+u*(s+p)
ai, bp, kc = u*s+y, u*p+z*t-y, u+p-t
Y0 = u*p+z*t-F(1,2)*p*p
identity = {
    "weighted_score_conservation": ai+bp+z*kc-K,
    "weighted_score_square_completion":
        D*(p*ai*ai+u*bp*bp+u*p*z*kc*kc)-u*p*K*K
        -(p*ai-u*bp)**2-p*z*(ai-u*kc)**2-u*z*(bp-p*kc)**2,
    "corrected_threshold_derivative":
        6*p*(u*s+Y0)-6*u*F(1,2)*p*p-3*u*p*p
        -6*u*p*s-p*(6*z*t-3*p*p),
    "single_pair_deficit_difference":
        -3*s*z*(2*p-s)+3*z*p*p-3*z*(s-p)**2,
}
assert all(not value.c for value in identity.values())


def fixture(name, marked, target, common_c, common_d, out_h, out_w, all_i_to_p=False):
    weights = [marked, target]+common_c+common_d+out_h+out_w
    cursor = 2
    groups = []
    for block in (common_c, common_d, out_h, out_w):
        groups.append(list(range(cursor, cursor+len(block))))
        cursor += len(block)
    cg, dg, hg, wg = groups
    ig, pg = cg+dg, hg+wg
    arcs = {(0, 1)}
    arcs.update((i, 0) for i in ig); arcs.update((0, j) for j in pg)
    arcs.update((1, i) for i in cg); arcs.update((i, 1) for i in dg)
    arcs.update((j, 1) for j in hg); arcs.update((1, j) for j in wg)
    for i, j in combinations(list(range(2, len(weights))), 2):
        if all_i_to_p and i in ig and j in pg:
            arcs.add((i, j))
        else:
            arcs.add((i, j) if (2*i+j) % 3 else (j, i))
    assert len(arcs) == len(weights)*(len(weights)-1)//2
    assert all(groups)
    s, z = map(F, (marked, target))
    u, p = F(sum(common_c+common_d)), F(sum(out_h+out_w))
    v, h = F(sum(common_d)), F(sum(out_h))
    assert s > p > 0 and z > 0
    x = sum(F(weights[i]*weights[j]) for i in ig for j in pg if (i, j) in arcs)
    y, t = x+z*v, v+h
    scores = module.score_record(weights, arcs)
    n = F(sum(weights))
    energy = sum(F(w)**3+3*w*d*d for w, d in zip(weights, scores))
    a, b, k = s+y/u, u+(z*t-y)/p, u+p-t
    assert scores[0] == z+p and scores[1] == k
    assert max(0, z*(t-p)) <= y <= u*p+z*min(u, t)
    assert 0 <= t <= u+p
    actual_outside = {}
    for label, block, mean in (("I", ig, a), ("P", pg, b)):
        mass = sum(weights[i] for i in block)
        score_sum = sum(F(weights[i]*weights[j]) for i in block for j in range(len(weights))
                        if j not in block and (i, j) in arcs)
        assert score_sum == mass*mean
        actual_outside[label] = score_sum
    base = s**3+z**3+u**3+p**3+3*s*(z+p)**2
    atom = base+3*u*a*a+3*p*b*b+3*z*k*k
    d = u+p+z
    common = (z*(u+p)+u*(s+p))/d
    unconstrained = base+3*d*common*common
    target_value = F(4,9)*n**3+3*z*p*p
    phi = u*(5*u-9*s)**2/45 if u > 2*s else F(0)
    if u >= p/2:
        assert energy >= unconstrained-phi
    if F(12,25)*s <= p <= s and s <= u <= 2*s and z <= s/2:
        assert unconstrained >= target_value
    if 2*s <= u <= 3*s and F(4,9)*s <= z <= s/2 and F(12,25)*s <= p <= s:
        assert unconstrained-phi-target_value >= F(1474634,2657205)*s**3
    assert energy >= target_value
    original = module.direct_template(weights, arcs)
    assert original["ordered_numerator"] == n**3-energy
    inverse_weights = [int(p), int(s-p), int(z)]+weights[2:]
    inverse_arcs = {(1, 2)}
    for i, j in arcs:
        if (i, j) == (0, 1):
            continue
        left = [0, 1] if i == 0 else [i+1]
        right = [0, 1] if j == 0 else [j+1]
        inverse_arcs.update((a, b) for a in left for b in right)
    inverse = module.direct_template(inverse_weights, inverse_arcs)
    assert inverse["ordered_numerator"] == n**3-energy+3*z*p*p
    partial = module.direct_template(weights, arcs-{(0, 1)})
    assert partial["ordered_numerator"] == n**3-energy+3*s*z*(2*p-s)
    deficit = F(5,9)*n**3-partial["ordered_numerator"]
    floor_m = 3*z*max(s-p, 0)**2
    floor_c = 3*s*max(z-k, 0)**2
    assert deficit >= max(floor_m, floor_c)
    item = {
        "name": name, "weights": weights, "arc": sorted(arcs), "groups": groups,
        "all_four_types_positive": True, "s": s, "z": z, "u": u, "p": p,
        "v": v, "h": h, "X": x, "y": y, "t": t, "scores": scores,
        "outside_score_sum": actual_outside, "P_external_mean": b,
        "actual_S": energy, "atom_value": atom, "B_starstar": unconstrained,
        "Phi": phi, "target_gap": energy-target_value,
        "one_pair_deficit": deficit, "one_pair_endpoint_floors": [floor_m, floor_c],
        "ordinary_template": original, "inverse_template": inverse, "single_pair_template": partial,
    }
    if all_i_to_p:
        assert b < p/2
        x0 = u*p+z*h-p*p/2
        assert 0 <= x0 < x
        threshold_y = x0+z*v
        threshold_atom = base+3*u*(s+threshold_y/u)**2+3*p*(p/2)**2+3*z*k*k
        corrected_atom = atom+3*p*p*(b-p/2)
        assert energy >= corrected_atom >= threshold_atom >= unconstrained
        item["threshold"] = {"X0": x0, "corrected_atom": corrected_atom,
                              "threshold_atom": threshold_atom}
    if name == "residual_large_Phi":
        assert 2*s < u < 3*s and 2*s*u/(3*(s+u)) < z < s/2
    if name == "incoming_at_least_three_s":
        assert u >= 3*s and z < s/2
    if name == "old_small_p_region":
        assert p <= F(12,25)*s
    if name == "old_large_z_and_second_endpoint":
        assert z >= s/2 and floor_c > 0
    return item


fixtures = [
    fixture("incoming_at_most_s", 10, 3, [2,1], [1], [2], [3]),
    fixture("compact_middle", 10, 4, [4,3], [4,2], [2,1], [2,2]),
    fixture("residual_large_Phi", 20, 9, [15,10], [9,7], [3,4], [4,4]),
    fixture("incoming_at_least_three_s", 10, 4, [10,9], [8,6], [3], [4]),
    fixture("old_small_p_region", 20, 7, [9,8], [5,3], [3], [5]),
    fixture("outgoing_below_atom_threshold", 10, 4, [4,3], [4,2], [1], [2,2,2], True),
    fixture("old_large_z_and_second_endpoint", 20, 15, [2,2], [5,4], [3], [5]),
]
keys = ("ordinary_template", "inverse_template", "single_pair_template")
usage = resource.getrusage(resource.RUSAGE_SELF)
result = {
    "status": "PASS exact identities and seven fixed actual all-four-type tournaments; no search",
    "source_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
    "dependency_sha256": sha256(dependency.read_bytes()).hexdigest(),
    "identity": list(identity), "fixture": fixtures,
    "receiver_objects": len(fixtures)*len(keys),
    "four_multisets_checked": sum(item[key]["four_multisets_checked"] for item in fixtures for key in keys),
    "inverse_support": [len(item["inverse_template"]["integer_weights"]) for item in fixtures],
    "previous_route_cpu_seconds_before_export": [.034820, .035067],
    "process_cpu_seconds_before_export": usage.ru_utime+usage.ru_stime,
    "peak_rss_bytes": usage.ru_maxrss if sys.platform == "darwin" else usage.ru_maxrss*1024,
    "failed_mathematical_invocations": 1,
    "initial_failure_record": "endpoint-cube-check-failure.json",
    "initial_failure_cpu_seconds": None,
    "initial_failure_conservative_cpu_charge_seconds": 4,
}
assert result["process_cpu_seconds_before_export"]+.069887+4 < 5
assert result["peak_rss_bytes"] < 200_000_000
Path(__file__).with_name("endpoint-cube-check-result.json").write_text(json.dumps(module.encode(result), indent=2)+"\n")
print(json.dumps({key: result[key] for key in ("status", "receiver_objects", "four_multisets_checked", "inverse_support", "process_cpu_seconds_before_export", "peak_rss_bytes")}))
