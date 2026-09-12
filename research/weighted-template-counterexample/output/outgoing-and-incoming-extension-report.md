# Outgoing and incoming extension report

## Result

Every one-label extension of the fixed twelve-label RBRB seed is now nonimproving at arbitrary nonnegative homogeneous row masses, including every legal outgoing repeated-label edge. Retain every old edge, give each cell of row i mass $z_i$, and put $S=\sum_i z_i$. For an actual legal old-pair link L and compatible outgoing support R, define

\[
\delta=5S^2-W_L(z),\qquad D=w(R),\qquad H=3D-5S.
\]

The new sharp inequality is

\[
\delta\ge\frac5{16}H_+^2.
\tag{1}
\]

It makes the full density margin strictly negative for every positive inserted mass. The [preceding report](row-route-closure-report.md) closed this route only when outgoing edges were omitted; that omission is no longer required. Unequal masses within a row, altered old edges, and cooperative insertion remain outside the complete one-label theorem.

The entire cyclic incoming deletion family on the exceptional seven-label seed is also nonimproving, for arbitrary nonnegative weights and all incoming and legal outgoing choices in that family. A new cubic averaging lemma closes the previously remaining three-column unequal-weight region. Arbitrary alternative old-repeat permissions are a different mechanism. With complete incoming support in one row and complete outgoing support in the other, their exact optimum is attained among 84 fixed templates; six are excluded, leaving 26 cyclic rotation orbits to investigate.

For the previously hard cross-row clone pair, a coupled private-deletion bound excludes every extension whose mixed support is all twelve old labels, allowing unequal positive new masses and all legal outgoing and new-only edges. Proper mixed supports remain open.

These are restricted construction results. The ordinary tetrahedron-free asymptotic counterexample objective remains unresolved, and the best actual verified limiting density remains $5/9$. The new proofs are hand derivations with independent full reviews. They retain the earlier computational premises used by the universal row-link and six-label theorems; those certificates were not replayed.

## Sharp outgoing-support loss

The [support-deficit proof](../work/row-outgoing-support-deficit.md), with its [full review](../work/row-outgoing-support-deficit-review.md), treats every actual legal link, without clone containment. Full legality of the outgoing edges $xxu$, $u\in R$, is exactly the omission of every selected link pair inside $R^2$, including loops. All multisets with at least three x occurrences have the absent face $xxx$.

Put $r_i=|R\cap\text{row }i|$ and $C=5J-A$, where A is the row-count matrix of L. The retained universal link theorem gives $z^{\mathsf T}Cz\ge0$ for every nonnegative homogeneous row vector. The proof uses this unconditional copositivity, rather than the old matrix filters that applied only under an incoming-only improvement hypothesis.

The outgoing square gives $b_{ij}\le9-r_ir_j$. A row with $r_i=3$ has no internal pair. A row with $r_i=2$ has internal count at most four; at count four it has two ordinary pairs through its one cell outside R, and at count three it has one ordinary pair and the loop at that cell. Literal old triples give the stronger crossing bounds

\[
r_i=2,\ a_i=4:\ b_{ij}\le6-r_j,
\qquad
r_i=2,\ a_i=3:\ b_{ij}\le8-2r_j.
\tag{2}
\]

Both physical row orders, both colors, repeated old labels, and the final deletion in the seed predicate are checked directly. In the loop case its forced missing crossing lies outside the outgoing rectangle, so the extra loss is real.

Suppose $\Phi=z^{\mathsf T}Cz-(5/16)H^2<0$ with $H>0$. The resulting coordinate gradients permit successively decreasing the masses of rows with $r_i=3$, and then of rows with $r_i=2,a_i\ge3$, until those masses vanish. The Boolean link and support stay fixed. Along each decrease $\Phi$ cannot increase; reaching $H=0$ would contradict universal copositivity, so no zero-mass boundary is lost.

