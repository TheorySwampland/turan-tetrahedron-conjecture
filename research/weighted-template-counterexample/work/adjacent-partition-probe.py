"""Search all partition-refined tail-energy bounds on at most three types."""

from __future__ import annotations

import argparse
from fractions import Fraction as F
import hashlib
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations
import json
from math import sqrt
from pathlib import Path
from random import Random
import resource
import time

HERE = Path(__file__).resolve().parent
SPEC = spec_from_file_location("partition_exact", HERE / "adjacent-flow-obstacle-check.py")
exact = module_from_spec(SPEC)
SPEC.loader.exec_module(exact)
PARTITIONS = {k: tuple(exact.partitions(range(k))) for k in (1, 2, 3)}


def zero_bound(h, q, flow):
    total = 0.0
    k = len(h)
    for i in range(k):
        mass, moment = h[i], q[i]
        other = [j for j in range(k) if j != i]
        outward = sum(flow[i][j] for j in other)
        external_mass = sum(h[j] for j in other)
        external_q = sum(q[j] for j in other)
        score_mass = (mass*mass-moment)/2 + outward
        cubic = max(moment*moment/mass, (3*mass*moment-mass**3)/2)
        internal = max(4*mass**3/9, cubic+3*(mass*mass-moment)**2/(4*mass))
        individual = sum(max(flow[i][j]**2/mass, h[j]*flow[i][j]-mass*(h[j]**2-q[j])/2) for j in other)
        external = max(outward*outward/mass,
                       external_mass*outward-mass*(external_mass**2-external_q)/2, individual)
        mixed = 3*max(0.0, outward*outward/external_mass-external_mass*moment) if external_mass else 0.0
        total += max(cubic+3*score_mass*score_mass/mass, internal+3*external+mixed)
    return total


def evaluate(types, masses, ratios, parameters):
    x, y, z = masses[:3]
    h = masses[3:]
    q = [a*a*r for a, r in zip(h, ratios)]
    k = len(h)
    flows = [[0.0]*k for _ in h]
    for p, (i, j) in zip(parameters, combinations(range(k), 2)):
        half = (1-sqrt(max(0.0, 2*ratios[i]*ratios[j]-1)))/2
        fraction = half*(p+1) if p < 0 else 1-half+half*p
        flows[i][j] = h[i]*h[j]*fraction
        flows[j][i] = h[i]*h[j]-flows[i][j]
    ell = [sum(w for j, w in enumerate((x, y, z)) if not sigma >> (2-j) & 1) for sigma in types]
    core_score = [sum(h[i] for i, sigma in enumerate(types) if sigma >> (2-j) & 1) for j in range(3)]
    core_score[1] += z
    core_r = (x+y+z)**3-3*y*z*(2*x+y+z)
    core_energy = sum(w*d*d for w, d in zip((x, y, z), core_score))
    repair = 6*min(x*y*z, min(x*y, x*z, y*z)*(h[types.index(5)] if 5 in types else 0))
    # Keep the original per-type core offset outside every fused partition.
    offset = sum(6*ell[i]*((h[i]**2-q[i])/2+sum(flows[i]))+3*h[i]*ell[i]**2 for i in range(k))
    values = []
    for partition in PARTITIONS[k]:
        mass = [sum(h[i] for i in block) for block in partition]
        moment = [sum(q[i] for i in block) for block in partition]
        transfer = [[sum(flows[i][j] for i in left for j in right) if a != b else 0.0
                     for b, right in enumerate(partition)] for a, left in enumerate(partition)]
        values.append(1-core_r-3*core_energy-repair-offset-zero_bound(mass, moment, transfer))
    return min(values), q, flows, values


