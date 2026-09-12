"""Independent integer expansion and triangular Bernstein audit; no producer imports."""
import resource

resource.setrlimit(resource.RLIMIT_CPU, (1, 1))

from fractions import Fraction
from hashlib import sha256
from itertools import product
from math import comb
from pathlib import Path
import json
import sys


HERE = Path(__file__).resolve().parent
ZERO = (0, 0, 0)
SOURCE_HASH = "19d63ea47b9f9ee07a3b07e42794dcf4f371bee8bd44966438a7dd8ac1f57678"
RESULT_HASH = "dffd6b1b4b430cc7f28792483ee80e9f12b82351c1eecfaaf44f76aad1c6a5ad"
DEPENDENCY_HASH = "19be901e7f383737a1be3559fa05c93d5c1e3e5bbc40a3e6e524f3bad8b5b797"


def add(*items):
    out = {}
    for item in items:
        for exponent, value in item.items():
            out[exponent] = out.get(exponent, 0) + value
    return {exponent: value for exponent, value in out.items() if value}


def scale(poly, value):
    return {exponent: coefficient * value for exponent, coefficient in poly.items()
            if coefficient * value}


def multiply(left, right):
    out = {}
    for x, a in left.items():
        for y, b in right.items():
            exponent = tuple(x[i] + y[i] for i in range(3))
            out[exponent] = out.get(exponent, 0) + a * b
    return {exponent: value for exponent, value in out.items() if value}


def power(poly, exponent):
    out = {ZERO: 1}
    for _ in range(exponent):
        out = multiply(out, poly)
    return out


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def analytic_identity_checks(integer_quartic, S, P, U, Z):
    H = add(P, Z)
    D = add(U, H)
    N = add(S, D)
    base = add(
        scale(multiply(D, add(power(S, 3), power(U, 3), power(H, 3),
                              scale(multiply(S, power(H, 2)), 3))), 9),
        scale(multiply(power(U, 2), power(add(S, H), 2)), 27),
        scale(multiply(D, power(N, 3)), -4))
    bracket = add(multiply(U, add(scale(S, 2), Z)),
                  scale(power(H, 2), -1), scale(power(P, 2), -1))
    assert integer_quartic == add(base, scale(multiply(multiply(P, Z), bracket), 27))

    one = {ZERO: 1}
    h = {(1, 0, 0): 1}
    c = {(0, 1, 0): 1}

    def baseline(tail, excess):
        incoming = add(one, excess)
        denominator = add(incoming, tail)
        total = add(one, denominator)
        return add(
            scale(multiply(denominator, add(one, power(incoming, 3),
                  power(tail, 3), scale(power(tail, 2), 3))), 9),
            scale(multiply(power(incoming, 2), power(add(one, tail), 2)), 27),
            scale(multiply(denominator, power(total, 3)), -4))

    hm = add(h, scale(one, -1))
    form = add(
        multiply(power(hm, 2), multiply(add(h, one), add(scale(h, 5), scale(one, 13)))),
        scale(multiply(multiply(c, hm),
                       add(scale(power(h, 2), 7), scale(h, 10), scale(one, 19))), -1),
        scale(multiply(power(c, 2), add(power(h, 2), scale(h, -1), scale(one, 3))), 3),
        multiply(add(scale(one, 8), scale(h, -7)), power(c, 3)),
        scale(power(c, 4), 5))
    assert baseline(h, c) == form

    d, t = h, c
    K = add(scale(power(t, 4), 5), scale(power(t, 3), -7),
            scale(power(t, 2), 3), scale(t, -7), scale(one, 5))
    square_form = add(
        multiply(power(add(t, scale(one, -1)), 2),
                 add(scale(power(t, 2), 5), scale(t, 3), scale(one, 5))),
        scale(power(t, 2), -1))
    assert K == square_form
    dt_form = add(
        multiply(multiply(power(d, 2), power(add(t, scale(one, -2)), 2)),
                 add(scale(one, 9), multiply(d, add(t, scale(one, 7))))),
        multiply(power(d, 4), K))
    assert baseline(add(one, d), multiply(d, t)) == dt_form
    return ["stationary_gap_split", "baseline_incoming_shift",
            "baseline_bounded_tail_substitution", "quartic_square_identity"]


