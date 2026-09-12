"""Fixed exact checks for internal insertions and common-pair distinct fans."""

import time
START_WALL = time.monotonic()
import resource
resource.setrlimit(resource.RLIMIT_CPU, (2, 3))
import signal
def timeout(_signum, _frame):
    raise TimeoutError("Two-second process CPU guard")
signal.signal(signal.SIGXCPU, timeout)
from fractions import Fraction as F
from hashlib import sha256
import importlib.util
from itertools import combinations, combinations_with_replacement
import json
import os
from pathlib import Path
import sys
import traceback

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import template
spec = importlib.util.spec_from_file_location("frozen_double_insertion", HERE/"double-insertion-check.py")
BASE = importlib.util.module_from_spec(spec)
spec.loader.exec_module(BASE)
STATE = {"status": "INITIALIZING", "attempt": [], "record": []}


def serial(value):
    if isinstance(value, F):
        return str(value)
    if isinstance(value, dict):
        return {str(k): serial(v) for k, v in value.items()}
    if isinstance(value, (tuple, list)):
        return [serial(v) for v in value]
    return value


def common_pair(weights, macro, internal, reverse, exact=True, verify_transfer=True):
    a, b = 0, 1
    lo, hi = (a, b) if weights[a] <= weights[b] else (b, a)
    aa, bb = weights[lo], weights[hi]
    y = sum(weights[i] for i in internal)
    z = sum(weights[i] for i in reverse)
    t = y+z
    successor = [i for i, m in enumerate(macro) if m == 1]
    B = sum(weights[i] for i in successor)
    old = BASE.baseline(macro)
    added = {tuple(sorted((a, b, i))) for i in internal+reverse}
    assert t > 0 and len(added) == len(internal)+len(reverse)
    if bb <= t:
        deleted = {tuple(sorted((a, b, x))) for x in successor}
        branch = "common"
    else:
        deleted = {tuple(sorted((lo, i, x))) for i in internal+reverse for x in successor}
        branch = "spoke"
    deleted |= {tuple(sorted((lo, c, d))) for c, d in combinations_with_replacement(reverse, 2)}
    assert deleted <= old and not (added & old)
    edges = (old | added)-deleted
    cert = BASE.certificate(edges, weights)
    receiver = template.inspect(cert)
    assert receiver["valid"]
    before = template.score(BASE.certificate(old, weights))
    delta = 6*aa*bb*t-6*aa*B*min(bb, t)-3*aa*z*z
    assert receiver["K"]-before["K"] == delta
    groups = [0 if i == a else 1 if i == b else
              (2 if i in internal else 3) if m == 0 else
              4 if m == 1 else (5 if i in reverse else 6)
              for i, m in enumerate(macro)]
    grouped_weights = [sum(w for w, group in zip(weights, groups) if group == j) for j in range(7)]
    grouped_old = BASE.baseline([0, 0, 0, 0, 1, 2, 2])
    grouped_new = {(0, 1, 2), (0, 1, 5)}
    grouped_deleted = ({(0, 1, 4)} if branch == "common" else
                       {tuple(sorted((lo, 2, 4))), tuple(sorted((lo, 4, 5)))})
    grouped_deleted.add((lo, 5, 5))
    grouped_edges = grouped_old | grouped_new
    grouped_edges -= grouped_deleted
    grouped_cert = BASE.certificate(grouped_edges, grouped_weights)
    grouped_receiver = template.inspect(grouped_cert)
    assert grouped_receiver["valid"] and grouped_receiver["K"] == receiver["K"]
    positions = 0
    for edge in combinations_with_replacement(range(len(weights)), 3):
        if edge[0] == edge[2]:
            continue
        image = tuple(sorted(groups[i] for i in edge))
        assert (edge in edges) == (image in grouped_edges)
        positions += 1
    result = {"weights": weights, "macro": macro, "internal": internal, "reverse": reverse,
        "branch": branch, "a": aa, "b": bb, "y": y, "z": z, "B": B,
        "added": sorted(added), "deleted": sorted(deleted), "delta_K": delta,
        "baseline": before, "certificate": cert, "reception": receiver,
        "grouped_certificate": grouped_cert, "grouped_reception": grouped_receiver,
        "pullback_positions": positions}
    if exact:
        optimal = BASE.exact_repair(old, added, weights)
        assert optimal is not None and optimal["delta_K"] == delta
        result["literal_minimum_repair"] = optimal
    if delta > 0 and verify_transfer:
        moved = grouped_weights.copy()
        amount = min(moved[3], moved[hi]-moved[lo])
        moved[lo] += amount
        moved[3] -= amount
        transferred = common_pair(moved, [0, 0, 0, 0, 1, 2, 2], [2], [5], exact=False, verify_transfer=False) if amount else None
        if transferred is None:
            transferred = {"delta_K": delta, "reception": grouped_receiver}
        assert transferred["delta_K"] >= delta
        # Stop after this single prescribed transfer: no optimization loop.
        terminal = {"weights": moved, "amount": amount,
                    "delta_K": transferred["delta_K"], "reception": transferred["reception"]}
        if moved[3] == 0:
            terminal["reason"] = "six_positive_groups"
            assert sum(w > 0 for w in moved) <= 6
        else:
            assert moved[0] == moved[1]
            terminal["reason"] = "equal_endpoint_repeated_fan_dominates"
            merged_weights = [moved[0]+moved[1], moved[2], moved[3], moved[4], moved[5], moved[6]]
            repeated, cert_rep = BASE.same_center([0, 0, 0, 1, 2, 2], merged_weights, [1], [4])
            assert repeated["delta_K"] == 2*transferred["delta_K"]
            assert repeated["reception"]["K"] > transferred["reception"]["K"]
            terminal["repeated_dominator"] = repeated
            terminal["repeated_certificate"] = cert_rep
        result["terminal_transfer"] = terminal
    return result


