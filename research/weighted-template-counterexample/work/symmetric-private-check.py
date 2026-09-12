#!/usr/bin/env python3
"""Exact identities, branch margins, and full-multiset fixtures for 101/111."""
from collections import Counter
from fractions import Fraction as F
import hashlib
import importlib.util
from itertools import combinations, product
import json
from math import lcm
from pathlib import Path
import resource
import sys
import time

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
spec = importlib.util.spec_from_file_location("symmetric_fixture_dependency", HERE/"adjacent-two-type-check.py")
dep = importlib.util.module_from_spec(spec)
spec.loader.exec_module(dep)
from template import inspect


def symbolic_checks():
    x,y,z,u,v,t,p,q = dep.VARIABLES[:8]
    names = []
    def check(name, difference):
        assert not difference.terms, (name, difference.terms)
        names.append(name)
    def kbc(x,y,z,t):
        return y*y*z+2*x*y*z+t*(x+z)**2+2*t*x*y
    w = 1+x
    kab = kbc(x,y,1,t)+2*y*(t-u)*(1-x)
    L = 6*y*(5*x-4)-12*w*w
    C = 5*w**3+(15*w*w-54*x)*y+(15*x-12)*y*y
    check("ab_normalized_deficit", 5*((w+y+t)**3-(y+t)**3)-27*kab-15*w*t*t-L*t-C-54*u*y*(1-x))
    A = F(27,5)*(5*x*x-4*x+1)
    Bnum = 9*(-10*x*x+15*x-2)
    check("ab_completed_square", 60*w*(C+18*y*y*(1-x))-L*L-60*w*(F(13,5)*w**3+A*y)-12*Bnum*y*y)
    check("ab_positive_linear_sum", 5*w*A+Bnum-9*(15*x**3+(1-x)*(7*x+1)))
    check("ab_positive_A", 5*x*x-4*x+1-5*(x-F(2,5))**2-F(1,5))
    h = p*(1-p)
    L = 6*y*(5-9*p)-12
    C = (27*p-12)*y*y+(15-54*p+54*p*p)*y+5
    M = 54*(1-p)*(y-p)
    kac = kbc(p,y,1-p,t)+2*(1-p)*q*(y-p)
    check("ac_normalized_deficit", 5*((1+y+t)**3-(y+t)**3)-27*kac-15*t*t-L*t-C+M*q)
    check("ac_large_linear", L-M+24*y+12-54*h)
    check("ac_large_constant", C+M*y*F(1,2)-15*y*y-(15-81*h)*y-5)
    Dnum = 27*y*y+27*(1-7*h)*y+13+108*h-243*h*h
    check("ac_first_square", 60*(15*y*y+(15-81*h)*y+5)-(-24*y-12+54*h)**2-12*Dnum)
    endpoint = F(25,4)+F(405,2)*h-F(2295,4)*h*h
    check("ac_second_square", Dnum-27*(y+(1-7*h)*F(1,2))**2-endpoint)
    s = t
    kac = kbc(x,y,s-x,u+v)+2*(s-x)*v*(y-x)
    stationary = y*y*s+(u+v)*s*s+2*s*y*v+x*(2*s*(y-v)+y*(2*u-y))-2*(y-v)*x*x
    check("ac_stationary_quadratic", kac-stationary)
    shared = kbc(x,y,s-x,u+v)+2*y*(s-x)*(v-x)
    check("shared_affine", shared-y*y*s-(u+v)*s*s-2*y*v*s-x*y*(2*u-y))
    X,d,H = dep.VARIABLES[:3]
    Z,U,V = X+d,F(1,2)-H*d,1-H
    T = U+V
    G = 5*((1+T+X+Z)**3-(1+T)**3)-27*(kbc(X,1,Z,T)+2*Z*V*(1-X))+5*(1-U)**3
    saved = json.loads((HERE/"symmetric-private-algebra.json").read_text())["polynomial_by_x_power"]
    expansion = dep.Poly()
    for power,terms in saved.items():
        for term in terms:
            expansion += F(term["coefficient"])*X**int(power)*d**term["d"]*H**term["h"]
    check("stationary_marked_expansion", G-expansion)
    return names


def build(core,tail,types,mask):
    weights = list(core)+list(tail)
    arcs = {(1,2)}
    for i,sigma in enumerate(types,3):
        for j in range(3):
            arcs.add((j,i) if dep.bit(sigma,j) else (i,j))
    for bit,(i,j) in enumerate(combinations(range(3,len(weights)),2)):
        arcs.add((i,j) if mask>>bit&1 else (j,i))
    return weights,arcs


def saturation(weights,arcs):
    distinct = {edge for edge in combinations(range(len(weights)),3)
                if not any(all((i,j) in arcs for j in edge if i!=j) for i in edge)}
    return distinct|{tuple(sorted((i,i,j))) for i,j in arcs}


