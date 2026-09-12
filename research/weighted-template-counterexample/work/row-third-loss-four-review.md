# Four-row third diagonal loss review

## Status and dependency

Lacia independently read the complete final [third-loss note](row-third-loss-four.md), after reading the full exploration entry and auditing its conditional algebra. The reviewed primary SHA256 is `b863df44afb5ab8b7591737d8fe00418395a611b0f31b5b1a7cc58ce117f5c2f`. The mathematical and transcription review is PASS, with no outstanding blocker.

The formerly pending low-center implication is now supplied by the frozen [literal proof](row-low-centered-equality.md), SHA256 `9bf94bb41be322cf8005c96c668bba84bdac274935d4938ec74b71a8665addae`, and its [independent review](row-low-centered-equality-review.md), SHA256 `369f6057f3202f7e185d81d6ee2886d0967da55b2e0f8847dd6aa25db62df19f`. Lacia read that review in full. Its stated scope covers every three-row support, every count-three center placement, both center types, and all count-four neighbor types. It therefore supplies exactly premise L required here. This audit relies on that separately reviewed literal theorem and does not claim a new replay of its case verification.

Lacia also read the completed [proper-support closure](row-triple-closure.md) and the [one-two-three-four theorem](row-one-two-three-four.md), and previously reviewed the [full-support criterion](row-four-support.md). No mathematical program, model import, enumeration program, native solver, proof checker, or old arithmetic replay was executed. Only this new review was written; no commit was made.

## Reduction

Assuming an actual link in either target stratum has a negative value, proper-support copositivity forces full positive support. The reviewed full-support criterion then supplies strictly positive pair minors. Two count-four rows have unit deficit diagonals; their integer mixed deficit therefore has absolute value strictly below one and must be zero. The high-row block is exactly an identity matrix under the negative-value assumption.

This deduction is correctly confined to a candidate assumed improving. The note does not impose that identity block on arbitrary legal links. Since the subsequent algebra rules out a negative value under the assumption, the resulting contradiction proves each stated exclusion.

## Two and three with two fours

For deficits `(3,2,1,1)`, every low-to-high entry is at least minus one. The low-to-low entry c has the same lower bound because a cross count at least seven is incompatible with endpoint diagonal-count sum five by the joint pair theorem.

The indicators α and β correctly retain exactly the negative low-to-high entries. Replacing every other such entry by zero only discards nonnegative terms on nonnegative masses. Completing the two high-coordinate squares gives precisely

\[
\sum_h(z_h-\alpha_hx-\beta_hy)^2
+(3-k)x^2+(2-\ell)y^2+2(c-m)xy.
\]

Here k is at most two. If ℓ were two, the count-three row would have two count-six incident blocks to the high rows; the frozen low-center theorem would force their mutual count at most four, contradicting its already derived value five. Thus ℓ and m are at most one.

For `c≥0`, the reduced form G has diagonal coefficients at least one and mixed coefficient at least minus one. Therefore `G≥(x-y)²` for nonnegative x,y. This is an entrywise comparison on the nonnegative orthant. The main note correctly avoids claiming that G must be positive semidefinite when its positive mixed coefficient is large.

For `c=-1`, a common negative high neighbor would give the proper `(2,3,4)` matrix with every cross count six. Its displayed value at `(1,1,2)` is minus one, contradicting the completed proper triple exclusion. Hence m is zero, and the two negative-neighbor sets are disjoint, giving `k+ℓ≤2`.

Consequently `A=3-k` and `B=2-ℓ` are positive integers with `A+B≥3` and `AB≥2`. The identity

\[
Ax^2+By^2-2xy
=A\left(x-\frac yA\right)^2
+\left(B-\frac1A\right)y^2
\]

is exact, and both coefficients are positive. The missing plus in draft equation (5) was corrected before the final source freeze; the final displayed formula agrees with this identity. Both signs of c therefore produce nonnegative lower bounds and close the entire `(2,3,4,4)` stratum.

The algebra labels rows only by their counts. Proper-support closure and premise L cover all actual row placements, so no unproved row-order symmetry is used.

## One with three fours

For `(1,4,4,4)`, the high block is `I_3` under the same negative-value assumption. The strict pair inequalities give integer low-to-high deficits of absolute value below two, hence at least minus one. Thus

\[
F\ge4x^2+\sum_hz_h^2-2x\sum_hz_h
=x^2+\sum_h(z_h-x)^2\ge0.
\]

This argument uses proper-support closure and the full-support consequence, but does not use the strengthened low-center theorem. Neither four-row exclusion uses a unit-score cutoff or a gradient assumption.

## Remaining boundary

At the previously established total diagonal bound thirteen, with every improving candidate's count at most four, the only sum-thirteen multisets are `(1,4,4,4)`, `(2,3,4,4)`, and `(3,3,3,4)`. The new exclusions therefore leave exactly the last on that boundary. They do not establish a global bound of twelve.

The formal matrix in the full-support note has a count-three row joined by count-six blocks to both count-four rows, whose mutual count is five. It violates the now established literal implication L. Excluding its actual legal realization is therefore justified, while its formal negative quadratic direction remains an algebraically valid control. No solver result is inferred.

Both target strata are now excluded for actual legal links in the fixed RBRB scope. The `(3,3,3,4)` stratum, smaller-diagonal strata, and the broader counterexample objective remain unresolved by this note. No new model run, encoded cutoff, or mathematical execution follows from the review.
