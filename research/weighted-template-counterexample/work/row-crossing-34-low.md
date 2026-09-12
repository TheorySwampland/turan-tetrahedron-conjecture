# Crossing sum thirty-four below seven

## Formal boundary

At crossing sum `B=34`, with every crossing count at most six, the retained improving-candidate restrictions leave exactly **26 normalized noncopositive formal matrices**, representing **492 distinct physical matrix placements**. The three crossing patterns contribute seven, thirteen, and six normalized types. The last six include the already excluded exact targets A0 and A1, accounting for 24 placements. Removing those historical exact targets leaves **24 normalized formal types and 468 placements** not excluded by the specific filters used here.

This is a complete classification for the stated aggregate, principal-matrix, and literal face filters. It does not assert that any listed matrix has an actual legal realization. In particular, no stronger crossing-only skeleton theorem is assumed. The matrices provide possible constructive targets, without a new target union, implementation, execution allocation, or claim of ordinary density above `5/9`.

Lacia read the complete [entry](../ENTRY.md), the current [crossing-35 report](../output/row-crossing-35-report.md), and the applicable retained face proofs. The three patterns were divided among independent hand analysts, and the complete note receives a separately authored [review](row-crossing-34-low-review.md). No mathematical program, enumeration program, model import, syntax execution, native solver, proof checker, or historical replay was run. Only this new proof and its independent review are written.

## Premise and three patterns

Let `a_i` denote the internal count of row i and `b_ij` its crossing count with row j. Set `d_i=5-a_i`, so the complementary matrix is `C=5J-A`. The retained improving assumptions are

\[
1\le d_i\le5,\qquad \sum_i d_i\ge9,
\qquad C_I\succeq0\quad(\varnothing\ne I\subsetneq\{0,1,2,3\}),
\tag{1}
\]

with every pair determinant strictly positive. The diagonal sum condition is the accepted internal-count bound `∑a_i≤11`; at `B=34` it also gives unit score `68+∑a_i≤79`. The [proper-support theorem](row-triple-closure.md) and [full-support theorem](row-four-support.md) justify the proper-principal conditions under an improving assumption. These retained results are used as premises, not rerun.

All crossing deficiencies `6-b_ij` are nonnegative integers and sum to two. Consequently, up to formal relabeling, there are exactly the following patterns in edge order `(01,02,03,12,13,23)`:

| Pattern | Crossing vector | Exceptional entries of C | Number of saturated triangles |
| --- | --- | --- | ---: |
| One block four | `(6,6,6,6,6,4)` | `C_23=1` | 2 |
| Two adjacent blocks five | `(6,6,6,5,5,6)` | `C_12=C_13=0` | 1 |
| Two disjoint blocks five | `(5,6,6,6,6,5)` | `C_01=C_23=0` | 0 |

Every other off-diagonal entry is minus one. Formal relabeling organizes count matrices; it is not claimed to preserve physical RBRB legality. Physical placements are counted separately.

The applicable accepted literal filters are:

* The [043 exclusion](row-boundary-face.md): no all-six face with internal multiset `{0,3,4}`, equivalently deficit multiset `{1,2,5}`.
* The [224 implication](row-two-two-four-face.md): a count-four center with count-two leaves and both incident crossings six forces the leaf crossing at most five. In particular it excludes an all-six face with deficit multiset `{1,3,3}`.
* The [count-four centered implication](row-high-centered-equality.md): a count-four center with count-three leaves and both incident crossings six forces the leaf crossing at most four.
* The [count-three centered implication](row-low-centered-equality.md): a count-three center with count-four leaves and both incident crossings six forces the leaf crossing at most four.

Their independently reviewed scope covers every physical support and placement. The all-six face filters are only applied when all three specified crossings are six. All listed survivors also pass the stronger centered implications. The generic bounds `a_i+b_ij≤10` and triangle crossing sum at most eighteen already hold for these patterns and `a_i≤4`.

## One block four

Write

