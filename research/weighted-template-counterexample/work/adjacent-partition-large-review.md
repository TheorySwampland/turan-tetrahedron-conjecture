# Large partition review

## Scope

This review concerns the original moment bound \(I\), the full partition-refined adjacent-pair energy relaxation, and a search with five through eight positive tail types. It introduces no additional numerical search. An exact positive upper bound for this relaxation would require a separate realization argument before it could support an ordinary weighted-template counterexample.

## Lazy evaluation

For a feasible aggregate point \(v\), write

\[
F(v)=\min_{\mathcal P}U_{\mathcal P}(v).
\]

Suppose the incumbent value \(f\) was obtained by evaluating every partition at its point. During evaluation of a proposal \(w\), any one partition with \(U_{\mathcal P}(w)\le f\) proves \(F(w)\le f\). The proposal can therefore be rejected without evaluating further partitions. If every partition exceeds \(f\), then and only then can the proposal be accepted as a strict improvement, with its value equal to the minimum of all evaluated partition values.

Moving a previously active partition, the one-block partition, or the singleton partition to the front changes evaluation cost without changing this argument. The order must still contain every partition. A partition that rejects a proposal is a useful priority for a subsequent proposal, but need not be the rejected proposal's true minimizer. A partial minimum must never be stored as an accepted objective. An interrupted evaluation must be discarded unless it has already established rejection.

This is a valid pruning rule for the computed floating objective. Near a tie, floating rounding may change which proposals are accepted; exact reconstruction of saved points is still required. The pruning rule is not a global optimization certificate.

## Aggregate invariant

The original per-type core offset must be formed before merging types:

\[
C=\sum_\sigma\left[6\ell_\sigma\left(\frac{h_\sigma^2-Q_\sigma}{2}+\sum_{\rho\ne\sigma}A_{\sigma\rho}\right)+3h_\sigma\ell_\sigma^2\right].
\]

A partition block has mass \(h_B=\sum_{\sigma\in B}h_\sigma\), second moment \(Q_B=\sum_{\sigma\in B}Q_\sigma\), and only cross-block flow \(A_{BC}=\sum_{\sigma\in B,\rho\in C}A_{\sigma\rho}\). In particular, its second moment is not replaced by \(h_B^2\). The original core offset is added after evaluating the zero-offset aggregate energy bound. Partitions on coordinate indices must be translated consistently to the selected type labels.

Nonnegative complementary flows and all original pair-atom inequalities imply their aggregate versions:

\[
Q_BQ_C
\le\sum_{\sigma\in B,\rho\in C}\left(A_{\sigma\rho}^2+A_{\rho\sigma}^2\right)
\le A_{BC}^2+A_{CB}^2.
\]

Thus no further feasibility condition is needed merely because types are merged. These aggregate conditions remain weaker than realizability by actual weighted tail labels and orientations.

## Boundary embedding

Fix an old feasible point with positive masses. To add \(r\) absent types, choose \(0<\delta<1/r\) and put \(\lambda=1-r\delta\). Multiply every old core and tail mass by \(\lambda\), and every old second moment and flow by \(\lambda^2\). Give each new type mass \(\delta\) and moment \(\theta\delta^2\), where \(0<\theta\le1\). Choose a single direction for each pair involving a new type and assign the whole mass product to that direction. Positivity, normalization, complementary incidence, and pair-atom inequalities are then preserved.

For any enlarged partition, remove its new types and any empty blocks to obtain a partition of the old types. Blocks with a positive limiting mass converge to their old values by continuity. For a block of mass \(h\to0\), its moment is at most \(h^2\) and its outgoing flow is at most \(hH\), where \(H\) is the external mass. Thus terms such as \(Q^2/h\), \((h^2-Q)^2/h\), and \(A^2/h\) vanish. The corresponding energy contribution tends to zero. If instead a block has positive limiting mass but \(H\to0\), then \(A^2/H\le h^2H\to0\), so the mixed correction is continuous at that boundary as well.

The original core offset and the minimum repair penalty are continuous. Each old partition has at least one enlarged lift, and there are finitely many enlarged partitions. It follows that

\[
\lim_{\delta\to0^+}F(v_\delta)=F(v).
\]

This justifies using embedded small-support incumbents as seeds. It does not make a fixed positive mass floor equivalent to the boundary, and it does not imply that a heuristic campaign covers all feasible aggregates. Evaluators containing division by a type mass must use positive embeddings rather than evaluating a zero-mass type directly.

## Producer audit

