# Five count-six crossing blocks

## Exact formal class

Consider the crossing vector `(6,6,6,6,6,5)` in edge order `(01,02,03,12,13,23)`. Under the retained improving-candidate bounds `0≤a_i≤4` and `∑a_i≤9`, proper-principal positive semidefiniteness, strictly positive pair determinants, and the accepted literal `043` and `224` all-six face exclusions, there are exactly **19 normalized noncopositive formal matrices**. They represent 58 diagonal assignments when the unique count-five edge is fixed at `23`, or **348 distinct physical matrix placements** when its position also varies.

The classification is complete for these stated filters. It asserts neither legal realization nor a new actual improving link. In particular, satisfying the two specified face filters is weaker than satisfying every old-edge clause. A separate crossing-only literal obstruction may exclude some or all of the class without changing this algebraic classification. No source, allocation, or native target union is supplied here.

Every surviving matrix has an explicit positive integer adjugate vector given by one symbolic formula. All but one have positive definite proper principal matrices. The exceptional normalized type has a singular all-six `333` face, which the two specified literal face theorems do not exclude.

Lacia read the complete [entry](../ENTRY.md), the current [zero-endpoint boundary report](../output/row-zero-boundary-report.md), and the accepted face proofs and reviews. The derivation and finite branching below were checked independently by hand. No mathematical program, enumeration program, model import, native solver, proof checker, or historical replay was run. Only this new note and its separate independent review are produced; no earlier proof, source, campaign, or report is changed.

## Matrix and premise

Write `d_i=5-a_i`. The deficit matrix is

\[
C(p,q,r,s)=
\begin{pmatrix}
p&-1&-1&-1\\
-1&q&-1&-1\\
-1&-1&r&0\\
-1&-1&0&s
\end{pmatrix}.
\tag{1}
\]

Vertices zero and one have degree three in its negative-entry graph; vertices two and three have degree two. For formal classification, interchange vertices within each of these two pairs to take

\[
1\le p\le q\le5,\qquad
1\le r\le s\le5,\qquad
p+q+r+s\ge11.
\tag{2}
\]

These interchanges preserve the displayed crossing pattern as a formal matrix. They are not assumed symmetries of actual RBRB legality.

The internal sum restriction follows from the explicit historical premises: at crossing sum 35 the unit score is `70+∑a_i`; the retained unit maximum eighty and score-eighty copositivity give `∑a_i≤9` for an improving link. The [proper-support theorem](row-triple-closure.md) and [full-support consequence](row-four-support.md) supply the principal tests under an improving assumption. Their status is recorded in the canonical report; none is rerun here.

The two all-six faces of (1) are exactly `012` and `013`. The other two faces contain the count-five edge. Therefore the accepted [043 face theorem](row-boundary-face.md), with [review](row-boundary-face-review.md), removes a normalized tuple precisely when `(p,q,r)` or `(p,q,s)` has deficit multiset `{1,2,5}`. The accepted [224 face theorem](row-two-two-four-face.md), with [review](row-two-two-four-face-review.md), likewise removes deficit multiset `{1,3,3}` on either of those two faces. A matching deficit multiset on a face containing both leaves does not satisfy the all-six premise.

## Copositivity and proper-principal test

Set

\[
P=p+q+2,\qquad
t=\frac1r+\frac1s,\qquad
T=\frac{pq-1}{P}.
\tag{3}
\]

Strict positivity of the pair determinant on `01` gives `pq>1`, so `T>0`. Completing the two leaf-coordinate squares gives

\[
\begin{aligned}
x^{\mathsf T}Cx
={}&r\left(x_2-\frac{x_0+x_1}{r}\right)^2
+s\left(x_3-\frac{x_0+x_1}{s}\right)^2\\
&+(p-t)x_0^2+(q-t)x_1^2-2(1+t)x_0x_1.
\end{aligned}
\tag{4}
\]

The residual two-by-two matrix has determinant

\[
(p-t)(q-t)-(1+t)^2
=pq-1-Pt=P(T-t).
\tag{5}
\]

We have `T<p≤q`. Thus `t≤T` makes the residual diagonals positive and its determinant nonnegative, proving positive semidefiniteness of C. Conversely, if `t>T`, take the strictly positive vector

\[
w=\left(q+1,\ p+1,\ \frac P r,\ \frac P s\right)^{\mathsf T}.
\]

The leaf squares in (4) vanish. Multiplying the residual matrix by `(q+1,p+1)` gives `P(T-t)(1,1)`, and hence

\[
w^{\mathsf T}Cw=P^2(T-t)<0.
\tag{6}
\]

This proves the exact test

\[
C\text{ is copositive}
\quad\Longleftrightarrow\quad
C\text{ is positive semidefinite}
\quad\Longleftrightarrow\quad
t\le T.
\tag{7}
\]

In particular, the proof does not infer noncopositivity merely from a negative determinant of an arbitrary symmetric matrix; it gives the positive negative-value vector explicitly. The nonpositive mixed coefficients also give the general check `q_C(|x|)≤q_C(x)`, consistent with the equivalence of copositivity and positive semidefiniteness in this matrix class.

