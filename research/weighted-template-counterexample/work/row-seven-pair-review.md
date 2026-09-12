# Count-seven endpoint review

## Verdict

**PASS** for the complete [count-seven endpoint note](row-seven-pair.md), frozen at SHA-256 `5fe90d1892773a114a23d8d3b71aef6c91627e0b558d0ed9e3e8a7afe2c58a7a`.

For every actual legal link on the ordered RBRB seed, a crossing block with count seven and endpoint diagonal sum four makes every containing triangle's crossing sum at most seventeen. The statement has no premise on the third diagonal or either remaining crossing count. Together with retained proper-support copositivity, it proves that an improving four-row link must have endpoint diagonal sum at most three at every count-seven block.

Lacia read the full [entry](../ENTRY.md), complete primary note, complete [joint pair and triangle geometry](row-count-geometry.md), and literal [model source](row-link-model.py) as text. Lacia also read the retained [proper-support closure](row-triple-closure.md) and its [review](row-triple-closure-review.md), checked the weighted implication against their stated scope, and read the [earlier formal target](row-large-cross-four.md) for the final target comparison. An additional bounded hand reviewer independently checked every same-color phase and third-row placement, including explicit transposed chains, and returned PASS. The review below includes Lacia's separate check of the complete argument. No mathematical program, source import, enumeration, model generation, solver, proof checker, or historical arithmetic replay was executed. Source hashing was file metadata inspection only. Only this new review was written.

## Complete two-row classification

Reflection of columns accompanied by color exchange preserves the full predicate, including the final deletion condition: it exchanges the occupied left and right columns while also exchanging their colors. Rotation also preserves it. Thus making the actual upper endpoint red and rotating the unique ordinary pair to `01` uses no physical row permutation.

With exactly two missing crossing cells, the retained joint pair argument permits at most one ordinary internal pair across both endpoints. Two pairs in one row would require missing cells in all three matrix columns or rows. A pair in each endpoint would require the two missing cells to satisfy incompatible row and column requirements. Each selected endpoint loop forces a distinct cell: upper red loops have column-minus-row offset `−1`, lower red loops have offset `+1`, and lower blue loops are diagonal. Thus at most two loops are possible in total.

The claimed sufficiency of the two-row classification holds, not merely its necessity. If there is no selected ordinary pair, every old triple with two distinct labels in one endpoint row contains an absent internal ordinary pair. The remaining possibly restrictive triples have a repeated label. Upper loops give exactly `M_i,i−1=0`. For a lower red loop, the only old cross-row repeated-label triple gives `M_j−1,j=0`. For a lower blue loop, the same-column triple gives `M_j,j=0`; the otherwise color-permitted successor singleton is removed by the final blue-left/red-right exception because the bottom two labels coincide. All-same-label triples are absent. Therefore any two-zero set and any subset of its available endpoint loops is legal on the induced system under the no-ordinary-pair premise.

For an upper ordinary pair `01`, precisely `U0 U1 L1` and `U0 U1 L2` require crossing zeros. The remaining cross-row triple `U0 U1 L0` is absent by the red successor prohibition. For a lower ordinary pair `01`, precisely `U1 L0 L1` and `U2 L0 L1` require zeros; `U0 L0 L1` is absent by the same prohibition. The all-column witnesses are immediately old. The two repeated-column witnesses have a red highest repeated-column vertex and predecessor singleton, and their deletion exception is absent. These are exactly the two constraints producing each four-pattern list in the primary table.

Internally, red pair `01` forbids loop 1, while blue pair `01` forbids loop 0. Applying these rules and the crossing loop rules reproduces every available-loop entry of the eight-row table. Any remaining old triple either has an absent ordinary pair or is one of the checked internal, crossing ordinary-pair, or repeated-label clauses. Thus arbitrary subsets of the displayed loops are sufficient under the unique-ordinary-pair premise. No extension to a third row is inferred.

An endpoint diagonal sum of four requires the single ordinary pair, contributing two, and exactly two loops. Precisely four RR patterns and three RB patterns in the table have two available loops. Their zero sets, loop locations, ordinary-pair locations, and diagonal splits agree with all seven maximal phases in the primary. In particular there is no missing no-ordinary-pair phase or fourth opposite-color phase.

## Saturated cover

