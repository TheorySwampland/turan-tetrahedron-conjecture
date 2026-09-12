# Outgoing support deficit review

## Result

**PASS.** The complete [primary note](row-outgoing-support-deficit.md), at SHA-256 **dfcd26c9769241e65b49bb2f6c69bbde37ffd9d5eba15567773468f4b460ff54**, proves

\[
\delta\ge\frac5{16}(3D-5S)_+^2
\]

for every actual legal incoming link and compatible outgoing support on the fixed RBRB seed, at every nonnegative homogeneous row-mass vector. The proof covers arbitrary incoming links, without clone containment. Its sharpness example is actual and legal. The exact numerator identity then excludes a strict density improvement for every positive inserted mass.

No correction to the frozen primary was required. Lacia read the complete entry and entire primary, independently checked the literal predicates and every mathematical section, and verified the source identity by a metadata checksum. Two additional hand reviewers checked the same complete frozen source and reported PASS, including the literal and mass-removal portions. This review is not limited to the residual scalar comparison supplied during development.

## Premise and scope

The [accepted route closure](../output/row-route-closure-report.md) supplies universal copositivity of the incoming deficit matrix:

\[
z^{\mathsf T}Cz\ge0\qquad(z\ge0).
\]

This is correctly used for a fixed actual legal Boolean link at changed row masses, including zero masses and simultaneous scaling of a subset of rows. It does not require outgoing edges to remain omitted in the final construction: deleting those outgoing edges first leaves the same legal incoming link to which the retained theorem applies.

The new proof uses no incoming-only improvement filters. In particular, it does not impose strict pair minors, positive semidefinite proper principals, a crossing-sum bound, a maximum crossing of seven, a bound of four on every internal count, or a condition on seven-edge endpoints. Internal counts of zero through five and arbitrary legal crossings remain permitted. The retained universal theorem includes its earlier computational premises; neither the primary nor this review replaces their audits or replays their evidence.

Full outgoing compatibility was checked by the number of new-label occurrences. With one occurrence, the old-edge/incoming-pair clauses are exactly those of the retained literal model. With two occurrences, the only obstruction is a selected incoming pair whose two endpoints are outgoing, including an incoming loop on an outgoing label. With at least three occurrences, the absent triple with three new labels supplies a missing face. Thus the condition that L vanish on the entire square of R is necessary and sufficient.

## Literal verification

The rectangle bound is immediate: the crossing block between rows i and j has at least \(r_i r_j\) absent pairs. A row with all three labels outgoing has no internal pair. If exactly two labels are outgoing, its only possible internal pairs are the loop at the remaining label and the two ordinary pairs incident to that label. The homogeneous red or blue within-row rule makes that loop incompatible with one of the ordinary pairs. Therefore the internal count is at most four; count four means two ordinary pairs and no loop, while count three means one ordinary pair and the outside loop.

The two-pair refinement was checked directly against [the literal predicate](row-link-model.py). Let the common center have column j. A cell in another column is covered by the selected ordinary pair avoiding that column, giving an old triple with all three columns. For a cell in column j, the available predecessor or successor pair is chosen according to the actual color of the highest repeated-column position. If the ordinary-pair row is higher, both column-highest colors agree, preventing the final deletion. If it is lower, the bottom two positions have different columns, again preventing that deletion. Both physical orders and both possible colors are covered. No arbitrary physical row permutation is used.

Hence an outside-R cell of the other row has at most two neighbors in the two-pair row, while an inside-R cell has at most one by independence. This proves the exact bound needed in the primary:

\[
r_i=2,\ a_i=4\quad\Longrightarrow\quad b_{ij}\le6-r_j.
\]

The loop refinement was also checked in every physical color case. In coordinates of the upper and lower rows, an upper loop at column i forces the cell \((i,i-1)\) when upper red and \((i,i+1)\) when upper blue. For a lower loop at column j, the forced cells are:

| Upper and lower color | Forced crossing cell |
| --- | --- |
| Red, red | \((j-1,j)\) |
| Red, blue | \((j,j)\) |
| Blue, red | \((j,j)\) |
| Blue, blue | \((j+1,j)\) |

The mixed-color cases use an actual one-column old edge. The same-color cases use a permitted repeated-column old edge. The final deletion either has the wrong color pattern or fails its bottom-two-column condition. Since the selected loop lies outside R, its forced absent crossing lies outside the outgoing rectangle. One additional missing pair therefore proves

\[
r_i=2,\ a_i=3\quad\Longrightarrow\quad b_{ij}\le8-2r_j.
\]

These are unconditional literal statements for the specified support and internal type. They do not presume simultaneous attainability of aggregate upper bounds.

## Gradient and mass removal

Set \(H=3D-5S\), \(g_i=(Cz)_i\), and \(\lambda=5/16\). Direct summation of the three literal cases gives

\[
\begin{array}{c|c}
\text{Row type}&\text{Verified lower bound on }g_i\\
\hline
r_i=3&H+S\\
r_i=2,\ a_i=4&(H+2S)/3\\
r_i=2,\ a_i=3&(2H+S)/3+z_i.
\end{array}
\]

The diagonal entries are handled correctly. They equal five and one in the first two cases. In the third case the actual diagonal is two, exceeding \(2r_i-3=1\) by one; this accounts for the indispensable \(+z_i\) term.

For the alleged violation

\[
\Phi(z)=z^{\mathsf T}Cz-\lambda H^2<0,\qquad H>0,
\]

the exact coordinate derivative is

\[
\partial_i\Phi
=2\left[g_i-\lambda(3r_i-5)H\right].
\]

