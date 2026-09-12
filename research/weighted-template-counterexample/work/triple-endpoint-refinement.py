"""Exact complete stationary-interior and upper-flow face refinements."""
from fractions import Fraction as F
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path
import resource
import sys

dependency=Path(__file__).with_name("quantitative-pair-check.py")
spec=spec_from_file_location("triple_refine_poly",dependency)
module=module_from_spec(spec); spec.loader.exec_module(module)
P=module.Poly
a,b,c,d=(P.var(i) for i in range(4))
def interior(p,r,alpha,beta):
    s=p+r; u=s+alpha-beta; lam=s+alpha; h=p-beta; Z=u*alpha+p*beta
    sn=s*h; un=u*h; pn=p*h; ln=lam*h; n=sn+un+pn+Z
    return 9*(sn**3+un**3+pn**3+Z**3+3*sn*(Z+pn)**2+3*(Z+un+pn)*ln**2)-4*n**3-27*Z*pn*pn
def record(poly):
    return [{"exponent":list(k),"coefficient":str(v)} for k,v in sorted(poly.c.items())]

K=5*b*b-(F(37,2)*a+9*c)*b+30*a*a+30*a*c+9*c*c
K_square=5*(b-F(37,20)*a-F(9,10)*c)**2+F(1031,80)*a*a+F(267,20)*a*c+F(99,20)*c*c
assert not (K-K_square).c
U=b*b+F(5,4)*a*b
hard=interior(2*a+b+c,d,a,a+b)-(c*d-U)**2*((18*a+13*c)*d+K)
easy=interior(2*a+b+c,d,a+c,a+b+c)
assert all(v>0 for v in hard.c.values()) and all(v>0 for v in easy.c.values())

s=a+b; p=a; u=a+b+c; z=u+d; n=s+u+z+p
upper=9*(z+p)*(s**3+u**3+z**3+p**3+3*s*(z+p)**2+3*u*(s+p)**2-3*z*p*p)+27*z*z*(u+p)**2-4*(z+p)*n**3
upper-=6*(a*a-c*c)**2
assert all(v>0 for v in upper.c.values())
result={"status":"PASS exact nonnegative decompositions",
        "variable_order":["a","b","c","d","e","f"],
        "hard_interior":{"substitution":{"p":"2a+b+c","r":"d","alpha":"a","beta":"a+b"},
                         "form":"(cd−b²−5ab/4)^2[(18a+13c)d+K]","K_positive_remainder":["1031a²/80","267ac/20","99c²/20"],
                         "positive_remainder":record(hard)},
        "easy_interior":{"substitution":{"p":"2a+b+c","r":"d","alpha":"a+c","beta":"a+b+c"},"positive_coefficient":record(easy)},
        "upper_face":{"substitution":{"p":"a","s":"a+b","u":"a+b+c","z":"u+d"},
                      "square":"6(a²−c²)^2","positive_remainder":record(upper)},
        "source_sha256":sha256(Path(__file__).read_bytes()).hexdigest(),"dependency_sha256":sha256(dependency.read_bytes()).hexdigest(),
        "previous_process_cpu_seconds_before_export":[.023488,.023289,.026493,.028250,.022356]}
usage=resource.getrusage(resource.RUSAGE_SELF)
result["process_cpu_seconds_before_export"]=usage.ru_utime+usage.ru_stime
result["peak_rss_bytes"]=usage.ru_maxrss if sys.platform=="darwin" else usage.ru_maxrss*1024
assert result["process_cpu_seconds_before_export"]+.123876<5 and result["peak_rss_bytes"]<200_000_000
Path(__file__).with_name("triple-endpoint-refinement-result.json").write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps({"hard_remainder_count":len(hard.c),"easy_coefficient_count":len(easy.c),"upper_remainder_count":len(upper.c),
                  "process_cpu_seconds_before_export":result["process_cpu_seconds_before_export"],"peak_rss_bytes":result["peak_rss_bytes"]}))
