# Outgoing support and incoming deficit

## Result

Retain every old edge of the ordered twelve-label RBRB seed and give each of the three cells in row i the same nonnegative mass `z_i`. Let L be any actual legal old-pair link of one new label x. Let R be any old-label set on whose entire square L is absent, including loops. These are exactly the compatibility conditions for adding outgoing edges `xxu` for `u∈R`, with `xxx` omitted.

Write

\[
S=\sum_i z_i,\qquad D=w(R),\qquad
\delta=5S^2-W_L(z),\qquad H=3D-5S.
\tag{1}
\]

Then the following sharp universal inequality holds:

\[
\boxed{\displaystyle
\delta\ge\frac5{16}(3D-5S)_+^2.}
\tag{2}
\]

Here `y_+=max(y,0)`. The constant `5/16` cannot be increased: take L empty and R equal to all twelve old labels. Then `D=3S`, `δ=5S²`, and equality holds in (2).

Consequently every such one-label extension with positive new mass is strictly below density `5/9`, even with arbitrary legal outgoing edges. The old homogeneous-row seed itself attains `5/9` when the new mass is zero. This extends the [accepted route closure](../output/row-route-closure-report.md) from omitted outgoing edges to all outgoing supports on the same fixed seed. It does not address unequal masses within a row, changes to old permissions, or multiple new labels.

Lacia read the complete [entry](../ENTRY.md), the current route-closure report, and the literal sources below. Independent hand analysts checked the removal argument and the final scalar comparison; a separately authored [full review](row-outgoing-support-deficit-review.md) checks the complete note. No mathematical program, enumeration, model import, compilation, solver, proof checker, or historical replay was used. The proof relies on the accepted universal link bound and therefore retains the historical premises assembled in that theorem, including its finite computational evidence. It is not a replacement audit of those premises.

## Exact legality and retained bound

The old labels are `(i,c)`, with physical rows `i=0,1,2,3`, colors red, blue, red, blue, and columns in `Z/3Z`. An incoming loop at u means `xuu`; an ordinary link pair uv means `xuv`. For one new label, every old-edge triple must have a missing incoming pair. This is the negative-clause characterization in the retained [literal row source](row-link-model.py).

Once that incoming legality holds, a four-label multiset with exactly two occurrences of x creates a tetrahedron precisely when its two old labels belong to R and their incoming pair is selected. This includes the multiset `xxuu` and its incoming loop. Multisets with at least three occurrences of x have the absent face `xxx`. Thus omission of `L∩R²` is necessary and sufficient for the claimed full outgoing compatibility.

Let `a_i` be the internal ordered count of L in row i: a loop counts one and an ordinary pair counts two. Let `b_ij` be its crossing count between distinct rows. Put `A_ii=a_i`, `A_ij=b_ij`, and `C=5J-A`. Then

\[
W_L(z)=z^{\mathsf T}Az,\qquad
\delta=z^{\mathsf T}Cz.
\tag{3}
\]

The accepted full route theorem gives

\[
z^{\mathsf T}Cz\ge0\qquad\text{for every }z\ge0
\tag{4}
\]

for every actual legal L. This universal copositivity is the only retained global matrix theorem used here. In particular, the proof does not impose strict pair determinants, proper-principal positive semidefiniteness, crossing-sum cutoffs, or seven-endpoint restrictions that were only valid under a former incoming-only improvement hypothesis.

All weight changes below leave the Boolean L and R fixed. Setting a row mass to zero preserves actual legality and homogeneous masses within each row, so (4) remains applicable throughout.

## Literal support bound

Put `r_i=|R∩row i|`, so `r_i∈{0,1,2,3}` and `D=∑r_i z_i`. Independence on R gives the immediate crossing capacity

\[
b_{ij}\le9-r_ir_j\qquad(i\ne j).
\tag{5}
\]

The exact internal restrictions needed here are

\[
r_i=3\Longrightarrow a_i=0,\qquad
r_i=2\Longrightarrow a_i\le4.
\tag{6}
\]

For `r_i=2`, let u be the unique cell outside R in that row. The only possible incoming loop is uu, and the only possible ordinary pairs are the two pairs joining u to the two cells of R. A selected loop is incompatible with one of those ordinary pairs: it is the predecessor pair in a red row and the successor pair in a blue row. This is the exact local exclusion from the [internal completion theorem](row-lower-crossing-mechanism.md). Thus selecting both ordinary pairs permits no loop and gives count four; selecting the loop permits at most one ordinary pair and gives count at most three.

In particular, a count-four row with `r_i=2` has exactly the two ordinary pairs through u and no loop. A count-three row with `r_i=2` has one ordinary pair and the loop at u. We need the following separate crossing refinements for these two cases.

