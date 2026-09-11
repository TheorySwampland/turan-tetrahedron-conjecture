# Recursive base and seven-label refinement

## Status

The full counterexample objective remains open on 2026-09-11. The best verified limiting density is still \(5/9\). This continuation extends the sink-substitution bound to bases on at most six labels, excludes seven-label templates with at most two missing pairs, and strengthens the continuous adjacent-pair relaxation by considering every partition of the tail types.

The [entry](../ENTRY.md) and [statement](../input/statement.md) retain the strict counterexample criterion. The [previous six-label report](six-label-report.md) records the complete ordinary six-label exclusion and remains a historical checkpoint. The results here have no finite-denominator restriction unless a search denominator is stated explicitly.

## Six-label recursive base

For every legal base on at most six labels and every designated sink set \(I\), the new bound is

\[
F(E,w)+\frac59\sum_{i\in I}w_i^3\le\frac59.
\]

The [proof](../work/sink-six.md) classifies every maximal template in the permitted alphabet: distinct edges are unrestricted subject to legality, while repeated edges sourced at designated sinks are forbidden. Incoming edges and missing pairs remain permitted. This differs from ordinary maximality, so the earlier six-label classification alone does not imply the result.

The orientation-first producer and the distinct-edge-first independent enumeration agree on every one of 90,078 canonical marked classes and every orbit size, representing 7,918,726 maximal labeled templates. Their exact continuous certificates comprise 4,893 convex transfers and 85,185 rays. The rays give 474,096 quadratic remainder occurrences, all independently checked; thirteen directions use a coordinate equal to two, while the others have zero-one coordinates. The boundary theorem is the earlier marked or ordinary theorem on at most five labels. The two compact producer records occupy about 9.1 MB.

By the established substitution lemma, a designated sink can contain an internal legal construction of density \(d_i\), changing the total density to \(F+\sum_{i\in I}d_iw_i^3\). The new inequality therefore excludes arbitrary finite hierarchies built from bases with at most six labels, provided filling occurs only at designated sinks and terminal densities are at most \(5/9\). The total support can be arbitrarily large, and bases and weights can vary throughout the hierarchy. It also gives the ordinary gap \(F\le(5/9)(1-\sum_{i\in I}w_i^3)\).

## Seven-label adjacent pair

Every seven-label template with exactly two adjacent missing pairs has density at most \(5/9\), for arbitrary nonnegative real weights. Together with the arbitrary-support matching theorem, this excludes every seven-label template with at most two missing pairs.

The [seven-label proof](../work/seven-label-adjacent.md) reduces all 524,288 orientations to 11,008 orientation classes under the fixed missing graph's automorphisms. Every possible eligible tetrahedron consists of the three core labels and one tail label. Their deletion clauses share the core triple and otherwise have private faces, giving a complete exact enumeration of all minimal repairs. This produces 1,496,960 maximal labeled distinct-edge templates and 31,340 classes.

Of those classes, 4,644 admit an explicitly checked missing-arc addition and are bounded by the matching theorem. The remaining 26,696 have 432 convex merges and 26,264 rays, using the complete ordinary six-label theorem on the boundary. All 91,145 quadratic remainders are independently checked; 633 accepted directions use a coordinate equal to two. The standalone reviewer reconstructs the classification and cubic remainders and imports neither producer code nor its arithmetic helpers. No direction pool is exhausted, and no class is unexamined. The compact class and bound records occupy about 2.4 MB.

This advances a specific seven-label family. It does not exclude all seven-label templates or prove the adjacent-pair bound at arbitrary support.

## Partition of tail types

The [new exact obstruction](../work/adjacent-flow-obstacle.md) shows that the previous assembled type-energy relaxation can exceed \(5/9\), even when its incidence, moments, and directed flows are jointly realizable with rational label weights. The excessive value arises from loose simultaneous energy estimates. Its realizing template has density well below \(5/9\).

Write a tail label's score as \(d_i=e_i+\ell_\sigma\), where \(e_i\) counts only tail neighbors and \(\ell_\sigma\) is its type's outgoing core mass. The exact core contribution is

\[
C=6\sum_\sigma\ell_\sigma
\left(\frac{h_\sigma^2-Q_\sigma}{2}+\sum_{\rho\ne\sigma}A_{\sigma\rho}\right)
+3\sum_\sigma h_\sigma\ell_\sigma^2.
\]