The crossing-sum upper bound eighteen applies to every three-row restriction of RBRB. If the highest two colors differ, the column-sum-zero cover consists of the six all-column triples and three same-column triples. These are all old, and a specified pair determines its third column uniquely. If the order is RRB, each predecessor-cover triple has a red highest repeated-column vertex and a predecessor singleton. A red singleton prevents the exceptional color orientation; a blue singleton is bottommost and has a different column from the preceding vertex. Hence deletion removes none of these triples. A same-column pair determines the predecessor third column, and a different-column pair determines the repeated third column, proving the partition of all crossing cells directly.

If the crossing sum is eighteen, exactly nine of the twenty-seven crossing cells are missing. The nine disjoint cover triples each need at least one missing cell, so every one has exactly one. Consequently a missing M cell forces both of its other cover incidences to be selected, while a selected M cell and one missing incidence force the other incidence to be selected. Every saturation deduction in the primary uses this precise rule. Excluding eighteen therefore proves seventeen by integrality, without separately constraining either of the other crossing counts.

## Same-color endpoint

After normalization, the endpoints are red and the third row is blue. Lacia checked the four displayed outside-placement chains for phases I and II. Each initial zero belongs to the stated cover triple, each later zero follows from the named loop or ordinary pair, and the final M entry is selected. The below-third final witnesses use all columns. The above-third final witnesses have blue highest repeated-column vertex C and successor singleton, with different bottom columns, so the deletion exception is absent. The internal ordinary-pair witness `C0 A0 A1` has the same permitted blue successor configuration and different bottom columns.

The claimed restricted endpoint transposition is valid for the full induced predicate when the differently colored row lies outside the two equal-color endpoints. Triples using only the red endpoints depend on colors and columns, with no blue deletion exception. Triples using C and just one endpoint preserve their relative order. For triples using all three rows, the relevant highest colors are unchanged. With C above, equality of the bottom two columns is symmetric in the endpoints. With C below, an exceptional blue-left/red-right orientation would require C to be the singleton, making bottom-column equality impossible. This proves the needed restricted invariance and does not assert arbitrary seed-row permutation symmetry.

The four transposed chains also check directly:

| Actual order and phase | Forced chain | Final old triple |
| --- | --- | --- |
| A,B,C; III | `A2 B0 C0` gives `X20=1`; loop A1 gives `X10=0`; `A1 B1 C0` gives `Y10=1` | `A2 B1 C0` |
| A,B,C; IV | `A2 B1 C2` gives `Y12=1`; pair B01 gives `Y02=0`; `A0 B0 C2` gives `X02=1` | `A0 B1 C2` |
| C,A,B; III | `C1 A2 B0` gives `X21=1`; loop A1 gives `X11=0`; the same-column cover gives `Y11=1` | `C1 A2 B1` |
| C,A,B; IV | `C0 A2 B1` gives `Y10=1`; pair B01 gives `Y00=0`; the same-column cover gives `X00=1` | `C0 A0 B1` |

For the between placement A red, C blue, B red, summing the three saturated cover equations at fixed C-column proves equation (5). The four required counts are respectively `4,3,3,4`: these follow from the displayed endpoint zero sets on the line `i+k=−j`. The claimed upper bounds `3,2,2,3` follow respectively from two disjoint forbidden pairs and one free indicator, a five-cycle, two disjoint forbidden pairs after two forced zeros, and a four-vertex path plus one free indicator.

Every constraint has the stated old-triple witness and a selected endpoint pair. The all-column witnesses are immediate. The red predecessor witnesses spanning three rows have different bottom columns. The witness `A0 A1 C1` has equal bottom columns, but both occupied-column highest colors are red, so its deletion exception is absent. The phase-IV witness `A0 C0 B0` is old because its highest two colors differ. The other internal witness `C0 B0 B1` has blue highest repeated-column vertex, successor singleton, and different bottom columns. All loop zeros are valid in their actual upper or lower positions. Thus all four RR phases are excluded in each of the three placements.

## Opposite-color endpoint

The primary covers all six combinations of third-row position and color after normalizing the actual upper endpoint red and lower endpoint blue. Lacia checked all forced incidences independently.

