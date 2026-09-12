# Multiple-center repeated insertion

Every repair that adds only repeated-label edges to a legal template has an exact decomposition into independent weighted star-cover problems. For the cyclic equality baseline this gives an explicit formula for arbitrarily many centers. Its main consequence is a complete fixed-uniform-weight obstruction: **no repeated-edge-only insertion and deletion move, of any size, improves the cyclic baseline**. The nonempty equality moves are classified below.

Nonuniform weights remain a distinct issue. A bounded probe of three specified seven-label families found no strict counterexample. A separately derived positive-weight family approaches \(5/9\) from below and has an exact deficit, rather than a numerical near-equality claim. The unrestricted research objective remains open.

## General repair theorem

Let \(E_0\) be any legal template under the full [four-label-multiset predicate](foundation.md), with fixed nonnegative weights. Let \(J\) be a set of absent repeated-label edges that must all remain after repair. Write \(a\to b\) for \(aab\). No new distinct-label edge is allowed in this theorem; any old edge may be deleted.

If \(J\) contains both \(a\to b\) and \(b\to a\), retaining it is impossible. Otherwise make the following forced deletions and groups.

* Delete every old arc opposite an arc in \(J\). The multiset \(aabb\) forces each such deletion.
* In the directed graph consisting of \(J\) and the remaining old arcs, examine every old distinct triple. If its outgoing fan consists of two new arcs, delete the triple. The corresponding \(aabc\) condition forces this deletion.
* If its outgoing fan consists of one new arc and one old arc \(h\), place the old triple in the spoke set \(T_h\). Its repair clause is exactly “delete \(h\) or delete this triple.”

There is at most one outgoing fan on any three labels: two possible centers would require opposite arcs between them. The graph after the forced reciprocal deletions has no opposite arcs. An old/old fan on an old triple is impossible because \(E_0\) was legal. Thus every old distinct triple enters at most one forced-deletion set or one spoke set.

Let \(R\) be the forced old-arc set, \(T\) the forced old-triple set, and \(c(e)\) the weighted numerator contribution of an old edge. The exact minimum deletion cost is

\[
\boxed{C(J)=\sum_{e\in R\cup T}c(e)
+\sum_{h:T_h\ne\varnothing}\min\left(c(h),\sum_{e\in T_h}c(e)\right).}
\]

Each star is repaired by deleting its common old arc or every spoke. The stars and forced edges have disjoint variables, so these choices attain the displayed lower bound. There are no omitted legality conditions: the opposite-arc and outgoing-fan conditions are covered, constant triples are absent, and the distinct-edge set only shrinks, so no new four-distinct-label tetrahedron appears.

This initially resembles a weighted bipartite vertex-cover problem, with old arcs on one side and old triples on the other. After forced reciprocal deletions, however, every triple vertex has degree at most one. No general flow solver is needed. The genuine interaction between centers happens earlier, when a forced reciprocal deletion removes another center's potential common arc.

An exact dual certificate is also immediate. For each star, allocate

\[
L_h=\min\left(c(h),\sum_{e\in T_h}c(e)\right)
\]

across its arc/spoke clauses, never allocating more than \(c(e)\) to a spoke. The total allocation is at most \(c(h)\). These are the weighted vertex-cover dual constraints, and the total allocation equals the chosen repair cost. The program stores these allocations together with the forced deletions. The argument holds for real weights; the implementation and stored certificates use exact integers.

## Cyclic specialization

Start from macrotypes \(AAB,BBC,CCA,ABC\), with cyclic direction \(A\to B\to C\to A\). Let \(I\) be the active centers, meaning the sources of inserted arcs. For each \(a\in I\), define:

* \(x_a\): the weight of \(a\).
* \(y_a\): the total weight of its selected internal targets in its own macroclass.
* \(z_a\): the total weight of its selected reverse targets in the predecessor macroclass.
* \(B_a\): the total weight of the successor macroclass.
* \(u_a\): the total weight of successor labels \(b\) with an inserted reverse arc \(b\to a\).

With no opposite pair of inserted internal arcs, the exact optimal change is

\[
\boxed{\Delta K=3\sum_{a\in I}\left[
x_a^2(y_a+z_a)-x_az_a^2
-x_a(B_a-u_a)\min\bigl(x_a,2(y_a+z_a)\bigr)
\right].}
\]

For real weights, the same expression is the change in the homogeneous density numerator.

The forced reciprocal and two-reverse-target face deletions at \(a\) have total cost \(3x_az_a^2\), as in the [same-center formula](double-insertion.md). They are disjoint across centers. A successor label \(b\) contributes a remaining repair star precisely when \(b\to a\) was not inserted. Its common edge costs \(3x_a^2w_b\), while all its spokes cost \(6x_a(y_a+z_a)w_b\). Summing over these labels gives the last term.

