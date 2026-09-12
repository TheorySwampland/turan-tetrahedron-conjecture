#!/usr/bin/env python3
"""Exact block-replacement identities, uniform-cross fixtures, and merge diagnostic."""
from fractions import Fraction as F
import hashlib
import importlib.util
from itertools import combinations
import json
from pathlib import Path
import resource
import sys
import time

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
spec = importlib.util.spec_from_file_location("majority_extension_poly",HERE/"adjacent-two-type-check.py")
dep = importlib.util.module_from_spec(spec)
spec.loader.exec_module(dep)
from template import inspect


def symbolic():
    h,L,Q,x,s,u,v,a,b = dep.VARIABLES
    names = []
    def check(name,p):
        assert not p.terms,(name,p.terms)
        names.append(name)
    cap = F(5,9)-F(5,4)*(F(3,5)-F(1,3))**2+F(9,5)*L
    witness = F(25,72)+F(13,6)*L
    check("low_moment_cap",cap-F(7,15)-F(9,5)*L)
    check("low_moment_witness_gap",witness-cap-F(11,30)*L+F(43,360))
    check("two_atom_critical_equation",(3*a-h-2*L)**2-(h*h-2*h*L+4*L*L)-3*(3*a*a-2*(h+2*L)*a+2*h*L))
    upper = F(5,9)*h**3+L*h*h+F(9,5)*L*L*h
    check("internal_stability_square",h*upper-F(5,9)*h**4+F(5,4)*(Q-h*h*F(1,3))**2-3*L*Q*h-F(5,4)*(Q-h*h*F(1,3)-F(6,5)*h*L)**2)
    t = u+v
    C = s**3-12*u*s*s-F(6,5)*v*s*s+15*s*u*u-24*s*u*v+6*s*v*v+6*u*u*v-F(6,5)*u*v*v
    bound = (F(5,9)*(u**3+v**3)+v*u*u+F(9,5)*v*v*u+s*v*v+F(9,5)*s*s*v
             +3*t*x*x+3*u*s*s+6*s*u*v+F(4,9)*s**3+6*x*s*t+F(3,2)*x*s*s)
    poly = 5*x**3+(15*s-12*t)*x*x+(F(3,2)*s*s-24*s*t+15*t*t)*x+C
    check("dominant_cone_gap",5*(x+s+t)**3-9*bound-poly)
    check("dominant_x_discriminant",20*(F(3,2)*s*s-24*s*t+15*t*t)-(15*s-12*t)**2-(156*t*t-120*s*t-195*s*s))
    r = a
    check("dominant_discriminant_positive_form",156*(6*s+r)**2-120*s*(6*s+r)-195*s*s-4701*s*s-1752*s*r-156*r*r)
    replacements = dep.VARIABLES.copy()
    replacements[5],replacements[6] = 2*(2*s+b)+a,2*s+b
    expanded = C.substitute(replacements)
    certified = (F(977,5)*s**3+306*s*s*b+F(738,5)*s*b*b+F(108,5)*b**3
                 +a*(F(756,5)*s*s+F(636,5)*s*b+F(114,5)*b*b)+a*a*(27*s+6*b))
    check("dominant_constant_positive_form",expanded-certified)
    assert len(certified.terms)==9 and all(c>0 for c in certified.terms.values())
    R,E = u,v
    merged_var = 78-2*Q+E-(52-Q)**2*F(1,36)
    check("merged_reference_variance",merged_var-F(26,9)-F(8,9)*Q+Q*Q*F(1,36)-E)
    check("merged_reference_joint",(Q+2)**2*F(1,12)+2*merged_var-Q*Q*F(1,36)-F(19,9)*Q-F(55,9)-2*E)
    X = x
    check("joint_core_U_transfer",6*(4-X)**2+3*(4-X)*X*X+6*X*X+51*(4-X)+18*X*(4-X)+48*X+48-348-21*X-6*X*X+3*X**3)
    return names,[{"power":list(p),"coefficient":str(c)} for p,c in sorted(certified.terms.items())]


