"""Exact incoming-profile identities and fixed actual fixtures; no search."""

import resource
resource.setrlimit(resource.RLIMIT_CPU, (5, 5))
from fractions import Fraction as F
from hashlib import sha256
import importlib.util
from itertools import combinations
import json
from math import lcm
from pathlib import Path
import sys
from time import process_time
import traceback

HERE = Path(__file__).resolve().parent
STATE = {"status": "INITIALIZING", "template_search": False, "prior_failed_invocations": []}


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def encode(value):
    if isinstance(value, F):
        return str(value)
    if isinstance(value, dict):
        return {str(k): encode(v) for k, v in value.items()}
    if isinstance(value, (tuple, list)):
        return [encode(v) for v in value]
    return value


def identities(Poly):
    p, u, z, B, delta, w = [Poly.var(i) for i in range(6)]
    b = p+5*u-4*z
    c = 2*p*p+2*p*(z+u)+5*z*z-4*u*u-8*u*z
    a = c+18*B
    H = lambda s: s**3+3*u*s*s+3*((z+p)**2+2*B)*s-F(4, 9)*(s+z+p+u)**3-3*z*p*p
    tests = {
        "shift_polynomial": 9*(H(p+delta)-H(p))-delta*(5*delta**2+3*b*delta+3*a),
        "incoming_constant_completion": c+9*(u*u-w)-5*(z+F(1, 5)*(p-4*u))**2-F(9, 5)*(p+u)**2+9*w,
        "incoming_discriminant": 5*(c+9*(u*u-w))-b*b-9*((p+z)**2-5*w),
        "boundary_quadratic": 5*delta**2+3*b*delta+3*a-5*(delta+F(3, 10)*b)**2-3*a+F(9, 20)*b*b,
        "derivative_quadratic": 5*delta**2+2*b*delta+a-5*(delta+F(1, 5)*b)**2-a+F(1, 5)*b*b,
    }
    s, q, v, d, z, x = [Poly.var(i) for i in range(6)]
    n, mass = s+q+v, q+v
    numerator = s*mass*d*d+2*s*v*d*z+v*(s+q)*z*z
    tests["three_group_square"] = n*(s*x*x+q*(d-x)**2+v*(d+z-x)**2)-(n*x-mass*d-v*z)**2-numerator
    tests["two_group_square"] = (s+v)*(s*x*x+v*(d+z-x)**2)-((s+v)*x-v*(d+z))**2-s*v*(d+z)**2
    tests["branch_difference"] = (s+v)*numerator-n*s*v*(d+z)**2-q*(s*d-v*z)**2
    tests["common_incoming_amgm"] = (d+z)**2-4*d*z-(d-z)**2
    assert all(not poly.c for poly in tests.values()), [k for k, poly in tests.items() if poly.c]
    return list(tests)


def variance_floor(s, z, p, q, v):
    s, z, p, q, v = map(F, (s, z, p, q, v))
    d, u = s-p, q+v
    if not u:
        return F(0), F(0), "empty"
    if v*z <= s*d:
        return ((s*u*d*d+2*s*v*d*z+v*(s+q)*z*z)/(s+u),
                (u*d+v*z)/(s+u), "both_thresholds")
    return s*v*(d+z)**2/(s+v), v*(d+z)/(s+v), "upper_threshold"


def complete_energy(weights, arcs):
    scores = [sum((weights[j] for i, j in arcs if i == a), F(0)) for a in range(len(weights))]
    return scores, sum(w**3+3*w*d*d for w, d in zip(weights, scores))


def receive(weights, arcs, receiver):
    weights = list(map(F, weights))
    scale = lcm(*(w.denominator for w in weights))
    integer_weights = [int(w*scale) for w in weights]
    edges = {tuple(sorted((a, a, b))) for a, b in arcs}
    edges.update(t for t in combinations(range(len(weights)), 3)
                 if all(sum((a, b) in arcs for b in t) <= 1 for a in t))
    certificate = {"weights": integer_weights, "edges": [list(e) for e in sorted(edges)]}
    result = receiver.inspect(certificate)
    assert result["valid"] and not result["counterexample"]
    return {"certificate": certificate, "receiver": result, "scale": scale,
            "numerator": F(result["K"], scale**3)}


