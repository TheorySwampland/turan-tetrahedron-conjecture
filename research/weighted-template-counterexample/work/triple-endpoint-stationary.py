"""Exact feasible-interior certificate and upper-face KKT diagnostic."""
from fractions import Fraction as F
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path
import resource
import sys

dependency=Path(__file__).with_name("quantitative-pair-check.py")
spec=spec_from_file_location("triple_stationary_poly",dependency)
module=module_from_spec(spec); spec.loader.exec_module(module)
P=module.Poly
a,b,c,d,e,f=(P.var(i) for i in range(6))
def interior(p,r,alpha,beta):
    s=p+r; u=s+alpha-beta; lam=s+alpha; h=p-beta; Z=u*alpha+p*beta
    sn=s*h; un=u*h; pn=p*h; ln=lam*h; n=sn+un+pn+Z
    return 9*(sn**3+un**3+pn**3+Z**3+3*sn*(Z+pn)**2+3*(Z+un+pn)*ln**2)-4*n**3-27*Z*pn*pn
def record(poly):
    return [{"exponent":list(k),"coefficient":str(v)} for k,v in sorted(poly.c.items())]

ff=3*c*c*(a-c)**2+30*(a*a-F(2,5)*c*c)**2+F(51,5)*c**4+33*a**3*c
q1=75*c*c-36*a*c+27*a*a
q2=99*c*c-9*a*c+153*a*a
d2=ff+b*c*q1+123*a**3*b+b*b*q2+b**3*(54*c+81*a)+27*b**4
certificate=d**3*(a-c)**2*(5*a+18*b+13*c)+d*d*d2
remainder=interior(a+b+c,d,a+b,a)-certificate
assert all(v>0 and k[3]<2 for k,v in remainder.c.items())
assert 4*75*27-36**2>0 and 4*99*153-9**2>0

# KKT parameterization u-s=c>0, z=p(s+p)/c+d; all weights below multiplied by c.
s=(a+b)*c; p=a*c; u=(a+b+c)*c; z=a*(2*a+b)+c*d; n=s+u+z+p
upper=9*(z+p)*(s**3+u**3+z**3+p**3+3*s*(z+p)**2+3*u*(s+p)**2-3*z*p*p)+27*z*z*(u+p)**2-4*(z+p)*n**3
second_split={
    "alpha_le_beta_a_ge_c":interior(2*a+b+c,d,a+c,a+b+c),
    "alpha_le_beta_a_le_c":interior(2*a+b+c,d,a,a+b),
}
result={"status":"complete first interior certificate plus retained KKT diagnostics",
        "variable_order":["a","b","c","d","e","f"],
        "first_interior":{"positive_remainder":record(remainder),"quadratic_discriminant_margin":[4*75*27-36**2,4*99*153-9**2]},
        "upper_face_KKT":{"substitution":{"p":"a","s":"a+b","u":"a+b+c","z":"a(2a+b)/c+d"},
                          "coefficient":record(upper),"negative_count":sum(v<0 for v in upper.c.values())},
        "second_split_diagnostic":{name:{"coefficient":record(poly),"negative_count":sum(v<0 for v in poly.c.values())} for name,poly in second_split.items()},
        "source_sha256":sha256(Path(__file__).read_bytes()).hexdigest(),"dependency_sha256":sha256(dependency.read_bytes()).hexdigest(),
        "previous_process_cpu_seconds_before_export":[.023488,.023289,.026493]}
usage=resource.getrusage(resource.RUSAGE_SELF)
result["process_cpu_seconds_before_export"]=usage.ru_utime+usage.ru_stime
result["peak_rss_bytes"]=usage.ru_maxrss if sys.platform=="darwin" else usage.ru_maxrss*1024
assert result["process_cpu_seconds_before_export"]+.073270<5 and result["peak_rss_bytes"]<200_000_000
Path(__file__).with_name("triple-endpoint-stationary-result.json").write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps({"first_positive_remainder_count":len(remainder.c),"upper_face_negative_count":sum(v<0 for v in upper.c.values()),
                  "upper_negative":[x for x in record(upper) if F(x["coefficient"])<0],
                  "second_split_negative_count":{name:sum(v<0 for v in poly.c.values()) for name,poly in second_split.items()},
                  "process_cpu_seconds_before_export":result["process_cpu_seconds_before_export"],"peak_rss_bytes":result["peak_rss_bytes"]}))
