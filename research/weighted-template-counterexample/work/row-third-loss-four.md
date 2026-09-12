# Four-row third diagonal loss

## Result and premise

Every actual legal old-pair link on the fixed RBRB seed with diagonal-count multiset `(1,4,4,4)` has copositive deficit matrix `C=5J-A`. This follows from the completed [proper-support closure](row-triple-closure.md) and its [full-support consequence](row-four-support.md), without a unit-score premise.

The same conclusion holds for `(2,3,4,4)`, using the following strengthened literal implication in every row placement:

\[
a_r=3,\quad a_s=a_t=4,\quad b_{rs}=b_{rt}=6
\quad\Longrightarrow\quad b_{st}\le4.
\tag{L}
\]

Premise (L) is established by the separate [low-center literal proof](row-low-centered-equality.md) and its [independent review](row-low-centered-equality-review.md). Their frozen SHA-256 values are `9bf94bb41be322cf8005c96c668bba84bdac274935d4938ec74b71a8665addae` and `369f6057f3202f7e185d81d6ee2886d0967da55b2e0f8847dd6aa25db62df19f`, respectively. That proof covers all internal count-three and count-four types and all row placements in the fixed RBRB seed. The older three-row copositivity theorem alone does not imply (L).

The two exclusions leave only `(3,3,3,4)` at the established total-diagonal-13 boundary. They do not lower the global bound to twelve, since that remaining stratum is outside this note. Neither exclusion needs a unit-score premise.

Lacia read the complete entry and the retained support results. An independent hand analyst checked the reduction, both signs of the low-to-low coefficient, and the separate `(1,4,4,4)` case; a [full-note review](row-third-loss-four-review.md) records the final audit. No mathematical program, model import, enumeration program, native solver, proof checker, or old arithmetic replay was run. No frozen implementation or previous proof was changed.

## Reduction under a negative-value assumption

Fix an actual legal link in either stated diagonal stratum, and suppose its C is noncopositive. The proper-support theorem forces every nonnegative negative vector to have all four coordinates positive. The full-support theorem then gives positive definite principal pairs, so

\[
C_{ij}^2<C_{ii}C_{jj}.
\tag{1}
\]

Every count-four row has deficit diagonal one. For two such rows, integrality and (1) force their mixed deficit to be zero, equivalently their cross count to be exactly five. Thus the count-four principal block is an identity matrix.

This exact block is a consequence of the assumed negative value and proper-support closure. It is not claimed for arbitrary legal non-improving links. Deriving a nonnegative full form under this assumption gives the desired contradiction.

## Two and three with two fours

Let x be the mass on the count-two row, y the mass on the count-three row, and `z_1,z_2` the high-row masses. Their deficit diagonals are `3,2,1,1`. The high block is `I_2` by (1).

Every mixed entry incident to a high row is at least minus one by the endpoint pair bound. The low-to-low entry c is also at least minus one: a cross count at least seven would force the two endpoint diagonal counts to sum to at most four by the [joint pair theorem](row-count-geometry.md), whereas their sum is five.

For `h∈{1,2}`, let `α_h` be one when the x-to-high deficit is minus one, and zero otherwise. Define `β_h` in the same way for y. Replace all nonnegative low-to-high coefficients by zero in a lower bound on the form. This discards only nonnegative terms on nonnegative masses and does not assert a new legal link.

Put

\[
k=\alpha_1+\alpha_2,\qquad
\ell=\beta_1+\beta_2,\qquad
m=\alpha_1\beta_1+\alpha_2\beta_2.
\]

We have `k≤2`. If `ℓ=2`, both count-three-to-high cross counts are six. Premise (L) would force the high-high cross count at most four, contradicting its exact value five. Hence

\[
\ell\le1,\qquad m\le1.
\tag{2}
\]

Completing the two high-coordinate squares gives

\[
\begin{aligned}
F&\ge\sum_{h=1}^2(z_h-\alpha_hx-\beta_hy)^2+G(x,y),\\
G(x,y)&=(3-k)x^2+(2-\ell)y^2+2(c-m)xy.
\end{aligned}
\tag{3}
\]

The integers c satisfy either `c≥0` or `c=-1`.

If `c≥0`, equations (2) give `3-k≥1`, `2-ℓ≥1`, and `c-m≥-1`. Therefore, for nonnegative x,y,

\[
G(x,y)\ge(x-y)^2\ge0.
\tag{4}
\]

The reduced matrix G need not itself be positive semidefinite when its positive mixed coefficient is large. Equation (4) is an entrywise comparison on the nonnegative orthant, which is all that is needed.

If `c=-1`, the low-to-low cross count equals six. A common negative high neighbor would give a `(2,3,4)` triple with all three cross counts six. Its form at masses `(1,1,2)` is

\[
3+2+4-2-4-4=-1,
\]

contradicting the [proper triple exclusion](row-one-two-three-four.md). Thus `m=0`. The two negative-neighbor sets are disjoint subsets of the two high rows, so `k+ℓ≤2`. Write `A=3-k`, `B=2-ℓ`. Both are positive integers, and

\[
A+B=5-k-\ell\ge3,
\qquad
AB\ge A+B-1\ge2.
\]

Consequently

\[
G=Ax^2+By^2-2xy
=A\left(x-\frac yA\right)^2
+\left(B-\frac1A\right)y^2\ge0.
\tag{5}
\]

Here the reduced two-by-two matrix is positive definite. Equations (3)–(5) contradict the assumed negative full value, proving the `(2,3,4,4)` consequence of (L).

## One with three fours

Let x be the count-one mass and `z_1,z_2,z_3` the count-four masses. Their high block is `I_3` under the negative-value assumption. The low deficit diagonal is four, and (1) gives every integer mixed entry absolute value strictly less than two, hence at least minus one. Therefore

\[
\begin{aligned}
F&\ge4x^2+\sum_{h=1}^3z_h^2-2x\sum_{h=1}^3z_h\\
&=x^2+\sum_{h=1}^3(z_h-x)^2\ge0.
\end{aligned}
\tag{6}
\]

This contradiction proves the `(1,4,4,4)` exclusion. It does not use (L) or any score cutoff.

## Remaining scope

At the established improving-candidate bound `∑a_r≤13` with all counts at most four, the diagonal multisets of sum thirteen are exactly `(1,4,4,4)`, `(2,3,4,4)`, and `(3,3,3,4)`. Only the last remains possible. Nothing here proves it improving or copositive, and the global bound remains thirteen.

The formal determinant-minus-one matrix in the [four-support note](row-four-support.md) illustrates the role of the literal premise. Its count-three row has cross count six to both count-four rows, whose mutual count is five. It violates (L), so the reviewed literal theorem excludes its realization by an actual legal link. Its formal negative direction therefore does not contradict this proof. No solver outcome is inferred from this observation.

Both exclusions are actual-link theorems within the fixed RBRB scope. They do not close every four-row stratum or construct a counterexample above `5/9`. This note authorizes no new encoded cutoff or mathematical execution.
