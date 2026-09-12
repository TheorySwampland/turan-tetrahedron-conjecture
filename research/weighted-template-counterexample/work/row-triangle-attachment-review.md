# All-six triangle attachment review

## Decision and scope

**PASS.** The complete [primary note](row-triangle-attachment.md) correctly reduces the triangle-containing negative graph under its retained improving-candidate restrictions to exactly the displayed formal matrix `C_*`, up to simultaneous role permutation. Every two-negative attachment and every crossing-seven attachment is copositive. The one-crossing-six case leaves exactly the diagonal tuple `(1,4,3,2)` and coupling `(-1,1,0)`, with 24 distinct labeled placements.

The reviewed primary SHA-256 is `ed684a9b22fbe2043fb50e79dbcc4d84abc9086e6c8d1d5daad9faa229d02a50`.

This is a complete formal matrix reduction under the stated aggregate, proper-principal, endpoint, and literal face premises. It does not assert legal coexistence of the remaining internal and crossing pairs. The pending literal attachment theorem is not used, and this review supplies no complete-route conclusion or new execution allocation.

Lacia read the full [entry](../ENTRY.md), current [structural report](../output/row-structural-extension-report.md), and actual primary bytes. The accepted all-six face exclusions and proper-support results remain premises. Their exact scopes were checked against the retained face statements; the maximum-seven and endpoint conditions were also checked in the preceding forest review. This review independently checks every equation (1)–(22), the full branch exhaustion, lower-form comparisons, equality cases, final witness, and placement count. A separate hand reviewer checked the actual seven-attachment section and final arithmetic, returning PASS. No mathematical program, enumeration program, model import, AST processing, compilation, formula generation, solver, proof checker, receiver, or historical replay was used. Only this newly authorized review is written by its author.

## Face and attachment coverage

The triangle-cover bound makes every negative triangle all-six: three crossings at least six already total eighteen. Its matrix has diagonal `(a,b,c)`, every off-diagonal minus one, and determinant `abc−a−b−c−2`, as in equation (2).

The sorted minimal-face argument is complete. A smallest deficit one excludes a second one by pair strictness. A second deficit two forces the third to be five by proper semidefiniteness and the upper bound; that is the exact 043 exclusion. A second deficit three permits equality only at the excluded 224 face `(1,3,3)`, and otherwise the face dominates `(1,3,4)`. Larger second deficits also dominate that minimum. With all deficits at least two, every sorted triple other than the excluded `(2,2,2)` dominates `(2,2,3)`. The two minima have determinants two and three and strictly positive lower principal minors. They are positive definite, and every retained face is therefore positive definite by diagonal increase.

This step removes singular faces through precisely their accepted all-six literal exclusions. It does not strengthen the original proper-support premise by assumption or apply those exclusions to arbitrary lower matrices introduced later.

The attachment sum `c_1+c_2+c_3=33−B≥0` and pair inequalities `c_i+c_j≥−2` follow directly from the crossing sum and the three other triangle covers. Together with integrality and the negative magnitudes one or two, they give exactly the three cases displayed in the primary. Two negative couplings must both equal minus one, with the third at least two. One negative six needs nonnegative remaining couplings of sum at least one; one negative seven needs their sum at least two. No three-negative case survives. With no negative coupling, the proper face, positive fourth diagonal, and nonnegative cross terms already prove copositivity.

## Two negative attachments

The positive-chord mass-merging step is valid. Put `m=min(c,d)`. If `m≤v`, then

\[
cz^2+2vzw+dw^2-m(z+w)^2
=(c-m)z^2+2(v-m)zw+(d-m)w^2\ge0
\]

for nonnegative z,w. Equality is achieved by moving their combined mass to a coordinate with diagonal m. Those two coordinates have identical couplings to x,y, so this operation changes no other term. The resulting vector has proper support in the original matrix. A full negative value would therefore contradict the proper-support premise.

In the remaining case, integrality gives `c,d≥v+1≥3`. Lowering v to two is an orthant comparison. Equation (7) is exact at the minimum diagonal: its difference is `(z−w)²/2`. For `a,b≥2`, the merged lower matrix has deficits `(2,2,5/2)`, determinant `3/2`, and positive proper minors, hence is positive definite.

If one of a,b is one, name it a. Both actual triangles `(a,b,c)` and `(a,b,d)` are all-six, so their face restrictions force `b≥3`. At `b=3`, both remaining deficits are at least four. Their combined form is at least `3(z+w)²`, yielding equation (8); its two displayed squares expand correctly. This equality lower form is nonimproving. At `b≥4`, equation (7) instead yields deficits `(1,4,5/2)`, whose determinant is `1/2` and proper minors are positive. These cases exhaust the branch.

The proof correctly claims copositivity of the actual matrix from these lower forms. In particular, mass merging and lowering a positive coefficient are not asserted to preserve positive semidefiniteness of the original four-coordinate matrix.

## One crossing-six attachment

Because the two nonnegative integral couplings have positive sum, one can be named u with `u≥1`, then lowered to one while v is lowered to zero. This loses no negative candidate in the orthant comparison.

