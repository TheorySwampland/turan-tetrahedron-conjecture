# Purposeful endpoint feasibility plan

## Status

This document records the analytic design before execution. At that point no seed campaign, profile grid, coordinate descent, or calibration had been executed for this prefix. The later [campaign report](endpoint-feasibility.md) records the authorized runs, a scope defect and its correction, and the exact result. The [24,000-seed residual study](two-mark-residual.md) is terminal and remains unchanged. Its cubic endpoint bottleneck motivates choosing endpoint incidences before constructing the tail tournament.

The intended target remains a complete actual tournament giving a strict legal-template counterexample through the [inverse split](two-mark-collapse-reduction.md). A negative bound margin is only a necessary feasibility condition; it is not a counterexample.

## Exact endpoint assignment objective

Fix positive integer weights of total \(N\), with designated endpoint labels \(M,c\), weights \(s,z\), and arc \(M\to c\). Put

\[
h=N-s-z,\qquad Q=\sum_iw_i^2,\qquad R=\sum_iw_i^3,
\qquad W=\frac{N^2-Q}{2}.
\]

Choose two subsets of the actual tail atoms: \(P\), the outneighbors of \(M\), and \(C\), the outneighbors of \(c\). Their masses are \(p,r\). Every pair of such subsets defines compatible endpoint arcs. In particular, the four incidence types are

\[
P\cap C=111,\quad P\setminus C=110,\quad
C\setminus P=001,\quad \overline{P\cup C}=000.
\]

There is no splitting of an individual atom or independent choice of unrealizable group moments. All remaining arcs lie inside the tail and can subsequently be completed.

The actual-cubic endpoint bound is stronger than the cubic-moment version that rejected the previous study's survivors:

\[
B_R=R+3\left[s(p+z)^2+zr^2+
\frac{\{W-s(p+z)-zr\}^2}{h}\right].
\]

Write \(K=W-s(p+z)-zr\). Its target margin has the integer numerator

\[
\begin{aligned}
J(p,r)&=9h\left(B_R-\frac49N^3-3zp^2\right)\\
&=9hR+27h\{s(p+z)^2+zr^2\}
+27K^2-4hN^3-27hzp^2.
\end{aligned}
\]

A true counterexample must have \(J<0\). Since \(R\) is the actual cubic moment, this also makes the weaker cubic endpoint bound negative for every subset-mask witness with those same masses.

For fixed \(p\), completing the square gives the unique continuous optimum

\[
r_*=\frac{W-s(p+z)}{N-s},
\]

and a positive quadratic coefficient \(3z(N-s)/h\) in the unscaled margin. Therefore, among all attainable tail subset sums, only the predecessor and successor of \(r_*\) need to be checked to find the exact global minimum for that \(p\). When \(r_*\) is outside the attainable range, its nearest endpoint suffices. The comparison can be performed with integers using \(\lvert(N-s)r-W+s(p+z)\rvert\).

At support at most 12, there are at most ten tail atoms and 1,024 subset masks. Computing their masses and retaining the attainable sums replaces sampling \(4^{10}\) endpoint assignments. Scanning all attainable \(0<p<\min(s,h)\) then gives the exact endpoint-row minimum at those fixed weights. This completeness assertion concerns the stated endpoint objective. It does not enumerate the subsequent tail orientations or all structural conditions.

Different subset masks with the same sum can have different intersections and type moments. One witness suffices to certify the endpoint minimum, but subsequent type and full-conjunction tests must preserve or deliberately sample these alternatives. A bounded witness sample will be labelled as such.

## Joint objective with the new pair variance theorem

The [new one-missing-pair variance theorem](pair-variance-extension.md) also yields an assignment-stage bound. Delete \(M\to c\), put

\[
Q_{\mathrm{part}}=Q+2sz,\qquad
\mu_{\mathrm{part}}=\frac{N^2-Q_{\mathrm{part}}}{2N},\qquad y=s-p,
\]

