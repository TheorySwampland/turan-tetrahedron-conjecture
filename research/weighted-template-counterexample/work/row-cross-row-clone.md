# Clone images in two physical rows

## Result and remaining construction route

This hand investigation compares the top red image `v=(0,0)` with the three blue images `u_c=(1,c)` in the next physical row of the fixed RBRB seed. All old edges and positive homogeneous row masses are retained. It does not identify these images by a row permutation.

Two conclusions hold.

* For `c=0` and `c=1`, arbitrary deleted clone sublinks and every legal outgoing, mixed, and new-only interaction have density strictly below `5/9` at every positive pair of new masses. Their literal geometry satisfies the already accepted [distinct-clone scalar relaxation](row-distinct-clone-outgoing.md).
* For `c=2`, a premise of that relaxation is false. The actual intersection has two separate bipartite components, and the sharp universal excess-mass coefficient drops from `2S` to `2(S−z_0)`. The resulting weaker coefficient bounds admit an explicit rational cooperative positive point. That point is not a template: a further literal deletion constraint excludes it. The actual family for `c=2` remains open.

The constructive handoff is an exact completion rule. For any prescribed outgoing and mixed supports, it produces an actual legal template with the smallest possible weighted deletion cost among sublinks of the two containing clones. Thus the remaining route can be investigated through three actual subsets and the masses, without independently optimizing every old-pair deletion. The rule and its exact density expression are proved below; no improving instance is asserted.

Lacia read the complete [entry](../ENTRY.md), the accepted [top-clone geometry](row-two-label-outgoing.md), [distinct-clone proof](row-distinct-clone-outgoing.md), and literal `present()` source in [row-link-model.py](row-link-model.py). The [exact two-label criterion](row-two-label-low-score.md) supplies the retained numerator convention. Independent hand analysts checked the two-row graph tables, the outgoing induced-score argument, and the natural pullback controls. A separate [full independent review](row-cross-row-clone-review.md) records the final audit.

No mathematical program, source import, AST processing, enumeration program, compilation, native solver, proof checker, or historical replay was used. There is no mathematical execution allocation. Only this new note is written; older files and commits remain unchanged. The ordinary counterexample objective remains unresolved, with best actual verified density `5/9`.

## A literal graph for the lower blue image

Write `A=z_0`, `H=z_1+z_2+z_3`, and `S=A+H`. Every cell of row r has mass `z_r>0`. Use `X_0,X_1,X_2` for the three full columns, and `X_c^-` for that column restricted to rows 1,2,3. A superscript on a clone graph identifies its image rather than a graph power:

\[
G_{ij}=\mathbf1_{vij\text{ old}},\qquad
J^c_{ij}=\mathbf1_{u_cij\text{ old}}.
\]

All graphs include loops. The complete literal table for `J^0` is:

| Old pair location | Membership in `J^0` |
| --- | --- |
| Columns 0 and 1 | Both endpoint rows at least 1 |
| Columns 0 and 2 | The column-0 endpoint is `(0,0)` |
| Columns 1 and 2 | Always present |
| Within column 0 | Unordered row pairs `01,02,03,22,23` |
| Within column 1 | Unordered row pairs `00,01,02,03` |
| Within column 2 | Unordered row pairs `11,12,13,33` |

Repeated row pairs in this table are loops. For example, the column-1 relation is the complete star at `(0,1)`, including its loop. Within column zero, a top old cell and a lower cell give the red/blue first two positions of a one-column triple. Without a top cell, the first old row after the blue clone must be red row two. Within column two the upper repeated-column vertex must be blue. The final two-column deletion rule removes the putative column-1 pairs entirely below the clone. The cross-column entries follow from the same directional rule, its final deletion, and the all-column branch.

These checks explain the physical distinction from the top-red clone: the complete joins are cut at row zero. Simultaneous cyclic column rotation gives `J^1,J^2`; it preserves the physical row order and is a literal column symmetry, not a row symmetry.

## A reusable outgoing induced-score bound

For every actual old subset U and each `c=0,1,2`,

\[
j_c(U):=\sum_{i,k\in U}w_iw_kJ^c_{ik}
\ge(w(U)-S)_+^2.
\tag{1}
\]

Here an ordinary unordered pair has ordered coefficient two and a loop coefficient one. We prove this directly for `J^0` and then rotate columns.

Every within-row graph is a three-vertex path with one loop at a leaf. Selecting two cells has ordered score at least one times the squared row mass; selecting all three has score five, at least four times that squared mass. Selecting zero or one cells can be ignored in a lower bound.

