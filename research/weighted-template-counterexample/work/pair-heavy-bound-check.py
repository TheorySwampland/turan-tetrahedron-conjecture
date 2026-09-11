"""Exact identities and three illustrative heavy-region fixtures; no search."""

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
spec = importlib.util.spec_from_file_location("frozen_pair_check", DEPENDENCY)
BASE = importlib.util.module_from_spec(spec)
spec.loader.exec_module(BASE)
Poly = BASE.Poly


def identities():
    x, y, delta, epsilon, s, d = (Poly.var(i) for i in range(6))
    a, b, h = F(1, 3)+x, F(1, 3)+y, F(1, 3)-x-y
    tau, k = x+y, x*y
    mu = a*b+h*(a+b)
    r = a**3+b**3+h**3
    z = h-s
    checks = {
        "collapsed_jensen_deficit": F(4, 9)-r-3*mu**2
        - 3*(k*tau-(tau**2-k)**2),
        "heavy_score_separation": a*b-h*h-(tau+k-tau*tau),
        "part_moment_concentration": r-epsilon+3*(mu+delta*F(1, 2))**2
        -(r+3*mu**2)+epsilon-3*mu*delta-F(3, 4)*delta**2,
        "first_clipped_mean": a*b+b*h+h*a-mu,
        "second_clipped_mean": a*(b+h)+b*h-mu,
        "second_parameter_lower_bound": a*(b+h)-b*(a+h)-h*(a-b),
        "second_parameter_upper_bound": a*(b+h)-a*(a+h)-a*(b-a),
        "heavy_parameter_separation": 2*b-h-a-(3*b-1),
        "marked_raw_variance_remainder": s*(d+z)**2-4*z*d*d
        -s*(d-z)**2-4*z*d*(s-d),
    }
    assert all(not value.c for value in checks.values())
    return list(checks)


def fixture(name, weights, marked, target, reverse):
    n = len(weights)
    arcs = {(i, j) for i in range(n) for j in range(i+1, n)}
    for i, j in reverse:
        arcs.remove((j, i))
        arcs.add((i, j))
    assert (marked, target) in arcs
    scores = BASE.score_record(weights, arcs)
    N = sum(weights)
    s, z = weights[marked], weights[target]
    p = scores[marked]-z
    assert 0 < p < s
    heavy = [i for i, w in enumerate(weights) if 3*w>N]
    assert len(heavy) == 2
    winner, loser = heavy if tuple(heavy) in arcs else heavy[::-1]
    a, b = weights[winner], weights[loser]
    h = N-a-b
    light = [i for i in range(n) if i not in heavy]
    delta = h*h-sum(weights[i]**2 for i in light)
    L, tau = max(a, b), F(a+b)-F(2*N, 3)
    lam = F(a) if a <= b else F(a*(b+h), a+h)
    R = sum(w**3 for w in weights)
    S = R+3*sum(w*d*d for w, d in zip(weights, scores))
    base_margin = F(7*N, 36)*tau*tau
    split_margin = F(3, 2)*L*delta
    target_reward = 3*z*p*p
    assert 2*lam-h > L
    assert S-F(4*N**3, 9) > base_margin+split_margin
    assert split_margin >= target_reward
    assert S-F(4*N**3, 9)-target_reward > base_margin
    pair_arcs = arcs-{(marked, target)}
    template = BASE.direct_template(weights, sorted(pair_arcs))
    qpart = (s+z)**2+sum(w*w for i, w in enumerate(weights)
                         if i not in (marked, target))
    part_masses = [s+z]+[w for i, w in enumerate(weights)
                        if i not in (marked, target)]
    assert 3*qpart>N*N
    assert sum(3*w>N for w in part_masses) == 2
    pair_gap = F(5*N**3, 9)-template["ordered_numerator"]-3*z*(s-p)**2
    assert pair_gap == S-F(4*N**3, 9)-target_reward
    return {
        "name": name, "weights": weights, "marked": marked, "target": target,
        "tournament_arcs": sorted(arcs), "scores": scores,
        "heavy_winner": winner, "heavy_loser": loser,
        "light_mass": h, "tail_square_loss": delta,
        "clipping_parameter": lam, "outgoing_tail_score": p,
        "tournament_S": S, "part_square_moment": qpart,
        "old_small_part_region": False, "old_incoming_region": False,
        "heavy_baseline_margin": base_margin, "heavy_split_margin": split_margin,
        "target_reward": target_reward, "quantitative_pair_gap": pair_gap,
        "actual_missing_pair_template": template,
    }


def main():
    checks = identities()
    fixtures = [
        fixture("two heavy singletons outside the missing pair",
                [40, 40, 8, 8, 1, 1, 1, 1], 2, 3,
                [(5, 2), (6, 2), (7, 2)]),
        fixture("heavy marked endpoint loses to the other heavy vertex",
                [40, 40, 8, 3, 3, 3, 3], 0, 2,
                [(1, 0), (4, 0), (5, 0), (6, 0)]),
        fixture("heavy target endpoint and light marked endpoint",
                [40, 40, 8, 3, 3, 3, 3], 2, 0,
                [(2, 0), (4, 2), (5, 2), (6, 2)]),
    ]
    usage = resource.getrusage(resource.RUSAGE_SELF)
    result = {
        "status": "PASS",
        "scope": "nine coefficient identities and three illustrative actual templates; no search",
        "source_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "read_only_dependency": DEPENDENCY.name,
        "dependency_sha256": sha256(DEPENDENCY.read_bytes()).hexdigest(),
        "coefficient_identities": checks,
        "fixtures": fixtures,
        "four_multisets_checked": sum(x["actual_missing_pair_template"]["four_multisets_checked"]
                                      for x in fixtures),
        "process_cpu_seconds": process_time(),
        "peak_rss_bytes": usage.ru_maxrss if sys.platform == "darwin" else 1024*usage.ru_maxrss,
        "failed_or_discarded_executions": 0,
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(BASE.encode(result), indent=2)+"\n")
    print(json.dumps({key: result[key] for key in
                      ("status", "four_multisets_checked", "process_cpu_seconds", "peak_rss_bytes")}))


if __name__ == "__main__":
    main()
