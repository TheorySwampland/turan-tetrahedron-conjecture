"""Exact endpoint-conditioning identities and constructed illustrations; no search."""

from fractions import Fraction as F
from hashlib import sha256
import importlib.util
import json
from pathlib import Path
import resource
import sys
from time import process_time


HERE = Path(__file__).parent
DEPENDENCY = HERE / "quantitative-pair-check.py"
spec = importlib.util.spec_from_file_location("frozen_pair_arithmetic", DEPENDENCY)
BASE = importlib.util.module_from_spec(spec)
spec.loader.exec_module(BASE)
Poly = BASE.Poly


def identities():
    s, z, t, p, r, mu = (Poly.var(i) for i in range(6))
    a, n = s+z, s+z+t
    b = s*p+z*r
    checks = {
        "endpoint_variance": a*t*(s*p*p+z*r*r-n*mu*mu)
        +a*(n*mu-b)**2-s*z*t*(p-r)**2-n*(b-a*mu)**2,
        "three_group_centering": a*n*(s*p*p+z*r*r+t*mu*mu)
        -a*(b+t*mu)**2-s*z*n*(p-r)**2-t*(b-a*mu)**2,
    }
    for beta in (F(15, 8), F(2)):
        D = 3*t+beta*a
        # Here r denotes the paired endpoint mean, and p the global mean.
        checks[f"mean_completion_beta_{beta}"] = (
            3*t*D*(p-n*F(1, 3))**2+beta*a*D*(p-r)**2
            -3*beta*a*t*(r-n*F(1, 3))**2
            -(D*p-t*n-beta*a*r)**2)
    n, q, e = s, z, t
    checks["joint_formula_beta_15_8"] = (
        24*(q-n*n*F(1, 3))**2+60*n*e-15*(n*n-q)**2
        -(60*n*e+9*q*q+14*n*n*q-F(37, 3)*n**4))
    checks["joint_formula_beta_2"] = (
        3*(q-n*n*F(1, 3))**2+8*n*e-2*(n*n-q)**2
        -(8*n*e+q*q+2*n*n*q-F(5, 3)*n**4))
    assert all(not poly.c for poly in checks.values())
    return list(checks)


def joint_value(N, Q, E, beta):
    N, Q, E, beta = map(F, (N, Q, E, beta))
    variance = E-(N*N-Q)**2/(4*N)
    return 3*(Q-N*N/3)**2/(4*N)+beta*variance


def endpoint_mass_bound(s, z, groups, beta=F(2)):
    s, z, beta = map(F, (s, z, beta))
    groups = {key: F(groups.get(key, 0)) for key in ("00", "01", "10", "11")}
    assert s > 0 and z > 0 and beta > 0 and all(v >= 0 for v in groups.values())
    a, t = s+z, sum(groups.values())
    assert t > 0
    N = a+t
    p, r = groups["00"]+groups["01"], groups["00"]+groups["10"]
    m = (s*p+z*r)/a
    within = s*z*(p-r)**2/a
    lower = (N*N-a*a-sum(v*v for v in groups.values()))/(2*N)
    upper = (N*N-a*a)/(2*N)
    center = (t*N+beta*a*m)/(3*t+beta*a)
    clipped = max(lower, min(upper, center))
    bound = (beta*within+3*beta*a*N*(m-N/3)**2/(3*t+beta*a)
             +N*(3*t+beta*a)*(clipped-center)**2/t)
    direct = beta*within+3*N*(clipped-N/3)**2+beta*a*N*(m-clipped)**2/t
    assert bound == direct
    return {"beta": beta, "endpoint_mean": m, "endpoint_internal_variance": within,
            "mean_interval": [lower, upper], "unconstrained_mean": center,
            "clipped_mean": clipped, "bound": bound}


def three_group_variance(s, z, p, u):
    s, z, p, u = map(F, (s, z, p, u))
    a, d = s+z, s-p
    assert s > 0 and z > 0 and u >= 0 and d > 0
    return s*z*u*u/a+a*u*max(F(0), d-z*u/a)**2/(a+u)


