# Two-two-four row face

## Result

For an actual legal old-pair link on the fixed RBRB equality seed, let H be a row of internal count four and X,Y rows of internal count two. Then

\[
a_H=4,\quad a_X=a_Y=2,\quad b_{HX}=b_{HY}=6
\quad\Longrightarrow\quad b_{XY}\le5.
\tag{1}
\]

Thus no actual three-row restriction has diagonal-count multiset `224` and all three crossing counts six. This covers every physical three-row support and every position of the count-four row. It is distinct from the `043` face exclusion and does not rely on that result or on an exclusion of four simultaneously saturated triangles.

The formal deficit matrix at the excluded profile is

\[
C_*=
\begin{pmatrix}3&-1&-1\\-1&3&-1\\-1&-1&1\end{pmatrix},
\qquad
(x,y,z)C_*(x,y,z)^{\mathsf T}
=(z-x-y)^2+2(x-y)^2.
\tag{2}
\]

It is positive semidefinite with null ray `(1,1,2)`. The conclusion is literal nonrealizability of this formal equality face, not a new negative mass direction.

Lacia read the complete [entry](../ENTRY.md), the literal [old-edge source](row-link-model.py), the [one-two-three-four proof](row-one-two-three-four.md), and the [three-three-four proof](row-three-three-four.md). The completed case argument was supplied by independent hand analysts and is written here with its full phase catalogues and witnesses. A fresh [full-note review](row-two-two-four-face-review.md) checks the final bytes. No mathematical program, import, finite enumeration, formula generation, native solver, proof checker, or historical replay was executed. No implementation or earlier note is changed.

## Literal rule and elementary pair condition

A label is a row and cyclic column; write `R_c` for column c of a named row R and `e_i={i,i+1}` for an ordinary internal pair. A selected loop contributes one to the internal count; a selected ordinary pair contributes two. A zero cell `ij` in an oriented cross block means that the pair from column i of its first named row to column j of its second is missing.

The predicate is the exact `present()` of the frozen model, SHA-256 `2dd57647be2d0d5909e3b57ceb612ecda25eea78606e3fd2042702eef1762a17`. Sort positions by physical row and column, retaining repeated labels. Three occupied columns always give an old edge. One occupied column gives an old edge exactly when the highest two positions have different colors. With repeated column c and singleton d, the red highest repeated-column position permits `d=c−1`, while a blue one permits `d=c+1`. Finally delete a surviving two-column triple if its highest left-column position is blue, highest right-column position is red, and bottom two positions have the same column; the two occupied columns are oriented as left l and right `l+1`.

For every actual old edge `(i,j,k)`, link legality requires

\[
L_{ij}L_{ik}L_{jk}=0.
\tag{3}
\]

Repeated pair occurrences refer to one Boolean variable. For example, an old edge `(i,i,j)` gives `L_ii L_ij=0`. The proof below uses this full rule, including loop-forced zero cells. The route retains the old seed and adds one label, omitting every repeated-new-label edge `xxi`; four-label multisets with at least two new labels are therefore already blocked.

Cyclic column rotation preserves the predicate. Column reflection together with exchange of red and blue also preserves every branch, including the final deletion. Neither operation permutes physical row order. We may normalize H to red. Every physical three-row restriction of RBRB remains nonmonochromatic under this normalization, so the ordered cases below cover it; no arbitrary physical row permutation is assumed.

The following elementary zero conditions will be used. Normalize the upper endpoint U of a two-row block to red, and orient its matrix U-to-V.

* An upper ordinary pair `e_i` requires a zero among cells `(i,j),(i+1,j)`, separately for `j=i+1,i−1`.
* A lower ordinary pair `e_i` requires a zero among `(j,i),(j,i+1)`, separately for `j=i+1,i−1`.
* An upper loop at i forces cell `(i,i−1)` to be zero. A lower red loop at j forces `(j−1,j)`; a lower blue loop at j forces `(j,j)`.

For the ordinary-pair rules, one triple has all three columns. The other has a red highest repeated-column position and its predecessor singleton. For an upper ordinary pair, both occupied-column highest positions are red. For a lower ordinary pair, the bottom two positions are its distinct columns, so the bottom-column equality fails. Thus the final deletion does not apply in either case, including a blue lower row. The upper loop rule uses the permitted predecessor triple with different bottom columns. The lower red loop rule also uses a predecessor triple with red occupied-column highest positions; the lower blue loop rule is the same-column triple whose highest two colors differ. Reflection supplies the upper-blue cases.