def orientation(size,kind):
    if kind=="transitive":
        return {(i,j) for i,j in combinations(range(size),2)}
    if size%2:
        return {(i,j) if (j-i)%size<=size//2 else (j,i) for i,j in combinations(range(size),2)}
    return {(0,1),(1,2),(2,0),(0,3),(3,1),(2,3)}


def stats(weights,arcs):
    h = sum(weights)
    Q = sum(w*w for w in weights)
    R = sum(w**3 for w in weights)
    E = sum(weights[i]*sum(weights[j] for j in range(len(weights)) if (i,j) in arcs)**2 for i in range(len(weights)))
    return {"mass":h,"Q":Q,"R":R,"E":E,"F":h**3-R-3*E}


def uniform(core,U,V,Uarcs,Varcs):
    weights = list(core)+list(U)+list(V)
    arcs = {(1,2)}
    startV = 3+len(U)
    arcs.update((i+3,j+3) for i,j in Uarcs)
    arcs.update((i+startV,j+startV) for i,j in Varcs)
    arcs.update((i,j) for i in range(3,startV) for j in range(startV,len(weights)))
    for i in range(3,len(weights)):
        sigma = 7 if i<startV else 4
        for j in range(3):
            arcs.add((j,i) if dep.bit(sigma,j) else (i,j))
    return weights,arcs


def receive(weights,arcs,counts):
    edges = {tuple(sorted((i,i,j))) for i,j in arcs}
    edges.update(edge for edge in combinations(range(len(weights)),3)
                 if not any(all((i,j) in arcs for j in edge if i!=j) for i in edge))
    payload = dep.artifact(weights,edges)
    answer = inspect(payload)
    assert answer["valid"] and answer["K"]==dep.numerator(weights,edges)
    counts["receiver_objects"] += 1
    counts["four_label_multisets"] += answer["checked_four_label_multisets"]
    return answer["K"],payload


def rectangle_fixtures(counts):
    records = []
    profiles = [
        ("both_new_two_atom_window",[100,72,72],[245]*5,[105]*4,"cyclic","transitive",[1050,175],[360,60]),
        ("low_moment_threshold_witness",[1,1,1],[2,2,2],[2],"cyclic","transitive",[5,1],[2]),
        ("high_moment_same_Q",[2,20,20],[85,16,4],[35],"cyclic","transitive",[84,21],[35]),
        ("singleton_threshold",[1,1,1],[1,1,1,1],[2],"cyclic","transitive",[4],[2])]
    for name,core,U,V,Uk,Vk,newU,newV in profiles:
        Ua,Va = orientation(len(U),Uk),orientation(len(V),Vk)
        US,VS = stats(U,Ua),stats(V,Va)
        us,vs = stats(newU,orientation(len(newU),"transitive")),stats(newV,orientation(len(newV),"transitive"))
        u,v,s = sum(U),sum(V),core[1]+core[2]
        assert u<=3*v and v<=3*s and sum(newU)==u and sum(newV)==v
        oldw,olda = uniform(core,U,V,Ua,Va)
        neww,newa = uniform(core,newU,newV,orientation(len(newU),"transitive"),orientation(len(newV),"transitive"))
        old,oldp = receive(oldw,olda,counts)
        new,newp = receive(neww,newa,counts)
        gainU = us["F"]+3*v*us["Q"]-US["F"]-3*v*US["Q"]
        gainV = vs["F"]+3*s*vs["Q"]-VS["F"]-3*s*VS["Q"]
        assert gainU>=0 and gainV>=0 and new-old==gainU+gainV>0
        assert len(neww)<=7 and 9*new<=5*sum(neww)**3
        if name=="high_moment_same_Q":
            assert 5*US["Q"]>=3*u*u and US["Q"]==us["Q"]
        if name=="both_new_two_atom_window":
            assert 2*v<u<=3*v and 2*s<v<=3*s
            for h,L,a in ((u,v,newU[0]),(v,s,newV[0])):
                assert 3*a*a-2*(h+2*L)*a+2*h*L==0
        records.append({"name":name,"source":oldp,"replacement":newp,"source_numerator":old,"replacement_numerator":new,
                        "U_stats":US,"V_stats":VS,"new_U_stats":us,"new_V_stats":vs,"U_gain":gainU,"V_gain":gainV})
    counts["rectangle_replacements"] = len(records)
    return records


def dominant_fixtures(counts):
    records = []
    profiles = [
        ("boundary_cone",[3,3,3],[8,8,8],[4,4,4],"cyclic","cyclic"),
        ("outside_rectangle_large_V",[3,1,1],[7,5,3,2],[4,2,1],"cyclic","cyclic"),
        ("outside_rectangle_large_U",[1,1,1],[9,5,3,1],[3,2],"transitive","transitive")]
    for name,core,U,V,Uk,Vk in profiles:
        x,y,z = core
        s,u,v = y+z,sum(U),sum(V)
        assert u>=2*v and v>=2*s>0
        weights,arcs = uniform(core,U,V,orientation(len(U),Uk),orientation(len(V),Vk))
        value,payload = receive(weights,arcs,counts)
        C = s**3-12*u*s*s-F(6,5)*v*s*s+15*s*u*u-24*s*u*v+6*s*v*v+6*u*u*v-F(6,5)*u*v*v
        assert C>=F(977,5)*s**3>0
        deficit = 5*sum(weights)**3-9*value
        assert deficit>=C
        records.append({"name":name,"certificate":payload,"numerator":value,"ninefold_deficit":deficit,
                        "certified_lower":str(C),"outside_rectangle":u>3*v or v>3*s})
    assert sum(r["outside_rectangle"] for r in records)==2
    counts["dominant_cone_fixtures"] = len(records)
    return records


def merge_fixtures(counts):
    records = []
    for name,scale,U,Ua in (("atom",1,[2],set()),("balanced_U",3,[2,2,2],{(0,1),(1,2),(2,0)})):
        core = [2*scale,2*scale,scale]
        V = [2*scale]
        weights,arcs = uniform(core,U,V,Ua,set())
        source,payload = receive(weights,arcs,counts)
        # Keep a; merge b,c into one M; shift all tail indices down by one.
        mergedw = [core[0],core[1]+core[2]]+U+V
        merged_arcs = set()
        for i,j in arcs:
            mapped_i = i if i<2 else (1 if i==2 else i-1)
            mapped_j = j if j<2 else (1 if j==2 else j-1)
            if mapped_i!=mapped_j:
                merged_arcs.add((mapped_i,mapped_j))
        merged,mp = receive(mergedw,merged_arcs,counts)
        assert source-merged==12*scale**3
        n = sum(mergedw)
        partQ = (mergedw[0]+mergedw[1])**2+sum(w*w for w in mergedw[2:])
        ds = [sum(mergedw[j] for j in range(len(mergedw)) if (i,j) in merged_arcs) for i in range(len(mergedw))]
        E = sum(w*d*d for w,d in zip(mergedw,ds))
        var = F(E)-F((n*n-partQ)**2,4*n)
        moment = F(3,4*n)*(partQ-F(n*n,3))**2
        J2 = (moment+2*var)/scale**3
        J52 = (moment+F(52,25)*var)/scale**3
        if name=="atom":
            assert J2==15 and var/scale**3==6 and J2>12
        else:
            assert J2==F(871,81) and var/scale**3==F(398,81) and J52==F(22571,2025)<12
        records.append({"name":name,"scale":scale,"source":payload,"merged":mp,"source_numerator":source,
                        "merged_numerator":merged,"scores":ds,"part_second_moment":partQ,"score_energy":E,
                        "variance":str(var),"normalized_J2":str(J2),"normalized_J52_over_25":str(J52)})
    counts["merge_diagnostics"] = len(records)
    return records


def main():
    start = time.process_time()
    identities,coefficients = symbolic()
    counts = {"receiver_objects":0,"four_label_multisets":0}
    rectangles = rectangle_fixtures(counts)
    cones = dominant_fixtures(counts)
    merges = merge_fixtures(counts)
    checked = time.process_time()-start
    total = time.process_time()
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    if sys.platform!="darwin":
        peak *=1024
    deps = ["adjacent-two-type-check.py","template.py","tournament-moment-frontier.md","tournament-moment-frontier-review.md",
            "alternating-extension.md","seven-label-adjacent.md","majority-tail.md","pair-variance-optimal.md"]
    report = {"status":"PASS","scope":"Actual two-atom block replacement forlambda>=h/3; two uniform-cross100/111 regions; no full-family exclusion",
              "identities":identities,"positive_cone_coefficients":coefficients,"counts":counts,
              "rectangle_fixtures":rectangles,"dominant_fixtures":cones,"merge_diagnostics":merges,
              "process_cpu_seconds":round(total,6),"checking_cpu_seconds":round(checked,6),"peak_rss_bytes":peak,
              "source_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              "dependencies":{name:hashlib.sha256((HERE/name).read_bytes()).hexdigest() for name in deps},
              "failed_process_runs":[],"search_runs":0,"prior_math_runs":[]}
    output = Path(sys.argv[1]) if len(sys.argv)>1 else HERE/"majority-extension-result.json"
    output.write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps({"status":"PASS","identities":len(identities),"counts":counts,"process_cpu_seconds":report["process_cpu_seconds"],"peak_rss_bytes":peak}))


if __name__=="__main__":
    main()