The four triple determinants are

\[
\begin{array}{ll}
\det C_{012}=(pq-1)r-P,&\det C_{013}=(pq-1)s-P,\\
\det C_{023}=prs-r-s,&\det C_{123}=qrs-r-s.
\end{array}
\tag{8}
\]

With (2), proper-principal positive semidefiniteness and pair strictness reduce exactly to

\[
pq>1,\qquad
r\ge\left\lceil\frac1T\right\rceil,\qquad
t\le p.
\tag{9}
\]

To check sufficiency for pair strictness, the `01` determinant is already positive. If `p≥2`, every negative-edge pair has diagonal product greater than one. If `p=1`, then `T<1`, so the bound on r gives `r,s≥2`, again making each incident pair determinant positive. The leaf pair has coefficient zero and determinant `rs>0`. Equation (8), the orderings, and (9) then give all four nonnegative triple determinants. Positive diagonal entries and positive pair minors ensure that these triple conditions establish positive semidefiniteness of every proper principal matrix.

Only strict inequality `t>T` remains for a formal improving direction. Equality is copositive and is not retained as a negative profile.

## Hand branch with p at most two

The following table applies (2), (9), and `t>T` before using either literal face theorem. Leaf pairs are written in increasing order. It is a finite hand division by the first two deficit values, not an executed enumeration.

| `(p,q)` | T | Minimum r | Sum requirement | Negative leaf pairs before the two face filters |
| --- | --- | ---: | --- | --- |
| `(1,1)` | 0 | — | — | None: pair determinant is zero |
| `(1,2)` | `1/5` | 5 | `r+s≥8` | `(5,5)` |
| `(1,3)` | `1/3` | 3 | `r+s≥7` | `(3,4),(3,5),(4,4),(4,5),(5,5)` |
| `(1,4)` | `3/7` | 3 | `r+s≥6` | `(3,3),(3,4),(3,5),(4,4),(4,5)` |
| `(1,5)` | `1/2` | 2 | `r+s≥5` | `(2,3),(2,4),(2,5),(3,3),(3,4),(3,5)` |
| `(2,2)` | `1/2` | 2 | `r+s≥7` | `(2,5),(3,4),(3,5)` |
| `(2,3)` | `5/7` | 2 | `r+s≥6` | `(2,4)` |
| `(2,4)` | `7/8` | 2 | `r+s≥5` | None |
| `(2,5)` | 1 | 1 | `r+s≥4` | `(1,3),(1,4),(1,5)` |

Here is a direct threshold check of the short lists. At `(1,2)` the proper-face bound forces both leaves five. At `(1,3)`, all allowed leaf pairs have `t≥2/5>1/3`. At `(1,4)`, the only otherwise permitted omitted pair is `(5,5)`, whose reciprocal sum is below `3/7`. For threshold `1/2`, leaf pair `(4,4)` is equality; the sum conditions remove the smaller pairs not shown, and all larger omitted pairs have smaller reciprocal sum. At `(2,3)`, only `(2,4)` remains above `5/7`; `(2,5)` is already below it, as is every pair with both leaves at least three. At `(2,4)`, the largest reciprocal sum compatible with the sum condition is `1/2+1/3<7/8`. At `(2,5)`, only a leaf one can make `t>1`, and the sum bound then requires the other leaf at least three.

The additional condition `t≤p` causes no hidden omission: when `p=1`, all listed leaves are at least two, and otherwise `t≤2≤p` automatically.

The 043 face theorem removes `(1,2;5,5)`, the three `(1,5;2,s)` tuples, and the three `(2,5;1,s)` tuples. The 224 face theorem removes `(1,3;3,4)` and `(1,3;3,5)`. Exactly fifteen normalized tuples remain in this branch.

## Hand branch with p at least three

Now `T≥1`. If `r≥2`, then `t≤1≤T`, so a negative profile requires `r=1`. Proper pair strictness and the other proper-face conditions then hold automatically: `p,q≥3`, `T≥1`, and `t≤2<p`. The remaining inequalities are

\[
1+\frac1s>T,\qquad
s\ge\max(1,10-p-q),\qquad s\le5.
\tag{10}
\]

The six hub pairs give the complete table:

| `(p,q)` | T | Negative possible s before face filters | Outcome |
| --- | --- | --- | --- |
| `(3,3)` | 1 | `4,5` | Both removed by the 224 face `{3,3,1}` |
| `(3,4)` | `11/9` | `3,4` | Both retained |
| `(3,5)` | `7/5` | 2 | Retained |
| `(4,4)` | `3/2` | None | Strict threshold needs `s<2`; sum needs `s≥2` |
| `(4,5)` | `19/11` | 1 | Retained |
| `(5,5)` | 2 | None | Reciprocal sum is at most two |

Thus four normalized tuples remain. In particular `(3,5;1,2)` is not removed by 043: its deficit multiset `{1,2,5}` occurs on a face containing both leaves, whose mutual coefficient is zero. Its all-six faces contain the two hubs and do not have that multiset.