def internal_bound(name, weights, macro, added):
    old = BASE.baseline(macro)
    optimal = BASE.exact_repair(old, set(added), weights)
    assert optimal is not None
    deleted = {tuple(e) for e in optimal["deleted"]}
    edges = (old | set(added))-deleted
    cert = BASE.certificate(edges, weights)
    receiver = template.inspect(cert)
    assert receiver["valid"]
    totals = [sum(w for w, m in zip(weights, macro) if m == group) for group in range(3)]
    assert len(set(totals)) == 1
    bounds, pair_records = [], []
    for group in range(3):
        labels = [i for i, m in enumerate(macro) if m == group]
        successor = [i for i, m in enumerate(macro) if m == (group+1)%3]
        inserted = {e for e in added if all(macro[i] == group for i in e)}
        J = sum(BASE.weight(e, weights) for e in inserted)
        A, B = totals[group], totals[(group+1)%3]
        mu = min(weights[i] for i in labels)
        if not J:
            continue
        assert A > mu
        loss = 0
        for x in successor:
            pairs = {(i, j) for i, j in combinations_with_replacement(labels, 2)
                     if tuple(sorted((i, j, x))) in deleted}
            L = sum((1 if i == j else 2)*weights[i]*weights[j] for i, j in pairs)
            slack = 3*sum(weights[i]**3 for i, j in pairs if i == j)
            slack += 3*sum(weights[i]*weights[j]*(weights[i]+weights[j]) for i, j in pairs if i != j)
            assert J <= 3*A*L-slack <= 3*(A-mu)*L
            assert all(any(tuple(sorted(pair)) in pairs for pair in combinations(e, 2)) for e in inserted)
            pair_records.append({"class": group, "successor": x, "deleted_pairs": sorted(pairs),
                                 "L": L, "J": J, "explicit_slack": slack, "minimum_atom": mu})
            loss += 3*weights[x]*L
        assert loss >= F(B*J, A-mu)
        bounds.append(-F(mu*J, A-mu))
    assert optimal["delta_K"] <= sum(bounds) < 0
    return {"name": name, "weights": weights, "macro": macro, "added": added,
            "optimal_repair": optimal, "certificate": cert, "reception": receiver,
            "pair_cover": pair_records, "strict_change_upper_bound": sum(bounds)}


def cross_pair(name, weights):
    macro = [0,0,0,0,1,1,2,2]
    a, c, targets, successor = 0, 6, [1,2], [4,5]
    x, z = weights[a], weights[c]
    y, B = weights[1]+weights[2], weights[4]+weights[5]
    old = BASE.baseline(macro)
    added = {tuple(sorted((a,b,c))) for b in targets}
    if x*z <= min(x,z)*y:
        deleted = {tuple(sorted((a,c,v))) for v in successor}
        successor_branch = "common"
    else:
        fixed = a if x <= z else c
        deleted = {tuple(sorted((fixed,b,v))) for b in targets for v in successor}
        successor_branch = "spoke"
    if x <= y:
        deleted.add((a,c,c))
        reverse_branch = "common"
    else:
        deleted |= {(b,c,c) for b in targets}
        reverse_branch = "spoke"
    assert deleted <= old and not (old & added)
    edges = (old | added)-deleted
    cert = BASE.certificate(edges, weights)
    reception = template.inspect(cert)
    assert reception["valid"]
    before = template.score(BASE.certificate(old, weights))
    delta = 6*x*z*y-6*B*min(x*z,min(x,z)*y)-3*z*z*min(x,y)
    assert reception["K"]-before["K"] == delta
    optimal = BASE.exact_repair(old, added, weights)
    assert optimal is not None and optimal["delta_K"] == delta
    mapping = [0,1,1,2,3,3,4,5]
    ww = [sum(w for w,g in zip(weights,mapping) if g == j) for j in range(6)]
    coarse_old = BASE.baseline([0,0,0,1,2,2])
    coarse_added = {(0,1,4)}
    coarse_deleted = ({(0,3,4)} if successor_branch == "common" else
                      {(0,1,3)} if x <= z else {(1,3,4)})
    coarse_deleted.add((0,4,4) if reverse_branch == "common" else (1,4,4))
    coarse_edges = (coarse_old | coarse_added)-coarse_deleted
    coarse = BASE.certificate(coarse_edges, ww)
    received = template.inspect(coarse)
    assert received["valid"] and received["K"] == reception["K"]
    positions = 0
    for edge in combinations_with_replacement(range(len(weights)), 3):
        if edge[0] == edge[2]:
            continue
        assert (edge in edges) == (tuple(sorted(mapping[v] for v in edge)) in coarse_edges)
        positions += 1
    return {"name": name, "kind": "cross_class_pair", "weights": weights, "macro": macro,
            "a": x, "c": z, "y": y, "B": B, "added": sorted(added), "deleted": sorted(deleted),
            "successor_branch": successor_branch, "reverse_branch": reverse_branch,
            "delta_K": delta, "baseline": before, "certificate": cert, "reception": reception,
            "literal_minimum_repair": optimal, "grouped_certificate": coarse,
            "grouped_reception": received, "pullback_positions": positions}


