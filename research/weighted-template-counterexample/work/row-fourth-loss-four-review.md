# Fourth four-row diagonal loss review

## Status

Lacia read the complete exploration entry, the current [large-cross report](../output/row-large-cross-report.md), and the complete [primary note](row-fourth-loss-four.md), including its final count-seven section. The independent hand review is **PASS**, with no outstanding mathematical or transcription blocker. The reviewed primary SHA256 is `84d10ef388189baf760649027f8428af4a871f84e9ea5336d975951675dd8f5f`.

The conclusion is that every actual legal link of internal-count sum twelve in the stated fixed RBRB route is nonimproving. Together with the retained improving-candidate bound twelve, this gives internal-count sum at most eleven for any improving link. It does not impose that cutoff on all legal links or close the smaller-sum remainder.

The review used source reading and hand algebra. An independent child checked every square decomposition and case division in the `2334` and `3333` sections; that audit also passed. No mathematical program, enumeration program, model import, native solver, proof checker, or historical arithmetic replay was run. Only this new review was written; no frozen proof, implementation, campaign, or report was changed, and no commit was made.

## Premise and reduction

The [proper-support theorem](row-triple-closure.md) supplies copositivity on every boundary support. The [full-support consequence](row-four-support.md) then supplies strictly positive pair determinants under an assumed improving direction. The use of

\[
c_{ij}^2<d_i d_j
\]

is therefore justified as an improving-candidate condition. In particular, two count-four rows have cross coefficient zero and form an identity block. This is not asserted for arbitrary legal links.

The retained restriction `a_i≤4` is applied before classifying the sum-twelve boundary. Its five multisets are exactly `0444`, `1344`, `2244`, `2334`, and `3333`. The opening paragraph now states this conditional reduction explicitly.

The [unit maximum eighty](row-link.md) and the separate [score-eighty row-mass theorem](../output/row-mass-report.md) are both needed for the common unit inequality. Since the internal sum is twelve, the unit score is even. An improving link therefore has score at most seventy-eight, giving

\[
F(\mathbf1)=8+2\sum_{i<j}c_{ij}\ge2.
\]

The primary note now cites the correct separate source for the score-eighty premise. These finite results are retained dependencies, not new computations in this proof or review.

The two centered equality theorems are applied with their exact literal premises: the [count-three center](row-low-centered-equality.md) forbids two saturated count-four neighbors when their mutual cross count is five, and the [count-four center](row-high-centered-equality.md) forces leaf coefficient at least one when both count-three leaves are saturated. Both source theorems cover the necessary actual row placements. Renaming variables in a quadratic form does not require a physical row-permutation symmetry.

## Cross count at most six

Every negative mixed coefficient is minus one. Dropping nonnegative mixed terms gives valid lower bounds on nonnegative masses, even when a lowered formal matrix would not itself be a legal link.

For `0444`, completing the three high-coordinate squares leaves `2x²`. For `1344`, the count-three center theorem gives at most one negative high neighbor at that endpoint. If the low-low coefficient is minus one, a shared negative high neighbor is excluded by the proper-triple value minus three at `(2,3,5)`. The alternative vector `(1,1,2)` has value zero, as the note correctly states, and is not used as an exclusion. The residual forms in equation (5) are consequently nonnegative.

For `2244`, equation (6) has the correct diagonal losses and intersection term. The divisions according to the low-low coefficient and the sizes of the two high-neighbor sets are exhaustive. The two exceptional configurations use the unit inequality exactly as stated: four negative high edges force the remaining low-low coefficient to be at least one; three negative high edges together with a negative low-low coefficient force the missing low-high coefficient to be at least one. Equation (7) expands to the resulting lower form with deficit diagonals `(3,3,1,1)` and the required four negative edges.

For `2334`, the local negative-triple witness has value minus one, and the stronger high-centered literal implication correctly supplies `C_bc≥1`. Classifying by the count-four vertex's negative degree covers every graph. The degree-two neighbor set `{a,c}` follows from `{a,b}` by exchanging the equal-diagonal variables b,c; the same exchange covers the last degree-one case. Every expression in equations (8)–(15) expands to the stated diagonals `(3,2,2,1)` and allowable lower mixed coefficients. The two uses of `F(1)≥2` supply a positive remaining coefficient in exactly the cases not already closed by the other forms. All displayed forms are sums of squares.