def fixture(name, s, z, iw, pw, c_incoming, c_outgoing, cross, receiver):
    weights = list(map(F, [s, z]+list(iw)+list(pw)))
    s, z = weights[:2]
    I = list(range(2, 2+len(iw)))
    P = list(range(2+len(iw), len(weights)))
    arcs = {(0, 1)} | {(i, 0) for i in I} | {(0, j) for j in P}
    arcs.update((1, i) if k in c_incoming else (i, 1) for k, i in enumerate(I))
    arcs.update((1, j) if k in c_outgoing else (j, 1) for k, j in enumerate(P))
    for group in (I, P):
        arcs.update((i, j) for i, j in combinations(group, 2))
    for k, i in enumerate(I):
        for ell, j in enumerate(P):
            out = cross == "I_to_P" or (cross == "mixed" and (k+ell)%2 == 0)
            arcs.add((i, j) if out else (j, i))
    assert all(int((a, b) in arcs)+int((b, a) in arcs) == 1 for a, b in combinations(range(len(weights)), 2))
    p, u = sum(weights[j] for j in P), sum((weights[i] for i in I), F(0))
    h, N, d = p+u, sum(weights), s-p
    assert s > p > 0 and z > 0
    QI = sum((weights[i]**2 for i in I), F(0))
    A = sum((weights[i]*weights[j] for i in I for j in P if (i, j) in arcs), F(0))
    v = sum((weights[i] for i in I if (i, 1) in arcs), F(0))
    B = sum((weights[i]*sum(weights[j] for a, j in arcs if a == i and j != 0) for i in I), F(0))
    W = u*u-2*B
    assert B == (u*u-QI)/2+A+z*v and W == QI-2*A-2*z*v
    b = p+5*u-4*z
    c = 2*p*p+2*p*(z+u)+5*z*z-4*u*u-8*u*z
    a = c+18*B
    scores, S = complete_energy(weights, arcs)
    gap = S-F(4, 9)*N**3-3*z*p*p
    boundary_weights = [p]+weights[1:]
    _, S0 = complete_energy(boundary_weights, arcs)
    gap0 = S0-F(4, 9)*sum(boundary_weights)**3-3*z*p*p
    shift = d*(5*d*d+3*b*d+3*a)/9
    assert gap-gap0 == shift and gap0 > 0 and gap > 0
    shift_screen = a >= F(3, 20)*min(b, 0)**2
    monotone_screen = a >= F(1, 5)*min(b, 0)**2
    if W <= h*h/5:
        assert monotone_screen and shift > 0
    if shift_screen:
        assert shift >= 0
    pair_arcs = arcs-{(0, 1)}
    pair_scores, _ = complete_energy(weights, pair_arcs)
    Qpart = (s+z)**2+sum(w*w for w in weights[2:])
    mu = (N*N-Qpart)/(2*N)
    V = sum(w*(score-mu)**2 for w, score in zip(weights, pair_scores))
    floor, center, branch = variance_floor(s, z, p, u-v, v)
    objective = lambda x: s*x*x+(u-v)*max(d-x, 0)**2+v*max(d+z-x, 0)**2
    assert objective(center) == floor <= V
    assert floor >= s*u*d*d/(s+u)
    assert floor >= s*v*(d+z)**2/(s+v)
    for point in (F(0), d, d+z, center-F(1, 3), center+F(1, 3)):
        assert objective(point) >= floor
    pair = receive(weights, pair_arcs, receiver)
    assert F(5, 9)*N**3-pair["numerator"]-3*z*d*d == gap
    inverse_arcs = {(1, 2)}
    for i, j in arcs-{(0, 1)}:
        if i == 0:
            inverse_arcs.update(((0, j+1), (1, j+1)))
        elif j == 0:
            inverse_arcs.update(((i+1, 0), (i+1, 1)))
        else:
            inverse_arcs.add((i+1, j+1))
    inverse = receive([p, d, z]+weights[2:], inverse_arcs, receiver)
    assert inverse["numerator"] == N**3-S+3*z*p*p
    if F(207, 100)*floor >= 3*z*d*d:
        assert gap > 0
    return {"name": name, "weights": weights, "arcs": sorted(arcs), "scores": scores,
            "p": p, "u": u, "q": u-v, "v": v, "Q_I": QI, "A_IP": A,
            "B": B, "W": W, "a": a, "b": b, "shift": shift,
            "gap": gap, "matching_boundary_gap": gap0,
            "derivative_at_current_weight": (5*d*d+2*b*d+a)/3,
            "uniform_shift_screen": W <= h*h/5,
            "boundary_screen": shift_screen, "monotone_screen": monotone_screen,
            "actual_pair_variance": V, "incoming_variance_floor": floor,
            "variance_center_relative_p": center, "variance_branch": branch,
            "rational_variance_screen": F(207, 100)*floor >= 3*z*d*d,
            "pair": pair, "inverse": inverse}


