"""Exact identities for the complete lower-flow-face lemma."""
from fractions import Fraction as F
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path
import resource
import sys

dependency=Path(__file__).with_name("quantitative-pair-check.py")
spec=spec_from_file_location("triple_lower_poly",dependency)
module=module_from_spec(spec); spec.loader.exec_module(module)
P=module.Poly
z,t,w,r,s,u=(P.var(i) for i in range(6))
g=1+z
def face(s,z,u,p):
    g=z+p; n=s+u+g
    return 9*g*(s**3+z**3+u**3+p**3+3*s*g*g+3*u*s*s-3*z*p*p)+27*(g*u+z*p)**2-4*g*n**3
def derivative(poly,i):
    out={}
    for k,v in poly.c.items():
        if k[i]:
            key=list(k); key[i]-=1; out[tuple(key)]=v*k[i]
    return P(out)

D=5*s*s+(10*u-8*g)*s+5*g*g-8*u*g-4*u*u
checks={
    "s_derivative":derivative(face(s,z,u,1),4)-3*g*D,
    "s_taylor":face(s+r,z,u,1)-face(s,z,u,1)-3*g*D*r-3*g*(5*s+5*u-4*g)*r*r-5*g*r**3,
    "global_derivative_square":5*D-(5*s+5*u-4*g)**2-9*g*g+45*u*u,
    "small_u_endpoint_half":5*(5*s*s+(5-8*g)*s+5*g*g-4*g-1)-(5*g-4*s-2)**2-9*(s*s+s-1),
}
seam=face(g,g*z,1,g)
seam_form=g*g*z**4*(5*g*g+8*g+5)
checks["seam_value"]=seam-seam_form
checks["boundary_cubic"]=face(g*(1+w),g*z,1+g*w,g)-seam_form-3*g**3*z*z*(g*g+4*g+1)*w-3*g**4*(11*g+2-7*g*g)*w*w-13*g**5*w**3

U=2+t*(g*g-1); S=U+2*z
boundary_P=(144*t*t+z*(144*t+72*t*t+104*t**3)
    +z*z*(144+216*t-204*t*t+156*t**3)
    +z**3*(144+96*t-186*t*t+78*t**3)
    +z**4*(40+12*t-42*t*t+13*t**3))
checks["boundary_positive_polynomial"]=face(S,2*g*z,U,2*g)-2*g*g*z*z*boundary_P
D0=(6*z*t+z*z*(3-9*t+11*t*t)+z**3*(12-22*t+11*t*t)
    +z**4*(5-8*t+F(11,4)*t*t))
checks["boundary_derivative"]=5*S*S+(10*U-16*g*g)*S+20*g**4-16*U*g*g-4*U*U-4*D0
checks["large_g_endpoint_derivative"]=5*(5*s*s*g*g+(10*g-8*g**3)*s+5*g**4-8*g*g-4)-(5*s*g-4*g*g+5)**2-9*(g**4-5)
checks["small_g_endpoint_s_one"]=5*g*g+10*g-8*g**3+5*g**4-8*g*g-4-z*z*(5*g*g+2*g-4)
# Evaluate the u derivative at s=1,u=1/g after clearing its denominator.
Du=5*u*u+(10*g-8*s)*u+5*s*s-8*s*g-4*g*g+18*z
checks["u_derivative"]=derivative(face(s,z,u,1),5)-3*g*Du
checks["seam_u_derivative"]=5+(10*g-8)*g+(5-8*g-4*g*g+18*z)*g*g-z*z*(5+2*g-4*g*g)
assert all(not value.c for value in checks.values())
result={"status":"PASS exact lower-flow-face identities","identity":list(checks),
        "source_sha256":sha256(Path(__file__).read_bytes()).hexdigest(),"dependency_sha256":sha256(dependency.read_bytes()).hexdigest(),
        "previous_process_cpu_seconds_before_export":[.023488,.023289,.026493,.028250,.022356,.026343]}
usage=resource.getrusage(resource.RUSAGE_SELF)
result["process_cpu_seconds_before_export"]=usage.ru_utime+usage.ru_stime
result["peak_rss_bytes"]=usage.ru_maxrss if sys.platform=="darwin" else usage.ru_maxrss*1024
assert result["process_cpu_seconds_before_export"]+.150219<5 and result["peak_rss_bytes"]<200_000_000
Path(__file__).with_name("triple-endpoint-lower-check-result.json").write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps({"identity_count":len(checks),"process_cpu_seconds_before_export":result["process_cpu_seconds_before_export"],"peak_rss_bytes":result["peak_rss_bytes"]}))
