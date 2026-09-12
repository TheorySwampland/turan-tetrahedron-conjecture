# Endpoint-feasibility initialization review

## Final verdict

The corrected profile phase passes independent exact replay. All six retained fixed-profile envelope minima were recomputed by enumerating every attainable endpoint-mass pair satisfying the stated mass and row filters. All six corrected diagnostic templates pass the complete repeated-label receiver. Every retained envelope minimum is positive, and every completed template remains below the target. No negative-envelope assignment reached the planned tail-construction stage.

The first phase had a material scope defect: its source forced every heavy tail atom into the marked endpoint's outgoing subset, even when only one individual heavy atom existed. The heavy-vertex theorem requires this only when two individual atoms are heavy and the mark is one of them. That unnecessary restriction omitted the intended single-heavy cyclic-intermediary family. The original source and result remain frozen, and their six retained minima were verified only under the restriction actually executed. A separately authorized corrected source changed that condition and repeated the same bounded campaign once. This was a mathematical scope correction; neither producer invocation crashed.

The [first independent checker](endpoint-feasibility-review.py) and [record](endpoint-feasibility-review.json) are frozen. The [corrected checker](endpoint-feasibility-review-corrected.py) and [record](endpoint-feasibility-review-corrected.json) use the first checker's frozen independent arithmetic and the preceding independent receivers; neither checker imports a producer or reruns a weight campaign. The original and corrected result hashes, producer and theorem dependencies, independent helpers, and reviewer source hashes are recorded in the two review JSON files.

## Scope defect and correction

An exact omitted profile is

\[
(s,z;w_{\rm tail})=(230,230;250,3,3,2,2),\qquad N=720.
\]

Only the 250-weight tail atom exceeds \(N/3\). Choosing \(p=10,r=250\), with masks \(P=30,C=1\), passes the intended weight-moment conditions, both elementary completion restrictions, and the strict reversal restriction. Its heavy atom lies in \(C\setminus P\). The original forced-membership rule admits no \(p<s\) at this profile because every forced subset has mass at least 250. The displayed assignment's envelope is the positive number \(444182907/260\); it documents an omitted legitimate assignment, not an omitted negative result.

The corrected source sets the forced mask only if exactly two individual weights exceed \(N/3\) and the mark is one. The source override and separate output path were reviewed before its only invocation. Independent scope fixtures then gave:

* At \((10,10;35,4,4,4,4)\), the unique minimizing mass pair is \((p,r)=(8,35)\), with envelope \(3355889/153\). The sole heavy tail atom lies in \(C\setminus P\); the original forced rule has no admissible outgoing subset.
* At \((35,3;30,1,1,1,1)\), two atoms are heavy, the second must be in \(P\), and the unique minimizing mass pair is \((30,4)\), with envelope \(367023/17\).

The first review also checked the smaller forced-membership fixture \((7,1;6,1,1)\): the only admissible outgoing subset containing the second heavy atom has mass 6. These fixtures distinguish the two cases explicitly.

## Exact replay

The original six retained profiles required 1,496 attainable mass-pair evaluations under their recorded extra restriction. The corrected six required 1,454 evaluations under the valid stated filters. These were direct scans of all attainable masses, including all duplicate-mask multiplicities; the reviewer did not use the nearest-sum shortcut to obtain the saved minima. The stored endpoint masks, witness counts, per-profile row counts, strict integer inequalities for \(r\), common-denominator endpoint margins, and incoming/global bounds agree with independent rational arithmetic.

The corrected minima are:

| Tournament support | \(p\) | \(r\) | Exact minimum envelope margin |
| --- | --- | --- | --- |
| 7 | 10 | 248 | \(144383095/86\) |
| 8 | 7 | 248 | \(103063444/85\) |
| 9 | 6 | 241 | \(41686986/41\) |
| 10 | 16 | 248 | \(5226947/2\) |
| 11 | 22 | 247 | \(946640415/269\) |
| 12 | 22 | 247 | \(947822088/269\) |

All six corrected weight vectors differ from their original counterparts. The two collections contain 12 distinct complete certificates, rather than duplicate records of six certificates. Combined replay checked 11,452 four-label multisets, 79 saved envelope margins, 108 bounds on the completed tournaments, 183 cheap predicates, and 24 direct orientation-switch identities. The inverse-split weights and arcs, saturated edge sets, integer scores, \(K\), density, and margin \(-H\) all agree. Every corrected diagnostic completion is additionally excluded by partial type compression; the support-nine completion is also inside the recorded cycle neighborhood.

