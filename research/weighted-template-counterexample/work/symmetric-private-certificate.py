#!/usr/bin/env python3
"""Bounded exact Bernstein proof attempt for the stationary private-ac surface."""
from fractions import Fraction as F
import hashlib
import importlib.util
from itertools import product
import json
from math import comb
from pathlib import Path
import resource
import sys
import time

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
spec = importlib.util.spec_from_file_location("symmetric_private_poly",HERE/"adjacent-two-type-check.py")
dep = importlib.util.module_from_spec(spec)
spec.loader.exec_module(dep)


def initial_coefficients():
    h,q,r = dep.VARIABLES[:3]
    expansion = json.loads((HERE/"symmetric-private-algebra.json").read_text())["polynomial_by_x_power"]
    den = 1+2*h
    polynomial = dep.Poly()
    for power,terms in expansion.items():
        i = int(power)
        for term in terms:
            j,k = term["d"],term["h"]
            polynomial += F(term["coefficient"])*r**i*(1-q)**i*q**j*h**k*den**(3-j)
    degrees = tuple(max(p[i] for p in polynomial.terms) for i in range(3))
    assert all(not any(p[3:]) for p in polynomial.terms)
    indices = list(product(*(range(n+1) for n in degrees)))
    bernstein = {}
    for idx in indices:
        value = F(0)
        for powers,a in polynomial.terms.items():
            p = powers[:3]
            if all(j<=i for j,i in zip(p,idx)):
                term = a
                for j,i,n in zip(p,idx,degrees):
                    term *= F(comb(i,j),comb(n,j))
                value += term
        bernstein[idx] = value
    return degrees,bernstein


def bisect(values,degrees,axis):
    left,right = {},{}
    others = [i for i in range(3) if i!=axis]
    for ends in product(*(range(degrees[i]+1) for i in others)):
        fixed = dict(zip(others,ends))
        ids = [tuple(j if i==axis else fixed[i] for i in range(3)) for j in range(degrees[axis]+1)]
        row = [values[idx] for idx in ids]
        lrow,rrow = [row[0]],[row[-1]]
        while len(row)>1:
            row = [(a+b)/2 for a,b in zip(row,row[1:])]
            lrow.append(row[0])
            rrow.append(row[-1])
        rrow.reverse()
        for idx,a,b in zip(ids,lrow,rrow):
            left[idx],right[idx] = a,b
    return left,right


def main():
    start = time.process_time()
    degrees,initial = initial_coefficients()
    pending = [("",initial)]
    accepted,unresolved = [],[]
    nodes = 0
    while pending:
        path,values = pending.pop()
        nodes += 1
        smallest = min(values.values())
        if smallest>0:
            accepted.append({"path":path,"min_coefficient":str(smallest)})
        elif len(path)>=15 or time.process_time()-start>=1.0:
            unresolved.append({"path":path,"min_coefficient":str(smallest)})
        else:
            axis = len(path)%3
            left,right = bisect(values,degrees,axis)
            pending.extend([(path+"1",right),(path+"0",left)])
        if time.process_time()-start>=1.0:
            unresolved.extend({"path":p,"min_coefficient":str(min(b.values()))} for p,b in pending)
            break
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    if sys.platform!="darwin":
        peak *=1024
    report = {"status":"PASS" if not unresolved else "INCOMPLETE","degrees":degrees,"nodes":nodes,
              "accepted":accepted,"unresolved":unresolved,"split_rule":"midpoint,axis=depth modulo3 (h,q,r)",
              "scope":"P=(1+2h)^3G on x=(1-q)r,d=q/(1+2h),0<=h,q,r<=1",
              "process_cpu_seconds":round(time.process_time(),6),"checking_cpu_seconds":round(time.process_time()-start,6),
              "peak_rss_bytes":peak,"source_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              "dependencies":{name:hashlib.sha256((HERE/name).read_bytes()).hexdigest()
                              for name in ("symmetric-private-algebra.py","symmetric-private-algebra.json","adjacent-two-type-check.py")},
              "search_runs":0,"failed_process_runs":[]}
    (HERE/"symmetric-private-certificate.json").write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps({key:report[key] for key in ("status","degrees","nodes","process_cpu_seconds","checking_cpu_seconds","peak_rss_bytes")}))
    print(json.dumps({"accepted":len(accepted),"unresolved":len(unresolved),"least_accepted":min((F(a["min_coefficient"]) for a in accepted),default=None)},default=str))


if __name__=="__main__":
    main()
