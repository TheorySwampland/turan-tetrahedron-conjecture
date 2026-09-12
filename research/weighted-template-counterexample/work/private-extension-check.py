#!/usr/bin/env python3
"""Exact identities and actual-template diagnostics for the private extension."""
from collections import Counter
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
sys.path.insert(0, str(HERE))
spec = importlib.util.spec_from_file_location("private_extension_dependency", HERE / "adjacent-two-type-check.py")
dep = importlib.util.module_from_spec(spec)
spec.loader.exec_module(dep)
from template import inspect


def symbolic_checks():
    x,y,z,u,v,q0,q1,w,_ = dep.VARIABLES
    names = []
    def check(name, difference):
        assert not difference.terms, (name, difference.terms)
        names.append(name)
    def core(pair, weights, reverse_flow=False):
        left,right = pair
        flow = {(right,left): w, (left,right): u*v-w}
        if reverse_flow:
            flow = {(left,right): w, (right,left): u*v-w}
        return dep.core_part(pair,weights,{left:u,right:v},{left:q0,right:q1},flow)
    old = core((4,5),(x,y,z))
    changed = core((1,5),(z,y,x))
    check("100_101_swapped_to_001_101", changed-old-3*y*y*(x-z))
    check("100_101_unswapped_to_001_101", core((1,5),(x,y,z))-old
          -3*(z-x)*(u*(x+z+2*y)-q0-2*w))
    check("100_101_core_reversal", core((4,6),(x,z,y))-old+6*x*y*v
          -3*y*(z*(z-y-2*v)+2*x*v))

    actual = core((7,5),(x,y,z),True)-6*y*z*v
    t = u+v
    added = y*y*z+2*x*y*z+t*(x+z)**2+2*t*x*y
    marked_b_core = 3*u*y*y+3*q1*y+6*w*y
    check("101_111_actual_b_tail_extension", actual-marked_b_core-3*added)
    claimed_a_added = y*y*z+2*x*y*z+t*z*z+u*y*y+2*t*x*(y+z)+q1*y
    check("101_111_missing_flow_correction", actual-3*x*x*t-3*claimed_a_added-6*y*w)
    check("101_111_weight_swap", core((7,5),(z,y,x),True)-core((7,5),(x,y,z),True)
          -3*y*(y-2*u)*(x-z))
    total = x+z
    check("101_111_fixed_core_mass_quadratic", added-y*y*total-t*total*total
          -x*y*(2*total+2*t-y)+2*y*x*x)

    p,b,a = dep.VARIABLES[:3]
    ell = 6*b*(5-9*p)-12
    constant = (27*p-12)*b*b+(15-54*p+54*p*p)*b+5
    normalized_added = b*b*(1-p)+2*p*b*(1-p)+a+2*a*p*b
    check("101_111_source_gap_quadratic", 5*((a+b+1)**3-(a+b)**3)-27*normalized_added
          -15*a*a-ell*a-constant)
    check("101_111_positive_discriminant_remainder", 60*constant-ell*ell
          -156-108*(30*p*p-42*p+15)*b-324*(-9*p*p+15*p-5)*b*b)
    check("101_111_positive_middle_factor", 30*p*p-42*p+15
          -30*(p-F(7,10))**2-F(3,10))
    return names


def build(core, tail, types, mask):
    weights = list(core)+list(tail)
    arcs = {(1,2)}
    for i,sigma in enumerate(types,3):
        for vertex in range(3):
            arcs.add((vertex,i) if dep.bit(sigma,vertex) else (i,vertex))
    for bit,(i,j) in enumerate(combinations(range(3,len(weights)),2)):
        arcs.add((i,j) if mask>>bit&1 else (j,i))
    return weights,arcs