In the remaining alleged violation, the rows with outgoing count two have diagonal deficits at least three and nonnegative mutual coefficients. If a lower-support row is active, at most three high-support rows remain. Their mass U and principal deficit P satisfy $P\ge U^2$. Writing the lower-support masses as A,B for counts zero and one gives $H=U-5A-2B>0$. The cross term is at least $-U(5A+2B)$. Copositivity under joint scaling of the high group then gives $\delta\ge H^2$. If no lower-support row is active, the four-row bound is $\delta\ge3H^2/4$. Either contradicts $\Phi<0$, proving (1).

For the empty link and $R$ equal to all old cells, $D=3S$, $\delta=5S^2$, and $H=4S$. This is an actual legal construction attaining (1), so its coefficient $5/16$ is optimal.

For a new mass $t>0$, the exact full extension has

\[
K=15S^3+3tW_L+3t^2D,\qquad Q=3S+t,
\]

\[
9K-5Q^3=t[-27\delta+9Ht-5t^2].
\tag{3}
\]

If $H\le0$, this is at most $-5t^3<0$. If $H>0$, (1) gives

\[
9K-5Q^3
\le-t\left[5\left(t-\frac9{10}H\right)^2+\frac{351}{80}H^2\right]<0.
\tag{4}
\]

The old all-zero vector is included. No equality classification of incoming links is needed. The earlier exact outgoing improvement test is therefore impossible for every actual structure within this fixed homogeneous-row route.

## Complete cyclic incoming family

The [new incoming proof](../work/exceptional-three-column-incoming.md), with its [full review](../work/exceptional-three-column-incoming-review.md), closes the entire family introduced in the [preceding seed construction](../work/exceptional-seed-cooperation.md). Its old labels are $T_i,B_i$ in three cyclic columns. Starting from the full cyclic old template, each incoming edge $xaa$ is paired with deletion of exactly a's opposite-row successor repeat. The new distinct link is every $xT_iB_j$, and outgoing support is any single-row set disjoint from incoming support.

The retained exact permission envelope permits deleting nonpositive incoming alternatives and saturating outgoing support. If a nonempty beneficial incoming support misses a column, the earlier strictly convex transfer reaches a dominating six-label endpoint; empty incoming support uses the retained strict one-label scalar bound. Otherwise choose outgoing row T. A beneficial incoming $T_i$ requires $t_i>s$, which prevents beneficial incoming $B_{i-1}$. Column coverage propagates all T labels into the incoming set and excludes all B labels. That choice is dominated by adding outgoing B and swapping row names. If there is no incoming T label, coverage instead gives exactly $I=B,O=T$.

Thus one fixed legal template suffices. Its numerator is

\[
K_*=K_{\rm cyc}(t+b)+6sUV
+3\sum_i b_i^2(s-t_{i+1})+3s^2U.
\tag{5}
\]

It is bounded on its entire nonnegative weight domain, without the beneficial-choice inequalities used to obtain the reduction.

The reusable averaging lemma concerns a fixed cyclically invariant polynomial of degree at most three on the product of fixed-row-sum simplices. The orbit of an interior local maximum has negative semidefinite restricted Hessians. Their average is the Hessian at the row-uniform point because the Hessian is affine. The gradient at that point vanishes along the row-sum tangent space. Along the line to the local maximum, write the remaining polynomial as $q\lambda^2+c\lambda^3$. The Hessian bound gives $q\le0$, while stationarity and local curvature at $\lambda=1$ give $2q+3c=0$ and $2q+6c\le0$. Hence $q=c=0$: every interior local maximum has the uniform-row value.

At that uniform point, put $r=t/s$, $v=b/s$ for $s>0$ and $Q=3(t+b)+s$. The normalized deficit $(5Q^3-9K_*)/(9s^3)$ is

\[
(6+9r)v^2+(5-24r)v+15r^2-4r+\frac59>0.
\tag{6}
\]

Its constant term is positive. Up to $r=5/24$ the other coefficients are nonnegative; above that point its discriminant is the negative of an explicitly positive increasing cubic divided by three. Boundary maxima use the accepted arbitrary-weight six-label theorem. This proves nonimprovement for the canonical template and therefore the whole cyclic deletion family, with strictness when all seven weights are positive. Equality on zero-weight boundaries is not classified.

