"""Exact scalar endpoint relaxation and a fixed diagnostic set; no search."""

import time
START = time.monotonic()
from fractions import Fraction as F
import hashlib
import importlib.util
from itertools import combinations, combinations_with_replacement
import json
from pathlib import Path
import resource
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))


def load(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def poly_value(coeff, q):
    return coeff[0] * q*q + coeff[1] * q + coeff[2]


def add(a, b):
    return tuple(x+y for x, y in zip(a, b))


def square(a, b, factor):
    return (factor*a*a, 2*factor*a*b, factor*b*b)


def scalar_lower(s, z, p, u, qlo=0, qhi=None, rlo=0, rhi=None, one_heavy=False):
    """Rational lower bound. A negative result does not assert realizability.

    Uses the exact minimum of the P/I moment relaxation with continuous r.
    If one_heavy, also minimizes the capped-moment bound separately, then
    maximizes the two minima; it does not claim min(max)=max(min).
    q/r intervals must contain the actual second moment and endpoint score.
    """
    s, z, p, u, qlo, rlo = map(F, (s, z, p, u, qlo, rlo))
    assert s > p > 0 and z > 0 and u > 0
    h, N = p+u, s+z+p+u
    b, m, large = N-s, min(p, u), max(p, u)
    qhi = min(p*p+u*u, F(qhi) if qhi is not None else p*p+u*u)
    rhi = min(h, F(rhi) if rhi is not None else h)
    qlo, rlo = max(F(0), qlo), max(F(0), rlo)
    assert qlo <= qhi and rlo <= rhi
    A = s*u+z*h+h*h/2
    C = s**3+z**3+3*s*(z+p)**2-F(4, 9)*N**3-3*z*p*p
    cuts = {qlo, qhi}
    for point in (m*h, 2*(A-b*rlo), 2*(A-b*rhi)):
        if qlo < point < qhi:
            cuts.add(point)
    cuts = sorted(cuts)
    intervals = list(zip(cuts, cuts[1:])) or [(qlo, qhi)]
    components = {}
    for method in ("split_moment", "one_heavy_moment") if one_heavy else ("split_moment",):
        records = []
        for lo, hi in intervals:
            mid = (lo+hi)/2
            if method == "one_heavy_moment":
                rc = (F(0), N, N*(s*s+z*z)-F(2, 9)*N**3-s**3-z**3)
            elif mid <= m*h:
                rc = (1/h, F(0), F(0))
            else:
                rc = (1/large, -2*m*m/large, m**3+m**4/large)
            coeff = add(rc, square(F(-1, 2), A, 3/b))
            coeff = add(coeff, (F(0), F(0), C))
            center = (A-mid/2)/b
            active_r = rlo if center < rlo else rhi if center > rhi else None
            if active_r is not None:
                coeff = add(coeff, square(1/(2*b), active_r-A/b, 3*z*b/h))
            assert coeff[0] > 0
            critical = max(lo, min(hi, -coeff[1]/(2*coeff[0])))
            q = min((lo, hi, critical), key=lambda t: poly_value(coeff, t))
            records.append({"q_interval": [lo, hi], "coeff": coeff,
                            "q": q, "r": max(rlo, min(rhi, (A-q/2)/b)),
                            "value": poly_value(coeff, q)})
        winner = min(records, key=lambda row: row["value"])
        components[method] = {"minimum": winner["value"], "winner": winner, "pieces": records}
    return {"lower_gap": max(row["minimum"] for row in components.values()),
            "component": components, "q_interval": [qlo, qhi], "r_interval": [rlo, rhi]}


def direct_gap(s, z, p, u, q, Rtail, r):
    s, z, p, u, q, Rtail, r = map(F, (s, z, p, u, q, Rtail, r))
    h, N = p+u, s+z+p+u
    Q = s*s+z*z+q
    K = (N*N-Q)/2-s*(z+p)-z*r
    return s**3+z**3+Rtail+3*(s*(z+p)**2+z*r*r+K*K/h)-F(4, 9)*N**3-3*z*p*p


def receiver(template):
    w = template["weights"]
    edges = {tuple(edge) for edge in template["edges"]}
    checked = 0
    for quad in combinations_with_replacement(range(len(w)), 4):
        faces = [tuple(quad[:i]+quad[i+1:]) for i in range(4)]
        assert not all(face in edges for face in faces), quad
        checked += 1
    K = sum((1 if a == c else 3 if a == b or b == c else 6)*w[a]*w[b]*w[c]
            for a, b, c in edges)
    assert K == template["K"]
    return checked


def fixture(name, weights, pmask, cmask, tail_arcs, P, A, C):
    n = len(weights)
    arcs = {(0, 1)} | set(tail_arcs)
    for j in range(2, n):
        arcs.add((0, j) if pmask >> (j-2) & 1 else (j, 0))
        arcs.add((1, j) if cmask >> (j-2) & 1 else (j, 1))
    assert all(int((i, j) in arcs)+int((j, i) in arcs) == 1 for i, j in combinations(range(n), 2))
    rows = [sum(1 << j for a, j in arcs if a == i) for i in range(n)]
    scores, S = P.E.OLD.energy(weights, rows)
    N, s, z, p, r = sum(weights), weights[0], weights[1], scores[0]-weights[1], scores[1]
    u, h = N-s-z-p, N-s-z
    Q, R = sum(w*w for w in weights), sum(w**3 for w in weights)
    q, Rt = Q-s*s-z*z, R-s**3-z**3
    endpoint = direct_gap(s, z, p, u, q, Rt, r)
    actual = F(S)-F(4*N**3, 9)-3*z*p*p
    Ktail = sum(weights[i]*scores[i] for i in range(2, n))
    variance = sum(weights[i]*(F(scores[i])-F(Ktail, h))**2 for i in range(2, n))
    assert actual == endpoint+3*variance
    template = P.E.OLD.convert(weights, rows, (9*actual, 0, 1))
    assert 9*template["K"]-5*N**3 == -9*actual
    multisets = receiver(template)
    checks, groups, detail = P.cheap_screens(weights, rows, scores, S, 0, 1)
    support = set(groups)
    full = P.B.evaluate(weights, sorted(arcs), 0, 1)
    heavy = [i for i, w in enumerate(weights) if 3*w > N]
    transfer = A.lower_gap(weights, arcs, 0, 1)
    beta_incoming = F((3*(Q+2*s*z)-N*N)**2, 12*N)+F(2*s*u*(s-p)**2, s+u)-3*z*(s-p)**2
    pair_endpoint = F((3*(Q+2*s*z)-N*N)**2, 12*N)+2*(s*p*p+z*r*r+F(Ktail*Ktail, h)-F((N*N-Q-2*s*z)**2, 4*N))-3*z*(s-p)**2
    conditioned_groups = {f"{int(i in (0, 1))}{int(i in (0, 6))}": g["h"] for i, g in groups.items()}
    # Bit coordinates indicate tail -> M and tail -> c.
    conditioned = C.endpoint_mass_bound(s, z, conditioned_groups)["bound"]-3*z*(s-p)**2
    v3 = C.three_group_variance(s, z, p, u) if support <= {1, 7} else None
    high = len(heavy) == 2 and (0 not in heavy or any(i != 0 and (i, 0) in arcs for i in heavy))
    uniform_ip = support <= {1, 7} and all((i, j) in arcs for i in groups.get(1, {}).get("labels", []) for j in groups.get(7, {}).get("labels", [])) and u <= 2*(s+p)
    uniform_pi = support <= {1, 7} and all((j, i) in arcs for i in groups.get(1, {}).get("labels", []) for j in groups.get(7, {}).get("labels", [])) and u <= 2*s and p <= 2*u
    cyclic = groups.get(1, {}).get("h", 0)
    delta = s-p
    shift_bracket = 2*p*p+2*p*z+5*z*z+(p-4*z)*delta+F(5*delta*delta, 3)+u*(2*p+10*z+5*delta)-4*u*u-18*z*cyclic
    classification = dict(checks)
    shifted = list(weights)
    shifted[0] = p
    _, shifted_S = P.E.OLD.energy(shifted, rows)
    shifted_gap = F(shifted_S)-F(4*sum(shifted)**3, 9)-3*z*p*p
    assert shifted_gap >= 0
    pair_actual = F((3*(Q+2*s*z)-N*N)**2, 12*N)+2*(F(S-R, 3)-s*(z*z+2*z*p)-F((N*N-Q-2*s*z)**2, 4*N))-3*z*(s-p)**2
    assert pair_actual <= actual
    classification.update({"full_heavy_vertex": high, "dominating_arc": cyclic == 0,
        "small_cyclic_shift": u <= s and shift_bracket >= 0,
        "complete_alternating_001_110": support <= {1, 6},
        "complete_unanimous_000_111": support <= {0, 7},
        "001_111_uniform_I_to_P": uniform_ip, "001_111_uniform_P_to_I": uniform_pi,
        "001_111_conditioned_variance": v3 is not None and 2*v3 >= 3*z*(s-p)**2,
        "coefficient_2_incoming": beta_incoming >= 0,
        "coefficient_2_pair_endpoint": pair_endpoint >= 0,
        "coefficient_2_actual_variance": pair_actual >= 0,
        "actual_shift_from_matching": actual-shifted_gap >= 0,
        "conditioned_mass": conditioned >= 0, "arc_transfer_envelope": transfer >= 0})
    for key, value in P.bounds(weights, rows, scores, S, 0, 1).items():
        classification["old_bound_"+key] = value >= 0
    for key, value in full["bound_minus_target"].items():
        classification["all_cut_"+key] = value >= 0
    assert beta_incoming <= actual and pair_endpoint <= actual and conditioned <= actual and transfer <= actual
    lower_r = max(F(z, 2), F(5*delta**3+27*z*(s*z-delta*delta), 54*z*s), F(0))
    scalar = scalar_lower(s, z, p, u, qlo=q, qhi=q, rlo=min(lower_r, h), one_heavy=len(heavy) <= 1)
    assert scalar["lower_gap"] <= endpoint or r < lower_r
    return {"name": name, "weights": weights, "rows": rows, "arcs": sorted(arcs),
            "p": p, "r": r, "q_tail": q, "R_tail": Rt, "tail_type": sorted(support),
            "actual_gap": actual, "actual_cubic_endpoint_gap": endpoint,
            "coefficient_2_incoming_gap": beta_incoming, "coefficient_2_pair_endpoint_gap": pair_endpoint,
            "conditioned_mass_gap": conditioned, "arc_transfer_gap": transfer,
            "coefficient_2_actual_variance_gap": pair_actual, "actual_shift_gap": actual-shifted_gap,
            "bounds": full["bound_minus_target"], "cheap_detail": detail,
            "classification": classification, "exterior_rejection": P.E.status(weights, rows, scores, S),
            "scalar_fixed_q": scalar, "template": template, "full_multisets": multisets,
            "survives_current_conjunction": not any(classification.values()) and not P.E.status(weights, rows, scores, S)}


def calibration():
    count = {"scalar_fixture": 0, "rational_q_r_point": 0, "near_cycle_identity": 0, "equal_atom_profile": 0,
             "equal_endpoint_polynomial_identity": 0}
    data = ((F(3), F(2), F(1), F(4)), (F(2), F(1), F(1), F(2)),
            (F(7, 3), F(2, 3), F(4, 3), F(5, 3)), (F(5), F(8), F(3), F(2)))
    for s, z, p, u in data:
        h, m, large = p+u, min(p, u), max(p, u)
        for rlo, rhi in ((F(0), h), (h/3, 2*h/3), (h/2, h/2)):
            result = scalar_lower(s, z, p, u, rlo=rlo, rhi=rhi)
            count["scalar_fixture"] += 1
            for i in range(25):
                q = (p*p+u*u)*i/24
                Rlow = q*q/h if q <= m*h else m**3+(q-m*m)**2/large
                for j in range(13):
                    r = rlo+(rhi-rlo)*j/12
                    assert direct_gap(s, z, p, u, q, Rlow, r) >= result["lower_gap"]
                    count["rational_q_r_point"] += 1
        for k in range(1, 5):
            for ell in range(1, 5):
                q, rt = p*p/k+u*u/ell, p**3/(k*k)+u**3/(ell*ell)
                bound = scalar_lower(s, z, p, u, qlo=q, qhi=q)["lower_gap"]
                for j in range(k+1):
                    for a in range(ell+1):
                        assert direct_gap(s, z, p, u, q, rt, j*p/k+a*u/ell) >= bound
                count["equal_atom_profile"] += 1
    for x in (F(1, 4), F(1), F(3), F(7)):
        for z in (F(1, 100), F(1, 200)):
            s, p, u = 1+x*z, F(1), 1-(x+1)*z
            h, q, rt = p+u, p*p+u*u, p**3+u**3
            assert direct_gap(s,z,p,u,q,rt,u) == 3*(2*x+1)*z**3+3*x*x*(x+1)**2*z**4/h
            unanimous = -3*x*x*z**3+3*(x+1)**4*z**4/h
            assert direct_gap(s,z,p,u,q,rt,p) == unanimous
            if unanimous < 0:
                assert 2*s*u > 3*z*(s+u)
            count["near_cycle_identity"] += 2
    def L(h, p):
        return 5+6*p+3*(2*h+F(2, 5)*h*h-p)**2/(1+h)-F(4, 9)*(h+2)**3
    for h in map(F, range(5)):
        assert 225*(1+h)*L(h, 0) == 8*h**4+380*h**3+900*h*h-875*h+325
        assert 225*(1+h)*L(h, 1) == 8*h**4+380*h**3+360*h*h-2225*h+2350
        count["equal_endpoint_polynomial_identity"] += 2
    for v in map(F, range(5)):
        h = F(4, 3)+v
        assert 225*(1+h)*L(h, 1) == F(76898, 81)+F(22613, 27)*v+F(5896, 3)*v*v+F(1268, 3)*v**3+8*v**4
        count["equal_endpoint_polynomial_identity"] += 1
    assert (-875)**2-4*900*325 < 0
    U = lambda h: -F(14, 9)+F(11, 3)*h-F(4, 15)*h*h-F(4, 9)*h**3
    assert U(F(3, 4)) == F(617, 720) and U(F(4, 3)) == F(2194, 1215)
    return count


def serial(value):
    if isinstance(value, F):
        return str(value)
    if isinstance(value, dict):
        return {str(k): serial(v) for k, v in value.items()}
    if isinstance(value, (tuple, list)):
        return [serial(v) for v in value]
    return value


def main():
    P = load("frontier_residual", "two-mark-residual.py")
    A = load("frontier_transfer", "arc-transfer-envelope-check.py")
    C = load("frontier_conditioned", "pair-conditioned-check.py")
    count = calibration()
    specs = [("near_cycle_unanimous", [101, 1, 100, 98], 1, 1, [(2, 3)]),
             ("near_cycle_alternating", [101, 1, 100, 98], 1, 2, [(2, 3)]),
             ("near_cycle_three_type", [10100, 100, 10000, 9799, 1], 1, 5, [(2, 3), (2, 4), (3, 4)]),
             ("equal_endpoint_five_tail_atoms", [30, 30, 9, 9, 9, 9, 9], 3, 22,
              [(i, j) if (j-i)%5 <= 2 else (j, i) for i, j in combinations(range(2, 7), 2)]),
             ("attainable_continuous_center", [9, 57, 6, 12, 12, 12, 12], 1, 15,
              [(i, j) if (j-i)%5 <= 2 else (j, i) for i, j in combinations(range(2, 7), 2)])]
    records = [fixture(*args, P, A, C) for args in specs]
    assert records[0]["actual_cubic_endpoint_gap"] < 0
    assert records[1]["actual_cubic_endpoint_gap"] > 0
    assert all(not row["survives_current_conjunction"] for row in records)
    dependencies = ["endpoint-frontier.py", "two-mark-residual.py", "two-endpoint-bound.py",
        "arc-transfer-envelope-check.py", "pair-conditioned-check.py", "tournament-moment-frontier.py",
        "pair-variance-coefficient.md", "pair-heavy-bound.md", "alternating-closure.md",
        "private-closure.md", "pair-conditioned.md", "dominating-arc.md", "arc-transfer-envelope.md",
        "two-mark-exterior.py", "two-mark-search.py"]
    result = {"passed": True, "scope": "analytic scalar relaxation plus five fixed actual fixtures; no search",
              "calibration": count, "fixture": records, "negative_endpoint_fixture_count": sum(r["actual_cubic_endpoint_gap"] < 0 for r in records),
              "survivor_count": 0, "multisets_checked": sum(r["full_multisets"] for r in records),
              "sha256": {name: hashlib.sha256((HERE/name).read_bytes()).hexdigest() for name in dependencies},
              "process_cpu_before_export": time.process_time(), "wall_before_export": time.monotonic()-START,
              "peak_rss_bytes": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
              "timing_scope": "process CPU through measurement, excluding final JSON export and teardown"}
    (HERE / "endpoint-frontier-result.json").write_text(json.dumps(serial(result), indent=2)+"\n")
    print(json.dumps({k: serial(result[k]) for k in ("passed", "calibration", "negative_endpoint_fixture_count", "survivor_count", "multisets_checked", "process_cpu_before_export", "peak_rss_bytes")}))


if __name__ == "__main__":
    main()
