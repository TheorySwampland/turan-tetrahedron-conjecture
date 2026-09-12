# Four-row first diagonal loss review

## Status and premise

Lacia independently read the complete [four-row first-loss note](row-first-loss-four.md), the full exploration entry, the preceding [low-diagonal theorem](row-low-diagonal.md), and the retained [unit-score result](row-link.md). The reviewed main-note SHA256, supplied by the lead, is `07877b38c2772e4f29903b47da0691d7a4e458536c7e29265afecc4365316c4b`. The mathematical review is PASS, with no outstanding blocker.

The theorem explicitly assumes unit score at most 79. Its optional extension to every actual legal link in this diagonal stratum correctly invokes the retained proof-checked bound 80: a count matrix with diagonal sum 15 has odd unit score, so the bound improves to 79. The retained result concerns the same fixed RBRB seed and unrestricted old-pair legality clauses, including repeated pairs. Reading that retained theorem does not constitute a new verification of its proof trace. No mathematical program, model import, enumeration program, native solver, or proof checker was executed; only this new review was written.

## Local reduction and graph coverage

Every cross count is at most six. The complement has diagonal two at the low row and one at the other rows. A count-six graph edge therefore means a complement entry of minus one, while every nonedge has a nonnegative entry.

The quantitative high-center implication is justified. An all-high wedge uses the universal saturated-star theorem. A wedge with one low leaf uses the exact `(3,4,4)` classification: the high-high count is six and a low-high count is six, so an endpoint count of at least five would be noncopositive and is excluded by the legal triple theorem. Thus its endpoint complement entry is at least one. This is stronger than merely knowing the triple is copositive, and the main note supplies the necessary argument.

No triangle is possible. On four vertices a triangle-free graph is bipartite. The complete whole-graph list is empty, one edge, two disjoint edges, a three-vertex path plus an isolated vertex, a four-vertex path, a three-leaf star, or a four-cycle. The degree argument in the main note proves this list without relying on a generated graph catalogue.

The ordinary component comparison is valid whenever every same-part pair has a high common neighbor. Alternating signed component vectors supply a positive semidefinite lower bound; an opposite-part nonedge creates only a nonnegative remainder because its actual complement entry is at least zero, whereas the signed square uses minus one. The low row contributes an additional diagonal square. Distinct components interact through nonnegative entries.

## Square certificate

Let x be the low-row mass. All displayed lower bounds expand correctly and cover every position of that row:

| Graph case | Nonnegative lower bound |
| --- | --- |
| Path `x-y-z-w`, low endpoint | `(x-y+z-w)²+x²` |
| Cycle `x-y-z-w-x` | `(x-y+z-w)²+x²` |
| Star with high center y | `(y-x-z-w)²+x²` |
| Three-vertex path with low center x | `(x-y)²+(x-z)²`, plus the isolated row's square |
| Path `y-x-z-w`, low internal vertex | `(x-y)²+(x-z+w)²` |
| Star with low center x and leaf pair yz having count at most four | `(x-y-z)²+(x-w)²` |

For the endpoint-low path, the same-part pairs xz and yw have high common neighbors. In the cycle, use high center y for xz and high center z for yw. For the high-centered star, all three leaf pairs share that high center. A bounded independent analytic subagent checked the cycle and high-centered star, including every nonedge.

The internal-low path is correctly separated from the signed-component argument. Its only positive mixed term required by the displayed square certificate is `2xw`, supplied by the high-centered wedge x-z-w. The two other nonedges need only be nonnegative. The low-centered three-vertex path similarly needs no stronger endpoint bound.

Only the low-centered three-leaf star uses the unit-score premise. Its score is `51+2T`, where T is the sum of its three leaf counts. Score at most 79 gives T at most 14. Since all three leaf counts are integers at most five, at least one is at most four; naming that pair yz yields the final square certificate. There is no additional exceptional graph case.

The formal aggregate with three center-leaf counts six and all leaf counts five has unit score 81 and complement value minus one at the all-one vector. It satisfies the preceding local graph constraints and correctly demonstrates why those constraints alone do not close the low-centered star. The note makes no claim that this aggregate is a legal link.

## Diagonal boundary

A minimal negative support has no count-five row, because deleting that coordinate cannot increase the quadratic form. On four rows with all counts at most four, the only diagonal-sum-15 pattern is `(3,4,4,4)`; the all-four pattern of sum 16 was already excluded. Thus the new conditional theorem gives diagonal sum at most 14 for a minimal negative four-row support. The retained unit bound and odd parity extend that statement to every actual legal link in the fixed seed.

The global necessary bound remains 15. At total 15, a remaining negative support must use three rows with sum ten and omit a row of count five. With each selected count at most four, the only selected multisets are `(2,4,4)` and `(3,3,4)`. Therefore the two stated remaining full diagonal multisets, `(5,4,4,2)` and `(5,4,3,3)`, are exhaustive necessary possibilities. Their realizability and improvement are not asserted.

The review confirms the distinction between the conditional hand proof, the optional retained computational premise, and the unresolved remainder. No encoded cutoff or new execution is authorized or reported by this mathematical note.