def fixed_covers(weights,arcs,types):
    base = saturation(weights,arcs)
    return {"shared":base-{(0,1,2)},
            **{name:base-{tuple(sorted((*pair,i))) for i,sigma in enumerate(types,3) if sigma==5}
               for name,pair in (("ab",(0,1)),("ac",(0,2)),("bc",(1,2)))}}


def receive(weights,edges,counts,kind):
    payload = dep.artifact(weights,edges)
    answer = inspect(payload)
    assert answer["valid"]
    assert answer["K"]==dep.numerator(weights,edges)
    counts["receiver_templates"] += 1
    counts["four_label_multisets"] += answer["checked_four_label_multisets"]
    counts[kind] += 1
    return answer["K"],payload


def reference(weights,arcs,counts):
    edges = saturation(weights,arcs)
    value,_ = receive(weights,edges,counts,"one_pair_reference")
    n = sum(weights)
    scores = [sum(weights[j] for j in range(len(weights)) if (i,j) in arcs) for i in range(len(weights))]
    missing = [(i,j) for i,j in combinations(range(len(weights)),2) if (i,j) not in arcs and (j,i) not in arcs]
    assert len(missing)==1
    i,j = missing[0]
    Q = sum(w*w for w in weights)+2*weights[i]*weights[j]
    mu = F(n*n-Q,2*n)
    variance = sum(w*(d-mu)**2 for w,d in zip(weights,scores))
    assert F(5,9)*n**3-value>=F(3,4*n)*(Q-F(n*n,3))**2+2*variance
    return value,scores,variance


def one_fixture(core,tail,types,mask,counts,retained):
    weights,arcs = build(core,tail,types,mask)
    x,y,z = core
    u = sum(w for w,sigma in zip(tail,types) if sigma==7)
    v = sum(w for w,sigma in zip(tail,types) if sigma==5)
    t,n = u+v,sum(weights)
    r = y+t
    scores = {i:sum(weights[j] for j in range(1,len(weights)) if j!=2 and (i,j) in arcs)
              for i in range(1,len(weights)) if i!=2}
    S = sum(weights[i]**3+3*weights[i]*d*d for i,d in scores.items())
    FT = r**3-S
    assert S>=F(4,9)*r**3+F(5,9)*max(y-u,0)**3
    counts["actual_marked_tournament"] += 1
    kbc = y*y*z+2*x*y*z+t*(x+z)**2+2*t*x*y
    kernels = {"bc":kbc,"ab":kbc+2*y*v*(z-x),"ac":kbc+2*z*v*(y-x),
               "shared":kbc+2*y*z*(v-x)}
    covers = fixed_covers(weights,arcs,types)
    values = {}
    for name,edges in covers.items():
        value,payload = receive(weights,edges,counts,"fixed_cover")
        assert value==FT+3*kernels[name]
        assert 9*value<=5*n**3
        if x*y*z>0:
            assert 9*value<5*n**3
        values[name] = value
    best,branch = dep.maximum_edges(weights,arcs)
    assert dep.numerator(weights,best)==max(values.values())
    counts["optimal_"+branch] += 1
    if not x*y*z:
        counts["zero_core"] += 1
        return
    if x>=z:
        assert F(5,9)*n**3-values["bc"]>=F(13,45)*(x+z)**3
        counts["bc_margin"] += 1
    if z>=max(x,y):
        if 3*u<=y:
            value,ds,variance = reference(weights,arcs|{(0,1)},counts)
            assert ds[:3]==[y+t,z+u,t]
            assert values["ab"]-value==3*x*y*(2*u-x)
            assert variance>=F(x*z*y*y,x+z)
            assert F(5,9)*n**3-values["ab"]>=x*x*y
            counts["ab_small_u"] += 1
        else:
            X,Y,U,T = F(x,z),F(y,z),F(u,z),F(t,z)
            W = 1+X
            A = F(27,5)*(5*X*X-4*X+1)
            B = F(9,5)*(-10*X*X+15*X-2)/W
            lower = F(13,5)*W**3+A*Y+B*Y*Y
            assert lower>0 and F(5*n**3-9*values["ab"],z**3)>=lower
            counts["ab_large_u"] += 1
    if y>=max(x,z):
        if 2*u>=y:
            assert F(5,9)*n**3-values["ac"]>=F(5,36)*(x+z)**3
            counts["ac_large_u"] += 1
        elif x>=2*u or z>=2*u:
            arc = (0,2) if x>=2*u else (2,0)
            value,ds,variance = reference(weights,arcs|{arc},counts)
            gain = 3*x*z*((x if arc==(0,2) else z)-2*u)
            assert value-values["ac"]==gain>=0
            gap = z if arc==(0,2) else x
            assert ds[0]-ds[2]==(gap if arc==(0,2) else -gap)
            assert variance>=F(x*z*gap*gap,x+z)>0
            counts["ac_completion"] += 1
        elif v<y:
            s = x+z
            star = F(s,2)+F(y*(2*u-y),4*(y-v))
            lo,hi = max(0,s-2*u),min(s,2*u)
            star = max(F(lo),min(F(hi),star))
            ks = y*y*s+t*s*s+2*s*y*v+star*(2*s*(y-v)+y*(2*u-y))-2*(y-v)*star*star
            assert FT+3*ks>=values["ac"]
            if lo<star<hi:
                Z = s-star
                assert 2*(y-v)*(Z-star)==y*(y-2*u)
                h,d = 1-F(v,y),F(Z-star,y)
                X = star/y
                assert 0<=h<=1 and d>=0 and X+(1+2*h)*d<=1
                marked = F(5,9)*r**3-F(5,9)*(y-u)**3+3*ks
                G = F(5*n**3-9*marked,y**3)
                assert G>=F(5,8)/(1+2*h)**3>=F(5,216)
                counts["ac_interior_stationary_bound"] += 1
                if "stationary_actual" not in retained:
                    retained["stationary_actual"] = {"certificate":dep.artifact(weights,best),"numerator":max(values.values()),
                        "stationary_x":str(star),"stationary_z":str(Z),"stationary_marked_ninefold_deficit":str(G)}
            else:
                counts["ac_boundary_maximum"] += 1


