# Two-two-four row face review

## Verdict

**PASS.** Lacia independently read the complete [entry](../ENTRY.md), every section and witness table of the [primary note](row-two-two-four-face.md), the literal `present()` predicate in [row-link-model.py](row-link-model.py), the complete [one-two-three-four note](row-one-two-three-four.md), and the complete [three-three-four note](row-three-three-four.md). The final correction to the elementary pair-rule explanation was read and checked before freezing this review. A separate read-only hand audit independently confirmed the P catalogue and all twelve physical support/center choices; Lacia checked every final P and E witness.

The accepted implication is

\[
a_H=4,\qquad a_X=a_Y=2,\qquad b_{HX}=b_{HY}=6
\quad\Longrightarrow\quad b_{XY}\le5.
\]

This was a hand review with source reading and file hashes only. No mathematical program, import, enumeration execution, formula generation, native solver, proof checker, or historical replay was performed. Only this new review was written.

## Literal predicate and internal type

The primary retains both initial color cases and the final deletion condition. Repeated positions remain repeated positions when identifying the highest two or bottom two entries. Its clause `L_ij L_ik L_jk=0` agrees with the literal model, including the reduction to `L_ii L_ij=0` for an old edge `(i,i,j)`. Omitting repeated-new-label edges keeps multisets with at least two new labels blocked and does not remove any old-triple constraint used here.

The elementary ordinary-pair zero conditions are correct for either lower color. In the repeated-column witness for an upper ordinary pair, both occupied-column highest positions are red after normalizing the upper row. For a lower ordinary pair, those colors need not both be red; the correct reason that the final deletion fails is that the bottom two positions have different columns. The final primary states this distinction correctly. The upper-loop predecessor witness also has different bottom columns; the lower-red loop witness has red occupied-column highest positions; the lower-blue loop witness is a same-column old edge with differently colored highest two positions.

Distinct loops in opposite endpoints force different cells because their cyclic offsets are disjoint. Thus two loops at each endpoint force four zeros. The internal count convention and within-row clauses then give exactly the two count-four types P and E, and exactly the two count-two types: two loops or one ordinary pair. No leaf loop is inferred from the presence of an ordinary pair.

Column rotation and simultaneous column reflection/color exchange preserve the complete predicate, including the final deletion. They preserve physical row order. Every three-row restriction of RBRB is nonmonochromatic, so normalizing the count-four row red leads to the ordered cases used in the primary.

## Type P

The incident count-six catalogue is complete. P's loops eliminate a two-loop leaf. For an ordinary leaf in a normal position, the loop-forced zeros and P's ordinary-pair requirement give exactly N or Z. Applying the leaf's pair requirement leaves `e_0,e_1` under N and only `e_1` under Z. A blue leaf above P instead has two diagonal zeros and must use the inverse mask I with pair `e_2`. This inverse case cannot be silently replaced by a normal phase.

The normal-phase four-corner table remains valid with count-two leaves: its selected P-incident cells depend only on N/Z and use no leaf loop. Every listed triple is an old edge under its actual ordered colors. The same-column triples have differently colored highest two rows; the all-column triples are immediate; the remaining red-predecessor triples have red occupied-column highest positions. All four corner zeros are distinct.

For two inverse leaves, the four all-column triples have both P-incident cells selected under I and force `01,10,12,21` in the leaf block. The argument uses no repeated-column or loop condition.

For one inverse leaf X and a normal N leaf Y, the three all-column witnesses force Y-to-X zeros `01,12,20`. If Y is above X, it is red and the old triple `Y_0 X_0 X_2` requires a further zero in `00,02`. If X is above Y, the selected Y pair requires a zero in `00,10` for `e_0`, or in `11,21` for `e_1`. Every alternative is outside the three initial zeros. The repeated-column highest color and permitted singleton direction are correct in each case; the bottom columns differ, preventing the final deletion.

For one inverse leaf X and a normal Z leaf Y, the first two all-column triples force `01,20`. The same-column triple at column one is also old in each of the four displayed relative orders: its highest two rows have different colors. Both P-incident column-one pairs are selected, so `11` is a third zero. When Y is above X, `Y_1 Y_2 X_2` adds `12` or `22`; when X is above Y, the all-column triple `X_2 X_0 Y_1` adds `12` or `10`. These alternatives are disjoint from `01,20,11`. The first additional witness has red occupied-column highest positions and survives the final deletion.

The physical placement audit gives the following complete partition; row numbers are the actual RBRB row numbers, not a relabeling of the seed.

