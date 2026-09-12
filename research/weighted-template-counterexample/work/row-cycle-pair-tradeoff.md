# Ordinary-pair capacity on a row triangle

## Result

An all-six crossing triangle imposes a joint restriction on ordinary internal-pair availability that does not follow from its three isolated row-pair bounds. For each row i of the triangle, let `p_i` count the ordinary internal bits that remain individually available after its exact incident crossings are fixed. Then

\[
p_i\le2,\qquad p_i=2\Longrightarrow p_j=p_k=0.
\tag{1}
\]

Equivalently, the integral availability vector is coordinatewise bounded by a permutation of `(2,0,0)` or by `(1,1,1)`. This statement covers every physical row triangle of the fixed RBRB seed. Availability may be defined using only that triangle's exact crossings; including the fourth row's constraints can only reduce it.

For selected ordinary-pair counts `m_i` and arbitrary nonnegative weights `w_i`, this gives

\[
\sum_{i\in T}m_iw_i
\le\max\left(2\max_{i\in T}w_i,\ \sum_{i\in T}w_i\right).
\tag{2}
\]

Taking `w_i=z_i²` bounds the doubled ordinary internal contribution at the actual homogeneous row masses. Equation (2) is the exact support value of the capacity relaxation in (1), with an explicit weighted covering certificate below; it is not a claim that every maximizing capacity vector has a literal realization.

A second quantitative consequence concerns the whole internal count. Every actual all-six triangle has, after sorting its diagonal counts, a vector bounded coordinatewise by `(4,2,1)` or `(3,3,2)`. Consequently, for its actual deficit matrix `C_T=5J−A_T` and nonnegative masses,

\[
z_T^{\mathsf T}C_Tz_T\ge\frac{\left(\sum_{i\in T}z_i\right)^2}{19}.
\tag{3}
\]

In particular, its internal sum is at most eight and its uniform ordered score is at most 44. No actual all-six triangle has a singular deficit matrix. The proof uses the accepted literal `043`, `224`, and `333` face exclusions; it does not discard formal singular faces without those premises.

These are unconditional structural availability and weighted face theorems. Their statements do not depend on a classification of improving four-row matrices or supply a new list of exact targets. A full four-row exclusion, if established separately, is an assembly of additional results. Legal two-row examples below explain why the triangle capacity-two bound cannot be transferred to an isolated crossing-six edge or to a crossing-five chord.

Lacia read the complete [entry](../ENTRY.md), the [current structural report](../output/row-structural-extension-report.md), the [local optimizer](row-lower-crossing-mechanism.md), the full [224-face proof](row-two-two-four-face.md), and the retained literal face proofs used below. The complete argument receives a separate [independent hand review](row-cycle-pair-tradeoff-review.md). No mathematical program, import, enumeration execution, compilation, native call, candidate reception, or historical replay was performed. No older file or implementation is changed.

## Literal availability and cover equality

The predicate is `present()` in the frozen [row-link model](row-link-model.py), SHA-256 `2dd57647be2d0d5909e3b57ceb612ecda25eea78606e3fd2042702eef1762a17`. Physical row zero is highest, and the four row colors are RBRB. Cyclic columns lie in `Z/3Z`. Write `e_i={i,i+1}` for an ordinary internal pair. A selected loop contributes one to the diagonal count, and a selected ordinary pair contributes two.

Every actual old triple must have a missing link pair. Repeated occurrences denote the same Boolean bit; an old triple `(u,u,v)` therefore gives a loop/crossing constraint. The retained old seed is fixed, and all `xxi` and `xxx` edges are omitted. These are the same route and literal semantics as in the [factorization theorem](row-internal-factorization.md).

Fix the exact crossing indicators on a physical triangle T, and require every old triple with one label in each row to have a missing crossing. An internal bit is available when no actual two-row old-edge clause forbids it after substituting those crossings. Within a row, the only further restrictions are the three disjoint loop/ordinary conflicts and the prohibition on selecting all three ordinary pairs. Thus up to two available ordinary bits can be selected together with no loops; choices in different rows coexist by factorization. The same conclusion holds if availability has also been restricted by the fourth row.

