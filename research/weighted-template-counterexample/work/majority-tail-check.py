#!/usr/bin/env python3
"""Exact actual-tail obstruction to core transfer and direct variance payments."""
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
spec = importlib.util.spec_from_file_location("majority_tail_poly",HERE/"adjacent-two-type-check.py")
dep = importlib.util.module_from_spec(spec)
spec.loader.exec_module(dep)
from template import inspect


def symbolic():
    x,y,z,u,v,q,t,s = dep.VARIABLES[:8]
    names = []
    def check(name,p):
        assert not p.terms,(name,p.terms)
        names.append(name)
    m = x+y+z
    core = (u+v)*x*x+u*(y*y+z*z)+q*(y+z)+y*y*z+2*x*(y+z)*(u+v)+2*x*y*z
    merge = (u+v)*x*x+2*x*(y+z)*(u+v)+u*(y+z)**2+q*(y+z)+y*z*(y+2*x-2*u)
    check("actual_merge",core-merge)
    compact = (u+v)*m*m+q*(y+z)-v*(y+z)**2+y*z*(2*(m-u)-y-2*z)
    check("fixed_core_total",core-compact)
    dy = q-2*v*(y+z)+2*z*(m-y-z-u)
    dz = q-2*v*(y+z)+y*(2*(m-u)-y-4*z)
    check("stationary_difference",dz-dy-(y-z)*(y+2*(m-y-z)-2*u)+y*z)
    stationary_B = y*(2*z-y)
    check("stationary_mass_relation",(y-z)*(y+2*x-2*u)-y*z-2*(y-z)*(x-u)+stationary_B)
    h = 12*s-2*s*s+z*(s-z)*(6-s-z)
    check("global_core_maximum_square",h+(z+2)*(s-3)**2-18-z*(z-3)**2)
    check("global_core_maximum_cubic",4-z*(z-3)**2-(4-z)*(z-1)**2)
    Q,E = dep.VARIABLES[:2]
    part_Q = 21+Q
    full_E = 100-2*Q+E
    variance = full_E-(81-part_Q)**2*F(1,36)
    check("arbitrary_U_variance",variance-F(4,3)*Q+Q*Q*F(1,36)-E)
    joint = (part_Q-27)**2*F(1,12)+2*variance
    check("arbitrary_U_joint",joint-Q*Q*F(1,36)-F(5,3)*Q-3-2*E)
    # The initially proposed ordinary-marked scalar is tested at one fixed point.
    X,Y,Z,U,T = F(3,5),F(1,2),F(1,2),F(1,4),F(26,25)
    S = Y+Z
    marked_gap = (5*X**3+(15*S-12*T)*X*X+(15*S*S-24*S*T+15*T*T-54*Y*Z)*X
                  -27*Y*Z*(Y-2*U)+5*max(S-U,0)**3)
    assert marked_gap==-F(9801,40000)
    return names, str(marked_gap)


def make(core,tail,types,tail_arcs):
    weights = list(core)+list(tail)
    arcs = {(1,2)}
    arcs.update((i+3,j+3) for i,j in tail_arcs)
    for i,sigma in enumerate(types,3):
        for j in range(3):
            arcs.add((j,i) if dep.bit(sigma,j) else (i,j))
    return weights,arcs


def saturation(weights,arcs):
    edges = {edge for edge in combinations(range(len(weights)),3)
             if not any(all((i,j) in arcs for j in edge if i!=j) for i in edge)}
    return edges|{tuple(sorted((i,i,j))) for i,j in arcs}


def receive(weights,edges,counts):
    payload = dep.artifact(weights,edges)
    answer = inspect(payload)
    assert answer["valid"] and answer["K"]==dep.numerator(weights,edges)
    counts["receiver_objects"] += 1
    counts["four_label_multisets"] += answer["checked_four_label_multisets"]
    return answer["K"],payload


def completion(weights,arcs,old,arc,counts):
    n = sum(weights)
    completed = arcs|{arc}
    edges = saturation(weights,completed)
    value,payload = receive(weights,edges,counts)
    missing = [(i,j) for i,j in combinations(range(len(weights)),2)
               if (i,j) not in completed and (j,i) not in completed]
    assert len(missing)==1
    i,j = missing[0]
    Q = sum(w*w for w in weights)+2*weights[i]*weights[j]
    scores = [sum(weights[j] for j in range(len(weights)) if (i,j) in completed) for i in range(len(weights))]
    energy = sum(w*d*d for w,d in zip(weights,scores))
    variance = F(energy)-F((n*n-Q)**2,4*n)
    moment = F(3,4*n)*(Q-F(n*n,3))**2
    upper_joint = moment+F(52,25)*variance
    assert variance>=0
    return {"arc":list(arc),"certificate":payload,"numerator":value,"payment":old-value,
            "part_second_moment":Q,"score_energy":energy,"scores":scores,"variance":str(variance),
            "moment_term":str(moment),"joint_at_52_over_25":str(upper_joint),
            "actual_reference_deficit":str(F(5,9)*n**3-value)}


