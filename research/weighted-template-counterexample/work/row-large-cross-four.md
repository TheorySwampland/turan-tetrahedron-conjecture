# Four-row large cross count

## Result

An actual legal old-pair link on the fixed RBRB seed cannot improve by row weighting if any cross count is eight or nine. This follows from the completed [proper-support closure](row-triple-closure.md), the endpoint pair bounds, and the triangle cross-sum bound. It needs no unit-score premise or determinant test.

Cross count seven remains a substantive interface. The formal aggregate matrix below passes the current pair, joint pair, triangle, score, diagonal, strict-pair, and proper-principal positive semidefinite conditions, yet has a strictly negative full-support value. Its diagonal counts are `(3,0,3,1)`, so the retained count-four star exclusions do not apply. No actual legal link realizing it is asserted.

Lacia read the full entry and the retained [pair geometry](row-count-geometry.md), [three-row classification](row-triple-deficit.md), and [four-support criterion](row-four-support.md). The argument and exact control receive a separate [independent hand review](row-large-cross-four-review.md). No mathematical program, model import, enumeration program, native solver, proof checker, or old arithmetic replay was executed. Only this new note and its authorized review are written; no commit or implementation change is made.

## Endpoint contraction

Let C be a symmetric four-row matrix with every proper principal form copositive. Suppose that, for a pair i,j,

\[
c_{ij}=-p<0,\qquad d_i,d_j\ge p,
\qquad c_{ik}+c_{jk}\ge0\quad(k\notin\{i,j\}).
\tag{1}
\]

Then C is copositive. To prove this, take nonnegative masses and first suppose `x_i≥x_j`. Write `t=x_i-x_j≥0` and `u=x_j`. Keep mass t on row i and the original masses on the two outside rows, and omit row j. The difference between the full form and that proper-support form is exactly

\[
2(d_i-p)tu+(d_i+d_j-2p)u^2
+2u\sum_{k\notin\{i,j\}}(c_{ik}+c_{jk})x_k.
\tag{2}
\]

Every term is nonnegative by (1). The remaining proper-support form is nonnegative by hypothesis. If `x_j≥x_i`, interchange i and j. This covers every nonnegative mass vector and proves the claim.

For a legal row matrix, write `d_i=5-a_i`, `c_ij=5-b_ij`. The endpoint pair inequalities give `d_i,d_j≥p` whenever `c_ij=-p`. Every outside row k satisfies

\[
c_{ik}+c_{jk}\ge p-3
\tag{3}
\]

because its triangle cross sum is at most eighteen. For `b_ij≥8`, we have `p≥3`, so (1) holds. The actual proper-support theorem therefore closes every such four-row link.

Consequently, any remaining improving link has

\[
b_{ij}\le7\quad\text{for every pair.}
\tag{4}
\]

There is also a useful necessary equality when `b_ij=7`. If both outside neighbor sums in (1) were nonnegative, the same contraction would close C. At least one must therefore be negative. By (3) and integrality, it equals minus one. Equivalently, every count-seven pair in a remaining improving candidate lies in a triangle satisfying

\[
b_{ij}+b_{ik}+b_{jk}=18,
\qquad \{b_{ik},b_{jk}\}\in\bigl\{\{5,6\},\{4,7\}\bigr\}.
\tag{5}
\]

The two possibilities use the newly established maximum seven. Condition (5) is necessary for an improving candidate, not an unconditional saturation theorem for arbitrary legal links.

## Formal count-seven obstruction

Consider the following formal matrices, with coordinates in the displayed order:

\[
A_*=
\begin{pmatrix}
3&7&5&6\\
7&0&6&5\\
5&6&3&7\\
6&5&7&1
\end{pmatrix},
\qquad
C_*=5J-A_*=
\begin{pmatrix}
2&-2&0&-1\\
-2&5&-1&0\\
0&-1&2&-2\\
-1&0&-2&4
\end{pmatrix}.
\tag{6}
\]

The diagonal count sum is seven. The cross counts sum to 36, so

\[
W_{A_*}(\mathbf1)=7+2\cdot36=79,
\qquad \mathbf1^{\mathsf T}C_*\mathbf1=1.
\tag{7}
\]