For `a,b≥2`, lowering the fourth diagonal to one gives equation (9) exactly. Its residual star is positive semidefinite when `c≥2`, since the reciprocal sum is at most two. If `c=1`, the actual face restrictions give `a,b≥3`, with one at least four, and the reciprocal sum is at most `5/6<1`. If the actual fourth diagonal is one, strictness of both the negative attachment pair and the positive pair with coefficient u already forces `a,b≥2`. Thus all fourth-diagonal-one cases are covered.

The remaining fourth diagonal is at least two, and exactly one of a,b can be one. If `b=1`, equation (11) expands correctly, including its residual terms `−4xz+2zt`. The x,z block has determinant at least `6−4>0`; the remaining square coefficient is positive and `2zt` is nonnegative on the orthant. This proves the stated copositivity conclusion.

If `a=1`, the substitution `P=b−1`, `R=c−1`, `D=d−1` gives equation (12). Its three square terms produce the residual coefficient `R−1/D−4/P` exactly. The three displayed bounds exhaust all permitted positive integral values: `R≥3` closes immediately; at `R=2`, the face minimum gives `P≥3`; then `D≥2` gives lower bound `1/6`, and `D=1` leaves a negative coefficient only at `P=3`. Hence the only diagonal tuple not yet closed is `(1,4,3,2)`.

The source then restores the actual positive couplings. Increasing u from one to at least two supplies the `2yt` correction in equation (13); all three squares on its right expand to the printed residual. Increasing v from zero to at least one supplies the correction in equation (14), whose completed square and remaining coefficients also check exactly. Any further increase only raises the form on nonnegative masses. Therefore the sole formal remainder has exactly `u=1,v=0`; no omitted larger positive coupling produces another type.

Equality values in equation (12), including `R=3,D=1,P=2` when available as a lower bound and `R=2,D=1,P=4`, are nonnegative and are not counted as negative cases. The reasoning does not assume that the residual inverse vector has a particular sign without an explicit square proof.

## One crossing-seven attachment

The endpoint condition gives precisely the two coordinatewise alternatives in equation (15). If `b,c≥2`, lowering them to two and both nonnegative attachments to zero gives equation (16): the eliminated block has inverse sum two. Its residual determinant is at least `5−4=1`, and both residual diagonals are positive. Thus the lower full matrix is positive definite.

Otherwise exactly one of b,c is one; name it b. The face minimum and endpoint condition together give exactly the three dominating triples `(3,4,5)`, `(4,3,5)`, and `(5,3,3)` in `(a,c,d)` order. Strictness of the pair with diagonal one gives `u²<d≤5`, leaving `u=0,1,2`. Lowering v to `2−u` is valid because the actual sum is at least two.

Eliminating b gives the discarded square `(y−x−z+ut)²` and matrix (18). The signs in this matrix are correct: its x,t coefficient is `u−2`, and its z,t coefficient is `v+u=2`. In particular the latter remains positive after elimination.

For `u=0`, eliminating the first residual coordinate gives all three matrices in equation (19) exactly. Their determinants are three, two, and one; every diagonal is positive. For `u=1`, dropping the positive z,t coefficient gives the lower star in equation (20). Its three Schur residuals are respectively `5/12`, `3/4`, and `3/2`, and increase under any diagonal increase. For `u=2`, pair strictness forces `d=5`; after the same positive-coefficient deletion, the isolated diagonal is one and the other block has determinant at least `6−4>0`. All three u cases close.

These comparisons respect their stated scope: diagonal increases preserve positive definiteness of the fixed lower matrix; restoring nonnegative off-diagonal terms proves copositivity of the actual matrix on the orthant. The seven-attachment proof makes no stronger entrywise spectral claim.

## Exact target and remaining question

In role order `(H,B,O,Q)`, the target matrix (1) has deficits `(1,4,3,2)` and the displayed crossings. Its internal counts sum to ten, so crossing sum 33 gives unit score 76. Its pair determinants in lexicographic role order are `3,2,1,11,7,6`, all positive. The four triple determinants in equation (21) are exactly `2,3,1,19`.

Eliminating the `HBO` face gives Schur residual `2−5/2=−1/2`; multiplying by its determinant two gives full determinant minus one. Direct multiplication by `(8,2,3,3)` gives `(0,0,−1,0)`, and the quadratic value is minus three. Thus the matrix is indeed noncopositive with a strictly positive witness and positive definite proper principal matrices.

The retained star theorem requires a leaf crossing at most four, which this target already satisfies through `BQ=4`. It cannot be reused to exclude the target. Its four diagonal deficits are distinct, so no nontrivial role permutation fixes the matrix; its orbit has exactly 24 labeled placements. This is a formal matrix count and does not assume a physical permutation symmetry of the RBRB seed.

The complete attachment division and all closure comparisons therefore support precisely the one formal remainder claimed. Its actual internal/crossing coexistence remains the separate literal question stated by the primary. No pending literal theorem, separate four-cycle result, or full-route conclusion enters this review.
