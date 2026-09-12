# Three-label cooperation

## Result and scope

Three omitted-outgoing labels cannot improve the fixed homogeneous RBRB seed when their old-pair links are full clone links, even when the clones have different images and the mixed supports are arbitrary legal choices. The same conclusion holds for every three old-pair links that each select two ordinary pairs in every old row, provided their individual weighted deficits are nonnegative. In particular, it holds for every three links satisfying the polynomial identity \(W_j(z)\equiv5(\sum_r z_r)^2\).

There is also a general obstruction independent of clone structure: an improving extension must omit \(xyz\), must have more than \(S\) of old mass in the common intersection of its three mixed supports, and must have at least two mixed supports of mass greater than \(2S\). An exact three-coefficient test below decides whether their quadratic term can be positive; a second exact test includes nonzero individual deficits and the new-only cubic.

These are necessary conditions and restricted exclusions. No legal cooperative improving extension is supplied. Equality of a link at one positive row-mass vector is not identified with a polynomial equality for every row-mass vector. The remaining case includes such isolated or lower-dimensional equality, and finite gains from links with strictly positive deficits.

Lacia obtained this result by hand and source reading. No mathematical program, import, AST processing, enumeration, solver, proof checker, or replay was run. The [independent review](row-three-label-cooperation-review.md) checks the complete final note.

## Literal setting

Keep all old edges of the twelve-label ordered RBRB seed in the [literal source](row-link-model.py). Every old cell \(i\) in physical row \(r\) has mass \(w_i=z_r>0\). Set

\[
S=\sum_r z_r,\qquad Q_0=3S,\qquad K_0=15S^3.
\]

The last identity is the retained [homogeneous row identity](row-mass-mechanism.md). Add three labels \(x,y,z\) of positive masses \(a,b,c\). Here \(z\) as a new label is distinguished from the row-mass vector \((z_r)\). Omit every edge \(xxi,yyi,zzi\) with \(i\) old. Old-loop edges such as \(iix\) remain allowed.

For \(j\in\{x,y,z\}\), let \(L^j_{uv}\) indicate the old-pair edge \(uvj\), including \(u=v\), and define

\[
W_j=\sum_{u,v\ \mathrm{old}}w_uw_vL^j_{uv},
\qquad
\delta_j=5S^2-W_j.
\]

Assume \(\delta_j\ge0\) at the chosen positive old masses. With outgoing edges omitted, this is equivalent to the individual restriction being nonimproving for every positive mass \(s\) of its new label: its exact margin is

\[
-27s\delta_j-45Ss^2-5s^3.
\]

Define the mixed supports and their masses by

\[
M_{jk}=\{i:ijk\in E,\ i\ \mathrm{old}\},
\qquad
T_{jk}=\sum_{i\in M_{jk}}w_i,
\qquad 0\le T_{jk}\le3S.
\]

Let \(\varepsilon=\mathbf1_{xyz\in E}\), and let \(p_{jk}=\mathbf1_{jjk\in E}\) for distinct new labels \(j,k\). Write \(a_x=a,a_y=b,a_z=c\). The induced new-only numerator is

\[
K_N(a,b,c)=3\sum_{j\ne k}p_{jk}a_j^2a_k+6\varepsilon abc.
\]

Its legality is exactly \(p_{jk}+p_{kj}\le1\) and, when \(\varepsilon=1\), no new label has both outgoing arcs to the other two. Pure repeated triples are absent. The retained [support-at-most-three theorem](structure.md) gives

\[
9K_N(a,b,c)\le5(a+b+c)^3.
\tag{1}
\]

For positive \(a,b,c\), equality requires \(\varepsilon=1\), a complete directed cycle, and equal masses. In particular, (1) is strict whenever \(\varepsilon=0\). This is an elementary retained hand theorem, not a new finite execution premise.

## Complete compatibility condition

For fixed separately legal old-pair links, the following are necessary and sufficient for a legal omitted-outgoing extension, in addition to legality of the induced new-only template.

* For distinct new labels \(j,k\) and distinct old labels \(u,v\), it is forbidden that all of \(L^j_{uv},L^k_{uv},\mathbf1_{u\in M_{jk}},\mathbf1_{v\in M_{jk}}\) equal one.
* For an old label \(u\), it is forbidden that \(L^j_{uu}=L^k_{uu}=1\) and \(u\in M_{jk}\).
* If \(\varepsilon=1\), then \(M_{xy}\cap M_{xz}\cap M_{yz}\) is empty.

