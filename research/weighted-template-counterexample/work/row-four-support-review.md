# Conditional full four-row criterion review

## Status and scope

Lacia independently read the complete [four-support note](row-four-support.md), after reading the full exploration entry and checking the constituent arguments by hand. The reviewed main-note SHA256, supplied by the lead, is `b84a480ce7ccb25998e4d43e2d64f7baf1e6169bc15f40f4dfe93c4edc60022b`. The mathematical and transcription review is PASS, with no outstanding blocker.

The premise P is explicit: every proper three-row principal matrix is copositive, equivalently the quadratic form is nonnegative on the nonnegative orthant boundary. The note does not claim to establish that premise for every legal RBRB link. Necessity and completeness of the reduced determinant/cofactor criterion are conditional on P. Conversely, negative determinant together with a positive adjugate row-sum vector supplies a negative positive-coordinate witness directly, without P.

One bounded independent analytic subagent checked the strict pair-minor argument and the possibility of singular proper triples. This review used hand reasoning and source reading only: no mathematical program, enumeration program, import, model generation, native solver, proof checker, or external theorem lookup was performed. Only this new review was written.

## Proper principal and cofactor criterion

The ray proof correctly upgrades proper copositivity to proper positive semidefiniteness when a full negative vector exists. Such a negative nonnegative vector must be strictly positive by P. A real negative vector supported on a proper subset must have both signs. Choosing its sign to make the cross term nonpositive preserves that property, and the positive ray reaches the orthant boundary while its quadratic value remains strictly negative. This is the required contradiction. Neither proper copositivity alone nor the absence of an improving candidate implies these stronger principal-matrix conditions.

The simplex minimum is negative and interior. The multiplier normalization is correct: `Cu=λ1`, with sum of u equal to one and λ equal to the negative minimum. The tangent form is positive semidefinite by local minimality. A nonzero tangent vector of zero quadratic value would preserve the negative value along a line reaching the simplex boundary, so the tangent form is positive definite. In the basis formed by u and the tangent space, the cross terms vanish, giving one negative scalar block and a positive definite three-dimensional block. Thus `D<0` and C is invertible.

It follows that `C⁻¹1=u/λ<0`, hence `adj(C)1>0`. The converse is the exact identity `Cv=D1`, which gives `vᵀCv=D∑v_i<0` when v is positive and D negative. All signs and normalizations in the equivalence are correct.

## Principal-minor conditions

The strict pair argument is valid, including zero-diagonal cases. A singular PSD principal pair has a nonzero null vector supported on that pair. Its zero quadratic value in either containing PSD triple makes it a null vector of that triple: the linear term in the displayed perturbation must vanish for both signs of a small parameter. The two triples together then give a full null vector of C, contradicting invertibility. Therefore all principal pairs are positive definite and every diagonal is positive.

Consequently, both signs of a mixed entry satisfy the strict bound `c_ij²<d_i d_j`. For integer counts, the subtraction of one on the right side is exact. Two count-four rows must have cross count five; a count-four row paired with count one, two, or three has cross count four, five, or six. These are necessary conditions on a remaining improving candidate under P, not universal legal-link bounds.

The triple determinant polynomial has the correct signs and coefficients. The square formula is exact: the first two squares reproduce the X and Y terms and both mixed terms involving them, while the remaining Z-square coefficient is `Δ_ijk/m_ij`. Since `d_i>0` and `m_ij>0`, a nonnegative triple determinant is sufficient for PSD of that principal triple. Its inequality must remain non-strict.

The note correctly separates these necessary principal-minor filters from the final sign criterion. Neither the filters alone nor negative full determinant alone certifies an improving link.

## Integer extension

For an actual legal row-count matrix satisfying the sign criterion, v is the unscaled canonical positive integer adjugate row-sum vector. Thus `S≥4` and the exact gap is `δ=|D|S`. The old equality seed has mass `3S`, numerator `15S³`, and link numerator `5S²+δ`.

The extension identity is correct:

\[
Q'=3MS+1,\qquad
9K'-5(Q')^3=(27M^2|D|-45M)S-5.
\]

For M equal to two, the margin is at least `18S-5≥67`. For determinant magnitude at least two, M equal to one gives at least `9S-5≥31`. At determinant magnitude one, M equal to one instead gives `-18S-5<0`. Hence the stated two-case multiplier rule is exact for these canonical masses.

Every three-by-three cofactor has six terms bounded in absolute value by 125, so its absolute value is at most 750. Summing four cofactors gives `1≤v_i≤3000`, hence `S≤12000`. The corresponding old cell masses are at most 6000 for M equal to two, and total mass is at most 72001; the M-equal-to-one bound is 36001. These are conservative constructive bounds and are not an authorized enumeration range.

The conversion retains original legality and the omission of outgoing repeated-new-label edges. A matrix-only control does not provide the required actual legal pair assignment.

## Control

The actual legal control `A=4I` is correctly constructed. Each red row's pair `e_0` with loops 0,2 is internally legal; the blue version uses loops 1,2. Every old triple spanning rows has a missing cross pair. Its complement `5J-4I` is entrywise nonnegative, yet each pair determinant is minus 24. The full determinant is minus 1024 and the adjugate row-sum vector is `-64·1`. Thus this legal non-improving example rejects any interpretation of the candidate filters as unconditional legal-link constraints and also rejects a determinant-only certificate.

The formal score-79 control C_* is also correct. Its six pair determinants are positive, and its triple determinants are `(1,2,2,0)` in the stated order. The exact square formula therefore proves every proper principal PSD. Eliminating rows 1,2 leaves `[[1,-1],[-1,0]]`, giving full determinant minus one. Direct multiplication gives `C_*(3,8,8,6)ᵀ=(-1,-1,-1,-1)ᵀ`, so that vector is precisely its positive adjugate row sum. Its formal A has diagonal `(2,4,4,3)` and unit score 79.

This example establishes the need to retain zero triple determinants even inside the current aggregate score range. No legal 78-bit realization is asserted. The complete reduction remains conditional on P; the review supplies no missing proper-support theorem, new encoded cutoff, or actual counterexample.
