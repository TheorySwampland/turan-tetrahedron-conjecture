"""Exact identities, root isolation, and full receivers for optimal pair variance."""

from time import process_time, monotonic
START_WALL = monotonic()
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
import importlib.util
from itertools import combinations
import json
from pathlib import Path
import resource
import sys
import traceback

HERE = Path(__file__).resolve().parent
STATE = {"status": "INITIALIZING", "failures": [], "template_search": False}


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


POLY_PATH = HERE / "quantitative-pair-check.py"
RECEIVER_PATH = HERE / "template.py"
Poly = load("frozen_pair_polynomial", POLY_PATH).Poly
receiver = load("independent_template_receiver", RECEIVER_PATH)


def encode(value):
    if isinstance(value, F):
        return str(value)
    if isinstance(value, dict):
        return {str(k): encode(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [encode(v) for v in value]
    return value


def save():
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    if sys.platform != "darwin":
        rss *= 1024
    STATE.update(process_cpu_seconds=process_time(),
                 wall_seconds_since_first_import=monotonic()-START_WALL,
                 peak_rss_bytes=rss, python=sys.version,
                 source_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                 dependency_sha256={p.name: sha256(p.read_bytes()).hexdigest()
                                    for p in (POLY_PATH, RECEIVER_PATH)})
    Path(__file__).with_suffix(".json").write_text(json.dumps(encode(STATE), indent=2)+"\n")


def identities():
    x, y, s, z, b, h = [Poly.var(i) for i in range(6)]
    tau, a = x+y, F(1, 3)+x
    B, H = F(1, 3)+y, F(1, 3)-x-y
    tests = {"merged_light_moment": a**3+B**3+H**3-a*a-B*B-H*H+F(2, 9)+3*x*y*tau}
    a, rho = 1-b, s
    v = 2*b-1
    tests["path_variance"] = ((a-rho)*b*b+b*rho*rho-a*a*b*b
                              -b*(rho-b*F(1, 2))**2-b**3*(a-F(1, 4)))
    n, d = b-b*b-F(2, 9), b**3*(F(3, 4)-b)
    P = 72*b**3-135*b*b+86*b-18
    tests["ratio_derivative_numerator"] = 36*((1-2*b)*d-n*b*b*(F(9, 4)-4*b))+b*b*P
    tests["root_derivative_positive"] = 216*b*b-270*b+86-216*(b-F(5, 8))**2-F(13, 8)
    tests["uniform_ratio_comparison"] = (72*(F(2, 3)*(1-b)*b**3-n)
        -18*(v+F(1, 6))**2-F(1, 2)+6*v**3+3*v**4)
    tests["coefficient_above_two"] = 288*(d-n)-(1+9*v+45*v*v-45*v**3-18*v**4)
    tests["positive_quadratic"] = 1+9*v+28*v*v-28*(v+F(9, 56))**2-F(31, 112)
    a, W, d0 = s+z, s+z+b, x
    tests["compatible_three_score_variance"] = (
        a*(W*(s*h*h+z*b*b+b*d0*d0)-(s*h+z*b+b*d0)**2)
        -W*s*z*(b-h)**2-b*(a*d0-s*h-z*b)**2)
    t, A, rho, delta, center = x, y, s, z, b
    B, H = 1-A, (1-t)*F(1, 3)
    tests["homogeneous_moment_extraction"] = (
        (H+t*A)**3+(H+t*B)**3+H**3
        -(H+t*A)**2-(H+t*B)**2-H*H+F(2, 9)
        -t**3*(F(2, 9)-A*B))
    retained = rho*center**2+(A-rho)*(B-center)**2+B*(rho-center)**2
    discarded = delta*center**2+(H-delta)*(B-center)**2+H*(rho-center)**2
    heavy = ((t*rho+delta)*(t*center)**2
             +(t*(A-rho)+H-delta)*(t*(B-center))**2
             +(t*B+H)*(t*(rho-center))**2)
    tests["homogeneous_square_extraction"] = heavy-t**3*retained-t*t*discarded
    tests["clipped_path_endpoint"] = B*(A-B*F(1, 2))**2+B**3*(A-F(1, 4))-A**3*B
    assert all(not value.c for value in tests.values()), [k for k,v in tests.items() if v.c]
    return list(tests)


def critical_polynomial(b):
    return 72*b**3-135*b*b+86*b-18


def ratio_numerator(b):
    return b-b*b-F(2, 9)


def ratio_denominator(b):
    return b**3*(F(3, 4)-b)


def isolate():
    lo, hi = F(11, 24), F(23, 50)
    assert critical_polynomial(lo) == -F(1, 96)
    assert critical_polynomial(hi) == F(137, 62500)
    for _ in range(64):
        mid = (lo+hi)/2
        if critical_polynomial(mid) < 0:
            lo = mid
        else:
            hi = mid
    assert critical_polynomial(lo) < 0 < critical_polynomial(hi)
    # Both numerator and denominator increase on this bracket, which is below 1/2.
    lower_ratio = ratio_numerator(lo)/ratio_denominator(hi)
    upper_ratio = ratio_numerator(hi)/ratio_denominator(lo)
    beta_lo, beta_hi = 3-upper_ratio, 3-lower_ratio
    assert F(207, 100) < beta_lo < beta_hi < F(208, 100)
    return {"root_interval": [lo, hi], "ratio_interval": [lower_ratio, upper_ratio],
            "beta_interval": [beta_lo, beta_hi], "bisections": 64}


def inspect(weights, code):
    n = len(weights)
    pairs = [pair for pair in combinations(range(n), 2) if pair != (0, 1)]
    arcs = {(a, b) if code >> k & 1 else (b, a) for k, (a, b) in enumerate(pairs)}
    edges = {tuple(sorted((a, a, b))) for a, b in arcs}
    edges.update(triple for triple in combinations(range(n), 3)
                 if all(sum((a, b) in arcs for b in triple) <= 1 for a in triple))
    certificate = {"weights": list(weights), "edges": [list(e) for e in sorted(edges)]}
    received = receiver.inspect(certificate)
    assert received["valid"] and not received["counterexample"]
    N = sum(weights)
    scores = [sum(weights[j] for i, j in arcs if i == a) for a in range(n)]
    parts = [weights[0]+weights[1]]+list(weights[2:])
    Q, R = sum(w*w for w in parts), sum(w**3 for w in parts)
    E = sum(w*d*d for w, d in zip(weights, scores))
    V = F(E)-F((N*N-Q)**2, 4*N)
    C = R-N*Q+F(2*N**3, 9)
    moment = F(3, 4*N)*(Q-F(N*N, 3))**2
    deficit = F(5*N**3, 9)-received["K"]
    assert received["K"] == N**3-R-3*E
    assert deficit == C+moment+3*V
    assert deficit >= moment+STATE["isolation"]["beta_interval"][1]*V
    heavy = [k for k, w in enumerate(parts) if 3*w > N]
    case = "at_most_one_heavy"
    if len(heavy) == 2:
        case = "uniform_heavy"
        if 0 in heavy:
            B = heavy[1]+1
            if ((0, B) in arcs) != ((1, B) in arcs):
                case = "mixed_heavy"
    return {"certificate": certificate, "arcs": sorted(arcs), "orientation_code": code,
            "receiver": received, "case": case, "N": N, "Q_part": Q, "R_part": R,
            "scores": scores, "energy": E, "variance": V, "C_N": C,
            "moment_term": moment, "deficit": deficit}


def main():
    resource.setrlimit(resource.RLIMIT_CPU, (5, 6))
    STATE.update(status="RUNNING", identities=identities(), isolation=isolate())
    weights_by_size = {
        3: [(11, 15, 22), (3, 4, 6), (1, 1, 2), (0, 1, 2)],
        4: [(2, 3, 4, 1), (5, 3, 6, 2)],
        5: [(4, 5, 8, 3, 2), (1, 6, 5, 1, 1)],
    }
    counts, retained = Counter(), []
    for n, fixtures in weights_by_size.items():
        codes = range(1 << (n*(n-1)//2-1)) if n <= 4 else (0, 1, 42, 85, 170, 255, 341, 511)
        for weights in fixtures:
            for code in codes:
                assert process_time() < 4.5
                item = inspect(weights, code)
                counts["templates"] += 1
                counts["four_multisets"] += item["receiver"]["checked_four_label_multisets"]
                counts[item["case"]] += 1
                retained.append(item)
    path = next(item for item in retained if item["certificate"]["weights"] == [11, 15, 22]
                and item["arcs"] == [(1, 2), (2, 0)])
    assert path["Q_part"] == 1160 and path["R_part"] == 28224 and path["C_N"] == -2880
    assert path["variance"] == F(9317, 3) and path["receiver"]["K"] == 52602
    path_ratio = (path["deficit"]-path["moment_term"])/path["variance"]
    assert path_ratio == F(19311, 9317)
    STATE.update(status="PASS", counts=counts, fixture_configuration=weights_by_size,
                 five_label_orientation_codes=[0, 1, 42, 85, 170, 255, 341, 511],
                 retained=retained, rational_sharpness_witness=path,
                 rational_coefficient_upper_bound=path_ratio,
                 scope="Eleven exact polynomial identities, 64 rational root bisections, and full receivers on eight prescribed weight profiles. All orientations at three/four labels; eight fixed codes at five labels. Fixtures verify a rational upper enclosure of the optimal coefficient, not arbitrary-support coverage; coverage is analytic.")
    save()
    print(json.dumps(encode({k:v for k,v in STATE.items() if k not in ("retained", "rational_sharpness_witness", "isolation")}), indent=2))


if __name__ == "__main__":
    try:
        main()
    except BaseException as exc:
        STATE.update(status="FAILED")
        STATE["failures"].append({"exception": repr(exc), "traceback": traceback.format_exc()})
        save()
        raise