In column order `0,1,2`, the complete physical cross-row matrices of `J^0` are

\[
M_{0s}=\begin{pmatrix}1&0&1\\0&1&1\\0&1&0\end{pmatrix}
\quad(s=1,2,3),
\]

\[
M_{12}=M_{13}=\begin{pmatrix}0&1&0\\1&0&1\\0&1&1\end{pmatrix},
\qquad
M_{23}=\begin{pmatrix}1&1&0\\1&0&1\\0&1&0\end{pmatrix}.
\]

Each matrix has five ones and row and column degrees `1,2,2`. It has only one row containing two zeros, so no two-by-two submatrix is all zero. Every two-by-three or three-by-two submatrix has at least three ones. Consequently selecting `k,l∈{2,3}` cells in its endpoint rows gives at least `(k−1)(l−1)` selected pairs.

Put `k_r=|U∩row r|` and `d=Σ_r(k_r−1)_+z_r`. Ignore rows with `k_r≤1`. The within-row and cross-row estimates give `j_0(U)≥d²`. Finally,

\[
w(U)-S=\sum_r(k_r-1)z_r\le d,
\]

proving (1). This small row-selection argument is independent of a finite search and can be reused for another clone graph once its internal and cross-row hypotheses have actually been checked.

For the top-red graph G the retained proof gives the same inequality. Hence arbitrary deleted sublinks `L_x⊆G`, `L_y⊆J^c` always satisfy

\[
\delta_x\ge(D_x-S)_+^2,\qquad
\delta_y\ge(D_y-S)_+^2,
\tag{2}
\]

where `δ_j=5S²−W_j`. This follows from the repeated-new-label clauses forcing deletion of each containing graph on its outgoing square, including loops.

## The two images that inherit the accepted obstruction

For `c=0`, the intersection `I_0=G∩J^0` is the complete join of `X_2` with `X_1∪{(0,0)}`, together with the column-1 star at `(0,1)`, including that loop. All other column-0 cells are isolated.

For U, let `d=w(U∩X_0^-)≤H`, `h=w(U∩(X_1∪{(0,0)}))≤S+A`, and `e=w(U∩X_2)≤S`. Its intersection score `κ_0(U)` is at least `2he`. With `M=S+A`, both h and e are at most M, so

\[
he\ge M(h+e-M)\ge M(w(U)-2S).
\]

The nonnegative-score case handles `w(U)≤2S`. Thus

\[
\kappa_0(U)\ge2(S+A)(w(U)-2S)_+
\ge2S(w(U)-2S)_+.
\tag{3}
\]

For `c=1`, the intersection contains every pair between columns zero and two: such a pair with image `(1,1)` uses all three columns, and G already contains all those pairs. Therefore the accepted bipartite estimate directly gives

\[
\kappa_1(U)\ge2S(w(U)-2S)_+.
\tag{4}
\]

On a mixed support C, each common pair must be deleted from at least one sublink. Equations (2)–(4), the support caps `D_x,D_y,T≤3S`, and the literal new-only disjointness conditions are exactly the necessary hypotheses of the accepted scalar theorem. That theorem therefore excludes every actual improvement for either specified image pair, at all positive old homogeneous and new masses. No new scalar calculation or native result is needed for this implication.

The natural full pullbacks already distinguish the physical image choices:

| Lower blue image | Natural outgoing support for y | Natural mixed support | `p=1_{xxy}`, `q=1_{xyy}` |
| --- | --- | --- | --- |
| `(1,0)` | `{(0,0)}∪X_1^-` | `X_0^-∪X_2` | `0,1` |
| `(1,1)` | `{(0,1)}∪X_2^-` | `{(0,1)}∪X_2` | `0,0` |
| `(1,2)` | `{(0,2)}∪X_0^-` | `X_0∪X_1` | `1,0` |

The x-outgoing support is always `X_2`. Each outgoing support has mass S. The displayed mixed masses are respectively `2S−A`, `S+A`, and `2S`. Each is actually attainable: mapping the new labels to their specified images pulls the old legal template back to a legal template on every four-label multiset.

For `c=0`, the maximum mixed mass without deletion is exactly `2S−A`. The intersection loop forbids `(0,1)` in an independent mixed support. After that cell is removed, its nonisolated part is complete bipartite between two sides of mass S; its isolated part has mass H. The displayed pullback attains `S+H=2S−A`. No assertion that the three natural mixed supports are interchangeable is made.

## The different intersection for image `(1,2)`

From now on use `J=J^2` and `I=G∩J`. The complete intersection table is

