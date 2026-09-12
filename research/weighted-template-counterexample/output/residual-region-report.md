# Joint variance, residual region, and insertion repair

## Status

The strict counterexample objective remains open. The best verified limiting density is still \(5/9\), and fifteen of the twenty-eight adjacent-pair two-type families are completely excluded. This continuation builds on the [part-moment report](part-moment-report.md), with the full construction and verification requirement retained in the [entry](../ENTRY.md).

New results restrict the remaining designated-arc region and simultaneous modifications of the equality construction. They include a joint variance theorem for every single-missing-pair template, a whole three-type exclusion, additional heavy-vertex regions, sequential compression conditions, and an exact bound on the number of retained insertions near the balanced cyclic baseline. None is a proof of the unrestricted conjecture or a strict counterexample.

## Joint variance for one missing pair

The [single-pair variance theorem](../work/pair-variance-extension.md), with [independent review](../work/pair-variance-extension-review.md), applies at arbitrary support and nonnegative real weights. Treat the missing endpoints as one part and each remaining label as a singleton part. For total weight \(N>0\), part second moment \(Q=\sum_Pw_P^2\), outgoing scores \(d_i\), and

\[
\mu=\frac{N^2-Q}{2N},\qquad V=\sum_iw_i(d_i-\mu)^2,
\]

the ordered numerator satisfies

\[
\boxed{\frac59N^3-F\ge\frac{3}{4N}\left(Q-\frac{N^2}{3}\right)^2+\frac{15}{8}V.}
\]

The new case is mixed incidence between a heavy paired part and a heavy singleton. Score intervals for their three labels reduce it to a quartic inequality on four closed rational polytopes. An exact certificate covers these polytopes by 310 terminal tetrahedra, with all 10,850 homogeneous coefficients nonnegative. An independent implementation reconstructs the cell geometry, verifies every subdivision and coefficient, and checks that the terminal regions cover the complete domain. The initial 64 unresolved leaves remain recorded together with their completed continuation; they do not leave a gap in the final proof.

For a designated missing endpoint of weight \(s>0\), outgoing score \(p<s\), other endpoint weight \(z>0\), and incoming tail mass \(u=N-s-z-p\), the theorem implies

\[
\frac59N^3-F\ge\frac{3}{4N}\left(Q-\frac{N^2}{3}\right)^2+
\frac{15su}{8(s+u)}(s-p)^2.
\]

Thus \(z\le5su/[8(s+u)]\) suffices for the strict quantitative target \(5N^3/9-F>3z(s-p)^2\), with no heavy-part restriction. Strictness at \(Q=N^2/3\) uses the preceding small-part-moment theorem. The earlier incoming theorem remains stronger on its own at-most-one-heavy-part domain. The new joint bound is established for exactly one missing pair; several missing parts can have additional directed four-cycle obstructions, so the statement is not extended to arbitrary missing matchings.

## Arc without a cyclic intermediate

For a complete tournament with designated arc \(M\to c\), let \(s,z\) be its endpoint weights, \(p=d_M-z<s\), and \(u\) the incoming mass at \(M\). When no positive tail label satisfies \(c\to i\to M\), the arc is called dominating. The [dominating-arc theorem](../work/dominating-arc.md) proves

\[
S_T>\frac49N^3+3zp^2
\qquad(s>p>0,\ z>0).
\]

The proof has two complementary parts. For \(u\le s\), varying the marked weight from the matching boundary gives a positive cubic increment; domination supplies the incoming flow needed to control its mixed coefficient. For \(u\ge s\), every heavy singleton is incoming to both endpoints. The matching part-score variance inequality is therefore valid, and the separation between the paired part and its incoming group pays more than the complete inverse-split gain.

Consequently the entire adjacent-pair family with positive tail types in \(\{000,110,111\}\) is excluded, with arbitrary support and real weights. Its three two-type subsets were already excluded, so the count remains fifteen. Any surviving designated arc must lie in a positive directed triangle.

The same shift gives a quantitative screen when cyclic intermediates have small positive total mass. The primary note states the exact permitted mass in terms of its concave shift polynomial. This extension retains the matching boundary and is conditional; it does not remove the fourth tail type \(001\) without a mass restriction.

## Heavy individual vertex

The [heavy-vertex theorem](../work/pair-heavy-bound.md) applies when two individual tournament vertices have weights \(a,b>N/3\). Put \(\tau=a+b-2N/3\). If the marked vertex \(M\) is light, or the other heavy vertex points toward it, then

\[
S_T-\frac49N^3-3zp^2>\frac{7N}{36}\tau^2>0.
\]

The proof retains the positive energy margin between the two heavy vertices and also the loss of the light tail's second moment under concentration. The latter pays the designated-arc reward. In the original missing-pair formulation, this excludes two heavy singleton parts outside the pair, and additional cases where one endpoint itself is heavy.

A remaining two-heavy-part configuration must have a heavy paired part \(s+z\) and a heavy singleton of weight \(b\). It must either have both paired endpoints at most \(N/3\), or have \(s>N/3\) with \(M\to b\), forcing \(s>b\). These are necessary restrictions, not a claim that the remaining configurations realize a counterexample. Nine exact coefficient identities and three actual templates validate the implementation; the three receivers cover 750 four-label multisets.