## Arbitrary old-repeat construction

The [complete-row optimizer](../work/exceptional-complete-row-incoming.md), with its [review](../work/exceptional-complete-row-incoming-review.md), retains the exceptional distinct seed and fixes $I=B,O=T$, while allowing every legal old repeat. Bottom sources can target at most one other bottom label. Their weighted optimum is attained by a forward or reverse three-cycle; each inward star is dominated by a cycle. Top choices are independent of bottom reciprocity and have exact states

\[
\begin{array}{c|c}
\text{State}&\text{Old targets of }T_i\\\hline
F&\{T_{i+1},B_{i+1}\}\\
R&\{T_{i-1},B_i\}\\
Z&\{B_i,B_{i-1}\}\\
f&\{B_{i+1}\}.
\end{array}
\tag{7}
\]

Only a successive $(F,R)$ is forbidden. The better of Z and f has target mass $\max(V-b_{i+1},b_{i+1})$. With ties assigned to Z, at most one position needs f. The [finite state reduction](../work/exceptional-repeat-state-reduction.md), with its [review](../work/exceptional-repeat-state-reduction-review.md), therefore supplies 18 profiles without f and $3\cdot8$ with one f, for 42 top profiles and 84 fixed templates including the two bottom directions. This is an exact family of actual legal templates, independent of the weights.

The six templates with constant top profiles F,R,Z and either bottom cycle are cyclically invariant. The averaging lemma applies to each fixed polynomial separately. F and R share the strict canonical uniform value; Z has an additional exact quadratic deficit whose discriminant is controlled by a positive increasing quartic. All six are consequently excluded at arbitrary weights, strictly on seven positive labels. The other 78 templates form 26 orbits of size three under column rotation. No full isomorphism quotient or exclusion of those remaining continuous problems is claimed.

For any old weights, the exact maximizing numerator is

\[
K_{\max}=K_D+3\Phi_B+3\Phi_T
+6sUV+3s\sum_i b_i^2+3s^2U,
\tag{8}
\]

where $K_D=6A_0A_1A_2+6\sum_i t_ib_iA_{i+1}$ and the two explicit state maxima give $\Phi_B,\Phi_T$. All terms are jointly attainable. At fixed old weights its deficit is $\Delta+as+bs^2+5s^3$, with $\Delta\ge0$ from the old six-label bound. The optimizer note gives an exact necessary-and-sufficient positive-mass test at the larger derivative root. For rational old weights, a strict successful test would yield an actual rational construction by choosing a nearby positive rational inserted mass on the fixed attaining template; none has been found.

The integer control $t=(1,1,1)$, $b=(3,1,2)$, $s=4$ attains $K=1104$, improving the cyclic choice's $1086$ at the same total $Q=13$. Its full permissions are specified and legal, but $9K-5Q^3=-1049$. It demonstrates a real gain from changing old repeats, not a counterexample.

The cubic averaging lemma cannot be applied to the whole piecewise permission maximum merely from its cyclic symmetry. Different active profiles supply different polynomials. That distinction is why the 26 remaining profile orbits remain an actual construction question.

## Hard clone phase with full mixed support

The [new hard-phase proof](../work/row-cross-row-hard-phase.md), with its [full review](../work/row-cross-row-hard-phase-review.md), studies the clone images $(0,0)$ and $(1,2)$ on the fixed RBRB seed, at positive homogeneous old row masses and positive new masses $\alpha,\beta$. The preceding [exact completion](../work/row-cross-row-clone.md) permits arbitrary deleted sublinks, outgoing supports $R_x,R_y$, mixed support C, and legal new-only indicators p,q.

Let G,J be the full containing links, $I=G\cap J$, and let $\pi,\theta$ be the ordered induced scores in their private graphs $G\setminus I$, $J\setminus I$. With $D_x=w(R_x)$ and $D_y=w(R_y)$, a direct row-count and matching argument gives the new paired bound

