#!/usr/bin/env python3
"""Exact certificates for the dominant-I bound and the small-u atom inequality."""

from fractions import Fraction
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path
import resource
import sys


dependency = Path(__file__).with_name("alternating-closure-child-expansion.py")
spec = spec_from_file_location("closure_polynomial", dependency)
module = module_from_spec(spec)
spec.loader.exec_module(module)
P, numerator = module.Polynomial, module.numerator
a, b, t, q = [P({tuple(int(i == j) for i in range(4)): 1}) for j in range(4)]


def coefficient_record(polynomial, divisor):
    return [{"exponent": list(e), "coefficient": str(Fraction(c, divisor))}
            for e, c in sorted(polynomial.terms.items(), reverse=True)]


def determinant3(matrix):
    a, b, c = matrix[0]
    d, e, f = matrix[1]
    g, h, i = matrix[2]
    return a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)


first_scaled = numerator(18*a+12*b, 5*a+5*b+6*q, 24*a+24*b+6*t, 12*a+12*b)
first_certificate_times2 = (
    a*q*(2400*b**2+700*t**2-480*b*q-865*t*q+300*q**2)
    +b*q*(1800*b**2+1260*b*t+940*t**2-690*b*q-1015*t*q+300*q**2)
    +10*t*q*(15*t**2-12*t*q+5*q**2))
first_remainder = 2*first_scaled-1296*first_certificate_times2
assert all(c >= 0 for c in first_remainder.terms.values())
matrices = [[[4800,0,-480],[0,1400,-865],[-480,-865,600]],
            [[3600,1260,-690],[1260,1880,-1015],[-690,-1015,600]]]
minors = [[m[0][0],m[0][0]*m[1][1]-m[0][1]*m[1][0],determinant3(m)] for m in matrices]
assert all(value > 0 for row in minors for value in row)

second_scaled = numerator(18*a+6*b, 5*a+6*q, 24*a+12*b+6*t, 12*a)
c1_times480 = (
    (120*q-250*b-173*t)**2*(5*q+7*b)
    +616580*b**3+570980*b**2*t+164417*b*t**2+15600*t**3
    +q*(35500*b**2+244540*b*t+18355*t**2))
c0_times5 = ((5*q-6*b-6*t)**2*(5*q+3*b)+557*b**3+354*b**2*t
             +42*b*t**2+q*(720*b*t+195*t**2))
second_remainder = 10*second_scaled-27*a*c1_times480-2592*(2*b+t)*c0_times5
assert all(c >= 0 and e[0] >= 2 for e, c in second_remainder.terms.items())

# Independent polynomial expansion of the relaxed atom gap in u=a, p=a+b, s=a+b+t, z=q.
s, u, p, z = a+b+t, a, a+b, q
tail, total = u+p, s+z+u+p
fixed = s**3+z**3+u**3+p**3+3*s*(z+p)**2+3*z*u**2
atom_gap = 9*tail*(fixed-3*z*p**2)+27*(u*s+p*z+u*p)**2-4*tail*total**3
C = (10*t+17*b)*((t-b)**2+3*q**2)-24*(t-b)**2*q+10*q**3
E = (t*(5*t**2-12*t*q+15*q**2)+b*(13*b**2-21*b*q+30*q**2)
     +5*q**3+6*b**2*t+3*b*t**2+6*b*t*q)
assert not (atom_gap-9*a**2*(t+q-b)**2-a*C-b*E).terms

# Clear denominators in the I-group stability square completion.
u, s, Q = a, b, t
square_completion = (25*(3*Q-u**2)**2-540*u*s*Q+180*s*u**3+324*s**2*u**2
                     -(15*Q-5*u**2-18*s*u)**2)
assert not square_completion.terms

usage = resource.getrusage(resource.RUSAGE_SELF)
cpu = usage.ru_utime+usage.ru_stime
rss = usage.ru_maxrss if sys.platform == "darwin" else 1024*usage.ru_maxrss
result = {
    "method": "exact integer polynomial identities and positive coefficient remainders; no grid",
    "first_cone": {
        "variables": ["r","b","t","q"],
        "substitution": {"s":"3r+2b","p":"2r+2b","u":"4r+4b+t","z":"5(r+b)/6+q"},
        "gram_matrix_times4": matrices,
        "leading_principal_minors": minors,
        "remainder_coefficient": coefficient_record(first_remainder,2592),
        "all_remainder_coefficients_nonnegative": True,
    },
    "second_cone": {
        "variables": ["a","v","t","q"],
        "substitution": {"s":"3a+v","p":"2a","u":"4a+2v+t","z":"5a/6+q"},
        "positive_square_cubic_C1_times480": "(120q-250v-173t)^2(5q+7v)+616580v^3+570980v^2t+164417vt^2+15600t^3+q(35500v^2+244540vt+18355t^2)",
        "positive_square_cubic_C0_times5": "(5q-6v-6t)^2(5q+3v)+557v^3+354v^2t+42vt^2+q(720vt+195t^2)",
        "remainder_coefficient": coefficient_record(second_remainder,12960),
        "all_remainder_coefficients_nonnegative": True,
    },
    "additional_zero_polynomial_identity": ["small_u_atom_gap","I_stability_square_completion"],
    "process_cpu_seconds_before_export": cpu,
    "peak_rss_bytes": rss,
    "prior_process_cpu_seconds": [0.020508,0.026441],
    "cumulative_process_cpu_seconds_before_export": 0.046949+cpu,
    "within_cumulative_allocation": 0.046949+cpu < 1.5 and rss < 200_000_000,
    "source_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
    "polynomial_dependency_sha256": sha256(dependency.read_bytes()).hexdigest(),
}
Path(__file__).with_name("alternating-closure-child-certificate-result.json").write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps({"first_remainder_count":len(first_remainder.terms),"second_remainder_count":len(second_remainder.terms),
                  "leading_principal_minors":minors,"additional_zero_polynomial_identity":result["additional_zero_polynomial_identity"],
                  "process_cpu_seconds_before_export":cpu,"cumulative_process_cpu_seconds_before_export":0.046949+cpu,
                  "peak_rss_bytes":rss,"within_cumulative_allocation":result["within_cumulative_allocation"]},indent=2))
