#!/usr/bin/env python3
"""Exact proof identities and actual-template fixtures for private-tail exclusion."""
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
spec = importlib.util.spec_from_file_location("private_tail_dependency", HERE / "adjacent-two-type-check.py")
dependency = importlib.util.module_from_spec(spec)
spec.loader.exec_module(dependency)
Poly = dependency.Poly
variables = dependency.VARIABLES
from template import inspect


def symbolic_checks():
    identities = []
    def check(name, polynomial):
        assert not polynomial.terms, (name, polynomial.terms)
        identities.append(name)
    x, y, z, u, v, q0, q1, flow, _ = variables
    core = dependency.core_part(
        (1, 5), (x, y, z), {1: u, 5: v}, {1: q0, 5: q1},
        {(5, 1): flow, (1, 5): u*v-flow},
    ) - 6*y*z*v
    marked_core = 3*v*x*x + 3*q0*x + 6*flow*x
    added = y*y*z + 2*x*y*z + (u+v)*z*z + 2*(u+v)*x*z + 2*u*y*z + 2*v*x*y + (q0+q1)*y
    check("actual_tournament_extension", core-marked_core-3*added)

    k, t, eta, zeta, q = variables[:5]
    r = k+t
    n = r+eta+zeta
    added = eta*eta*zeta+2*k*eta*zeta+t*zeta*zeta+2*t*k*zeta+2*(t-1)*eta*zeta+2*k*eta+q*eta
    a = 6*r*r+27*k*(k-2)
    b = 15*(k-t)**2+6*k*t
    c = 54-24*r
    d = 15*k-12*t
    h = 5*eta**3-12*eta**2*zeta+15*eta*zeta**2+5*zeta**3
    g = a*eta+b*zeta-F(6,5)*r*eta**2+c*eta*zeta+d*zeta**2+h
    qstar = F(1,3)*r*r-k*k+F(6,5)*r*eta
    left = 4*r*(5*(n**3-r**3)-27*added)+45*(k*k+q-F(1,3)*r*r)**2
    right = 4*r*g+45*(q-qstar)**2
    check("completed_actual_moment_square", left-right)
    check("nonpositive_mixed_y_coefficient",
          a-F(6,5)*r*k+c*k-6*(t-F(11,10)*k)**2-F(27,50)*k*k)
    check("nonpositive_mixed_z_endpoint",
          b+d*k-15*(t-F(6,5)*k)**2-F(42,5)*k*k)
    ell = a+F(1,2)*b
    qq = -F(6,5)*r+F(1,2)*c+F(1,4)*d
    check("positive_mixed_first_endpoint", ell-F(27,2)*(3*k*k+t*t-4*k))
    check("positive_mixed_second_endpoint",
          ell+qq*k-F(27,20)*(23*k*k+10*t*t-12*k*t-20*k))
    p, hh = k-1, t-1
    check("positive_mixed_shifted_squares",
          23*k*k+10*t*t-12*k*t-20*k
          -(1+14*p+8*hh+17*p*p+4*hh*hh+6*(p-hh)**2))
    check("positive_mixed_z_coefficient", d-27*(k-1)-12*(F(9,4)-k-t))
    check("positive_cubic", h-eta*(5*(eta-F(6,5)*zeta)**2+F(39,5)*zeta*zeta)-5*zeta**3)
    return identities


def numerator(weights, edges):
    return dependency.numerator(weights, edges)


def scores(weights, arcs):
    return [sum(weights[j] for j in range(len(weights)) if (i,j) in arcs) for i in range(len(weights))]


def energy(weights, arcs):
    outgoing = scores(weights, arcs)
    return sum(w**3 for w in weights)+3*sum(w*d*d for w,d in zip(weights,outgoing))


def certificate(weights, edges, counts, name):
    payload = dependency.artifact(weights, edges)
    checked = inspect(payload)
    assert checked["valid"], name
    counts["receiver_templates"] += 1
    counts["four_label_multisets"] += checked["checked_four_label_multisets"]
    return payload, checked["K"]


def build(core, tail_weights, types, mask):
    weights = list(core)+list(tail_weights)
    arcs = {(1,2)}
    for i,sigma in enumerate(types,3):
        for vertex in range(3):
            arcs.add((vertex,i) if dependency.bit(sigma,vertex) else (i,vertex))
    for bit,(i,j) in enumerate(combinations(range(3,len(weights)),2)):
        arcs.add((i,j) if mask>>bit&1 else (j,i))
    return weights,arcs


