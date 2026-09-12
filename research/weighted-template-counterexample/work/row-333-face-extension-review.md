# All-six count-three face review

## Decision and source

**PASS after one corrected block attribution.** The complete final [primary](row-333-face-extension.md), SHA-256 `51a6e34656a74ee79508d986e223efb33d1146a013f5de1adacc0361fb411151`, proves that no actual legal link on the fixed RBRB seed has an all-six face with internal counts `(3,3,3)`. The argument covers every physical three-row support and does not require an improvement or fourth-row assumption.

Lacia read the complete [ENTRY.md](../ENTRY.md), the complete primary before and after correction, the complete [crossing-sum-thirty-four formal classification](row-crossing-34-low.md), and the literal `present()` source as text. The classification has SHA-256 `10f1f554a7b15543bc0beb67428bec9e79e583c0c166678209c482f7751c77e0`; the [predicate source](row-link-model.py) has SHA-256 `2dd57647be2d0d5909e3b57ceb612ecda25eea78606e3fd2042702eef1762a17`. These hashes were checked against the retained bytes.

The reviewer personally derived and checked the local pair rules, usual-support contradiction, both exceptional phases, every cited cover conflict, and the six-type consequence. A separate child independently proved the RBB contradiction and checked the equal-loop two-row obstruction. This work used hand reasoning, source reading, metadata hashes, and writing this review only. No mathematical program, source import, AST processing, compilation, formula generation, enumeration program, native solver, proof checker, or historical replay was run.

## Local rule and internal type

For an ordinary pair `e_i={i,i+1}` in the upper row, the all-column triple gives the requirement at lower column `i−1`. The other necessary old triple repeats column `i+1` for an upper red row, or column i for an upper blue row. These give the two column requirements in the primary. If the pair is in the lower row, the corresponding requirements occur at those same upper singleton columns, hence at the stated rows of the crossing block. In particular, the upper-blue lower-pair rule is correctly based on rows `i,i−1`, irrespective of the lower row's color.

Every all-column witness is old directly. In the repeated-column witnesses, the predecessor or successor test agrees with the highest repeated-column color. When the ordinary pair is lower, its two distinct columns occupy the bottom two positions, so the final deletion condition is false. When the pair is upper, the two occupied-column highest colors agree, also preventing that deletion. Thus none of the necessary requirements uses a triple removed by `present()`.

The five loop rules likewise agree with the repeated-label clauses. The same-color cases use the allowed predecessor or successor; the opposite-color case uses a same-column triple whose first two row colors differ. Upper-loop zeros and lower-loop zeros occupy different cyclic-offset matchings, so their sets are disjoint for every ordered two-row color choice.

A count-three row has either three loops or one ordinary pair and one loop. In the three-loop case, its three distinct forced zeros together with any loop in the other count-three row give at least four zeros in their crossing block, contradicting count six. Hence every face row is Q. The within-row repeated-label clauses forbid the red loop at `i+1` and blue loop at i when `e_i` is selected, giving exactly the ordinary-pair alternatives in the primary's equation (2). This covers every count-three internal type without assuming a clone structure.

## Cover and phase reduction

For the usual supports, the nine column-sum-zero triples are exactly the six all-column triples and three same-column triples. The latter are old because the highest two row colors differ. On the exceptional RRB support, all nine column-sum-two triples are the allowed predecessor shapes with a red highest repeated-column row. Checking their three positions of the singleton also shows that the final deletion is absent.

For either cover, fixing any cross pair determines its third column uniquely. Thus the nine old triples partition all 27 cross pairs. Three crossing counts of six leave exactly nine missing pairs. Legality and that partition force exactly one missing pair in each cover triple; the proof never infers this equality for a deficient crossing sum.

The six loop-forced cover triples in both tables were checked directly from the oriented block rules. For bottom red versus bottom blue in a usual support, the C-loop zeros change blocks, but their two cover triples remain the same. The usual diagonal triples force `b≠c`; the collisions with A's two all-column triples force `b,c≠a+1`. Therefore `{b,c}={a,a−1}`. In RRB, equality of any pair of loop columns gives exactly the duplicate stated in the primary, so the loop columns are pairwise distinct.

Cyclic rotation normalizes A's loop to zero. It therefore leaves only the two usual phases and two exceptional phases in equation (6). Simultaneous color exchange and column reflection maps physical BRB support `123` to the already treated RBR order while preserving the final deletion condition. No physical rows are interchanged. Together, the usual supports `012,013,123` and exceptional support `023` exhaust the actual supports.

## Usual-support contradiction