The first two conditions say that \(M_{jk}\) is an independent set of the ordinary graph of \(L^j\cap L^k\), and it avoids its looped vertices. The loop condition cannot be omitted.

For sufficiency, classify a four-label multiset by its number of new-label positions. Zero or one new position is covered by old-seed or individual-link legality. With two new positions, repeated new labels give an absent outgoing face; two distinct new labels give exactly the first or second condition above. With three new positions and an old label, a repeated new label gives an absent outgoing or pure repeated face, while three distinct new labels give the third condition. Four new positions are covered by induced new-only legality. This checks repeated old and new labels as well as distinct labels.

Thus the coefficient tests below are paired with an exact literal compatibility problem. Arbitrary numbers satisfying their inequalities are not presumed realizable.

## Exact margin and mass criterion

Put \(t=a+b+c\). Partitioning allowed triples by their number of new positions gives

\[
\begin{aligned}
Q&=3S+t,\\
K&=15S^3+3(aW_x+bW_y+cW_z)
       +6(abT_{xy}+acT_{xz}+bcT_{yz})+K_N(a,b,c),\\
F:=9K-5Q^3
 &=-27(a\delta_x+b\delta_y+c\delta_z)
   -45St^2+54(abT_{xy}+acT_{xz}+bcT_{yz})
   +9K_N(a,b,c)-5t^3.
\end{aligned}
\tag{2}
\]

For fixed positive ratios \(\alpha+\beta+\gamma=1\), write \(a=\alpha t,b=\beta t,c=\gamma t\), and define

\[
\begin{aligned}
\Delta&=\alpha\delta_x+\beta\delta_y+\gamma\delta_z,\\
H&=54(T_{xy}\alpha\beta+T_{xz}\alpha\gamma+T_{yz}\beta\gamma)-45S,\\
G&=5-9K_N(\alpha,\beta,\gamma)\ge0.
\end{aligned}
\]

Then

\[
F=t(-27\Delta+Ht-Gt^2).
\tag{3}
\]

If all three deficits vanish, a positive quadratic contribution exists precisely when

\[
T_{xy}\alpha\beta+T_{xz}\alpha\gamma+T_{yz}\beta\gamma>\frac56S.
\tag{4}
\]

At such a ratio, sufficiently small positive \(t\) gives improvement. If at least one deficit is positive, then \(\Delta>0\), so no arbitrarily small insertion at that fixed ratio improves.

The next section proves that \(H>0\) forces \(\varepsilon=0\); consequently \(G>0\) whenever \(H>0\). Therefore, for any fixed actual pattern and positive ratio, improvement at some \(t>0\) is equivalent to

\[
H>0,\qquad H^2>108\Delta G.
\tag{5}
\]

Indeed, if \(H\le0\), (3) is nonpositive. Otherwise the bracket is maximized at \(t=H/(2G)\), and its value there is \(H^2/(4G)-27\Delta\). Equality in the second inequality of (5) gives zero margin, not improvement. For rational old masses and ratios satisfying (5), the displayed maximizing mass is rational; denominator clearing gives exact integer masses for that already legal pattern.

## Common-support obstruction

For an old label \(i\), consider the graph on \(x,y,z\) whose edges record membership in the three mixed supports. If that graph has at most two edges, its contribution to

\[
T_{xy}\alpha\beta+T_{xz}\alpha\gamma+T_{yz}\beta\gamma
\]

is at most \(w_i/4\). Any two edges share a center, so their ratio-products sum to at most \(\alpha(1-\alpha)\le1/4\), after naming that center. A graph with three edges contributes at most \(w_i/3\), since \(\alpha\beta+\alpha\gamma+\beta\gamma\le1/3\).

Let

\[
I=M_{xy}\cap M_{xz}\cap M_{yz},
\qquad U_I=\sum_{i\in I}w_i.
\]

Summing the preceding bounds proves

\[
\begin{aligned}
T_{xy}\alpha\beta+T_{xz}\alpha\gamma+T_{yz}\beta\gamma
 &\le\frac{3S-U_I}{4}+\frac{U_I}{3}
  =\frac34S+\frac1{12}U_I,\\
H&\le-\frac92S+\frac92U_I.
\end{aligned}
\tag{6}
\]

Thus \(U_I\le S\) excludes improvement at every ratio and every positive new mass, by (1)–(3). This includes equality \(U_I=S\), since a nonpositive quadratic and cubic cannot produce a positive margin.

