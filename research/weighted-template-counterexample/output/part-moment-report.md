# Private repair and part moment

## Status

The strict counterexample objective remains open on 2026-09-12. The entire arbitrary-support \(001/101\) adjacent-pair family is now excluded, raising the complete two-type exclusions from fourteen to **fifteen of twenty-eight**. The best verified limiting density remains \(5/9\).

The continuation also proves two quantitative missing-pair regions, a sharp sufficient rule for merging labels of the same tail type, and additional arbitrary-support regions for \(001/110\). New actual-tournament searches produced no counterexample. Their saved points are all excluded by the accompanying analytic bounds.

The [entry](../ENTRY.md) retains the complete objective, including exact legality and the ordinary blow-up connection. The [preceding report](arc-report.md) records the source-family exclusion, local three-cycle neighborhood, and earlier designated-arc campaign. The present results are partial exclusions and method improvements; they do not prove the unrestricted conjecture.

## Full private-family exclusion

The [private-tail theorem](../work/private-tail-bound.md), with [independent proof and implementation review](../work/private-tail-review.md), proves the density bound for every adjacent-pair template whose positive tail types lie in \(\{001,101\}\). It allows arbitrary tail support, all internal and cross directions, and arbitrary nonnegative real weights. Positive weights on all three core labels imply strict density below \(5/9\).

Write the core weights as \(x,y,z\) and the two tail masses as \(u,v\). Safe edge additions already close every repair cover except a unique private \(bc\) cover. Strict optimality of that cover forces \(x>\max(y,z)\) and \(x>v>0\). A further completion closes \(y>2z\), leaving \(0<y\le2z\).

The proof retains the actual tournament \(T\) induced by \(a\) and the entire tail. With \(r=x+u+v\), tail second moment \(q\), and tournament energy \(S_T\), its exact extension is

\[
F_{bc}=r^3-S_T+3K,
\]

\[
K=y^2z+2xyz+(u+v)z^2+2(u+v)xz+2uyz+2vxy+qy.
\]

The established optimal stability inequality

\[
S_T\ge\frac49r^3+
\frac{5}{4r}\left(x^2+q-\frac{r^2}{3}\right)^2
\]

allows the moment tilt \(3qy\) to be handled by completing a square. After normalization by \(v\), the remaining polynomial is strictly positive in two cases according to the sign of one mixed coefficient. Each case reduces to explicit positive squares and affine endpoint comparisons. The proof does not need to realize the square's minimizing moment or impose the earlier upper bound \(x<2v\).

The exact check and independent replay both verify nine polynomial identities and 16,484 legal templates, covering 3,356,275 four-label multisets. The retained five-label diagnostic explains why the weaker marked bound alone was insufficient, despite using an actual tail. The full moment-stability argument closes that gap for the entire family.

## Quantitative missing-pair region

For a template with only the missing pair \(\{M,c\}\), let the endpoint weights be \(s,z>0\), and let the outgoing score of \(M\) be \(p<s\). Treat the missing pair as one part of mass \(s+z\); every other label is a singleton part. The [small-part-moment theorem](../work/quantitative-pair.md) proves

\[
Q_{\rm part}\le\frac{N^2}{3}
\quad\Longrightarrow\quad
\frac59N^3-F>3z(s-p)^2.
\]

The proof conditions the score energy on \(M\). When \(s\) is no larger than the mean score, elementary moment and variance bounds suffice. When \(s\) exceeds the mean, retaining the paired part in the cubic-moment estimate gives the additional positive term needed after completing a square. Both branches cover arbitrary finite support.

For a designated arc \(M\to c\) in a complete tournament, keep \(p=d_T(M)-z\), the outgoing score after deleting that arc. Then \(Q_{\rm part}=Q_T+2sz\), and the exact inverse-split comparison gives

\[
Q_T+2sz\le\frac{N^2}{3}
\quad\Longrightarrow\quad
S_T>\frac49N^3+3zp^2
\qquad(s,z>0,\ 0\le p<s).
\]

A separate [incoming-variance theorem](../work/quantitative-pair-incoming.md) extends the sufficient region beyond small part moment. Put \(u=N-s-z-p\). If at most one part exceeds \(N/3\), then

\[
\frac59N^3-F\ge
\frac{3su}{s+u}(s-p)^2+
\frac{3}{4N}\left(Q_{\rm part}-\frac{N^2}{3}\right)^2.
\]

Thus \(z\le su/(s+u)\) also proves the strict target. This uses the fact that every incoming label has full outgoing score at least \(s\). It counts \(s+z\) as one part, rather than counting the endpoints separately.

Two exact relaxation obstructions explain what still fails in the scalar approach. One asks a single tail atom to split its mass between incoming and outgoing rows. The other satisfies that row's moment capacity but assigns an incoming label a score below \(s\). Neither is an actual counterexample; both identify constraints that a stronger continuous relaxation must retain.

## Compression within a type

The [compression theorem](../work/type-compression.md), with [independent review](../work/type-compression-review.md), applies to arbitrary adjacent-pair tail supports. Let \(t\) be total tail mass, and let \(L_\sigma\) be the sum of core weights at the zero bits of type \(\sigma\), namely the core mass to which that type sends arcs.

If \(2L_\sigma\ge t\), all labels of type \(\sigma\) can be merged to a single surviving label without lowering the optimally repaired numerator. Every merge of two positive labels strictly improves it. The proof keeps all type masses fixed, so the optimal repair cost remains constant. An exact cubic interpolation identity supplies the endpoint comparison.

If at most four types are positive and every one satisfies this condition, compression leaves at most seven positive labels with at most two missing pairs. The existing seven-label theorem then excludes a counterexample. This adds a condition across many type supports, without increasing the count of wholly excluded pairs.

