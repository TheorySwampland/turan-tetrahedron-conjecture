#!/usr/bin/env python3
"""Exact coefficient checks for the analytic dominating-arc theorem."""

from fractions import Fraction as F
import hashlib
import importlib.util
import json
from pathlib import Path
import resource
import sys
import time


def main():
    started = time.process_time()
    resource.setrlimit(resource.RLIMIT_CPU, (5, 5))
    root = Path(__file__).resolve().parent
    dependency = root / "marked-variance.py"
    spec = importlib.util.spec_from_file_location("dominating_arc_polynomial", dependency)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    add, scale = module.add, module.scale
    mul, power = module.multiply, module.power
    var, const, diff = module.variable, module.constant, module.difference
    p, u, z, delta, surplus, cyclic = map(var, range(6))
    s = add(p, delta)
    found = []

    def check(name, left, right):
        remainder = diff(left, right)
        assert not remainder, (name, remainder)
        found.append(name)

    def g(incoming):
        return add(scale(power(p, 2), 2), scale(mul(p, z), 2),
                   scale(power(z, 2), 5), mul(add(p, scale(z, -4)), delta),
                   scale(power(delta, 2), F(5, 3)),
                   mul(incoming, add(scale(p, 2), scale(z, 10), scale(delta, 5))),
                   scale(power(incoming, 2), -4))

    def shift(b):
        def energy(mark):
            return add(power(mark, 3), scale(mul(u, power(mark, 2)), 3),
                       scale(mul(add(power(add(z, p), 2), scale(b, 2)), mark), 3))
        return add(diff(energy(s), energy(p)),
                   scale(diff(power(add(s, u, z, p), 3),
                              power(add(scale(p, 2), u, z), 3)), F(-4, 9)))

    check("domination shift including nonnegative surplus",
          shift(add(mul(u, z), surplus)),
          add(scale(mul(delta, g(u)), F(1, 3)), scale(mul(surplus, delta), 6)))
    check("near-domination shift including cyclic incoming mass",
          shift(add(mul(z, diff(u, cyclic)), surplus)),
          add(scale(mul(delta, diff(g(u), scale(mul(z, cyclic), 18))), F(1, 3)),
              scale(mul(surplus, delta), 6)))
    check("zero incoming endpoint square completion", g(const(0)),
          add(scale(power(p, 2), 2), scale(mul(p, z), 2), mul(p, delta),
              scale(power(diff(z, scale(delta, F(2, 5))), 2), 5),
              scale(power(delta, 2), F(13, 15))))
    check("incoming mass equals marked weight endpoint", g(s),
          add(scale(mul(p, z), 12), scale(power(z, 2), 5),
              scale(mul(z, delta), 6), scale(power(delta, 2), F(8, 3))))
    check("AM-GM variance comparison", diff(power(add(delta, z), 2),
          scale(mul(delta, z), 4)), power(diff(delta, z), 2))
    t = add(s, z)
    check("strict harmonic comparison after clearing denominator",
          diff(scale(mul(s, t), 2), mul(s, add(s, t))), mul(s, z))

    # One fixed realizable obstruction to unconditional shift monotonicity.
    weights = [F(1), F(1, 10), F(1), F(2)]  # M, c, P, I
    arcs = [(0, 1), (0, 2), (2, 1), (2, 3), (3, 0), (3, 1)]
    scores = [sum((weights[b] for a, b in arcs if a == i), F(0)) for i in range(4)]
    energy = sum((w**3 + 3*w*d*d for w, d in zip(weights, scores)), F(0))
    mass = sum(weights)
    endpoint_gap = energy - F(4, 9)*mass**3 - 3*weights[1]
    assert endpoint_gap == F(5741, 1800)
    coefficients = {"delta": F(-31, 12), "delta_squared": F(53, 15),
                    "delta_cubed": F(5, 9)}
    for increment in (F(1, 100), F(1, 10), F(1, 2)):
        w = weights.copy()
        w[0] += increment
        d = [sum((w[b] for a, b in arcs if a == i), F(0)) for i in range(4)]
        changed = sum((wi**3 + 3*wi*di*di for wi, di in zip(w, d)), F(0))
        gap = changed - F(4, 9)*sum(w)**3 - 3*w[1]
        expected = coefficients["delta"]*increment + coefficients["delta_squared"]*increment**2 + coefficients["delta_cubed"]*increment**3
        assert gap-endpoint_gap == expected
    assert coefficients["delta"] < 0
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    if sys.platform != "darwin":
        rss *= 1024
    assert rss < 200_000_000, rss
    cpu = time.process_time()
    assert cpu < 5, cpu
    digest = lambda path: hashlib.sha256(path.read_bytes()).hexdigest()
    result = {"status": "passed", "method": "exact polynomial coefficients and one fixed rational tournament; no search",
              "identity": found, "identity_count": len(found),
              "fixed_tournament": {"weights": list(map(str, weights)), "arcs": arcs,
                  "scores": list(map(str, scores)), "endpoint_H": str(endpoint_gap),
                  "shift_coefficient": {k: str(v) for k, v in coefficients.items()},
                  "positive_increment_checks": 3},
              "process_cpu_seconds_before_export": cpu,
              "check_cpu_seconds_before_export": cpu-started, "peak_rss_bytes": rss,
              "cpu_limit_seconds": 5, "rss_limit_bytes": 200_000_000,
              "source_sha256": digest(Path(__file__)),
              "dependency_sha256": {dependency.name: digest(dependency)}}
    (root / "dominating-arc-result.json").write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