def actual():
    counts = {"receiver_objects":0,"four_label_multisets":0,"source_fixtures":0,"completion_references":0,"target_fixtures":0}
    # Prescribed actual U tournaments only; this is no weight or orientation search.
    profiles = [
        ("atom",1,[2],set()),
        ("two_atom",1,[1,1],{(0,1)}),
        ("balanced_cycle",3,[2,2,2],{(0,1),(1,2),(2,0)}),
        ("four_transitive",2,[1,1,1,1],{(i,j) for i,j in combinations(range(4),2)}),
        ("four_cycle_extension",2,[1,1,1,1],{(0,1),(1,2),(2,0),(0,3),(3,1),(2,3)})]
    fixtures = []
    for name,scale,Uweights,Uarcs in profiles:
        size = len(Uweights)
        tail = Uweights+[2*scale]
        types = [7]*size+[4]
        tail_arcs = Uarcs|{(i,size) for i in range(size)}
        core = [2*scale,2*scale,scale]
        weights,arcs = make(core,tail,types,tail_arcs)
        edges,branch = dep.maximum_edges(weights,arcs)
        assert branch=="no_repair"
        value,payload = receive(weights,edges,counts)
        n = sum(weights)
        Q = sum(F(w,scale)**2 for w in Uweights)
        R = sum(F(w,scale)**3 for w in Uweights)
        E = sum(F(Uweights[i],scale)*sum(F(Uweights[j],scale) for j in range(size) if (i,j) in Uarcs)**2
                for i in range(size))
        assert Q<=4 and R>=3*Q-4 and 0<=E<=F(8,3)
        Fu = 8-R-3*E
        assert F(value,scale**3)==366+Fu+6*Q<=390
        assert n==9*scale and F(value,n**3)<=F(130,243)<F(5,9)
        counts["source_fixtures"] += 1
        references = [completion(weights,arcs,value,arc,counts) for arc in ((0,1),(0,2),(1,0),(2,0))]
        counts["completion_references"] += len(references)
        ca = references[-1]
        assert F(ca["payment"],scale**3)==18
        assert F(ca["variance"])/scale**3==F(4,3)*Q-Q*Q/36+E<=8
        joint2 = Q*Q/36+F(5,3)*Q+3+2*E
        assert joint2<=F(139,9)
        assert F(ca["joint_at_52_over_25"])/scale**3<=F(3619,225)<18
        if name=="atom":
            assert [r["payment"] for r in references]==[72,36,48,18]
            assert [r["joint_at_52_over_25"] for r in references]==["223/5","5171/225","699/25","2363/225"]
            assert all(F(r["joint_at_52_over_25"])<r["payment"] for r in references)
        target_specs = [
            ("bV_to_110_111",core,[7]*size+[6],F(-48)),
            ("aV_to_000_111",core,[7]*size+[0],F(-24)),
            ("cV_to_101_111",core,[7]*size+[5],F(-30)),
            ("001_111_weight_swap",[scale,2*scale,2*scale],[7]*size+[1],F(-12)),
            ("001_111_same_weight",core,[7]*size+[1],F(-6)),
            ("reverse_all_a_tail",core,[3]*size+[0],6*Q-96),
            ("bU_to_100_101",core,[5]*size+[4],6*Q-72),
            ("cU_to_100_110",core,[6]*size+[4],3*Q-30)]
        targets = []
        for target_name,target_core,target_types,expected in target_specs:
            tw,ta = make(target_core,tail,target_types,tail_arcs)
            te,tbranch = dep.maximum_edges(tw,ta)
            tv,tp = receive(tw,te,counts)
            assert F(tv-value,scale**3)==expected<0
            counts["target_fixtures"] += 1
            targets.append({"name":target_name,"certificate":tp,"numerator":tv,"branch":tbranch,
                            "normalized_gain":str(expected)})
        fixtures.append({"name":name,"scale":scale,"certificate":payload,"numerator":value,"density":str(F(value,n**3)),
                         "U_second_moment":str(Q),"U_third_moment":str(R),"U_internal_score_energy":str(E),
                         "completion_references":references,"targets":targets})
    return counts,fixtures


def main():
    start = time.process_time()
    identities,marked_gap = symbolic()
    counts,fixtures = actual()
    checked = time.process_time()-start
    total = time.process_time()
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    if sys.platform!="darwin":
        peak *=1024
    deps = ["adjacent-two-type-check.py","template.py","adjacent-two-type.md","marked-tournament.md",
            "pair-variance-optimal.md","sink-closure.md","symmetric-private.md","matching-theorem.md"]
    result = {"status":"PASS","scope":"Actual arbitrary-U obstruction and exact fixed-core optimization; no full100/111 exclusion",
              "identities":identities,"counts":counts,"fixtures":fixtures,
              "discarded_marked_only_bound":{"fixed_ninefold_gap":marked_gap,"search":False},
              "process_cpu_seconds":round(total,6),"checking_cpu_seconds":round(checked,6),"peak_rss_bytes":peak,
              "source_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              "dependencies":{name:hashlib.sha256((HERE/name).read_bytes()).hexdigest() for name in deps},
              "failed_process_runs":[],"search_runs":0,"prior_math_runs":[]}
    output = Path(sys.argv[1]) if len(sys.argv)>1 else HERE/"majority-tail-result.json"
    output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"status":"PASS","identities":len(identities),"counts":counts,"process_cpu_seconds":result["process_cpu_seconds"],"peak_rss_bytes":peak}))


if __name__=="__main__":
    main()
