"""Exact upper-flow face cone diagnostic with the endpoint feasibility retained."""
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path
import resource
import sys

dependency=Path(__file__).with_name("quantitative-pair-check.py")
spec=spec_from_file_location("triple_upper_poly",dependency)
module=module_from_spec(spec); spec.loader.exec_module(module)
P=module.Poly
a,b,c,d=(P.var(i) for i in range(4))
s=a+b; p=a; u=a+b+c; z=u+d; n=s+u+z+p
poly=9*(z+p)*(s**3+u**3+z**3+p**3+3*s*(z+p)**2+3*u*(s+p)**2-3*z*p*p)+27*z*z*(u+p)**2-4*(z+p)*n**3
result={"status":"exact cone coefficient diagnostic",
        "substitution":{"p":"a","s":"a+b","u":"a+b+c","z":"u+d"},
        "variable_order":["a","b","c","d","e","f"],
        "coefficient":[{"exponent":list(k),"coefficient":str(v)} for k,v in sorted(poly.c.items())],
        "negative_count":sum(v<0 for v in poly.c.values()),
        "source_sha256":sha256(Path(__file__).read_bytes()).hexdigest(),"dependency_sha256":sha256(dependency.read_bytes()).hexdigest(),
        "previous_process_cpu_seconds_before_export":[.023488,.023289,.026493,.028250]}
usage=resource.getrusage(resource.RUSAGE_SELF)
result["process_cpu_seconds_before_export"]=usage.ru_utime+usage.ru_stime
result["peak_rss_bytes"]=usage.ru_maxrss if sys.platform=="darwin" else usage.ru_maxrss*1024
assert result["process_cpu_seconds_before_export"]+.101520<5 and result["peak_rss_bytes"]<200_000_000
Path(__file__).with_name("triple-endpoint-upper-result.json").write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps({"coefficient_count":len(poly.c),"negative_count":result["negative_count"],
                  "negative":[x for x in result["coefficient"] if str(x["coefficient"]).startswith("-")],
                  "process_cpu_seconds_before_export":result["process_cpu_seconds_before_export"],"peak_rss_bytes":result["peak_rss_bytes"]}))