def verify_actual_tournament(weights, arcs, full_numerator, counts):
    x,y,z = weights[:3]
    tail = list(range(3,len(weights)))
    u = sum(weights[i] for i in tail if (i,0) in arcs)
    v = sum(weights[i] for i in tail if (0,i) in arcs)
    r = x+u+v
    q = sum(weights[i]**2 for i in tail)
    t_weights = [w if i not in (1,2) else 0 for i,w in enumerate(weights)]
    s = energy(t_weights,arcs)
    added = y*y*z+2*x*y*z+(u+v)*z*z+2*(u+v)*x*z+2*u*y*z+2*v*x*y+q*y
    assert full_numerator == r**3-s+3*added
    counts["actual_extension_checks"] += 1
    assert r>0
    assert 4*r*(9*s-4*r**3) >= 5*(3*(x*x+q)-r*r)**2
    counts["actual_stability_checks"] += 1
    return u,v,r,q,s,added


def proof_case(weights, arcs, edges, branch, counts, retained):
    x,y,z = weights[:3]
    n = sum(weights)
    old = numerator(weights,edges)
    assert 9*old <= 5*n**3
    if x*y*z == 0:
        counts["zero_core"] += 1
        if n and 9*old==5*n**3 and "zero_core_equality" not in retained:
            retained["zero_core_equality"] = {"certificate": dependency.artifact(weights,edges), "numerator": old, "total": n}
        return
    assert 9*old < 5*n**3
    v = sum(weights[i] for i in range(3,len(weights)) if (0,i) in arcs)
    changed = set(edges)
    if v == 0:
        changed.add((0,0,1))
        expected = 3*x*x*y
        reason = "no_101"
    elif branch == "shared_abc":
        changed.add((0,1,1))
        expected = 3*x*y*y
        reason = "shared_completion"
    elif branch == "local_ab":
        changed.add((0,0,1))
        expected = 3*x*x*y
        reason = "ab_completion"
    elif branch == "local_ac":
        changed.add((0,0,2))
        expected = 3*x*x*z
        reason = "ac_completion"
    else:
        assert branch == "local_bc"
        assert x>max(y,z) and x>v
        if y>2*z:
            changed.add((0,1,1))
            changed.remove((0,1,2))
            expected = 3*x*y*(y-2*z)
            reason = "large_y_completion"
        else:
            u,v,r,q,s,added = verify_actual_tournament(weights,arcs,old,counts)
            k,t,eta,zeta = F(x,v),F(u+v,v),F(y,v),F(z,v)
            rr = k+t
            assert k>1 and t>=1 and 0<eta<=2*zeta and eta<k and zeta<k
            a = 6*rr*rr+27*k*(k-2)
            b = 15*(k-t)**2+6*k*t
            c = 54-24*rr
            d = 15*k-12*t
            h = 5*eta**3-12*eta**2*zeta+15*eta*zeta**2+5*zeta**3
            g = a*eta+b*zeta-F(6,5)*rr*eta*eta+c*eta*zeta+d*zeta*zeta+h
            qq = F(q,v*v)
            qstar = rr*rr/3-k*k+F(6,5)*rr*eta
            slack = F(s,v**3)-F(4,9)*rr**3-F(5,4)/rr*(k*k+qq-rr*rr/3)**2
            assert slack>=0 and h>0
            assert F(5*n**3-9*old,v**3) == g+F(45,4)/rr*(qq-qstar)**2+9*slack
            if c<=0:
                lower = eta*(6*(t-F(11,10)*k)**2+F(27,50)*k*k)+zeta*min(b,b+d*k)+h
                assert g>=lower>0
                reason = "nonpositive_mixed"
            else:
                assert d>0
                ell = a+b/2
                coeff = -F(6,5)*rr+c/2+d/4
                lower = eta*min(ell,ell+coeff*k)+h
                assert g>=lower>0
                reason = "positive_mixed"
            counts[reason] += 1
            counts["strict_private_moment_checks"] += 1
            if reason not in retained:
                retained[reason] = {"certificate": dependency.artifact(weights,edges), "numerator": old, "total": n, "normalized_gap_lower_bound": str(lower)}
            return
    payload, completed = certificate(weights,changed,counts,reason)
    assert completed-old==expected>0
    assert 9*completed<=5*n**3
    counts[reason] += 1
    counts["strict_completions"] += 1
    if reason not in retained:
        retained[reason] = {"certificate": dependency.artifact(weights,edges), "numerator": old, "total": n,
                            "completed_certificate": payload, "gain": expected}


