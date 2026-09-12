# Independent review of ordinary-pair capacity

## Decision and source

**PASS.** Lacia independently read the complete final [primary proof](row-cycle-pair-tradeoff.md), SHA-256 `f48742c6f612856ab7f33bfc8f84a3ca65fd3a3b54317541637a459964b1043e`. The unconditional availability theorem, weighted covering certificate, direct diagonal envelopes, positive face gap, and exact isolated pair controls are sound. No mathematical blocker remains.

The review used source reading, hand reasoning, and file metadata only. No mathematical program, import, enumeration execution, formula generation, compilation, native solver, proof checker, candidate reception, or historical replay was performed. Lacia read the full [entry](../ENTRY.md), current [structural report](../output/row-structural-extension-report.md), actual `present()` and `pair_data()` definitions in the [literal model](row-link-model.py), and the complete accepted [224](row-two-two-four-face.md), [043](row-boundary-face.md), and [333](row-333-face-extension.md) primary proofs. The local factorization and optimizer conventions were checked against the retained proofs. A bounded independent hand analyst separately checked the reciprocal arithmetic and its scope.

The literal model retains SHA-256 `2dd57647be2d0d5909e3b57ceb612ecda25eea78606e3fd2042702eef1762a17`. All six direct primary/review pins in the primary's premise table match their files:

| Premise | Primary SHA-256 | Review SHA-256 |
| --- | --- | --- |
| 043 | `f44f9e9d050ec85ee1c4b72350e11c4c17c3a4bcbd3151c085739cc80b14fe9c` | `0dee71a9848e4e6f3b7ec4bd9053164d49ae3f4bc4767e0d6e93248b653ca062` |
| 224 | `1d76487e0fdb9dcb97c09cd20a3197e3b5da8d7452ea8e2736f88f8da3823482` | `a383e2965a5ecaf82da4545920dc7838954b373761ccecd26f4fc6d463b44009` |
| 333 | `51a6e34656a74ee79508d986e223efb33d1146a013f5de1adacc0361fb411151` | `a949967fbe1b8006d39b22cd18019784be669c14c1430a2b7e9e4cd76886636b` |

## Literal availability

Availability uses the exact crossing bits and complete two-row old-edge clauses, including repeated labels and the final color deletion. It does not assert simultaneous selection of three ordinary pairs. The within-row clauses permit up to two available ordinary pairs with all loops omitted, and factorization permits those choices independently in different rows. Restricting availability further through the fourth row preserves the claimed downwards-closed capacity family.

For three individually available ordinary pairs, the six incident zero obligations and a budget of three zeros force the unique center-first permutation `Z_+` when the physically upper endpoint is red. Transposition gives the same center-first permutation when the center is lower; color exchange with column reflection gives `Z_-` for an upper blue endpoint. No physical row permutation is used.

The nine covering triples partition the crossing pairs, so an all-six triangle requires exactly one zero in each cover triple. The exceptional RRB support gives two `Z_+` incident masks for every center and a double zero in a predecessor-cover triple. In the usual normalized supports, a middle or bottom center gives opposite offset permutations and a double zero in an all-column cover triple. A highest red center instead has two `Z_+` masks. Its six all-column cover triples force every off-diagonal leaf pair selected, making `E_1 X_0 Y_1` illegal: the repeated-column highest position is red, the singleton is its predecessor, and the two bottom columns differ. Reflection supplies physical BRB. These cases exhaust the positions and prove `p_i≤2`.

The strengthened Type E implication was checked against every catalogue and table in the full accepted 224 proof. The unrestricted leaf X keeps all four necessary masks throughout. Each of the seven rows of the new witness table uses only the two selected E-incident crossing pairs and forces four distinct leaf zeros. The two middle red-upper tables use the stated loop-free tuples, including `221` and `122`; neither needs a loop or ordinary pair in X. The same-column, predecessor, successor, and final-deletion explanations agree with the actual predicate for both leaf orders. Thus equation (8) has the asserted unrestricted X scope.