### Two ordinary pairs through one cell

Suppose row i has `r_i=2` and `a_i=4`. For every cell v in another row, v cannot be adjacent in L to all three cells of row i.

To prove this, let j be the column of the shared center u of the two selected ordinary pairs. If v has a column different from j, the selected ordinary pair avoiding that column, together with v, uses all three columns. It is therefore an old edge. Its two pairs incident to v cannot both be selected.

If v has column j, choose the ordinary pair whose other endpoint is the predecessor column when the highest repeated-column vertex is red, and the successor column when it is blue. The first color deletion in the literal predicate then does not apply. If row i is physically above v, the highest vertices in both occupied columns belong to row i and have the same color, so the final blue-left/red-right deletion does not apply either. If row i is below v, the bottom two positions are its distinct ordinary-pair columns, which also prevents the final deletion. This checks both physical orders and both colors directly, without a row permutation.

Thus each cell of another row outside R has at most two neighbors in row i. Each cell inside R has at most one neighbor there by independence. Counting the columns in row j gives

\[
r_i=2,\ a_i=4
\quad\Longrightarrow\quad
b_{ij}\le2(3-r_j)+r_j=6-r_j.
\tag{7}
\]

### A loop outside the outgoing support

Suppose row i has `r_i=2` and `a_i=3`. Its selected loop is at u outside R. For every other row, that loop forces one crossing pair incident to u to be absent, by an old repeated-label edge. That missing pair lies outside the already omitted `R_i×R_j` rectangle.

The [literal loop tradeoff](row-lower-crossing-mechanism.md) checks this forced pair for every physical order and color. More explicitly, an upper red loop forces its predecessor column, an upper blue loop its successor, a lower loop beneath the same color forces the transposed same-color offset, and a lower loop beneath the opposite color forces the same-column pair. Each is an actual old repeated-label edge, including the final deletion test. Consequently

\[
r_i=2,\ a_i=3
\quad\Longrightarrow\quad
b_{ij}\le9-2r_j-1=8-2r_j.
\tag{8}
\]

The argument uses only this one selected loop. It does not assume that every potential internal bit is available, or that arbitrary upper bounds on crossing counts have legal simultaneous realizations.

## Three gradient bounds

Fix L,R and write `g_i=(Cz)_i`. The three literal cases above imply

\[
\begin{array}{c|c}
\text{Row type}&\text{Bound on }g_i\\\hline
r_i=3&H+S\\[2pt]
r_i=2,\ a_i=4&(H+2S)/3\\[2pt]
r_i=2,\ a_i=3&(2H+S)/3+z_i
\end{array}
\tag{9}
\]

For the first row, (5) gives `C_ij≥3r_j−4` off the diagonal; its diagonal is exactly five, which equals `3r_i−4`. Summation gives `g_i≥3D−4S=H+S`.

For the second row, (7) gives `C_ij≥r_j−1`, and its diagonal is one, also equal to `r_i−1`. Hence `g_i≥D−S=(H+2S)/3`.

For the last row, (8) gives `C_ij≥2r_j−3` off the diagonal. Its actual diagonal is two, one greater than `2r_i−3`. Therefore `g_i≥2D−3S+z_i=(2H+S)/3+z_i`. The diagonal correction in this last expression is retained explicitly.

## Removal of a hypothetical violation

For `H≤0`, inequality (2) follows immediately from (4). Suppose instead that (2) fails at some nonnegative row vector, and define

\[
\Phi(z)=z^{\mathsf T}Cz-\frac5{16}H(z)^2<0,
\qquad H(z)>0.
\tag{10}
\]

Since `H=∑(3r_i−5)z_i`, its exact coordinate derivative is

\[
\frac{\partial\Phi}{\partial z_i}
=2\left[g_i-\frac5{16}(3r_i-5)H\right].
\tag{11}
\]

First decrease the masses of rows with `r_i=3`, one at a time. Always `D≤3S`, so `H≤4S`. The first bound in (9) gives

\[
\frac{\partial\Phi}{\partial z_i}
\ge2\left(S-\frac H4\right)\ge0.
\tag{12}
\]

As that coordinate decreases while H stays positive, Φ does not increase and remains strictly negative. H cannot reach zero before or exactly when the row is removed: continuity would then give `Φ=δ≥0` by (4), a contradiction. Thus every such row can be assigned zero mass while preserving `H>0` and `Φ<0`.

There are now no active rows with `r_i=3`, so `D≤2S` and `H≤S`. For an active row with `r_i=2`, `a_i=4`, equations (9) and (11) give

