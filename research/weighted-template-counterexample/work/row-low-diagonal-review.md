# First low-diagonal row stratum review

## Status

Lacia independently read the complete [low-diagonal note](row-low-diagonal.md), the full exploration entry, the preceding [geometry argument](row-count-geometry.md), and the [star frontier](row-star-frontier.md), and checked the new argument against the literal old-edge rules. The reviewed main-note SHA256, supplied by the lead, is `c631044c62c387be43ee38285ed1248855abaaa0112a9a22d2fbcc633571ef23`. The mathematical review is PASS, with no outstanding blocker.

The review covers the exact aggregate obstruction, every pair phase and row order, the exclusion of all three-row diagonal patterns `(3,4,4)`, and the necessary total diagonal bound 15. One bounded independent analytic subagent checked the Q/P pair classification and all eight normal plus four exceptional Q/E cases. The lead independently developed and checked the Q/P-centered argument. Only source reading and hand reasoning were used; no mathematical program, enumeration program, import, native solver, support checker, or determinant evaluation was executed. Only this new review was written.

## Aggregate

For the count-three mass x and count-four masses y,z, the complement has diagonal `(2,1,1)` and mixed coefficients p,q,t that are integers at least minus one. The stated copositivity classification is exact.

If t is nonnegative, the form dominates `(x-y)²+(x-z)²`. If t is minus one and p+q is nonnegative, either both low-row mixed coefficients are nonnegative, or exchanging y,z reduces to p equal to minus one and q at least one. The form then dominates `(y-z-x)²+x²`. In the remaining case, evaluation at `(1,2,2)` gives `2+4(p+q)≤-2`.

Thus the only dangerous aggregate pattern is a count-six pair between the two count-four rows, together with low-row cross counts `(6,5)`, `(5,6)`, or `(6,6)`. The displayed formal matrix indeed has weighted score 127 against threshold 125 at `(1,2,2)`. Its presentation correctly makes no realizability claim.

## Pair phase

The internal types exhaust the possible diagonal scores: count four means P with one ordinary pair and two loops, or E with two ordinary pairs and no loops; count three means L with three loops, or Q with one ordinary pair and one permissible loop. A type-L row and a type-P row force five distinct cross zeros directly, which already excludes the dangerous aggregate pattern for L.

At a count-six Q/P pair, normalize P to red with ordinary pair `e_0` and loops 0,2. The complete table is correct: a red Q has ordinary pair `e_1`, loop 1, and P-oriented zero set `Z={02,01,21}` in either row order; a blue Q has ordinary pair `e_0`, loop 1, and zero set `N={02,11,21}`, with P above Q. The opposite-color reverse order is impossible. The cyclic rotation and transposition used in the reverse same-color derivation have the stated signs and coordinates.

The Q/E table is also complete. An upper red Q with pair `e_0` and either allowed loop 0 or 2 forces N and lower E pairs `e_0,e_1`. The alternative zero pattern `01,12,21` permits only one lower ordinary pair. For upper red E with pairs `e_0,e_1`, the only lower ordinary pair is `e_0`, and the zero set is `Nᵀ={20,11,12}`. A red lower Q may have loop 0 or 2; a blue lower Q must instead have loop 1. This inverse-color exception is retained explicitly, so no unsupported global extension from Q to P enters the proof.

## Three-row compatibility

For Q saturated with P, the same P-normalized phase gives E-oriented zeros N and Q-oriented zeros N or Z. The displayed four triples for each possible highest or middle P position have selected incident pairs under both sets. They force the four leaf-block corners `00,02,20,22`. Their old-edge membership follows from distinct columns, differently colored highest vertices in the same-column cases, or a red repeated-column highest vertex with predecessor singleton. The final exceptional deletion does not remove the latter triples. Q's loop at column 1 forces a fifth zero outside those corners. A lowest P would require a monochromatic triple, which no three-row restriction of RBRB has. This proves the Q/P-centered implication for every ordering.

For Q saturated with E, the normal cases are exhaustive in groups of sizes `2,2,2,1,1`. The independent check confirms all five displayed arguments:

* When both leaves are red above blue E, their column-zero neighbors in E are all selected, and the five listed old triples force `02,11,12,20,21`. The delicate triple `A_1 B_1 E_0` survives because its lowest two columns differ.
* In the second and fourth groups, the two same-column triples have differently colored highest rows and selected incident pairs. Together with P's two loop zeros they force four cells outside `01,11`, so P's ordinary pair adds a fifth zero.
* In the third and fifth groups, the all-column witness forces `21`. Together with the two loop-forced diagonal cells, this gives `00,22,21`, which meets neither of Q's required zero supports `{01,11}` and `{02,12}`. Two further distinct zeros follow.

The four inverse-color cases cover every compatible position and color of P after normalizing E red. Their loop zeros and the two additional witnesses in each table row are correct. In particular, for ordered `E_R,Q_B,P_R`, the old triple `E_0 Q_2 P_0` has the exceptional color orientation but different lowest columns, so it remains present. Every witness uses selected incident pairs and adds a zero distinct from the three loop-forced cells.

No normal E-highest case was omitted: P below E must have the same color, and the remaining opposite-color Q is then exceptional. The other missing E-middle arrangements violate the saturated P/E order condition or belong to the explicit exception table. The eight normal and four exceptional instances therefore exhaust all twelve compatible Q/E role-and-color cases.

Both saturated branches force the remaining cross count to be at most four. Together with the L argument, they exclude every dangerous aggregate pattern and prove copositivity on every `(3,4,4)` support.

## Diagonal loss and boundary

A count-five row has zero diagonal and nonnegative incident entries in C. Removing its mass cannot increase a nonnegative vector's quadratic form, so a minimal negative support cannot contain it. The pair theorem excludes supports of size at most two.

A negative three-row support cannot contain count five either, since deleting it would leave a negative support of size at most two. Its counts are consequently at most four. Excluding `(4,4,4)` and `(3,4,4)` leaves selected diagonal sum at most ten; the omitted fourth row contributes at most five. A minimal negative four-row support already has diagonal sum at most 15 by the star frontier. Thus every strictly improving legal link has total diagonal sum at most 15.

This remains a necessary condition for improvement, not a universal diagonal bound on all legal links. The note correctly leaves the four-row pattern `(3,4,4,4)` unresolved: copositivity of every three-row restriction does not by itself imply full copositivity. No new encoded cutoff, actual improving link, or resolution of the original Turán problem is asserted.
