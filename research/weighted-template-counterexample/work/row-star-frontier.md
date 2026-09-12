# Saturated row star frontier

## Result

For every legal old-pair link on the fixed RBRB seed, the saturated-star implication holds on **every three-row support and every choice of center**:

\[
a_r=a_s=a_t=4,\qquad b_{rs}=b_{rt}=6
\quad\Longrightarrow\quad b_{st}\le4.
\tag{1}
\]

Consequently, every principal submatrix of `C=5J-A` supported on rows with diagonal count four is copositive. This closes the entire diagonal-four stratum on the four old rows, without a uniform-score premise. More generally, every legal link with all four diagonal counts in `{4,5}` is non-improving for every nonnegative row-mass vector. Every strictly improving link therefore satisfies

\[
\sum_{r=0}^3 a_r\le16.
\tag{2}
\]

This is a hand-derived structural exclusion, not a finite search outcome. Lacia read the complete entry and the prior [geometry proof](row-count-geometry.md) and [review](row-count-geometry-review.md), then developed the remaining ordered-star cases with an independent analytic subagent. The complete argument receives a separate [review](row-star-frontier-review.md). No mathematical program, enumeration program, model import, native solver, or proof checker was run. No frozen implementation was changed.

## Pair structure

Write `e_i={i,i+1}` for an ordinary pair of cyclic columns. A row with diagonal count four has exactly one of two internal types: P has one ordinary pair and two loops, while E has two ordinary pairs and no loops. The [prior pair argument](row-count-geometry.md) proves that a cross block with both endpoint counts four and cross count six has opposite endpoint types. If their colors differ, its upper endpoint must have type P.

For clarity, those facts follow from the three available zero cells. Two P rows require four distinct loop-forced zeros. For two E rows, normalize the upper red row's ordinary pairs to `e_0,e_1`. Its zeros must occupy all three columns, with column-two zero `12`, column-one zero in `{01,11}`, and column-zero zero in `{10,20}`. The lower E row requires all three zero rows, forcing `{20,01,12}`. This pattern permits no lower ordinary pair: the zero in its required row `j+1` has column `j-1`, outside `{j,j+1}`. Finally, upper red E and lower blue P are incompatible because that upper-E pattern permits at most one diagonal zero, while lower blue P requires two. Column reflection and color exchange give the same conclusion when the upper row is blue.

We need the exact phase compatibility of the remaining pair patterns. Normalize the upper row to red using that same reflection symmetry of the literal old-edge predicate. Matrix cell `ij` means upper column `i` and lower column `j`.

If the upper row is P with ordinary pair `e_0`, its loops are at columns 0 and 2. They force zero cells `02,21`. Its ordinary pair requires one more zero in `01` or `11`; the lower E row needs a zero in every row, forcing `11`. Thus

\[
Z_{P,E}=\{02,11,21\},
\tag{3}
\]

and the lower E row's two ordinary pairs are exactly `e_0,e_1`. This does not depend on the lower color.

If the upper row is red E with pairs `e_0,e_1`, the lower P row must also be red. Suppose its ordinary pair is `e_j`; its loops are `j,j-1`. There are only three cyclic positions:

* For `j=0`, the loops force `20,12`. The lower pair requires another zero in row one and columns zero or one; since column zero is already occupied by `20`, the remaining zero is `11`.
* For `j=1`, the loops force `01,20`. Together with the upper requirement `12`, these leave the lower pair's row-two requirement unsatisfied.
* For `j=2`, the loops force `12,01`. The lower pair's row-zero requirement remains unsatisfied, regardless of the third zero in column zero.

Therefore the unique possibility is lower ordinary pair `e_0`, with

\[
Z_{E,P}=\{20,11,12\}=Z_{P,E}^{\mathsf T}.
\tag{4}
\]

After rotation and, when needed, reflection, this gives an order-independent formulation. If the P endpoint has ordinary pair `e_i`, the E endpoint has ordinary-pair set

