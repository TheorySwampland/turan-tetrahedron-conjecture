#!/usr/bin/env python3
"""Exact coefficient certificate for the small-u feasible atom-flow cone."""

from hashlib import sha256
import json
from pathlib import Path
import resource
import runpy
from time import process_time


def main():
    start = process_time()
    dependency = Path(__file__).with_name("alternating-group-hard-check.py")
    Polynomial = runpy.run_path(str(dependency))["Polynomial"]
    r, v, q, e = [
        Polynomial({tuple(int(i == j) for i in range(5)): 1})
        for j in range(4)
    ]
    z = r + v + q
    p = 2 * z + e
    s, u = p + r, p - v
    t, N = u + p, s + z + u + p
    fixed = s**3 + z**3 + u**3 + p**3 + 3 * s * (z + p)**2 + 3 * z * u**2
    common = u * s + p * z + u * p
    numerator = 9 * t * (fixed - 3 * z * p**2) + 27 * common**2 - 4 * t * N**3
    supplied = (
        (r - v)**2 * (5 * t * r + 9 * p**2 - p * v + 5 * v**2)
        + 27 * v**3 * r
        + z * (-12 * t * r**2 + 6 * (3 * p**2 + 2 * p * v - 4 * v**2) * r
               - 18 * p**2 * v + 12 * p * v**2 - 15 * v**3)
        + z**2 * (15 * t * r + 9 * p**2 + 33 * p * v - 12 * v**2)
        + 5 * t * z**3
    )
    assert not (numerator - supplied).terms
    terms = [{"exponent_r_v_q_e": list(exp[:4]), "coefficient": coefficient}
             for exp, coefficient in sorted(numerator.terms.items(), reverse=True)]
    negatives = [term for term in terms if term["coefficient"] < 0]
    usage = resource.getrusage(resource.RUSAGE_SELF)
    result = {
        "method": "exact integer polynomial expansion; no search or grid",
        "substitution": {"z": "r+v+q", "p": "2z+e", "s": "p+r", "u": "p-v"},
        "domain": "r,v,q,e >= 0; positive u,p and t=u+p",
        "identity_checked": "direct definition of 9t(B_*-4N^3/9-3zp^2) equals supplied z expansion",
        "term_count": len(terms),
        "negative_term_count": len(negatives),
        "coefficient_certificate": terms,
        "negative_term": negatives,
        "algebra_cpu_seconds": process_time() - start,
        "total_process_cpu_seconds": usage.ru_utime + usage.ru_stime,
        "peak_rss_bytes_macos": usage.ru_maxrss,
        "cpu_budget_seconds": 0.25,
        "memory_budget_bytes": 200_000_000,
        "checker_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "polynomial_dependency_sha256": sha256(dependency.read_bytes()).hexdigest(),
    }
    output = Path(__file__).with_name("alternating-closure-small-result.json")
    output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