def receive(weights, arcs, counts, kind):
    edges,branch = dep.maximum_edges(weights,arcs)
    payload = dep.artifact(weights,edges)
    checked = inspect(payload)
    assert checked["valid"]
    assert checked["K"] == dep.numerator(weights,edges)
    counts["receiver_templates"] += 1
    counts["four_label_multisets"] += checked["checked_four_label_multisets"]
    counts[kind] += 1
    return checked["K"],branch,payload


def tournament_energy(weights, arcs, vertices):
    return sum(weights[i]**3+3*weights[i]*sum(weights[j] for j in vertices if (i,j) in arcs)**2
               for i in vertices)


def fixture_checks():
    counts = Counter()
    profiles = [(1,1,1),(3,1,2),(2,1,3),(1,3,4),(0,2,1),(2,0,1),(1,2,0)]
    for n in range(4):
        tail = list(range(1,n+1))
        for code in range(1<<n):
            for mask in range(1<<(n*(n-1)//2)):
                for core in profiles:
                    x,y,z = core
                    types = [5 if code>>i&1 else 4 for i in range(n)]
                    weights,arcs = build(core,tail,types,mask)
                    old,branch,_ = receive(weights,arcs,counts,"100_101_original")
                    newtypes = [1 if sigma==4 else 5 for sigma in types]
                    changed,changed_arcs = build((z,y,x),tail,newtypes,mask)
                    new,_,_ = receive(changed,changed_arcs,counts,"001_101_swapped")
                    assert new-old==3*y*y*(x-z)
                    changed,changed_arcs = build(core,tail,newtypes,mask)
                    new,_,_ = receive(changed,changed_arcs,counts,"001_101_unswapped")
                    u = sum(w for w,sigma in zip(tail,types) if sigma==4)
                    v = sum(w for w,sigma in zip(tail,types) if sigma==5)
                    q0 = sum(w*w for w,sigma in zip(tail,types) if sigma==4)
                    flow = sum(weights[i]*weights[j] for i in range(3,n+3) for j in range(3,n+3)
                               if types[i-3]==5 and types[j-3]==4 and (i,j) in arcs)
                    assert new-old==3*(z-x)*(u*(x+z+2*y)-q0-2*flow)
                    counts["actual_100_101_identity_pairs"] += 1

                    types = [5 if code>>i&1 else 7 for i in range(n)]
                    weights,arcs = build(core,tail,types,mask)
                    old,branch,_ = receive(weights,arcs,counts,"101_111_original")
                    u = sum(w for w,sigma in zip(tail,types) if sigma==7)
                    v = sum(w for w,sigma in zip(tail,types) if sigma==5)
                    optimal_penalty = 6*min(x*y*z,min(x*y,x*z,y*z)*v)
                    bc_value = old+optimal_penalty-6*y*z*v
                    vertices = [1]+list(range(3,n+3))
                    r = y+u+v
                    s = tournament_energy(weights,arcs,vertices)
                    added = y*y*z+2*x*y*z+(u+v)*(x+z)**2+2*(u+v)*x*y
                    assert bc_value==r**3-s+3*added
                    if x>=z and x+z>0:
                        total = x+z
                        p,b,a = F(x,total),F(y,total),F(u+v,total)
                        ell = 6*b*(5-9*p)-12
                        constant = (27*p-12)*b*b+(15-54*p+54*p*p)*b+5
                        gap = 15*a*a+ell*a+constant
                        assert F(1,2)<=p<=1 and -9*p*p+15*p-5>=F(1,4)
                        assert gap>=F(13,5)
                        assert 5*sum(weights)**3-9*bc_value>=total**3*gap
                        counts["private_bc_quantitative_bounds"] += 1
                    changed,changed_arcs = build((z,y,x),tail,types,mask)
                    new,_,_ = receive(changed,changed_arcs,counts,"101_111_swapped")
                    assert new-old==3*y*(y-2*u)*(x-z)
                    counts["actual_101_111_identity_pairs"] += 1

    weights,arcs = build((1,3,11),(1,10),(4,5),0)
    value,branch,payload = receive(weights,arcs,counts,"moment_diagnostic")
    assert branch=="local_ab" and value==8784
    x,y,z,u,v = weights
    q,u_flow,r,n = 101,10,22,26
    j = u*(x+z+2*y)-u*u-2*u_flow
    assert j==-3 and z>max(x,y,v) and x<2*u and z<2*v
    assert z*(z-y-2*v)+2*x*v<0 and x+z+2*y<u+2*v
    s = tournament_energy(weights,arcs,[2,3,4])
    assert s==6025
    added = F(value-r**3+s,3)
    assert added==1387
    moment_lower = F(4,9)*r**3+F(5,4*r)*(z*z+q-F(r*r,3))**2
    weak_upper = r**3-moment_lower+3*added
    conditional = z**3+F(q*q,u+v)+3*z*v*v+F(3,u+v)*(z*u+F((u+v)**2-q,2))**2
    conditional_upper = r**3-conditional+3*added
    assert moment_lower==F(326143,66) and weak_upper==F(651251,66)
    assert 5*n**3-9*weak_upper==F(-20393,22)
    assert conditional==F(62465,11) and conditional_upper==F(100434,11)
    assert F(value,n**3)==F(1098,2197)<F(5,9)<weak_upper/n**3
    assert conditional_upper/n**3==F(50217,96668)<F(5,9)
    diagnostic = {"certificate":payload,"numerator":value,"total":n,"actual_tournament_energy":s,
                  "tail_second_moment":q,"negative_transfer_bracket":j,
                  "moment_lower":str(moment_lower),"moment_numerator_upper":str(weak_upper),
                  "conditional_lower":str(conditional),"conditional_numerator_upper":str(conditional_upper)}

    weights,arcs = build((2,1,1),(1,1),(7,5),1)
    value,branch,payload = receive(weights,arcs,counts,"discarded_source_diagnostic")
    assert branch=="local_bc" and value==108
    wrong_bound = F(5,9)*2**3+3*2**2*2+3*25
    assert wrong_bound==F(931,9)<value
    failure = {"certificate":payload,"numerator":value,"total":sum(weights),
               "incorrect_numerator_bound":str(wrong_bound),"omitted_flow_term":6}
    return dict(counts),diagnostic,failure


def main():
    start = time.process_time()
    symbolic = symbolic_checks()
    counts,diagnostic,failure = fixture_checks()
    elapsed = time.process_time()-start
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    if sys.platform!="darwin":
        peak *= 1024
    dependencies = ["adjacent-two-type-check.py","template.py","private-tail-bound.md",
                    "tournament-moment-frontier.md","adjacent-two-type.md","private-repair-frontier.md"]
    report = {"status":"PASS","scope":"Exact identities and finite actual-template fixtures; no full remaining-pair theorem or search",
              "symbolic_identities":symbolic,"counts":counts,"moment_diagnostic":diagnostic,
              "discarded_source_diagnostic":failure,"process_cpu_seconds":round(elapsed,6),
              "peak_rss_bytes":peak,"source_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              "dependencies":{name:hashlib.sha256((HERE/name).read_bytes()).hexdigest() for name in dependencies},
              "prior_helpers":[{"process_cpu_seconds":0.000276,"peak_rss_bytes":21823488,"purpose":"Independent actual 100/101 diagnostic"},
                               {"process_cpu_seconds":0.000495,"peak_rss_bytes":21594112,"purpose":"Independent omitted-flow countercheck"},
                               {"process_cpu_seconds":0.000754,"peak_rss_bytes":21659648,"purpose":"Independent corrected extension and positive-discriminant identities"}],
              "failed_process_runs":[],"search_runs":0}
    output = Path(sys.argv[1]) if len(sys.argv)>1 else HERE/"private-extension-result.json"
    output.write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps({"status":"PASS","identities":len(symbolic),"counts":counts,
                      "process_cpu_seconds":report["process_cpu_seconds"],"peak_rss_bytes":peak}))


if __name__=="__main__":
    main()