\[
T_R(i)=\{e_i,e_{i+1}\}\quad\text{if P is red},
\qquad
T_B(i)=\{e_i,e_{i-1}\}\quad\text{if P is blue}.
\tag{5}
\]

If the two colors differ, P must still be the higher endpoint. Formula (5) is only a necessary compatibility statement for a saturated pair; no converse legality assertion is needed.

## Every star center

Fix three rows, in increasing order `A,B,C`. They are never monochromatic in RBRB. After reflecting columns and exchanging colors if the top row is blue, their ordered color type is one of RBR, RBB, or RRB. These represent all four actual row supports: 012, 013, 023, and the reflected 123.

Under the premises of (1), the center and its two leaves have opposite P/E types. We cover both center types and every possible position.

### E center

An E center cannot be highest: at least one lower leaf would have a different color, contradicting the requirement that an opposite-color saturated pair have P above E. Hence the highest row is a P leaf. Normalize it to red with ordinary pair `e_0` and loops 0 and 2. The shared E center then has ordinary pairs `e_0,e_1` by (5).

The other P leaf, if red, has ordinary pair `e_0` and loops 0 and 2; if blue, it has ordinary pair `e_1` and again loops 0 and 2. Look at the cross block between these P leaves. The upper red loops force zeros `02,21`. Lower red loops force `20,12`, while lower blue loops force `00,22`. In either case these are four distinct cells. The upper ordinary pair `e_0` additionally requires a zero in `01` or `11`, outside those four. Thus the leaf block has at least five zeros, proving (1) for every E-centered star.

### Highest P center

Normalize `A` to red P with ordinary pair `e_0` and loops 0 and 2. Both lower E rows have ordinary pairs `e_0,e_1`, and both cross blocks from A have exactly the zero set (3).

If B is blue, the four old triples

\[
A_0B_0C_0,\quad A_1B_0C_2,\quad
A_1B_2C_0,\quad A_2B_2C_2
\]

force leaf-block zeros `00,02,20,22`. The two same-column triples are old because A and B have different colors; the other two have all three columns. Their two pairs incident to A are selected by (3). The old triple `B_1B_2C_1` then forces an additional zero in `11` or `21`, because `B_1B_2` is selected. Its highest repeated-column vertex is blue and permits the singleton successor; the highest vertices in both occupied columns are blue, so the predicate's final exception does not remove it. This works for both RBR and RBB.

If B is red, the ordered type is RRB. The following five old triples directly force five different leaf zeros:

| Old triple | Forced zero in BC |
| --- | --- |
| `A_2 B_0 C_0` | `00` |
| `A_1 B_0 C_2` | `02` |
| `A_0 B_1 C_1` | `11` |
| `A_1 B_2 C_0` | `20` |
| `A_1 B_2 C_2` | `22` |

The second and fourth triples have all columns. Each other triple has a red highest vertex in its repeated column and a singleton in its predecessor column. Both occupied-column highest vertices are red, so the final exception does not apply. The incident pairs from A are selected by (3). This proves (1) for every highest P center.

### Middle or lowest P center

A P center below an E leaf must have the same color as that leaf. A lowest P center would therefore require a monochromatic triple, which is absent from RBRB. A middle P center is possible only for normalized color type RRB: A is red E, B is red P, and C is blue E.

Normalize B to ordinary pair `e_0` and loops 0 and 2. The cross-zero sets are (4) in AB and (3) in BC. The following old triples force five different zeros in the leaf block AC:

| Old triple | Forced zero in AC |
| --- | --- |
| `A_0 B_2 C_0` | `00` |
| `A_0 B_1 C_2` | `02` |
| `A_1 B_0 C_1` | `11` |
| `A_2 B_1 C_0` | `20` |
| `A_2 B_1 C_2` | `22` |