For reference, normalize the upper endpoint U of a row pair to red by reflecting columns and exchanging colors if necessary. Its lower endpoint V may have either color. In U-to-V coordinates the necessary ordinary-pair zero rules are

\[
\begin{array}{c|c}
\text{selected or available pair}&\text{required crossing zeros}\\\hline
U:e_i&\text{one in each column }i+1,i-1,\text{ within rows }i,i+1\\
V:e_i&\text{one in each row }i+1,i-1,\text{ within columns }i,i+1.
\end{array}
\tag{4}
\]

One requirement comes from an all-column triple and the other from a permitted repeated-column triple. In the latter, both column-highest colors agree when the internal pair is above the singleton, or the bottom two columns differ when it is below. The predicate's final deletion does not remove these triples. Reflection with color exchange supplies the upper-blue rule without permuting physical row order. The full repeated-label and final-deletion checks for this table are included in the accepted [224 proof](row-two-two-four-face.md).

The usual physical supports `012`, `013`, and `123`, after the same permitted reflection when needed, have ordered colors RBR or RBB. Their nine old covering triples have column sum zero. They consist of six all-column triples and three same-column triples whose highest two row colors differ. The exceptional support `023` has ordered colors RRB and the [predecessor cover](row-triple-cover.md), whose column sum is two. Each of these covers partitions the 27 cross pairs. If all three crossings are six, the triangle has nine missing pairs; every cover triple therefore contains exactly one missing pair.

## Three available ordinary bits cannot meet the triangle

Suppose every ordinary pair of a row E is available against a neighbor with crossing count six. Orient its three zero cells E-first. If the physically upper endpoint is red, (4) forces

\[
Z_+=\{01,12,20\}.
\tag{5}
\]

For an upper E, each column has two required row sets, whose intersection is its predecessor row. Three zeros must therefore be exactly those intersections. For a lower E, each upper row has two required column sets, whose intersection is its predecessor column; transposing into E-first orientation gives the same set (5). When the physically upper endpoint is blue, reflection gives

\[
Z_-=\{02,10,21\}.
\tag{6}
\]

This deduction concerns individual availability of all three pairs, not an illegal simultaneous selection of all three.

On exceptional RRB, both E-incident blocks have E-first set `Z_+`, for every position of E. The predecessor-cover triple whose center column is i and whose two leaf columns are `i+1` then contains two missing E-incident pairs. Its column sum is two, and it is one of the exact old covering triples. This contradicts cover equality.

On a usual normalized support, a middle or bottom E has one block `Z_+` and one `Z_-`, because the upper physical endpoint colors in those two blocks differ. The triple with center column i and leaf columns `i+1,i−1` has all three columns and contains two missing pairs. This again contradicts cover equality.

It remains that E is the highest red row of a usual support. Both blocks have `Z_+`. Each all-column cover triple has exactly one missing E-incident pair, so its leaf pair must be selected. These six triples force all six off-diagonal leaf pairs to be selected. In particular, if the leaves are X,Y in their actual order, `X_0Y_1` is selected. The old triple

\[
E_1X_0Y_1
\tag{7}
\]

also has both E-incident pairs selected under `Z_+`. Its highest repeated-column position is red E at column one, its singleton is the predecessor column zero, and its bottom two positions have different columns. Thus neither the initial nor the final deletion removes it. It violates literal legality.

These cases cover every center position on RBR, RBB, and RRB; reflection gives physical BRB support `123`. They prove `p_i≤2` in (1) using only the triangle's crossings.

## Two ordinary pairs exclude an ordinary neighbor

The Type E witness tables of the accepted [224-face proof](row-two-two-four-face.md) prove the following stronger statement:

\[
\begin{gathered}
m_E=2,\qquad m_O\ge1,\qquad
b_{EO}=b_{EX}=6\\
\Longrightarrow\quad b_{OX}\le5,
\end{gathered}
\tag{8}
\]

with **no internal-count restriction on X**. Additional internal bits may be deleted first, so the proof needs exactly two chosen ordinary pairs in E, one chosen ordinary pair in O, and no selected internal bit in X. This strengthened scope is justified by the complete masks and witnesses, not by replacing the stated count-two premise of the old theorem without checking it.

Normalize E red with pairs `e_0,e_1`, and orient all incident zero masks E-first. The complete necessary catalogue from E's two ordinary pairs is