def main():
    Poly = load("incoming_frozen_poly", HERE/"quantitative-pair-check.py").Poly
    receiver = load("incoming_independent_receiver", HERE/"template.py")
    STATE.update(status="RUNNING", identities=identities(Poly))
    specs = [
        ("four_type_spread", 6, 3, [1]*5, [2, 3], {0, 2, 4}, {0}, "mixed"),
        ("flow_pays_concentration", 7, 5, [7, 1], [2, 3], {0}, {1}, "I_to_P"),
        ("five_equal_large_incoming", 2, 7, [4]*5, [1], {0, 2, 4}, {0}, "P_to_I"),
        ("uniform_W_boundary", 20, 1, [10], [10], set(), {0}, "P_to_I"),
        ("empty_incoming", 2, 1, [], [1], set(), {0}, "mixed"),
        ("uniform_constant_obstruction", 101, 60, [90, 10], [100], {0, 1}, {0}, "P_to_I"),
        ("boundary_without_monotonicity", 156, 345, [200], [100], {0}, {0}, "P_to_I"),
        ("two_level_below_transition", 6, 2, [3, 1], [2], {0}, {0}, "P_to_I"),
        ("two_level_above_transition", 4, 5, [1, 3], [2], {0}, set(), "P_to_I"),
    ]
    specs.extend((f"incoming_subset_{mask}", 2, 1, [2, 2], [1],
                  {i for i in range(2) if mask >> i & 1}, {0}, "I_to_P")
                 for mask in range(4))
    records = [fixture(*spec, receiver) for spec in specs]
    named = {row["name"]: row for row in records}
    bad = named["uniform_constant_obstruction"]
    assert bad["shift"] < 0 and bad["a"] < 0
    distinct = named["boundary_without_monotonicity"]
    assert distinct["boundary_screen"] and not distinct["monotone_screen"]
    assert distinct["derivative_at_current_weight"] < 0
    better = named["two_level_below_transition"]
    assert better["rational_variance_screen"]
    assert F(208, 100)*F(6*4*16, 10) < 3*2*16
    assert [named[f"incoming_subset_{mask}"]["gap"]+F(4, 9)*8**3+3 for mask in range(4)] == [365, 323, 347, 329]
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    assert (rss if sys.platform == "darwin" else 1024*rss) < 200_000_000
    assert process_time() < 5
    STATE.update(status="PASS", fixture=records, fixture_count=len(records),
                 receiver_objects=2*len(records),
                 four_label_multisets=sum(row[k]["receiver"]["checked_four_label_multisets"]
                                          for row in records for k in ("pair", "inverse")))


if __name__ == "__main__":
    output = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE/"incoming-profile-result.json"
    try:
        main()
    except BaseException:
        STATE["status"] = "FAIL"
        STATE["traceback"] = traceback.format_exc()
        raise
    finally:
        rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        STATE.update(process_cpu_before_export=process_time(),
                     peak_rss_bytes=rss if sys.platform == "darwin" else 1024*rss,
                     source_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                     dependency_sha256={name: sha256((HERE/name).read_bytes()).hexdigest()
                                        for name in ("quantitative-pair-check.py", "template.py",
                                                     "pair-variance-optimal.md", "matching-theorem.md",
                                                     "two-mark-collapse-reduction.md")},
                     timing_scope="Total process CPU through measurement, before export and teardown",
                     resource_limit={"process_cpu_seconds": 5, "rss_bytes": 200_000_000, "workers": 1})
        output.write_text(json.dumps(encode(STATE), indent=2)+"\n")
        print(json.dumps({k: STATE.get(k) for k in ("status", "fixture_count", "receiver_objects",
                                                   "four_label_multisets", "process_cpu_before_export",
                                                   "peak_rss_bytes")}))