\[
C_4(p,q,r,s)=
\begin{pmatrix}
p&-1&-1&-1\\
-1&q&-1&-1\\
-1&-1&r&1\\
-1&-1&1&s
\end{pmatrix},\qquad p\le q,\quad r\le s.
\tag{2}
\]

Set

\[
L=\begin{pmatrix}r&1\\1&s\end{pmatrix},\quad
m=rs-1,\quad h=L^{-1}\mathbf1=\frac{(s-1,r-1)^{\mathsf T}}m,
\quad t=\frac{r+s-2}m,\quad P=p+q+2,\quad T=\frac{pq-1}P.
\tag{3}
\]

Pair strictness gives `m>0`, so `L` is positive definite, and the integral deficit lower bound gives `h≥0`. For hub masses x,y and leaf vector z, direct completion of squares yields

\[
\begin{aligned}
F_4={}&(z-(x+y)h)^{\mathsf T}L(z-(x+y)h)\\
&+\frac{((p+1)x-(q+1)y)^2}{P}
+(T-t)(x+y)^2.
\end{aligned}
\tag{4}
\]

It follows exactly that

\[
C_4\text{ is copositive}\quad\Longleftrightarrow\quad
C_4\succeq0\quad\Longleftrightarrow\quad t\le T.
\tag{5}
\]

Indeed, the right-hand inequality makes every term in (4) nonnegative. If `t>T`, choose `x=q+1`, `y=p+1`, `z=Ph`; the value is `P²(T-t)<0` and all coordinates are nonnegative. Equality in (5) is included. For the retained negative cases below, `r,s≥2`, so this witness is strictly positive and can be made integral by multiplying by m.

The proper triple determinants are

\[
\det C_{012}=(pq-1)r-P,\quad
\det C_{013}=(pq-1)s-P,\quad
\det C_{023}=m(p-t),\quad
\det C_{123}=m(q-t).
\tag{6}
\]

Thus, in addition to positive pair minors, the exact proper-face conditions are `r,s≥1/T` and `p,q≥t`. If `r=1`, then `t=1`, while the first condition forces `T≥1`; such a matrix is copositive. Hence a retained negative case has `r,s≥2`, giving `t≤2/3`, and `p,q≥t` becomes automatic and strict. The remaining pair conditions follow from `pq>1` and `r,s≥2`.

The function T increases in each hub deficit. Therefore only hub pairs `12,13,14,15,22` can have `T<2/3`. The complete hand branch is:

| `(p,q)` | T | Negative leaf branch and literal filter |
| --- | --- | --- |
| `(1,2)` | `1/5` | Proper faces force `r=s=5`; the all-six 043 face excludes it. |
| `(1,3)` | `1/3` | `r≥3`; negativity is `(r-3)(s-3)<4`. Every `r=3` case has a 224 all-six face; the remaining pairs are `44,45`. |
| `(1,4)` | `3/7` | `r≥3`; exactly `33,34` are negative. Pair `35` is equality and larger pairs are copositive. |
| `(1,5)` | `1/2` | Negativity forces `r=2`; every such case has a 043 all-six face. |
| `(2,2)` | `1/2` | Negativity forces `r=2`; total deficit at least nine leaves `s=3,4,5`. |

For threshold one-half the strict inequality is `(r-2)(s-2)<1`, which explains both final branches without discarding equality. The all-six faces are exactly `012,013`. The other two faces have crossing pattern `6,6,4` and cannot be removed by an all-six face theorem.

The full determinant is

\[
D_4=(rs-1)(pq-1)-(r+s-2)(p+q+2).
\tag{7}
\]

| Normalized deficits `(p,q;r,s)` | Internal counts | `D_4` | Physical placements |
| --- | --- | ---: | ---: |
| `(1,3;4,4)` | `(4,2,1,1)` | -6 | 12 |
| `(1,3;4,5)` | `(4,2,1,0)` | -4 | 24 |
| `(1,4;3,3)` | `(4,1,2,2)` | -4 | 12 |
| `(1,4;3,4)` | `(4,1,2,1)` | -2 | 24 |
| `(2,2;2,3)` | `(3,3,3,2)` | -3 | 12 |
| `(2,2;2,4)` | `(3,3,3,1)` | -3 | 12 |
| `(2,2;2,5)` | `(3,3,3,0)` | -3 | 12 |
| Total | Seven types | | 108 |