If \(xyz\) is present, literal compatibility forces \(I=\varnothing\). In that case

\[
F\le-27(a\delta_x+b\delta_y+c\delta_z)-\frac92St^2<0.
\tag{7}
\]

Every improving pattern must consequently have \(xyz\) absent and \(U_I>S\). For old labels \(u,v\in I\), including \(u=v\), at most one of \(L^x_{uv},L^y_{uv},L^z_{uv}\) can be selected. Otherwise the first or second compatibility condition fails for the corresponding pair of new labels. An improving pattern therefore requires a common mixed support of substantial old mass on which its three old-pair links have pairwise disjoint selections.

## Exact three-coefficient quadratic test

Write \(U=T_{xy},V=T_{xz},W=T_{yz}\). Their bounds are \(0\le U,V,W\le3S\). Define

\[
D=2(UV+UW+VW)-U^2-V^2-W^2.
\]

If one coefficient is at least the sum of the other two, the maximum of

\[
f(\alpha,\beta,\gamma)=U\alpha\beta+V\alpha\gamma+W\beta\gamma
\]

on the nonnegative unit simplex is one quarter of that largest coefficient. For example, if \(W\ge U+V\), then

\[
f\le W\bigl(\max(\alpha\beta,\alpha\gamma)+\beta\gamma\bigr)
=W\max\bigl(\beta(1-\beta),\gamma(1-\gamma)\bigr)
\le\frac W4.
\]

Taking \(\alpha=0,\beta=\gamma=1/2\) attains this bound. In particular \(f\le3S/4<5S/6\), so no positive quadratic direction exists.

Otherwise all three strict triangle inequalities hold. They imply \(U,V,W>0\) and \(D>0\): for example, the triangle inequalities give \(|U-V-W|<2\sqrt{VW}\), so \(D=4VW-(U-V-W)^2>0\). On eliminating \(\gamma\), the Hessian of \(f\) is

\[
\begin{pmatrix}
-2V&U-V-W\\
U-V-W&-2W
\end{pmatrix},
\]

which is negative definite. The unique stationary point is positive and has ratios

\[
\alpha:\beta:\gamma
=W(U+V-W):V(U+W-V):U(V+W-U).
\tag{8}
\]

The three expressions sum to \(D\). Substitution, or the stationary equations, gives

\[
\max f=\frac{UVW}{D}.
\tag{9}
\]

Thus a positive quadratic direction exists exactly when

\[
U+V>W,\quad U+W>V,\quad V+W>U,
\qquad
6UVW>5SD.
\tag{10}
\]

This is a complete coefficient test, with no executed grid or list of legal profiles behind it. At zero deficits it is also an exact criterion for local improvement of an actual compatible pattern. At positive deficits it is only necessary for improvement; (5) still has to hold at some ratio, and its optimal ratio need not be (8).

A useful immediate consequence is that any improving pattern needs at least two of \(T_{xy},T_{xz},T_{yz}\) to exceed \(2S\). If two coefficients are at most \(2S\), monotonicity in the coefficients bounds \(f\) by the case \((U,V,W)=(2S,2S,3S)\), up to permutation. For this case, \(D=15S^2\), so (9) gives

\[
f\le\frac45S,\qquad H\le-\frac95S<0.
\tag{11}
\]

## Clone and row-pair equality obstruction

Fix any old clone image \(v\). Its full clone old-pair link is

\[
L^v_{ij}=\mathbf1_{vij\ \mathrm{is\ an\ old\ edge}}.
\]

The [clone identity](row-two-label-low-score.md) gives \(W_v=5S^2\) at every positive homogeneous row-mass vector.

**Row lemma.** The restriction of a full clone link to the three ordinary pairs of any old row contains exactly two pairs.

To prove this, let \(q\) be the column of \(v\). The ordinary pair avoiding \(q\) forms an all-three-column old triple with \(v\), so it is selected. Each of the other two pairs contains the target-row cell in column \(q\), and therefore gives a repeated-column triple. Its highest repeated-column color is the same in these two triples. Exactly one of the two singleton columns passes the directional part of the old predicate.