Again the second and fourth triples have all columns. For every other triple, the highest repeated-column vertex is red, the singleton is its predecessor, and both column-highest vertices are red. Thus the final exception does not remove any of them. The two pairs incident to B are selected by the displayed cross-zero sets. This completes all center positions and proves (1).

## Complete diagonal-four exclusion

Let `I` be any subset of the four rows on which every diagonal count equals four. The old ordered pair bound implies `b_rs≤6` within I. Form a graph on I with an edge exactly when `b_rs=6`, equivalently `C_rs=-1`. Every graph edge joins a P row to an E row, so the graph is bipartite with these internal types as its two parts.

For each connected component H, define a vector `s_H` on I: its coordinates are `+1` on P vertices of H, `-1` on E vertices of H, and zero elsewhere. Put

\[
B=\sum_H s_Hs_H^{\mathsf T}.
\]

This is positive semidefinite. We claim that `N=C_I-B` is entrywise nonnegative.

* The diagonal entries of both matrices are one.
* For vertices in different components, `B_rs=0`. Their cross count is at most five, since a count of six would join the components, so `C_rs≥0`.
* For opposite-type vertices in one component, `B_rs=-1`, while `C_rs≥-1` follows from `b_rs≤6`.
* Two distinct same-type vertices in one component have an even-length shortest path. A simple path on at most four vertices has length at most three, so their distance is two. They share a neighbor through two saturated cross blocks. The universal star bound (1) gives `b_rs≤4`, hence `C_rs≥1=B_rs`.

Thus the decomposition

\[
C_I=B+N,
\qquad B\succeq0,
\qquad N\ge0\ \text{entrywise}
\tag{6}
\]

is explicit. For every nonnegative vector z on I,

\[
z^{\mathsf T}C_Iz
=\sum_H(s_H^{\mathsf T}z)^2+z^{\mathsf T}Nz\ge0.
\]

This proves copositivity for every three-row and four-row diagonal-four support, including disconnected negative graphs and isolated vertices. It does not claim positive semidefiniteness of `C_I`: the entrywise nonnegative remainder only guarantees a nonnegative contribution on nonnegative vectors. The restriction to at most four rows is used in the shortest-path argument and is not silently extended to larger templates.

## Necessary diagonal loss

A row with `a_r=5` has `C_rr=0` and `C_rs≥0` for every other row, by `a_r+b_rs≤10`. Removing its coordinate from a nonnegative mass vector cannot increase the quadratic form. Therefore rows with diagonal count five cannot create a negative direction. If all remaining rows have diagonal count four, (6) excludes a negative direction as well.

For a genuinely negative quadratic form, delete all diagonal-five coordinates. The retained row-pair lemma excludes support sizes one and two. The remaining negative support therefore contains at least three rows with diagonal count at most four, and at least one of them has count at most three. There are only four rows in total, and every omitted row has count at most five. Maximizing the total under these necessary conditions gives

\[
\sum_r a_r\le3+4+4+5=16,
\]

proving (2). A minimal negative support of size four has all its diagonal counts at most four and at least one at most three, so its diagonal sum is at most 15. For a three-row negative support, the selected diagonal sum is at most 11.

These bounds are necessary conditions for strict improvement; they are not universal bounds on the diagonal sums of arbitrary legal links. In particular, legal non-improving links with larger diagonal sums are not contradicted. The present note does not change any encoded cutoff.

## Frontier

The previous single RBR star case has become a complete exclusion of all diagonal-four supports on this four-row seed. An improving link must leave that stratum through an actual diagonal loss to at most three; a two-edge saturated star among three diagonal-four rows cannot provide the escape in any row order.

The analysis does not close supports containing smaller diagonal counts. Their negative edges can have different magnitudes and their internal pair types need not follow the saturated P/E classification. The complete five-support criterion still governs that unresolved remainder. No claim about a literal counterexample or the original Turán density follows from this restricted structural exclusion.
