# Five count-six crossing block review

## Status and scope

Lacia independently read the complete exploration entry, the current [zero-endpoint boundary report](../output/row-zero-boundary-report.md), and the complete [primary classification](row-five-six-boundary.md). The full hand review is **PASS**, with no outstanding mathematical, transcription, or scope blocker. The reviewed primary SHA256 is `f0658320baaadb2ff04d2ee6cefd6b138ef80a1ca29505a5bde806967d97ed37`.

The exact result is a classification of noncopositive formal matrices satisfying the stated filters: nineteen normalized types, fifty-eight diagonal assignments with the count-five edge fixed, and 348 distinct physical matrix placements. It is not a classification of legal links. The primary correctly allows a stronger literal crossing theorem to exclude members of this formal class without altering the algebraic classification.

The branch division was derived independently by hand before the primary was written. An independent child then checked both complete branch tables, every one of the nineteen internal-count conversions and determinant and placement entries, and the total counts against the actual source. No mathematical program, enumeration program, model import, native solver, proof checker, or historical replay was run. Only this new review was written; no earlier proof, source, report, or campaign was changed, and no commit was made.

## Premise and face filter

The unit score for the crossing pattern is `70+∑a_i`. The retained unit maximum eighty and separate score-eighty copositivity theorem therefore give internal sum at most nine under an improving assumption. With `d_i=5−a_i`, the resulting conditions are exactly the integer bounds and sum inequality in equation (2). The prior proper-support theorem and full-support consequence justify proper-principal PSD and strict pair determinants as necessary improving-candidate filters. The note does not assert these conditions for every legal link or rerun their finite dependencies.

The [043 face theorem](row-boundary-face.md), whose primary SHA256 is `f44f9e9d050ec85ee1c4b72350e11c4c17c3a4bcbd3151c085739cc80b14fe9c`, forbids internal multiset `{0,3,4}` with all three crossings six. Its deficit multiset is `{1,2,5}`. The accepted [224 face theorem](row-two-two-four-face.md), primary SHA256 `1d76487e0fdb9dcb97c09cd20a3197e3b5da8d7452ea8e2736f88f8da3823482`, similarly forbids deficit multiset `{1,3,3}` on an all-six face. The complete latter proof and its [independent review](row-two-two-four-face-review.md) were read to verify this premise and its placement coverage; the former was already fully reviewed independently in this thread.

The only all-six faces here are `012` and `013`. A matching deficit multiset on a face containing both leaves does not meet the all-six exclusion premise, because its leaf-leaf crossing count is five. In particular, retaining `(3,5;1,2)` is correct: its `{1,2,5}` multiset occurs on such a face, not on either all-six face. No physical row-permutation symmetry is needed to apply the accepted face theorems, which cover every relevant actual placement.

## Exact copositivity test

Completing the two positive leaf squares gives equation (4) exactly. The residual matrix is

\[
H=\begin{pmatrix}p-t&-1-t\\-1-t&q-t\end{pmatrix},
\qquad \det H=pq-1-(p+q+2)t=P(T-t).
\]

The inequality `T<p` follows from

\[
pP-(pq-1)=(p+1)^2>0.
\]

Thus `t≤T` makes both residual diagonals positive and its determinant nonnegative, proving PSD of the full matrix. When `t>T`, multiplying H by `(q+1,p+1)` gives `P(T−t)(1,1)`. The displayed positive four-coordinate vector makes both leaf squares zero and has value `P²(T−t)<0`. This verifies the exact copositivity equivalence, including the equality boundary. No inference from a determinant sign alone is used.

The four triple determinants in equation (8) expand correctly. Because `p≤q` and `r≤s`, their nonnegativity reduces to `r≥ceil(1/T)` and `t≤p`, together with `pq>1`. These conditions also give every strict pair minor. For `p≥2`, all negative-edge pair products exceed one. For `p=1`, the bound `T<1` forces both leaf deficits at least two, while `pq>1` handles the hub pair. The leaf-pair determinant is always `rs>0`. Positive diagonals, strict pair minors, and nonnegative triple determinants then give PSD of every proper principal matrix. Equation (9) is therefore an equivalence, not only a necessary test.

## Complete hand branch