def verify():
    paths = {
        "producer_source": HERE / "endpoint-cube-middle.py",
        "producer_result": HERE / "endpoint-cube-middle-result.json",
        "producer_dependency": HERE / "quantitative-pair-check.py",
    }
    expected = dict(zip(paths, (SOURCE_HASH, RESULT_HASH, DEPENDENCY_HASH)))
    before = {name: digest(path) for name, path in paths.items()}
    assert before == expected
    primary = json.loads(paths["producer_result"].read_text())
    assert primary["source_sha256"] == SOURCE_HASH
    assert primary["dependency_sha256"] == DEPENDENCY_HASH

    # Multiply every weight by 50 before expanding, so all polynomial arithmetic
    # in the numerator uses integers. The final quartic is divided by 50**4.
    S = {ZERO: 50}
    P = {ZERO: 50, (1, 0, 0): -26}
    U = {ZERO: 50, (0, 1, 0): 50}
    Z = {(0, 0, 1): 25}
    D = add(U, P, Z)
    N = add(S, D)
    outgoing = add(Z, P)
    cubic = add(power(S, 3), power(P, 3), power(U, 3), power(Z, 3),
                scale(multiply(S, power(outgoing, 2)), 3),
                scale(multiply(Z, power(P, 2)), -3))
    score_sum = add(multiply(Z, add(U, P)), multiply(U, add(S, P)))
    integer_quartic = add(scale(multiply(D, cubic), 9),
                         scale(power(score_sum, 2), 27),
                         scale(multiply(D, power(N, 3)), -4))
    analytic_identity = analytic_identity_checks(integer_quartic, S, P, U, Z)
    quartic = {exponent: Fraction(value, 50**4)
               for exponent, value in integer_quartic.items()}
    assert tuple(max(exponent[i] for exponent in quartic) for i in range(3)) == (4, 4, 4)
    stored_power = {tuple(row["exponent"]): Fraction(row["coefficient"])
                    for row in primary["power_coefficient"]}
    assert len(stored_power) == len(primary["power_coefficient"])
    assert quartic == stored_power

    # Directly construct x^k(1-x)^(4-k) * binom(4,k), then solve its tensor
    # expansion by triangular elimination. This does not use the producer's
    # power-to-Bernstein binomial-ratio formula.
    basis = [
        {k + j: comb(4, k) * comb(4 - k, j) * (-1)**j
         for j in range(5 - k)}
        for k in range(5)
    ]
    residual = dict(quartic)
    coefficients = {}
    for index in product(range(5), repeat=3):
        leading = comb(4, index[0]) * comb(4, index[1]) * comb(4, index[2])
        coefficient = Fraction(residual.get(index, 0), leading)
        coefficients[index] = coefficient
        if not coefficient:
            continue
        for x, y, z in product(*(basis[k].items() for k in index)):
            exponent = (x[0], y[0], z[0])
            value = residual.get(exponent, 0) - coefficient * x[1] * y[1] * z[1]
            if value:
                residual[exponent] = value
            else:
                residual.pop(exponent, None)
    assert not residual
    stored_bernstein = {tuple(row["index"]): Fraction(row["coefficient"])
                       for row in primary["bernstein_coefficient"]}
    assert len(stored_bernstein) == len(primary["bernstein_coefficient"]) == 125
    assert stored_bernstein == coefficients
    assert all(value >= 0 for value in coefficients.values())
    zero_index = [list(index) for index, value in coefficients.items() if value == 0]
    assert zero_index == [[0, 0, 0], [0, 0, 1], [0, 1, 0], [1, 0, 0]]
    assert primary["tensor_degree"] == [4, 4, 4]
    assert primary["negative_count"] == 0 and primary["zero_count"] == 4
    assert Fraction(primary["minimum_coefficient"]) == 0
    after = {name: digest(path) for name, path in paths.items()}
    assert after == before
    return {
        "status": "PASS independent full-box Bernstein audit",
        "scope": "s>0, 12s/25<=p<=s, s<=u<=2s, 0<=z<=s/2",
        "coordinate": "p/s=1-13a/25, u/s=1+b, z/s=c/2, (a,b,c) in [0,1]^3",
        "polynomial": "9(u+p+z)[Bstarstar-4N^3/9-3zp^2] after s=1",
        "construction": "integer weight scaling by 50; direct Bernstein basis triangular elimination",
        "power_coefficient_count": len(quartic),
        "tensor_degree": [4, 4, 4],
        "bernstein_coefficient_count": len(coefficients),
        "positive_coefficient_count": sum(value > 0 for value in coefficients.values()),
        "zero_coefficient_index": zero_index,
        "negative_coefficient_count": 0,
        "expanded_basis_residual_term_count": 0,
        "complete_coefficient_equality": True,
        "source_data_unchanged": True,
        "additional_analytic_identity": analytic_identity,
        "input_sha256": before,
        "review_source_sha256": digest(Path(__file__)),
        "bernstein_coefficient": [
            {"index": list(index), "coefficient": str(value)}
            for index, value in coefficients.items()
        ],
    }


output = Path(sys.argv[1]) if len(sys.argv) == 2 else HERE / "endpoint-cube-middle-review.json"
if len(sys.argv) > 2:
    raise SystemExit("usage: endpoint-cube-middle-review.py [output.json]")
if output.exists():
    raise SystemExit("Refusing to overwrite an existing result; supply a new output path.")
try:
    result = verify()
except Exception as error:
    result = {"status": "FAIL", "error": repr(error),
              "review_source_sha256": digest(Path(__file__))}
usage = resource.getrusage(resource.RUSAGE_SELF)
result["mathematical_invocation"] = 1
result["failed_mathematical_invocations"] = int(result["status"] == "FAIL")
result["prior_mathematical_cpu_seconds"] = 0
result["process_cpu_seconds_before_export"] = usage.ru_utime + usage.ru_stime
result["peak_rss_bytes"] = usage.ru_maxrss if sys.platform == "darwin" else usage.ru_maxrss * 1024
result["hard_cpu_limit_seconds"] = 1
result["rss_limit_bytes"] = 200_000_000
if result["process_cpu_seconds_before_export"] >= 1 or result["peak_rss_bytes"] >= 200_000_000:
    result["status"] = "FAIL resource allowance"
    result["failed_mathematical_invocations"] = 1
output.write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps({key: result[key] for key in (
    "status", "process_cpu_seconds_before_export", "peak_rss_bytes",
    "mathematical_invocation", "failed_mathematical_invocations")}))
if not result["status"].startswith("PASS"):
    raise SystemExit(1)
