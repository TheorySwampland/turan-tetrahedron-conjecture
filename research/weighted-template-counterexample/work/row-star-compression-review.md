# Star compression review

## Verdict

**PASS by independent hand review.** The matrix lemma, its application to every finite ordered sequence of homogeneous red/blue rows, the exact extension inequality, and both diagonal-count consequences are valid as stated. No issue requiring a change to the reviewed note was found.

Reviewed note: [row-star-compression.md](row-star-compression.md).

Reviewed SHA-256: `0898cc5c565480efb1f108ceb9f28a0bf26a849bce8857d300837630ec649701`.

Lacia read the complete [entry](../ENTRY.md), the reviewed note, and the relevant pair, star, monochromatic, seed, and literal-predicate sources. This review used source inspection and hand proof only. No mathematical program, model import, enumeration, solver, proof checker, or external search was run. A separate reviewing agent independently checked the arbitrary-row application from the retained sources, also without mathematical execution. No existing source or evidence was changed.

## Matrix argument

For two positive coordinates with `C_ik≥1`, the sum-preserving transfer has quadratic coefficient `2(1−C_ik)≤0`. Its interval endpoints remain nonnegative, preserve total mass, and each remove exactly one positive coordinate. Concavity ensures that an endpoint has value no greater than the initial negative value; equality of the coefficient to zero causes no exception. At most the original support size minus one transfers can occur.

At termination, two negative edges sharing a vertex would force a coefficient at least one between their distinct leaves, contrary to the stopping condition. The negative graph is consequently a matching with isolated vertices. Every negative-edge block is nonnegative because

\[
u_i^2+u_j^2+2C_{ij}u_iu_j
=(u_i-u_j)^2+2(1+C_{ij})u_iu_j\ge0.
\]

All remaining cross terms are nonnegative. This contradicts the preserved negative value and proves copositivity in every finite dimension, including one-dimensional or empty residual blocks.

The generalization from negative entries equal to minus one is sound because the draft explicitly assumes wedge closure for **every negative entry**, using `C_ij<0` and `C_jk<0`. Closure only for entries equal to minus one would not suffice for that generalization. No bipartiteness, matrix decomposition, or permissible permutation of physical rows is assumed. The mass transfer acts on one fixed matrix.

## Arbitrary row order

The [literal predicate](row-link-model.py) depends on the relative order of the selected rows and their column/color data. Restriction to two or three rows therefore preserves every old edge used by a local proof; gaps or other intervening rows introduce no additional case.

The [pair proof](row-mass-mechanism.md) supplies `a_r≤5` and `a_r+b_rs≤10` for either endpoint, in every two-row color order. Simultaneous color exchange and column reflection preserves the literal predicate, including its final opposite-color exception. After this symmetry makes the highest row red, the three-row words are exactly `RRR`, `RRB`, `RBR`, and `RBB`. The [nonmonochromatic proof](row-star-frontier.md) covers the last three words with every center; the [monochromatic proof](row-fifth-row.md) covers the first with every center. This verifies the universal local implication used by the draft for every finite homogeneous color sequence.

On rows with `a_r=4`, the matrix `C=5J−A` has diagonal one, off-diagonal entries at least minus one, and integer negative entries exactly minus one. The universal star implication turns any two incident negative coefficients into a leaf coefficient at least one. These are precisely the matrix lemma's hypotheses.

A row with `a_r=5` instead has zero diagonal deficit and nonnegative incident deficits. Deleting its coordinate cannot increase the quadratic value, regardless of the other row counts. In a `{4,5}` profile the residual matrix is the copositive diagonal-four block. Zero-weight rows cause no difficulty; in fact, the same conclusion holds when lower diagonal counts occur only on zero-weight rows.

## Extension and support bound

The arbitrary-row seed identity is already established in the [seed proof](row-fifth-row.md). For `S=∑z_r`, an omitted-`xxi` extension of new mass `t` has

\[
Q'=3S+t,\qquad K'=15S^3+3tW(z).
\]

Expanding the cube gives exactly

\[
9K'-5(Q')^3
=27t\bigl(W(z)-5S^2\bigr)-45St^2-5t^3.
\]

The established bound `W(z)≤5S²`, together with `S≥0` and `t>0`, makes this strictly negative. Thus the conclusion holds for every positive new mass, rather than only for an infinitesimal perturbation. Density of the nonempty old seed uses `S>0`, as the draft states.

For an arbitrary improving link, a negative vector has a support minimal under inclusion. The pair inequalities exclude support sizes one and two. Any count-five coordinate could be removed without increasing its negative value, so minimality excludes count five. If all remaining counts were four, the new theorem would exclude negativity. Hence a minimal negative support of size `k≥3` has all counts at most four and at least one at most three, proving `∑_{r∈I}a_r≤4k−1`. Every other row has count at most five, so

\[
\sum_{r=1}^{n}a_r
\le4k-1+5(n-k)
=5n-k-1
\le5n-4.
\]

These are necessary conditions for improvement, not additional legality constraints. The selected-support inequality requires minimal negative support, exactly as stated. For at most two rows there is no negative direction.

## Scope

The theorem concerns a fixed legal old-pair link, homogeneous row masses, the retained old-edge seed, and an extension omitting all `xxi` edges. It establishes an arbitrary-row exclusion for diagonal counts four and five. It makes no assertion that supports with positive lower diagonal counts are copositive, realizable, or improving, and does not settle constructions with altered old edges, unequal masses inside rows, or a different extension family. The ordinary strict counterexample objective remains open.