The nine `p≤2` rows and six `p≥3` rows exhaust all normalized hub pairs. Every threshold, minimum leaf value, sum requirement, and retained prefilter leaf pair matches the independent hand classification.

For `p≤2`, the threshold arguments account for every omitted leaf pair. The equality pair `(4,4)` at threshold one half is correctly excluded from the negative class. At `(2,3)`, only `(2,4)` satisfies both the sum bound and strict reciprocal threshold. At `(2,4)`, the largest allowed reciprocal sum is already below `7/8`. At `(2,5)`, negativity requires a leaf one, and the sum bound makes the other leaf at least three. The displayed pairs also satisfy `t≤p`, so there is no omitted proper-face restriction.

The 043 filter removes exactly `(1,2;5,5)`, the three `(1,5;2,s)` rows, and the three `(2,5;1,s)` rows. The 224 filter removes `(1,3;3,4)` and `(1,3;3,5)` in this branch. Fifteen rows remain.

For `p≥3`, `T≥1` and negativity requires `r=1`. The six displayed tests in equation (10) give two prefilter rows at `(3,3)`, two at `(3,4)`, one at `(3,5)`, none at `(4,4)`, one at `(4,5)`, and none at `(5,5)`. Both `(3,3)` rows contain the forbidden 224 all-six face. The other four rows survive the two stated literal filters. Thus the complete count is thirty prefilter rows minus seven 043 exclusions and four 224 exclusions, leaving nineteen. This count was obtained by hand, without an enumeration program.

## Table and placement audit

All nineteen deficit-to-internal-count conversions equal `(5−p,5−q,5−r,5−s)`. Their determinant entries agree with equation (11). Grouped in the table's leaf-pair order, the checked determinants are:

| Hub pair | Determinants in the primary's order | Physical placements in the group |
| --- | --- | ---: |
| `(1,3)` | `−16,−14,−10` | 48 |
| `(1,4)` | `−15,−13,−11,−8,−3` | 96 |
| `(1,5)` | `−12,−8,−4` | 60 |
| `(2,2)` | `−12,−6,−3` | 36 |
| `(2,3)` | `−2` | 24 |
| `(3,4)` | `−3,−1` | 48 |
| `(3,5)` | `−2` | 24 |
| `(4,5)` | `−3` | 12 |

The unique count-five edge intrinsically identifies the leaf pair. Hence a stabilizing permutation can only swap equal-deficit hubs or equal-deficit leaves. This proves equation (12); it does not assume such permutations preserve literal seed legality. The unique edge and the two unordered diagonal pairs also recover the normalized tuple, preventing overlap between different rows of the table.

Ten types have unequal deficits within both role pairs and contribute twenty-four placements each. Nine types have one equal pair and contribute twelve each. Consequently the total is `10·24+9·12=348`. Fixing the exceptional edge instead gives `10·4+9·2=58` diagonal assignments. Every individual placement entry and both totals check.

The sole singular proper triple is `012` of `(2,2;2,5)`: its deficit diagonal is `(2,2,2)` with every off-diagonal coefficient minus one, and its kernel is `(1,1,1)`. It is the all-six internal `333` face. Every proper triple of the other eighteen rows has positive determinant. The table correctly retains this equality case, which neither of the two cited face exclusions removes.

## Symbolic certificate and conclusion

The determinant formula follows either directly from the leaf Schur complement or by multiplying equation (5) by `rs`. For `M=rs+r+s`, every coordinate of the vector in equation (13) is a positive integer. The hub-coordinate calculation uses

\[
(pq-1)M-(p+1)(q+1)(r+s)=D,
\]

and each leaf coordinate uses

\[
rs(p+1)(q+1)-PM=D.
\]

Both identities expand to `(pq−1)rs−P(r+s)`. Therefore `Cv=D·1` exactly. Since every tabulated determinant is negative, invertibility gives `v=adj(C)1` and the strict negative value `D∑v_i`. This supplies a certificate for every formal row without a separate witness search.

Every actual improving link with the prescribed crossing pattern must pass these filters and therefore belong to the formal list. The converse established here is only that every listed matrix passes those filters and is noncopositive. The note correctly declines to infer literal realizability, replace the class by matrices with larger internal counts, or propose a native union. A later crossing-only exclusion is compatible with all these conclusions. No actual strict-density construction, general four-row closure, or new execution allocation follows from this classification.