The first review's scalar calibration checked 160 distinct mass pairs, representing 1,256 endpoint-mask pairs, and 34 nearest-minimum identities. For every distinct pair it independently compared the three expanded integer numerators against rational formulas, with denominator \(288Nh\). This is a scalar and multiplicity replay, not a claim to have rerun all 1,256 producer energy fixtures. The known excluded negative calibration and both initial scope fixtures also passed. The corrected review checked the two new scope fixtures over all 48 eligible mass pairs.

Both producers used coefficient \(2\), after the [coefficient-two theorem](pair-variance-coefficient.md) passed its separate independent proof review. Its pinned source hash is recorded in both results. The present audit checks the resulting endpoint and incoming algebra and relies on that separate theorem verification; it does not repeat the quartic certificate proof. The historical planning argument below retains the earlier valid coefficient \(15/8\).

## Campaign and resource scope

Both producer invocations completed 1,696 coarse profile requests and eight scheduled sweeps containing 7,413 transfer proposals. The original recorded 4,432 unique profile evaluations and 2,942 profiles with admissible endpoint rows. The corrected recorded 4,431 and 3,555, respectively. Each reported zero negative envelope profiles. Request, cache, rejection, and completion counts are internally consistent. The independent audit replays all retained states and checks these aggregate identities; it does not reconstruct the unsaved profile stream or verify every unretained envelope minimum.

The eight sweeps use a prescribed finite weight-transfer menu. They neither exhaust positive weight profiles nor establish local stationarity; both invocations stopped after their eighth scheduled sweep. The actual implementation evaluates each support's proposals around its incumbent weights at the start of that sweep; the row envelope itself is exact for each evaluated profile. No atom-cut experiment, maxflow, rounding, tail repair, or second search stage was run after the corrected zero-negative-envelope result.

| Invocation | Recorded process CPU seconds | Peak RSS bytes | Execution failure |
| --- | --- | --- | --- |
| Original producer | 1.025665 | 34,684,928 | None |
| Corrected producer | 1.056837 | 35,176,448 | None |
| Original independent replay | 0.131261 | 29,261,824 | None |
| Corrected independent replay | 0.105619 | 28,377,088 | None |

The recorded process-CPU snapshots total 2.319382 seconds: 2.082502 for the two producers and 0.236880 for the two reviewers. CPU snapshots include startup before their final checkpoints; final checkpoint serialization and process shutdown occur afterward. Both reviewer invocations passed on their first run and retained empty failure lists. Their wall clocks start at their first timed import. The corrected producer's wall clock starts in its imported base module, after wrapper imports, while its process-CPU snapshot includes those imports. All runs stayed within the authorized allocation; there was no numerical campaign rerun by a reviewer.

The original source's scope defect remains part of the evidence. The corrected finite zero count does not prove the general conjecture or exclude every positive weight profile. The strongest computational conclusion is the exact verification of the retained minima and legal diagnostic templates, together with the explicitly bounded producer result.

## Prelaunch planning verdict

The proposed exact subset-sum minimization is valid. It optimizes an actual-cubic endpoint lower bound over realizable endpoint incidences, before choosing any tail arcs. A negative minimum is a necessary feasibility signal, not a counterexample or a seed satisfying the full residual conjunction. Global nonnegativity of this endpoint bound is false even with actual positive atom weights and attainable subset sums; an existing excluded tournament supplies an exact negative calibration below.

This section preserves the analytic planning review before the executions reported above. At that point no seed generation, optimization experiment, numeric search, or checker execution had been performed. The [one-missing-pair variance theorem](pair-variance-extension.md), the [residual study](two-mark-residual.md), and its frozen producer were read. Earlier source and result files were not changed.

## Fixed-profile objective

Fix positive integer tournament weights, total \(N\), designated endpoints \(M,c\) of weights \(s,z\), and arc \(M\to c\). Let

\[
t=N-s-z,\quad Q=\sum_iw_i^2,\quad R=\sum_iw_i^3,
\quad W=\frac{N^2-Q}{2}.
\]

Assign each tail atom two independent bits: whether \(M\) points toward it and whether \(c\) points toward it. The resulting outgoing tail masses \(p,r\) are subset sums of the same positive tail weights. Every pair of individually attainable sums is simultaneously realizable: choose one witnessing subset for each row and assign both bits to every atom. No splitting of an atom or tail-flow relaxation is involved.