All endpoint sums `a_i+b_ij` are at most ten. The two count-seven pairs are 01 and 23; their endpoint diagonal sums are three and four, respectively, so both obey the joint sharpening. No count-eight or count-nine pair is present. All four triangle cross sums equal eighteen. In particular, every triangle attains the retained covering bound, including the previously exceptional support 023.

The maximum diagonal count is three and the diagonal sum is below thirteen. There is no count-four row, so neither the count-four saturated-star implications nor the strengthened count-three-center/count-four-leaf implication has its premise satisfied. The already closed high-diagonal four-row strata also do not include this profile.

In pair order `01,02,03,12,13,23`, the principal determinants of C are

\[
(6,4,7,9,20,4),
\tag{8}
\]

all strictly positive. In triple order `012,013,023,123`, they are

\[
(10,19,6,16),
\tag{9}
\]

also strictly positive. Positive diagonals, the strict pair inequalities, and the three-row square decomposition in the full-support criterion show that every proper principal matrix is positive definite. Thus this control also passes all six exact mass tests on each of the four three-row supports, rather than merely the uniform three-row scores.

Nevertheless, eliminate coordinates 1 and 3, whose principal block is `diag(5,4)`. The remaining Schur matrix on coordinates 0 and 2 is

\[
\begin{pmatrix}2&0\\0&2\end{pmatrix}
-\begin{pmatrix}2&1\\1&2\end{pmatrix}
\begin{pmatrix}1/5&0\\0&1/4\end{pmatrix}
\begin{pmatrix}2&1\\1&2\end{pmatrix}
=
\begin{pmatrix}
19/20&-9/10\\
-9/10&4/5
\end{pmatrix}.
\tag{10}
\]

Its determinant is `-1/20`; multiplication by the eliminated determinant twenty gives

\[
D=\det C_*=-1.
\]

Direct multiplication supplies the exact positive cofactor vector:

\[
C_*\begin{pmatrix}57\\35\\62\\45\end{pmatrix}
=-\mathbf1,
\qquad
\operatorname{adj}(C_*)\mathbf1
=\begin{pmatrix}57\\35\\62\\45\end{pmatrix}.
\tag{11}
\]

The second identity follows from invertibility and D equal to minus one. Its coordinate sum is 199, and its quadratic value is minus 199. A smaller integer witness is

\[
C_*\begin{pmatrix}5\\3\\5\\4\end{pmatrix}
=\begin{pmatrix}0\\0\\-1\\1\end{pmatrix},
\qquad
q_{C_*}(5,3,5,4)=-1.
\tag{12}
\]

Thus the obstruction is strictly noncopositive and genuinely needs all four coordinates. It is not a failure of proper-support closure, the score cutoff, or principal-minor strictness.

## Literal interface and conditional extension

An actual realization of (6), in any assignment of its coordinates to the four physical RBRB rows, would settle a concrete finite construction target. The displayed matrix has no nonidentity simultaneous row-column symmetry: the unique count-zero and count-one rows must be fixed, and their different count-seven neighbors distinguish the two count-three rows. Hence there are 24 distinct coordinate placements to distinguish if a later separately authorized literal test uses this target. Physical row permutations are not assumed to preserve seed legality.

The saturation of every triangle covering bound is additional exact information about such a hypothetical realization. The note does not derive its literal feasibility from those equalities. No 78-bit link, complete legality check, or native result is supplied.

For the canonical cofactor masses in (11), the formal link score is

\[
W(v)=5\cdot199^2+199=198204.
\]

If an actual legal link with this matrix is supplied, the reviewed multiplier-two identity gives old cell masses `(114,70,124,90)`, repeated across the three columns, and new-label mass one. Its exact data would be

\[
Q=1195,\qquad K=948050328,
\qquad 9K-5Q^3=3577>0.
\tag{13}
\]

These are conditional construction data for a formal target, not a realized tetrahedron-free template. Until actual legality is supplied, they give no counterexample above `5/9`.

The hand result therefore separates two outcomes: counts eight and nine are excluded throughout the actual fixed-seed route, while count seven survives the current aggregate conditions. Testing or excluding the displayed target requires new literal information, rather than a repetition of the already complete three-row copositivity test. No execution or resource allocation is authorized by this note.
