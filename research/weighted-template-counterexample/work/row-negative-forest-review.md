# Negative crossing forest review

## Decision and scope

**PASS.** The complete [primary note](row-negative-forest.md) proves the stated forest reduction under the retained improving-candidate restrictions for the fixed one-label RBRB route. Every disconnected negative-entry graph, every connected path, and every forest containing a crossing seven is copositive. A connected star at crossing sum at most 32 is also copositive. The only formal negative forest remainder consists of the three all-six stars with deficits `(1;2,3,t)`, `t=3,4,5`, and all leaf crossings five, at crossing sum 33.

The reviewed primary SHA-256 is `bd672ca3a7cdd8dc3ec01b2e5c2d1a147865d67849e99592d160d3ce73c02fcf`.

Consequently, at crossing sum at most 32, an improving candidate in this route must have a connected negative-entry graph containing a cycle. The three formal stars are not asserted to have legal realizations. This review does not incorporate a separate literal star exclusion, create a native target union, or extend the result beyond the fixed seed, homogeneous row masses, and omitted outgoing repeated-new-label edges.

Lacia read the complete [entry](../ENTRY.md), current [crossing-34 report](../output/row-crossing-34-report.md), and final primary bytes. The accepted proper-support and centered implications remain premises. The stated maximum-seven and endpoint conditions were checked against the retained [large-cross contraction](row-large-cross-four.md), [positive-endpoint theorem](row-seven-wedge.md), and [count-three endpoint result](row-seven-triangle.md). Separate hand reviewers checked the actual path identities, star criterion, final arithmetic table, and weighted-seven bounds. This review uses hand algebra and source reading only. No mathematical program, enumeration program, model import, AST processing, compilation, formula generation, native solver, proof checker, or historical replay was used. Only this new review is written by its author.

## Premise and graph coverage

The deficit conditions `d_i∈{1,2,3,4,5}` and `∑d_i≥9` correctly express the retained internal bounds. Proper-principal positive semidefiniteness and strict pair determinants are necessary under the improving assumption. A crossing seven has endpoint internal counts `(0,0)`, `(0,1)`, or `(0,2)`, in either order; equivalently its endpoint deficits are five and at least three. The cited endpoint conclusions have precisely this improvement-only scope.

The negative graph is correctly defined by crossing counts greater than five. Its edge magnitudes are one or two, and its nonedge coefficients are nonnegative integers. The centered corrections for deficit types `(1;2,2)` and `(2;1,1)` require coefficient at least one between their leaves. The weaker 224 implication for `(1;3,3)` requires only coefficient at least zero. The note preserves this distinction.

For a disconnected graph, every component is a proper row support. Its principal form is nonnegative, and all cross-component terms are nonnegative on the orthant. Equation (3) therefore closes every disconnected graph, including a graph with a cyclic component. A connected forest on four rows is either a path or a star, so the later branches exhaust all connected forests.

## Crossing-six path

Every identity (4)–(8) expands to the claimed lower form, with precisely the displayed retained distance-two coefficient. The case split is complete:

* When both interior deficits are at least two, the path Laplacian has lower diagonal `(1,2,2,1)`, giving equation (4).
* Otherwise path reversal puts the deficit-one interior vertex at y. Strictness of its incident pairs forces both neighboring deficits to be at least two. If the other interior deficit is at least three, equation (5) has diagonal `(2,1,3,1)` and no nonedge cross term.
* If the other interior deficit and the first endpoint deficit are both two, the count-four centered implication forces `C_xz≥1`. Equation (6) has diagonal `(2,1,2,d)` and exactly that coefficient at one.
* If the first endpoint deficit is at least three and the last endpoint deficit is at least two, equation (7) has diagonal `(3,1,2,2)` and the three path coefficients minus one.
* In the remaining case the last endpoint deficit is one. The count-three centered implication forces `C_yw≥1`. Equation (8) expands to diagonal `(a,1,2,1)`, the three path coefficients minus one, and `C_yw=1`.

The term `2xw` in equation (8) is necessary for that last expansion and is nonnegative on the orthant. Thus this argument asserts copositivity, not positive semidefiniteness of the actual matrix. The observation that strictness of the `y,w` pair would already contradict the final forced coefficient is also correct: both diagonal entries are one, while that coefficient is at least one.

The proof uses positive integral diagonal deficits, strictness on negative-edge pairs, and the two literal corrections. It does not need the diagonal upper or sum bound or proper-triple positivity in this branch. Lowered nonedge coefficients and diagonal increments only increase the actual form on the nonnegative orthant; the note makes no unsupported claim about their Loewner order.

## General weighted star criterion

The final version uses a strictly positive edge vector γ throughout equations (9)–(14). Its weighted simplex is compact and excludes the zero vector. Positive diagonal entries and nonnegative off-diagonal entries make `zᵀHz` strictly positive there, so its minimum μ exists and is positive.

Eliminating the hub gives equation (11) exactly. For nonzero nonnegative leaf masses, normalization by `γᵀz` shows that copositivity is equivalent to `μ≥1/p`; the minimizing hub mass remains nonnegative. At a simplex boundary point, at least one leaf is absent, so the proper-support premise gives `zᵀHz≥1/p`.

If `μ<1/p`, a minimizer must therefore be interior. Lagrange stationarity and the weighted normalization give `Hz=μγ`. If H were singular, a nonzero kernel vector k would satisfy `γᵀk=0`. Because γ is strictly positive, k has both signs. Sliding the positive minimizer along k until a coordinate first vanishes preserves the weighted sum and quadratic value while remaining nonnegative. This contradicts the boundary inequality. As H is positive semidefinite, its resulting nonsingularity means positive definiteness.