The first four have positive definite proper principal matrices. The last three retain the singular all-six `333` face `012`, whose positive null vector is `(1,1,1)`. Its coupling to the fourth row is `−1−1+1=−1`, explaining why those singular cases allow strict full-support negativity. Neither 043 nor 224 excludes that face.

## Two adjacent blocks five

Here the role order is fixed by the negative-entry graph: row zero is its degree-three vertex, row one its degree-one vertex, and only the two remaining vertices can be interchanged. Write

\[
C_A(p,q,r,s)=
\begin{pmatrix}
p&-1&-1&-1\\
-1&q&0&0\\
-1&0&r&-1\\
-1&0&-1&s
\end{pmatrix},\qquad r\le s.
\tag{8}
\]

Let `m=rs-1>0`, `n=r+s+2`, and `R=n/m`. Completing the pendant square and then the two leaf squares, with `L_-=[[r,-1],[-1,s]]`, gives

\[
F_A=q\left(x_1-\frac{x_0}{q}\right)^2
+\left(z-x_0L_-^{-1}\mathbf1\right)^{\mathsf T}
 L_-\left(z-x_0L_-^{-1}\mathbf1\right)
+\left(p-\frac1q-R\right)x_0^2.
\tag{9}
\]

The vector `L_-^{-1}1=((s+1),(r+1))/m` is strictly positive. Consequently the exact test, including equality, is

\[
C_A\text{ is copositive}\quad\Longleftrightarrow\quad
C_A\succeq0\quad\Longleftrightarrow\quad p-\frac1q\ge R.
\tag{10}
\]

The proper triple determinants in lexicographic support order are

\[
pqr-q-r,\quad pqs-q-s,\quad pm-n,\quad qm.
\tag{11}
\]

Thus the exact proper-face requirements, in addition to the strict pair products `pq,pr,ps,rs>1`, are

\[
p\ge R,\qquad p\ge\frac1q+\frac1r.
\tag{12}
\]

The second inequality also implies the corresponding one with s. The zero-entry pairs have automatically positive determinants. Set `F=pm-n`. Full negativity is

\[
F\ge0,\qquad D_A=qF-m<0.
\tag{13}
\]

Because `q≥1`, (13) forces `p<R+1`, while proper-face positivity gives `p≥R`. Therefore **p is exactly `ceil(R)`**. This gives a short complete branch over the fifteen ordered leaf pairs, with `11` immediately disallowed by pair strictness:

| `(r,s)` | `R` | Forced p | Outcome for q |
| --- | --- | ---: | --- |
| `(1,2)` | 5 | 5 | All-six 043 face; excluded |
| `(1,3)` | 3 | 3 | All-six 224 face; excluded |
| `(1,4)` | `7/3` | 3 | `q=1` |
| `(1,5)` | 2 | 2 | All-six 043 face; excluded |
| `(2,2)` | 2 | 2 | `q=3,4,5` by the total-deficit bound |
| `(2,3)` | `7/5` | 2 | Negativity requires `q=1`, but total deficit is only eight |
| `(2,4)` | `8/7` | 2 | `q=1` |
| `(2,5)` | 1 | 1 | All-six 043 face; excluded |
| `(3,3)` | 1 | 1 | All-six 224 face; excluded |
| `(3,4)` | `9/11` | 1 | `q=2,3,4,5` |
| `(3,5)` | `5/7` | 1 | `q=2,3` |
| `(4,4)` | `2/3` | 1 | `q=2` |
| `(4,5)` | `11/19` | 1 | `q=2` |
| `(5,5)` | `1/2` | 1 | Negativity requires `q=1`, violating pair strictness |

Each allowed q satisfies (12), pair strictness, and total deficit at least nine. The only all-six face is `023`; 043 and 224 are applied only there. The two centered star bounds have no forbidden premise on the retained entries.