def rationalize(row):
    types = tuple(row["types"])
    raw = [max(F(1, 10**9), F(value).limit_denominator(10**7)) for value in row["masses"]]
    masses = [value/sum(raw) for value in raw]
    ratios = [min(F(1), max(F(1, 10**9), F(v).limit_denominator(10**7))) for v in row["ratios"]]
    _, _, floats, _ = evaluate(types, row["masses"], row["ratios"], row["parameters"])
    fractions = {}
    for i, j in combinations(range(len(types)), 2):
        ratio = floats[i][j]/(row["masses"][3+i]*row["masses"][3+j])
        fractions[i, j] = min(F(1), max(F(0), F(ratio).limit_denominator(10**7)))
    # Rational rounding can put an atom inequality microscopically outside its
    # domain. Decrease a second moment to the exact boundary; then re-evaluate.
    for i, j in combinations(range(len(types)), 2):
        f = fractions[i, j]
        if ratios[i]*ratios[j] > f*f+(1-f)**2:
            ratios[j] = (f*f+(1-f)**2)/ratios[i]
    h = {sigma: masses[3+i] for i, sigma in enumerate(types)}
    q = {sigma: h[sigma]**2*ratios[i] for i, sigma in enumerate(types)}
    flow = {}
    for i, j in combinations(range(len(types)), 2):
        a, b = types[i], types[j]
        flow[a, b] = h[a]*h[b]*fractions[i, j]
        flow[b, a] = h[a]*h[b]-flow[a, b]
    return masses[:3], h, q, flow


