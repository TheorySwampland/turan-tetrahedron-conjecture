#!/usr/bin/env python3
"""One exact quartic expansion on the two dominant-I cones; no numerical search."""

from collections import defaultdict
from hashlib import sha256
import json
from pathlib import Path
import resource
import sys


class Polynomial:
    def __init__(self, terms):
        if isinstance(terms, int):
            terms = {(0, 0, 0, 0): terms}
        self.terms = {e: c for e, c in terms.items() if c}

    def __add__(self, other):
        if isinstance(other, int):
            other = Polynomial(other)
        result = defaultdict(int, self.terms)
        for exponent, coefficient in other.terms.items():
            result[exponent] += coefficient
        return Polynomial(result)

    __radd__ = __add__

    def __neg__(self):
        return Polynomial({e: -c for e, c in self.terms.items()})

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return -self + other

    def __mul__(self, other):
        if isinstance(other, int):
            other = Polynomial(other)
        result = defaultdict(int)
        for e, c in self.terms.items():
            for f, d in other.terms.items():
                result[tuple(x + y for x, y in zip(e, f))] += c * d
        return Polynomial(result)

    __rmul__ = __mul__

    def __pow__(self, exponent):
        result = Polynomial(1)
        for _ in range(exponent):
            result *= self
        return result


def numerator(s, z, u, p):
    tail = u + p
    total = s + z + tail
    fixed = s**3 + z**3 + u**3 + p**3 + 3 * s * (z + p)**2 + 3 * z * u**2
    score_sum = u * s + p * z + u * p
    return (45 * tail * (fixed - 3 * z * p**2) + 135 * score_sum**2
            - 20 * tail * total**3 - u * tail * (5 * u - 9 * s)**2)


def main():
    a, b, t, q = [Polynomial({tuple(int(i == j) for i in range(4)): 1}) for j in range(4)]
    substitutions = {
        "r_le_p_over_2": {
            "variables": ["r", "b", "t", "q"],
            "substitution": {"s": "3r+2b", "p": "2r+2b", "u": "4r+4b+t", "z": "r+b+q"},
            "polynomial": numerator(3*a+2*b, a+b+q, 4*a+4*b+t, 2*a+2*b),
        },
        "r_ge_p_over_2": {
            "variables": ["a", "v", "t", "q"],
            "substitution": {"s": "3a+v", "p": "2a", "u": "4a+2v+t", "z": "a+q"},
            "polynomial": numerator(3*a+b, a+q, 4*a+2*b+t, 2*a),
        },
    }
    cases = {}
    for name, item in substitutions.items():
        polynomial = item.pop("polynomial")
        entries = [{"exponent": list(e), "coefficient": c} for e, c in sorted(polynomial.terms.items(), reverse=True)]
        negatives = [entry for entry in entries if entry["coefficient"] < 0]
        cases[name] = dict(item, coefficient=entries, negative_coefficient=negatives,
                           nonzero_coefficient_count=len(entries), all_coefficients_nonnegative=not negatives)
    usage = resource.getrusage(resource.RUSAGE_SELF)
    cpu = usage.ru_utime + usage.ru_stime
    peak_rss = usage.ru_maxrss if sys.platform == "darwin" else 1024 * usage.ru_maxrss
    result = {
        "method": "integer polynomial coefficient expansion on two complete cones",
        "numerator": "45(u+p)(B_star-4N^3/9-3zp^2)-u(u+p)(5u-9s)^2",
        "case": cases,
        "process_cpu_seconds_before_export": cpu,
        "peak_rss_bytes": peak_rss,
        "allocation_cpu_seconds": 0.5,
        "allocation_memory_bytes": 200_000_000,
        "within_allocation": cpu < 0.5 and peak_rss < 200_000_000,
        "source_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
    }
    output = Path(__file__).with_name("alternating-closure-child-expansion-result.json")
    output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"case": {name: {key: value for key, value in item.items() if key != "coefficient"}
                              for name, item in cases.items()},
                      "process_cpu_seconds_before_export": cpu, "peak_rss_bytes": peak_rss,
                      "within_allocation": result["within_allocation"]}, indent=2))


if __name__ == "__main__":
    main()