Different selected loops force different zero cells, even when the loops lie at opposite endpoints: upper loops occupy cyclic offset minus one, while lower red loops occupy offset plus one and lower blue loops the diagonal. Thus two loops at each endpoint force at least four cross zeros.

Within a red row containing `e_i`, the forbidden loop is `i+1`; within a blue row it is i. This follows from the repeated-label old edges. The all-column old edge also forbids all three ordinary pairs. Therefore a count-four row is exactly one of:

* P: one ordinary pair and two allowed loops;
* E: two ordinary pairs and no loops.

A count-two row has either two loops or one ordinary pair. We now prove (1) separately for P and E.

## Type P catalogue

Normalize P to red with pair `e_0` and loops `0,2`. A two-loop neighbor cannot have crossing count six with P, because the four loops force four distinct zeros. Hence both count-two leaves must have one ordinary pair.

Use P-to-leaf orientation throughout and define

\[
N=\{02,11,21\},\qquad
Z=\{02,01,21\},\qquad
I=\{00,22,12\}.
\tag{4}
\]

The complete necessary catalogue for crossing count six is:

| Leaf color and order | Leaf ordinary pair | Missing P-to-leaf cells |
| --- | --- | --- |
| Red, either order, or blue below P | `e_0` or `e_1` | N |
| Red, either order, or blue below P | `e_1` | Z |
| Blue above P | `e_2` | I |

To see completeness, if P is above the leaf, its loops force `02,21`. Its pair requires the third zero to be `01` or `11`, giving Z or N. The leaf pair conditions then permit only `e_1` under Z and `e_0,e_1` under N. A red leaf above P gives the transposed necessary conditions and the same P-oriented masks. A blue leaf above P instead has loop-forced P-oriented zeros `00,22`; the third zero required by P's pair is `02` or `12`. Only the latter permits an upper ordinary pair, namely `e_2`, giving I. These are the ordinary-pair cases of the complete pair table, derived without retaining a Q loop.

Call N and Z normal, and I inverse. The four possible relative orders with one inverse leaf X and one normal leaf Y are exactly

\[
Y_R,X_B,P_R;\quad X_B,Y_R,P_R;\quad
X_B,P_R,Y_R;\quad X_B,P_R,Y_B.
\tag{5}
\]

## Type P witness

### Two normal leaves

A normal blue leaf must be below P. Because the three rows are nonmonochromatic, P cannot be lowest. Name the leaves A,B in their actual order. Each displayed old triple has both P-incident cells selected under either N or Z.

| Ordered rows | Four old triples | Forced AB zeros |
| --- | --- | --- |
| `P_R,A_B,B_R` or `P_R,A_B,B_B` | `P_0 A_0 B_0`; `P_1 A_0 B_2`; `P_1 A_2 B_0`; `P_2 A_2 B_2` | `00,02,20,22` |
| `P_R,A_R,B_B` | `P_2 A_0 B_0`; `P_1 A_0 B_2`; `P_1 A_2 B_0`; `P_1 A_2 B_2` | `00,02,20,22` |
| `A_R,P_R,B_B` | `A_0 P_2 B_0`; `A_0 P_1 B_2`; `A_2 P_1 B_0`; `A_2 P_1 B_2` | `00,02,20,22` |

In the first row, the first and last triples have one column and differently colored highest two rows; the other two have three columns. In each other row, the middle two triples have three columns. The remaining triples have a red highest repeated-column position and a predecessor singleton. Their occupied-column highest positions are both red, preventing the final deletion. Four distinct zeros follow in every case.

### Two inverse leaves

Both leaves are blue above P. Name them X,Y in their actual order. The all-column old triples

\[
X_0Y_1P_2,\quad X_1Y_0P_2,\quad
X_1Y_2P_0,\quad X_2Y_1P_0
\tag{6}
\]

have their P-incident cells selected under I. They force XY zeros `01,10,12,21`. This already gives four zeros, without a loop or an order-dependent repeated-column argument.

