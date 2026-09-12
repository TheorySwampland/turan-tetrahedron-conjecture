# Complete cover exclusion and conditioned variance

## Status

The strict counterexample objective remains open. The best verified limiting density is still \(5/9\). This continuation closes three further adjacent-pair two-type families: \(100/101\), \(001/110\), and \(010/101\). Eighteen of the twenty-eight pairs are now completely excluded at arbitrary support and nonnegative real weights.

The continuation also improves the single-missing-pair variance coefficient to two, identifies a precise obstruction to using that joint formula alone, and excludes every repeated-edge-only modification of the uniformly weighted cyclic baseline. The [previous report](residual-region-report.md) and the [entry](../ENTRY.md) retain the earlier state and the unchanged requirement for an exact legal construction with a strict ordinary blow-up improvement.

## Private cover closure

The [complete \(100/101\) theorem](../work/private-closure.md), with [independent review](../work/private-closure-review.md), resolves its last private-\(ab\) repair branch. Earlier strict completions and the transfer to \(001/101\) reduce this branch to core weights \(x,y,z>0\), type masses \(u,v\), and

\[
v\le z\le2v,\qquad x,y\le z.
\]

Adding \(a\to b\) and deleting its remaining blocked faces gives an actual one-missing-pair template \(L\), with

\[
F_*=F_L+3xy(2u-x),\qquad
(d_a,d_b,d_c)=(y+u+v,z,v).
\]

The joint variance theorem applied to these three fixed scores pays more than the entire completion loss. The remaining scalar expression is quadratic in \(u/v\); an exact discriminant factorization and two elementary square bounds prove strict positivity throughout its full domain. Thus the whole family is strictly below \(5/9\) when the three core weights are positive; zero core weights reduce to matching.

The primary and independent replay agree on five polynomial identities, 1,399 complete receiver templates, and 164,979 four-label multisets. These finite checks validate the formulas and implementation; the arbitrary-support theorem follows from the complete analytic case division.

## Alternating family closure

The [complete alternating theorem](../work/alternating-closure.md) proves the designated-arc target for

\[
M\to c,\qquad c\to I\to M\to P\to c,
\]

with arbitrary tournaments inside \(I,P\) and arbitrary cross directions. Let \(s,z\) be the endpoint weights, \(u,p\) the group masses, and \(s>p>0\). The target is

\[
S\ge\frac49N^3+3zp^2.
\]

The proof closes the previously competing mass regimes. At \(z\ge p/2\), earlier compression handles the smaller incoming group, while internal tournament stability supplies a quantitative bound for every larger incoming group. At \(z<p/2\), the one-pair variance theorem bounds the remaining incoming mass. A shift from the matching endpoint handles small incoming mass or large cross-flow. Otherwise the actual outgoing-group mean permits its atom comparison; a small-group polynomial identity or the dominant incoming-group certificate completes the argument.

The critical dominant-group estimate keeps internal score variance and pays an explicit penalty \(u(5u-9s)^2/45\). Its quartic certificates cover two complete nonnegative cones down to \(z=5p/12\). Positive quadratic forms, explicit squares, and nonnegative coefficient remainders certify those cones. The actual external-mean hypothesis is checked before minimizing over cross-flow. The separate small-group argument treats an infeasible formal negative flow by its actual four-label endpoint; no unrealizable optimizer is used as a template.

This closes \(001/110\) completely. The earlier independently checked strict reduction from \(010/101\) to \(001/110\) then closes that family as well. The [external assembly review](../work/alternating-closure-external-review.md) checks all branch hypotheses and the connection of the auxiliary certificates. No new template search is used for either exclusion.

## Stronger single-pair variance

For a template with exactly one missing pair, combine its endpoints into one part and keep every remaining label as a singleton. With total mass \(N>0\), part moment \(Q\), mean score \(\mu=(N^2-Q)/(2N)\), and variance \(V=\sum_iw_i(d_i-\mu)^2\), the [coefficient-two theorem](../work/pair-variance-coefficient.md) proves

\[
\boxed{\frac59N^3-F\ge\frac{3}{4N}(Q-N^2/3)^2+2V.}
\]

This improves the previous coefficient \(15/8\). In the mixed-heavy-part case, two valid variance estimates are used on different regions; they are never added. An independent program reconstructs all 117 terminal tetrahedra and verifies their 4,095 selected nonnegative quartic coefficients. A first attempted single-bound certificate has an exact negative scalar value and is retained as an obstruction to that shortcut; the completed two-bound proof covers the full domain separately.