and apply endpoint-conditioned Jensen to its score variance. A sufficient target certificate is nonnegativity of

\[
B_{\mathrm{pair}}=
\frac{(3Q_{\mathrm{part}}-N^2)^2}{12N}
+\frac{15}{8}\left[
sp^2+zr^2+\frac{K^2}{h}-N\mu_{\mathrm{part}}^2
\right]-3zy^2.
\]

The unchanged \(K\) is the total weighted tail score after deleting the arc. The endpoint \(M\)'s score changes from \(p+z\) to \(p\); this change must be made in the variance term.

The ordinary joint endpoint bound from [two-endpoint-bound.md](two-endpoint-bound.md) and \(B_{\mathrm{pair}}\) have exactly the same center \(r_*\). Each is an increasing affine function of \((r-r_*)^2\). Consequently the maximum of these two margins and the actual-cubic endpoint margin is also minimized by the nearest attainable \(r\), for fixed \(p\). Weight-only global and incoming bounds are constant in \(r\) and can be added to this maximum without changing that property.

This supplies a purposeful profile objective: minimize that maximum over actual attainable endpoint-row masses, then modify the weights to improve this exact minimum. It targets the necessary certificates themselves instead of decreasing \(S\) on a random completed tournament before choosing a marked pair.

Known mass exclusions can be applied before row selection. If two individual vertices are heavy, the [heavy-vertex theorem](pair-heavy-bound.md) requires \(M\) to be one of them and the other to be its outneighbor; this is a forced-membership restriction on \(P\). A profile with two heavy tail vertices and a light \(M\) is already excluded. The elementary completion and marked-reversal inequalities restrict the attainable \(r\) interval; the nearest-sum rule remains valid on that restricted set. Type-specific conditions require the actual subset masks and will not be inferred from just \(p,r\).

## Variance budget for constructing the tail

For any completion of the actual tail arcs, write \(d_i\) for each full score and \(\bar d=K/h\). The exact identity is

\[
S-\frac49N^3-3zp^2
=\left(B_R-\frac49N^3-3zp^2\right)
+3\sum_{i\text{ in tail}}w_i(d_i-\bar d)^2.
\]

A negative endpoint margin thus supplies an explicit positive budget for the omitted tail variance. This gives both a construction target and a way to identify why a proposed profile cannot be completed.

For a subset \(A\) of tail atoms, let \(a=\sum_{i\in A}w_i\), \(Q_A=\sum_{i\in A}w_i^2\), and \(L_i\in\{0,s,z,s+z\}\) be the atom's fixed outgoing endpoint mass. Its full weighted score sum lies in

\[
\left[\lambda_A,\ K-\lambda_{A^c}\right],
\qquad
\lambda_A=\sum_{i\in A}w_iL_i+\frac{a^2-Q_A}{2}.
\]

Exactly as in the earlier group-cut argument, each proper nonempty subset gives the variance correction

\[
\sum_{\rm tail}w_i(d_i-\bar d)^2
\ge \frac{h}{a(h-a)}
\operatorname{dist}\left(
\frac{aK}{h},[\lambda_A,K-\lambda_{A^c}]
\right)^2.
\]

Taking the maximum over the at most 1,022 proper atom subsets is valid; their corrections must not be summed. If three times this correction spends the entire negative endpoint budget, the row assignment is excluded before a tail orientation is chosen. This applies the established cut proof to finer actual subsets and makes no realizability assumption.

If the ideal internal scores \(e_i=K/h-L_i\) pass every atom-cut condition, a small fractional orientation can be constructed by flow. Create one node for each tail pair \(\{i,j\}\), supply capacity \(h w_iw_j\), and allow that capacity to go to either incident vertex. The vertex demands are \(w_iK-hw_iL_i\), all integers. A saturated flow represents the ideal weighted internal score sums. Fractional pair assignments remain an initialization device; each actual tournament must ultimately assign each pair wholly to one endpoint.