\[
\begin{array}{llll}
A=\{12,01,10\},&B=\{12,01,20\},&K=\{12,11,10\},&T=\{12,11,20\},\\
\overline A=\{10,12,21\},&\overline B=\{10,02,21\},&&V=\{10,02,11\}.
\end{array}
\tag{9}
\]

A red leaf in either position or a blue leaf below E has A/B/K/T. A blue leaf above E has `overline A/overline B/K/V`. An ordinary leaf O must use T with `e_0` in the former case, or V with `e_1` in the latter. The other leaf X retains its entire four-mask set. In particular, its common selected E-incident cells are `00,02,21,22` in the former case and `00,01,20,22` in the latter.

Here is the complete witness table. Tuples list columns in the explicitly named coordinate order, and the predicate always uses the actual physical order. Every tuple has both E-incident pairs selected and forces its corresponding leaf pair missing.

| Position and colors | Named tuple order | Four old tuples | Four forced leaf zeros |
| --- | --- | --- | --- |
| E highest, either actual leaf order | `(E,O,X)` | `012,221,020,002` | O-to-X: `12,21,20,02` |
| `U_B,E_R,D` | `(U,E,D)` | `000,222,021,102` | U-to-D: `00,22,01,12` |
| `U_R,E_R,D_B`, ordinary leaf U | `(U,E,D)` | `102,221,200,002` | U-to-D: `12,21,20,02` |
| `U_R,E_R,D_B`, ordinary leaf D | `(U,E,D)` | `002,200,201,122` | U-to-D: `02,20,21,12` |
| E lowest, O red and X blue | `(O,X,E)` | `000,222,102,210` | O-to-X: `00,22,10,21` |
| E lowest, O blue and X red | `(O,X,E)` | `222,000,120,012` | O-to-X: `22,00,12,01` |
| E lowest, both leaves blue | `(O,X,E)` | `010,100,202,022` | O-to-X: `01,10,20,02` |

The first row's repeated-column triples have E as the red highest position in that column, a predecessor singleton, and different bottom columns. In the second row, the two same-column triples have differently colored highest two positions, while the other two have all columns. The middle red-upper rows use all-column triples or red predecessor triples; when bottom columns coincide in `200` or `122`, both occupied-column highest positions are red, preventing the final deletion. For E lowest with differently colored leaves, the first two tuples have one column and different highest colors, and the remaining two have all columns. With both leaves blue, the repeated-column highest position and singleton are both blue, and the singleton is the permitted successor. Two red leaves below this normalization would make the physical triple monochromatic and are not an RBRB support.

Thus every table row supplies four distinct leaf-block zeros. No tuple uses an internal bit of X, and its full four-mask set is retained throughout. This proves (8) in every physical order, including both middle-center cases and both leaf orders below the notation.

Now suppose `p_E=2` on an all-six triangle and a neighbor O has any available ordinary pair. Choose the two available E pairs, one available O pair, and no loops or other internal pairs. The exact crossing assignment passes its three-row clauses, and the within-row choices are valid, so factorization makes this an actual legal three-row link. Equation (8) contradicts the third crossing being six. Therefore both neighbor availability counts are zero, completing (1).

## Weighted covering certificate

For selected ordinary counts, (1) implies

\[
m_i+m_j\le2\qquad(i,j\in T,\ i\ne j).
\tag{10}
\]

This capacity requires the third all-six row. It is stronger than the isolated crossing-six pair bound `m_i+m_j≤3`.

If nonnegative numbers `\lambda_{ij}` satisfy

\[
\sum_{j\in T\setminus\{i\}}\lambda_{ij}\ge w_i,
\]

then multiplying (10) by these numbers and summing gives

\[
\sum_{i\in T}m_iw_i\le2\sum_{\{i,j\}\subset T}\lambda_{ij}.
\tag{11}
\]

The best such upper bound is exactly the right side of (2), as can be checked without an optimization theorem. Sort `w_1≥w_2≥w_3≥0`. If `w_1≥w_2+w_3`, choose

\[
\lambda_{12}=w_2,\qquad
\lambda_{13}=w_1-w_2,\qquad
\lambda_{23}=0,
\]

with cost `2w_1`. Otherwise choose