The actual-cubic endpoint bound minus target is

\[
B(p,r)=R+3s(z+p)^2+3zr^2
+\frac3t\{W-s(z+p)-zr\}^2
-\frac49N^3-3zp^2.
\]

Its integer numerator \(J=9tB\) is

\[
J=9tR+27t\{s(z+p)^2+zr^2\}
+27\{W-s(z+p)-zr\}^2-4tN^3-27tzp^2.
\]

Writing \(A=W-s(z+p)\), completion of the square gives

\[
B(p,r)=R+3s(z+p)^2+\frac{3A^2}{t+z}-\frac49N^3-3zp^2
+\frac{3z(t+z)}t\left(r-\frac A{t+z}\right)^2.
\]

For each attainable \(0<p<s\), the minimum over attainable \(r\) is therefore attained at the predecessor or successor of \(r_*=A/(N-s)\) in the sorted subset-sum list. If the center is outside the list's range, the nearest endpoint suffices. Exact distance comparisons use \(\lvert(N-s)r-A\rvert\), with no floating point. Scanning all admissible \(p\) gives the exact global endpoint minimum for that fixed profile.

The actual cubic \(R\) is at least the sum of endpoint cubes and every valid tail cubic-moment lower bound. Consequently \(B<0\) also defeats the weaker `cubic_endpoint` bound from the residual study. It does not automatically defeat the actual-group, incoming, heavy, compression, or orientation predicates.

Multiple subset masks can have the same mass. Retaining one mask per mass suffices to certify this scalar minimum, but does not exhaust incidence assignments under the full conjunction. Distinct masks can change the cyclic intermediate mass, support of tail types, group moments, and applicability of compression. Such witnesses must remain distinguishable in any subsequent structural stage.

The nearest-sum reduction also concerns only the scalar envelope. If its minimizing witness later fails an atom-cut or structural test, a farther attainable \(r\) with a still-negative envelope can have a different obstruction and may survive. Completing only minimizing witnesses is a selected continuation; excluding every endpoint assignment at a profile requires considering all still-feasible masses and masks, or proving an additional reduction for the later tests.

## Existing negative calibration

The [alternating-group obstruction](alternating-group-bound.md) has endpoint and tail profile

\[
(s,z;w_{\rm tail})=(2,1;450,450,100,1).
\]

Here

\[
N=1004,\quad t=1001,\quad Q=415006,\quad R=183250010,
\quad W=296505.
\]

The only admissible positive subset sum \(p<s\) is \(p=1\). The center is \(r_*=296501/1002\), whose neighboring attainable sums are 101 and 450. The nearer one is 450. At \((p,r)=(1,450)\),

\[
W-s(z+p)-zr=296051,
\qquad s(z+p)^2+zr^2=202508,
\qquad J=-29420697250<0.
\]

Either 450-weight atom witnesses the minimizing target row. Thus the exact scalar minimum is negative on an actual positive weight profile. Both heavy tail atoms exceed \(N/3\), so the [heavy-vertex theorem](pair-heavy-bound.md) already excludes it. This is a calibration of the endpoint-minimization procedure, not a surviving residual example.

## Remaining incidence and variance stage

The new missing-pair theorem gives an additional assignment-only bound. Put

\[
Q_P=Q+2sz,\quad \mu_P=\frac{N^2-Q_P}{2N},
\quad K=W-s(z+p)-zr,\quad y=s-p.
\]

After deleting \(M\to c\), conditioning the variance on the two endpoints and the pooled tail gives the valid lower bound

\[
S-\frac49N^3-3zp^2
\ge\frac{(3Q_P-N^2)^2}{12N}
+\frac{15}{8}\left(sp^2+zr^2+\frac{K^2}{t}-N\mu_P^2\right)
-3zy^2.
\]

This shares the same quadratic center \(r_*\) and can prune subset sums before retaining mask witnesses. At the orientation stage, the actual missing-pair variance supplies a stronger version.

Finally, once endpoint incidences are fixed, \(K\) and the tail mean \(\bar d=K/t\) are fixed. For every actual completion of the tail arcs,

\[
S-\frac49N^3-3zp^2
=B(p,r)+3\sum_{i\text{ in tail}}w_i(d_i-\bar d)^2.
\]

