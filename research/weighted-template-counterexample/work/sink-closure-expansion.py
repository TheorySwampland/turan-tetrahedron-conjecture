"""Retained exact cone expansions; coefficient signs alone are diagnostic."""
from fractions import Fraction as F
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path
import resource
import sys

dependency = Path(__file__).with_name("quantitative-pair-check.py")
spec = spec_from_file_location("sink_poly_dependency", dependency)
module = module_from_spec(spec)
spec.loader.exec_module(module)
P = module.Poly
a, b, c, d, e, f = (P.var(i) for i in range(6))


def atom(s, z, u, p):
    n = s+z+u+p
    fixed = s**3+z**3+u**3+p**3+3*s*(z+p)**2+3*z*(u+p)**2
    return 9*(u+p)*(fixed-3*z*p**2)+27*u*u*(s+p)**2-4*(u+p)*n**3


def internal(s, z, u, p):
    return 5*atom(s,z,u,p)-u*(u+p)*(5*u-9*s)**2-25*p**3*(u+p)


def record(poly):
    return {
        "all_coefficients_nonnegative": all(x >= 0 for x in poly.c.values()),
        "coefficient": [{"exponent": list(k), "value": str(v)} for k,v in sorted(poly.c.items())],
        "negative_count": sum(x < 0 for x in poly.c.values()),
    }


tests = {
    "atom_u_ge_s": (atom(a+b,d,a+b+c,a), {"s":"a+b","p":"a","u":"a+b+c","z":"d"}),
    "atom_u_le_s": (atom(a+b+c,d,a+b,a), {"s":"a+b+c","p":"a","u":"a+b","z":"d"}),
    "atom_s_ge_p_z_ge_s_plus_u": (atom(a+b,2*a+2*b+c+d,a+b+c,a), {"s":"a+b","p":"a","u":"a+b+c","z":"s+u+d"}),
    "internal_u_ge_2s_z_ge_p": (internal(a+b,a+d,2*a+2*b+c,a), {"s":"a+b","p":"a","u":"2s+c","z":"p+d"}),
}
result = {"status":"exact coefficient diagnostic; negative coefficients do not disprove an inequality",
          "variable_order":["a","b","c","d","e","f"],
          "expansion":{k:{"substitution":sub,**record(poly)} for k,(poly,sub) in tests.items()},
          "source_sha256":sha256(Path(__file__).read_bytes()).hexdigest(),
          "dependency_sha256":sha256(dependency.read_bytes()).hexdigest()}
usage = resource.getrusage(resource.RUSAGE_SELF)
result["process_cpu_seconds_before_export"] = usage.ru_utime+usage.ru_stime
result["peak_rss_bytes"] = usage.ru_maxrss if sys.platform=="darwin" else usage.ru_maxrss*1024
assert result["process_cpu_seconds_before_export"] < 5 and result["peak_rss_bytes"] < 200_000_000
Path(__file__).with_name("sink-closure-expansion-result.json").write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps({"negative_count":{k:v["negative_count"] for k,v in result["expansion"].items()},
                  "process_cpu_seconds_before_export":result["process_cpu_seconds_before_export"],
                  "peak_rss_bytes":result["peak_rss_bytes"]}))