For a designated missing endpoint of weight \(s\), outgoing score \(p<s\), other endpoint weight \(z>0\), and incoming mass \(u\), the new global sufficient region is

\[
z\le\frac{2su}{3(s+u)}.
\]

This statement has no heavy-part restriction. The earlier coefficient-three bound remains stronger on its own at-most-one-heavy-part domain. Neither theorem is extended here to arbitrary missing matchings.

## Conditioning and its limit

The [two-endpoint conditioning argument](../work/pair-conditioned.md), with [independent review](../work/pair-conditioned-review.md), gives another arbitrary-cross region for the still-open \(001/111\) family:

\[
u\ge2(s-p),\qquad z\le5s/3.
\]

It keeps the exact endpoint score difference and the incoming-group mean simultaneously, avoiding double counting variance. A general four-group version also minimizes the joint moment and endpoint expression over the necessary mean interval determined by the group masses.

There is a concrete limit to this method. The legal one-missing-pair template with weights \((M,c,I,P)=(10,10,11,1)\), arcs \(c\to I\to M\), and all core labels pointing toward \(P\), has a positive true target gap \(6133/9\). Yet the coefficient-two joint formula, even using its exact variance, falls short of the required correction by \(3893/96\). Replacing \(P\) by any tournament of mass one preserves a uniformly negative joint-formula gap and a uniformly positive true gap.

This actual arbitrary-support family rules out completing that fixed joint formula solely by improving lower bounds on its variance. It is already excluded by an earlier uniform-cross theorem. It is not a surviving counterexample candidate, and it does not obstruct a stronger bound retaining additional cubic information. Six exact identities and four constructed templates, covering 322 multisets, validate the recorded formulas and examples.

## Repeated insertion at multiple centers

The [general repair theorem](../work/multi-center.md) applies to any legal baseline when every newly inserted edge has a repeated label and all insertions must remain. Opposite inserted arcs make repair impossible. Otherwise, after forced reciprocal-arc deletions, each old distinct triple has at most one outgoing fan. A fan with two new arcs forces deletion of the triple; a fan with one new arc places it in exactly one old-arc star. Each star is repaired by deleting its common arc or all its associated triples. This gives an exact minimum-cost repair and a stored dual certificate for every feasible repeated-only insertion set, without an exponential hitting-set solver.

At the cyclic baseline with \(r\) unit-weight labels per macroclass, the resulting exact formula implies

\[
\Delta K\le-3\sum_{a\text{ active}}(z_a-1)^2\le0,
\]

where \(z_a\) counts the reverse targets of an active center. Thus no repeated-only insertion/deletion move of any size improves this fixed uniformly weighted baseline. The nonempty equality coalitions are exactly the \(r^3\) choices of one center per macroclass, each pointing to every own-class noncenter and to the chosen predecessor center. Their fixed edge relation compresses to six groups and remains excluded under arbitrary weight reoptimization.

A separate probe enumerated sixteen repair branches for three seven-label insertion patterns. Eight were already covered by the finite theorem; the other eight received twelve integer weight starts each. Ninety-five of the 96 starts reached a local optimum for single-unit transfers, and one reached its 100-step cap. No strict improvement occurred. An analytically derived positive-weight family improves the probe's best positive state but still has

\[
Q=3s,\qquad K=15s^3-6,\qquad 9K-5Q^3=-54
\quad(s\ge3).
\]

It approaches \(5/9\) from below. Nonuniform multiple-center patterns outside the proved equality reduction, and insertions of distinct-label edges, remain possible directions.

## Endpoint feasibility study

The [new study](../work/endpoint-feasibility.md) optimizes attainable endpoint row sums before constructing the remaining tournament arcs. At fixed positive integer weights, each endpoint's outgoing tail mass is a subset sum of the same tail atom weights. The actual-cubic, ordinary joint-variance, and single-pair joint-variance endpoint bounds are quadratic in the second row sum, with the same minimum location. Their maximum, including the additional row-independent bounds, is therefore minimized by the nearest eligible attainable row sums on either side of that location. Scanning all admissible first-row sums gives the exact stated envelope minimum under the selected mass and row filters for a fixed weight profile.