def main():
    STATE.update(status="RUNNING", pre_run_load=os.getloadavg(),
                 scope="Seven named common-pair instances and two named internal coalitions; no search",
                 source_sha256=sha256(Path(__file__).read_bytes()).hexdigest())
    specs = [
        ("spoke_positive_to_six_groups", [1,4,1,1,1,1,1], [0,0,0,0,1,2,2], [2], [5]),
        ("common_positive_to_equal_endpoints", [1,2,2,2,1,1,1], [0,0,0,0,1,2,2], [2], [5]),
        ("branch_tie", [1,3,1,2,2,2,1], [0,0,0,0,1,2,2], [2], [5]),
        ("balanced_multiple_targets", [1,2,1,2,3,3,1,2,3], [0,0,0,0,1,1,2,2,2], [2], [6,7]),
        ("lighter_second_endpoint", [4,1,1,1,1,1,1,1,1], [0,0,0,0,1,1,2,2,2], [2], [6,7]),
    ]
    for name, weights, macro, internal, reverse in specs:
        row = common_pair(weights, macro, internal, reverse)
        row.update(name=name, kind="same_class_pair")
        STATE["record"].append(row)
    STATE["record"].extend([
        cross_pair("cross_pair_common", [2,1,2,1,2,2,1,3]),
        cross_pair("cross_pair_spoke", [5,1,1,1,1,1,2,1]),
    ])
    weights = [1,2,1,2,3,3,2,4]
    macro = [0,0,0,0,1,1,2,2]
    added = [(0,0,1), (1,1,2), (0,2,2), (0,1,2), (0,1,3), (0,2,3)]
    STATE["internal"] = [internal_bound("mixed_internal_repeats_and_distinct", weights, macro, added)]
    weights, macro = [1,2,3]*3, [0]*3+[1]*3+[2]*3
    added = []
    for a in (0, 3, 6):
        added.extend([(a,a,a+1), (a+1,a+1,a+2), (a,a+2,a+2), (a,a+1,a+2)])
    STATE["internal"].append(internal_bound("three_internal_cycles", weights, macro, added))
    # Every retained exact numerator remains strictly below the target.
    assert all(row["reception"]["margin_9K_minus_5Q3"] < 0 for row in STATE["record"]+STATE["internal"])
    STATE.update(status="PASS", dependency_sha256={
        name: sha256((HERE/name).read_bytes()).hexdigest() for name in
        ("double-insertion-check.py", "double-insertion.md", "template.py",
         "six-label-complete.md", "baseline-neighborhood.md")})


if __name__ == "__main__":
    try:
        main()
    except BaseException as error:
        STATE.update(status="FAILED", error=repr(error), traceback=traceback.format_exc())
        raise
    finally:
        STATE.update(process_cpu_before_export=time.process_time(),
                     body_wall_before_export=time.monotonic()-START_WALL,
                     peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
                     timing_scope="Process CPU through finally measurement; JSON export and teardown follow.",
                     resource_limits={"soft_cpu_seconds":2,"hard_cpu_seconds":3,"rss_bytes":200000000,"workers":1})
        assert STATE["peak_rss_bytes"] <= 200_000_000
        (HERE/"distinct-insertion-frontier-result.json").write_text(json.dumps(serial(STATE), indent=2)+"\n")
        print(json.dumps({key: STATE[key] for key in ("status","process_cpu_before_export","peak_rss_bytes")}))