The final deletion does not remove that surviving triple. If \(v\) is above the target row, the two bottom positions are the target-row cells in different columns, so the deletion's equal-bottom-column requirement fails. If \(v\) is in or below the target row, the highest positions in the two occupied columns both have the target row's color, so the required blue-left/red-right pair of colors fails. This includes \(v\) coinciding with a target-row cell: the coincident positions are repeated labels, but the same directional and final-deletion checks apply. Hence exactly two ordinary pairs survive.

For two clone links, the two selected pairs in any given row intersect in an ordinary pair. Mixed legality forbids including both endpoints of that common pair in their mixed support. Therefore every mixed support between two full clone links contains at most two cells of each old row:

\[
T_{xy},T_{xz},T_{yz}\le2S.
\tag{12}
\]

The same proof of (12) applies to any three old-pair links that each select two ordinary pairs per old row, whether or not they are clones. Loops can only impose further exclusions. Under the standing nonnegative-deficit assumptions, (2) and (1) give

\[
\begin{aligned}
F
&\le-27(a\delta_x+b\delta_y+c\delta_z)
     -45St^2+108S(ab+ac+bc)\\
&\le-27(a\delta_x+b\delta_y+c\delta_z)-9St^2<0.
\end{aligned}
\tag{13}
\]

Here \(ab+ac+bc\le t^2/3\). Thus this complete structural family is closed for all positive new masses, every legal mixed support, and every legal new-only template.

In particular, consider any legal link with the polynomial identity \(W(z)\equiv5S^2\), for all positive homogeneous row masses. Comparing diagonal coefficients gives \(a_r=5\) in every row. If \(m_r\) and \(\ell_r\) count its selected ordinary pairs and loops in row \(r\), then \(a_r=2m_r+\ell_r\). The retained row lemma gives \(m_r\le2\) and \(\ell_r\le3-m_r\). Thus \(a_r=5\) forces \(m_r=2,\ell_r=1\). Any three such identity links satisfy (13).

An improving pattern must escape this row structure. Since at least two mixed masses exceed \(2S\), each of those two supports must contain all three cells of at least one physical row. In each corresponding row, its two old-pair links cannot both contain two ordinary pairs. This is a literal necessary loss of internal-pair structure, not merely a numerical change of coefficients.

Deleting old-pair edges from clones preserves nonnegative deficits but can destroy the row lemma's intersection premise. Such deleted-clone families are not all closed by (13); the complete tests (5) and (10) and the common-support condition remain applicable. This note supplies no deletion pattern that passes them with full legality.

## Remaining question and provenance

The exact unresolved three-label mechanism in this setting requires \(xyz\) absent, a common mixed support of old mass greater than \(S\), at least two mixed masses greater than \(2S\), compatible old-pair links that lose the row intersection structure above, and an actual positive ratio satisfying (5). For zero deficits at the chosen masses, (10) is sufficient once all literal compatibility conditions are met. For positive deficits, the linear loss also has to be overcome.

The coarse formal choice \(U=V=W=3S\) would satisfy (10), but it is impossible at zero deficits: its three old-pair links would be pairwise disjoint on every old pair, giving \(W_x+W_y+W_z\le(3S)^2=9S^2\), whereas zero deficits require their sum to be \(15S^2\). With nonzero deficits this corner instead has \(\delta_x+\delta_y+\delta_z\ge6S^2\), so its positive formal quadratic alone is insufficient. The present hand analysis does not turn a coefficient test into evidence of an actual improving construction.

The best actual verified limiting density remains \(5/9\). This note does not resolve arbitrary three-label cooperation, permit outgoing repeated-new-label/old-label edges, change the old seed, or authorize a mathematical execution.

The complete entry and the following retained sources were read. The new argument does not use the historical paired SAT exclusion.

| Source | SHA-256 |
| --- | --- |
| [Entry](../ENTRY.md) | 12827446f6d9bb6c137a4ce3d6745de11111122b5f2830bd7a99eb9c100aebd1 |
| [Literal row source](row-link-model.py) | 2dd57647be2d0d5909e3b57ceb612ecda25eea78606e3fd2042702eef1762a17 |
| [Homogeneous row identity and internal bound](row-mass-mechanism.md) | c986ddf74433d838cd01adde98f73197ab5ab0e48254f085ab535fcd189c1afa |
| [Two-label identity and clone derivative](row-two-label-low-score.md) | f5c533c61bc31e94b639826e47775afd04b978c6d85ecff437f34cafafcf5dbf |
| [Three-label support theorem](structure.md) | b9a28f346cbcc82e2f46470c27b5b8e00031d1df9652b7c0f484229689417a89 |