The corrected campaign uses total integer weight 720 and tournament supports seven through twelve. It completed 1,696 coarse profile requests and eight sweeps containing 7,413 prescribed positive weight-transfer proposals. After cache reuse, it evaluated 4,431 distinct profiles, of which 3,555 had eligible endpoint rows. None of the eligible profiles had a negative envelope. These finite sweeps do not exhaust weight space or establish local stationarity. No atom-cut, flow, rounding, or tail-optimization stage ran.

Independent review found that the original run incorrectly forced a sole heavy tail atom into the marked endpoint's outgoing set. The theorem justifies that forcing only when two individual atoms are heavy and the mark is one of them. The original normally completed run, which evaluated 4,432 distinct profiles under its extra restriction, is retained with an issue ledger. A separate corrected run repeated the same bounded campaign once; its adaptive path differs, so the two distinct-profile counts must not be added as a union size.

The [independent audit](../work/endpoint-feasibility-review.md) directly enumerates all 2,950 eligible mass pairs at the twelve retained profiles and checks twelve distinct actual diagnostic templates on 11,452 four-label multisets. It verifies all retained minima, exact scores, envelope values, and stated predicates; it reconciles aggregate stream counts without replaying the unsaved weight stream. At the six corrected retained minima, the actual-cubic endpoint term is positive while the coefficient-two pair endpoint term is negative. This identifies the active obstruction at those six points only. All six corrected diagnostic completions are also excluded by type compression, so none is a seed satisfying the full residual conjunction.

## Resource and validation

All six work groups are terminal within their local allocations. The table sums recorded CPU snapshots for the stated invocations; the underlying records distinguish total process readings from a preliminary interval measurement. Peak RSS is the largest recorded process value in each group, not simultaneous memory consumption.

| Work group | Recorded CPU seconds | Peak RSS bytes | Validation and limit |
| --- | --- | --- | --- |
| Coefficient-two proof | 0.667279 | 27,607,040 | Two certificate producers and one independent verifier; full rational cover checked. |
| Multiple-center insertion | 0.961936 | 37,978,112 | Repair calibration, bounded weight probe, and separate exact witness; one of 96 starts reached its iteration cap. |
| Complete \(100/101\) proof | 0.326882, plus 0.000979 preliminary interval | 23,134,208 | Primary and independent complete receiver passes; preliminary helper timer scope was not preserved. |
| Conditioned endpoints | 0.029083 | 22,740,992 | One exact identity and fixture invocation, with separate analytic and source review. |
| Complete alternating proof | 0.094771 | 22,626,304 | Four exact polynomial/certificate invocations and independent proof assembly review; no new template search. |
| Endpoint feasibility | 2.319382 | 35,176,448 | Two producers and two independent retained-state audits, including the original scope defect. |

These snapshots include process startup when recorded as total process CPU, but their final export and shutdown occur afterward. The private-cover preliminary interval is explicitly separate; the table is not an exact total of all investigation or tool overhead. Calibration is included in the corresponding producer and is not counted twice. The multiple-center and endpoint allocations were 10 and 40 aggregate CPU seconds respectively, each with a 200 MB memory cap and one worker; the alternating proof used a five-second allocation including its auxiliaries. No mathematical invocation in these six groups failed to execute. The first single-bound certificate's scalar obstruction, the nonuniform probe's iteration-capped start, and the endpoint run's scope defect remain recorded as distinct outcomes.

The final synthesis received a separate read-only review against all six work groups. Assembly checks parsed seventeen new JSON records and fifteen Python sources, matched all 135 recorded SHA-256 occurrences to 51 distinct retained files, and verified 296 local Markdown links across the fifty changed or new files. The independent private-cover replay's explicitly recorded temporary output is included in the hash check. No mathematical producer was rerun for these assembly checks.

## Remaining task

The ten unexcluded two-type pairs are

\[
001/100,\quad001/111,\quad010/111,\quad011/100,\quad011/101,
\]

\[
011/110,\quad011/111,\quad100/111,\quad101/110,\quad101/111.
\]

Families with three or more tail types and more general overlapping missing graphs remain outside these complete two-type exclusions. The global necessary conditions are unchanged: at least seven positive labels, at least four missing pairs on exactly seven positive labels, and primitive rational denominator at least twelve under the preceding finite-bound premises.

The original objective still requires a complete legal strict counterexample and its ordinary blow-up argument. The actual obstruction shows that the coefficient-two joint formula alone cannot finish the designated-arc target. Bounds retaining cubic information and repeated insertion with nonuniform weights or newly inserted distinct edges remain directions to investigate.