def inspect(name, weights, arcs, scale=1):
    arcs = set(arcs)
    assert (0, 1) not in arcs and (1, 0) not in arcs
    template = BASE.direct_template(weights, sorted(arcs))
    N, s, z = sum(weights), F(weights[0]), F(weights[1])
    scores = BASE.score_record(weights, arcs)
    p = scores[0]
    assert 0 < p < s
    parts = [s+z]+list(map(F, weights[2:]))
    Q, R = sum(w*w for w in parts), sum(w**3 for w in parts)
    E = sum(w*d*d for w, d in zip(weights, scores))
    variance = E-(N*N-Q)**2/(4*N)
    C = R-N*Q+F(2*N**3, 9)
    gap = F(5*N**3, 9)-template["ordered_numerator"]-3*z*(s-p)**2
    assert template["ordered_numerator"] == N**3-R-3*E
    groups = {key: F(0) for key in ("00", "01", "10", "11")}
    for i, w in enumerate(weights[2:], 2):
        key = str(int((i, 0) in arcs))+str(int((i, 1) in arcs))
        groups[key] += w
    assert groups["01"] == groups["11"] == 0
    u = groups["10"]
    v3 = three_group_variance(s, z, p, u)
    assert variance >= v3 >= s*u*(s-p)**2/(s+u)
    rows = []
    for beta in (F(15, 8), F(2)):
        conditioned = endpoint_mass_bound(s, z, groups, beta)
        exact_joint = joint_value(N, Q, E, beta)
        assert conditioned["bound"] <= exact_joint
        assert exact_joint <= F(5*N**3, 9)-template["ordered_numerator"]
        rows.append({"beta": beta, "conditioned_mass_bound": conditioned,
                     "exact_variance_joint_value": exact_joint,
                     "exact_variance_joint_target_gap": (exact_joint-3*z*(s-p)**2)/scale**3})
    return {"name": name, "scale": scale, "weights": weights, "scores": scores,
            "N": N, "Q_part": Q, "R_part": R, "energy": E, "variance": variance,
            "C": C, "groups": groups, "V3": v3,
            "actual_target_gap": gap/scale**3, "bounds": rows, "template": template}


def terminal_fixture(name, incoming_weight, tail_weights, scale=1, cycle=False):
    weights = [10*scale, 10*scale, incoming_weight*scale]+tail_weights
    arcs = {(1, 2), (2, 0)}
    arcs.update((core, tail) for core in range(3) for tail in range(3, len(weights)))
    if cycle:
        assert len(tail_weights) == 3
        arcs.update(((3, 4), (4, 5), (5, 3)))
    return inspect(name, weights, arcs, scale)


def main():
    checked = identities()
    fixtures = [
        terminal_fixture("initial one-heavy-part illustration", 10, [1]),
        terminal_fixture("hard two-heavy-part obstruction", 11, [1]),
        terminal_fixture("terminal balanced three-cycle illustration", 11, [1, 1, 1], 3, True),
    ]
    first, hard, terminal = fixtures
    assert first["actual_target_gap"] == F(5585, 9)
    assert first["bounds"][0]["exact_variance_joint_target_gap"] == -F(105521, 372)
    assert (hard["Q_part"], hard["R_part"], hard["energy"], hard["variance"], hard["C"]) == (
        522, 9332, 2781, F(25991, 32), -F(812, 9))
    assert hard["actual_target_gap"] == F(6133, 9)
    assert hard["bounds"][0]["exact_variance_joint_target_gap"] == -F(109117, 768)
    assert hard["bounds"][1]["exact_variance_joint_target_gap"] == -F(3893, 96)
    assert terminal["actual_target_gap"] == F(6128, 9)
    assert terminal["bounds"][0]["exact_variance_joint_target_gap"] <= -F(108637, 768)
    assert terminal["bounds"][1]["exact_variance_joint_target_gap"] <= -F(3829, 96)

    # Mixed cross incidence in the new mass region, with two heavy parts.
    weights = [20, 25, 40, 5, 5, 5]
    arcs = {(1, 2), (1, 3), (2, 0), (3, 0), (2, 3), (4, 5)}
    arcs.update((core, tail) for core in (0, 1) for tail in (4, 5))
    arcs.update(((2, 4), (5, 2), (4, 3), (3, 5)))
    region = inspect("arbitrary-cross mass-region illustration", weights, arcs)
    assert region["Q_part"] == 3700
    assert sum(3*w > 100 for w in [45, 40, 5, 5, 5]) == 2
    assert 25 <= F(5, 3)*20 and 45 >= 2*(20-10)
    assert region["V3"] >= F(3, 2)*25*(20-10)**2
    fixtures.append(region)

    usage = resource.getrusage(resource.RUSAGE_SELF)
    result = {
        "status": "PASS", "scope": "six coefficient identities and four deliberately constructed templates; no search",
        "source_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "read_only_dependency": DEPENDENCY.name,
        "dependency_sha256": sha256(DEPENDENCY.read_bytes()).hexdigest(),
        "coefficient_identities": checked, "fixtures": fixtures,
        "terminal_family_true_gap_lower": F(6128, 9),
        "terminal_family_beta_15_8_joint_gap_upper": -F(108637, 768),
        "terminal_family_beta_2_joint_gap_upper": -F(3829, 96),
        "four_multisets_checked": sum(row["template"]["four_multisets_checked"] for row in fixtures),
        "process_cpu_seconds": process_time(),
        "peak_rss_bytes": usage.ru_maxrss if sys.platform == "darwin" else 1024*usage.ru_maxrss,
        "failed_or_discarded_executions": 0,
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(BASE.encode(result), indent=2)+"\n")
    print(json.dumps({key: result[key] for key in
                      ("status", "four_multisets_checked", "process_cpu_seconds", "peak_rss_bytes")}))


if __name__ == "__main__":
    main()