It follows that `v=H⁻¹γ=z/μ>0` and `τ=γᵀv=1/μ>p`. Conversely, the positive vector `(1,v)` has quadratic value `p−τ`, proving the negative direction in equation (14). The criterion therefore treats singular H and nonpositive coordinates of its inverse vector explicitly: either rules out noncopositivity under the stated proper-support premise. Those alternatives are not silently upgraded to positive semidefiniteness.

When H is positive definite and `τ=p`, the Schur complement is zero. The full matrix is then positive semidefinite with null vector `(1,v)`, as stated. The proof retains semidefinite proper faces throughout and does not divide by a possibly singular H before proving invertibility in the negative case.

## Integral all-six star

The reciprocal sum in equation (15) belongs to the diagonal lower leaf matrix. It is not identified with an unrestricted inverse sum of the actual H. The equation itself is exact, and reciprocal sum at most p gives a positive semidefinite lower form.

For `p≥3`, the sum is at most three. For `p=2`, strict excess over two requires two deficit-one leaves. The total-deficit and upper bounds force the remaining leaf deficit to be five. The low-centered implication supplies the coefficient between the two ones, and equation (16) expands correctly to the resulting lower form. Its combined-leaf reciprocal capacity is `1+1/5<2`.

For `p=1`, strict hub-leaf pairs force all leaf deficits at least two, and their sum is at least eight. A sorted triple beginning with three, or with `2,4`, has reciprocal sum at most one. Beginning with `2,2` leaves exactly `224,225`; the high-centered implication restores a coefficient at least one between the two twos. The corrected block has inverse sum `2/3`, and adding `1/t` gives a value strictly below one for `t=4,5`. The resulting lower full forms are positive definite.

The only remaining ideal negative triples are `233,234,235`. Every positive integral leaf coefficient is at least one. Retaining one at one and lowering the others gives a positive definite two-by-two leaf block whose inverse sum is `(a+b−2)/(ab−1)`, with positive minimizing coordinates. All three bounds in the table check:

* A corrected `2,3` pair gives `3/5+1/t≤14/15`.
* A corrected `2,t` pair gives `t/(2t−1)+1/3≤14/15`.
* A corrected `3,t` pair gives `(t+1)/(3t−1)+1/2≤1`, with equality only at `t=3`.

The equality lower matrix has the stated positive null vector `(4,2,1,1)`. It is positive semidefinite and is not a negative target. Larger or additional nonnegative leaf coefficients increase the form on the orthant.

Within this all-six hub section, equation (18) correctly gives `B=33−∑C_ij` over leaf pairs. Thus any positive leaf coefficient closes the star, and the only unclosed matrices have all three leaf coefficients zero and crossing sum 33.

## Forest containing seven

The endpoint Schur reduction (20) is exact for the ideal weighted path. Both eliminated endpoint diagonals are positive.

If the central edge has magnitude two, orient one interior endpoint to have deficit five. Its outer-edge cost is at most `4/3`, giving residual at least `11/3`. At the other interior vertex, deficit three or four loses at most one: an outer seven forces its endpoint deficit to be five, and an outer six has cost at most one. Deficit five loses at most `4/3`. Thus the other residual is at least two and their product is at least `22/3>4`, proving a positive definite residual block.

If the central edge has magnitude one, orient an outer seven to the first edge. Its incident interior residual is at least `11/5`, attained in the lower-bound calculation `3−4/5`. At the opposite interior vertex, deficit one permits only an outer six and forces its endpoint deficit at least two by strict pair positivity. This gives residual at least `1/2`. Deficits two through four lose at most one, and deficit five loses at most `4/3`, giving larger residuals. Their product is therefore at least `11/10>1`. These two cases exhaust weighted paths containing seven, and both ideal path matrices are positive definite.

For a star containing seven, the hub deficit is at least three. At hub deficit three or four, every seven leaf has deficit five and contributes `4/5` to the Schur cost; every six leaf contributes at most one. Because at least one edge is seven, the total is at most `14/5<3≤p`. At hub deficit five, every leaf contributes at most `4/3`, giving total at most four, strictly below p. Hence all these ideal stars are positive definite.

Restoring the nonnegative nonedge coefficients proves copositivity of the actual weighted paths and stars. The source correctly refrains from claiming that such entrywise restoration preserves positive definiteness. Together with the disconnected argument, this closes every forest containing seven.

## Formal remainder and equality

For the three remaining all-six stars, direct determinant expansion gives `D=t−6`. The proper triple determinants are exactly `1,t−2,2t−3,6t`, and every pair determinant is positive. Thus every proper principal matrix is positive definite.

The table's vectors `(6,3,2,2)`, `(12,6,4,3)`, and `(30,15,10,6)` each multiply to `(-1,0,0,0)` under the corresponding C. Their quadratic values are `−6,−12,−30`. The internal counts and unit scores `77,76,75` are correctly transcribed.

These matrices satisfy the aggregate, principal, and centered restrictions used by this theorem. In the first matrix, the 224 implication permits the coefficient-zero leaf pair and supplies no stronger correction. None has an all-six triangle, so the cited all-six face exclusions do not directly remove it. The final source keeps this formal remainder separate from actual old-pair feasibility and makes no further realization or counterexample claim.
