"""Exact boundary-cone diagnostics, retaining every tested expansion."""
from fractions import Fraction as F
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path
import resource
import sys

dependency=Path(__file__).with_name("quantitative-pair-check.py")
spec=spec_from_file_location("sink_boundary_poly",dependency)
module=module_from_spec(spec); spec.loader.exec_module(module)
P=module.Poly
a,b,c,d,e,f=(P.var(i) for i in range(6))
def remainder(s,z,u,p):
    n=s+z+u+p
    fixed=s**3+z**3+u**3+p**3+3*s*(z+p)**2+3*z*(u+p)**2
    atom=9*(u+p)*(fixed-3*z*p**2)+27*u*u*(s+p)**2-4*(u+p)*n**3
    return 5*atom-u*(u+p)*(5*u-9*s)**2-25*p**3*(u+p)
def record(poly):
    return {"negative_count":sum(v<0 for v in poly.c.values()),
            "coefficient":[{"exponent":list(k),"coefficient":str(v)} for k,v in sorted(poly.c.items())]}
result={"status":"exact coefficient diagnostics, no sign conclusion from negative coefficients",
        "variable_order":["a","b","c","d","e","f"],
        "cone":{
            "u_ge_2s_minus_p":{"substitution":{"s":"a+b","p":"a","u":"a+2b+c","z":"a+d"},**record(remainder(a+b,a+d,a+2*b+c,a))},
            "u_ge_2s_minus_2p":{"substitution":{"s":"a+b","p":"a","u":"2b+c","z":"a+d"},**record(remainder(a+b,a+d,2*b+c,a))}},
        "source_sha256":sha256(Path(__file__).read_bytes()).hexdigest(),"dependency_sha256":sha256(dependency.read_bytes()).hexdigest(),
        "previous_process_cpu_seconds_before_export":[.025336,.022966]}
usage=resource.getrusage(resource.RUSAGE_SELF)
result["process_cpu_seconds_before_export"]=usage.ru_utime+usage.ru_stime
result["peak_rss_bytes"]=usage.ru_maxrss if sys.platform=="darwin" else usage.ru_maxrss*1024
assert result["process_cpu_seconds_before_export"]+.048302<5 and result["peak_rss_bytes"]<200_000_000
Path(__file__).with_name("sink-closure-boundary-result.json").write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps({"negative_count":{k:v["negative_count"] for k,v in result["cone"].items()},
                  "process_cpu_seconds_before_export":result["process_cpu_seconds_before_export"],"peak_rss_bytes":result["peak_rss_bytes"]}))
