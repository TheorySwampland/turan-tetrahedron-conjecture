# Three-row deficit

## Result

For a three-row count matrix satisfying the retained pair bounds, the triangle cross-sum bound, and the joint implication for cross count seven, **copositivity is equivalent to nonnegativity on the six permutations of the single integer mass vector \((6,5,2)\)**. Every noncopositive matrix has one such witness with link score at least 847, against the equality value 845.

The proof gives a complete classification of the dangerous aggregate matrices. In particular, any matrix with a cross count at least seven is copositive. After the established diagonal patterns \(444\) and \(344\) are excluded by literal legality, only six diagonal types need further literal analysis: \(044,144,244,134,234,334\), with the precise cross counts stated below.

Lacia read the complete [entry](../ENTRY.md), [row geometry](row-count-geometry.md), [star frontier](row-star-frontier.md), [first low-diagonal proof](row-low-diagonal.md), and the retained [literal predicate](row-link-model.py). Independent analytic agents checked the large-cross-count argument, determinant classification, and six-mass corollary by hand. The final complete note receives a separate [review](row-triple-deficit-review.md) pinning its exact hash. No mathematical program, model import, formula generation, enumeration program, native solver, or proof checker was executed. The six mass choices follow from a proof, not a sampled search.

This theorem identifies an exact finite test; it does not assert that a dangerous aggregate is realized by a legal link. Literal exclusions proved separately can be applied to its classified families. No finite execution or new resource allocation is specified here.

## Assumption

Let \(A\) be a symmetric three-row matrix with integer diagonal counts \(a_i\) and cross counts \(b_{ij}\), satisfying

\[
0\le a_i\le4,\qquad 0\le b_{ij}\le9,
\]

\[
a_i+b_{ij}\le10,\qquad a_j+b_{ij}\le10,
\tag{1}
\]

\[
b_{12}+b_{13}+b_{23}\le18,
\tag{2}
\]

and

\[
b_{ij}=7\quad\Longrightarrow\quad a_i+a_j\le4.
\tag{3}
\]

Conditions (1)–(3) are established necessary conditions for every three-row restriction of a legal link on the RBRB seed. The restriction \(a_i\le4\) selects the nontrivial domain treated here; count-five rows are addressed separately below. The [joint pair proof](row-count-geometry.md) supplies (3), while the [covering proof](row-triple-cover.md) completes (2) on the previously exceptional row triple. The stronger joint consequences for cross counts eight and nine are unnecessary for the theorem below.

Put

\[
C=5J-A,\qquad d_i=C_{ii}=5-a_i,\qquad c_{ij}=C_{ij}=5-b_{ij}.
\]

Then \(d_i\in\{1,2,3,4,5\}\), and (1) gives

\[
c_{ij}\ge-\min(d_i,d_j).
\tag{4}
\]

In particular, every two-coordinate principal quadratic form is copositive. For a negative off-diagonal entry \(c_{ij}=-p\), its entire principal matrix is positive semidefinite, since \(p\le d_i,d_j\) implies \(p^2\le d_id_j\).

Write

\[
q_C(x)=x^{\mathsf T}Cx,
\qquad
W_A(x)=x^{\mathsf T}Ax
=5(x_1+x_2+x_3)^2-q_C(x).
\]

Copositivity means \(q_C(x)\ge0\) for every \(x\ge0\). Rows with diagonal count five, if allowed, have no negative entry in their C row by (1). Removing that coordinate reduces the problem to at most two rows, so such a three-row matrix is automatically copositive.

## Large cross count

Assume some \(b_{ij}\ge7\), equivalently some \(c_{ij}\le-2\). By (2),

\[
c_{12}+c_{13}+c_{23}\ge-3,
\]

so all three off-diagonal entries cannot be negative. If at most one is negative, its two-row principal form is positive semidefinite by (4), and all remaining terms are nonnegative on \(x\ge0\).

Otherwise, label the two negative entries as

\[
c_{12}=-p,\qquad c_{13}=-q,\qquad
p\ge q\ge1,\quad p\ge2,\qquad c_{23}=r\ge0.
\]