\[
\lambda_{ij}=\frac{w_i+w_j-w_k}{2},
\]

where k is the third index, with cost `w_1+w_2+w_3`. All entries are nonnegative and cover the prescribed vertex weights. Conversely any feasible cover has cost at least `2w_max` from the largest vertex constraint, and at least `∑w_i` after summing all three constraints. This proves the exact dual value. The abstract vectors `(2,0,0)` and `(1,1,1)` give the matching support values, without asserting either is attained by every actual skeleton.

If several all-six triangles occur in a crossing skeleton, their capacity inequalities may be used together. Let `\mathcal E_T` be the pairs lying in at least one such triangle. For arbitrary nonnegative edge multipliers, the general certificate

\[
\sum_i m_iw_i
\le 2\sum_{e\in\mathcal E_T}\lambda_e
+2\sum_i\left(w_i-\sum_{e\ni i}\lambda_e\right)_+
\tag{12}
\]

follows from (10) and the within-row bound `m_i≤2`. The residual term covers weights not supplied by triangle-supported edges. This statement does not apply capacity two to edges outside `\mathcal E_T`, and a chordless four-cycle has no such edges merely by being a cycle. With `w_i=z_i²`, equations (11) and (12) provide explicit upper certificates for the ordinary-pair term in the [universal deletion inequality](row-lower-crossing-mechanism.md).

## Uniform positive deficit on an all-six face

The weighted capacity does not by itself bound the loops that can coexist with a chosen ordinary pair. The following directly retained accepted literal face exclusions give a separate sharp aggregate envelope for the complete internal diagonal. Their full primary proofs were read; no historical mathematical verification was replayed.

| Direct premise | SHA-256 |
| --- | --- |
| [043 primary](row-boundary-face.md) | `f44f9e9d050ec85ee1c4b72350e11c4c17c3a4bcbd3151c085739cc80b14fe9c` |
| [043 review](row-boundary-face-review.md) | `0dee71a9848e4e6f3b7ec4bd9053164d49ae3f4bc4767e0d6e93248b653ca062` |
| [224 primary](row-two-two-four-face.md) | `1d76487e0fdb9dcb97c09cd20a3197e3b5da8d7452ea8e2736f88f8da3823482` |
| [224 review](row-two-two-four-face-review.md) | `a383e2965a5ecaf82da4545920dc7838954b373761ccecd26f4fc6d463b44009` |
| [333 primary](row-333-face-extension.md) | `51a6e34656a74ee79508d986e223efb33d1146a013f5de1adacc0361fb411151` |
| [333 review](row-333-face-extension-review.md) | `a949967fbe1b8006d39b22cd18019784be669c14c1430a2b7e9e4cd76886636b` |

First `a_i≤4` on each row follows unconditionally from the [ordered pair bound](row-mass-mechanism.md) `a_i+b_{ij}≤10` and `b_{ij}=6`. If two rows have count four, each is P, one ordinary pair and two loops, or E, two ordinary pairs and no loops. PP would require four distinct loop zeros in their crossing-six block. If at least one is E, choose it as the center in (8); the other row contains an ordinary pair, so (8) contradicts the third crossing being six. Hence there is at most one count-four row.

If a count-four row occurs, no other row can have count three: deleting all internal choices of the third row would give the prohibited [043 all-six face](row-boundary-face.md). Thus its two other counts are at most two. They cannot both equal two by the [224-face theorem](row-two-two-four-face.md). After sorting, the diagonal vector is bounded coordinatewise by `(4,2,1)`.

If no count-four row occurs, every count is at most three. The [333-face theorem](row-333-face-extension.md) excludes the only way all three reach three, so the sorted vector is bounded by `(3,3,2)`. All deletion steps retain the exact crossing indicators and actual physical row order.

For an all-six triangle,

\[
C_T=\operatorname{diag}(\beta_i)-J,
\qquad \beta_i=6-a_i>0.
\]

The two established envelopes give

\[
R=\sum_{i\in T}\frac1{\beta_i}
\le\max\left(\frac12+\frac14+\frac15,
\frac13+\frac13+\frac14\right)
=\frac{19}{20}.
\tag{13}
\]

Weighted Cauchy now yields

