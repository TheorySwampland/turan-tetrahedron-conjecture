# Singular proper-face review

## Status and source

Lacia independently read the complete exploration entry, the current [saturation report](../output/row-saturation-report.md), and the complete [primary note](row-boundary-face.md), including its final `n≥2` qualification. The full hand review is **PASS**, with no outstanding mathematical, transcription, or scope blocker.

The reviewed primary SHA256 is `f44f9e9d050ec85ee1c4b72350e11c4c17c3a4bcbd3151c085739cc80b14fe9c`. The following frozen dependencies were read as source, without mathematical execution:

| Source | SHA256 |
| --- | --- |
| [One-two-three-four proof](row-one-two-three-four.md) | `3263958986d03364c413a8e4d412dbe8966cab25d92666fcc8df031bc16854f3` |
| [Three-three-four proof](row-three-three-four.md) | `17b71fe28bd5df3c3e56dd11d4d8fd09ab06cf2d36c7cd72e6a93d69bde5c38a` |
| [Literal row-link source](row-link-model.py) | `2dd57647be2d0d5909e3b57ceb612ecda25eea78606e3fd2042702eef1762a17` |

The review checked the general face criterion, all matrix and construction identities, the complete P/Q and L/E branches, and the dependence of reused witnesses on the empty row. An independent child separately checked the arithmetic and the complete actual E/Q transcription, including the four physical-label witnesses; both audits passed. No mathematical program, enumeration program, model import, native solver, proof checker, or historical replay was run. Only this new review was written; no earlier source, proof, report, or campaign was changed, and no commit was made.

## Null-face criterion

The criterion is exact under its stated hypotheses. Positivity of every coordinate of `z_I` permits both signs of sufficiently small variations within the face. Since its form is copositive and zero at z, these variations force `C_II z_I=0`. With the remaining coordinate j zero, this gives `Cz=g e_j`.

For `g<0`, equation (1) has negative linear coefficient in t and is negative for sufficiently small positive t. For `g≥0`, the minimum defining λ is finite, nonnegative, and attained because `n≥2` and every denominator is positive. The vector `y=x−λz` is nonnegative with proper support, and

\[
q_C(x)=q_C(y)+2\lambda g y_j
\]

is nonnegative. No term of unknown sign is discarded: the quadratic term in λ vanishes because `q_C(z)=0`.

The final dimension qualification removes the empty-face minimum at order one. The distinction between a smaller zero support and a full codimension-one zero support is also correct. In the latter case, the perturbation introducing the outside coordinate has full support, so proper-support copositivity alone cannot prohibit negative coupling. The literal theorem later in the note excludes this particular face; it does not establish a universal outside-coupling inequality.

## Formal arithmetic

The matrices in equation (4) satisfy `C=5J−A`. Expanding equation (5) gives exactly their quadratic form. The pair minors are `(11,4,9,3,6,1)` and the triple minors are `(8,19,0,3)` in the stated lexicographic orders. All single diagonals are positive. The three nonsingular triples are positive definite, and the singular `023` triple has the exact form

\[
(x_2-x_0-x_3)^2+(x_3-2x_0)^2.
\]

Thus every proper principal is positive semidefinite, and only that triple is singular. Its kernel is spanned by `(1,3,2)` in face order. The embedded vector `z=(1,0,3,2)` satisfies `Cz=(0,−2,0,0)`. Consequently `q_C(z+t e_1)=3t²−4t`, negative exactly for `0<t<4/3` among positive t; the displayed integer vector at `t=1` has value minus one.

The block on indices two and three has determinant one. Its elimination gives the Schur matrix `[[0,−2],[−2,3]]`, hence full determinant minus four. Direct multiplication confirms `Cu=−1` for `u=(5,3,12,8)`, and therefore `adj(C)1=4u`.

The internal sum is nine, the unit score is seventy-nine, and the crossing triangle sums are `(18,18,18,16)`. Its sole count-seven block has endpoint counts zero and two, so the cited endpoint restrictions do not already exclude this formal matrix. The all-four-saturation theorem has no applicable premise.

The final old cell weights are exactly `w=2u=(10,6,24,16)`, with `S=56`, `Cw=−2·1`, and link score `5S²+2S=15792`. They give

\[
Q=169,\qquad K=2681616,\qquad 9K-5Q^3=499.
\]

These weights are already final and need no further multiplier. The four diagonal counts are distinct, so every simultaneous row-column automorphism fixes all four coordinates. There are exactly twenty-four distinct placements, without assuming that physical row permutations preserve legality. The arithmetic remains a formal control; the new literal theorem excludes every actual realization of the target.

## Type and phase coverage

The count-four types P/E and count-three types Q/L exhaust the possible internal selections. The empty row X contributes no internal pair or loop. P/L has five distinct loop-forced crossing zeros immediately, excluding saturation. The remaining P/Q, E/Q, and E/L divisions are exhaustive.