### One inverse leaf and a normal N leaf

Let X have phase I and Y phase N. The three all-column triples

\[
P_2Y_0X_1,\quad P_0Y_1X_2,\quad P_1Y_2X_0
\tag{7}
\]

force Y-to-X zeros `01,12,20`. They use only selected incident cells of I and N.

If Y is above X, it is red by (5). X has the selected pair `e_2`, so the old triple `Y_0 X_0 X_2` requires one more zero, `00` or `02`, in Y-to-X orientation. Its highest repeated-column position is red and its singleton is the predecessor; the bottom two columns differ, preventing the final deletion.

If X is above Y, Y has pair `e_0` or `e_1`. In the first case `X_0 Y_0 Y_1` requires `00` or `10`; in the second `X_1 Y_1 Y_2` requires `11` or `21`. The highest repeated-column position is X, blue, and the singleton is its successor. In each triple the bottom two columns differ, so it survives the final deletion. Every alternative lies outside the three zeros from (7).

### One inverse leaf and a normal Z leaf

Now Y has phase Z and selected pair `e_1`. The all-column triples `P_2 Y_0 X_1` and `P_1 Y_2 X_0` force Y-to-X zeros `01,20`. The same-column triple `P_1 Y_1 X_1` forces `11`: its two P-incident cells are selected, and the highest two rows have different colors in all four orders (5).

If Y is above X, Y is red. The old triple `Y_1 Y_2 X_2`, using Y's selected pair, requires `12` or `22`. Its highest repeated-column position is red, its singleton is the predecessor, and both occupied-column highest positions are red. If X is above Y, the all-column old triple `X_2 X_0 Y_1`, using X's selected pair, requires `12` or `10`. Each alternative supplies a fourth zero outside `01,20,11`.

This closes every P phase and position.

## Type E catalogue

Normalize E to red with pairs `e_0,e_1`. If both count-two leaves have two loops, their mutual block has at least four loop-forced zeros. Otherwise designate a leaf O containing one ordinary pair, and denote the other leaf by L. Its internal choice may be either type. No loop in O is assumed or used.

Orient every mask E-to-leaf and define

\[
\begin{array}{ll}
A=\{12,01,10\},&B=\{12,01,20\},\\
K=\{12,11,10\},&T=\{12,11,20\},\\
\overline A=\{10,12,21\},&\overline B=\{10,02,21\},\\
V=\{10,02,11\}.&
\end{array}
\tag{8}
\]

The full necessary mask catalogue, even before restricting the leaf's internal count, is:

| Leaf color and order | Possible E-oriented masks | If it contains an ordinary pair |
| --- | --- | --- |
| Red, above or below E | A, B, K, T | Exactly `e_0` and T |
| Blue below E | A, B, K, T | Exactly `e_0` and T |
| Blue above E | `\overline A,\overline B,K,V` | Exactly `e_1` and V |

For the first two lines, E's two ordinary pairs require zero `12`, one zero in `01,11`, and one in `10,20`. Crossing count six allows exactly those three zeros, yielding the four masks A/B/K/T. A leaf pair `e_i` requires zeros in E rows `i+1,i−1`, each within leaf columns `i,i+1`. Under these four masks, only T meets both requirements, and only for `e_0`. The same E-oriented requirements apply to a red upper leaf after transposition. For a blue upper leaf, column reflection `c↦2−c` together with color exchange gives the last line from the upper-red conditions; it fixes E's unordered pair set, maps the four masks to `\overline A,\overline B,K,V`, and maps the permitted leaf pair to `e_1`.

This catalogue retains the masks of a leaf with no internal restriction. It does not infer additional selected pairs or loops from its count. The designated ordinary leaf O has T in a normal position or V when blue above E. The other leaf may use the entire corresponding four-mask set, which only strengthens the coverage of the witness tables.

The cells selected under every A/B/K/T mask are `00,02,21,22`; those selected under every `\overline A,\overline B,K,V` mask are `00,01,20,22`. These common cells make the tables below directly checkable.

## Type E witness

Each tuple in the next tables records columns in the stated named-row order; that order need not be the physical order unless explicitly specified. The old predicate always uses the actual physical order. Every tuple has both E-incident pairs selected under the stated masks and therefore forces its leaf-pair cell to zero.