For completeness, no remaining spoke has already been forced away by another center. An \(AAB\) spoke forced by its \(B\) label would require a reverse insertion into the spoke's center, which would already remove the common arc. An \(ABC\) triple cannot have a two-new-arc fan: each label has only one missing reverse direction within such a triple. This is also consistent with the general unique-fan proof.

The term \(u_a\) measures the interaction between centers in different macroclasses. For example, reverse insertions \(a\to c\), \(b\to a\), with \(a\in A,b\in B,c\in C\), appear to share the spoke \(abc\). But \(b\to a\) already forces deletion of the old common arc \(a\to b\), so the first apparent clause disappears. The interaction is a forced-deletion discount, not a surviving shared-spoke cover problem.

If every active center lies in one macroclass, all \(u_a=0\). The optimum changes are exactly the sum of the individual same-center changes. Thus the earlier strict balanced-macroclass loss extends to arbitrarily many centers in one macroclass, at arbitrary positive weights, provided the inserted arcs themselves contain no opposite pair.

## Complete uniform obstruction

Now let every macroclass have \(r\) labels of weight one. For each active center, \(y_a,z_a,u_a\) are integer counts and \(y_a+z_a\ge1\). Therefore

\[
\frac{\Delta K}{3}
=\sum_{a\in I}(y_a+z_a-z_a^2-r+u_a).
\]

Each active center has \(y_a\le r-1\). Every contribution to \(\sum_{a\in I}u_a\) comes from an inserted reverse arc whose target is active, whereas \(\sum_{a\in I}z_a\) counts all inserted reverse arcs. Hence

\[
\sum_{a\in I}u_a\le\sum_{a\in I}z_a,
\qquad
\boxed{\Delta K\le-3\sum_{a\in I}(z_a-1)^2\le0.}
\]

This includes every number of repeated insertions and every old-edge deletion policy. A move that adds distinct-label edges is outside the theorem. Unequal label weights are outside this uniform conclusion, even when their macroclass totals are equal.

For nonempty \(J\), equality holds exactly when:

* Every active center has \(y_a=r-1\) and \(z_a=1\).
* Every reverse target is active.

The first condition gives all internal targets. Two active centers in one macroclass would then insert opposite internal arcs, which is impossible. The second condition forces activity around all three cyclic macroclasses. Thus exactly one center is chosen in each macroclass, and each reverses toward the chosen predecessor center while targeting every own-class noncenter.

There are \(r^3\) such equality coalitions relative to the fixed labeled baseline, each with exactly \(3r\) inserted arcs. Delete all old successor arcs at the three centers and retain every old distinct edge. This is legal and gives \(\Delta K=0\). Every other nonempty repeated-only coalition has strictly negative change, necessarily a multiple of three.

The equality family itself compresses to six groups: the three centers and the remaining labels in each macroclass. Its arbitrary-weight versions are therefore bounded by the established [six-label theorem](six-label-complete.md). Perturbing weights within this fixed equality edge relation does not evade the support bound.

## Seven-group probe

The exact formula permits a bounded test of configurations that do not compress to six groups by identical incidence. For each active center, the common/spoke comparison is independent of the particular surviving successor label. Consequently choosing one repair branch per active center covers an exact optimum at every weight vector. Enumerating all branch combinations is sufficient for the prescribed insertion pattern; the weight optimization within each branch remains heuristic.

Three patterns were fixed before execution. Labels are zero-based, and an arrow denotes a repeated insertion.

| Pattern | Macro map | Inserted arcs |
| --- | --- | --- |
| Same-class overlapping reverse targets | `0001222` | \(0\to1,2,4,5;\ 1\to2,5,6\) |
| Adjacent-center discount | `0001122` | \(0\to1,2,5;\ 3\to0,1,4\) |
| Three-center switch with an extra reverse target | `0001122` | \(0\to1,2,5;\ 3\to0,1,4;\ 5\to3,6\) |

These give respectively 4, 4, and 8 branch templates. All 16 passed the full receiver. Every possible pair merge was checked for exact pullback incidence, including repeated-label positions and forbidden constant images; no template had such a six-label quotient. Eight branch templates had at most three missing pairs and were excluded by the established [seven-label theorem for that range](seven-label-three-missing.md). The other eight were retained for the weight probe.

The authorized probe used \(Q=120\), twelve deterministic starts per retained branch, and at most 100 accepted unit-transfer steps per start. At each step it evaluated every available ordered transfer of one weight unit, accepting a best strictly improving move. Weights could reach zero. This is unit-transfer hill climbing, not continuous coordinate maximization or an exhaustive integer grid.

All 96 starts ran. Ninety-five ended with no improving unit transfer; one reached the 100-step cap. No CPU censorship occurred. Every retained branch found an overall best density of exactly \(5/9\) at a zero-weight boundary. No strict counterexample was found. Positive-weight incumbents are recorded separately; they cover visited ascent states and are not asserted to maximize the positive grid.