The pair and triangle bounds imply

\[
d_1,d_2\ge p,\qquad d_3\ge q,\qquad r\ge p+q-3.
\tag{5}
\]

If \(p\ge3\), then \(r\ge q\), and

\[
\begin{aligned}
q_C(x)={}&p(x_1-x_2)^2+d_3x_3^2-2q(x_1-x_2)x_3\\
&+(d_1-p)x_1^2+(d_2-p)x_2^2+2(r-q)x_2x_3.
\end{aligned}
\]

The first line is a positive semidefinite quadratic in \(x_1-x_2,x_3\), because \(pd_3\ge pq\ge q^2\). Every remaining term is nonnegative for \(x\ge0\).

It remains to consider \(p=2\), when \(q\in\{1,2\}\). Drop the nonnegative \(2rx_2x_3\) term and complete squares:

\[
\begin{aligned}
q_C(x)\ge{}&
d_2\left(x_2-\frac{2x_1}{d_2}\right)^2
+d_3\left(x_3-\frac{qx_1}{d_3}\right)^2\\
&+\left(d_1-\frac4{d_2}-\frac{q^2}{d_3}\right)x_1^2.
\end{aligned}
\tag{6}
\]

For \(q=1\), implication (3) gives \(d_1+d_2\ge6\). If \(d_1=2\), then \(d_2\ge4\); if \(d_1\ge3\), then \(d_2\ge2\). In both cases

\[
(d_1-1)d_2\ge4,
\qquad
\frac4{d_2}+\frac1{d_3}\le d_1.
\]

For \(q=2\), implication (3) applies to both negative edges, giving

\[
d_2,d_3\ge\max(2,6-d_1).
\]

For \(d_1=2\), the reciprocal sum \(4/d_2+4/d_3\) is at most 2. For \(d_1=3\), it is at most \(8/3\). For \(d_1\ge4\), it is at most 4. Thus the last coefficient in (6) is always nonnegative.

Every case with a cross count at least seven is therefore copositive.

## Complete remaining classification

We may now assume every \(b_{ij}\le6\), so \(c_{ij}\ge-1\). With at most one negative entry, the preceding pair argument applies. Every remaining negative entry equals \(-1\).

### Two negative entries

Let \(d\) be the diagonal at their common endpoint and \(e,f\) the leaf diagonals. The leaf cross coefficient \(t\) is a nonnegative integer, and

\[
q_C(x,y,z)=dx^2+ey^2+fz^2-2xy-2xz+2tyz.
\]

If \(t\ge1\), this matrix dominates the outer product of \((1,-1,-1)\) with itself, entrywise. It is consequently copositive.

For \(t=0\), exact completion of squares gives

\[
q_C=e\left(y-\frac{x}{e}\right)^2
+f\left(z-\frac{x}{f}\right)^2
+\left(d-\frac1e-\frac1f\right)x^2.
\]

The matrix is noncopositive precisely when \(d<1/e+1/f\), since the minimizing leaf coordinates are positive whenever \(x>0\). For positive integer diagonals, this holds exactly when \(d=1\) and at least one leaf diagonal is one. In row counts, the two count-four rows have cross count six; one of them has cross count six to the remaining row, and the other has cross count five.

### Three negative entries

Now every cross count equals six, and

\[
C=\operatorname{diag}(d+1,e+1,f+1)-J.
\]

Weighted Cauchy gives positive semidefiniteness, and hence copositivity, exactly when

\[
R=\frac1{d+1}+\frac1{e+1}+\frac1{f+1}\le1.
\]

For the converse, if \(R>1\), the positive rational vector

\[
\left(\frac1{d+1},\frac1{e+1},\frac1{f+1}\right)
\]

has quadratic value \(R-R^2<0\). The sign condition is equivalently

\[
\det C=def-d-e-f-2\ge0.
\tag{7}
\]

Sort \(d\le e\le f\). If \(d\ge2\), the determinant is nonnegative, with equality only at \((2,2,2)\). If \(d=1\), it becomes

