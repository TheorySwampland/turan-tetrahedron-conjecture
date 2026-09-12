# Saturated four-row assembly

## Result

For an actual improving old-pair link on the fixed four-row RBRB equality seed, if all four crossing-triangle sums equal eighteen, then **every cross count equals six**. In this branch the only possible sorted internal-count types are

\[
\boxed{4300,\quad4210,\quad4200,\quad4111,\quad4110,\quad4100,\quad3310.}
\tag{1}
\]

The digits denote the four internal counts in nonincreasing order. These seven formal types give eighty-eight distinct placements of aggregate diagonal counts into the four physical rows. They are a complete hand classification under the stated aggregate premises, not eighty-eight known legal links or an executed realization search. The route retains the old seed edges, equal masses within each row, one new label, and omission of every repeated-new-label edge `xxi`.

Lacia read the complete [entry](../ENTRY.md), the frozen [four-triangle classification](row-four-triangle-saturation.md) and [review](row-four-triangle-saturation-review.md), the frozen [count-seven center theorem](row-seven-center.md) and [review](row-seven-center-review.md), and the retained unit-score premises below. A separate [full-note review](row-saturation-assembly-review.md) checks this assembly independently. No mathematical program, model import, AST processing, enumeration execution, native solver, proof checker, or historical arithmetic replay was used. Only this new note and its authorized review are written. The separately frozen forty-eight-target program is unchanged and is not enlarged by this classification.

## Frozen premise and count-seven cycle

The [large-cross reduction](row-large-cross-four.md) gives `b_ij≤7` for every improving actual link. Under saturation of all four triangle bounds, the reviewed cover-graph classification then leaves just two possibilities for the three opposite-pair crossing values:

\[
(6,6,6)\qquad\text{or}\qquad(4,7,7).
\tag{2}
\]

The relevant frozen primary hashes are:

| Premise | SHA-256 |
| --- | --- |
| Four-triangle classification | `631a3531db33aaa66531887b7d14847f8720da48b34052ef1792e15cdca34e69` |
| Count-seven center theorem | `f2e8163d9887fcc1472b03b1218061bee25e5669bdf7d450bb91813a624d15d8` |

In the second pattern, the four count-seven pairs form a cycle. Name its vertices cyclically `0,1,2,3`; the two opposite pairs have count four. Each vertex is the center of a triangle whose incident counts are seven and seven and whose leaf-pair count is four. The count-seven center theorem therefore forces `a_i=0` at every vertex. This use is valid for every physical center and support by that theorem; the cycle naming is only notation for the quadratic form.

The corresponding deficit matrix `C=5J−A` has diagonal five, coefficient minus two on cycle edges, and coefficient one on opposite pairs. Its form has the exact decomposition

\[
\begin{aligned}
x^{\mathsf T}Cx
&=2\bigl[(x_0-x_1)^2+(x_1-x_2)^2
 +(x_2-x_3)^2+(x_3-x_0)^2\bigr]\\
&\quad+(x_0+x_2)^2+(x_1+x_3)^2.
\end{aligned}
\tag{3}
\]

It is nonnegative for every real vector. If every square vanishes, the cycle differences make all coordinates equal, and an opposite-pair sum then makes them zero. Hence the matrix is positive definite and cannot improve. This excludes `(4,7,7)` for an improving all-saturated link, proving that every crossing count must be six. No unit-score bound is needed for this exclusion.

## Reciprocal criterion in the all-six branch

Assume all six cross counts are six. The endpoint inequality `a_i+b_ij≤10` gives `0≤a_i≤4`. Set

\[
\beta_i=6-a_i\ge2.
\]

Then the full deficit matrix and every principal restriction have the form

\[
C=\operatorname{diag}(\beta_0,\beta_1,\beta_2,\beta_3)-J.
\tag{4}
\]

For any nonempty support I, put `R_I=∑_{i∈I}1/β_i` and `S_I=∑_{i∈I}x_i`. Completing squares gives the self-contained identity

\[
\sum_{i\in I}\beta_i x_i^2-S_I^2
=\sum_{i\in I}\beta_i
\left(x_i-\frac{S_I}{R_I\beta_i}\right)^2
+\left(\frac1{R_I}-1\right)S_I^2.
\tag{5}
\]

If `R_I≤1`, every term on the right is nonnegative. If `R_I>1`, choose the strictly positive vector `x_i=1/β_i`; its value is `R_I−R_I²<0`. Thus