def actual_checks():
    counts,retained = Counter(),{}
    for size in range(4):
        tail = list(range(1,size+1))
        for code in range(1<<size):
            types = [5 if code>>i&1 else 7 for i in range(size)]
            u = sum(w for w,sigma in zip(tail,types) if sigma==7)
            v = sum(w for w,sigma in zip(tail,types) if sigma==5)
            profiles = {(1,1,1),(0,2,1),(2,0,1),(1,2,0),(1,3,4),(1,2,3),
                        (1,3,1),(1,max(2*u+1,v+1),1),(1,1,max(v+1,2*u+1)),
                        (2*u,max(2*u,v)+1,1),(1,max(2*u,v)+1,2*u)}
            for mask in range(1<<(size*(size-1)//2)):
                for core in sorted(profiles):
                    one_fixture(core,tail,types,mask,counts,retained)
    for h,q,rho in product((F(1,4),F(1,2),F(3,4)),repeat=3):
        d = q/(1+2*h)
        x,z = (1-q)*rho,(1-q)*rho+d
        u,v = F(1,2)-h*d,1-h
        data = [x,F(1),z,u,v]
        scale = lcm(*(a.denominator for a in data))
        data = [int(a*scale) for a in data]
        for mask in range(2):
            one_fixture(data[:3],data[3:],[7,5],mask,counts,retained)
            counts["prescribed_stationary_actual"] += 1
    return dict(counts),retained


def main():
    start = time.process_time()
    identities = symbolic_checks()
    counts,retained = actual_checks()
    checking_cpu = time.process_time()-start
    process_cpu = time.process_time()
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    if sys.platform!="darwin":
        peak *=1024
    names = ["adjacent-two-type-check.py","template.py","private-extension.md","pair-variance-coefficient.md",
             "pair-variance-coefficient-review.md","marked-tournament.md","matching-theorem.md","structure.md",
             "symmetric-private-algebra.py","symmetric-private-algebra.json","symmetric-private-certificate.py",
             "symmetric-private-certificate.json","symmetric-private-review.py","symmetric-private-review.json"]
    result = {"status":"PASS","scope":"Exact identities and implementation fixtures for full101/111 proof; no finite-sample universal inference",
              "identities":identities,"counts":counts,"retained":retained,
              "process_cpu_seconds":round(process_cpu,6),"checking_cpu_seconds":round(checking_cpu,6),
              "peak_rss_bytes":peak,"source_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              "dependencies":{name:hashlib.sha256((HERE/name).read_bytes()).hexdigest() for name in names},
              "prior_runs":[{"artifact":"symmetric-private-algebra.json","cpu":0.022455},
                            {"artifact":"symmetric-private-certificate.json","cpu":0.030602},
                            {"artifact":"symmetric-private-review.json","cpu":0.042513}],
              "search_runs":0,"failed_process_runs":[]}
    output = Path(sys.argv[1]) if len(sys.argv)>1 else HERE/"symmetric-private-result.json"
    output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"status":"PASS","identities":len(identities),"counts":counts,"process_cpu_seconds":result["process_cpu_seconds"],"peak_rss_bytes":peak}))


if __name__=="__main__":
    main()