The frozen producer implements the pruning invariant above. Its cached mass, moment, total outgoing flow, Jensen term, internal term, pooled external bound, and mixed correction depend only on the selected block and the current point. The remaining individual-target term depends on both blocks and is correctly evaluated for every target block in the current partition. Reordering an active or rejecting partition keeps the complete partition list intact. Neither a rejection nor a CPU-interrupted evaluation can update a saved incumbent.

The producer asserts positive normalized masses, legal moment ratios, and legal flow parameters for every point. Its initialization enforces the transfer floor before mutation, avoiding the positivity limitation disclosed for the earlier two/three-type producer.

Its calibration compares all \(52+203+877+4140=5272\) partition values, across one fixture of each size five through eight, with the frozen eager evaluator. The maximum recorded discrepancy is \(2.220446049250313\times10^{-16}\). It also tests lazy completion and rejection at thresholds on either side of the fully evaluated value. The independent replay additionally compared cached and eager values on all four saved floating incumbents.

## Exact replay

[The independent review script](adjacent-partition-large-review.py) recomputes the energy bound with a separate `Fraction` evaluator. It reconstructs each exact point from the saved floating coordinates, verifies all positivity, normalization, incidence, moment, and pair-atom constraints, and checks every saved field. Every partition is checked for valid coverage and uniqueness; the Bell-number counts ensure no partition is missing. All 5,272 exact upper bounds and margins reproduce, as do all four strongest values and the recorded heavy-atom checks.

| Positive type count | Partition count | Approximate exact margin over \(5/9\) |
| --- | --- | --- |
| 5 | 52 | \(-1.6400670619\times10^{-5}\) |
| 6 | 203 | \(-2.6571431975\times10^{-5}\) |
| 7 | 877 | \(-3.5936973571\times10^{-5}\) |
| 8 | 4,140 | \(-4.6661866114\times10^{-5}\) |

The exact margins and dependency hashes are retained in [the replay record](adjacent-partition-large-review-result.json). This independently verifies the four retained size winners; it does not certify every discarded proposal or recover the other per-support incumbents.

## Realization audit

All four retained points have \(Q_\sigma=h_\sigma^2\). Thus each positive type can be represented by one atom. For a pair of such types, the complementary-flow identity and pair-atom inequality give

\[
(A_{\sigma\rho}+A_{\rho\sigma})^2
\le A_{\sigma\rho}^2+A_{\rho\sigma}^2,
\]

so nonnegativity forces \(A_{\sigma\rho}A_{\rho\sigma}=0\). The tail tournament is therefore fixed by the exact flow data. In the singleton partition, the energy bound equals the actual energy of these atoms. Since every other partition remains a valid bound, the full partition minimum equals the density of the repaired template.

[The separate realization audit](adjacent-partition-large-review-template.py) imports no template checker. It reconstructs arcs from repeated edges, verifies their missing pairs and type bits against the aggregate data, checks every directed flow, and reconstructs the retained and deleted distinct edges. It independently sums the integer weighted density numerator and tests every four-label multiset directly. All four templates, with eight through eleven labels, are legal. Their 330, 495, 715, and 1,001 multiset checks total 2,541. Each exact density equals its saved complete-partition upper bound and remains strictly below \(5/9\). The complete audit result is [recorded separately](adjacent-partition-large-review-template.json).

## Counter and resource

All 93 possible supports with five through eight types received complete initial evaluations. The counters reconcile as 117 started restarts, 116 completed restarts, 117 complete initial points, and

\[
41944=13246+28697+1
\]

proposals, split into accepted proposals, lazy rejections, and one discarded CPU-interrupted proposal. The final partial restart contains 184 proposals, including that interruption. The producer performed 2,942,993 partition evaluations and fully evaluated 13,363 points.

| Process | CPU second | Peak memory |
| --- | --- | --- |
| Producer, including calibration and exact reconstruction | 22.123716 | 38,076,416 bytes |
| Producer's realization | 0.011980 | 34,324,480 bytes |
| Independent exact and cached/eager replay | 1.897254 | 43,728,896 bytes |
| Independent multiset and density replay | 0.013972 | 34,242,560 bytes |
| Separate counter and code inspection | 0.008714 | Not recorded |

These recorded processes total 24.055636 CPU seconds, within the local 45-CPU-second allocation. The independent replay and inspection account for 1.919940 CPU seconds, within their 10-second cap. The producer's numerical search accounts for 20.000010 CPU seconds. Neither independent review reran the numerical campaign.

The frozen producer SHA-256 is `bf3d7b02d99894966c2b970dc9ff2557b5331cb9fa7c580822f550441395053d`. Its result SHA-256 is `e0e3d9ca5cbcea74718f7bdb594f8299c2e1f6547e3634d06c7a14a4451f3f08`. Both independent audit records include the checked input and source hashes.