For each partition \(\Pi\) of the positive incidence types, aggregate their masses, second moments, and cross-block flows. Apply the existing energy bound \(B_U^{(0)}\) to each block with core offset zero. Then

\[
\sum_{\rm tail}w_i^3+3\sum_{\rm tail}w_id_i^2
\ge C+\max_\Pi\sum_{U\in\Pi}B_U^{(0)}(\Pi).
\]

The original singleton partition reproduces the earlier bound exactly. Thus the refinement never weakens it. Joining all types into one block recovers the tournament-energy bound for the entire tail while keeping its exact core contribution.

For the preserved two-type rational example, the old expression is

\[
\frac59+\frac{461403044357}{46080000000000},
\]

whereas the one-block expression is

\[
\frac59-\frac{752203}{320000000}.
\]

Independent analytic and implementation reviews pass. Exact checks cover every partition in 476 earlier actual orientation-weight fixtures and the new full ten-label realization. The note also proves the sole-type cases \(000\), \(111\), and every sole type with \(\ell\ge h/2\). The full optimization after partition refinement remains open.

## Recursive search

The [augmented sink search](../work/sink-search.md) explored bases on six through nine positive labels with one, two, or three designated sinks. It used 72 restarts and 432,000 iteration slots at denominator 3600: 396,000 joint exchanges and 36,000 exact augmented weight-coordinate maximizations. Among exchanges, 394,969 exact repairs completed, 1,010 protected sets were infeasible, and 21 proposals were rejected at the repair node cap.

The exact objective was \(A=9K+5\sum_{i\in I}z_i^3\), with strict test \(A>5Q^3\). No positive gap occurred. The best base had weights \((1,1,1198,1199,1200,1)\), one marked sink of weight one, and augmented gap \(-32395\). Its complete eight-label expansion has density

\[
\frac{46655993521}{83980800000}
=\frac59-\frac{6479}{83980800000}.
\]

All 72 saved bases and their independently reconstructed finite expansions passed full multiset checks and the exact identities \(Q'=3Q\), \(K'=3A\), and \(9K'-5(Q')^3=27(A-5Q^3)\). The distributed-support winner also remains below threshold. The winners place their marked sinks at their minimum allowed weights, so the internal-density bonus is too small to overcome the ordinary base deficit.

These are verified search incumbents, not global optima. The new theorem now covers the six-label bases in this campaign; larger marked bases remain open.

## Resource and frontier

The six-label marked producer used 31.70 CPU seconds for classification and 66.00 for certificates, with peak memory about 195 MB. Its independent classification used 22.60 CPU seconds. An initial certificate replay reached a 95-CPU-second cap after completing all one-sink classes. A separately allocated optimized replay reached its 60-second cap after saving complete checks for one and two sinks. A final resume checked only the other families in 4.22 CPU seconds, within an additional 15-second allocation. Their disjoint union covers the entire theorem. Both terminated runs, completed-family checkpoints, and the final assembly are retained. The optimized run's completed-family checkpoint observed 315 MB of peak memory; its final process peak was not returned. The [review note](../work/sink-six-review.md) distinguishes measured costs from capped-run observations.

The seven-label producer used 3.77 CPU seconds for classification, 5.59 for its preliminary pilots, and 28.15 for all certificates, with peak memory about 169 MB. Its [independent review](../work/seven-label-adjacent-review.md) used about 22 CPU seconds including arithmetic fixtures and reconciliation, with peak memory about 105 MB. The sink search and audit used approximately 19.62 CPU seconds. The flow proposal search used 14.00 CPU seconds, followed by short exact checks. No new native SAT solve was run.

Any counterexample template still needs at least seven positive-weight labels, a missing graph containing adjacent pairs, and primitive rational denominator at least twelve when the weights are rational. The denominator conclusion retains the finite-bound premises documented in the earlier reports. If a counterexample has exactly seven positive labels, it now needs at least three missing pairs. A finite hierarchy using only designated-sink fillings and terminal densities at most \(5/9\) needs a base with at least seven labels somewhere to yield a counterexample.

The next structural issue is whether partition refinement suffices for the arbitrary-support adjacent-pair class, or whether further compatible score information is needed. Larger marked bases and seven-label missing graphs with at least three edges also remain possible. The earlier twenty-four eleven-label residual profiles remain unresolved. None of these surviving directions is presently a counterexample.