| Old pair location | Membership in I |
| --- | --- |
| Columns 0 and 2 | Both rows at least 1 |
| Columns 1 and 2 | The column-2 endpoint is `(0,2)` |
| Every other pair, including loops | Absent |

Thus I is the disjoint union of the complete bipartite graphs

\[
X_0^-\longleftrightarrow X_2^-\quad\text{with side masses }H,H,
\qquad
X_1\longleftrightarrow\{(0,2)\}\quad\text{with side masses }S,A,
\]

plus the isolated cell `(0,0)` of mass A. Its maximum independent support mass is `H+S+A=2S`, attained by the natural mixed support `X_0∪X_1`. Equation (1) shows that S is also the maximum free outgoing mass for either individual clone, and the natural outgoing supports attain it.

For the full old set V,

\[
\kappa(V)=2H^2+2AS=2S^2-2AH<2S^2.
\tag{5}
\]

Consequently the accepted `2S` excess-mass estimate is false for this pair. Unit row masses give the concrete discrepancy `κ(V)=26<32`.

The sharp universal replacement is

\[
\boxed{\kappa(U)\ge2H(w(U)-2S)_+.}
\tag{6}
\]

To verify it, let x,y be the selected masses in `X_0^-,X_2^-`, let b be the selected mass in `X_1`, and let `d,e∈{0,A}` select `(0,0),(0,2)`. Then

\[
\kappa(U)/2=xy+be,\qquad xy\ge H(x+y-H).
\]

If `e=0`, then `w(U)-2S≤x+y-H`, using `d≤A,b≤S`. If `e=A`, then `w(U)-2S≤x+y+b-2H`, and

\[
xy+Ab-H(x+y+b-2H)
\ge H^2+(A-H)b\ge\min(A^2,H^2)>0.
\]

The last bound uses `0≤b≤S=A+H`. This proves (6). It is sharp: `U=V\{(0,2)}` has mass `2S+H` and score `2H²`, so no larger uniform coefficient than `2H` can replace it.

This gives a concrete way to enlarge the natural mixed support: adding `X_2^-` to `X_0∪X_1` reaches mass `2S+H` and creates precisely the common rectangle `X_0^-×X_2^-`. Deleting that rectangle from one old-pair link repairs the mixed clauses. Any outgoing or new-only supports must still pass their separate conditions; the exact completion below enforces them jointly.

## A positive coefficient point that is not a template

The new individual and intersection estimates alone do not imply a coefficient obstruction. Normalize `S=1`, take `A=H=1/2`, and use

\[
D_x=D_y=\frac{13}{7},\quad T=3,\quad
\delta_x=\delta_y=\frac34,\quad p=q=0.
\tag{7}
\]

These values satisfy (2), since `(6/7)²≤3/4`, and satisfy both the weaker bound (6) and the exact full-set intersection cost `δ_x+δ_y=κ(V)=3/2`. Support masses of `13/7` are not inherently excluded by row homogeneity: for example row masses `(7,1,2,4)/14` allow that mass by selecting two top-row cells and all three row-three cells. This observation concerns masses only.

At equal new mass fractions, the exact scalar quantities are

\[
r=\frac34,\qquad H_{\mathrm{coef}}=\frac{144}{7},\qquad G_{\mathrm{coef}}=5.
\]

The positive total new mass `t=72/35` gives the formal margin

\[
F=t[-27r+H_{\mathrm{coef}}t-G_{\mathrm{coef}}t^2]
=\frac{16038}{8575}>0.
\tag{8}
\]

Both individual global one-label tests pass: their positive quadratic coefficient is `36/7`, whose square is less than `540·(3/4)`. Thus the failed relaxation genuinely permits a cooperative coefficient pattern, rather than merely a one-label improvement.

Nevertheless (7) cannot be actual. Since every old mass is positive, `T=3` forces `C=V`. Equality `δ_x+δ_y=κ(V)` then leaves no deletion outside the intersection I in either link, and exactly one deletion on each common pair. In particular the outgoing support `R_y` must be independent in the private graph `J\I`.

That private graph has all 0/1 pairs, the column-0 star at `(0,0)` including its loop, the upper-blue relation within column one, and the column-2 row pairs `01,02,03,22,23`. There are no other pairs. Put `B=z_1+z_3` and `R=z_2`, so `H=B+R`. An independent subset uses at most one of columns zero and one. Their respective maximum independent masses are H and `A+R`. Within column two the maximum is `max(A,B)`, and there are no private cross-pairs to the chosen first column. Thus its exact maximum independent mass is