The best positive ascent state had weights \((3,1,36,4,36,4,36)\) in the third pattern's all-common branch, with \(K=959943\) and margin \(9K-5Q^3=-513\). The analytic family below improves this positive incumbent without a new search. This difference makes the heuristic limitation concrete.

## Positive family below the threshold

Use the third pattern and the common-edge repair at all three centers. For any integer \(s\ge3\), take

\[
(w_0,\ldots,w_6)=(1,1,s-2,1,s-1,1,s-1).
\]

All three macroclass totals equal \(s\), and the centers have weight one. Their \((y,z,u)\) values are respectively

\[
(s-1,1,1),\qquad(s-1,2,1),\qquad(s-1,1,1).
\]

The common branches are optimal. The three exact contributions to \(\Delta K\) are \(0,-6,0\). Therefore

\[
Q=3s,\qquad K=15s^3-6,\qquad 9K-5Q^3=-54,
\]

\[
\frac K{Q^3}=\frac59-\frac{2}{9s^3}<\frac59.
\]

At \(s=40\), the full positive seven-label certificate has weights \((1,1,38,1,39,1,39)\), \(Q=120\), \(K=959994\), and density \(53333/96000\). It is a legal family approaching the threshold from below, not a counterexample. The [witness record](multi-center-witness.json) stores complete certificates and repair data for \(s=3,4,40\), each passing the literal receiver.

## Verification and resource

[multi-center-check.py](multi-center-check.py) implements the general star decomposition, the exact dual allocation, the cyclic formula, branch construction, quotient screening, and the bounded integer probe. [multi-center-result.json](multi-center-result.json) retains all branch templates, seed starts and stops, exact incumbents, equality witnesses, and calibration counts.

The independent calibration enumerates every inserted-arc subset at the three-label cyclic baseline and a four-label split baseline, with both unit weights and a nonuniform positive weight vector. For each of 272 insertion-set/weight pairs, it derives clauses from every four-label multiset and enumerates every old-edge deletion subset directly. All optimum costs agree with the star theorem; 64 cases are infeasible because protected insertions oppose one another. This calculation does not use the oriented-fan reduction to establish its clauses.

Equality witnesses at \(r=1,2,3,10\) pass the full receiver and match their six-group scores. A separately delegated analytic and code audit checked the general star decomposition, dual lower bound, cyclic formula, uniform equality classification, and the positive family. It found no discrepancy. The general theorem is proved analytically; the calibration does not purport to enumerate all legal baselines or all insertion patterns.

Two mathematical invocations were completed, with no failed invocation or unrecorded pilot search:

| Invocation | Total process CPU seconds | Peak RSS bytes | Result |
| --- | ---: | ---: | --- |
| Exact calibration, branch construction, and 96-start probe | 0.921149 | 37,978,112 | Complete; one seed stopped at its iteration cap. |
| Deterministic positive-family witness check | 0.040787 | 27,082,752 | Complete; no search. |
| Aggregate | 0.961936 | 37,978,112 | Within 10 CPU seconds and 200 MB. |

The weight-search portion used 0.675502 process CPU seconds of its separately authorized five-second allocation. One worker ran at a time. The main invocation recorded load averages approximately 2.08, 2.57, and 2.96. The environment was CPython 3.14.6 on macOS 26.5.2 arm64, with no third-party dependency or native solver. `total_process_cpu_seconds` measures process CPU since process creation; the separate wall timer begins after imports.

Reproduce from the repository root:

```sh
UV_CACHE_DIR=/private/tmp/turan-multi-center-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-multi-center-pycache uv run --no-project python research/weighted-template-counterexample/work/multi-center-check.py --output /private/tmp/multi-center-recheck.json
UV_CACHE_DIR=/private/tmp/turan-multi-center-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-multi-center-pycache uv run --no-project python research/weighted-template-counterexample/work/multi-center-witness.py --output /private/tmp/multi-center-witness-recheck.json
```

Compare mathematical fields while ignoring process metadata. Search timing can censor a run on a slower machine, in which case the output retains the visited and completed branch counts and the actual stop reasons. Current SHA-256 hashes:

* `multi-center-check.py`: `63c235d7da29d262fca26397b44f8053d8102def05868c7396549f1d39362c7a`.
* `multi-center-result.json`: `5a34a520280152bfd0ebc666e744036c2781a5e74d5dc6e63f0efd7d99ca7cbc`.
* `multi-center-witness.py`: `12bb181e65bf67ded9d771f4320ff5555dd3bdd961f2644084b445d027f98857`.
* `multi-center-witness.json`: `b4476932cf3e0871cd3903673c07def757ca481f37370d3528572bc39e66ec89`.

The remaining repeated-insertion direction requires nonuniform weights and multiple centers in a configuration not covered by the six-label equality reduction or other existing support bounds. The three tested seven-label patterns remain only bounded probes; no global weighted exclusion for them is claimed here. Insertions of distinct-label edges lie outside the exact star theorem and remain a separate mechanism.