For `3333`, strict pair determinants give mixed coefficients in `{-1,0,1}`. The unit inequality excludes five or six negative edges. A graph with at most three edges either has maximum degree at most two or is the three-leaf star; equations (16) and (17) cover both possibilities. A four-edge graph on four vertices is a cycle or a triangle with a pendant edge. In the latter case the unit inequality forces at least one of its two nonedge coefficients to be one. Equation (18) expands exactly, and its remaining term `2t x_3x_4` is nonnegative. No unmentioned triple-minor test is used in this branch.

## Count-seven boundary

The [joint pair bound](row-count-geometry.md) gives endpoint internal sum at most four for a count-seven block, while the ordered endpoint bounds make each endpoint count at most three. At total twelve, the other two counts must both be four and the endpoint sum must be four. Thus the endpoints are exactly `(1,3)` or `(2,2)`. Every other block meets a count-four row and has count at most six, so there is only one count-seven block to handle. Its coefficient is minus two; the high-high coefficient remains zero.

A high row negatively adjacent to both low rows would yield the proper-triple value minus two in equation (19). Hence the two negative high-neighbor sets are disjoint, and their sizes satisfy `k+ℓ≤2`. Completing high squares then gives precisely equation (20), with no intersection term.

For `2244`, all residual cases except two negative high neighbors on the same endpoint have positive diagonals and diagonal product at least four, hence are positive semidefinite despite mixed coefficient minus two. In the exceptional case the unit inequality forces one of the other endpoint's high coefficients to be at least one. Equation (21) has diagonals `(3,3,1,1)`, low-low coefficient minus two, both required negative high edges, and that one positive high edge. It is a valid sum-of-squares lower bound.

For `1344`, the count-three endpoint has at most one negative high neighbor by the literal low-centered theorem. The cases `k=0` and `(k,ℓ)=(1,0)` give the residual bounds stated in the note. For `(k,ℓ)=(1,1)`, the unit inequality gives `u+v≥1`; integrality ensures `u≥1` or `v≥1`. Equations (22) and (23) expand to the two respective lower forms. In particular,

\[
(h_1-x)^2+(x-2y+h_2)^2+2yh_2
=2x^2+4y^2+h_1^2+h_2^2-4xy-2xh_1-2yh_2+2xh_2.
\]

The extra term `2yh_2` in the square decomposition is nonnegative on the nonnegative orthant. The primary note correctly makes no positive-semidefinite claim for this form on arbitrary real masses. These cases exhaust the count-seven boundary. The retained [count-eight and count-nine exclusion](row-large-cross-four.md) covers all larger cross counts.

## Formal lower-sum family

For both `r=0,1`, equation (24) satisfies `A_r=5J-C_r`. Its internal sum is `10+r`, its six cross counts sum to thirty-four, and its unit score is `78+r`. Each triangle cross sum is seventeen. The ordered endpoint bounds hold; no count-seven block activates a stronger joint pair condition. Neither centered equality implication applies, because both require a count-three row and the family has none. The older count-four star requires three count-four rows, whereas the family has only two. The specific [two-four-four literal implications](row-two-four-four.md) require their high-high cross count to be six; it is five here.

The six pair minors and four triple minors in the note check exactly and are strictly positive. With positive diagonals, they establish positive definiteness of every proper principal matrix. Eliminating the final identity block gives the displayed Schur complement and determinant `-(1+r)`. Direct multiplication confirms

\[
C_r(9,15-3r,23-4r,23-4r)^{\mathsf T}=-(1+r)\mathbf1.
\]

Invertibility and the matching determinant therefore identify the vector with `adj(C_r)1`. The smaller positive vector `(1,2,3,3)` has quadratic value `-(1+r)`, as stated.

These are formal aggregate countercontrols to closing the lower-sum remainder with the listed filters alone. They supply no literal link, realizable row placement, legal template, or density improvement. The primary note preserves that distinction and leaves the ordinary-density counterexample objective unresolved. This review authorizes no execution allocation or automatic encoding change.
