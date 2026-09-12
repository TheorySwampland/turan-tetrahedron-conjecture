# Fourth four-row diagonal loss

## Result and scope

Every actual legal old-pair link on the fixed ordered RBRB seed with total internal count twelve has copositive deficit matrix `C=5J-A`. Under an assumed improving direction, the retained restriction `a_r≤4` leaves the five internal-count multisets `0444`, `1344`, `2244`, `2334`, and `3333`. They are first closed when all cross counts are at most six. A count-seven block can occur only in `1344` or `2244`, and the final boundary argument closes those cases too. The already proved count-eight and count-nine exclusion covers the remaining cross counts. Consequently every improving link in this route must satisfy

\[
\sum_{r=0}^3 a_r\le11.
\tag{1}
\]

This is an improvement-only restriction, not a universal internal-count cutoff for every legal link. The already established cross-count restriction remains at most seven. Smaller internal sums remain unresolved.

A formal family with internal counts `(r,2,4,4)`, for `r=0,1`, survives all the aggregate and principal filters used here. Its unit score is `78+r` and its deficit determinant is `-(1+r)`. No literal realization is supplied or inferred. The family records why the present boundary argument cannot simply be extended to all smaller internal counts by monotonicity.

The premises are the completed [proper-support closure](row-triple-closure.md), its [full-support consequence](row-four-support.md), the [high-centered equality theorem](row-high-centered-equality.md), the [low-centered equality theorem](row-low-centered-equality.md), the [pair geometry](row-count-geometry.md), the [count-eight and count-nine exclusion](row-large-cross-four.md), and the retained [unit maximum eighty](row-link.md) and [score-eighty copositivity result](../output/row-mass-report.md). The [large-cross report](../output/row-large-cross-report.md) records the established improving-candidate bounds `a_r≤4` and `∑a_r≤12`. The finite premises are used as retained results, not rerun.

Lacia read the complete entry and the latest report. The derivations are by hand, with independent hand analysts checking the `2334` and `3333` branches. No mathematical program, enumeration program, model import, native solver, proof checker, or historical replay was run. No frozen source, proof, or campaign was changed. A separate full-note review is required before these new conclusions are used downstream.

## Common reduction

Suppose an actual legal link in one of the five sum-twelve strata were improving. Write `d_r=5-a_r` and `c_rs=5-b_rs`. Proper-support copositivity forces the negative direction to use all four coordinates. Its full-support consequence gives strictly positive principal pair determinants, hence

\[
c_{rs}^2<d_rd_s.
\tag{2}
\]

In the first five case sections, assume `b_rs≤6`. Every mixed coefficient is then an integer at least minus one, and each negative coefficient is exactly minus one. Two count-four rows have deficit diagonal one, so (2) forces their mutual coefficient to be zero regardless of this extra cross-count assumption. Their principal block is an identity matrix. These are consequences under the assumed improving direction, not universal descriptions of arbitrary legal links.

The internal sum twelve gives `∑d_r=8`. The unit score is even. The checked maximum eighty together with copositivity of all score-eighty links therefore forces an improving link to have `W(1)≤78`. Equivalently,

\[
F(\mathbf1)=\mathbf1^{\mathsf T}C\mathbf1
=8+2\sum_{r<s}c_{rs}=80-W(1)\ge2.
\tag{3}
\]

The score-eighty copositivity premise matters here: the unit maximum alone would allow `F(1)=0`. Every use of (3) below concerns the assumed improving link.

All displayed lower forms are comparisons on nonnegative masses: a nonnegative mixed coefficient may be lowered to zero, or a coefficient known to be at least one may be lowered to one. Such comparisons do not construct another legal link. Relabeling variables in these forms does not assert a physical row-permutation symmetry.

## Zero with three fours

Let x have internal count zero and let `z_1,z_2,z_3` be the count-four masses. Their high block is `I_3` by (2). Every incident mixed coefficient is at least minus one, so

\[
F\ge5x^2+\sum_{h=1}^3z_h^2-2x\sum_{h=1}^3z_h
=2x^2+\sum_{h=1}^3(z_h-x)^2\ge0.
\tag{4}
\]

No score premise or equality theorem is needed for this stratum.

## One and three with two fours

Let x,y have internal counts one and three, and let `z_1,z_2` be the count-four masses. Write `c=C_xy≥-1`. Let `α_h` indicate a negative x-to-high coefficient, and let `β_h` indicate a negative y-to-high coefficient. Put