A negative \(B\) therefore gives an explicit budget for tail score variance. Individual score intervals and weighted subset-cut inequalities can first obstruct the desired score vector. If they do not, selecting tail arcs to reduce this discrepancy is a purposeful continuation. It differs from decreasing global energy on random seeds before identifying any pair whose endpoint bound fails. Whether an actual assignment and orientation survive every current certificate remains untested by this planning review.

## Atom-cut correction and fractional flow

The all-atom cut correction and scaled integer flow proposed in the [implementation plan](endpoint-feasibility-plan.md) are valid. These claims received a proof audit only; no atom-cut or flow experiment was performed.

Fix the actual endpoint masks. Write \(L_i\) for tail atom \(i\)'s outgoing endpoint mass, and, for a proper nonempty tail subset \(A\), put

\[
a=\sum_{i\in A}w_i,\qquad
Q_A=\sum_{i\in A}w_i^2,\qquad
\lambda_A=\sum_{i\in A}w_iL_i+\frac{a^2-Q_A}{2}.
\]

Every internal pair of \(A\) contributes its weight product once to \(X_A=\sum_{i\in A}w_i d_i\), while outgoing pairs from \(A\) to its complement contribute a number between zero and \(a(t-a)\). Thus

\[
X_A\in[\lambda_A,\lambda_A+a(t-a)]
=[\lambda_A,K-\lambda_{A^c}].
\]

The second equality follows from \(K=\lambda_A+\lambda_{A^c}+a(t-a)\). Cauchy on \(A\) and its complement gives

\[
\sum_{\rm tail}w_i(d_i-K/t)^2
\ge\frac{(X_A-aK/t)^2}{a}
+\frac{(X_A-aK/t)^2}{t-a}
\ge\frac{t}{a(t-a)}
\operatorname{dist}\!\left(aK/t,[\lambda_A,K-\lambda_{A^c}]\right)^2.
\]

The maximum of these lower bounds is valid; their sum is not justified. Positive atom weights and a proper nonempty subset ensure both denominators are positive. In integer arithmetic define

\[
\Delta_A=\max\{0,\ t\lambda_A-aK,\ aK-t(K-\lambda_{A^c})\}.
\]

The correction is \(\Delta_A^2/[t a(t-a)]\). With \(J=9tB\), this subset excludes a strict target violation whenever

\[
J a(t-a)+27\Delta_A^2\ge0.
\]

This avoids floating distances or division in the cut-budget decision. Equality is an exclusion because the desired target improvement is strict.

For the proposed flow set \(b_i=w_iK-tw_iL_i\). The total-demand identity is

\[
\sum_i b_i=t\left(K-\sum_iw_iL_i\right)
=t\frac{t^2-\sum_iw_i^2}{2}
=\sum_{i<j}t w_iw_j.
\]

All terms are integers for the proposed integer weights. The ideal atom-cut inequalities are equivalent to

\[
\sum_{i\in A}b_i\ge
t\sum_{\{i,j\}\subseteq A}w_iw_j
\quad\text{for every }A.
\]

Singleton inequalities ensure \(b_i\ge0\). Taking complements and using the total-demand identity yields the upper demand constraints: the demand of any vertex subset cannot exceed the total supply of pair nodes incident to that subset. These are exactly the cut conditions for a network with source-to-pair capacity \(t w_iw_j\), pair-to-each-incident-vertex capacity \(t w_iw_j\), and vertex-to-sink capacity \(b_i\). Therefore a flow saturating the total pair supply exists if and only if all ideal atom cuts pass. Saturating the total supply also saturates every vertex demand. Empty and full subsets contribute the trivial bound and total identity; the proper nonempty subsets suffice for testing.

An integer flow in this scaled network remains a fractional orientation. If the pair node allocates \(f_{ij}\) units to vertex \(i\), its arc fraction is \(f_{ij}/(t w_iw_j)\), interpreted as the fraction assigned to \(i\to j\). Its contribution to \(i\)'s internal score is \(f_{ij}/(t w_i)\). Hence the attained expected internal score is \(b_i/(t w_i)=K/t-L_i\). An actual tournament requires every allocation to be either zero or the full pair capacity. The flow does not establish that discrete realizability, and rounding can consume more than the available variance budget.

This equivalence assumes every tail pair is free to take either direction. Any additional forced tail arc must be incorporated into the supplies and remaining demands before the same argument applies. The plan fixes only endpoint incidences at this stage, so its stated use meets that assumption. The prelaunch proof above uses coefficient \(15/8\). The executed profile phase instead used coefficient \(2\), after the separate theorem verification described in the final audit.
