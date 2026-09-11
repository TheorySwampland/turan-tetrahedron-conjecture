# Six-label completion and sink substitution

## Status

The full counterexample objective remains open on 2026-09-11. The best verified limiting density is still \(5/9\). This continuation proves that every admissible weighted template on at most six positive labels has density at most \(5/9\). It also excludes recursive sink substitutions with bases of at most five labels and strengthens the arbitrary-support tail-energy analysis. All these results have independent review.

The [entry](../ENTRY.md) and [statement](../input/statement.md) retain the original objective: a fully legal ordinary \(K_4^{(3)}\)-free construction with limiting density strictly above \(5/9\). The [previous overlap report](overlap-report.md) is a historical checkpoint.

## Six-label completion

**Every legal template on at most six positive labels has density at most \(5/9\), for arbitrary real weights.** The [complete argument](../work/six-label-complete.md) reduces the remaining cases to 5,057 fully edge-maximal classes. [Independent review](../work/six-label-complete-review.md) verifies every class and continuous certificate. There is no denominator bound or published finite extremal-number premise in this theorem.

The first step of this continuation proves the [five-missing-pair theorem](../work/six-label-five-missing.md). Among 145,978 classified classes, 132,749 admit a legal repeated-edge addition and are thereby bounded by the earlier four-missing theorem. The remaining 13,229 have independently checked convex-merge or ray certificates. Compact class and proof records occupy about 5.5 MB, with all deterministic matrix expansions regenerated during verification.

To cover all larger missing-pair counts, extend any legal template to a fully edge-maximal one; density cannot decrease at fixed nonnegative weights. A zero-outdegree vertex with a missing neighbor always permits another legal outgoing edge. This excludes fully maximal templates with eleven or more missing pairs on six labels. Exactly ten missing pairs force an incoming star. Full repeated-edge maximality then forces every cone triple and forbids every triple among the leaves, giving density

\[
3s(1-s)^2\le\frac49.
\]

Only missing counts six through nine remain for a finite classification:

| Missing pair count | Missing-graph type | Fully maximal labeled template | Isomorphism class |
| ---: | ---: | ---: | ---: |
| 6 | 21 | 13,873 | 4,515 |
| 7 | 24 | 1,359 | 515 |
| 8 | 24 | 83 | 25 |
| 9 | 21 | 4 | 2 |
| Total | 90 | 15,319 | 5,057 |

All orientations are covered by either the proved pruning criterion or explicit enumeration. Generic tetrahedron-deletion clauses produce every maximal distinct-edge set for each examined orientation. Testing all missing repeated edges then retains exactly the fully maximal templates. An independent enumeration has recovered every surviving mask, orbit, and screening count.

Every survivor has an independently checked continuous certificate: 613 convex merges and 4,444 rays, with 26,511 quadratic remainder occurrences. All stored rays have zero-one coordinates. The lower-dimensional boundary is the established five-label theorem. The eight compact class and bound files occupy only 386,168 bytes. The final independent replay regenerated every matrix from the density cubic and checked exact copositivity of 24,023 matrices after deduplication within each family. No class is unresolved or unaudited.

The [preliminary counting probe](../work/six-label-next-count.json) motivated this completion. Its eight-missing layer was partial; the complete enumeration supersedes that estimate. No finite weight search was needed in either six-label certificate phase, because every fully examined class obtained a certificate.

## Sink substitution

The [marked-sink theorem](../work/sink-template.md) covers a different construction route. If a designated class has no outgoing repeated edge, it can contain an internal \(K_4^{(3)}\)-free construction. Filling designated sinks \(I\) with constructions of densities \(d_i\) changes the density to

\[
F(E,w)+\sum_{i\in I}d_iw_i^3.
\]

The full multiplicity check proves legality. In particular, an internal edge together with an outside vertex would need an absent sink-sourced repeated edge to create a tetrahedron. Filling each sink with a balanced cyclic three-label template therefore gives a finite, explicitly checkable construction.

For every base with at most five labels and every designated sink set, the new independently verified inequality is

\[
F(E,w)+\frac59\sum_{i\in I}w_i^3\le\frac59.
\]