The proposed rounding chooses actual arcs from this flow, followed by bounded exact arc changes aimed at the remaining variance budget. At a fixed endpoint assignment this is a meaningful \(S\)-descent, because the endpoint lower bound and target stay fixed. It differs from the previous seed repair, which changed arbitrary arcs before any endpoint pair or bound-feasibility condition had been selected. Full-conjunction restoration would rank exact bound margins, not pretend a fractional flow or negative lower bound is a true candidate.

## Purposeful profile and calibration

A known negative calibration is available without new search. The [alternating mean-loss obstruction](alternating-group-bound.md) has weights

\[
(s,z;\text{tail})=(2,1;450,450,100,1),\qquad N=1004.
\]

Here \(h=1001\), \(Q=415006\), \(R=183250010\), and \(W=296505\). The only admissible positive mass \(p<s\) is \(p=1\). The ideal target mass is \(296501/1002\); among attainable sums, 450 is nearer than 101. At \(r=450\),

\[
K=296051,\quad s(p+z)^2+zr^2=202508,\quad
J=-29420697250<0.
\]

These values were derived by hand and have not yet been executed as a checker fixture. Either 450-weight atom can witness the chosen \(r\). This is an expected-output negative endpoint calibration, not a residual seed: its two outside heavy atoms are already excluded. It also shows that subset capacities alone cannot prove the actual-cubic endpoint bound globally nonnegative.

Purposeful initial profiles will transfer one of those heavy masses into the two endpoint slots and retain one heavy cyclic intermediary \(c\to i\to M\), with the remaining mass divided among positive light atoms. A second profile class will keep a heavy marked atom pointing toward the other heavy atom, the only two-individual-heavy direction not already excluded. The endpoint-envelope objective will choose among coarse endpoint splits and refine weights by exact transfers. These profiles target the known source of a negative endpoint bound while explicitly removing its known heavy-vertex obstruction; they are not reused random compositions or near-triangle seed restarts.

Before any campaign, the subset-sum optimizer should be calibrated against direct enumeration of all endpoint subset pairs on small actual atom lists, including duplicate sums, absent nearest sums, a clipped optimum, and a forced heavy outneighbor. Direct completed energies should check the integer numerator, pair-variance endpoint convention, variance-budget identity, and atom-cut corrections. The known negative calibration above must remain correctly classified as excluded.

## Proposed bounded phase

Execution requires a new allocation from the parent task. The proposed ceiling is one standard-library worker, 40 total process CPU seconds and 200 MB, including calibration and independent validation:

* At most one CPU second for exact small-fixture calibration.
* At most twelve CPU seconds for deterministic coarse profiles and exact weight transfers against the endpoint envelope, preserving actual subset witnesses.
* At most twenty CPU seconds for a small number of negative-envelope assignments: full structural filtering, atom-cut budget checks, fractional initialization when feasible, and actual tail completion or bound-feasibility restoration.
* The remainder for full ordinary-template receivers, independent arithmetic and legality replay, source hashes, and failure/resource accounting.

The intended support range is 7–12 and the proposed integer normalization is 720. The implementation should stop between bounded units, retain completed and censored counts separately, and impose a wall cap as well as a process CPU cap. If no negative envelope survives the assignment-stage constraints, it should end with that explicit bottleneck instead of rerunning or relaxing the prior campaign. If a negative envelope exists but tail variance or another certificate blocks completion, retain the actual atom-level fixture and its precise obstruction.

Every claimed residual point must be a complete actual tournament outside the complete, explicitly versioned conjunction, including the new pair-variance theorem. Every claimed strict point must satisfy the exact integer target \(9S-4N^3-27zp^2<0\), and its inverse split must pass all repeated-label checks independently.

The planning resource read found eight logical CPUs, 25,769,803,776 physical bytes, and load averages 3.33/2.99/3.18. At the time of this design, only source, note, and resource inspection and analytic derivation had occurred. Numerical results and resource measurements belong to the subsequent campaign report.