### E highest

O has phase T; L has any A/B/K/T mask. In `(E,O,L)` coordinates use

\[
012,\quad221,\quad020,\quad002.
\tag{9}
\]

They force O-to-L zeros `12,21,20,02`. The first triple has three columns. The other three have E as the red highest repeated-column position and a predecessor singleton. The bottom two leaf columns differ, so the final deletion fails irrespective of their colors or relative order.

### E in the middle with a blue upper leaf

Write the actual order `U_B,E_R,D`. The upper leaf has any `\overline A,\overline B,K,V` mask and the lower leaf any A/B/K/T mask. In `(U,E,D)` coordinates use

\[
000,\quad222,\quad021,\quad102.
\tag{10}
\]

They force UD zeros `00,22,01,12`, regardless of which leaf was designated ordinary. The first two triples have one column and differently colored highest two rows. The last two have three columns. No loop is used.

### E in the middle with a red upper leaf

The actual colors are `U_R,E_R,D_B`, since the triple is nonmonochromatic. Both incident masks belong to A/B/K/T. At least one leaf contains an ordinary pair and therefore has T. The following two loop-free tables cover either choice:

| Ordinary leaf | Tuples in `(U,E,D)` coordinates | Forced UD zeros |
| --- | --- | --- |
| U | `102,221,200,002` | `12,21,20,02` |
| D | `002,200,201,122` | `02,20,21,12` |

Tuple `102` and tuple `201` have three columns. In `221`, the highest repeated-column position is U, red; its singleton is the predecessor, and the bottom columns differ. In `002`, the highest repeated-column position is again U, red, and the bottom columns differ. In `200`, the highest repeated-column position is E, red, and both occupied-column highest positions are red. The final tuple `122` has repeated column two with highest position E, red, and singleton U in predecessor column one. Its occupied-column highest positions are U and E, both red, so the final deletion cannot apply.

For this last tuple, in particular, E-to-U cell `21` is selected under every A/B/K/T mask and E-to-D cell `22` is selected under T. Thus it forces UD cell `12` without invoking a loop or an internal pair at U. The first table similarly uses E-to-U cell `22` under T and universally selected E-to-D cell `21` for its tuple `221`. These are the replacements needed when an ordinary leaf has no Q loop.

### E lowest

The table is oriented O-to-L, and its tuple coordinates are `(O,L,E)`. Either order of the leaves is permitted.

| Leaf colors | O phase; L masks | Four tuples | Forced O-to-L zeros |
| --- | --- | --- | --- |
| O red, L blue | T; `\overline A,\overline B,K,V` | `000,222,102,210` | `00,22,10,21` |
| O blue, L red | V; A/B/K/T | `222,000,120,012` | `22,00,12,01` |
| Both blue | V; `\overline A,\overline B,K,V` | `010,100,202,022` | `01,10,20,02` |

In the first two lines, the first two triples have one column and differently colored highest two rows; the remaining triples have three columns. In the last line, each highest repeated-column position is a blue leaf and the singleton is its permitted successor. Both occupied-column highest positions are blue, so the final deletion cannot apply in either leaf order. Both leaves red is impossible because E is red and the triple is nonmonochromatic.

These tables cover E highest, both possible upper colors when E is in the middle, and every leaf-color choice when E is lowest. Together with the two-two-loop case, they exhaust type E and always force at least four leaf-block zeros.

## Consequence and scope

The P and E catalogues exhaust every internal count-four row. The two-loop or ordinary-pair alternatives exhaust both count-two rows. Every allowed case forces four distinct missing pairs between the leaves, proving (1) and excluding the exact all-cross-six `224` face (2).

Only physical order-preserving column and color normalizations were used. The proof applies to all four RBRB three-row supports and all positions of the count-four row, with repeated old labels and the final deletion rule retained. It requires no unit-score premise, aggregate improvement assumption, four-row determinant test, or numerical result.

The conclusion does not exclude every legal link with diagonal-count multiset `224`: the two count-four-to-leaf crossings must both be six for (1). It also supplies no actual strict-density construction and does not close arbitrary four-row matrices. A four-row exact target containing this precise principal face is excluded by restriction, independently of any proposed native realization attempt. No such attempt is executed or authorized by this hand note.