The constant \(1/2\) in \(L_\sigma\ge t/2\) is sharp for this uniform compression rule. A legal template with weights \((2,2,2;13,1)\) and sole tail type \(000\) has numerator \(3639\), while either within-type endpoint merge has numerator \(3600\). Its density is below \(5/9\). The retained check validates 2,560 interpolation identities and 294 strict compression steps, alongside full repeated-label legality.

## Alternating-group region

For \(001/110\), the collapsed tournament has incidence

\[
c\to I\to M\to P\to c,
\]

with masses \(z,u,s,p\). The [alternating-group result](../work/alternating-group-bound.md), with [independent analytic review](../work/alternating-group-review.md), proves the target for arbitrary support and arbitrary cross directions whenever

\[
0<p\le s,\qquad p\le u\le2p,\qquad z\ge p/2.
\]

It compares each group's moment and score expression with its single-atom value, then minimizes a quadratic crossflow relaxation. An exact identity reduces the result to the ordinary three-cycle inequality plus nonnegative terms. Two further conditions cover uniform cross direction by collapsing tournament modules. None of these conditions excludes the full \(001/110\) or \(001/111\) family.

An actual six-label tournament, with a legal seven-label inverse split, demonstrates why sharp cubic moments and group means alone do not suffice in general: their lower bound falls below the target, while the actual energy and stronger combined bounds lie above it. The missing quantity is variation of scores inside a group. The linked record preserves the complete orientation, exact gaps, two bounded aggregate diagnostics, and their limited scope.

## Joint endpoint estimate

The [two-endpoint bound](../work/two-endpoint-bound.md) retains both designated endpoint scores and all four tail incidence groups, including each group's mass and second moment. Every cut between groups gives a necessary lower bound on its outgoing score sum. Minimizing the group score energy subject to all cuts yields an exact rational quadratic certificate with nonnegative multipliers.

Combining that certificate with the joint variance theorem or cubic-moment supporting lines gives two sufficient energy bounds. These constraints still relax actual pair orientations and internal score variation; passing them is not a realization theorem. On thirteen retained actual calibrations, cuts strengthen eight estimates and add no new certifications beyond the endpoint estimates already available on that set.

## Search beyond the previous region

The [exterior campaign](../work/two-mark-exterior.md) changes the coordinate method: it minimizes over every eligible designated pair along each complete integer weight-transfer line, including pairs that become eligible only after the transfer. It intersects the exact feasible intervals with the proven three-cycle, energy, moment, source, and reversal screens. Every full sweep also checks all single-arc changes.

The first campaign attempted 48 seed slots at collapsed sizes 7–12, obtaining 43 screen-passing starts; five slots exhausted their seed-attempt limits. Six retained best points were then polished to exact stationarity for the tested integer coordinate and single-arc neighborhoods. All six lie outside the earlier \(1/30\) three-cycle neighborhood. Retrospective application of the new small-part-moment theorem excludes all six.

A separate fresh campaign therefore imposed \(Q_T+2sz>N^2/3\), using one screen-passing start at each of the six sizes. It completed 119 full sweeps, and all six final points are stationary for the tested integer neighborhoods. No strict counterexample was found. Retrospective evaluation shows that the endpoint cubic-moment bound already certifies all six; the incoming-variance condition also certifies the first four. These bounds were applied afterward and were not filters of that campaign.

Integer stationarity does not imply stationarity for real weights. Three polished points from the first campaign admit exact small rational improvements along a coordinate line, even though no allowed integer step improves them. The saved rational templates remain below \(5/9\) and are excluded by the new moment theorem. The [independent campaign review](../work/two-mark-exterior-review.md) checks all 27 stored certificate records, including duplicates, on 25,765 four-label multisets. It also checks all 72,938 integer transfers in the twelve claimed final coordinate neighborhoods and every single-arc neighbor. The campaign records preserve completed work, seed failures, limits, and the distinction between tested neighborhoods and global optimization.

## Resource and remaining target

The private-family proof, successful preliminary helpers, and independent replay used 5.212833 measured CPU seconds. This excludes one disclosed failed polynomial-helper invocation whose CPU time was not retained. The compression verifier used 0.994424 CPU seconds, the small-part-moment checker 0.023413, and the joint endpoint calibration 0.024252. The alternating-group work used 3.749639 measured CPU seconds and separately records one uv launch that stopped before Python. Their analytic scope follows from the reviewed proofs, not from the finite checks. The exterior search, diagnostics, retrospective evaluations, and independent checks used 18.449155 measured CPU seconds within a 40-second allocation, with maximum recorded RSS 32,260,096 bytes. Its note retains the complete separate resource ledger and source hashes. No native solver or new dependency was used.

The thirteen still-unexcluded unordered type pairs are

\[
\begin{gathered}
001/100,\quad001/110,\quad001/111,\quad010/101,\\
010/111,\quad011/100,\quad011/101,\quad011/110,\\
011/111,\quad100/101,\quad100/111,\quad101/110,\\
101/111.
\end{gathered}
\]

The earlier strict reduction still sends any \(010/101\) counterexample to \(001/110\). The general designated-arc target would close \(001/110\), \(001/111\), and every larger tail support inside \(\{000,001,110,111\}\). Any remaining counterexample in that route must have \(Q_T+2sz>N^2/3\), fail the incoming-variance condition, lie outside every proved three-cycle neighborhood, and fail the other applicable energy bounds. The current finite campaigns do not exhaust this intersection.

The global requirements are unchanged: a weighted-template counterexample needs at least seven positive labels, at least four missing pairs if it has exactly seven labels, and primitive denominator at least twelve when rational, under the earlier finite-bound premises. The remaining task is still an actual strict legal counterexample with the complete ordinary blow-up argument, or another complete construction meeting the entry's objective.