\[
\max(H,A+R)+\max(A,B)
=R+2\max(A,B)=S+|A-B|.
\tag{9}
\]

When `A=H=1/2`, this is `1+R<3/2`, whereas (7) requires `D_y=13/7>3/2`. This contradiction excludes the formal point for every positive split of the lower row masses, including the explicit rational split above. The positive number in (8) is therefore not a density certificate.

The point and its failure are retained because they locate the missing information: simultaneous outgoing and mixed repairs have costs that the separate scalar estimates fail to capture.

## Exact legal completion from three supports

The following construction applies to any two fixed full clone containing old-pair links, in particular G and J above. It is an exact reduction of their deleted-sublink family, not a relaxation.

Choose actual old subsets `R_x,R_y,C`, positive new masses `α,β`, and `p,q∈{0,1}` with

\[
p+q\le1,\qquad
p=1\Rightarrow R_x\cap C=\varnothing,\qquad
q=1\Rightarrow R_y\cap C=\varnothing.
\tag{10}
\]

Retain all old edges, the specified outgoing and mixed edges, and the permitted new-only edge. Define the two old-pair sublinks as follows.

1. Delete every G-pair in `R_x×R_x` and every J-pair in `R_y×R_y`, including loops.
2. For each common pair in `C×C` that has not already been deleted from either link, delete it from the link with smaller new mass. Break ties arbitrarily.
3. Retain every other containing-link pair. Omit `xxx,yyy`.

The resulting template is legal. Its one-new-label clauses hold because the links remain sublinks of the legal containing links. Step 1 handles every two-equal-new-label multiset. Step 2 handles every two-distinct-new-label multiset, including repeated old labels. Conditions (10) handle `xxyi,xyyi,xxyy`; the other new-label shapes have an absent pure-new face. Thus no unresolved legality clause remains for this construction.

Write `g_x,g_y` for the ordered induced scores in the two containing graphs and κ for their intersection score. The weighted deficit of this completion is exactly

\[
\begin{aligned}
E:=\alpha\delta_x+\beta\delta_y
={}&\alpha g_x(R_x)+\beta g_y(R_y)\\
&+\min(\alpha,\beta)
\bigl[\kappa(C)-\kappa(C\cap R_x)-\kappa(C\cap R_y)
             +\kappa(C\cap R_x\cap R_y)\bigr].
\end{aligned}
\tag{11}
\]

The bracket counts common pairs in `C²` outside both outgoing squares. The first two terms are forced. Each remaining common pair needs one deletion and has no constraint coupling its deletion choice to another such pair, so choosing the cheaper link is optimal. This proves that (11) is the smallest possible weighted deficit for these prescribed supports and masses. It also proves that any arbitrary deleted-sublink choice can be replaced by this completion without decreasing density or changing its supports and new-only choices.

For clone containing links, their full scores are `5S²`. Substitution of (11) into the exact two-label polynomial gives the actual completion's margin:

\[
\begin{aligned}
F={}&-27E+27\alpha^2D_x+27\beta^2D_y+54\alpha\beta T
       -45S(\alpha+\beta)^2\\
&-5(\alpha+\beta)^3+27(p\alpha^2\beta+q\alpha\beta^2).
\end{aligned}
\tag{12}
\]

Equations (10)–(12) are a necessary-and-sufficient improvement test for the optimal completion at fixed actual supports and masses. If their value is positive, the displayed construction itself is legal and improving. Rational positive masses would give an exact finite weighted certificate after denominator clearing. No support choice with a positive actual value has been obtained in this hand investigation.

For the hard pair, the intersection formula `κ(U)=2xy+2be` makes (11) explicit in the selected column and top-cell incidences. The private-graph obstruction in (9) shows why outgoing supports should be chosen jointly with C rather than from independent mass bounds. The rectangle extension after (6), together with (11), is the most concrete remaining construction mechanism identified here. No native search or resource allocation is authorized by this representation.

## Scope of the handoff

The two easy column phases in the opposite physical row are closed by verified literal hypotheses and the retained scalar theorem. The third has a different intersection, a sharp weaker mixed cost, and an exact legal support-completion formulation. The failed coefficient point is explicitly excluded by a private-graph constraint and is not retained as a candidate certificate.

This does not prove that every cross-row clone pair is equivalent or nonimproving. In particular, the `(0,0),(1,2)` family has not been closed by the present arguments. Other physical image rows, changes outside clone sublinks, and additional new labels remain separate. The investigation used hand proofs, source reading, and metadata only, with no mathematical execution, discarded run, retry, or commit.
