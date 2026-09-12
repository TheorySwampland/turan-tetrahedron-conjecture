"""Exact fixed checks for the two cross-class distinct insertions."""

import time
START_WALL = time.monotonic()
import resource
resource.setrlimit(resource.RLIMIT_CPU, (2, 3))
import signal
def timeout(_signal, _frame):
    raise TimeoutError("Two-second process CPU guard")
signal.signal(signal.SIGXCPU, timeout)
from fractions import Fraction as F
from hashlib import sha256
import importlib.util
from itertools import combinations_with_replacement as multisets
import json
import os
from pathlib import Path
import sys
import traceback

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import template
SPEC = importlib.util.spec_from_file_location("fixed_two_insertions", HERE/"double-insertion-check.py")
BASE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(BASE)
MACRO = [0,0,0,1,1,1,2,2]
ADDED = {(0,1,6), (0,3,4)}
STATE = {"status": "INITIALIZING", "record": [], "failure": []}


def serial(value):
    if isinstance(value, F):
        return str(value)
    if isinstance(value, dict):
        return {str(k): serial(v) for k,v in value.items()}
    if isinstance(value, (tuple, list)):
        return [serial(v) for v in value]
    return value


def edge(*labels):
    return tuple(sorted(labels))


def clauses(old, added, n):
    out = set()
    for four in multisets(range(n), 4):
        faces = {four[:i]+four[i+1:] for i in range(4)}
        if faces <= old | added:
            available = faces & old
            assert available, (four, added)
            out.add(tuple(sorted(available)))
    return out


def pick(options, weights):
    return min(options, key=lambda e: (BASE.weight(e, weights), e))


def repair(weights):
    x,y,alpha,u,v,beta,z,gamma = weights
    old = BASE.baseline(MACRO)
    private_b = pick([edge(0,1,3),edge(1,3,6)], weights)
    private_c = pick([edge(0,1,4),edge(1,4,6)], weights)
    vb, vc, qedge = edge(0,3,6),edge(0,4,6),edge(3,4,6)
    options = [{private_b,private_c,qedge}, {vb,private_c},
               {vc,private_b}, {vb,vc}]
    costs = [sum(BASE.weight(e,weights) for e in option) for option in options]
    branch = min(range(4), key=lambda i: (costs[i], sorted(options[i])))
    deleted = set(options[branch])
    outside = [
        [edge(0,1,5),edge(0,5,6),edge(1,5,6)],
        [edge(3,4,7),edge(0,3,7),edge(0,4,7)],
        [edge(0,6,6),edge(1,6,6)],
        [edge(0,0,3),edge(0,0,4)],
    ]
    deleted |= {pick(row,weights) for row in outside}
    expected = {
        tuple(sorted([edge(0,1,3),vb,edge(1,3,6)])),
        tuple(sorted([edge(0,1,4),vc,edge(1,4,6)])),
        tuple(sorted([qedge,vb,vc])),
        *(tuple(sorted(row)) for row in outside),
    }
    assert clauses(old, ADDED, 8) == expected
    assert deleted <= old and all(set(c) & deleted for c in expected)
    q, V, m = y*min(x,z),x*z,min(u,v)
    k, ell = min(q,V),min(u*v,x*u,x*v)
    core_values = [u*v*z+(u+v)*q,u*V+v*q,v*V+u*q,(u+v)*V]
    assert costs == [6*a for a in core_values]
    core = (u+v)*k+min(u*v*z,max(V-q,0)*m)
    assert core == min(core_values)
    loss = 6*beta*k+6*gamma*ell+3*z*z*min(x,y)+3*x*x*m+6*core
    gain = 6*x*y*z+6*x*u*v
    assert loss == sum(BASE.weight(e,weights) for e in deleted)
    cert = BASE.certificate((old|ADDED)-deleted,weights)
    received = template.inspect(cert)
    before = template.score(BASE.certificate(old,weights))
    assert received["valid"] and received["K"]-before["K"] == gain-loss
    return {"weights":weights,"macro":MACRO,"added":sorted(ADDED),"deleted":sorted(deleted),
            "clause":sorted(expected),"core_cost_candidates":costs,"chosen_core_branch":branch,
            "q":q,"V":V,"k":k,"ell":ell,"core_loss":6*core,"loss":loss,"gain":gain,
            "delta_K":gain-loss,"baseline":before,"certificate":cert,"reception":received}


def single(weights, macro, added):
    old = BASE.baseline(macro)
    cc = clauses(old,{added},len(weights))
    seen,deleted = set(),set()
    for clause in sorted(cc):
        assert not seen & set(clause)
        seen |= set(clause)
        deleted.add(pick(clause,weights))
    cert = BASE.certificate((old|{added})-deleted,weights)
    received = template.inspect(cert)
    assert received["valid"] and len(weights)<=6
    return {"certificate":cert,"reception":received,"clause":sorted(cc)}


def positive_support(cert):
    indices = [i for i,w in enumerate(cert["weights"]) if w>0]
    index = {i:j for j,i in enumerate(indices)}
    reduced = {"weights":[cert["weights"][i] for i in indices],
               "edges":[[index[i] for i in e] for e in cert["edges"] if all(i in index for i in e)]}
    received = template.inspect(reduced)
    assert received["valid"] and len(indices)<=6
    return {"certificate":reduced,"reception":received}


