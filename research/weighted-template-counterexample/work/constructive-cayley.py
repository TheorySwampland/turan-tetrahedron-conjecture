"""Joint orbit-edge SAT construction pilot; no dependency beyond native CaDiCaL.

Preflight and pilot are separate commands. The latter requires an independently
written source-audit PASS and refuses to overwrite any previous pilot result.
"""

from collections import Counter
import argparse
import hashlib
from itertools import combinations, combinations_with_replacement, product
import json
from math import gcd
from pathlib import Path
import resource
import subprocess
import sys
import time

from template import inspect

HERE = Path(__file__).resolve().parent
SEED = 2026091201
MEMORY_BYTES = 200_000_000


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def permutation(action, m=12):
    if action == "regular":
        return [(v + 1) % m for v in range(m)]
    if action == "four-cycle3" and m == 12:
        return [3 * (v // 3) + (v + 1) % 3 for v in range(m)]
    raise ValueError("unrecognized action")


def edge_orbit(edge, perm):
    orbit = {tuple(edge)}
    current = tuple(sorted(perm[v] for v in edge))
    while current not in orbit:
        orbit.add(current)
        current = tuple(sorted(perm[v] for v in current))
    return tuple(sorted(orbit))


def model(action, m=12):
    perm = permutation(action, m)
    available = [e for e in combinations_with_replacement(range(m), 3) if e[0] != e[2]]
    orbits = sorted({edge_orbit(e, perm) for e in available},
                    key=lambda o: (len(set(o[0])), o[0]))
    edge_id = {e: i for i, orbit in enumerate(orbits, 1) for e in orbit}
    arc = lambda a, b: edge_id[tuple(sorted((a, a, b)))]
    clauses = set()
    source_count = Counter()

    def add(identifiers, category):
        clauses.add(tuple(sorted({-i for i in identifiers})))
        source_count[category] += 1

    for a, b in combinations(range(m), 2):
        add([arc(a, b), arc(b, a)], "aabb")
    for a in range(m):
        for b, c in combinations([v for v in range(m) if v != a], 2):
            add([arc(a, b), arc(a, c), edge_id[tuple(sorted((a, b, c)))]], "aabc")
    for four in combinations(range(m), 4):
        add([edge_id[e] for e in combinations(four, 3)], "abcd")
    coefficients = [len(o) * (3 if len(set(o[0])) == 2 else 6) for o in orbits]
    return {"action": action, "m": m, "permutation": perm, "orbits": orbits,
            "edge_id": edge_id, "clauses": sorted(clauses),
            "coefficients": coefficients, "source_count": dict(source_count)}


def literal_formula(instance):
    """Producer cross-check. The separate audit independently repeats this."""
    edge_id = instance["edge_id"]
    result = set()
    for four in combinations_with_replacement(range(instance["m"]), 4):
        faces = {four[:i] + four[i+1:] for i in range(4)}
        if all(e in edge_id for e in faces):
            result.add(tuple(sorted({-edge_id[e] for e in faces})))
    return sorted(result)


def baseline(instance):
    """Known three-class equality, specified before any search is attempted."""
    edges = []
    for edge in instance["edge_id"]:
        a, b, c = sorted(v % 3 for v in edge)
        if a < b < c:
            edges.append(list(edge))
        elif a != c:
            repeated, other = (a, c) if a == b else (b, a)
            if (repeated + 1) % 3 == other:
                edges.append(list(edge))
    return {"weights": [1] * instance["m"], "edges": sorted(edges)}


def assignment(instance, candidate):
    edges = {tuple(e) for e in candidate["edges"]}
    values = [False]
    for orbit in instance["orbits"]:
        truth = [e in edges for e in orbit]
        assert len(set(truth)) == 1, "candidate fails group invariance"
        values.append(truth[0])
    return values


def clauses_hold(clauses, values):
    return all(any(values[abs(lit)] == (lit > 0) for lit in clause) for clause in clauses)


def weighted_upper_formula(weights, bound, offset=0):
    """sum weights[i]*missing_i <= bound, with missing_i = NOT edge_i.

    Forward weighted unary totalizer, as in the separately reviewed historical
    exact solver. Node records permit independent canonical-assignment checks.
    """
    next_var = offset + len(weights)
    clauses, merges = [], []
    if bound < 0:
        return [()], next_var, merges
    if bound >= sum(weights):
        return [], next_var, merges
    nodes = [[-(offset+i+1)] * min(w, bound+1) for i, w in enumerate(weights) if w]
    while len(nodes) > 1:
        following = []
        for k in range(0, len(nodes), 2):
            if k+1 == len(nodes):
                following.append(nodes[k])
                continue
            left, right = nodes[k:k+2]
            size = min(len(left) + len(right), bound+1)
            output = list(range(next_var+1, next_var+size+1))
            next_var += size
            for i in range(len(left)+1):
                for j in range(len(right)+1):
                    if 0 < i+j <= size:
                        clauses.append(tuple(([-left[i-1]] if i else [])
                                             + ([-right[j-1]] if j else [])
                                             + [output[i+j-1]]))
            merges.append((left, right, output))
            following.append(output)
        nodes = following
    clauses.append((-nodes[0][bound],))
    return clauses, next_var, merges


def canonical_extension(values, merges, nvar):
    values = values + [False] * (nvar+1-len(values))
    for left, right, output in merges:
        total = sum(values[abs(lit)] == (lit > 0) for lit in left+right)
        for threshold, var in enumerate(output, 1):
            values[var] = total >= threshold
    return values


def target_formula(instance):
    divisor = gcd(*instance["coefficients"])
    minimum_k = (5 * instance["m"]**3) // 9 + 1
    weights = [c // divisor for c in instance["coefficients"]]
    required = (minimum_k + divisor-1) // divisor
    objective, nvar, merges = weighted_upper_formula(weights, sum(weights)-required)
    return {"clauses": instance["clauses"] + objective, "variables": nvar,
            "merges": merges, "divisor": divisor,
            "minimum_k": minimum_k, "effective_minimum_k": required*divisor,
            "missing_bound": sum(weights)-required, "objective_clause_count": len(objective)}


def summary(instance):
    histogram = Counter((len(set(o[0])), len(o)) for o in instance["orbits"])
    return {"action": instance["action"], "m": instance["m"],
            "permutation": instance["permutation"],
            "edge_variables": len(instance["orbits"]),
            "orbit_histogram": [{"labels_in_edge": a, "orbit_size": b, "count": n}
                                for (a, b), n in sorted(histogram.items())],
            "objective_coefficients": instance["coefficients"],
            "objective_gcd": gcd(*instance["coefficients"]),
            "reduced_legality_clauses": len(instance["clauses"]),
            "source_constraint_count": instance["source_count"]}


def preflight():
    started = time.process_time()
    totalizer_checks = 0
    for weights in ([2, 3, 6], [3, 3], [2], [1, 2, 2, 4]):
        for bound in range(-1, sum(weights)+1):
            clauses, nvar, merges = weighted_upper_formula(weights, bound)
            for bits in product([False, True], repeat=len(weights)):
                extended = canonical_extension([False] + list(bits), merges, nvar)
                expected = sum(w for w, bit in zip(weights, bits) if not bit) <= bound
                assert clauses_hold(clauses, extended) == expected
                totalizer_checks += 1
    record = {"status": "PASS", "source_sha256": digest(__file__),
              "receiver_sha256": digest(HERE / "template.py"),
              "totalizer_assignment_checks": totalizer_checks, "action": []}
    for action in ("regular", "four-cycle3"):
        instance = model(action)
        assert instance["clauses"] == literal_formula(instance)
        candidate = baseline(instance)
        reception = inspect(candidate)
        assert reception["valid"] and reception["K"] == 960
        values = assignment(instance, candidate)
        assert clauses_hold(instance["clauses"], values)
        assert sum(c for c, bit in zip(instance["coefficients"], values[1:]) if bit) == 960
        formula = target_formula(instance)
        assert not clauses_hold(formula["clauses"], canonical_extension(values, formula["merges"], formula["variables"]))
        literal_path = HERE / ("constructive-cayley-" + action + "-control.json")
        literal_path.write_text(json.dumps(candidate, indent=2) + "\n")
        entry = summary(instance)
        entry.update({"baseline_file": literal_path.name, "baseline_sha256": digest(literal_path),
                      "baseline_reception": reception,
                      "target_minimum_k": formula["minimum_k"],
                      "target_effective_minimum_k": formula["effective_minimum_k"],
                      "target_cnf_variables": formula["variables"],
                      "target_cnf_clauses": len(formula["clauses"])})
        record["action"].append(entry)
    record["readiness"] = {
        "regular": "DO NOT RUN: K multiple 12 gives strict K>=972, exceeding the existing K<=969 bound.",
        "four-cycle3": "PROVISIONALLY READY: K>=963; existing count bound permits A=51,T=135. Independent audit required."}
    record["cpu_seconds"] = time.process_time() - started
    record["maximum_rss_bytes"] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    (HERE / "constructive-cayley-preflight.json").write_text(json.dumps(record, indent=2) + "\n")
    print(json.dumps({"status": "PASS", "action": [{k: v for k, v in r.items() if k != "objective_coefficients"} for r in record["action"]]}, indent=2))


def subprocess_limit(cpu_seconds):
    def set_limit():
        resource.setrlimit(resource.RLIMIT_CPU, (cpu_seconds, cpu_seconds))
        resource.setrlimit(resource.RLIMIT_FSIZE, (20_000_000, 20_000_000))
        # This macOS runtime rejects finite RLIMIT_RSS despite inherited infinity.
        # The parent enforces the combined-memory boundary by RSS polling.
    return set_limit


def measured_cpu():
    children = resource.getrusage(resource.RUSAGE_CHILDREN)
    return time.process_time() + children.ru_utime + children.ru_stime


def bounded_native(command, log_path, cpu_seconds, wall_seconds, budget_start):
    before = resource.getrusage(resource.RUSAGE_CHILDREN)
    started = time.monotonic()
    peak_rss = 0
    censor = None
    with log_path.open("w") as log:
        process = subprocess.Popen(command, stdout=log, stderr=subprocess.STDOUT,
                                   preexec_fn=subprocess_limit(cpu_seconds))
        while process.poll() is None:
            if time.monotonic() - started > wall_seconds:
                censor = "outer wall limit"
                process.kill()
                break
            try:
                usage = subprocess.run(["/bin/ps", "-o", "rss=,time=", "-p", str(process.pid)],
                                       text=True, capture_output=True, timeout=1)
                if usage.stdout.strip():
                    rss_text, cpu_text = usage.stdout.strip().split()
                    current = int(rss_text) * 1024
                    cpu_parts = [float(p) for p in cpu_text.split(":")]
            except (subprocess.TimeoutExpired, ValueError, OSError) as error:
                censor = "resource monitor exception: " + repr(error)
                process.kill()
                break
            if usage.stdout.strip():
                peak_rss = max(peak_rss, current)
                active_cpu = sum(part * 60**j for j, part in enumerate(reversed(cpu_parts)))
                if measured_cpu() - budget_start + active_cpu > 9.5:
                    censor = "aggregate CPU watchdog with 0.5 second reserve"
                    process.kill()
                    break
                own_peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
                if current + own_peak > MEMORY_BYTES:
                    censor = "combined producer/native RSS limit"
                    process.kill()
                    break
            try:
                process.wait(timeout=0.05)
            except subprocess.TimeoutExpired:
                pass
        returncode = process.wait()
    after = resource.getrusage(resource.RUSAGE_CHILDREN)
    return {"command": command, "returncode": returncode, "censor_reason": censor,
            "wall_seconds": time.monotonic()-started,
            "child_cpu_seconds_including_monitor": (after.ru_utime+after.ru_stime)-(before.ru_utime+before.ru_stime),
            "maximum_polled_rss_bytes": peak_rss,
            "maximum_child_rss_bytes": after.ru_maxrss,
            "native_cpu_limit_seconds": cpu_seconds, "outer_wall_limit_seconds": wall_seconds}


def pilot():
    path = HERE / "constructive-cayley-pilot-corrected.json"
    audit = json.loads((HERE / "constructive-cayley-audit.json").read_text())
    if (audit.get("status") != "PASS"
            or audit.get("producer_source_sha256") != digest(__file__)
            or audit.get("receiver_source_sha256") != digest(HERE / "template.py")):
        raise RuntimeError("independent audit PASS for this exact source is required")
    # Exclusive creation is the one-pilot reservation, including concurrent or
    # interrupted attempts. An exception leaves this marker for inspection.
    with path.open("x") as reserved:
        json.dump({"status": "PREPARING", "source_sha256": digest(__file__)}, reserved)
        reserved.write("\n")
    started = time.process_time()
    measured_start = measured_cpu()
    budget_start = measured_start
    instance = model("four-cycle3")
    formula = target_formula(instance)
    candidate = baseline(instance)
    baseline_reception = inspect(candidate)
    assert baseline_reception["valid"] and baseline_reception["K"] == 960
    cnf = HERE / "constructive-cayley-pilot-corrected.cnf"
    proof = HERE / "constructive-cayley-pilot-corrected.drat"
    with cnf.open("w") as stream:
        stream.write(f"p cnf {formula['variables']} {len(formula['clauses'])}\n")
        for clause in formula["clauses"]:
            stream.write(" ".join(map(str, clause)) + " 0\n")
    executable = "/opt/homebrew/bin/cadical"
    command = [executable, "--seed=" + str(SEED), "--sat", "-t", "6", str(cnf), str(proof)]
    record = {"status": "RUNNING", "action": summary(instance),
              "source_sha256": digest(__file__), "audit_sha256": digest(HERE / "constructive-cayley-audit.json"),
              "cnf_sha256": digest(cnf), "cnf_bytes": cnf.stat().st_size,
              "cnf_variables": formula["variables"], "cnf_clauses": len(formula["clauses"]),
              "effective_minimum_k": formula["effective_minimum_k"],
              "budget": {"total_cpu_seconds": 10, "combined_memory_bytes": MEMORY_BYTES, "solver_workers": 1,
                         "revised_route_allocation_cpu_seconds": 20,
                         "native_solver_cpu_seconds": 6, "native_checker_cpu_seconds": 1,
                         "aggregate_cpu_watchdog_seconds": 9.5,
                         "prior_setup_cpu_seconds": None,
                         "native_proof_file_bytes": 20_000_000},
              "seed": SEED, "solver_version": subprocess.check_output([executable, "--version"], text=True).strip(),
              "solver_binary_sha256": digest(executable),
              "python_version": sys.version, "baseline_reception": baseline_reception,
              "failed_launch_file": "constructive-cayley-pilot.json",
              "failed_launch_sha256": digest(HERE / "constructive-cayley-pilot.json"),
              "failed_launch_source_file": "constructive-cayley-launch-failed.py",
              "failed_launch_source_sha256": digest(HERE / "constructive-cayley-launch-failed.py"),
              "accounting_revision": "Before first native execution the root revised route accounting allocation from 10 to 20 CPU seconds because historical setup/diagnostic aggregate CPU was not retained. No numeric prior charge is inferred. This invocation keeps its own 10-CPU-second guard; native caps remain 6 plus optional 1.",
              "prior_resource_diagnostic_invocations": 2,
              "prior_resource_diagnostic_scope": "One isolated Python process tested CPU, file-size, and RSS limits; one ps process checked resource-monitor output format. Their CPU usage was not retained.",
              "command": command, "scope": "Joint choice of every orbit edge under the fixed diagonal C3 action; uniform twelve labels."}
    path.write_text(json.dumps(record, indent=2) + "\n")
    if measured_cpu()-budget_start >= 3:
        record["status"] = "PREPARATION_CPU_LIMIT"
        path.write_text(json.dumps(record, indent=2) + "\n")
        return
    record["solver"] = bounded_native(command, HERE / "constructive-cayley-pilot-corrected.log", 6, 7, budget_start)
    code = record["solver"]["returncode"]
    record["status"] = "SAT" if code == 10 else "UNSAT_UNCHECKED" if code == 20 else "UNKNOWN"
    if code == 10:
        log = (HERE / "constructive-cayley-pilot-corrected.log").read_text()
        literals = {int(x) for line in log.splitlines() if line.startswith("v ") for x in line.split()[1:]}
        chosen = [list(e) for i, orbit in enumerate(instance["orbits"], 1) if i in literals for e in orbit]
        actual = {"weights": [1]*12, "edges": sorted(chosen)}
        reception = inspect(actual)
        assert reception["valid"] and reception["K"] >= formula["effective_minimum_k"], reception
        assert reception["counterexample"]
        assert clauses_hold(instance["clauses"], assignment(instance, actual))
        retained = HERE / "constructive-cayley-candidate.json"
        retained.write_text(json.dumps(actual, indent=2) + "\n")
        record.update({"candidate_file": retained.name, "candidate_sha256": digest(retained), "candidate_reception": reception})
    elif code == 20 and measured_cpu()-budget_start <= 8.5:
        checker = str(Path.home() / ".local/bin/drat-trim")
        record["checker_binary_sha256"] = digest(checker)
        check_command = [checker, str(cnf), str(proof), "-t", "1"]
        record["proof_check"] = bounded_native(check_command, HERE / "constructive-cayley-pilot-corrected.check.log", 1, 2, budget_start)
        checked_log = (HERE / "constructive-cayley-pilot-corrected.check.log").read_text()
        if record["proof_check"]["returncode"] == 0 and "s VERIFIED" in checked_log:
            record["status"] = "UNSAT_VERIFIED"
    if proof.exists():
        record["proof_sha256"] = digest(proof)
        record["proof_bytes"] = proof.stat().st_size
        record["proof_complete"] = code == 20
    record["producer_cpu_seconds"] = time.process_time()-started
    record["total_measured_cpu_seconds"] = measured_cpu()-measured_start
    record["total_route_cpu_seconds"] = None
    record["maximum_producer_rss_bytes"] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    record["within_current_invocation_cpu_budget"] = record["total_measured_cpu_seconds"] <= 10
    record["combined_maximum_rss_upper_bytes"] = record["maximum_producer_rss_bytes"] + max(record["solver"]["maximum_child_rss_bytes"], record.get("proof_check", {}).get("maximum_child_rss_bytes", 0))
    record["within_measured_memory_budget"] = record["combined_maximum_rss_upper_bytes"] <= MEMORY_BYTES
    record["conclusion"] = ("Exact strict candidate retained; independent candidate verification required."
                            if code == 10 else "No improvement within this finite pilot; no unrestricted upper bound follows.")
    path.write_text(json.dumps(record, indent=2) + "\n")
    print(json.dumps({k: record[k] for k in ("status", "total_measured_cpu_seconds", "combined_maximum_rss_upper_bytes", "conclusion")}, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("preflight", "pilot"))
    args = parser.parse_args()
    preflight() if args.command == "preflight" else pilot()