| Three-row support | Normal P position | One inverse leaf | Two inverse leaves |
| --- | --- | --- | --- |
| 012 | 0 | 1, 2 | None |
| 013 | 0 | 1, 3 | None |
| 023 | 0, 2 | None | 3 |
| 123 | 1 | 2, 3 | None |

These are five normal placements, six with one inverse phase, and one with two inverse phases. The corresponding nine normalized ordered color cases are all present in the proof. Thus the P argument covers every support and every location of its count-four row without assuming a row permutation symmetry.

## Type E

If both leaves consist of two loops, their mutual block immediately has four distinct zeros. Otherwise an ordinary leaf O exists, and the catalogue correctly permits the other leaf L to range over its entire four-mask set. This overestimate cannot discard a feasible case.

E's two ordinary pairs restrict a normal block to the three-zero masks A/B/K/T. Checking the ordinary leaf requirement against those four masks leaves only T with `e_0`. For a blue upper leaf, the reflected masks are exactly `\overline A,\overline B,K,V`, and an ordinary leaf must use V with `e_1`. The common selected cells are respectively `00,02,21,22` and `00,01,20,22`, as stated. This derivation does not retain a loop from a count-three Q phase.

Every E witness was checked both for its selected incident cells and for old-edge presence in the actual physical order:

| E position and color case | Checked consequence |
| --- | --- |
| Highest | The four tuples use T for O and common selected cells for L, forcing `12,21,20,02`. Each repeated-column witness has E highest and different bottom columns. |
| Middle, upper leaf blue | The two same-column and two all-column triples work for the entire reflected upper catalogue and normal lower catalogue, forcing `00,22,01,12`. |
| Middle, upper leaf red, U ordinary | The tuples `102,221,200,002` force `12,21,20,02` with U phase T and any normal D mask. |
| Middle, upper leaf red, D ordinary | The tuples `002,200,201,122` force `02,20,21,12` with D phase T and any normal U mask. |
| Lowest, mixed leaf colors | Both displayed tables use two same-column triples with differently colored highest two rows and two all-column triples. Their incident pairs are selected for either physical leaf order. |
| Lowest, both leaves blue | The four repeated-column witnesses have a blue highest repeated-column position and successor singleton. Both occupied-column highest positions are blue in either leaf order, so the final deletion does not occur. |

The two middle red/blue tables are essential after removing a Q loop. In `221`, E-to-U cell `22` is selected under T and E-to-D cell `21` is common to every normal mask. In `122`, E-to-U cell `21` is common and E-to-D cell `22` is selected under T. These give the stated leaf zeros without any loop. The old-edge checks are also correct: `221` has different bottom columns, while `122` has red occupied-column highest positions. The other repeated-column tuples `200` and `002` use, respectively, red occupied-column highest positions and different bottom columns.

E highest, E in the middle with either possible upper color, and E lowest with every nonmonochromatic leaf-color choice exhaust all normalized physical cases. The tables need no assumption about which leaf is higher unless that order is explicitly used.

## Consequence and scope

Every P or E branch forces at least four distinct missing cells in the leaf block while assuming only the two incident cross counts are six. Thus the proof establishes the stronger implication `b_XY≤5`, rather than merely a contradiction after assuming `b_XY=6`.

The formal all-six `224` matrix is correctly identified as positive semidefinite:

\[
3x^2+3y^2+z^2-2xy-2xz-2yz
=(z-x-y)^2+2(x-y)^2.
\]

Its nonnegative null ray is `(1,1,2)`. The new result excludes actual realization of this formal equality face; it does not produce a negative quadratic direction. It applies to all four physical supports, requires no unit-score premise or four-row saturation result, and does not exclude arbitrary links with diagonal multiset `224` and other incident crossing counts. Any four-row exact target containing this precise face is excluded by restriction, with no additional realization run.

No blocker remains in the final primary. The broader ordinary counterexample objective remains open.

## Pin

| Reviewed artifact | SHA-256 |
| --- | --- |
| [Final primary](row-two-two-four-face.md) | `1d76487e0fdb9dcb97c09cd20a3197e3b5da8d7452ea8e2736f88f8da3823482` |
| [Literal old-edge source](row-link-model.py) | `2dd57647be2d0d5909e3b57ceb612ecda25eea78606e3fd2042702eef1762a17` |
| [One-two-three-four catalogue source](row-one-two-three-four.md) | `3263958986d03364c413a8e4d412dbe8966cab25d92666fcc8df031bc16854f3` |
| [Three-three-four normal-P source](row-three-three-four.md) | `17b71fe28bd5df3c3e56dd11d4d8fd09ab06cf2d36c7cd72e6a93d69bde5c38a` |