\[
\sum_i\beta_i z_i^2\ge\frac{(\sum_i z_i)^2}{R},
\qquad
z_T^{\mathsf T}C_Tz_T\ge\left(\frac1R-1\right)(\sum_i z_i)^2
\ge\frac{(\sum_i z_i)^2}{19},
\]

proving (3). In fact `R<1` makes the matrix positive definite on arbitrary real vectors, by the same weighted Cauchy inequality. The constant is sharp for the displayed aggregate envelope: the formal vector of counts `(4,2,1)` has `R=19/20`. Literal realization of that envelope, and optimality over actual links, are not asserted.

As an independent way to locate the gap, the integer reciprocal equality cases with `\beta_i∈{2,3,4,5,6}` are exactly `(2,3,6)`, `(2,4,4)`, and `(3,3,3)`. They correspond to the accepted literal `043`, `224`, and `333` exclusions. Proper-principal copositivity alone would retain these equalities. The argument above instead uses literal exclusions and does not silently strengthen a semidefinite premise.

The envelopes also give `∑a_i≤8`; since the six ordered crossing contributions sum to 36, the actual uniform score on T is at most 44. Both upper envelopes are safely below the former uniform threshold 45.

## Why the relation needs a triangle

The isolated crossing-six pair capacity three is attainable. Normalize an upper red row U with pair `e_0` and loops `0,2`, and take a lower row V with pairs `e_0,e_1` and no loops. Set the missing U-to-V cells to

\[
\{02,11,21\}.
\tag{14}
\]

For either color of V, the upper loop zeros are `02,21`; the remaining upper ordinary requirement is met by `11`. The lower ordinary requirements use `11,21` for `e_0` and `21,02` for `e_1`. Thus this two-row link has crossing six and three ordinary pairs in total. The stronger E implication says that adding a third row with both other crossings six is impossible for this actual internal choice; it does not make the two-row link itself illegal.

A crossing-five block permits both endpoints to retain two ordinary pairs and one loop. Take U red, select `e_0,e_1` and loop zero in U, select `e_0,e_1` in V, and select loop zero in V if red or loop two if blue. Use the four missing cells

\[
\{02,11,20,22\}.
\tag{15}
\]

The upper ordinary obligations are met by `11,02` for `e_0` and `22,20` for `e_1`; the lower obligations are met by `11,20` and `22,02`, respectively. The upper loop uses `02`, and the lower loop uses `20` when red or `22` when blue. The selected within-row loop is compatible with both ordinary pairs in each color, and the third ordinary pair is absent. These conditions exhaust the two-row ordinary and loop clauses: each ordinary pair has one absent third-column choice under the initial deletion, while the other two choices are precisely (4); each loop has exactly the one permitted crossing requirement just listed, including the final deletion when the lower color is blue.

This is an actual legal two-row link with `a_U=a_V=b_{UV}=5`, not an improving example. It can be embedded as a legal four-row link by setting every other link pair absent. On the two active row masses x,y its ordered score is exactly `5(x+y)²`; at positive masses on the other old rows it remains below `5S²`. The example shows that ordinary gains can already restore a full pairwise equality score at crossing five. Neither the capacity-two bound nor a positive ordinary-gain penalty per isolated crossing-five block follows from two-row legality.

## Use and scope

The new restrictions apply before a chosen all-six triangle is extended to the fourth row. In a crossing skeleton containing such a triangle, the available ordinary pairs satisfy (1), the actual internal diagonal obeys the two envelopes above, and the face has the positive weighted gap (3). These facts can be used independently of an improving-matrix classification and combined with a separate proof about the fourth row's interaction.

A chordless four-cycle has no all-six triangle on which to invoke (1). Its cycle edges retain the isolated pair bounds. Example (14) concerns a single crossing-six edge, and example (15) concerns a single crossing-five block; neither is a realization of an entire chordless cycle. They show why a proof for a cycle needs simultaneous crossing-block geometry and cannot reuse the triangle capacity without its premise. No arbitrary crossing skeleton was enumerated and no new finite-target experiment is proposed here.

All statements retain the fixed old RBRB edges, homogeneous cell masses within each row, one added old-pair link, and omitted `xxi` and `xxx`. No actual improving link or template above `5/9` has been constructed. The full ordinary strict-density counterexample objective remains open.
