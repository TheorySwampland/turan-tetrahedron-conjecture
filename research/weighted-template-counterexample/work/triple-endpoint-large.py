"""Exact upper-flow face certificate and retained infeasible minimizer."""
from fractions import Fraction as F
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path
import resource
import sys

dependency=Path(__file__).with_name("quantitative-pair-check.py")
spec=spec_from_file_location("triple_large_poly",dependency)
module=module_from_spec(spec); spec.loader.exec_module(module)
P=module.Poly
a,b,c,d,e,f=(P.var(i) for i in range(6))
s,p=a+b,a
u=2*a+2*b+c
z=u+d
n=s+u+z+p
fixed=s**3+z**3+u**3+p**3+3*s*(z+p)**2+3*u*(s+p)**2
poly=45*(z+p)*(fixed-3*z*p*p)+135*z*z*(u+p)**2-20*(z+p)*n**3-u*(z+p)*(5*u-9*s)**2
coeff=[{"exponent":list(k),"coefficient":str(v)} for k,v in sorted(poly.c.items())]

s,z,u,p=F(2,5),F(1,20),F(23,100),F(8,25)
t=u+p; n=s+z+t
lam=(z*t+u*(s+p))/(t+z)
X=u*(lam-s); v=t-lam
unconstrained=s**3+z**3+u**3+p**3+3*s*(z+p)**2+3*(z*t+u*(s+p))**2/(t+z)
gap=unconstrained-F(4,9)*n**3-3*z*p*p
assert (gap,X,v)==(-F(4751,180000000),-F(10787,600000),F(1369,6000))
v0=p*p/(p+z)
face=s**3+z**3+u**3+p**3+3*s*(z+p)**2+3*u*s*s+3*(p+z)*(u+z*p/(p+z))**2
result={"status":"exact cone coefficient test and fixed infeasible-summary illustration; no search",
        "variable_order":["a","b","c","d","e","f"],
        "upper_flow_cone":{"substitution":{"s":"a+b","p":"a","u":"2a+2b+c","z":"u+d"},
                           "coefficient":coeff,"negative_count":sum(v<0 for v in poly.c.values())},
        "unconstrained_obstruction":{"s":str(s),"z":str(z),"u":str(u),"p":str(p),"lambda":str(lam),"X":str(X),"v":str(v),"target_gap":str(gap),
                                     "X_zero_face_v":str(v0),"X_zero_face_target_gap":str(face-F(4,9)*n**3-3*z*p*p),"status":"negative X; not an actual template or feasible rectangle point"},
        "source_sha256":sha256(Path(__file__).read_bytes()).hexdigest(),"dependency_sha256":sha256(dependency.read_bytes()).hexdigest(),
        "previous_process_cpu_seconds_before_export":[.023488]}
usage=resource.getrusage(resource.RUSAGE_SELF)
result["process_cpu_seconds_before_export"]=usage.ru_utime+usage.ru_stime
result["peak_rss_bytes"]=usage.ru_maxrss if sys.platform=="darwin" else usage.ru_maxrss*1024
assert result["process_cpu_seconds_before_export"]+.023488<5 and result["peak_rss_bytes"]<200_000_000
Path(__file__).with_name("triple-endpoint-large-result.json").write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps({"coefficient_count":len(poly.c),"negative_count":result["upper_flow_cone"]["negative_count"],
                  "obstruction":result["unconstrained_obstruction"],"process_cpu_seconds_before_export":result["process_cpu_seconds_before_export"],"peak_rss_bytes":result["peak_rss_bytes"]}))
