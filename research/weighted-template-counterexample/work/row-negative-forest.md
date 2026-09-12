# Negative crossing forest

## Result and scope

Consider the fixed one-label RBRB route under the retained improving-candidate restrictions, including the maximum crossing count seven and its endpoint conditions. A disconnected negative-entry graph is copositive, and a connected path is also copositive. Every forest containing a crossing seven is copositive. A connected star is copositive whenever its crossing sum is at most 32.

The only formal noncopositive forest cases left by these restrictions are stars at crossing sum 33 with hub and leaf deficits

\[
(p;r,s,t)=(1;2,3,t),\qquad t=3,4,5,
\tag{1}
\]

and all three leaf crossings equal to five. All three have positive definite proper principal matrices and explicit strictly positive negative-value vectors. This is a complete forest reduction, not an assertion of literal realization. A separate literal analysis can exclude these cases without altering the matrix theorem below. No such additional exclusion is assumed here.

Consequently, at crossing sum at most 32, any improving candidate must have a connected negative-entry graph containing a cycle. The conclusion does not concern changes to the seed, unequal masses within a row, or outgoing repeated-new-label edges. It does not produce an ordinary strict-density counterexample or settle the broader conjecture.

Lacia read the complete [entry](../ENTRY.md), the current [crossing-34 report](../output/row-crossing-34-report.md), and the retained centered implications. The path identities, star inequalities, and general star criterion were independently checked by hand; a separately authored [full review](row-negative-forest-review.md) audits this note. No mathematical program, enumeration program, source import, formula generation, compilation, native solver, proof checker, or historical replay was used. Only this new note and its independent review are produced.

## Premise

Write `C=5J-A`, with internal deficits `d_i=5-a_i`. The retained improving assumptions are

\[
d_i\in\{1,2,3,4,5\},\qquad \sum_i d_i\ge9,
\tag{2}
\]

positive semidefiniteness of every proper principal matrix, and strictly positive pair determinants. The [proper-support theorem](row-triple-closure.md), [full-support consequence](row-four-support.md), and current report supply these premises. The accepted [large-cross contraction](row-large-cross-four.md) gives maximum crossing seven. The [positive-endpoint theorem](row-seven-wedge.md), together with its retained count-three endpoint restriction, says that a crossing-seven pair has deficits five and at least three, in either order.

The negative graph joins exactly the pairs with crossing greater than five. An edge has coefficient `−ω`, where `ω=b_ij−5` is one or two. Every nonedge has a nonnegative integral C-entry because its crossing is at most five. The all-six path and star cases are treated first; a short final argument closes every forest containing seven.

The two stronger centered implications needed here are:

* A center of deficit one with two deficit-two neighbors joined to it by crossing-six edges forces the coefficient between those neighbors to be at least one. This is the [count-four centered theorem](row-high-centered-equality.md), with internal counts `(4;3,3)`.
* A center of deficit two with two deficit-one neighbors joined to it by crossing-six edges also forces their mutual coefficient to be at least one. This is the [count-three centered theorem](row-low-centered-equality.md), with internal counts `(3;4,4)`.

The accepted [224 implication](row-two-two-four-face.md), expressed as center/leaf deficits `(1;3,3)`, forces only a nonnegative mutual coefficient. A forest already has that property between two neighbors of a center. It does **not** justify replacing their coefficient by one. This distinction leaves the first exceptional star in (1) open at the matrix level.

All these literal implications hold on every physical three-row support and placement. Relabeling coordinates for the matrix arguments does not assert a symmetry of seed legality. When nonnegative off-diagonal entries are lowered, the resulting form is a lower bound only on the nonnegative orthant; no preservation of positive semidefiniteness is assumed.

## Disconnected negative graph

Partition the rows into the connected components of the negative graph. Each component is a proper subset if the graph is disconnected. Its principal form is nonnegative by the proper-principal premise, and every cross-component coefficient is nonnegative. Therefore, for every nonnegative mass vector x,

\[
x^{\mathsf T}Cx
=\sum_U x_U^{\mathsf T}C_Ux_U
+2\sum_{U<V}\sum_{i\in U,j\in V}C_{ij}x_ix_j\ge0.
\tag{3}
\]

This closes every disconnected graph, whether or not one component contains a cycle. A connected forest on four rows is either a path or a star.

## Path with crossing-six edges

