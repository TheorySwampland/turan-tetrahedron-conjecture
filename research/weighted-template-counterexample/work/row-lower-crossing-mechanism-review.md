# Independent review of the internal completion and loop-only inequality

## Decision

**PASS.** Lacia independently read and checked the complete final [primary proof](row-lower-crossing-mechanism.md), pinned to SHA-256 `55230cb73059967f764c67dddf60c197a0bdc3f818187b2ca6ee30ac8b307d1c`. Its literal loop restriction, exhaustive aggregate argument, quantitative constants, arbitrary-link deletion consequence, exact local maximum, and canonical tie rule are sound within the stated model. No mathematical blocker remains.

This review used source reading, hand reasoning, and file metadata only. No mathematical program, model import, enumeration, formula generation, compilation, native solver, proof checker, or historical replay was executed. Lacia read the complete [entry](../ENTRY.md). The reviewed source dependencies include the actual `present()` and `pair_data()` definitions in [row-link-model.py](row-link-model.py), the complete [internal factorization proof](row-internal-factorization.md), and the complete [exceptional triangle cover](row-triple-cover.md). The retained triple-deficit premise and current report were checked for the scope of their cited claims.

| Source | SHA-256 |
| --- | --- |
| Primary proof | `55230cb73059967f764c67dddf60c197a0bdc3f818187b2ca6ee30ac8b307d1c` |
| Literal row-link model | `2dd57647be2d0d5909e3b57ceb612ecda25eea78606e3fd2042702eef1762a17` |
| Internal factorization proof | `1f7cb797074706cdb2cc8692d97112cdb53f9d21cc71271813b014292b4d083c` |
| Exceptional triangle cover | `daed7d284cac39e902b0c3da7ef07da61bd64aa62417f6b7a83ec7bad7c743c7` |

## Literal premise

The model's clauses use the same Boolean variable for repeated appearances of a pair. An actual old edge `(u,u,v)` therefore requires a missing loop `uu` or crossing `uv`. Omitting every edge with the new label repeated disposes of four-label multisets with two or more new-label occurrences; it creates no extra interaction between internal masks. Deleting selected link pairs preserves legality.

The three forced-zero entries in the primary table agree with the full predicate. After normalizing the upper row to red, an upper loop i forces `(i,i−1)`: the initial red deletion fails, and the two bottom positions have different columns, so the final deletion also fails. A lower red loop j forces `(j−1,j)`: its singleton is the predecessor and the highest left-column position is red. A lower blue loop j forces `(j,j)`: the highest two same-column positions have different colors. The column reflection with color exchange covers an originally blue upper row, including the final deletion condition. The proof neither reverses physical row order nor assumes unrestricted row permutation symmetry.

The upper and lower zero sets occupy different cyclic offset classes and are injective within each endpoint. Thus `b_ij≤9−ℓ_i−ℓ_j` holds even before ordinary internal pairs are removed. In the loop-only family this becomes the stated count bound with `a_i=ℓ_i∈{0,1,2,3}`. The triangle premise is the unconditional four-support bound, including the exceptional physical RRB support covered separately. The subsequent aggregate argument uses only these bounds, integral internal counts, and integral crossings between zero and nine.

## Aggregate inequality

The comparisons correctly apply on nonnegative vectors. Dropping a nonnegative mixed coefficient lowers a quadratic form there; the primary does not claim the original matrix is positive semidefinite or that its norm comparison holds on arbitrary real vectors. Its positive semidefinite claims concern the displayed lower matrices. The weighted diagonal-dominance proof follows by congruence and a sum of edge squares. Direct expansion confirms the endpoint-contraction identity, including both the linear-in-u outside term and the coefficient of `u²`.

For three rows, every two-row principal form of `D=C−I` is copositive because a negative coefficient `−p` has both endpoint diagonals at least p. A crossing eight or nine has nonnegative outside coefficient sum by the triangle bound, so contraction establishes the claimed three-row norm bound without relying on the earlier proper-support theorem.

When all crossings are at most seven, the count-seven graph has zero, one, or two edges. These cases exhaust three vertices because three sevens violate the triangle bound. The zero-edge weighted dominance test is valid for all four possible internal counts. In the one-edge case, the two outside coefficients sum to at least minus one and are individually at least minus one; integrality allows at most one further negative edge. The stated worst-case leaf counts give the three positive Schur complements `1, 7/6, 2/3`. If that light edge is absent, the heavy two-row block is positive definite: its endpoint counts sum to at most two, making its determinant strictly positive. In the two-edge case the leaf coefficient is at least one; the positive leaf block and Schur complements `4/3, 1, 2/5` verify the lower matrix. Thus `zᵀCz≥∑z_i²` on three nonnegative coordinates is established in every case.

For four rows with crossings at most six, the strengthened comparison uses `C−I/8`. Its four scaled diagonal bounds are `39/8, 31/8, 207/64, 3`, while the maximum negative-neighbor sums are `24/5, 27/8, 3, 3`. Each inequality holds. The restrictions on neighbor counts follow directly from a negative coefficient requiring endpoint count sum at most three. This proves the uniform `S²/32` bound in that case.

For a crossing eight or nine, the endpoint and outside estimates in equation (16) are correct. The new three-row norm bound and contraction leave `t²+y²+w²+2u²`; weighted Cauchy gives the denominator five. For maximum crossing seven, they leave the expression in equation (19). Writing S with coefficient vector `(1,1,3)` gives denominator eleven. Cauchy remains valid if `2u−V/2` is negative. These three four-row cases cover every crossing pattern, and their smallest constant is `1/32`.

Deleting ordinary internal pairs leaves the crossings and loops unchanged and reduces the ordered score by exactly `2∑m_i z_i²`. Consequently equation (2a), its strict necessary condition `∑m_i z_i²>S²/64`, and the conditional stronger subtractions for maximum crossing seven or at least eight follow for arbitrary actual links. These are necessary inequalities, with no sufficiency assertion.

## Internal maximum and scope

Availability is defined by the complete exact crossing assignment and actual two-row old-edge clauses. It is not inferred from aggregate counts. The retained factorization makes these restrictions individual bit prohibitions, while the within-row predicate gives exactly three disjoint loop/ordinary exclusions and the prohibition on selecting all three ordinary pairs.

Starting from every available loop, selecting available ordinary i gives gain `2−L_i`; its conflicting loop is unique. Therefore the optimal completion takes at most two gains, q of the available gains being two and the remaining `p−q` being one. This proves `ℓ+min(2,p)+min(2,q)`. The three displayed dual values are respectively `p+q`, `2+q`, and `4`, and their minimum agrees with that formula.

Every gain is positive, so every maximum selects `min(2,p)` ordinary bits. Among equal-score choices, the signed changes in equation (24) are additive on disjoint bit positions. Ordering by decreasing gain and then increasing signed mask change therefore gives the smallest unsigned six-bit integer among maxima. As a separate hand control, all available bits give canonical red mask 19 and blue mask 14, each of score five, in agreement with the retained factorization convention.

The four maxima coexist legally by factorization and dominate all other completions in diagonal score. Neither this representation nor the loop-only gap closes every crossing skeleton supporting ordinary pairs. The primary correctly distinguishes selected loops from an equal aggregate count obtained using ordinary pairs, includes zero masses and nonmaximal masks, and keeps the fixed RBRB seed, homogeneous within-row masses, one added label, and omitted `xxi` and `xxx`. It supplies no actual improving link or finite template above `5/9`; the broader counterexample objective remains open.