def verify(core, h, q, flow):
    x, y, z = core
    assert min(core) > 0 and x+y+z+sum(h.values()) == 1
    assert all(0 < q[s] <= h[s]**2 for s in h)
    slack = {}
    for a, b in combinations(h, 2):
        assert flow[a, b] >= 0 and flow[b, a] >= 0
        assert flow[a, b]+flow[b, a] == h[a]*h[b]
        slack[a, b] = flow[a, b]**2+flow[b, a]**2-q[a]*q[b]
        assert slack[a, b] >= 0
    ell = {s: sum(core[i] for i in range(3) if not s >> (2-i) & 1) for s in h}
    p = [sum(h[s] for s in h if s >> (2-i) & 1) for i in range(3)]
    core_r = (x+y+z)**3-3*y*z*(2*x+y+z)
    core_energy = x*p[0]**2+y*(z+p[1])**2+z*p[2]**2
    repair = 6*min(x*y*z, min(x*y, x*z, y*z)*h.get(5, F(0)))
    partition = exact.partition_bounds(h, q, ell, flow)
    upper = [(part, 1-core_r-3*core_energy-repair-bound) for part, bound in partition]
    strongest = min(value for _, value in upper)
    # A simple exact heavy-atom realizability obstruction, when applicable.
    heavy_lower = {}
    for s in h:
        if q[s] > h[s]**2/2:
            # Find a rational strict lower bound on the unique atom >h/2.
            low, high = h[s]/2, h[s]
            for _ in range(36):
                middle = (low+high)/2
                if middle**2+(h[s]-middle)**2 < q[s]:
                    low = middle
                else:
                    high = middle
            heavy_lower[s] = low
    violated = []
    for a, b in combinations(heavy_lower, 2):
        if heavy_lower[a]*heavy_lower[b] >= max(flow[a, b], flow[b, a]):
            violated.append({"types": [a, b], "atom_mass_lower": [str(heavy_lower[a]), str(heavy_lower[b])],
                             "product_lower": str(heavy_lower[a]*heavy_lower[b]),
                             "largest_directional_flow": str(max(flow[a, b], flow[b, a]))})
    return {"core": list(map(str, core)), "h": {str(s): str(v) for s, v in h.items()},
            "Q": {str(s): str(v) for s, v in q.items()}, "ratios": {str(s): str(q[s]/h[s]**2) for s in h},
            "flow": {f"{a},{b}": str(v) for (a,b), v in flow.items()},
            "pair_atom_slack": {f"{a},{b}": str(v) for (a,b), v in slack.items()},
            "partition_upper": [{"partition": part, "upper": str(value), "margin": str(value-F(5,9))} for part,value in upper],
            "strongest_upper": str(strongest), "strongest_margin": str(strongest-F(5,9)),
            "positive_relaxation_gap": strongest > F(5,9), "heavy_atom_realizability_violation": violated}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cpu-seconds", type=float, default=22)
    parser.add_argument("--seed", type=int, default=963001)
    parser.add_argument("--output", type=Path, default=HERE / "adjacent-partition-probe-result.json")
    args = parser.parse_args()
    rng = Random(args.seed)
    started, wall0 = time.process_time(), time.monotonic()
    families = [s for k in (2,3) for s in combinations(range(8), k)]
    best = {}
    evaluations = restarts = 0
    while time.process_time()-started < args.cpu_seconds:
        types = families[restarts % len(families)]
        k = len(types)
        old = best.get(types)
        if old and rng.random() < .7:
            masses, ratios, parameters = [list(old[key]) for key in ("masses","ratios","parameters")]
        else:
            masses = [rng.random()**2+.001 for _ in range(3+k)]
            if restarts % 3 == 0:
                masses[:3] = [v*.02 for v in masses[:3]]
            masses = [v/sum(masses) for v in masses]
            ratios = [rng.choice((1.0,.5,1/3,.25,rng.random())) for _ in range(k)]
            parameters = [rng.choice((-1.0,1.0)) for _ in combinations(range(k),2)]
        value, _, _, _ = evaluate(types,masses,ratios,parameters)
        evaluations += 1
        for step in range(600):
            scale = .06*(.00001/.06)**((step % 300)/299)
            mm, rr, ff = masses[:], ratios[:], parameters[:]
            category = rng.randrange(5)
            if category < 3:
                i,j = rng.sample(range(3+k),2)
                change = max(.00001-mm[i], min(mm[j]-.00001, rng.uniform(-scale,scale)))
                mm[i] += change
                mm[j] -= change
            elif category == 3:
                i = rng.randrange(k)
                rr[i] = max(.00001,min(1.0,rr[i]+rng.uniform(-2*scale,2*scale)))
            else:
                i = rng.randrange(len(ff))
                ff[i] = max(-1.0,min(1.0,ff[i]+rng.uniform(-4*scale,4*scale)))
                if rng.random() < .04:
                    ff[i] *= -1
            proposal, _, _, _ = evaluate(types,mm,rr,ff)
            evaluations += 1
            if proposal > value:
                masses,ratios,parameters,value = mm,rr,ff,proposal
            if types not in best or value > best[types]["upper_value"]:
                best[types] = {"types":list(types),"masses":masses[:],"ratios":ratios[:],"parameters":parameters[:],"upper_value":value}
            if evaluations % 128 == 0 and time.process_time()-started >= args.cpu_seconds:
                break
        restarts += 1
    winners = sorted(best.values(), key=lambda r:r["upper_value"], reverse=True)
    exact_winners = [verify(*rationalize(row)) for row in winners[:16]]
    result = {"arguments":vars(args)|{"output":str(args.output)},"family_count":len(best),"restarts":restarts,"evaluations":evaluations,
              "floating_winners":winners[:16],"exact_winners":exact_winners,
              "positive_exact_count":sum(r["positive_relaxation_gap"] for r in exact_winners),
              "cpu_seconds":time.process_time()-started,"wall_seconds":time.monotonic()-wall0,
              "peak_rss_bytes":resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
              "source_sha256":{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in
                  (Path(__file__).resolve(),HERE/"adjacent-flow-obstacle-check.py",HERE/"adjacent-type-energy-check.py")}}
    args.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"families":len(best),"restarts":restarts,"evaluations":evaluations,"cpu_seconds":result["cpu_seconds"],
                      "positive_exact":result["positive_exact_count"],"best_float":winners[0]["upper_value"],
                      "best_exact":exact_winners[0]["strongest_upper"],"best_heavy_obstruction":exact_winners[0]["heavy_atom_realizability_violation"]},indent=2))


if __name__ == "__main__":
    main()