Take the negative path in coordinate order `x,y,z,w`, with diagonal deficits `a,b,c,d`. Its three negative-edge pair conditions give `ab,bc,cd>1`. In this section it is enough that the diagonal deficits are positive integers: neither their upper bound, their sum, nor proper-triple positivity is needed. Keep a forced positive distance-two coefficient when indicated, and lower every other nonnegative off-path coefficient to zero.

If both interior deficits satisfy `b,c≥2`, the form dominates the path Laplacian

\[
(x-y)^2+(y-z)^2+(z-w)^2,
\tag{4}
\]

whose diagonal is `(1,2,2,1)`. This covers all choices of the endpoint deficits in that case.

Otherwise reverse the path if necessary to make `b=1`. Strictness on its two incident pairs gives `a,c≥2`. There are four exhaustive remaining cases.

If `c≥3`, the diagonal dominates `(2,1,3,1)`, whose path form is

\[
(y-x-z)^2+(w-z)^2+(x-z)^2.
\tag{5}
\]

If `c=2` and `a=2`, the deficit-one center y has two deficit-two neighbors. The first centered implication gives `C_{xz}≥1`. Keeping that coefficient at one gives the lower form

\[
(y-x-z)^2+x^2+(z-w)^2+(d-1)w^2\ge0.
\tag{6}
\]

It remains that `c=2` and `a≥3`. If `d≥2`, the path diagonal dominates `(3,1,2,2)`, whose form is

\[
(y-x-z)^2
+2\left(x-\frac z2\right)^2
+2\left(w-\frac z2\right)^2.
\tag{7}
\]

Finally, suppose `c=2`, `a≥3`, and `d=1`. The deficit-two center z now has deficit-one neighbors y,w, so the second centered implication gives `C_{yw}≥1`. Keeping that coefficient yields the exact lower form

\[
(y+w-z-x)^2+(z-x)^2+(a-2)x^2+2xw\ge0
\tag{8}
\]

on the nonnegative orthant. The last term explains why this final argument is explicitly a copositivity argument. Under the stronger retained strictness for the nonedge pair y,w, this forced coefficient would already be impossible; identity (8) does not need that stronger observation.

Equations (4)–(8) exhaust the positive integral diagonal cases. The discarded coefficients and diagonal increments contribute only nonnegative terms on the orthant. Hence every such path matrix is copositive. The proof uses the literal corrections where necessary and does not infer proper positivity of a matrix merely by deleting positive entries.

## Exact general star criterion

For a star, write its hub mass x, positive edge-magnitude vector γ, and leaf vector z as

\[
C=\begin{pmatrix}p&-\gamma^{\mathsf T}\\-\gamma&H\end{pmatrix},
\qquad
F=px^2-2x\gamma^{\mathsf T}z+z^{\mathsf T}Hz.
\tag{9}
\]

Here H has positive diagonal and nonnegative off-diagonal entries. It is a proper principal matrix and therefore positive semidefinite under the retained premises. Define

\[
\mu=\min\{z^{\mathsf T}Hz:z\ge0,\ \gamma^{\mathsf T}z=1\}.
\tag{10}
\]

The positive entries of γ make this weighted simplex compact, and the positive diagonal with nonnegative entries gives `μ>0`. Eliminating the hub gives

\[
F=p\left(x-\frac{\gamma^{\mathsf T}z}{p}\right)^2
+z^{\mathsf T}Hz-\frac{(\gamma^{\mathsf T}z)^2}{p}.
\tag{11}
\]

Thus the exact orthant criterion is `μ≥1/p`. Every boundary point of the simplex in (10) satisfies this inequality by the proper-support premise: it uses at most two leaves together with the hub.

Suppose now that C is not copositive. Then `μ<1/p`, so a minimizing vector z is strictly positive. Its interior stationary equation is

\[
Hz=\mu\gamma.
\tag{12}
\]

If H were singular, choose a nonzero kernel vector k. Multiplying (12) by k gives `γ^T k=0`, since `μ>0`. Such k has both signs because γ is strictly positive. Moving z in its direction until the first coordinate reaches zero preserves its weighted sum, nonnegativity, and quadratic value. That produces a boundary minimizer with value below `1/p`, contradicting proper-support nonnegativity. Therefore H is positive definite.