\[
k=\alpha_1+\alpha_2,\quad
\ell=\beta_1+\beta_2,\quad
m=\alpha_1\beta_1+\alpha_2\beta_2.
\]

The high block is `I_2`. The low-centered literal theorem forbids `ℓ=2`: its conclusion would make the high-high coefficient at least one, contradicting its exact zero value. Hence `k≤2`, `ℓ≤1`, and `m≤1`. Completing the high-coordinate squares gives

\[
F\ge\sum_{h=1}^2(z_h-\alpha_hx-\beta_hy)^2
+(4-k)x^2+(2-\ell)y^2+2(c-m)xy.
\tag{5}
\]

If `c≥0`, the remaining form dominates `2x²+y²−2xy=(x-y)²+x²`.

If `c=-1`, a common negative high neighbor would give a proper `(1,3,4)` triple with all three cross counts six. Its form at masses `(x,y,z)=(1,1,2)` is `4+2+4−2−4−4=0`, so that particular vector alone does not exclude it. Instead use `(x,y,z)=(2,3,5)`, whose value is

\[
16+18+25-12-20-30=-3<0.
\]

Proper-support copositivity therefore forces `m=0`. In (5), `4-k≥2` and `2-ℓ≥1`, so the remaining form again dominates `(x-y)²+x²`. This closes `1344` without the score premise.

## Two twos with two fours

Now x,y both have internal count two, and `z_1,z_2` are the count-four masses. Use the same indicators and `c=C_xy≥-1`. The square elimination becomes

\[
F\ge\sum_{h=1}^2(z_h-\alpha_hx-\beta_hy)^2
+(3-k)x^2+(3-\ell)y^2+2(c-m)xy.
\tag{6}
\]

First suppose `c≥0`. Unless `k=ℓ=2`, the two indicator subsets have intersection size `m≤1`, and each residual diagonal is at least one. The residual form in (6) therefore dominates `(x-y)²`. If `k=ℓ=2`, all four low-to-high coefficients are minus one and the high-high coefficient is zero. Equation (3) reads `2c≥2`, so `c≥1`. Then (6) again dominates the two high squares plus `(x-y)²`.

Suppose instead `c=-1`. The case `k+ℓ=4` gives `F(1)=8−10=-2`, contradicting (3). If `k+ℓ≤2`, an intersection `m=1` can occur only at `k=ℓ=1`, and its residual form is `2(x-y)²`. With `m=0`, both residual diagonals are at least one and the residual form dominates `(x-y)²`.

Only `k+ℓ=3` remains. Relabel x,y and the high variables so that x has two negative high neighbors and y is negatively joined only to `z_1`. The missing coefficient is `t=C_yz2≥0`. The four negative edges are `xy,xz_1,xz_2,yz_1`, and all other mixed entries are t and the high-high zero. Thus (3) gives `2t≥2`. Lowering t to one yields

\[
F\ge(z_1-x-y)^2+(z_2-x+y)^2+(x-y)^2\ge0.
\tag{7}
\]

This exhausts the indicator subsets and closes `2244`.

## Two, three, three, four

Use masses a,b,c,h with deficit diagonals `3,2,2,1`. Let the negative graph have an edge precisely at a mixed coefficient minus one.

Two local implications will be used. If h is negatively joined to a and b, then `C_ab≥0`; otherwise the proper triple at `(a,b,h)=(1,1,2)` has value `3+2+4−2−4−4=-1`. The same holds with c replacing b. If h is negatively joined to b and c, the high-centered literal theorem instead gives `C_bc≥1`.

Classify by the negative degree of h. If that degree is zero, discard its nonnegative incident terms and use proper-support copositivity.

For degree three, the two local implications give

\[
F\ge(h-a-b-c)^2+(a-b)^2+(a-c)^2.
\tag{8}
\]

For degree two with neighbors b,c, they give

\[
F\ge(h-b-c)^2+(a-b)^2+(a-c)^2+a^2.
\tag{9}
\]

For degree two with neighbors a,b, we have `C_ab≥0`. If `C_bc≥0`, a lower form is

\[
(h-a-b)^2+(a-b)^2+(a-c)^2+c^2.
\tag{10}
\]

If `C_ac≥0`, a lower form is

\[
(h-a-b)^2+(a-b+c)^2+(a-c)^2.
\tag{11}
\]

Otherwise `C_ac=C_bc=-1`. The four negative edges give `F(1)=2(C_ab+C_hc)≥2`. At least one of these two remaining nonnegative coefficients is at least one. The respective lower forms are

