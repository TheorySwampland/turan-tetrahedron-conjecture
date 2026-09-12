"""Exact positive-form certificate and retained broader-cone diagnostic."""
from fractions import Fraction as F
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path
import resource
import sys

dependency = Path(__file__).with_name("quantitative-pair-check.py")
spec = spec_from_file_location("sink_poly_refinement", dependency)
module = module_from_spec(spec)
spec.loader.exec_module(module)
P = module.Poly
a,b,c,d,e,f = (P.var(i) for i in range(6))

def remainder(s,z,u,p):
    n=s+z+u+p
    fixed=s**3+z**3+u**3+p**3+3*s*(z+p)**2+3*z*(u+p)**2
    atom=9*(u+p)*(fixed-3*z*p**2)+27*u*u*(s+p)**2-4*(u+p)*n**3
    return 5*atom-u*(u+p)*(5*u-9*s)**2-25*p**3*(u+p)

def record(poly):
    return [{"exponent":list(k),"coefficient":str(v)} for k,v in sorted(poly.c.items())]

certificate=(75*a*d*(d-F(3,5)*a-F(13,10)*b-F(7,5)*c)**2
             +25*c*d*(d-F(33,10)*b-F(6,5)*c)**2
             +50*b*(d-F(6,5)*b)**2*(d+F(3,5)*b))
positive=remainder(a+b,a+d,2*a+2*b+c,a)-certificate
assert all(v>0 for v in positive.c.values())
broader=remainder(a+b,a+d,a+b+c,a)
result={"status":"one complete positive-form cone certificate and one retained diagnostic",
        "variable_order":["a","b","c","d","e","f"],
        "certified_cone":{"substitution":{"s":"a+b","p":"a","u":"2a+2b+c","z":"a+d"},
                          "squared_form":"75ad(d−3a/5−13b/10−7c/5)^2+25cd(d−33b/10−6c/5)^2+50b(d−6b/5)^2(d+3b/5)",
                          "positive_remainder":record(positive)},
        "broader_diagnostic":{"substitution":{"s":"a+b","p":"a","u":"a+b+c","z":"a+d"},
                              "coefficient":record(broader),"negative_count":sum(v<0 for v in broader.c.values())},
        "source_sha256":sha256(Path(__file__).read_bytes()).hexdigest(),
        "dependency_sha256":sha256(dependency.read_bytes()).hexdigest(),
        "previous_process_cpu_seconds_before_export":[0.025336]}
usage=resource.getrusage(resource.RUSAGE_SELF)
result["process_cpu_seconds_before_export"]=usage.ru_utime+usage.ru_stime
result["peak_rss_bytes"]=usage.ru_maxrss if sys.platform=="darwin" else usage.ru_maxrss*1024
assert result["process_cpu_seconds_before_export"]+.025336<5 and result["peak_rss_bytes"]<200_000_000
Path(__file__).with_name("sink-closure-refinement-result.json").write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps({"positive_remainder_count":len(positive.c),"broader_negative_count":result["broader_diagnostic"]["negative_count"],
                  "process_cpu_seconds_before_export":result["process_cpu_seconds_before_export"],"peak_rss_bytes":result["peak_rss_bytes"]}))