For `v=H^{-1}γ`, equation (12) now gives `z=μv>0` and `μ=1/(γ^T v)`. Conversely, if H is positive definite, v is strictly positive, and `τ=γ^T v>p`, then

\[
(1,v)^{\mathsf T}C(1,v)=p-\tau<0.
\tag{13}
\]

Under the stated proper-support hypotheses, the complete criterion is therefore

\[
C\text{ is not copositive}
\quad\Longleftrightarrow\quad
H\succ0,\quad H^{-1}\gamma>0,\quad
\gamma^{\mathsf T}H^{-1}\gamma>p.
\tag{14}
\]

A singular H, or a nonpositive coordinate of its inverse vector when invertible, is not silently discarded: the preceding argument proves copositivity in those cases under the proper-support premise. Equality `τ=p` gives a positive semidefinite full matrix by the Schur complement, with null vector `(1,v)`. No strict proper-face assumption replaces the retained semidefinite one.

## Star reduction with the integral bounds

Suppose first that all three hub crossings are six, so `γ=1`. Lower all nonnegative leaf coefficients to zero. If the leaf deficits are `r≤s≤t`, the resulting form is

\[
r\left(z_1-\frac xr\right)^2
+s\left(z_2-\frac xs\right)^2
+t\left(z_3-\frac xt\right)^2
+\left(p-\frac1r-\frac1s-\frac1t\right)x^2.
\tag{15}
\]

Whenever the reciprocal sum is at most p, this is a positive semidefinite lower form and closes the actual star. If a literal implication forces a positive leaf coefficient, it must be restored before drawing a conclusion from an otherwise negative lower form.

If `p≥3`, the reciprocal sum is at most three, so (15) closes the star immediately.

If `p=2`, a reciprocal sum greater than two requires at least two leaves of deficit one: with at most one such leaf it is at most `1+1/2+1/2`. The total-deficit bound and upper bound five then force the leaf triple `(1,1,5)`. The second centered implication gives coefficient at least one between the two deficit-one leaves. With their combined mass `u=z_1+z_2`, the form is bounded below by

\[
(u-x)^2+5\left(z_3-\frac x5\right)^2+\frac45x^2\ge0.
\tag{16}
\]

Now let `p=1`. Strict hub-leaf pair determinants force `r,s,t≥2`, and their sum is at least eight. If `r≥3`, the reciprocal sum is at most one. If `r=2` and `s≥4`, it is again at most one. For `r=s=2`, the sum bound leaves `t=4,5`; the first centered implication forces coefficient at least one between those leaves. The corrected two-by-two leaf block has inverse sum `2/3`, so together with the last leaf the sum is

\[
\frac23+\frac1t<1\qquad(t=4,5).
\tag{17}
\]

This closes both cases by a positive definite lower form. The only remaining ideal negative leaf triples are precisely `(2,3,t)` for `t=3,4,5`, giving (1).

To handle any positive leaf coefficient in those cases, retain one such coefficient at one and set the others to zero. Its two-by-two leaf block is positive definite. For a corrected pair with deficits a,b, its inverse sum is `(a+b-2)/(ab-1)`, with both minimizing coordinates positive. The three possibilities are:

| Corrected leaf pair | Total inverse sum of the lower leaf block | Bound |
| --- | --- | --- |
| `(2,3)` | `3/5+1/t` | At most `14/15` |
| `(2,t)` | `t/(2t-1)+1/3` | At most `14/15` |
| `(3,t)` | `(t+1)/(3t-1)+1/2` | At most one |

The last expression equals one only at `t=3`; all the other displayed bounds are strictly below one. In each case the Schur complement gives a positive semidefinite lower form. For the borderline `(1;2,3,3)` lower matrix with coefficient one between the two deficit-three leaves, the positive null vector is `(4,2,1,1)`. This equality case is copositive, not a negative target.

The actual integral leaf coefficients are nonnegative. A nonzero one is at least one and therefore falls under this table; larger or additional positive coefficients only increase the form on the orthant. For a star,

\[
B=3\cdot6+3\cdot5-\sum_{i<j\text{ leaves}}C_{ij}
=33-\sum_{i<j\text{ leaves}}C_{ij}.
\tag{18}
\]

Thus every star at `B≤32` is closed. An unclosed star must have all leaf coefficients zero, hence all leaf crossings five and `B=33`.

## Exact formal remainder