\[
\begin{array}{ll}
C_{ab}\ge1:&(h-a-b)^2+(a-c)^2+(b-c)^2+a^2,\\[2pt]
C_{hc}\ge1:&(h-a-b+c)^2+(a-b)^2+a^2+c^2.
\end{array}
\tag{12}
\]

For degree one with neighbor a, allow every low-low coefficient to equal minus one. The resulting lower form is

\[
(h-a)^2+(a-b)^2+(a-c)^2+(b-c)^2.
\tag{13}
\]

For degree one with neighbor b, if any low-low coefficient is nonnegative, the corresponding lower forms are

\[
\begin{array}{ll}
C_{ab}\ge0:&(h-b)^2+(b-c)^2+(c-a)^2+2a^2,\\[2pt]
C_{ac}\ge0:&(h-b)^2+(a-b+c)^2+(a-c)^2+a^2,\\[2pt]
C_{bc}\ge0:&(h-b)^2+(b-a)^2+(a-c)^2+a^2+c^2.
\end{array}
\tag{14}
\]

Otherwise the low rows form a negative triangle. Now `F(1)=2(C_ha+C_hc)≥2`, and the respective positive-coefficient cases give

\[
\begin{array}{ll}
C_{ha}\ge1:&(h-b+a)^2+(a-c)^2+(b-c)^2+a^2,\\[2pt]
C_{hc}\ge1:&(h-b+c)^2+(a-b)^2+(a-c)^2+a^2.
\end{array}
\tag{15}
\]

The degree-one case with neighbor c follows by exchanging b,c. Every lower form (8)–(15) is a sum of squares. This exhausts the negative graph and closes `2334`. This branch does not need the strict pair or nonnegative triple determinant filters beyond the stated proper-support and literal premises.

## Four threes

Here every deficit diagonal is two. Equation (2) and `c_rs≥-1` give `c_rs∈{-1,0,1}`. Equation (3) gives `∑c_rs≥-3`. Five negative edges would contribute minus five, while the sole remaining coefficient is at most one; six negative edges are still worse. Thus the negative graph G has at most four edges.

With at most three edges, G has maximum degree at most two, except for the three-leaf star. In the degree-at-most-two case,

\[
x^{\mathsf T}(2I-A_G)x
=\sum_{ij\in E(G)}(x_i-x_j)^2
+\sum_i(2-\deg_G i)x_i^2\ge0.
\tag{16}
\]

For the star centered at vertex one, the same form is

\[
2\sum_{i=2}^4(x_i-x_1/2)^2+x_1^2/2\ge0.
\tag{17}
\]

The discarded positive mixed entries only help copositivity. With four edges, G is either a four-cycle, covered by (16), or a triangle with a pendant edge. In the latter case label the negative edges `12,13,23,14`. Equation (3) forces `c_24+c_34≥1`. Exchange vertices two and three to take `c_24=1`, and write `c_34=t∈{0,1}`. Then

\[
F=(x_1-x_2-x_4)^2+(x_1-x_3)^2+(x_2-x_3)^2+x_4^2+2t x_3x_4\ge0.
\tag{18}
\]

This closes `3333`. Triple determinant inequalities are not needed in this branch.

## Count-seven boundary

The preceding five cases close every sum-twelve candidate with all cross counts at most six. The existing large-cross theorem excludes an improving candidate containing a count-eight or count-nine block. It remains to consider a count-seven block `ij`.

The joint pair bound gives `a_i+a_j≤4`, and the ordered pair bounds give `a_i,a_j≤3`. Since the other two internal counts are at most four and the total is twelve, equality is necessary: `a_i+a_j=4` and both other rows have count four. Thus the only endpoint pairs are `(1,3)` and `(2,2)`, giving precisely `1344` and `2244`. Every other block is incident to a count-four row and has count at most six. The sole count-seven block has coefficient minus two, and the high-high coefficient is again zero by (2).

Let x,y denote the low masses, and let `h_1,h_2` be the high masses. The two low masses cannot both have coefficient minus one to the same high row. In either stratum their deficit diagonals sum to six, and the proper triple at `(x,y,h)=(1,1,2)` would have value

\[
6+4-4-4-4=-2<0.
\tag{19}
\]

Thus the two sets of negative high neighbors are disjoint. Their sizes k,ℓ satisfy `k+ℓ≤2`. After dropping nonnegative low-high terms and completing high squares, the residual form is

\[
(d_x-k)x^2+(d_y-\ell)y^2-4xy.
\tag{20}
\]

### Two twos

