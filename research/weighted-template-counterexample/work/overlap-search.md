# Overlapping missing-graph exchange search

This campaign changes both the missing-pair graph and the distinct-edge set on seven through ten positive-weight labels. It follows the [overlap report](../output/overlap-report.md), whose proved matching and six-label exclusions do not settle this search domain. Every retained state has at least three missing pairs and a vertex incident with at least two of them, so this campaign is not another search with exactly two adjacent missing pairs.

The [program](overlap-search.py) works directly with full multiset templates and the [result](overlap-search-result.json) retains complete certificates, missing graphs, exact margins, restart counts, and resource measurements. It found no certified improvement over the unit's retained \(5/9\) construction.

## Exact joint exchange

Each state is a legal set \(M\) of repeated or distinct label triples. A proposed move may first drop selected edges, obtaining \(M_0\), and then protect a set \(P\) of one through three proposed edges. Some pair-state changes can produce an empty protected set. Let \(U=M_0\cup P\).

The program considers the complete reduced collection of forbidden clauses:

* The two opposite repeated edges on each \(aabb\).
* The three edges \(aab,aac,abc\) on each \(aabc\).
* The four distinct-label faces on each \(abcd\).

The remaining multiplicity patterns have an absent \(aaa\) face. A clause is initially violated precisely when all its edges belong to \(U\). For each such clause \(C\), deletion must hit \(C\setminus P\). If this set is empty, the protected proposal is infeasible and rejected. The violations are collected from the **joint union**, so the method includes clauses completed by several additions together.

**Proposition.** The minimum-weight hitting set of these deletion clauses gives a maximum-score legal subset of \(U\) that contains all protected edges.

**Proof.** Every initially violated clause must lose an unprotected edge. Conversely, hitting every such clause suffices because deletion cannot complete another forbidden clause. The exact score loss is the sum of the weights of the distinct deleted edges, regardless of how many clauses each repairs. Thus minimizing that loss maximizes the score within the stated protected union. ∎

This is an exact local exchange optimization. It does not compute the globally best distinct-edge set for every possible orientation, nor the globally best template. In particular, deletions may remove repeated edges as well as distinct edges, so the resulting missing graph can change.

The hitting-set solver removes duplicate clauses and clauses containing another clause. A greedy cover supplies a feasible upper bound. Branching on a shortest remaining clause exhausts its possible deleted edges; a collection of pairwise disjoint clauses supplies a valid lower bound by summing their minimum edge costs. Costs are the exact integer contributions \(3z_a^2z_b\) and \(6z_az_bz_c\).

Each call has a 400-node limit. If the limit interrupts the branch search, the entire exchange is rejected and the old state is retained. A capped call is never described as an exact optimum. The result reports caps separately from solved and infeasible calls.

## Move and weight

The three proposal modes have equal probability:

* Change the states of one, two, or three unordered pairs, allowing either arc direction or a missing pair. Existing selected pair edges are first removed; newly selected directions are protected jointly.
* Remove one selected repeated edge and propose a previously absent distinct triple containing its two labels. This tests the extra distinct-edge freedom released by deleting an orientation.
* Protect one, two, or three arbitrary absent multiset edges jointly.

Every legal proposal must retain the overlapping missing-graph condition. Periodic greedy addition of legal distinct triples maintains that condition because it changes no repeated edge. Three cooling cycles allow some exact-score decreases. Random ordering and acceptance use floating arithmetic only as a proposal mechanism; all scores and certificate comparisons remain exact integers.

Every sixteenth iteration maximizes the score over one integer mass-transfer coordinate, keeping the template fixed. The affected objective is a cubic polynomial. Exact interpolation and integer square-root bracketing find all needed endpoint and stationary-point neighbors, as in the [adjacent search](adjacent-search.md), now with a single cubic branch. This is a global maximum along that one integer coordinate; alternating coordinates and edge exchanges remains a global heuristic.

The denominator is \(Q=3600\). Each size has both a minimum integer weight of one and a distributed regime with minimum \(\lfloor3600/(12m)\rfloor\). All labels remain positive. The result preserves each restart's best template and its best template differing from an ordinary cyclic three-part blowup. It also preserves a separate best noncyclic template from the distributed regime. That classification checks the complete edge set, not merely its density or missing-degree sequence; “noncyclic” here is only a distinction from that one standard construction, not a novelty claim.

## Coverage and resource

The requested campaign has twelve restarts per size, with sizes \(7,8,9,10\) interleaved, and 8,000 iterations per restart. Initial states are perturbed cyclic blowups or greedy legal templates with equal or random weights. The first initialization can retain a split version of the known equality construction; the other initializations explore additional legal templates directly.

The recorded run checks a CPU budget of 38 seconds and a wall-clock budget of 60 seconds between blocks of sixteen iterations. These include its startup calibration. If a budget is reached, it records the partial restart and actual completed iteration count. The bounded exact repair limits the work inside each block; the reported measured resource values, rather than the configured limit alone, establish actual resource use. The program's default budgets are longer, so the explicit arguments below are part of the recorded campaign.

