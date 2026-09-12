"""Exact scalar relaxation diagnostic for three designated-arc tail types."""
from fractions import Fraction as F
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path
import resource
import sys

dependency=Path(__file__).with_name("quantitative-pair-check.py")
spec=spec_from_file_location("triple_endpoint_poly",dependency)
module=module_from_spec(spec); spec.loader.exec_module(module)
P=module.Poly
a,b,c,d,e,f=(P.var(i) for i in range(6))

def numerator(s,z,u,p):
    t=u+p+z; n=s+t
    return 9*t*(s**3+z**3+u**3+p**3+3*s*(z+p)**2-3*z*p*p)+27*(z*(u+p)+u*(s+p))**2-4*t*n**3

def record(poly):
    return {"coefficient":[{"exponent":list(k),"coefficient":str(v)} for k,v in sorted(poly.c.items())],
            "negative_count":sum(v<0 for v in poly.c.values())}

s,z,u,p,v,X=a,b,c,d,e,f
t=u+p; K=u*(s+p)
identities={
    "first_flow_completion":t*(3*p*(u*s+X)**2+3*u*(u*p+z*v-X)**2)
        -3*u*p*(K+z*v)**2-3*(t*X-u*(p*(u-s)+z*v))**2,
    "second_flow_completion":(t+z)*(3*z*t*(t-v)**2+3*(K+z*v)**2)
        -3*t*(K+z*t)**2-3*z*((t+z)*v-(t*t-K))**2,
}
# The threshold derivative is checked after multiplying its original form by up.
identities["threshold_derivative"]=u*p*(6*(s-u)-3*p)-6*u*z*v+6*(u+p)*(u*p+z*v-F(1,2)*p*p)-p*(6*s*u+6*z*v-3*p*p)
assert all(not value.c for value in identities.values())
cones={
    "s_ge_p":numerator(a+b,d,c,a),
    "u_ge_s_ge_p":numerator(a+b,d,a+b+c,a),
    "p_le_u_le_s":numerator(a+b+c,d,a+b,a),
}
result={"status":"exact identities and coefficient diagnostics; negative signs are not counterexamples",
        "variable_order":["a","b","c","d","e","f"],"identity":list(identities),
        "cone":{k:record(v) for k,v in cones.items()},
        "source_sha256":sha256(Path(__file__).read_bytes()).hexdigest(),"dependency_sha256":sha256(dependency.read_bytes()).hexdigest()}
usage=resource.getrusage(resource.RUSAGE_SELF)
result["process_cpu_seconds_before_export"]=usage.ru_utime+usage.ru_stime
result["peak_rss_bytes"]=usage.ru_maxrss if sys.platform=="darwin" else usage.ru_maxrss*1024
assert result["process_cpu_seconds_before_export"]<5 and result["peak_rss_bytes"]<200_000_000
Path(__file__).with_name("triple-endpoint-expansion-result.json").write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps({"identity":result["identity"],"negative_count":{k:v["negative_count"] for k,v in result["cone"].items()},
                  "process_cpu_seconds_before_export":result["process_cpu_seconds_before_export"],"peak_rss_bytes":result["peak_rss_bytes"]}))
