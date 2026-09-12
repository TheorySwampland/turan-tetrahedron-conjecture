# Conditional full four-row criterion

## Premise and result

Let C be a real symmetric four-by-four matrix. The explicit premise of this note is

\[
\text{every three-row principal matrix of C is copositive.}
\tag{P}
\]

Equivalently, the quadratic form is nonnegative at every nonnegative vector on the boundary of the four-dimensional nonnegative orthant. This also covers supports of size one and two. This note does not establish (P) for every legal RBRB link. Applying the reduction to the entire fixed-seed target requires a separately completed and frozen proof of all proper-support exclusions.

Under (P), C is noncopositive if and only if

\[
D=\det C<0,
\qquad
v=\operatorname{adj}(C)\mathbf1>0
\quad\text{componentwise}.
\tag{1}
\]

Whenever this happens, every proper principal matrix of C is positive semidefinite, every diagonal is strictly positive, and every two-row principal determinant is strictly positive. Three-row principal determinants are nonnegative and need not be strictly positive.

For the integral row-count matrix `C=5J-A`, criterion (1) supplies an integer mass vector directly. With `S=∑v_i`, the fixed extension multiplier `M=2` always gives exact margin at least 67, and the resulting total template mass is at most 72001. If `|D|≥2`, `M=1` already suffices.

Lacia read the complete entry and the retained [five-support criterion](row-mass-mechanism.md), [cofactor bounds](row-cofactor-preflight.md), and [exact extension identity](row-link.md). The argument was checked independently by hand, with a separate [full-note review](row-four-support-review.md). No mathematical program, model import, enumeration program, solver, proof checker, or external theorem lookup was used. No frozen implementation was changed.

## Positive semidefiniteness of proper principals

Suppose C has a negative quadratic value at some nonnegative vector z. Premise (P) forces every coordinate of z to be positive.

If a proper principal matrix were not positive semidefinite, there would be a real vector w supported on that proper subset with `wᵀCw<0`. The vector w must have both signs: otherwise w or its negative would violate the proper-support copositivity premise. Choose its sign so that `zᵀCw≤0`. Because w has a negative coordinate, the ray `z+t w`, `t≥0`, first reaches the boundary of the nonnegative orthant at a finite positive time. Up to and including that time,

\[
(z+tw)^{\mathsf T}C(z+tw)
=z^{\mathsf T}Cz+2t z^{\mathsf T}Cw+t^2w^{\mathsf T}Cw<0.
\]

This contradicts (P) at the endpoint. Therefore every proper principal matrix is positive semidefinite. This conclusion uses both a negative full-support vector and premise (P); it is not a consequence of proper copositivity alone.

## Determinant and cofactor sign

Minimize the quadratic form on the compact unit simplex. The minimum is negative, and (P) forces every minimizer u to have positive coordinates. Stationarity gives

\[
Cu=\lambda\mathbf1,
\qquad
\mathbf1^{\mathsf T}u=1,
\qquad
\lambda=u^{\mathsf T}Cu<0.
\tag{2}
\]

On the tangent space `T={w:∑w_i=0}`, the form is positive semidefinite by local minimality. It is actually positive definite. If a nonzero tangent vector w had zero quadratic value, then `uᵀCw=λ∑w_i=0`, so the form would be constantly λ along `u+t w`. A nonzero tangent vector has both signs, and moving along this line reaches a simplex boundary, contradicting (P).

Choose any basis of T and prepend u. In this basis, C is congruent to a block diagonal matrix with the one-by-one block λ and a positive definite three-by-three block. Its determinant is therefore negative. In particular C is invertible and has exactly one negative direction in this congruence decomposition.

Equation (2) now gives `C⁻¹1=u/λ<0`. Since D is negative,

\[
v=\operatorname{adj}(C)\mathbf1
=D C^{-1}\mathbf1>0.
\]

Conversely, (1) gives the exact identity

\[
Cv=D\mathbf1,
\qquad
v^{\mathsf T}Cv=D\sum_i v_i<0.
\tag{3}
\]

Thus v itself is a positive negative-direction witness. This converse does not require premise (P); that premise is what makes (1) necessary and removes all other supports and determinant-sign branches from the complete criterion.

## Strict pair minor

Every two-row principal matrix is positive semidefinite by the preceding argument. Suppose a pair on indices i,j were singular, and let w be a nonzero null vector on that pair, extended by zero elsewhere. Each of the two three-row principal matrices containing the pair is positive semidefinite, and w has zero quadratic value in each.

In a positive semidefinite matrix B, a vector of zero quadratic value is a null vector: for every real y, the expression

\[
(w+ty)^{\mathsf T}B(w+ty)
=2t w^{\mathsf T}By+t^2 y^{\mathsf T}By
\]

must be nonnegative for both signs of sufficiently small t, forcing `wᵀBy=0`. Applying this to both containing triples shows that every coordinate of Cw is zero. This contradicts invertibility. Hence every pair principal matrix is positive definite, and in particular every diagonal is positive.

Write `d_i=C_ii=5-a_i` and `c_ij=C_ij=5-b_ij`. A necessary condition for an improving full-support candidate under (P) is

\[
d_i>0,
\qquad
c_{ij}^2<d_i d_j.
\tag{4}
\]

For integer counts this becomes the exact integer inequality

\[
(5-b_{ij})^2\le(5-a_i)(5-a_j)-1.
\tag{5}
\]

