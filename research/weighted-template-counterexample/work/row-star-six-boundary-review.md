# Count-six star boundary review

## Verdict and reviewed source

**PASS.** Lacia independently reviewed the complete [primary proof](row-star-six-boundary.md), whose SHA-256 is `61b718e27a6c889d7bca91150d20f72e8af03feed9b415f8fc7ef1fcac553597`. No correction was required. The literal implication is valid for every physical assignment of H,Q,O,X in the ordered RBRB seed:

\[
a_H=4,\quad a_Q=3,\quad a_O=2,\quad
b_{HQ}=b_{HO}=b_{HX}=6
\quad\Longrightarrow\quad
\min(b_{QO},b_{QX},b_{OX})\le4.
\]

X's internal choices are unrestricted. The proof starts from leaf crossings at least five and forces five distinct missing pairs in one leaf block. It does not require equality of those crossings, an improvement hypothesis, a unit-score bound, or arbitrary permutation symmetry of the physical seed.

The reviewer read the complete exploration entry, the current crossing-sum-thirty-four report, the complete primary, and the cited one-two-three-four, three-three-four, and high-centered equality notes. The complete literal `present()` function was read as source and used directly for the witnesses. Relevant source identities are:

| Source | SHA-256 |
| --- | --- |
| `row-link-model.py` | `2dd57647be2d0d5909e3b57ceb612ecda25eea78606e3fd2042702eef1762a17` |
| `row-one-two-three-four.md` | `3263958986d03364c413a8e4d412dbe8966cab25d92666fcc8df031bc16854f3` |
| `row-three-three-four.md` | `17b71fe28bd5df3c3e56dd11d4d8fd09ab06cf2d36c7cd72e6a93d69bde5c38a` |
| `row-high-centered-equality.md` | `537ce33727be00bf3f5269ea21ff7865843e02a6eb4872ce57b639adc10e407b` |

This is a hand proof and source review. No mathematical program, enumeration program, import, AST processing, compilation, formula generation, native solver, proof checker, or historical replay was executed. Metadata reading and hashing do not constitute a mathematical replay. Only this new review was written; no source, earlier record, execution allocation, or commit was changed. The repository Markdown style skill was applied.

## Literal rule and coverage audit

The internal type lists are complete: ordinary pairs contribute two and loops one, so count four means one pair with two loops or two pairs with no loops; count three means three loops or one pair with one loop; count two means two loops or one pair. Red and blue ordinary-pair restrictions retain the upper row's color even when the selected pair lies below it. Transposing a crossing block changes cell orientation, not this color rule.

The loop rules were checked against repeated-label old triples. Upper and lower loop requirements occupy disjoint cyclic-offset permutations, so the sums of loop-forced zeros used in the proof are valid. The within-row forbidden-loop positions also agree with the predicate.

Cyclic column rotation and simultaneous reflection with color exchange preserve `present()`, including its final deletion. Normalizing H red gives precisely the four full orders displayed in the primary. No argument reverses or freely permutes physical rows. Every selected three-row support is nonmonochromatic because each color occurs only twice in the full seed.

For every extra witness below, the audit checked both selected hub incidences as well as old-edge membership. All-column triples are unconditional old edges. Same-column witnesses use differently colored highest two rows. Each two-column witness either has matching highest occupied-column colors or unequal bottom two columns, defeating the final deletion as stated.

## Center P audit

The incident-mask catalogue was independently reconstructed from H's pair `e_0` and loops `0,2`. For H above a neighbor, zeros `02,21` are forced and the third is `01` or `11`. For a red upper neighbor, transposition gives the same H-oriented masks Z and N. For a blue upper neighbor, the two forced diagonal cells and H's lower-pair demand give exactly `J_0={00,22,02}` or `J_1={00,22,12}`. This derivation makes no assumption about the neighbor's interior.

A three-loop neighbor already forces five distinct zeros with H. Intersecting the remaining pair and loop requirements gives exactly red Q with Z, pair `e_1`, loop 1, or blue Q below H with N, pair `e_0`, loop 1. `J_0` allows only loop 2 and no ordinary pair, whereas `J_1` allows only ordinary pair `e_2` and no loop. Thus Q cannot be exceptional, and an exceptional count-two O must have `J_1` and pair `e_2`.

The normal-phase four-corner table was checked cell by cell. In the actual A-to-B orientation, its H-column lists `0,1,1,2` and `2,1,1,1` force exactly `00,02,20,22`. They cover every allowed highest- or middle-H order. A lowest H with two normal neighbors would require three red rows and is unavailable. Q's loop 1 adds a Q-to-other zero in row 1, outside those corners. Consequently neither O nor X can be a normal second leaf, even if X has no internal pair.

Both remaining leaves must therefore be blue above H. The full alternating order forces H lowest and Q at the other red position. With O mask `J_1`, the three all-column tuples `(H,O,X)=(2,0,1),(2,1,0),(0,2,1)` give OX zeros `01,10,21`. Mask `J_0` for X adds `02` through `(1,0,2)`; mask `J_1` adds `12` through `(0,1,2)`. Finally `O_0X_0H_1` gives `00`: the repeated-column highest vertex is blue, column 1 is its successor, and the bottom columns are 0 and 1 in either leaf order. The resulting five-cell sets are distinct. This proves the complete P branch without an X-interior restriction.

