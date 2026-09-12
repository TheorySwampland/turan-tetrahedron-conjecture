#!/usr/bin/env python3
"""Exact exploratory expansion on the stationary private-ac surface."""
from fractions import Fraction as F
import hashlib
import importlib.util
import json
from pathlib import Path
import resource
import sys
import time

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("symmetric_private_poly",HERE/"adjacent-two-type-check.py")
dep = importlib.util.module_from_spec(spec)
sys.path.insert(0,str(HERE))
spec.loader.exec_module(dep)


def main():
    x,d,h = dep.VARIABLES[:3]
    z = x+d
    u = F(1,2)-h*d
    v = 1-h
    t = u+v
    r = 1+t
    n = r+x+z
    k = z+2*x*z+t*(x+z)**2+2*t*x+2*z*v*(1-x)
    g = 5*(n**3-r**3)-27*k+5*(1-u)**3
    expansion = {str(power):[] for power in range(4)}
    for powers,coef in sorted(g.terms.items()):
        assert not any(powers[3:])
        expansion[str(powers[0])].append({"d":powers[1],"h":powers[2],"coefficient":str(coef)})
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    if sys.platform!="darwin":
        peak *=1024
    report = {"status":"EXACT_EXPANSION_ONLY","formula":"ninefold marked lower deficit on y=1,u=1/2-hd,v=1-h,z=x+d",
              "domain":"0<=h<=1, d>=0, x>=0, x+(1+2h)d<=1",
              "polynomial_by_x_power":expansion,"process_cpu_seconds":round(time.process_time(),6),
              "peak_rss_bytes":peak,"source_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              "dependency_sha256":hashlib.sha256((HERE/"adjacent-two-type-check.py").read_bytes()).hexdigest(),
              "search_runs":0,"failed_process_runs":[]}
    (HERE/"symmetric-private-algebra.json").write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps(report))


if __name__=="__main__":
    main()