For the equal-loop upper-red/lower-blue block, the initial zeros are `00,02`. Upper pair `e_1` requires two additional zeros in disjoint sets `{12,22}` and `{10,20}`; upper pair `e_0` requires the third zero in `{01,11}`. The lower-blue alternatives then require that same third zero in `{10,12}` or `{21,22}`. All relevant sets are disjoint as claimed. Thus the block cannot have only three zeros. This excludes RBB, where one lower blue loop must equal A's loop, and the RBR phase `(0,0,2)`.

For RBR phase `(0,2,0)`, direct loop rules give the three initial sets in equation (7). Lower pair B:`e_0` in AB requires new zero cells in rows one and two, within columns zero and one; neither existing cell supplies such a zero. Hence B has `e_1`.

In AC the upper and lower pair requirements intersect only as follows: `{01,11}∩{10,11}={11}` for `(A,C)=(e_0,e_0)`, and `{12,22}∩{21,22}={22}` for `(e_1,e_1)`. Both mixed choices have empty intersections. This verifies the complete two-entry AC table.

In BC, whose upper row is blue, C:`e_1` requires new zero cells in `{11,12}` and `{01,02}`. Neither is supplied by `20,00`, and the two sets are disjoint. Therefore C has `e_0`, forcing A:`e_0` and `AC_11=0`. Its remaining AB requirement is `01` or `11`. These cells belong respectively to old cover triples `012` and `111`, already missing `AC_02` and `AC_11`. Both alternatives contradict the exactly-one rule. Every usual case is therefore excluded.

## Exceptional-support contradiction

All three blocks on RRB have a red upper row. The initial zero sets in the primary were independently reconstructed from the loops. Because the two forced loop zeros in each block are distinct, each block has exactly one additional zero available.

For loop phase `(0,1,2)`, the ruled-out ordinary choices need additional zeros in these disjoint sets:

| Ruled-out choice | Block | Two further requirements |
| --- | --- | --- |
| A:`e_1` | AB | `{12,22}`, `{10,20}` |
| C:`e_0` | AC | `{10,11}`, `{20,21}` |
| B:`e_2` | BC | `{20,00}`, `{21,01}` |

None is met by that block's initial zeros. Thus the pair triple is exactly `(e_0,e_1,e_1)`, and the one remaining zero in each block has precisely the alternatives in equation (9). `AB_21` would duplicate `AC_22` in cover `212`, forcing `AB_22`. `AC_01` would duplicate `AB_01` in cover `011`, forcing `AC_11`. The two BC alternatives then duplicate `AC_11` in `101` or `AC_02` in `002`. All cited triples have column sum two, and all cited missing cells belong to their stated blocks.

For loop phase `(0,2,1)`, the corresponding rejected choices are:

| Ruled-out choice | Block | Two further requirements |
| --- | --- | --- |
| B:`e_0` | AB | `{10,11}`, `{20,21}` |
| A:`e_1` | AC | `{12,22}`, `{10,20}` |
| C:`e_2` | BC | `{02,00}`, `{12,10}` |

Again neither requirement is initially met. The pairs are therefore `(e_0,e_2,e_0)`, with exactly the remaining alternatives in equation (11). `AB_01` duplicates initial `BC_11` in cover `011`, forcing `AB_11`. `AC_21` duplicates initial `BC_21` in `221`, forcing `AC_20`. Finally, `BC_20` duplicates `AB_02` in `020`, while `BC_00` duplicates `AC_20` in `200`. These exclude every remaining choice.

The initial primary accidentally attributed the other zero in the phase `(0,2,1)` cover `011` to `AC_11`. That cell belongs to cover `101`; the correct initial zero in `011` is `BC_11`. The reviewer identified this block attribution, and the author corrected it before acceptance. The corrected final source was read in full. The contradiction and case classification require no further change.

## Consequence and limit

The proof excludes the face itself using literal pair legality and an exact cover. It therefore excludes every fourth-row extension of such a face, including external crossing sum sixteen. It does not assert that every aggregate singular equality face is a clone or derive literal impossibility from copositivity alone.

The referenced formal list has three one-block-four types `(2,2;2,s)`, `s=3,4,5`, whose `012` face has deficits `(2,2,2)` and all crossings six. It also has three adjacent-five types `(2,q,2,2)`, `q=3,4,5`, whose `023` face has the same properties. Deficits two mean internal counts three. Each type has twelve distinct placements in that list; the two different crossing patterns cannot overlap. Hence the stated exclusion of six types and 72 placements follows. Their respective outside columns are indeed `(6,6,4)` and `(6,5,5)`.

The theorem is unconditional for actual legal links on the fixed seed and covers every physical placement. The remaining formal types and the ordinary strict-density objective require further work. No native result, complete route closure, candidate certificate, or new execution allocation is claimed.
