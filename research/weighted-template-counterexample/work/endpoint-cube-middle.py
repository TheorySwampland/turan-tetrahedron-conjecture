"""Exact full-box Bernstein diagnostic for the middle endpoint cube; no scan."""
from fractions import Fraction as F
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from itertools import product
from math import comb
import json
from pathlib import Path
import resource
import sys

dependency = Path(__file__).with_name("quantitative-pair-check.py")
spec = spec_from_file_location("endpoint_cube_middle_poly", dependency)
module = module_from_spec(spec); spec.loader.exec_module(module)
P = module.Poly
a, b, c = (P.var(i) for i in range(3))
s, p, u, z = 1, 1-F(13,25)*a, 1+b, F(1,2)*c
D = u+p+z
n = s+D
poly = (9*D*(s**3+z**3+u**3+p**3+3*s*(z+p)**2-3*z*p*p)
        +27*(z*(u+p)+u*(s+p))**2-4*D*n**3)
degree = tuple(max(k[i] for k in poly.c) for i in range(3))
bernstein = {}
for k in product(*(range(d+1) for d in degree)):
    value = F(0)
    for ell, coefficient in poly.c.items():
        if all(ell[i] <= k[i] for i in range(3)):
            weight = coefficient
            for i in range(3):
                weight *= F(comb(k[i], ell[i]), comb(degree[i], ell[i]))
            value += weight
    bernstein[k] = value
result = {
    "status": "PASS full-box coefficient certificate" if min(bernstein.values()) >= 0 else "INCOMPLETE full-box Bernstein diagnostic; negative coefficient is not a counterexample",
    "scope": "s=1,p=1-13a/25,u=1+b,z=c/2 with a,b,c in [0,1]",
    "polynomial": "9(u+p+z)[Bstarstar-4N^3/9-3zp^2]",
    "tensor_degree": degree,
    "power_coefficient": [{"exponent": k[:3], "coefficient": str(v)} for k,v in sorted(poly.c.items())],
    "bernstein_coefficient": [{"index": k, "coefficient": str(v)} for k,v in sorted(bernstein.items())],
    "negative_count": sum(v < 0 for v in bernstein.values()),
    "zero_count": sum(v == 0 for v in bernstein.values()),
    "minimum_coefficient": str(min(bernstein.values())),
    "source_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
    "dependency_sha256": sha256(dependency.read_bytes()).hexdigest(),
    "mathematical_invocation": 1,
    "failed_mathematical_invocations": 0,
    "prior_mathematical_cpu_seconds_before_export": 0,
}
usage = resource.getrusage(resource.RUSAGE_SELF)
result["process_cpu_seconds_before_export"] = usage.ru_utime+usage.ru_stime
result["peak_rss_bytes"] = usage.ru_maxrss if sys.platform == "darwin" else usage.ru_maxrss*1024
assert result["process_cpu_seconds_before_export"] < 5
assert result["peak_rss_bytes"] < 200_000_000
Path(__file__).with_name("endpoint-cube-middle-result.json").write_text(json.dumps(result, indent=2)+"\n")
print(json.dumps({key: result[key] for key in ("status", "tensor_degree", "negative_count", "zero_count", "minimum_coefficient", "process_cpu_seconds_before_export", "peak_rss_bytes")}))