An independent child analyst also checked the exceptional masks, all five witnesses, and the validity of the normal-phase argument for arbitrary X. The reviewer personally checked the complete branch above.

## Center E with an ordinary count-three leaf

H's two pair requirements independently give the four normal masks by choosing one zero from each of `12`, `01/11`, and `10/20`. For a blue upper neighbor, the corresponding requirements give mandatory `10`, one of `02/12`, and one of `11/21`, yielding exactly the four inverse masks in the primary. A selected neighbor ordinary pair then forces normal T with `e_0`, or inverse V with `e_1`. No Q loop is used in this branch.

All four rows of the forced-zero table were checked for every permitted auxiliary Y mask. The highest-H witnesses force `12,21,20,02`; the blue-upper middle-H witnesses force `00,22,01,12` in upper-to-lower orientation. The two lowest-H mixed-color rows force the listed Q-oriented sets `00,22,10,21` and `22,00,12,01`. Their repeated-column, same-column, and all-column explanations agree with the literal predicate in either leaf order.

Every one of the ten fifth-zero demands is outside its corresponding four-cell set. In particular, the upper-blue middle Q has pair `e_1` and needs `11` or `21`; the lower Q beneath blue has pair `e_0` and needs `20` or `21` in upper-to-lower coordinates. The transposed lower-Q demands in the highest and lowest cases are also correct. As an independent check on the lowest case, red Q's all-column triple `Q_0Q_1Y_2` requires `02` or `12`, while blue Q's all-column triple `Q_1Q_2Y_0` requires `10` or `20`; these alternatives lie outside their respective forced sets in either physical leaf order.

The physical coverage is complete. Highest H uses its first table row. Second-position H has a blue upper row available with any Q. For third-position H, a blue Q uses the two blue leaves on opposite sides, while the red top Q uses the support consisting of Q, the intervening blue row, and H. Lowest H always has a leaf of color opposite Q available. Choosing a support does not remove the fourth row from the actual link or assert a physical symmetry.

This branch uses no auxiliary leaf's internal count, including O's count. An independent child analyst checked the physical coverage and lowest-H mixed-color branch as well; the reviewer personally checked the entire source table.

## Center E with a three-loop leaf

If O has two loops, the five loop-forced zeros in LO are distinct. Otherwise O has an ordinary pair and therefore the same necessary T or V mask used above. Red L has H-oriented mask B in either order; blue L above H has `\overline B`. Blue L below H would force the three diagonal zeros and still leave an H pair requirement uncovered, contradicting saturation.

The reviewer personally checked all twelve admissible orders and their complete witness sources. The six red-L orders split according to whether blue O is above or below H. The three blue-L/red-O orders and three blue-L/blue-O orders require L above H. These are all possibilities; a three-red support is unavailable. In the primary's L-to-O orientation:

* Red L with blue O above H has the three all-column zeros `D_-`. O above L adds I through L's loops; L above O adds `00,22` through selected same-column incidences.
* Red L with blue O below H has the forced cells `21,12`. L above O gives only `D_-∪{12}`; L below O gives `I∪{21,12}`. The witness `L_1H_2O_2` is old because H is the highest repeated-column vertex and both highest occupied-column colors are red.
* Blue L with red O has all-column zeros `D_+`. O above L adds I; otherwise selected same-column witnesses add `00,22`.
* Two blue leaves above H have loop zeros `D_+`. The triples `L_1O_0H_0` and `L_0O_2H_2` add `10,02` in either leaf order; their highest occupied-column colors are both blue.
* Blue L above H with blue O below has `D_+` and the same-column zeros `00,22`.

These calculations reproduce every table row. The proof correctly retains the two orders with only four forced zeros; it does not reuse the absent O loop from the earlier count-three/count-three theorem.

Those two orders require the complete alternating arrangements `H_R,X_B,L_R,O_B` or `L_R,X_B,H_R,O_B`. In the first, L's loops give LX zeros I. The universally selected H–X cells `00,22` and selected H–L cells `02,21` support `H_0X_0L_2` and `H_2X_2L_1`, adding LX zeros `20,12`. Both are permitted red repeated-column triples without final deletion. In the second, L's loops give `D_-`, while the universally selected same-column incidences at 0 and 2 support `L_0X_0H_0` and `L_2X_2H_2`, adding `00,22`. Each gives five distinct zeros. No X interior or OX-crossing condition is used in these final closures.

## Formal consequence and limit

Direct hand multiplication gives

\[
\begin{aligned}
C_3(6,3,2,2)^{\mathsf T}&=(-1,0,0,0)^{\mathsf T},\\
C_4(12,6,4,3)^{\mathsf T}&=(-1,0,0,0)^{\mathsf T},\\
C_5(30,15,10,6)^{\mathsf T}&=(-1,0,0,0)^{\mathsf T}.
\end{aligned}
\]

Their quadratic values are respectively `−6,−12,−30`, so all three formal matrices are noncopositive. The diagonal deficits correspond exactly to hub count four and leaf counts `(3,2,2)`, `(3,2,1)`, and `(3,2,0)`, with crossings six at the hub and five among leaves. The proved literal implication excludes every physical placement of these matrices.

The accepted result is a literal obstruction, not a general classification of all crossing sums at most thirty-three or all negative-entry graphs. It supplies the claimed star step for a separate forest analysis. No actual improving link, counterexample certificate, new computation, or resolution of the ordinary density problem follows from this review.