Selecting two available ordinary pairs at E and one at an available neighbor O, with all other internal bits absent, is legal by factorization. Equation (8) then contradicts the third crossing being six. This proves `p_E=2` forces both neighbor availability counts zero, rather than merely imposing a condition on a previously selected mask.

## Weighted certificate and face gap

The capacity shapes give the support value `max(2w_max,∑w_i)` for nonnegative weights. The primary correctly states exactness for the abstract capacity relaxation, without asserting actual attainment. Both explicit edge-cover constructions are feasible, and the largest-vertex and summed-vertex constraints give the matching lower bounds on their cost.

Equation (12) also holds when several triangles overlap. Put `c_i=∑_{e∋i}λ_e`. Then `w_i≤c_i+(w_i−c_i)_+`; multiply by `m_i≥0`, use each triangle-supported pair bound on the first sum, and use `m_i≤2` on the residual. This gives exactly the displayed right side. Edges outside the union of all-six triangles receive no capacity-two premise.

The final proof of the diagonal envelopes is independent of proper-principal copositivity. The unconditional pair bound gives `a_i≤4`. Two count-four P rows force four loop zeros in their mutual crossing-six block. If either count-four row is E, equation (8) excludes a second count-four row using its selected ordinary pair and the third all-six row. Thus at most one count-four row exists.

A count-four row cannot coexist with a count-three row: deleting the third row's internal choices preserves legality and gives the forbidden 043 face. The remaining two counts are at most two, and 224 rules out equality at both. This gives the sorted envelope `(4,2,1)`. Without a count-four row, the 333 exclusion gives envelope `(3,3,2)`. Every deletion leaves crossings and physical row order unchanged.

For `β_i=6−a_i`, these envelopes give reciprocal sums at most `19/20` and `11/12`, respectively. Weighted Cauchy therefore proves `q_C≥S_T²/19`. Since the reciprocal sum is strictly below one, it also proves positive definiteness on arbitrary real vectors; this stronger conclusion is valid for the actual all-six matrix. The internal-sum bound eight and uniform score bound 44 follow from the same envelopes.

The separate reciprocal hand check found exactly the equality types `236`, `244`, and `333` for integral β between two and six. Under strict reciprocal sum below one, the largest value is `19/20` at `245`; without a two it is `11/12` at `334`. This agrees with the direct envelope proof. The formal sharpness assertion does not claim literal realization or optimality over actual links.

## Isolated control and scope

For the crossing-six example, the upper P row's loops require `02,21`, and its ordinary pair uses the remaining zero `11`. The lower E row's two ordinary pairs have their requirements met by `11,21` and `21,02`. Both lower colors work. The within-row clauses hold, giving three selected ordinary pairs across this actual isolated edge.

For the crossing-five example, the four zeros `02,11,20,22` meet all four ordinary-pair requirement pairs and the upper loop requirement. A lower red loop zero requires `20`; a lower blue loop two requires `22`. For the latter, the possible extra two-column successor triple is removed by the actual final deletion: its highest left column is blue, highest right column red, and bottom positions share the lower loop's column. Thus no unlisted loop restriction invalidates the example. The selected loops are compatible with both ordinary pairs, and the third ordinary pair is absent in each row. These ordinary and loop clauses exhaust two-row legality. Setting all other link pairs absent gives an actual legal four-row embedding.

The second example has `a_U=a_V=b_UV=5`, so its score is exactly `5(x+y)²` on its active rows. It supplies equality at a single pair, not an improving link. Neither isolated example realizes an entire chordless cycle, and the primary does not claim otherwise.

The final note is an unconditional theorem about actual all-six faces and exact crossing-dependent availability. It supplies neither a complete four-row cyclic exclusion nor an actual template above `5/9`. It retains homogeneous within-row masses, the fixed RBRB seed, one added label, and omission of `xxi` and `xxx`; the full ordinary counterexample objective remains open.