Column rotation and reflection with color exchange preserve the literal predicate while retaining row order. Every actual three-row RBRB restriction is nonmonochromatic. The proof uses these facts to normalize phases and classify physical orders, and never substitutes arbitrary row-permutation symmetry for a missing case.

For P/Q, the necessary Q phases agree with the frozen catalogues. The empty P-X block is allowed every mask supplied by P's own constraints: N/Z in the normal regime and T/T' when blue X lies above red P. No low-row internal restriction is carried into this catalogue.

The normal four-corner table uses only P-incident selected cells and the actual ordered colors. It therefore remains valid with X empty, and covers every possible highest or middle P case. P cannot be lowest in the normal regime. In inverse T, the three all-column witnesses and Q's mandatory loop still force four distinct zeros; none uses X internally.

For inverse T' with red Q above X, Q's loop and its pair supply the stated fourth zero. With red Q below X, the replacement `X_0P_1Q_0` is valid in both `X_B,Q_R,P_R` and `X_B,P_R,Q_R`. The P-incident cells are selected under Z and T', and the triple forces Q-to-X zero `00`, distinct from `01,20,11`. Its blue highest repeated-column vertex has a successor singleton; the bottom columns differ, defeating the final deletion. For blue Q, the unique order `X_B,P_R,Q_B` and the selected Q pair in `X_0Q_0Q_1` provide the additional zero outside `01,12,20`. This completes all P/Q cases without restoring the removed internal pair of X.

## E/Q audit

The full empty-neighbor catalogues are retained: A/B/K/T for a red neighbor in either order or blue neighbor below E, and the barred A/B masks together with K/V for a blue neighbor above E. In particular, the former positive-count restriction to K/T below E is not reused for X.

The highest-E and lowest-E witness lists work with every listed empty-row mask and both applicable leaf orders. The middle-E case with an upper blue row also works regardless of which leaf is Q. In the red-red-blue middle case with Q uppermost, equation (12) supplies four uniform zeros across all four X masks. Its repaired witness `Q_2E_2X_1` uses selected cells `E_2Q_2` and `E_2X_1`, forces Q-to-X zero `21`, and survives the final deletion because its bottom columns differ. The other middle case uses the genuine mandatory loop of the lower blue Q, not an internal choice in the empty upper row.

The explicit physical triples `(0,6,11)`, `(2,6,9)`, `(2,6,10)`, and `(1,10,10)` are old under the literal predicate after the stated normalization. Their selected E incidences or mandatory Q loop force respectively `(0,11)`, `(2,9)`, `(2,10)`, and `(1,10)`. These are four distinct missing pairs in the same crossing block. The independent child checked the full E/Q section and this physical transcription against `present()` and `pair_data()`.

## E/L audit

Normalizing L red gives its cyclic zero mask D, except toward a blue row above it, where the mask is diagonal. An E neighbor cannot have that exceptional mask at saturation: a selected E ordinary pair and the all-column triple displayed in the note force another off-diagonal zero. Thus only X can occupy the exceptional phase.

When both L-incident blocks have mask D, L cannot be lowest in a nonmonochromatic triple. The same-column or predecessor-column witnesses force all three E-X diagonal zeros. Equation (14) then uses an actual E ordinary pair and an all-column old triple to force an additional off-diagonal zero. It works whether E is above or below X, so it does not require an ordinary pair in the upper empty leaf.

When blue X lies above L with a diagonal L-X mask, equation (15) has both L incidences selected and forces E-to-X zeros `01,12,20`. If X is above E, `X_iE_iE_{i+1}` uses an E ordinary pair and forces `ii` or `(i+1,i)`, both outside those three cells. Its blue highest repeated-column vertex permits the successor singleton, and its bottom E columns differ. If E is above X, the only order is `E_R,X_B,L_R`; equation (16) has both L incidences selected and forces a new diagonal zero. Its repeated-column highest vertex and predecessor singleton are red, so the deletion exception is absent. The normal and exceptional masks therefore close every E/L case.

## Conclusion and scope

Every internal type, allowed phase, physical row order, and normalized color case forces more than the three crossing zeros permitted by the proposed saturation. The resulting theorem excludes every actual `(0,3,4)` face with all crossing counts six, using only literal legality. It therefore excludes all twenty-four exact placements of the new formal matrix, without a SAT invocation or proof-checking claim.

The general face criterion and the formal negative direction remain valid statements about matrices. The literal theorem removes this particular face rather than making every singular proper face impossible. The note neither proves universal copositivity of remaining four-row links nor supplies an ordinary strict-density counterexample. Its unchanged benchmark and absence of a new execution allocation are stated correctly. No broader diagonal pattern or later follow-up is included in this review.