def actual_checks():
    counts = Counter()
    retained = {}
    for tail_size in range(5):
        tail_weights = list(range(1,tail_size+1))
        for code in range(1<<tail_size):
            types = [5 if code>>i&1 else 1 for i in range(tail_size)]
            u = sum(w for w,sigma in zip(tail_weights,types) if sigma==1)
            v = sum(w for w,sigma in zip(tail_weights,types) if sigma==5)
            profiles = {
                (1,1,1), (u+2*v+1,1,1), (v+1,1,1), (v+1,3,1),
                (1,u+v+1,2), (0,2,1), (2,0,1), (1,2,0), (1,3,5), (2,4,3),
            }
            for mask in range(1<<(tail_size*(tail_size-1)//2)):
                counts["weighted_tail_fixtures"] += 1
                for core in sorted(profiles):
                    weights,arcs = build(core,tail_weights,types,mask)
                    edges,branch = dependency.maximum_edges(weights,arcs)
                    _,value = certificate(weights,edges,counts,"original")
                    assert value==numerator(weights,edges)
                    counts["original_templates"] += 1
                    counts["repair_"+branch] += 1
                    proof_case(weights,arcs,edges,branch,counts,retained)

    weights,arcs = build([11,1,1],[1,10],[1,5],0)
    assert (4,3) in arcs
    edges,branch = dependency.maximum_edges(weights,arcs)
    payload,value = certificate(weights,edges,counts,"marked_diagnostic")
    assert branch=="local_bc" and value==6420
    u,v,r,q,s,added = verify_actual_tournament(weights,arcs,value,counts)
    assert (u,v,r,q,s,added)==(1,10,22,101,6025,599)
    marked_lower = F(4,9)*r**3+F(5,9)*(weights[0]-v)**3
    conditional = weights[0]**3+F(q*q,u+v)+3*weights[0]*v*v+F(3,u+v)*(weights[0]*u+F((u+v)**2-q,2))**2
    assert marked_lower==4733 and conditional==F(62465,11)
    weak_upper = (r**3-marked_lower+3*added)/sum(weights)**3
    conditional_upper = (r**3-conditional+3*added)/sum(weights)**3
    assert weak_upper==F(241,432)>F(5,9)
    assert conditional_upper==F(4135,8448)<F(5,9)
    retained["marked_diagnostic"] = {"certificate": payload, "numerator": value, "total": sum(weights),
                                    "actual_tournament_energy":s, "marked_lower":str(marked_lower),
                                    "conditional_lower":str(conditional), "marked_density_upper":str(weak_upper),
                                    "conditional_density_upper":str(conditional_upper)}
    assert counts["nonpositive_mixed"]>0 and counts["positive_mixed"]>0
    assert counts["ab_completion"]>0 and counts["ac_completion"]>0
    return dict(counts),retained


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    started = time.process_time()
    identities = symbolic_checks()
    counts,retained = actual_checks()
    cpu = time.process_time()-started
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    mib = rss/(1024**2 if sys.platform=="darwin" else 1024)
    dependencies = ["adjacent-two-type-check.py","template.py","tournament-moment-frontier.md","matching-theorem.md","private-repair-frontier.md"]
    result = {
        "status":"PASS",
        "scope":"Exact identities and actual-template implementation fixtures for the independently proved arbitrary-support001/101 exclusion.",
        "identities":identities,
        "counts":counts,
        "retained":retained,
        "primary_resource":{"cpu_seconds_before_json_export":round(cpu,6),"peak_rss_mib_before_json_export":round(mib,6),
                            "cpu_allocation_seconds":20,"memory_allocation_mib":200},
        "preliminary_helpers":[
            {"status":"PASS","purpose":"Selected actual marked-bound diagnostic","cpu_seconds":0.000194,"peak_rss_bytes":21741568},
            {"status":"FAIL","purpose":"Polynomial helper","failure":"Unsupported Poly/2 operation after three successful assertions; process CPU not retained."},
            {"status":"PASS","purpose":"Corrected polynomial helper","identities":7,"cpu_seconds":0.001312,"peak_rss_bytes":21626880},
        ],
        "sha256":{Path(__file__).name:sha256(Path(__file__)),**{name:sha256(HERE/name) for name in dependencies}},
    }
    assert cpu<20 and mib<200
    (HERE/"private-tail-result.json").write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
    print(json.dumps({k:v for k,v in result.items() if k!="retained"},indent=2,sort_keys=True))


if __name__=="__main__":
    main()