Here `d_x=d_y=3`. For `k+ℓ≤1` the product of the residual diagonals is at least six, and for `k=ℓ=1` it is four. Their diagonals are positive, so (20) is positive semidefinite in all these cases.

Only two negative high edges on the same low endpoint remain. Take `k=2,ℓ=0`. Write `t_1,t_2≥0` for the other endpoint's high coefficients. The coefficient minus two on xy together with the two negative high edges gives `F(1)=2(t_1+t_2)≥2` by (3). Exchange the high labels to take `t_1≥1`. The resulting lower form is

\[
F\ge(h_1-x+y)^2+(h_2-x)^2+(x-y)^2+y^2\ge0.
\tag{21}
\]

The case `k=0,ℓ=2` follows by exchanging x,y. This closes `2244` with a count-seven block.

### One and three

Take x to have internal count three and deficit two, and y to have internal count one and deficit four. The low-centered literal theorem, together with the high-high coefficient zero, gives `k≤1`. For `k=0`, the disjointness bound gives `ℓ≤2`, and (20) dominates `2(x-y)²`. For `k=1,ℓ=0`, it equals `(x-2y)²`.

Only `k=ℓ=1` remains. Relabel high variables so that `C_xh1=C_yh2=-1`, and put `u=C_yh1≥0`, `v=C_xh2≥0`. Equation (3) reads `F(1)=2(u+v)≥2`. If `u≥1`, lowering it to one gives

\[
F\ge(h_1-x+y)^2+(h_2-y)^2+(x-y)^2+y^2\ge0.
\tag{22}
\]

If `v≥1`, its lower form instead has the orthant decomposition

\[
F\ge(h_1-x)^2+(x-2y+h_2)^2+2yh_2\ge0.
\tag{23}
\]

The last term is nonnegative because masses are nonnegative. This case does not assert positive semidefiniteness on unrestricted real vectors. The two integer alternatives exhaust `u+v≥1` and close `1344` with a count-seven block.

All sum-twelve candidates are now excluded. Together with the retained bound `∑a_r≤12`, this establishes (1) for every improving link in the fixed route.

## Formal lower-sum countercontrol

For `r=0,1`, consider the formal matrices

\[
C_r=\begin{pmatrix}
5-r&0&-1&-1\\
0&3&-1&-1\\
-1&-1&1&0\\
-1&-1&0&1
\end{pmatrix},
\qquad
A_r=5J-C_r=
\begin{pmatrix}
r&5&6&6\\
5&2&6&6\\
6&6&4&5\\
6&6&5&4
\end{pmatrix}.
\tag{24}
\]

Their internal sums are `10+r`, their unit scores are `78+r`, and every triangle cross sum is seventeen. They meet the retained ordered pair and joint pair inequalities; the latter introduce additional restrictions only at cross count at least seven. The two reviewed centered-star implications require a count-three row, which is absent. The earlier saturated count-four star premise requires three count-four rows, also absent. The more specific literal implications in the [two-four-four proof](row-two-four-four.md) require the high-high cross count six; here that count is five.

In lexicographic support order, their pair determinants are

\[
3(5-r),\quad4-r,\quad4-r,\quad2,\quad2,\quad1,
\]

and their triple determinants are

\[
7-2r,\quad7-2r,\quad3-r,\quad1.
\]

All are strictly positive. Thus every proper principal matrix is positive definite, and in particular copositive. Eliminating the last two diagonal-one coordinates gives the Schur complement

\[
\begin{pmatrix}3-r&-2\\-2&1\end{pmatrix},
\qquad \det C_r=-(1+r)<0.
\tag{25}
\]

Direct multiplication gives

\[
v_r=(9,\,15-3r,\,23-4r,\,23-4r)^{\mathsf T}>0,
\qquad C_rv_r=-(1+r)\mathbf1.
\tag{26}
\]

Because the determinant is `-(1+r)`, this identifies `v_r=adj(C_r)1`. The smaller positive vector `(1,2,3,3)` already gives quadratic value `-(1+r)`.

Equations (24)–(26) are formal arithmetic controls, not legal link certificates. They have not been passed to a model, native solver, or literal receiver, and no physical row placement is asserted realizable. They show that internal sum at most eleven, all cross counts at most six, proper-support copositivity, the positive pair and nonnegative triple minor filters, the stated literal star implications, and the retained unit-score restriction still leave an aggregate obstruction. A new literal realization or exclusion argument is needed before any conclusion about actual links in this family.

The original ordinary-density counterexample objective remains open. This hand result supplies no execution allocation or encoded cutoff.