For a row with \(r_i=3\), the first gradient bound and \(H\le4S\) give

\[
\partial_i\Phi\ge2(S-H/4)\ge0.
\]

After all such active rows are removed, \(H\le S\). The two remaining removable types give, respectively,

\[
\begin{aligned}
\partial_i\Phi
&\ge H/24+4S/3\ge11H/8,\\
\partial_i\Phi
&\ge17H/24+2S/3+2z_i\ge11H/8+2z_i.
\end{aligned}
\]

Thus the coefficients in equations (13) and (14) of the primary are exact.

Decreasing a selected coordinate cannot increase \(\Phi\) while \(H>0\). If H reached zero before or at the coordinate endpoint, continuity would give a strictly negative value of \(\Phi=\delta\), contradicting retained copositivity. Therefore an alleged violation either already gives this contradiction or permits that coordinate to reach zero with \(H>0\) and \(\Phi<0\) preserved. Only finitely many rows are involved. There is no open-domain minimizer assumption, lost boundary, or division by a possibly vanishing mass.

The Boolean incoming link and outgoing set remain fixed throughout. Removing mass is not an assertion that a changed crossing or internal-count assignment is legal.

## Residual scalar verification

After the removals, every active row with outgoing count two has internal count at most two. Its diagonal deficit is at least three, and the outgoing rectangle makes every coefficient between two such rows nonnegative.

If an active low-support row exists, at most three rows belong to the high-support group. With high mass U, low masses A and B, and \(K=5A+2B\), the primary correctly obtains

\[
H=U-K>0,\qquad
P\ge U^2,\qquad Q\ge-U(4A+2B)\ge-UK.
\]

The low principal value T is nonnegative. Scaling only the high-group masses gives \(Ps^2+2Qs+T\ge0\) for every \(s\ge0\), directly from the retained theorem.

For \(Q<0\), its minimum occurs at the admissible positive value \(s=-Q/P\), yielding \(T\ge Q^2/P\). Here \(P\ge U^2>UK\), so the square comparison has positive operands:

\[
\delta\ge
\left(\sqrt P+\frac Q{\sqrt P}\right)^2
\ge
\left(\sqrt P-\frac{UK}{\sqrt P}\right)^2
\ge(U-K)^2.
\]

The last step follows from the checked identity

\[
v-\frac{UK}{v}-(U-K)
=(v-U)\left(1+\frac Kv\right)\ge0,
\qquad v=\sqrt P\ge U.
\]

For \(Q\ge0\), \(\delta\ge P\ge U^2\) suffices. If there is no active low-support row, the distinct bound \(\delta\ge3U^2/4=3H^2/4\) is retained; the stronger three-row estimate is not incorrectly applied to four high rows. Each case contradicts \(\Phi<0\). If \(H\le0\), the required positive-part bound follows directly from copositivity.

## Sharpness and density

The empty incoming link with all old labels outgoing is an actual legal control by the complete compatibility condition above. For \(S>0\), it has \(\delta=5S^2\), \(D=3S\), and \(H=4S\). Its equality proves that the universal coefficient \(5/16\) cannot be increased.

The numerator calculation was independently expanded with ordered incoming score and outgoing mass:

\[
K_{\rm ext}=15S^3+3tW_L+3t^2D,\qquad
Q_{\rm ext}=3S+t.
\]

It gives precisely

\[
9K_{\rm ext}-5Q_{\rm ext}^3
=t[-27\delta+9Ht-5t^2].
\]

For \(H>0\), expanding the primary's square gives

\[
5\left(t-\frac9{10}H\right)^2
+\frac{351}{80}H^2
=5t^2-9Ht+\frac{135}{16}H^2.
\]

Thus equation (23), including \(351/80\), is correct and strictly negative for every \(t>0\). For \(H\le0\), the margin is at most \(-5t^3\). The all-zero old vector is included: \(S=D=\delta=H=0\), and the same exact margin is \(-5t^3<0\). The zero-new-mass equality statement concerns the nonzero old equality seed.

The conclusion closes arbitrary one-label outgoing extensions only on the fixed old seed with homogeneous masses within each row. It supplies no exclusion for unequal within-row weights, altered old permissions, or multiple inserted labels.

## Source record

| Read source | SHA-256 |
| --- | --- |
| [Primary](row-outgoing-support-deficit.md) | dfcd26c9769241e65b49bb2f6c69bbde37ffd9d5eba15567773468f4b460ff54 |
| [Literal row model](row-link-model.py) | 2dd57647be2d0d5909e3b57ceb612ecda25eea78606e3fd2042702eef1762a17 |
| [Internal completion and loop proof](row-lower-crossing-mechanism.md) | 55230cb73059967f764c67dddf60c197a0bdc3f818187b2ca6ee30ac8b307d1c |
| [Internal factorization](row-internal-factorization.md) | 1f7cb797074706cdb2cc8692d97112cdb53f9d21cc71271813b014292b4d083c |
| [Row-count geometry](row-count-geometry.md) | 1e89fa32c3a1c9ec2db0c1ff499108f99a3af5e329eb2d74c39dd81e6ee91547 |
| [Retained route report](../output/row-route-closure-report.md) | cafa27543d3bb8fb226be0aa5d3d3f330b676d74d6e2fce3d580506d391bbd3e |

This review used hand derivation, complete source reading, metadata checksums, and creation of this review only. No mathematical program, source import, AST processing, compilation, enumeration, solver, proof checker, candidate receiver, or historical replay was performed. No other file was written and no commit was made.