The proof classifies all 658 marked isomorphism classes and uses 96 convex transfers and 562 rays. Independent review checks all 1,898 remainders, reconstructs the classification in the opposite order, and validates 1,316 concrete finite substitutions. It also verifies induction at zero-weight boundaries and the one-label base case.

Consequently, arbitrary finite hierarchies built from these at-most-five-label bases by filling only designated sinks cannot exceed \(5/9\), provided their terminal constructions have density at most \(5/9\). Bases and weights may vary between nodes; the total support is unbounded. This excludes that recursive family without claiming a bound for all larger bases. It also gives the ordinary quantitative gap \(F\le(5/9)(1-\sum_{i\in I}w_i^3)\).

## Tail flow and energy

For arbitrary support with exactly two adjacent missing pairs, the [new type-energy inequalities](../work/adjacent-type-energy.md) couple incidence types, their moments, and directed flows. If type masses are \(h_\sigma\), second moments are \(Q_\sigma\), and \(A_{\sigma\rho}\) is the sum of \(w_iw_j\) over arcs from one type to another, then

\[
A_{\sigma\rho}+A_{\rho\sigma}=h_\sigma h_\rho,
\qquad
Q_\sigma Q_\rho\le A_{\sigma\rho}^2+A_{\rho\sigma}^2.
\]

The second inequality preserves information about indivisible label weights. If each type consists of one positive label, the flow must take one of its two endpoint values. Separate interval constraints incorrectly permit fractional splitting of that edge.

The note also proves target-weight, internal-tournament, and mixed score-energy inequalities and assembles them into an explicit necessary upper bound. An exact positive-core example passes the earlier incidence and conditional-Jensen constraints with relaxed value \(5/9+265789/144000000\). The new atom-flow and target-energy bounds both reject that false positive. Two analytic reviews and 476 exact orientation-weight checks passed. The whole adjacent-pair class remains open: these necessary constraints are not claimed to characterize all realizable aggregates or force the global density bound.

## Variable missing-graph search

The [new exchange search](../work/overlap-search.md) ran 48 restarts on seven through ten positive labels at denominator 3600. It changes the missing graph, jointly protects up to three proposed multiset edges, and solves the resulting local deletion problem exactly when its branch cap permits. Individual integer weight coordinates are optimized exactly.

The campaign completed 360,000 exchanges and 24,000 weight-coordinate maximizations. Of the exchanges, 359,005 had complete exact repairs, 972 protected sets were infeasible, and 23 were rejected at the node cap. Accepted states had four through forty missing pairs. All 96 saved candidates passed independent exact scoring and 42,000 full four-label-multiset checks.

No strict improvement was found. The best density is \(5/9\), including a distributed-support winner differing from the ordinary cyclic template. Direct reconstruction places that winner in the already understood complete multipartite FDF class; it is not presented as a new extremal construction. Exact local repairs do not make this a globally exhaustive search.

## Resource and remaining route

The five-missing producer used 66.87 CPU seconds and about 48 MB of resident memory; its independent work used 53.78 CPU seconds and about 122 MB. The counting probe used 10.004 CPU seconds. The final six-label producer used 21.74 CPU seconds and about 35 MB; its complete independent audit used 37.94 CPU seconds and about 78 MB. No certificate branch was left at a resource cutoff.

The sink producer and complete independent review together used about 2.56 CPU seconds, with peak memory about 42 MB. The exact tail-energy check used about 0.11 CPU seconds. The exchange campaign, its draft, prototype, and independent checks used approximately 49 CPU seconds in total. The draft's secondary-incumbent recording gap and the corrected final rerun are documented explicitly. No new native SAT solve was run.

Any counterexample template now requires at least seven positive-weight labels. Its primitive rational denominator must still be at least twelve, and its missing graph must still contain two pairs sharing a label. These necessary conditions do not establish that any surviving template exceeds \(5/9\).

The main surviving directions are larger finite templates, sink substitutions with larger bases, and the joint realizability and optimization of the tail-flow bounds. The finite bounds remain \(K_{10}\le552\) and \(K_{11}\le738\), with their previously documented ordinary finite-bound premises; twenty-four eleven-label residual profiles remain unresolved. Neither the restricted exclusions nor the failed searches settle the original counterexample objective.
