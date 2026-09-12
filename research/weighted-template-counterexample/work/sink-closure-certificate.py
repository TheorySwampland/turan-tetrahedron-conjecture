"""Exact sink atom identity and extended incoming-cone certificate."""
from fractions import Fraction as F
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path
import resource
import sys

dependency=Path(__file__).with_name("quantitative-pair-check.py")
spec=spec_from_file_location("sink_certificate_poly",dependency)
module=module_from_spec(spec); spec.loader.exec_module(module)
P=module.Poly
a,b,c,d,e,f=(P.var(i) for i in range(6))
def atom(s,z,u,p):
    n=s+z+u+p
    fixed=s**3+z**3+u**3+p**3+3*s*(z+p)**2+3*z*(u+p)**2
    return 9*(u+p)*(fixed-3*z*p**2)+27*u*u*(s+p)**2-4*(u+p)*n**3
def remainder(s,z,u,p):
    return 5*atom(s,z,u,p)-u*(u+p)*(5*u-9*s)**2-25*p**3*(u+p)
def cycle(s,u,z):
    return 9*(s**3+u**3+z**3+3*s*z*z+3*z*u*u+3*u*s*s)-4*(s+u+z)**3
def record(poly):
    return [{"exponent":list(k),"coefficient":str(v)} for k,v in sorted(poly.c.items())]

k=F(9,10)*a+F(21,40)*b+F(33,20)*c
q=(F(459,10)*a*a+F(519,160)*b*b+F(1551,40)*c*c
   +F(1071,20)*a*b+F(693,10)*a*c+F(1947,40)*b*c)
cc=c**3+15*b*c*c+48*b*b*c+14*b**3+a*(9*c*c+36*b*c+36*b*b)
atom_certificate=(b+c)*cycle(b,b+c,d)+a*(F(15,2)*b*(d-2*b)**2+10*d*(d-k)**2+d*q+cc)
assert not (atom(a+b,d,a+b+c,a)-atom_certificate).c

cone_certificate=(50*a*d*(d-F(3,10)*b-F(9,10)*c)**2
                  +25*c*d*(d-F(33,10)*b-F(6,5)*c)**2
                  +50*b*(d-F(6,5)*b)**2*(d+F(3,5)*b))
positive=remainder(a+b,a+d,a+2*b+c,a)-cone_certificate
assert all(v>0 for v in positive.c.values())
diagnostics={
    "u_ge_s_large_z":atom(a+b,a+2*b+2*c+d,a+b+c,a)-5*a**3*(2*a+b+c),
    "u_le_s_large_z":atom(a+b+c,a+2*b+d,a+b,a)-5*a**3*(2*a+b),
}
result={"status":"complete atom identity and extended incoming-cone certificate; extra cone diagnostics retained",
        "variable_order":["a","b","c","d","e","f"],
        "identity":["atom_nonnegative_u_ge_s_ge_p"],
        "atom_certificate":{"k":record(k),"q":record(q),"c":record(cc)},
        "incoming_cone":{"substitution":{"s":"a+b","p":"a","u":"a+2b+c","z":"a+d"},
                         "squared_form":"50ad(d−3b/10−9c/10)^2+25cd(d−33b/10−6c/5)^2+50b(d−6b/5)^2(d+3b/5)",
                         "positive_remainder":record(positive)},
        "diagnostic":{name:{"coefficient":record(poly),"negative_count":sum(v<0 for v in poly.c.values())} for name,poly in diagnostics.items()},
        "source_sha256":sha256(Path(__file__).read_bytes()).hexdigest(),"dependency_sha256":sha256(dependency.read_bytes()).hexdigest(),
        "previous_process_cpu_seconds_before_export":[.025336,.022966,.023986]}
usage=resource.getrusage(resource.RUSAGE_SELF)
result["process_cpu_seconds_before_export"]=usage.ru_utime+usage.ru_stime
result["peak_rss_bytes"]=usage.ru_maxrss if sys.platform=="darwin" else usage.ru_maxrss*1024
assert result["process_cpu_seconds_before_export"]+.072288<5 and result["peak_rss_bytes"]<200_000_000
Path(__file__).with_name("sink-closure-certificate-result.json").write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps({"identity":result["identity"],"positive_remainder_count":len(positive.c),
                  "diagnostic":{name:{"negative_count":sum(v<0 for v in poly.c.values()),"negative_coefficient":record(P({k:v for k,v in poly.c.items() if v<0}))} for name,poly in diagnostics.items()},
                  "process_cpu_seconds_before_export":result["process_cpu_seconds_before_export"],"peak_rss_bytes":result["peak_rss_bytes"]}))