## Sequential group compression

The [sequential-compression theorem](../work/alternating-extension.md), with [independent review](../work/alternating-extension-child-review.md), enlarges the unrestricted-cross regions for \(001/110\). With group masses \(u,p\) and collapsed core masses \(s,z\), either condition suffices:

\[
(2s\ge u+p\ \text{and}\ 2z\ge p)
\quad\text{or}\quad
(2z\ge u+p\ \text{and}\ 2s\ge u).
\]

First compress one group to an atom. Refine the other by its incidence to that atom, giving at most two subclasses, and compress those subclasses with the smaller variable pool. At most six original positive labels remain. Together with the previous strip, this proves the useful combined region

\[
z\ge p/2,\qquad
0\le u\le\max(2p,2s-p),\qquad p<s.
\]

For \(001/111\), uniform cross direction permits two further reductions. Under \(I\to P\), the condition \(u\le2(s+p)\) compresses \(I\), while the terminal group \(P\) is replaced by a balanced three-cycle. Under \(P\to I\), the conditions \(u\le2s\), \(p\le2u\) compress both modules. Both families remain open outside the proved regions. These arguments required no mathematical program execution.

## Endpoint-transfer energy

The [transfer bound](../work/arc-transfer-envelope.md), with [independent review](../work/arc-transfer-envelope-review.md), retains a different kind of information: it moves the target endpoint's weight onto the marked vertex and applies the optimal marked theorem at that boundary. Keeping the combined mass \(h=s+z\), setting \(k=h-p\), and retaining the actual tail score sums gives an explicit cubic lower bound on

\[
H=S_T-\frac49N^3-3zp^2.
\]

In the note's notation, it is

\[
H\ge\frac59k^3+3Lz+3(2k+b+q)z^2-3z^3.
\]

An exact positive-square decomposition gives the rational sufficient condition \(L\ge-11k^2/10\), under which \(H\ge k^3/972>0\). No optimality of that constant or improvement over the union of all earlier screens is asserted. The checker verifies two coefficient identities, 4,992 rational transfers, and 2,176 original or split templates on 213,248 four-label multisets.

## Private repair extension

The [private-repair continuation](../work/private-extension.md), with [independent review](../work/private-extension-review.md), compares the remaining \(100/101\) family with the now excluded \(001/101\) family. Keeping the actual weighted tail and swapping core weights gives the exact change

\[
F_{001/101}(z,y,x)-F_{100/101}(x,y,z)=3y^2(x-z).
\]

Thus \(x\ge z\) is excluded. Further exact orientation comparisons narrow the remaining private repair; an actual legal fixture shows why the optimal scalar moment-stability bound alone still misses the needed deficit, while retaining the marked score resolves that fixture.

For \(101/111\), the continuation excludes the private \(bc\) repair branch by keeping the actual tournament on \(b\) and the tail. The ordinary tournament bound reduces its extension to a quadratic whose discriminant remainder is explicitly positive. A core-weight swap extends this to part of the private \(ab\) branch. Neither entire pair is closed.

An earlier attempted formula omitted a cross-flow contribution and was rejected by independent review. The retained record includes the missing term, an exact legal counterexample to that incorrect bound, and the corrected subtournament identity. The final checker verifies ten coefficient identities and 2,627 templates on 304,955 four-label multisets.

## Simultaneous insertion

The [insertion theorem](../work/double-insertion.md) concerns the equality baseline with \(r\) unit-weight labels in each of its three cyclic macroclasses. If exactly \(k\) new edges are retained and any old edges may be deleted, the best possible numerator change for \(1\le k\le r\) is

\[
\max\Delta K=
\begin{cases}
3(k-r),&1\le k<r,\\
-3,&k=r.
\end{cases}
\]

The key lower bound is that a joint repair must satisfy each inserted edge's single-insertion obligations, even when deletions are shared. The equality cases at \(k=r\) fail because a common center or pair has too few available internal targets. Explicit legal insertions attain every stated optimum.

At the 30-label baseline, every repair retaining between one and ten new edges loses density. The best two-insertion change is exactly \(-24\), attained by two internal repeated edges with one common center. The source-scale conclusion is analytic with a checked attaining witness; no exhaustive large pair scan was used.

A separate formula treats arbitrarily many same-center repeated insertions, including internal and reverse targets. With center weight \(x\), target masses \(y,z\), and successor-class mass \(B\), the exact best change is

\[
\Delta K=3x^2(y+z)-3xB\min(x,2(y+z))-3xz^2.
\]

The formula counts both the shared successor repair and every forced reciprocal or two-target deletion. It gives strict loss at balanced macroclass totals when \(x>0\) and \(y+z>0\). For arbitrary macroclass totals, group the labels into the center, selected and unselected labels in its own class, the successor class, and selected and unselected labels in the predecessor class. The repaired object is exactly the pullback of a six-label template. The complete six-label theorem therefore excludes the entire same-center repeated-insertion family under arbitrary weight reoptimization. The extension checks 28 grouped instances and 51,747 fine edge positions; the argument itself allows arbitrary support.

