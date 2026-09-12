"""Exact feasible-stationary-point polynomial diagnostics."""
from fractions import Fraction as F
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path
import resource
import sys

dependency=Path(__file__).with_name("quantitative-pair-check.py")
spec=spec_from_file_location("triple_interior_poly",dependency)
module=module_from_spec(spec); spec.loader.exec_module(module)
P=module.Poly
a,b,c,d,e,f=(P.var(i) for i in range(6))

def gap(p,r,alpha,beta):
    s=p+r; u=s+alpha-beta; lam=s+alpha; h=p-beta; Z=u*alpha+p*beta
    sn=s*h; un=u*h; pn=p*h; ln=lam*h
    n=sn+un+pn+Z
    return 9*(sn**3+un**3+pn**3+Z**3+3*sn*(Z+pn)**2+3*(Z+un+pn)*ln**2)-4*n**3-27*Z*pn*pn

cones={
    "alpha_ge_beta":{"substitution":{"p":"a+b+c","r":"d","alpha":"a+b","beta":"a"},"polynomial":gap(a+b+c,d,a+b,a)},
    "alpha_le_beta":{"substitution":{"p":"a+b+c","r":"d","alpha":"a","beta":"a+b"},"polynomial":gap(a+b+c,d,a,a+b)},
}
result={"status":"exact polynomial coefficient diagnostic for feasible interior stationary points",
        "variable_order":["a","b","c","d","e","f"],
        "cone":{name:{"substitution":row["substitution"],"negative_count":sum(x<0 for x in row["polynomial"].c.values()),
                      "coefficient":[{"exponent":list(k),"coefficient":str(v)} for k,v in sorted(row["polynomial"].c.items())]} for name,row in cones.items()},
        "source_sha256":sha256(Path(__file__).read_bytes()).hexdigest(),"dependency_sha256":sha256(dependency.read_bytes()).hexdigest(),
        "previous_process_cpu_seconds_before_export":[.023488,.023289]}
usage=resource.getrusage(resource.RUSAGE_SELF)
result["process_cpu_seconds_before_export"]=usage.ru_utime+usage.ru_stime
result["peak_rss_bytes"]=usage.ru_maxrss if sys.platform=="darwin" else usage.ru_maxrss*1024
assert result["process_cpu_seconds_before_export"]+.046777<5 and result["peak_rss_bytes"]<200_000_000
Path(__file__).with_name("triple-endpoint-interior-result.json").write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps({"cone":{name:{"coefficient_count":len(row["polynomial"].c),"negative_count":sum(v<0 for v in row["polynomial"].c.values()),
                  "negative_coefficient":[{"exponent":list(k),"coefficient":str(v)} for k,v in sorted(row["polynomial"].c.items()) if v<0]} for name,row in cones.items()},
                  "process_cpu_seconds_before_export":result["process_cpu_seconds_before_export"],"peak_rss_bytes":result["peak_rss_bytes"]}))
