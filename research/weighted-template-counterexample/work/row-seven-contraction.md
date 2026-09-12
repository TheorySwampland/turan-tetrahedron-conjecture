# Count-seven contraction obstruction

## Result and premise

The proposed stronger endpoint restrictions do **not**, by themselves, exclude all formal count-seven matrices with a negative full-support direction. The matrix below has just one count-seven edge, meets those restrictions, has positive definite proper principal matrices, and has a strictly negative value at a small positive integer vector. No actual legal old-pair link realizing it is asserted.

The retained [large-cross reduction](row-large-cross-four.md) gives maximum cross count seven and requires every count-seven edge of an improving candidate to lie in a saturated triangle. The present task additionally considers two proposed literal consequences: the endpoint internal-count sum of such an edge is at most three, and both endpoint internal counts are at most two. These additional consequences are treated here as **conditional premises pending their separate independent reviews**. The displayed control satisfies both, so their eventual validation alone cannot remove this aggregate obstruction.

Lacia read the complete [entry](../ENTRY.md), the latest [large-cross report](../output/row-large-cross-report.md), the contraction proof, the [proper-support closure](row-triple-closure.md), and the relevant retained star premises. The argument and arithmetic were checked independently by hand and receive a [full-note review](row-seven-contraction-review.md). No mathematical program, import, enumeration, native solver, proof checker, or external search was used. No earlier proof, source, or evidence was changed.

## Formal matrix

In the displayed coordinate order, put

\[
A_*=
\begin{pmatrix}
1&7&6&6\\
7&2&5&5\\
6&5&4&6\\
6&5&6&2
\end{pmatrix},
\qquad
C_*=5J-A_*=
\begin{pmatrix}
4&-2&-1&-1\\
-2&3&0&0\\
-1&0&1&-1\\
-1&0&-1&3
\end{pmatrix}.
\tag{1}
\]

The diagonal counts are `(1,2,4,2)`, with sum nine. The six cross counts, in order `01,02,03,12,13,23`, are `(7,6,6,5,5,6)`. They sum to thirty-five, so the unit link score is

\[
\mathbf1^{\mathsf T}A_*\mathbf1=9+2\cdot35=79.
\tag{2}
\]

Thus the control obeys the retained individual diagonal and unit-score bounds, and even the proposed total-internal-count bound eleven. Every endpoint inequality `a_i+b_ij≤10` holds. The only count-seven pair is 01, whose endpoint counts `(1,2)` have sum three and are both at most two. It obeys both the retained joint-pair bound and the proposed stronger restrictions. There are no count-eight or count-nine pairs.

The triangle cross sums in order `012,013,023,123` are

\[
(18,18,18,16).
\tag{3}
\]

In particular, both triangles containing the count-seven edge are saturated and have crossing pattern `(7,6,5)`. In deficit notation their outside endpoint sums are

\[
c_{02}+c_{12}=c_{03}+c_{13}=-1.
\tag{4}
\]

The relevant triangle bound is the total deficit sum at least minus three; equivalently, the two outside coefficients of a count-seven edge have sum at least minus one. These two formulations should not be confused. Equation (4) attains the latter bound at both outside rows. Consequently the existing equal-endpoint contraction has a negative outside term, precisely the case it leaves unresolved. The graph of minus-two entries is a single edge, hence triangle-free.

The control has only one count-four row and no count-three row. Every retained literal exclusion in the [complete proper-support list](row-triple-closure.md) requires either two count-four rows or a count-three row together with a count-four row. Those premises are absent. The universal count-four star and its arbitrary-row extension also have absent premises. The newer [high-centered literal theorem](row-high-centered-equality.md) requires two count-three leaves joined to a count-four center; it likewise does not apply. Finally, (3) has an unsaturated triangle, so a classification requiring all four triangles saturated cannot directly exclude this control.

## Proper principal matrix and strict direction

The principal pair determinants in lexicographic order are

\[
(8,3,11,3,9,2),
\tag{5}
\]

and the principal triple determinants are

\[
(5,21,2,6).
\tag{6}
\]

All diagonals and all these determinants are strictly positive. The elementary square decomposition in the [full-support criterion](row-four-support.md) therefore proves that every proper principal matrix is positive definite. In particular the matrix passes proper-support copositivity and every retained weighted three-row consequence of that property. No singular proper-support equality is being used.

The full form nevertheless has the exact identity

\[
\begin{aligned}
x^{\mathsf T}C_*x
&=(x_2-x_0-x_3)^2+2(x_3-x_0)^2\\
&\quad+x_0^2-4x_0x_1+3x_1^2.
\end{aligned}
\tag{7}
\]

Taking `x=(2,1,4,2)` makes both squares zero and the remaining expression minus one. Equivalently,

\[
C_*\begin{pmatrix}2\\1\\4\\2\end{pmatrix}
=\begin{pmatrix}0\\-1\\0\\0\end{pmatrix}.
\tag{8}
\]

This also identifies the obstruction to a purely aggregate contraction: the outside coordinates can minimize to `x_3=x_0` and `x_2=2x_0`, leaving the indefinite two-variable form `x_0²−4x_0x_1+3x_1²` on the count-seven endpoints.

For completeness, the principal block on coordinates 2,3 has determinant two. Its Schur complement on 0,1 is

\[
\begin{pmatrix}1&-2\\-2&3\end{pmatrix},
\]

with determinant minus one. Hence `D=det C_*=-2`. Direct multiplication gives

\[
C_*\begin{pmatrix}28\\18\\52\\26\end{pmatrix}
=-2\mathbf1.
\tag{9}
\]

Invertibility and `D=-2` identify this positive vector as `adj(C_*)1`. Thus the exact determinant/cofactor criterion also accepts the formal matrix.

## Conditional construction data

Let the primitive vector be

\[
u=(14,9,26,13),\qquad C_*u=-\mathbf1,\qquad S=\sum_i u_i=62.
\]

Then its formal link numerator is

\[
W(u)=5S^2+S=19282.
\]

If an actual legal link with matrix (1) is supplied, give each old cell in the four rows masses `(28,18,52,26)` and the new label mass one, retaining the omitted-`xxi` extension convention. These old masses are twice the primitive vector u; equivalently they are the canonical adjugate vector in (9) with multiplier one. The normalization matters: multiplier two applied to that already doubled canonical vector would give different data.

The old row-mass sum is 124, and the equality-seed and extension identities give

\[
\begin{aligned}
Q'&=3\cdot124+1=373,\\
K'&=15\cdot124^3+3\cdot W(2u)\\
&=28599360+231384=28830744,\\
9K'-5(Q')^3&=1111>0.
\end{aligned}
\tag{10}
\]

All masses are positive integers. These numbers remain **conditional formal construction data**. There is no 78-bit legal link, literal thirteen-label template, or all-four-multiset reception certificate in this note.

The matrix has 24 distinct simultaneous placements: its unique count-one and count-four rows are fixed by any matrix automorphism, while their different incidences distinguish the two count-two rows. Physical row permutations are not asserted to preserve seed legality. Any future realization question would have to distinguish those actual placements and receive a complete literal certificate. No execution is allocated here.

## Remaining interface

The proposed count-seven endpoint restrictions remove the previous formal large-cross target but still permit (1), with all proper principal tests strict. Therefore they do not complete the count-seven aggregate branch. Further literal information about the two saturated `(7,6,5)` triangles sharing the count-seven block, or another construction mechanism, is needed. This note neither asserts feasibility of those triangles together nor excludes the remaining actual four-row route. The ordinary strict-density counterexample objective remains open.
