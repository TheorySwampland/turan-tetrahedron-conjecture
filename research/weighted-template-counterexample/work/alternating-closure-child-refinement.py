#!/usr/bin/env python3
"""Exact closure algebra only: square checks and coefficient expansions."""

from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
import resource
import sys

from importlib.util import module_from_spec, spec_from_file_location


source = Path(__file__).with_name("alternating-closure-child-expansion.py")
spec = spec_from_file_location("closure_polynomial", source)
module = module_from_spec(spec)
spec.loader.exec_module(module)
P, numerator = module.Polynomial, module.numerator
a, b, t, q = [P({tuple(int(i == j) for i in range(4)): 1}) for j in range(4)]

first = numerator(3*a+2*b, a+b+q, 4*a+4*b+t, 2*a+2*b)
first_squares = (30*a*q*(9*b**2+11*t**2-3*b*q-14*t*q+5*q**2)
                 +15*b*q*(54*b**2+45*b*t+30*t**2-18*b*q-33*t*q+10*q**2)
                 +5*t*q*(15*t**2-12*t*q+5*q**2))
first_remainder = first - first_squares
assert all(c >= 0 for c in first_remainder.terms.values())

second = numerator(3*a+b, a+q, 4*a+2*b+t, 2*a)
c1_times5 = (6*(5*q-10*b-7*t)**2*(5*q+7*b)+6780*b**3+6675*b**2*t
             +2112*b*t**2+225*t**3+q*(300*b**2+2490*b*t+180*t**2))
c0_times5 = ((5*q-6*b-6*t)**2*(5*q+3*b)+557*b**3+354*b**2*t
             +42*b*t**2+q*(720*b*t+195*t**2))
second_certificate_times5 = (
    5*(2754*a**4+a**3*(7506*b+4095*t+990*q)
       +a**2*(6450*b**2+5934*b*t+1116*t**2+150*b*q+165*t*q+180*q**2))
    +a*c1_times5+(2*b+t)*c0_times5)
assert not (5*second-second_certificate_times5).terms

def atom_numerator(s, z, u, p):
    total, tail = s+z+u+p, u+p
    fixed = s**3+z**3+u**3+p**3+3*s*(z+p)**2+3*z*u**2
    score_sum = u*s+p*z+u*p
    return 9*tail*(fixed-3*z*p**2)+27*score_sum**2-4*tail*total**3

expansions = {
    "five_twelfths_first": (numerator(18*a+12*b, 5*a+5*b+6*q, 24*a+24*b+6*t, 12*a+12*b), 1296),
    "five_twelfths_second": (numerator(18*a+6*b, 5*a+6*q, 24*a+12*b+6*t, 12*a), 1296),
    "atom_u_le_p": (atom_numerator(a+b+t, q, a, a+b), 1),
}
records = {}
for name, (polynomial, divisor) in expansions.items():
    coefficient = [{"exponent": list(e), "coefficient": str(Fraction(c, divisor))}
                   for e, c in sorted(polynomial.terms.items(), reverse=True)]
    records[name] = {"coefficient": coefficient,
                     "negative_count": sum(c < 0 for c in polynomial.terms.values())}
usage = resource.getrusage(resource.RUSAGE_SELF)
cpu = usage.ru_utime + usage.ru_stime
rss = usage.ru_maxrss if sys.platform == "darwin" else 1024*usage.ru_maxrss
result = {
    "half_threshold_certificate_check": {
        "first_nonnegative_remainder_count": len(first_remainder.terms),
        "first_gram_leading_minors": [[18,396,234],[108,4455,5508]],
        "second_exact_zero_residual": True,
    },
    "expansion": records,
    "process_cpu_seconds_before_export": cpu,
    "peak_rss_bytes": rss,
    "prior_process_cpu_seconds": 0.020508,
    "cumulative_process_cpu_seconds_before_export": 0.020508+cpu,
    "within_cumulative_allocation": 0.020508+cpu < 1.5 and rss < 200_000_000,
    "source_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
    "polynomial_dependency_sha256": sha256(source.read_bytes()).hexdigest(),
}
Path(__file__).with_name("alternating-closure-child-refinement-result.json").write_text(json.dumps(result, indent=2)+"\n")
print(json.dumps(result, indent=2))