def convex_certificate(weights, original):
    x,y,alpha,u,v,beta,z,gamma = weights
    ya,ub = y+alpha,u+beta
    assert ya>0 and ub>0
    Y0 = [x,0,ya,u,v,beta,z,gamma]
    Y1 = [x,ya,0,u,v,beta,z,gamma]
    U0 = [x,ya,0,0,v,ub,z,gamma]
    U1 = [x,ya,0,ub,v,0,z,gamma]
    zero_y,full_y,zero_u,full_u = [repair(w) for w in (Y0,Y1,U0,U1)]
    K = lambda row: row["reception"]["K"]
    assert K(original) <= F(alpha,ya)*K(zero_y)+F(y,ya)*K(full_y)
    assert K(full_y) <= F(beta,ub)*K(zero_u)+F(u,ub)*K(full_u)
    coefficients = [F(alpha,ya),F(y,ya)*F(beta,ub),F(y,ya)*F(u,ub)]
    assert sum(coefficients)==1 and min(coefficients)>=0
    leaves = [zero_y,zero_u,full_u]
    coarse = [
        single([x,ya,u,v,beta,z+gamma],[0,0,1,1,1,2],(0,2,3)),
        single([x,ya,v+ub,z,gamma],[0,0,1,2,2],(0,1,3)),
        positive_support(full_u["certificate"]),
    ]
    for leaf,reduced in zip(leaves,coarse):
        assert K(leaf)==K(reduced)
        assert reduced["reception"]["margin_9K_minus_5Q3"]<=0
    upper = sum(c*K(leaf) for c,leaf in zip(coefficients,leaves))
    assert K(original)<=upper<=F(5*sum(weights)**3,9)
    return {"intermediate_y_full":full_y,"coefficients":coefficients,"leaf":leaves,
            "reduced_leaf":coarse,"convex_upper_K":upper,
            "convex_slack":upper-K(original)}


def fine_fixture(name, weights, mapping):
    grouped = [sum(w for w,g in zip(weights,mapping) if g==i) for i in range(8)]
    row = repair(grouped)
    fine_macro = [MACRO[g] for g in mapping]
    old = BASE.baseline(fine_macro)
    added = {tuple(sorted(next(i for i,g in enumerate(mapping) if g==v) for v in e)) for e in ADDED}
    assert all(mapping.count(g)==1 for g in (0,1,3,4,6))
    coarse_edges = {tuple(e) for e in row["certificate"]["edges"]}
    edges = {e for e in multisets(range(len(weights)),3)
             if tuple(sorted(mapping[i] for i in e)) in coarse_edges}
    cert = BASE.certificate(edges,weights)
    received = template.inspect(cert)
    assert received["valid"] and received["K"]==row["reception"]["K"]
    optimum = BASE.exact_repair(old,added,weights)
    assert optimum is not None and optimum["delta_K"]==row["delta_K"]
    row.update(name=name,fine_weights=weights,group_map=mapping,
               fine_certificate=cert,fine_reception=received,
               exact_repair=optimum,convex_certificate=convex_certificate(grouped,row))
    return row


def main():
    STATE.update(status="RUNNING",pre_run_load=os.getloadavg(),
                 source_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                 scope="Six named repair/convexity fixtures; no parameter campaign.")
    cases = [
        ("private_plus_BBC",[5,1,1,1,2,1,1,1],list(range(8))),
        ("shared_ab_e",[2,1,1,1,3,1,2,1],list(range(8))),
        ("shared_ac_e",[2,1,1,3,1,1,2,1],list(range(8))),
        ("both_shared_positive_change",[2,8,1,1,1,1,2,1],list(range(8))),
        ("core_tie",[3,1,2,1,2,1,1,2],list(range(8))),
        ("balanced_nonuniform_pullback",[2,1,1,2,1,2,1,2,2,1,3],
         [0,1,2,2,3,4,5,5,6,7,7]),
    ]
    for name,weights,mapping in cases:
        STATE["record"].append(fine_fixture(name,weights,mapping))
    assert {r["chosen_core_branch"] for r in STATE["record"]}==set(range(4))
    assert any(r["delta_K"]>0 for r in STATE["record"])
    assert all(r["fine_reception"]["margin_9K_minus_5Q3"]<0 for r in STATE["record"])
    STATE.update(status="PASS",dependency_sha256={
        name:sha256((HERE/name).read_bytes()).hexdigest() for name in
        ("double-insertion-check.py","template.py","six-label-complete.md",
         "distinct-insertion-frontier.md","distinct-insertion-frontier-review.md")})


if __name__=="__main__":
    try:
        main()
    except BaseException as error:
        STATE.update(status="FAILED")
        STATE["failure"].append({"error":repr(error),"traceback":traceback.format_exc()})
        raise
    finally:
        STATE.update(process_cpu_before_export=time.process_time(),
                     body_wall_before_export=time.monotonic()-START_WALL,
                     peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
                     resource_limits={"soft_cpu_seconds":2,"hard_cpu_seconds":3,
                                      "memory_bytes":200000000,"workers":1},
                     timing_scope="Process CPU through finally measurement; export and teardown follow. Imports before the main guard are outside its failure recorder.")
        assert STATE["peak_rss_bytes"]<=200_000_000
        (HERE/"cross-class-pair-insertion-result.json").write_text(json.dumps(serial(STATE),indent=2)+"\n")
        print(json.dumps({k:STATE[k] for k in ("status","process_cpu_before_export","peak_rss_bytes")}))