The grouped complete list is:

| Normalized deficits `(p,q,r,s)` | q values where variable | `D_A` in that order | Physical placements |
| --- | --- | --- | ---: |
| `(2,q,2,2)` | `3,4,5` | `-3,-3,-3` | 36 |
| `(3,1,1,4)` | — | `-1` | 24 |
| `(2,1,2,4)` | — | `-1` | 24 |
| `(1,q,3,4)` | `2,3,4,5` | `-7,-5,-3,-1` | 96 |
| `(1,q,3,5)` | `2,3` | `-6,-2` | 48 |
| `(1,2,4,4)` | — | `-5` | 12 |
| `(1,2,4,5)` | — | `-3` | 24 |
| Total | Thirteen types | | 264 |

A uniform strictly positive integer witness is

\[
w_A=(qm,m,q(s+1),q(r+1))^{\mathsf T},
\qquad C_Aw_A=(D_A,0,0,0)^{\mathsf T}.
\tag{14}
\]

Thus `w_A^T C_A w_A=qmD_A<0` for every listed type. No determinant sign is used without an explicit nonnegative witness. Equality `D_A=0` in (10) is positive semidefinite, with the same positive vector as a null vector.

The three types `(2,q,2,2)` retain a singular all-six `333` face `023`; every other listed type has positive definite proper principal matrices. Its null vector `(1,1,1)` couples to the pendant row by `−1+0+0=−1`. In particular, internal counts `(3,2,3,3)` with mass vector `(3,1,3,3)` give quadratic value minus three. This is a formal conditional improvement mechanism; literal feasibility of its face and external column is not established here.

## Two disjoint blocks five

Write

\[
C_D(p,q,r,s)=
\begin{pmatrix}
p&0&-1&-1\\
0&q&-1&-1\\
-1&-1&r&0\\
-1&-1&0&s
\end{pmatrix},\qquad
\alpha=\frac1p+\frac1q,\quad\beta=\frac1r+\frac1s.
\tag{15}
\]

For `u=x_0+x_1` and `v=x_2+x_3`, the exact identity is

\[
F_D=\frac{(px_0-qx_1)^2}{p+q}
+\frac{(rx_2-sx_3)^2}{r+s}
+\frac{u^2}{\alpha}+\frac{v^2}{\beta}-2uv.
\tag{16}
\]

The minimizing split of each nonnegative part sum is nonnegative. Therefore

\[
C_D\text{ is copositive}\quad\Longleftrightarrow\quad
C_D\succeq0\quad\Longleftrightarrow\quad\alpha\beta\le1.
\tag{17}
\]

All proper faces are positive semidefinite exactly when

\[
\alpha\le r,s,\qquad\beta\le p,q,
\tag{18}
\]

in addition to strict cross-pair products `pr,ps,qr,qs>1`. The zero-entry pair determinants are positive automatically. The corresponding triple determinants are `pq(r-α)`, `pq(s-α)`, `rs(p-β)`, and `rs(q-β)`.

If all four deficits are at least two, then `α,β≤1`, so there is no negative case. Normalize a deficit one to `p=1`, take `p≤q` and `r≤s`, and use pair strictness to obtain `r,s≥2`. All deficit-one vertices must lie on this same side of the zero matching. This fixes the side normalization uniquely.

If `q=1`, a leaf deficit two would be an internal-count-three center joined by two sixes to count-four leaves whose mutual crossing is five. The count-three centered implication therefore forces `r,s≥3`. Negativity then forces `r=3`, since `r≥4` gives `αβ≤1`. The total-deficit bound gives `s≥4`; precisely `s=4,5` remain. They are the previous exact targets A1 and A0.

If `q≥2`, then `r≥3` would give `α≤3/2` and `β≤2/3`, again making the product at most one. Thus `r=2`. Pair `r=s=2` would be an internal-count-four center at p joined by two sixes to count-three leaves whose mutual crossing is five. The count-four centered implication excludes it. Consequently `s≥3`, and the two remaining strict and weak conditions reduce to