\[
C_I\text{ is copositive}
\quad\Longleftrightarrow\quad
R_I\le1.
\tag{6}
\]

In fact it is positive definite when `R_I<1`; at equality it is positive semidefinite with a kernel spanned by `(1/β_i)_{i∈I}`. The empty support has zero form. This handles all proper faces as well as the full matrix, without a grid or a determinant calculation.

At unit row masses, the all-six link has score

\[
W(\mathbf1)=\sum_i a_i+2\cdot6\cdot6
=72+\sum_i a_i.
\tag{7}
\]

The retained [checked unit maximum eighty](row-link.md) implies `∑a_i≤8`. If equality holds, the separately established [score-eighty row-mass theorem](../output/row-mass-report.md) makes the actual deficit matrix copositive. Consequently an improving actual link in this branch must satisfy

\[
\sum_i a_i\le7.
\tag{8}
\]

Both finite premises are retained explicitly. They were not rerun, and (8) is an improvement-only bound, not a legality restriction on every all-six link.

## Exhaustive hand classification

Order the four counts as `a_0≥a_1≥a_2≥a_3`, with each in `{0,1,2,3,4}` and total at most seven. The reciprocal contribution of a count `0,1,2,3,4` is respectively `1/6,1/5,1/4,1/3,1/2`. It increases with the count.

If the largest count is at most two, the four reciprocal contributions total at most one, so the matrix is copositive.

If the largest count is four, the other three counts have sum at most three. The complete list of their sorted possibilities is `000,100,200,110,300,210,111`. The first gives type `4000` with reciprocal sum exactly one. Each of the remaining six gives a negative type in (1).

If the largest count is three, separate the second-largest count:

* If it is three, the remaining two counts are `00` or `10`. Type `3300` has reciprocal sum one, while `3310` has sum `31/30>1`.
* If it is two and the third count is two, the last count must be zero; type `3220` has reciprocal sum one. If the third count is at most one, the profile is coordinatewise at most `3211`, whose reciprocal sum is `59/60<1`.
* If it is at most one, the profile is coordinatewise at most `3111`, whose reciprocal sum is `14/15<1`.

This exhausts every sorted profile under (8), proving that the seven displayed types are exactly the formal negative cases.

To check every proper support, it suffices to add the three largest reciprocal contributions. All contributions are positive, so every smaller support has a smaller sum. The complete arithmetic and placement count are:

| Type | Full reciprocal sum | Largest proper triple sum | Distinct placements |
| --- | ---: | ---: | ---: |
| `4300` | `7/6` | `1` | 12 |
| `4210` | `67/60` | `19/20` | 24 |
| `4200` | `13/12` | `11/12` | 12 |
| `4111` | `11/10` | `9/10` | 4 |
| `4110` | `16/15` | `9/10` | 12 |
| `4100` | `31/30` | `13/15` | 12 |
| `3310` | `31/30` | `13/15` | 12 |

Thus all seven satisfy proper-support copositivity. Every proper principal matrix of the last six is positive definite. For `4300`, precisely the two triples containing the count-four row, the count-three row, and one of the count-zero rows have reciprocal sum one. Both are singular positive semidefinite faces; their kernel in that count order is proportional to `(3,2,1)`. The other proper principals are positive definite. Excluding equality in the proper-face test would incorrectly discard this formal type.

Since all cross counts are identical, a distinct labeled aggregate matrix is determined by the placement of its diagonal entries. The multiplicities give `4!/2!=12` placements when one entry is repeated twice, `4!=24` for four distinct entries, and `4!/3!=4` for `4111`. Therefore the total is

\[
12+24+12+4+12+12+12=88.
\tag{9}
\]

These are assignments into four fixed physical row positions. Sorting in the hand argument and counting these placements do not assume that a physical row permutation preserves seed legality.

## Construction scope

Every improving actual link with all four triangle sums saturated must lie among the eighty-eight formal placements just classified. Conversely, each listed aggregate has a strictly negative positive rational direction by (6), and satisfies all proper-face copositivity tests. This converse is an aggregate statement only. It supplies neither Boolean old-pair legality nor a literal weighted-template certificate for any placement; further literal constraints may remove them.

The assembly closes the count-seven cycle alternative within the all-saturated branch and identifies its complete all-six aggregate remainder. It does not address links with fewer saturated triangle bounds, establish any actual improvement above `5/9`, authorize a new execution, or change the scope of the separately frozen forty-eight-target program.