\[
(e-1)(f-1)-4.
\]

Thus the strict negative cases are exactly

\[
(d,e,f)=(1,1,f),\quad1\le f\le5,
\qquad\text{or}\qquad
(1,2,f),\quad2\le f\le4.
\tag{8}
\]

The zero cases \((1,2,5),(1,3,3),(2,2,2)\) are positive semidefinite and do not yield strict improvement.

### Matrix family

Combining the cases, the complete noncopositive list, up to simultaneous row permutation, consists of

\[
A_{\mathrm I}(k,t)=
\begin{pmatrix}
4&6&6\\
6&4&t\\
6&t&k
\end{pmatrix},
\qquad
0\le k\le4,\quad t\in\{5,6\},
\tag{9}
\]

and

\[
A_{\mathrm {II}}(\ell)=
\begin{pmatrix}
4&6&6\\
6&3&6\\
6&6&\ell
\end{pmatrix},
\qquad
1\le\ell\le3.
\tag{10}
\]

These formal matrices obey assumptions (1)–(3). The classification neither supplies nor assumes literal links realizing them.

The established star and first low-diagonal proofs exclude (9) with \(k=4,3\), respectively. Before applying any further stratum-specific theorem, the exact remaining literal interface is therefore:

| Diagonal multiset | Required cross pattern |
| --- | --- |
| \(044,144,244\) | Cross count six between the two count-four rows; their counts to the low row are \(\{6,5\}\) or \(\{6,6\}\) |
| \(134,234,334\) | All three cross counts equal six |

Every ordering of the selected rows remains included. Separate proofs may eliminate these families; this note does not silently incorporate later exclusions or assert their realizability.

## Six exact masses

Let \(\mathcal P\) be the six permutations of \((6,5,2)\). For every aggregate satisfying (1)–(3),

\[
C\text{ is copositive}
\quad\Longleftrightarrow\quad
q_C(v)\ge0\text{ for every }v\in\mathcal P.
\tag{11}
\]

Necessity is immediate. For sufficiency, suppose the matrix is noncopositive. In the ordering of (9), use \(v=(6,5,2)\). Direct substitution gives

\[
q_C(v)=-3-4k\quad(t=5),
\qquad
q_C(v)=-23-4k\quad(t=6).
\tag{12}
\]

For (10), give mass six to the count-four row, five to the count-three row, and two to the remaining row. Then

\[
q_C(v)=2-4\ell<0.
\tag{13}
\]

These assignments are among the six permutations, including when diagonal counts repeat. They contradict the right side of (11), proving completeness.

Since every vector in \(\mathcal P\) has total mass thirteen, its equality score is

\[
5\cdot13^2=845.
\]

The displayed witnesses have scores \(848+4k\), \(868+4k\), and \(843+4\ell\), respectively. Thus every noncopositive aggregate has a six-mass witness with score at least 847.

Equivalently, write \(r,s,t\) for an ordered permutation of the three row indices. Copositivity is characterized by the six explicit linear score inequalities

\[
36a_r+25a_s+4a_t
+60b_{rs}+24b_{rt}+20b_{st}\le845.
\tag{14}
\]

These inequalities are an exact test of a given aggregate under the stated assumptions. They have not been proved to hold for all legal links, because that would additionally require excluding every literal realization of (9) and (10).

## Constructive scope

For a legal three-row link, a violated test in (14) yields an improving positive row-mass vector immediately. The old homogeneous template retains \(Q_0=3S\) and \(K_0=15S^3\); at these masses \(S=13\). The retained [strict extension conversion](row-mass-mechanism.md) then turns a positive integer link excess into an exact weighted tetrahedron-free template, provided an actual legal link is supplied.

Conversely, any negative three-row principal direction of a legal link must be detected by these masses. This removes the continuous mass choice from the three-row question. It makes no assertion that all twelve-label negative directions have a three-row support: a genuinely four-row negative direction remains outside (11).

No link satisfying a strict test is supplied here. The six choices and classified matrices are proved finite reductions for subsequent literal analysis or a separately authorized computation.