\[
(q-1)(s-2)<4,\qquad q+s\ge6,
\quad 2\le q\le5,\quad3\le s\le5.
\tag{19}
\]

For `s=3`, these give `q=3,4`; for `s=4,5`, they give `q=2`. This completes the hand classification. The 043 filter has no all-six face here, and the stronger 224 implication causes no additional exclusion: its leaf crossing is already five whenever its two incident sixes occur.

Let

\[
D_D=pqrs-(p+q)(r+s).
\tag{20}
\]

| Normalized deficits `(p,q;r,s)` | Internal counts | `D_D` | Physical placements | Retained status |
| --- | --- | ---: | ---: | --- |
| `(1,1;3,4)` | `(4,4,2,1)` | -2 | 12 | Exact A1 placements already excluded |
| `(1,1;3,5)` | `(4,4,2,0)` | -1 | 12 | Exact A0 placements already excluded |
| `(1,2;2,4)` | `(4,3,3,1)` | -2 | 24 | Formal survivor |
| `(1,2;2,5)` | `(4,3,3,0)` | -1 | 24 | Formal survivor |
| `(1,3;2,3)` | `(4,2,3,2)` | -2 | 24 | Formal survivor |
| `(1,4;2,3)` | `(4,1,3,2)` | -1 | 24 | Formal survivor |
| Total | Six types | | 120 | 96 beyond A0/A1 |

Every matrix in this table has positive definite proper principal matrices. A uniform positive integer witness is

\[
w_D=(q(r+s),p(r+s),pqs,pqr)^{\mathsf T},
\qquad C_Dw_D=(0,0,D_D,D_D)^{\mathsf T}.
\tag{21}
\]

Its quadratic value is `pq(r+s)D_D<0`. Equality in (17) remains positive semidefinite and gives a positive null vector by (21); it is not counted as a negative type.

The previous [saturation report](../output/row-saturation-report.md) and its [independent execution review](row-partial-anchor-execution-review.md) record the verified exclusion of exactly the twelve A0 and twelve A1 placements, within the separate A0/A1/B union. Their matches here are formal row permutations, not an assumed symmetry of the fixed seed. No historical certificate or control is replayed. That exact result supplies no exclusion of the four other normalized types or of arbitrary matrices sharing an internal multiset.

## Placement count and remaining mechanism

The exceptional crossing pattern distinguishes the three classes, so their placements never overlap. In the one-block-four pattern the exceptional edge intrinsically identifies the leaf pair. Its automorphisms can only swap the two hubs or the two leaves, and such a swap fixes a matrix precisely when their deficits agree. Thus a normalized type has `24/[(2 if p=q else 1)(2 if r=s else 1)]` distinct placements.

For adjacent fives, the unique degree-three and degree-one vertices fix p and q, leaving only the leaf swap. A type has twelve placements when `r=s`, and twenty-four otherwise. For disjoint fives, the deficit-one side fixes which part is first in every retained case. The first two types have the equal pair `p=q=1` and twelve placements; each other type has no nontrivial matrix automorphism and twenty-four placements. These give the hand totals `108+264+120=492`, or 468 after removing the 24 known A0/A1 placements. The counts refer to formal matrices, not legal old-pair assignments.

The criteria (5), (10), and (17) are exact and retain all equality cases. The branch tables exhaust the integral deficit choices under (1) and the stated literal filters. Six normalized negative types retain a singular all-six `333` face, three in each of the first two patterns; all other twenty have positive definite proper principal matrices. The nonnegative null face is not a reason to discard those six: its explicit negative outside coupling is their full-support mechanism.

This produces a finite and independently checkable formal boundary. It does not settle literal realizability of the remaining types, close the `B=34` route, or provide an actual strict-density counterexample. Raising internal counts or moving a deficiency between blocks can break old-edge legality, so no unproved monotone realization reduction replaces the exact types. Any later analytic or native realization step requires its own stated scope; none is carried out here.