Reproduce from the repository root:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache uv run --no-project research/weighted-template-counterexample/work/overlap-search.py --steps 8000 --cpu-limit 38 --wall-limit 60
```

The result contains source SHA-256, command arguments, completed steps, exact repair node counts, caps, infeasible protected additions, acceptance counts, and the distribution of missing-pair counts among accepted exchanges. Proposal and acceptance counts include revisited states and are not distinct-state coverage. A 0.17-CPU-second startup prototype and a draft campaign of 21.170468 CPU seconds, 22.349180 wall seconds, and 31,686,656 bytes peak memory preceded this result. They are not counted as additional persistent evidence. The draft exposed a secondary-incumbent recording gap during review: rejected noncyclic proposals could be omitted when the current cyclic template had a higher score. Those unrecorded secondary proposals were not recovered or checked. The final run saves such proposals before the acceptance decision and was rerun from the corrected source.

## Result

All 48 restarts completed their 8,000 iterations, for 384,000 iteration slots, without a resource cutoff. The final run used 27.422431 CPU seconds, 28.431986 wall seconds, and 31,342,592 bytes of peak resident memory on the recorded macOS environment. The startup prototype, draft, final campaign, and independent computational checks together used approximately 49 CPU seconds, within the 65-second total allocation.

The counts reconcile exactly:

| Operation | Count |
| --- | ---: |
| Exact integer coordinate maximization | 24,000 |
| Exchange proposal | 360,000 |
| Exchange with exact repair completed | 359,005 |
| Infeasible protected set | 972 |
| Repair rejected at node cap | 23 |
| Accepted exchange | 148,037 |
| Repair search node, including capped calls | 464,479 |

Accepted states had between four and forty missing pairs, always with overlap. Thus the recorded state space actually changes the missing graph and reaches well beyond the previously searched adjacent-only class. The histogram counts repeated visits, and neither the histogram nor these totals supplies exhaustive coverage.

No saved certificate has a positive strict margin. The overall best is the familiar seven-label split cyclic construction with weights \((400,600,600,400,600,600,400)\), exact numerator \(K=25920000000\), and density \(5/9\).

| Support | Best saved density | Best density differing from the ordinary cyclic template |
| --- | --- | --- |
| 7 | \(5/9\) | \(4319999533/7776000000\) |
| 8 | \(5/9\) | \(5/9\) |
| 9 | \(1439999591/2592000000\) | \(1439999591/2592000000\) |
| 10 | \(1439999039/2592000000\) | \(1439999039/2592000000\) |

The separately retained distributed-support winner also has density \(5/9\). It has weights \((37,944,37,944,219,256,256,907)\), so every weight exceeds or equals its required floor 37. Its missing graph has parts \(\{0,2,4,7\},\{1,5\},\{3,6\}\), each of mass 1200, and its exact weighted outdegrees are all 1200. Direct reconstruction identifies its edge set as the complement of the FDF construction for that complete tripartite source. It is therefore within the already understood complete multipartite FDF class, despite differing from the ordinary cyclic three-part template. No new extremal construction is claimed.

Every individual incumbent includes its complete edge set, weights, missing pairs, and exact value of \(9K-5Q^3\), allowing direct reception without replaying the annealing search.

## Check

The startup calibration uses 80 random legal states on four and five labels with positive integer weights. It compares joint protected-edge repair against exhaustive deletion enumeration when the relevant deletion universe has at most twelve edges, yielding 79 such comparisons; one case exceeds that brute-force size limit. All 75 feasible repairs pass the independent full multiset receiver. All 80 integer coordinate maxima agree with exhaustive coordinate enumeration. These are implementation checks, not a repeated numerical campaign in an already excluded support class.

An independent reviewer verified the protected-union repair equivalence, including the case when several additions jointly complete a forbidden clause. The reviewer also checked clause dominance, both branch bounds, the node-cap rejection, and exact coordinate arithmetic. Four temporary fixtures separately exercised a jointly completed repeated-label clause, rejection at a zero node budget, an entirely protected three-edge clause, and protected opposite repeated edges.

After the final producer and result were frozen, independent review verified the source SHA-256 and all 96 saved primary and secondary certificates, covering 42,000 four-label multisets. Every certificate satisfies its stated positive-weight floor, total weight 3600, overlapping missing-graph condition, exact score, and reported strict margin. Both aggregate winners match their eligible per-run maxima. The review also independently reconstructed the ordinary cyclic recognizer and confirmed that all 48 secondary incumbents differ from that template. The actual calibration replay and final reception checks used approximately 0.20 CPU seconds. Final certificates are checked directly with [the unit receiver](template.py), which enumerates every four-label multiset rather than relying on the exchange solver's reduced constraints.

## Limitation

This search enlarges the variable missing graph and permits coordinated modifications of both repeated and distinct edges. Exact exchange repair and exact individual weight-coordinate optimization do not imply a global optimum. Capped exchanges are unexamined, the state space is not exhausted, and the denominator remains fixed. A failure to find \(9K>5Q^3\) is therefore evidence about the recorded campaign only.
