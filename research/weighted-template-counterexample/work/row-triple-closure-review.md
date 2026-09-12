# Complete three-row closure review

## Verdict

**PASS** for the complete [three-row closure note](row-triple-closure.md), frozen at SHA-256 `a679369b2a48d31491eba0410831a56bfcf1f85696d015835973b33a244c982d`. Its proper-support conclusion, six unconditional score inequalities, four-row improvement bound, and application of the determinant/cofactor criterion follow from the stated constituent results.

Lacia read the full [entry](../ENTRY.md), the complete assembly, the complete [deficit classification](row-triple-deficit.md) and [review](row-triple-deficit-review.md), both newest literal proof/review pairs, and the complete [four-support criterion](row-four-support.md) and [review](row-four-support-review.md). The earlier literal exclusions and diagonal-loss proofs were already fully read in the preceding hand reviews. A separate bounded hand reviewer independently checked the new literal exclusions' saturation reductions and physical-order coverage, returning PASS. No mathematical program, model import, enumeration, solver, proof checker, or arithmetic replay was executed. Only this new review was written.

## Proper-support completeness

The pair bounds give `a_i≤5` and `a_i+b_ij≤10` at either endpoint. They imply nonnegative single-coordinate deficits and copositive pairs. If a triple contains a count-five row, every incident deficit coefficient is nonnegative, so deleting that coordinate leaves a copositive pair. This handles the boundary outside the classification's `a_i≤4` domain without adding an edge or changing the link.

For the remaining triples, all classification hypotheses apply: integer counts, both endpoint bounds, the cross-sum bound eighteen on every RBRB support, and the joint implication at cross count seven. The explicit large-cross-count argument includes counts seven, eight, and nine. At smaller counts, its two-negative-edge and three-negative-edge cases leave exactly the two displayed families. Every case has a matching literal exclusion:

| Classified branch | Accepted literal coverage |
| --- | --- |
| I, `k=4` | [Universal count-four star](row-star-frontier.md), every center and support |
| I, `k=3` | [First low diagonal](row-low-diagonal.md), both dangerous cross patterns |
| I, `k=2` | [Two-four-four](row-two-four-four.md), both dangerous cross patterns |
| I, `k=0,1` | [Zero-or-one and two count-four rows](row-zero-one-four-four.md), either saturated P/E endpoint as high center |
| II, `ℓ=3` | [Three-three-four](row-three-three-four.md), all-cross-six obstruction |
| II, `ℓ=1,2` | [One-two-three-four](row-one-two-three-four.md), all-cross-six obstruction |

The zero-or-one proof supplies both local implications around the saturated P/E pair, so it covers either location of the second cross count six. Neither implication assumes an internal selected edge of the low row. Its eight normal and four inverse normalized orders cover all relevant placements.

The one-two-three-four proof separately handles type P, count-three type L, and type E with Q. It retains both possible count-two internal types: two loops are excluded where their distinct forced zeros suffice and remain covered by the E masks elsewhere. The inverse-color phases above P and every E position are included. The use of a positive low count in the middle-E case correctly restricts the blue lower low row to the stated masks.

The physical supports are `012`, `013`, `023`, and `123`, with colors RBR, RBB, RRB, and BRB. All are nonmonochromatic. The literal arguments preserve physical order through rotations, reflection with color exchange, and changes of block orientation; they do not assume arbitrary physical row permutations. Aggregate renaming therefore leaves no unproved placement or monochromatic case in this application.

## Score inequality and four-row consequence

Once every proper restriction is copositive, evaluation at all six permutations of `(6,5,2)` gives the displayed coefficients `36,25,4,60,24,20` and right side `5·13²=845`. The inequality also holds in count-five cases by their separate copositivity proof. Its scope is every actual legal three-row restriction, rather than only matrices with counts at most four. The final assembly removes the draft's undocumented numerical count of a possible test campaign.

A negative nonnegative vector must now have all four coordinates positive. A count-five coordinate could be removed without increasing the form, contradicting proper-support copositivity; hence every count is at most four. The complete list of larger diagonal sums is `4444`, `3444`, `2444`, and `3344`. Their cited four-row exclusions leave sum at most thirteen. This unrestricted actual-link consequence explicitly retains both the proof-checked unit maximum eighty and weighted score-eighty closure. The score-dependent first- and second-loss arguments are not promoted to premise-free aggregate claims.

The newly proved proper-support statement supplies premise P of the four-support criterion. Thus, for an actual legal link in the stated omitted-`xxi` route, improvement is equivalent to `det C<0` and `adj(C)1>0`. Positive definite principal pairs and positive semidefinite principal triples follow only when a negative full-support direction exists. They are candidate filters, not unconditional legal-link bounds; the two-count-four consequence `b_ij=5` has the same conditional scope.

The canonical integer cofactor vector and multiplier two give the cited margin at least 67 and total mass at most 72001, conditional on finding an actual legal link satisfying the signs. The formal score-79 matrix does not supply that realization. The assembly proves neither full four-row copositivity nor a strict counterexample, and the ordinary-density goal remains open.

## Constituent pin

The following final source digests were independently checked as file metadata during this review:

| Source | SHA-256 |
| --- | --- |
| [Deficit classification](row-triple-deficit.md) | `d2fc7bd239d260a950377d1d3401f5393d58c2229a25fb71b5268306a9087135` |
| [Classification review](row-triple-deficit-review.md) | `0c4a918980fbd1698c7a98cedb329e963f6d7901712c96fa47b81b287b8b5c88` |
| [Zero-or-one proof](row-zero-one-four-four.md) | `e836f78fb72003048247d39edeb12eba9c69bda5cb9be9184ac81c161b0c63e5` |
| [Zero-or-one review](row-zero-one-four-four-review.md) | `12a8aa4275b3801fe35d1f50deeb9680767976a459f9782c33eb72d399502d79` |
| [One-two-three-four proof](row-one-two-three-four.md) | `3263958986d03364c413a8e4d412dbe8966cab25d92666fcc8df031bc16854f3` |
| [One-two-three-four review](row-one-two-three-four-review.md) | `95f43de0add234827402cdc29ad1315bea3ec5ae834e730ab27528a778461cba` |
| [Four-support criterion](row-four-support.md) | `b84a480ce7ccb25998e4d43e2d64f7baf1e6169bc15f40f4dfe93c4edc60022b` |
| [Four-support review](row-four-support-review.md) | `b2fb8935a10f25bec30d471ff53abed3688163cdf46d7ce51ea268506f8a6a72` |
| [Second-loss proof](row-second-loss-four.md) | `3b620469d8045567f389d2a1e4e1df5430a668627b1f4961bc78b799609709c6` |
| [Second-loss review](row-second-loss-four-review.md) | `0938a8c82a04d8d6d2ad52caa7ab38c3a499945a693e82d2fcd268ed1d0c8170` |
