"""Exact identities and actual fixtures for the complete 001/111 proof."""
from fractions import Fraction as F
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path
import resource
import sys

dependency=Path(__file__).with_name("quantitative-pair-check.py")
spec=spec_from_file_location("sink_final_poly",dependency)
module=module_from_spec(spec); spec.loader.exec_module(module)
P=module.Poly
s,z,u,p,A,Q=(P.var(i) for i in range(6))
c=2*p*p+2*p*(z+u)+5*z*z-4*u*u-8*u*z
b=p+5*u-4*z
identities={
    "arc_reversal":3*z*(2*u*p+p*p)-6*z*(F(1,2)*(p*p-Q)+u*p-A)-3*z*z*p-3*z*(Q+2*A-z*p),
    "shift_constant_completion":5*c-(5*z+p-4*u)**2-9*(p*p+2*p*u-4*u*u),
    "shift_discriminant":5*c-b*b-9*((p+z)**2-5*u*u),
    "clamped_derivative_at_boundary":u*(6*(s-u)-3*p)+6*(u+p)*(u-F(1,2)*p)-(6*s*u-3*p*p),
    "flow_square_completion":(u+p)*(3*p*(u*s+A)**2+3*u*(u*p-A)**2)-3*u**3*p*(s+p)**2-3*((u+p)*A-u*p*(u-s))**2,
}
# Jensen atom identity with q as the second moment and z as the cubic moment.
h,beta,q,r=s,u,Q,z
identities["group_atom_identity"]=(4*h*r+3*(2*h*beta+h*h-q)**2-4*h**4-12*h*h*beta*beta
    -2*h*(h**3-3*h*q+2*r)-12*h*(beta-F(1,2)*h)*(h*h-q)-3*(h*h-q)**2)
assert all(not poly.c for poly in identities.values())

def fixture(name,s,z,I,Pw,cross):
    weights=[s,z]+I+Pw
    ni=len(I); ip=list(range(2,2+ni)); pp=list(range(2+ni,len(weights)))
    arcs={(0,1)}|{(i,0) for i in ip}|{(1,i) for i in ip}|{(0,j) for j in pp}|{(1,j) for j in pp}
    for group in (ip,pp):
        for x,i in enumerate(group):
            for j in group[x+1:]:
                arcs.add((j,i) if len(group)==3 and i==group[0] and j==group[2] else (i,j))
    for x,i in enumerate(ip):
        for y,j in enumerate(pp):
            arcs.add((i,j) if cross[x][y] else (j,i))
    n=sum(weights); p=sum(Pw); u=sum(I)
    scores=module.score_record(weights,arcs)
    energy=sum(F(w)**3+3*w*d*d for w,d in zip(weights,scores))
    actual_A=sum(weights[i]*weights[j] for i in ip for j in pp if (i,j) in arcs)
    Qp=sum(w*w for w in Pw)
    original_arcs={(1,2)}
    for i,j in arcs:
        if (i,j)==(0,1): continue
        if i==0:
            original_arcs|={(0,j+1),(1,j+1)}
        elif j==0:
            original_arcs|={(i+1,0),(i+1,1)}
        else:
            original_arcs.add((i+1,j+1))
    original=module.direct_template([p,s-p,z]+I+Pw,sorted(original_arcs))
    numerator=n**3-energy+3*z*p*p
    assert original["ordered_numerator"]==numerator
    gap=energy-F(4,9)*n**3-3*z*p*p
    assert gap>=0
    return {"name":name,"weights":weights,"arcs":sorted(arcs),"scores":scores,"S":energy,
            "s":s,"z":z,"u":u,"p":p,"A":actual_A,"Q_P":Qp,
            "P_external_mean":F(u*p-actual_A,p),"atom_threshold":F(p,2),
            "target_gap":gap,"original":original}

fixtures=[
    fixture("small_incoming",12,7,[1,2],[3,4],[[True,False],[False,True]]),
    fixture("clamp_u_below_s",12,10,[3,5],[3,4],[[True,True],[True,True]]),
    fixture("clamp_u_above_s_mixed",9,11,[5,7],[2,4],[[False,True],[True,True]]),
    fixture("internal_energy_large_z",7,6,[8,9,10],[1,3],[[True,False],[False,True],[True,True]]),
    fixture("conditioned_large_u_small_z",7,2,[8,9,10],[1,3],[[True,False],[False,True],[True,True]]),
]
def encode(value):
    if isinstance(value,F): return str(value)
    if isinstance(value,dict): return {k:encode(v) for k,v in value.items()}
    if isinstance(value,(list,tuple)): return [encode(v) for v in value]
    return value
result={"status":"PASS","method":"exact identities and deliberately constructed actual fixtures; no search",
        "identity":list(identities),"fixture":fixtures,
        "four_multisets_checked":sum(v["original"]["four_multisets_checked"] for v in fixtures),
        "source_sha256":sha256(Path(__file__).read_bytes()).hexdigest(),"dependency_sha256":sha256(dependency.read_bytes()).hexdigest(),
        "previous_process_cpu_seconds_before_export":[.025336,.022966,.023986,.024948]}
usage=resource.getrusage(resource.RUSAGE_SELF)
result["process_cpu_seconds_before_export"]=usage.ru_utime+usage.ru_stime
result["peak_rss_bytes"]=usage.ru_maxrss if sys.platform=="darwin" else usage.ru_maxrss*1024
assert result["process_cpu_seconds_before_export"]+.097236<5 and result["peak_rss_bytes"]<200_000_000
Path(__file__).with_name("sink-closure-check-result.json").write_text(json.dumps(encode(result),indent=2)+"\n")
print(json.dumps({"identity_count":len(identities),"fixture_count":len(fixtures),"four_multisets_checked":result["four_multisets_checked"],
                  "process_cpu_seconds_before_export":result["process_cpu_seconds_before_export"],"peak_rss_bytes":result["peak_rss_bytes"]}))