Before the two literal exclusions, the two hand branches contain thirty negative normalized tuples. Seven are removed by 043 and four by 224, leaving nineteen. No separate diagonal test or numerical tolerance is used.

## Complete table and symbolic certificate

The resulting list is below. Each row is a formal matrix (1) with internal counts `(5-p,5-q,5-r,5-s)` in the normalized role order. Its full determinant is

\[
D=(pq-1)rs-P(r+s).
\tag{11}
\]

| Normalized deficits `(p,q;r,s)` | Internal counts | D | Distinct physical matrix placements |
| --- | --- | ---: | ---: |
| `(1,3;4,4)` | `(4,2,1,1)` | -16 | 12 |
| `(1,3;4,5)` | `(4,2,1,0)` | -14 | 24 |
| `(1,3;5,5)` | `(4,2,0,0)` | -10 | 12 |
| `(1,4;3,3)` | `(4,1,2,2)` | -15 | 12 |
| `(1,4;3,4)` | `(4,1,2,1)` | -13 | 24 |
| `(1,4;3,5)` | `(4,1,2,0)` | -11 | 24 |
| `(1,4;4,4)` | `(4,1,1,1)` | -8 | 12 |
| `(1,4;4,5)` | `(4,1,1,0)` | -3 | 24 |
| `(1,5;3,3)` | `(4,0,2,2)` | -12 | 12 |
| `(1,5;3,4)` | `(4,0,2,1)` | -8 | 24 |
| `(1,5;3,5)` | `(4,0,2,0)` | -4 | 24 |
| `(2,2;2,5)` | `(3,3,3,0)` | -12 | 12 |
| `(2,2;3,4)` | `(3,3,2,1)` | -6 | 12 |
| `(2,2;3,5)` | `(3,3,2,0)` | -3 | 12 |
| `(2,3;2,4)` | `(3,2,3,1)` | -2 | 24 |
| `(3,4;1,3)` | `(2,1,4,2)` | -3 | 24 |
| `(3,4;1,4)` | `(2,1,4,1)` | -1 | 24 |
| `(3,5;1,2)` | `(2,0,4,3)` | -2 | 24 |
| `(4,5;1,1)` | `(1,0,4,4)` | -3 | 12 |
| Total | 19 normalized types | | 348 |

The unique count-five edge identifies the leaf pair intrinsically, so a matrix automorphism cannot interchange a hub with a leaf. Within a pair, an interchange preserves the matrix exactly when its two diagonal deficits agree. Consequently the number of distinct physical placements of a normalized type is

\[
\frac{24}{(2\text{ if }p=q\text{ else }1)
                 (2\text{ if }r=s\text{ else }1)}.
\tag{12}
\]

Different normalized rows cannot overlap, because the unique count-five edge and the two unordered diagonal pairs recover their normalized tuple. Summing (12) gives 348. Fixing the count-five edge at `23` instead leaves 58 diagonal assignments. These are hand counts of formal matrices, not counts of legal links or an executed search.

For every surviving row, put `M=rs+r+s` and define

\[
v=\bigl((q+1)M,\ (p+1)M,\ s(p+1)(q+1),\ r(p+1)(q+1)\bigr)^{\mathsf T}.
\tag{13}
\]

All entries are positive integers. Direct multiplication gives

\[
Cv=D\mathbf1.
\tag{14}
\]

For the first coordinate, for example, `p(q+1)−(p+1)=pq−1`, leaving `(pq−1)M−(p+1)(q+1)(r+s)=D`. The second coordinate is identical after interchanging p,q. For a leaf coordinate, the factor is `rs(p+1)(q+1)−PM=D`. Since every tabulated D is nonzero, (14) identifies `v=adj(C)1`. Thus every row is a genuine formal full-support obstruction, with `vᵀCv=D∑v_i<0`, without a separate witness search.

Equation (8) shows that the only singular proper triple among the nineteen types is `012` for `(2,2;2,5)`. Its internal counts are `333` and its kernel is `(1,1,1)`. The other eighteen types have strictly positive proper triple determinants and positive definite proper principal matrices. Neither the 043 nor the 224 face theorem supplies a premise on that `333` face.

## Scope of the reduction

Every actual improving link with this crossing pattern must have one of the listed formal matrices, by the retained restrictions and the complete hand branch division. Conversely, every listed matrix passes exactly the stated aggregate, principal, and two face filters and has a strict negative direction. This converse is an algebraic statement; it does not certify any actual crossing assignment or any internal-pair realization.

Entrywise diagonal comparison can give lower quadratic forms, but it does not justify replacing all nineteen exact types by only those with larger internal counts in a literal realization question. An internal augmentation can violate an old-edge clause. No such replacement, finite target expansion, or new execution is made here.

The classification remains independent of any stronger crossing-only literal proof. It supplies no ordinary strict-density counterexample and does not close the broader four-row route. The actual verified benchmark remains `5/9`.