\[
\pi(R_x)+\theta(R_y)
\ge\frac23(D_x+D_y-3S)_+^2.
\tag{9}
\]

The complete private within-row and cross-row matrices are given and checked in the primary. In the two private layers, disjoint matchings force surviving cross pairs whenever the combined outgoing selection in a row exceeds three cells. Together with the exact within-row minima, these yield (9). Its coefficient cannot be increased uniformly over positive old row masses.

The exact completion cost separates private deletions from the compulsory mixed cost. Put $m=\min(\alpha,\beta)$ and let $\kappa(C)$ be the ordered score of I on C. Every actual completion must pay weighted deficit at least

\[
\begin{aligned}
E\ge{}&m\left[\kappa(C)+\frac23(D_x+D_y-3S)_+^2\right]\\
&+(\alpha-m)(D_x-S)_+^2
+(\beta-m)(D_y-S)_+^2.
\end{aligned}
\tag{10}
\]

This bound holds for every actual mixed support. It is a necessary constraint, not a claim that arbitrary scalar masses satisfying it are jointly realizable.

For the full old set V, the intersection has $\kappa(V)=2S^2-2z_0(S-z_0)\ge3S^2/2$. Using (10), the no-new-only branch has a strictly negative discriminant for every positive new-mass ratio. The proof covers both the small-ratio range and its complement analytically, retaining the support caps.

Full C does not force p=q=0. A permitted edge $xxy$ instead forces $R_x=\varnothing$, and $xyy$ forces $R_y=\varnothing$. Those cases use additional half-square bounds on each private graph, coupled to the intersection score, and an exact piecewise one-variable maximum for the remaining outgoing mass. All ranges have strict polynomial certificates. The full-support exclusion therefore includes both legal new-only possibilities and their required empty-outgoing boundaries.

The result is strict for all the positive homogeneous old masses and positive new masses in its stated scope. It closes the full mixed support of this particular hard image pair, without excluding its proper mixed supports or other image pairs. The earlier positive relaxed coefficient point already failed literal feasibility; the new theorem rules out every actual full-support choice, not just that point.

A separate retained scalar result further restricts the remaining support. If $T\le2S$, the hard pair's individual induced-square bounds, support caps, and new-only disjointness satisfy every condition of the [accepted distinct-clone coefficient relaxation](../work/row-distinct-clone-outgoing.md), with its [full review](../work/row-distinct-clone-outgoing-review.md): its mixed deficit requirement is then only $\delta_x+\delta_y\ge0$. That relaxation is strictly nonimproving for all positive new masses. Combining this implication with the new full-support theorem, and using positivity of all old cell masses, any improving hard-pair instance must therefore have a proper mixed support with

\[
2S<T<3S.
\tag{11}
\]

This transfers the scalar inequality at a verified parameter point; it does not assert that the hard containing graphs are the earlier top-row image pair.

## Evidence and remaining task

All five new primary notes have complete independent hand reviews. The [ledger](../work/outgoing-and-incoming-extension-ledger.json) records the exact scopes, direct source hashes, proof commits, and absence of new mathematical execution. The final [assembly review](../work/outgoing-and-incoming-extension-report-review.md) checks the report and handoffs separately from the full primary reviews.

This continuation used hand derivations, direct source reading, metadata hashes and local-link checks, and commits of explicit frozen paths. No mathematical allocation was opened; no mathematical source was imported, compiled, or executed; no formula, enumeration, solver, proof checker, candidate receiver, or historical replay ran. No new mathematical CPU/RSS interval or runtime archive is claimed. Ordinary preparation and review costs are not described as zero, and no unused historical allowance is carried forward.

The one-label homogeneous-row route and the cyclic incoming deletion family are now completely closed within their exact scopes. Concrete remaining mechanisms include the 26 exceptional old-repeat profile orbits, proper mixed supports with $2S<T<3S$ in the hard clone pair, other incoming supports, unequal cell masses within old rows, changed old permissions, and cooperative extensions. The ordinary strict asymptotic density counterexample has not been constructed or ruled out.