For the three remaining matrices in (1), all leaf coefficients are zero. Their determinant is

\[
D=2\cdot3t-(3t+2t+6)=t-6<0.
\tag{19}
\]

The hub-plus-two-leaf triple determinants are `1`, `t-2`, and `2t-3`; the leaf triple has determinant `6t`. All are strictly positive, as are every pair determinant. The following vectors give exact full-support negativity:

| t | Internal counts in hub/leaf order | Positive vector w | `Cw` | Unit score |
| --- | --- | --- | --- | ---: |
| 3 | `(4,3,2,2)` | `(6,3,2,2)` | `(-1,0,0,0)` | 77 |
| 4 | `(4,3,2,1)` | `(12,6,4,3)` | `(-1,0,0,0)` | 76 |
| 5 | `(4,3,2,0)` | `(30,15,10,6)` | `(-1,0,0,0)` | 75 |

Hence `w^T Cw` is respectively `−6,−12,−30`. These matrices pass exactly the aggregate, principal, and centered restrictions used here. In the first case the 224 implication permits the crossing-five leaf pair; it supplies no positive correction. There is no all-six triangle in any of these stars, so an all-six 043, 224, or 333 face exclusion does not directly apply.

The exceptional list follows from the complete inequalities above, rather than a selected search. The following argument shows that allowing crossing seven adds no further forest case.

## Forest containing crossing seven

Retain a tree's edge magnitudes `ω∈{1,2}` and lower its nonedge coefficients to zero. Every magnitude-two edge has endpoint deficits five and at least three. We show that the resulting ideal tree matrix is positive definite. Adding back the nonnegative coefficients then proves copositivity of the actual form, without claiming positive definiteness follows from entrywise comparison.

For a path with deficits `(d_0,d_1,d_2,d_3)` and successive edge magnitudes `(ω_1,ω_2,ω_3)`, eliminate the two endpoint coordinates. The remaining two-by-two matrix has off-diagonal `−ω_2` and diagonal entries

\[
R_1=d_1-\frac{\omega_1^2}{d_0},\qquad
R_2=d_2-\frac{\omega_3^2}{d_3}.
\tag{20}
\]

Suppose the central edge is seven, so `ω_2=2`. Orient it so `d_1=5` and `d_2≥3`. If the first outer edge is seven, its opposite deficit is at least three and its cost is at most `4/3`; if it is six, its cost is at most one. Hence `R_1≥11/3`. For `d_2=3,4`, an outer seven forces the endpoint deficit five and costs `4/5`, whereas an outer six costs at most one. Thus `R_2≥2`. If `d_2=5`, its loss is at most `4/3`, an even stronger bound. Consequently

\[
R_1R_2\ge\frac{22}{3}>4=\omega_2^2,
\tag{21}
\]

with both residual diagonals positive.

If the central edge is six but the path contains seven, orient an outer seven at the first edge. Its inner deficit is three or four with opposite deficit five, or it is five with opposite deficit at least three. In either case `R_1≥11/5`. At the other inner vertex, a deficit one permits only an outer six and requires its endpoint deficit at least two by pair strictness, giving `R_2≥1/2`. A deficit from two through four loses at most one, and deficit five loses at most `4/3`; each gives a larger residual. Therefore

\[
R_1R_2\ge\frac{11}{10}>1=\omega_2^2.
\tag{22}
\]

The positive endpoint diagonals and positive definite residual matrix prove positive definiteness of both ideal weighted-path cases. Every path containing seven is thus copositive after its nonnegative coefficients are restored.

For a star containing seven, its hub deficit p is at least three. With the nonnegative leaf coefficients deleted, the Schur cost is `∑ω_i²/d_i`. If `p=3` or four, every seven-edge leaf has deficit five and contributes `4/5`; every six-edge leaf contributes at most one. There is at least one seven, so the total is strictly less than three and hence less than p. If `p=5`, each seven-edge leaf has deficit at least three and contributes at most `4/3`, while each six-edge leaf contributes at most one. The total is at most four, strictly less than five. These ideal stars are positive definite, and the actual forms are copositive.

Together with the disconnected argument, this exhausts every forest with crossing seven. The only formal forest remainder is therefore the three all-six stars in (1), at crossing sum 33. Actual coexistence of their internal pairs and crossings remains a separate literal question. No native target union or computation is supplied by this note.