\[
\frac{\partial\Phi}{\partial z_i}
\ge\frac{11}{8}H>0.
\tag{13}
\]

For `r_i=2`, `a_i=3`, they give

\[
\frac{\partial\Phi}{\partial z_i}
\ge\frac{11}{8}H+2z_i>0.
\tag{14}
\]

Decrease each of these coordinates to zero in turn. The same continuity and copositivity argument prevents reaching `H=0`. Each step preserves an alleged violation. These are finitely many coordinate changes, rather than an assumption that a ratio minimizer exists in an open domain.

We have reduced a hypothetical violation to one in which every positive-mass row has `r_i≤2`, and every positive-mass row with `r_i=2` has `a_i≤2`. No Boolean link or support has been altered.

## Remaining scalar comparison

Call the rows with `r_i=2` the high-support group. Let U be their total mass, and let A,B be the total masses of rows with `r_i=0,1`, respectively. Then

\[
K=5A+2B,\qquad H=U-K>0.
\tag{15}
\]

The name K in this section is only this scalar; the full template numerator will be written `K_ext` below. In particular `U>K≥0`.

First suppose that at least one low-support row has positive mass. At most three of the four rows then lie in the active high-support group. Their diagonal deficits are at least three because `a_i≤2`, and their mutual C-coefficients are nonnegative by (5). Their principal deficit P therefore satisfies

\[
P\ge3\sum_{i\text{ high}}z_i^2\ge U^2.
\tag{16}
\]

Let Q be the cross term with one coordinate in each group, counted once, and let T be the low-support principal deficit. Equation (4) gives `T≥0`. The raw crossing capacities in (5) give C-coefficient at least minus four between outgoing counts two and zero, and at least minus two between counts two and one. Thus

\[
Q\ge-U(4A+2B)\ge-UK.
\tag{17}
\]

Scaling all high-support masses together by any `s≥0` preserves admissible row masses. Universal copositivity gives

\[
Ps^2+2Qs+T\ge0\qquad(s\ge0).
\tag{18}
\]

If `Q≥0`, the original deficit is `δ=P+2Q+T≥P≥U²≥H²`. If `Q<0`, evaluating the minimum of (18) at `s=−Q/P>0` gives `T≥Q²/P`. Hence

\[
\delta\ge\left(\sqrt P+\frac Q{\sqrt P}\right)^2
\ge\left(\sqrt P-\frac{UK}{\sqrt P}\right)^2
\ge(U-K)^2=H^2.
\tag{19}
\]

The two expressions compared before squaring are positive: `P≥U²>UK`. For the last inequality, put `v=√P≥U` and use the exact identity

\[
v-\frac{UK}{v}-(U-K)
=(v-U)\left(1+\frac Kv\right)\ge0.
\tag{20}
\]

This supplies every sign required in (19); it is not a general assertion that squaring preserves an arbitrary lower bound.

If no low-support row has positive mass, there are at most four active high-support rows. The direct version of (16) is

\[
\delta\ge3\sum_i z_i^2\ge\frac34U^2
=\frac34H^2.
\tag{21}
\]

Both (19) and (21) contradict `Φ<0`. Thus the hypothetical violation in (10) cannot exist. This proves (2) for every nonnegative homogeneous row-mass vector, including all zero-mass boundary cases.

## Sharpness and density consequence

For L empty and R all old labels, every outgoing edge `xxu` is compatible because each required incoming pair is absent. All old edges remain unchanged and `xxx` is absent. This is an actual legal family, not a formal coefficient control. At every `S>0`, it has `D=3S`, `δ=5S²`, and `H=4S`, proving equality in (2) and sharpness of its constant.

For arbitrary actual L,R and new mass `t>0`, the exact numerator identity in the route-closure report is

\[
9K_{\mathrm{ext}}-5Q_{\mathrm{ext}}^3
=t[-27\delta+9Ht-5t^2].
\tag{22}
\]

If `H≤0`, universal nonnegativity of δ gives a value at most `−5t³<0`. If `H>0`, the newly proved inequality yields

\[
9K_{\mathrm{ext}}-5Q_{\mathrm{ext}}^3
\le-t\left[
5\left(t-\frac9{10}H\right)^2
+\frac{351}{80}H^2
\right]<0.
\tag{23}
\]

Thus arbitrary outgoing support cannot improve the fixed one-label homogeneous-row extension. The argument needs no equality classification for the original incoming-link theorem and no assumption that L lies inside a clone link. It uses repeated-label legality precisely in the local internal and loop bounds, and actual old triples in the two-pair neighborhood bound.

The strict ordinary-density counterexample objective remains open outside this closed route. No finite search or new execution is proposed by this note.