## Recorded residual search

The [residual-region study](../work/two-mark-residual.md) uses actual complete tournaments at integer total \(720\), with 7–12 labels and four distinct initialization regimes. Its first stage completed 12,000 seeds. The second used a different fixed seed and up to twenty energy-decreasing arc flips to improve each initial orientation, then tested the same full conjunction of conditions on another 12,000 seeds. It performed 127,311 such flips. Each stage covered all 24 size/regime combinations with 500 completed seeds per combination.

The tested conjunction includes the earlier global energy, moment, and three-cycle conditions, then applicable completion, matching, variance, compression, and orientation-switch screens. Actual group score means and internal-energy bounds supply further certificates. The stated goal of this campaign was to find an actual seed beyond that whole conjunction before starting local optimization there.

Respectively 305 and 363 designated arcs survived the earlier screens in the two stages. Every one of these 668 arcs was rejected by the endpoint cubic-moment bound; the pooled-tail and expanded-group bounds also rejected all of them. There was no full-conjunction seed, so no optimization in that region was run. These are bounded observations, not a proof that the remaining region is empty.

Two implementation failures preceded the completed stages. One stopped during calibration because a conditional formula accessed a missing group. The next passed calibration and reached twelve initial seed indices before a missing random-generator argument stopped the run. Their complete process CPU times and the latter partial stage counts were not retained. Both errors were fixed, and every constructor was added to calibration before the two recorded completed stages. The final note distinguishes those failures, completed searches, and retrospective theorem applications.

The [independent audit](../work/two-mark-residual-review.md) reconstructs all twelve retained boundary templates, checks 11,452 four-label multisets, recomputes 108 exact bound values and 24 incidence-switch identities, and verifies twelve all-cut KKT certificates without invoking an optimizer. Aggregate counters were reconciled; the full seed trajectories and unsaved evaluations were not replayed. A reviewer-only group-ordering error failed its first invocation and was corrected without modifying the producer or results.

A separate [retrospective record](../work/two-mark-residual-retrospective.json) applies four pinned theorem sets: the endpoint-transfer envelope, full heavy-vertex region, domination and its small-cyclic extension, and sequential or uniform-cross compression. None of these certificates excludes the twelve retained fixtures, although the as-run endpoint cubic bound excludes all twelve. This compares their behavior on those fixtures only. The later universal single-pair variance theorem is outside that retrospective scope, and no search was rerun after it was proved.

## Resource and verification

The following measurements describe this continuation's mathematical executions. They exclude document editing and metadata checks. Timer scopes and unretained portions are stated explicitly, so the rows are not presented as an exact aggregate campaign total.

| Work | Recorded CPU seconds | Scope and limitation |
| --- | ---: | --- |
| Single-pair variance certificate | 0.580886 | Two completed producer invocations and one independent verifier; no failed execution. |
| Private repair extension | 0.518296 | Primary checker, independent replay, and three retained diagnostic helpers. |
| Heavy individual vertex | 0.038131 | One successful exact checker. |
| Dominating arc | 0.022365 plus 0.004113 | Final total process time plus an earlier successful checking interval; the earlier precheck CPU was not retained. |
| Endpoint transfer | 0.407904 | Successful checker; earlier exporter failure has no retained CPU timer and was conservatively charged one CPU second. |
| Simultaneous insertion | 0.618366 | Two successful checks, including the final six-group extension. |
| Residual study and audit | 5.723002 | Four successful bodies plus the successful calibration inside a failed producer invocation; startup and unmeasured failure portions are excluded. |
| Sequential compression | No execution | Analytic proof and independent analytic review. |

The largest retained peak RSS in these runs is 38,502,400 bytes, from the insertion checker. The residual audit did not retain an RSS measurement. Its two producer setup failures and one reviewer failure lack complete CPU timers; their reported wall durations are not substituted for CPU time. The individual proof and experiment notes retain commands, source hashes, exact outputs, failure details, and the applicable bounded allocations. No large insertion-pair enumeration, native solver run, or residual-region optimization was started in this continuation.

## Remaining task

The global requirements are unchanged: an actual strict weighted-template counterexample needs at least seven positive labels, at least four missing pairs if it has exactly seven labels, and primitive denominator at least twelve when rational under the earlier finite-bound premises. The remaining two-type list is still the thirteen pairs in the preceding report. The original objective requires an exact legal construction and its complete ordinary blow-up connection; partial exclusions and failed searches do not meet that objective.

For the designated-arc route, the main open step is still to pay the full reward \(3z(s-p)^2\) outside the proved moment, variance, flow, and compression regions. The universal single-pair variance theorem removes an incidence restriction from that approach, while the failed seed-feasibility stages identify the endpoint cubic bound as the immediate search bottleneck. A useful next step is to determine whether an actual tournament can cross that bound together with the remaining screens, retaining joint score and flow feasibility throughout. The private-cover branches and more general overlapping missing graphs remain separate routes to the original objective.