| Third-row case | Checked contradiction in phase I | Checked contradiction in phase II | Checked contradiction in phase III |
| --- | --- | --- | --- |
| T below L, either color; or blue T between U and L | Loops give two missing incidences in cover `U0 L1 T2` | `M10=0` forces `Y02=1`; L01 forces `Y12=0`; the cover forces `X02=1`; `U0 L0 T2` is fully selected | `M11=0` forces `X11=1`; loop U2 and the cover give `Y01=1`; `U1 L0 T1` is fully selected |
| Red T between the endpoints or above U | The covers of `M02=0,M11=0` give `Y20=X10=1`; all-column `U1 L2 T0` is fully selected | The cover gives `Y01=1`; L01 forces `Y11=0`, then `X01=1`; loop U2 gives `X21=0`, then `Y21=1`; all-column `U0 L2 T1` is fully selected | Loops L1 and U2 give `Y11=X21=0`; their covers give `X01=Y21=1`; all-column `U0 L2 T1` is fully selected |
| Blue T above U | The two endpoint zeros force `Y21=X11=1`; `T1 U1 L2` is fully selected | `M21=0` gives `Y10=1`; L01 forces `Y00=0`; the same-column cover gives `X00=1`; `T0 U0 L1` is fully selected | The same phase-II chain applies |

In the first group, upper endpoint loops give `X_i,i−1=0`; lower blue endpoint loops give `Y_j,j+1=0` whether T is below L or is a blue row above L. The phase-II ordinary-pair witness uses all columns. The two final extra triples have red highest repeated-column vertex in U and predecessor singleton. Their bottom columns differ in both actual row orders, preventing the deletion exception even when the occupied-column colors have its orientation.

In the red-third group, the predecessor cover gives exactly the piecewise third-column formula (6). This can be checked from whether the two M indices agree or which is the successor. The red-red endpoint loop rule is valid with T on either side of U. The blue lower loop has its same-column forced zero against the red row above. The witness `T1 L0 L1` has red highest repeated-column vertex and predecessor singleton; its bottom columns differ. Every final witness uses all columns. Symmetry of this specified cover in the two red positions suffices; no general physical-row symmetry is used.

In the blue-above group, the ordinary-pair witness `T0 L0 L1` and both final witnesses have blue highest repeated-column vertex and successor singleton. Both occupied-column highest vertices are blue, so deletion cannot occur. All final endpoint M entries are selected in their respective phases. None of these six cases uses an internal edge of T. This completes the unrestricted-third proof.

## Weighted consequence and scope

At a count-seven block, the existing endpoint inequalities give `a_r,a_s≤3`, so `d_r,d_s≥2` and `c_rs=−2`. If the endpoint diagonal sum is four, the new theorem gives `b_rt+b_st≤10` at each outside row, hence `c_rt+c_st≥0`. Therefore `Ch≥0` for `h=e_r+e_s`, including its endpoint coordinates `d_r−2,d_s−2`.

For arbitrary nonnegative x, the choice `m=min(x_r,x_s)` and `u=x−mh` leaves u nonnegative with a zero endpoint coordinate. Retained proper-support copositivity gives `uᵀCu≥0`. Since u, h, m, and Ch are nonnegative, the exact expansion

\[
x^{\mathsf T}Cx=u^{\mathsf T}Cu+2m\,u^{\mathsf T}Ch+m^2h^{\mathsf T}Ch\ge0
\]

is valid, including `m=0`. In fact `hᵀCh=2` under the endpoint-sum premise, although its nonnegativity alone suffices. Thus an actual link with this endpoint configuration cannot improve at any nonnegative four-row mass. Combining this exclusion with the universal count-seven endpoint bound at most four and integrality gives the improvement-only bound at most three.

The contraction invokes only the established proper-support portion of the retained closure. Its distinct four-row diagonal-loss conclusions, unit-score maximum, score-eighty theorem, determinant filters, and any simultaneous triangle saturation are unnecessary here. The proof neither excludes every legal count-seven link nor claims that endpoint sums below four extend to improving links.

The [earlier formal target](row-large-cross-four.md) has a count-seven block on displayed indices 23 with endpoint counts three and one, and its retained statement gives crossing sum eighteen on every triangle. The new legality theorem already excludes an actual realization of that matrix in every physical coordinate assignment, even before applying contraction. This comparison uses its stated count pattern; no old determinant, cofactor, extension arithmetic, or retained finite proof is replayed. The earlier finite proof remains a separate execution record. No actual strict-density construction or general Turán theorem follows.

## Source pin

The final primary digest above was checked as metadata. The following retained source digests were likewise inspected:

| Source | SHA-256 |
| --- | --- |
| [Joint pair and triangle geometry](row-count-geometry.md) | `1e89fa32c3a1c9ec2db0c1ff499108f99a3af5e329eb2d74c39dd81e6ee91547` |
| [Literal model source](row-link-model.py) | `2dd57647be2d0d5909e3b57ceb612ecda25eea78606e3fd2042702eef1762a17` |
| [Proper-support closure](row-triple-closure.md) | `a679369b2a48d31491eba0410831a56bfcf1f85696d015835973b33a244c982d` |