Both signs of `c_ij` are restricted. In particular, two count-four rows have `d_i=d_j=1`, so their cross count must be exactly five. A count-four row paired with a row of count one, two, or three must have cross count between four and six. These are conditions on a remaining improving candidate, not unconditional inequalities for every legal link.

## Three-row determinant

For distinct indices i,j,k, the necessary determinant inequality is

\[
\Delta_{ijk}
=d_i d_j d_k+2c_{ij}c_{ik}c_{jk}
-d_i c_{jk}^2-d_j c_{ik}^2-d_k c_{ij}^2
\ge0.
\tag{6}
\]

With (4), this is also sufficient for that principal matrix to be positive semidefinite. A direct square decomposition proves the claim. Put `m_ij=d_i d_j-c_ij²>0`. Its form on coordinates X,Y,Z is

\[
\begin{aligned}
&d_i\left(X+\frac{c_{ij}Y+c_{ik}Z}{d_i}\right)^2\\
&\quad+\frac{m_{ij}}{d_i}
\left(Y+\frac{d_i c_{jk}-c_{ij}c_{ik}}{m_{ij}}Z\right)^2
+\frac{\Delta_{ijk}}{m_{ij}}Z^2.
\end{aligned}
\tag{7}
\]

Thus a future exact representation may use the six strict pair inequalities and four non-strict three-row determinant inequalities as candidate filters, followed by (1). Neither these filters nor negative D alone constitutes an improving-link certificate.

## Exact integer extension

Now assume A comes from an actual legal old-pair link on the fixed RBRB seed, with all outgoing edges `xxi` omitted as in the retained route. Every C entry has absolute value at most five. If (1) holds, v has positive integer coordinates, so

\[
S=\sum_i v_i\ge4,
\qquad
\delta=-v^{\mathsf T}Cv=|D|S.
\tag{8}
\]

Give each of the three old labels in row i mass `v_i`. The equality seed has total mass `Q=3S` and numerator `K=15S³`. The actual link numerator is

\[
W(v)=v^{\mathsf T}Av=5S^2+|D|S.
\]

Scale all twelve old label masses by the positive integer M, add a new label of mass one, retain the old edges, and add the legal selected pair link. The exact total mass and density margin are

\[
Q'=3MS+1,
\]

\[
\begin{aligned}
9K'-5(Q')^3
&=27M^2\bigl(W(v)-5S^2\bigr)-45MS-5\\
&=\bigl(27M^2|D|-45M\bigr)S-5.
\end{aligned}
\tag{9}
\]

The canonical integer v in (3) is used here without a change of normalization. Since `|D|≥1`, the universal choice `M=2` gives

\[
9K'-5(Q')^3
=(108|D|-90)S-5
\ge18S-5\ge67.
\tag{10}
\]

When `|D|≥2`, `M=1` instead gives at least `9S-5≥31`. When `|D|=1`, `M=1` has negative margin `-18S-5`, so the two-case multiplier rule is exact for these canonical masses.

Each three-by-three cofactor has six terms of absolute value at most 125. Each coordinate of v sums four cofactors, so

\[
1\le v_i\le3000,
\qquad S\le12000.
\]

For `M=2`, every old cell mass is at most 6000, and `Q'≤72001`. For `M=1`, `Q'≤36001`. These are conservative constructive bounds, not proposed enumeration ranges. An actual legal link satisfying (1) would therefore give an explicit finite weighted template and, through the retained blow-up argument, an ordinary simple tetrahedron-free family with strict limiting density above five ninths. No such actual link is supplied in this note.

## Scope control

The candidate filters must not be imposed as universal legal-link theorems. For an actual legal example, choose only an internal P pattern in each row and no cross-row pair. Use `e_0` with loops 0,2 in red rows and `e_0` with loops 1,2 in blue rows. Each internal row pattern is legal by the repeated-label rule; every old triple spanning rows has a missing cross pair. The resulting matrix is `A=4I`, so `C=5J-4I` is entrywise nonnegative and copositive. Nevertheless every pair determinant is `1-25=-24`, and `det C=-1024`. Its adjugate row-sum vector is `-64·1`, so criterion (1) correctly rejects it. This also shows why negative determinant alone is insufficient.

Strictness of three-row determinants would discard valid instances of the conditional matrix theorem, even inside the current aggregate score range. Consider the **formal aggregate control**

\[
C_*=\begin{pmatrix}
3&-1&-1&1\\
-1&1&0&-1\\
-1&0&1&-1\\
1&-1&-1&2
\end{pmatrix}.
\]

Its six pair determinants are strictly positive, and its triple determinants in order `012,013,023,123` are `(1,2,2,0)`. By (7), every proper principal is positive semidefinite. Schur reduction on rows 1,2 leaves `[[1,-1],[-1,0]]`, so `det C_*=-1`. Direct multiplication gives

\[
C_*\begin{pmatrix}3\\8\\8\\6\end{pmatrix}
=-\mathbf1,
\]

and hence its adjugate row-sum vector is `(3,8,8,6)>0`. The corresponding formal A has diagonal `(2,4,4,3)` and unit score 79. No 78-bit legal realization of this control is asserted. It demonstrates that the proposed necessary three-row inequalities must retain equality; it is not an actual counterexample construction.

All conclusions about completeness remain conditional on (P). The note authorizes no new model generation, arithmetic run, native campaign, or unconditional cut on the legal-link space.
