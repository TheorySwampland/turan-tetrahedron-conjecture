#!/usr/bin/env python3
"""Independent exact identities for the partial two-mark collapse result."""

from fractions import Fraction as F
from pathlib import Path
import hashlib
import importlib.util
import json
import resource
import time


HERE = Path(__file__).resolve().parent
HELPER = HERE / "marked-variance.py"
spec = importlib.util.spec_from_file_location("independent_polynomials", HELPER)
poly = importlib.util.module_from_spec(spec)
spec.loader.exec_module(poly)
add, scale, multiply = poly.add, poly.scale, poly.multiply
power, difference, constant = poly.power, poly.difference, poly.constant


def run():
    started = time.process_time()
    s, z, p, u, b, delta = map(poly.variable, range(6))
    identities = []

    def check(name, polynomial):
        assert not polynomial, (name, polynomial)
        identities.append(name)

    # The old polynomial module supplies arithmetic only, not these identities.
    tail = add(p, z)
    f = lambda mark: add(scale(power(mark, 3), 5),
                         scale(multiply(power(mark, 2), tail), -12),
                         scale(multiply(mark, power(tail, 2)), 15))
    derivative = add(scale(power(s, 2), 15), scale(multiply(s, tail), -24),
                     scale(power(tail, 2), 15))
    check("source derivative square", difference(derivative, add(
          scale(power(add(s, scale(tail, F(-4, 5))), 2), 15),
          scale(power(tail, 2), F(27, 5)))))
    check("source endpoint polynomial", difference(add(f(p),
          scale(multiply(z, power(p, 2)), -27)), multiply(p, add(
          scale(power(z, 2), 15), scale(multiply(z, p), -9), scale(power(p, 2), 8)))))
    check("source positive quadratic", difference(add(scale(power(z, 2), 15),
          scale(multiply(z, p), -9), scale(power(p, 2), 8)), add(
          scale(power(add(z, scale(p, F(-3, 10))), 2), 15),
          scale(power(p, 2), F(133, 20)))))
    # In these two identities u denotes c's outgoing score before reversal.
    actual_reversal = scale(add(
        multiply(s, difference(power(p, 2), power(add(p, z), 2))),
        multiply(z, difference(power(add(u, s), 2), power(u, 2)))), 3)
    reversal = scale(multiply(s, z, add(s, scale(z, -1), scale(difference(u, p), 2))), 3)
    check("designated arc reversal", difference(actual_reversal, reversal))
    y = difference(s, p)
    reversal_gap = add(scale(power(y, 3), F(5, 9)), scale(reversal, -1),
                       scale(multiply(z, power(p, 2)), -3))
    check("marked reversal screen", difference(reversal_gap, add(
          scale(power(y, 3), F(5, 9)), scale(multiply(z, difference(
          multiply(s, add(z, scale(u, -2))), power(y, 2))), 3))))
    # Here u is again the incoming mass and b is its tail-score contribution.
    def energy(mark):
        return add(power(mark, 3), scale(multiply(u, power(mark, 2)), 3),
                   scale(multiply(add(power(tail, 2), scale(b, 2)), mark), 3))

    def gap(mark):
        return add(energy(mark), scale(power(add(mark, u, tail), 3), F(-4, 9)),
                   scale(multiply(z, power(p, 2)), -3))

    shift_linear = add(scale(add(scale(power(p, 2), 2),
                       scale(multiply(p, add(z, u)), 2), scale(power(z, 2), 5),
                       scale(power(u, 2), -4), scale(multiply(u, z), -8)), F(1, 3)),
                       scale(b, 6))
    shift = add(multiply(shift_linear, delta),
                scale(multiply(add(p, scale(u, 5), scale(z, -4)), power(delta, 2)), F(1, 3)),
                scale(power(delta, 3), F(5, 9)))
    check("shift from matching boundary", difference(
          difference(gap(add(p, delta)), gap(p)), shift))
    check("optimized split excess over missing pair", difference(
          add(scale(multiply(z, power(p, 2)), 3),
              scale(multiply(s, z, add(scale(p, 2), scale(s, -1))), -3)),
          scale(multiply(z, power(difference(s, p), 2)), 3)))
    # The maximum 3 p^2(1-2p) equals 1/9 at p=1/3.
    check("maximum possible requested gain", difference(add(constant(F(1, 9)),
          scale(multiply(power(p, 2), add(constant(1), scale(p, -2))), -3)),
          multiply(power(add(p, constant(F(-1, 3))), 2), add(scale(p, 6), constant(1)))))
    check("small moment threshold", difference(add(scale(power(p, 2), 63),
          scale(p, -54), constant(7)), scale(add(scale(power(p, 2), F(7, 4)),
          scale(p, F(-3, 2)), constant(F(7, 36))), 36)))

    # Direct actual tournament arithmetic, with no degree-box relaxation.
    weights = [F(1), F(3, 5), F(1), F(1)]  # M,c,P,I
    arcs = [(0, 1), (0, 2), (3, 0), (2, 1), (2, 3), (1, 3)]
    score = [sum(weights[j] for i, j in arcs if i == v) for v in range(4)]
    total = sum(w**3 for w in weights) + 3 * sum(w * d**2 for w, d in zip(weights, score))
    endpoint_gap = total - F(4, 9) * sum(weights)**3 - 3 * weights[1]
    assert endpoint_gap == F(21, 25)
    assert (2 + 2 * (F(3, 5) + 1) + 5 * F(3, 5)**2 - 4 - 8 * F(3, 5)) / 3 == F(-3, 5)
    assert (1 + 5 - 4 * F(3, 5)) / 3 == F(6, 5)
    assert 13**2 * 5 > 27**2  # Phi(3/5)>5/9, with positive sides.

    result = {
        "status": "PASS",
        "scope": "Partial analytic result and exact identity review; the unrestricted two-mark inequality remains open",
        "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "arithmetic_helper_sha256": hashlib.sha256(HELPER.read_bytes()).hexdigest(),
        "polynomial_identity_count": len(identities),
        "polynomial_identities": identities,
        "actual_tournament_fixture_count": 1,
        "fixture_boundary_gap": str(endpoint_gap),
        "fixture_boundary_derivative": "-3/5",
        "fixture_is_counterexample": False,
        "process_cpu_seconds": time.process_time() - started,
        "max_rss_bytes": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    run()
