# Fifth row review

## Verdict

**PASS.** Lacia independently reviewed the complete frozen [fifth-row note](row-fifth-row.md), whose SHA-256 is `0041d0a86ae8f928b2e8c1b5f908cfddc0cdeb72f8211724da0a3ea8e46c3b72`. The seed legality, equality identity, analytical calibration, monochromatic star extension, five-path argument, and necessary diagonal-loss bound are correct within the stated five-row scope.

This review read the complete [entry](../ENTRY.md), the literal `present()` predicate, and the relevant prior analytical proofs. All mathematical verification used hand reasoning and source inspection. No mathematical program, model import, enumeration program, native solver, or proof checker was executed. Only this new review file was written by this reviewer. The frozen main note was not edited.

## Source

The following source identities were read or used as retained analytical dependencies. Their hashes identify the versions supporting this review.

| Source | SHA-256 |
| --- | --- |
| [Entry](../ENTRY.md) | `12827446f6d9bb6c137a4ce3d6745de11111122b5f2830bd7a99eb9c100aebd1` |
| [Literal row-link model](row-link-model.py) | `2dd57647be2d0d5909e3b57ceb612ecda25eea78606e3fd2042702eef1762a17` |
| [Row mass mechanism](row-mass-mechanism.md) | `c986ddf74433d838cd01adde98f73197ab5ab0e48254f085ab535fcd189c1afa` |
| [Row count geometry](row-count-geometry.md) | `1e89fa32c3a1c9ec2db0c1ff499108f99a3af5e329eb2d74c39dd81e6ee91547` |
| [Star frontier](row-star-frontier.md) | `ebb11ecbe4fa910f973ee1cfe4f44fb1f77e74e7dd988f3dfa7958a5d8e982bb` |

The main note extends prior two-row and nonmonochromatic-star lemmas. This review checked their relevant proof steps and their dependence only on the selected rows; it does not attribute those earlier results to a new finite computation. The new monochromatic-star and five-path arguments were checked directly.

## Legality

The translation of `present()` into the two occupied columns \(L,R=L+1\) is exact. A triple of shape \(LLR\) needs a blue highest L position, and a triple of shape \(LRR\) needs a red highest R position. The final conditional removes the surviving blue-left/red-right pattern precisely when the singleton comes before both members of the repeated-column pair.

Each four-position occupancy argument is sound.

* With four positions in one column, presence of \(abc\) and \(acd\) forces the colors of \(b,c\) to agree, so \(bcd\) is absent.
* With three positions in one column, survival of \(abx\) and \(bcx\) through the directional test gives the same required color to \(a,b\). Therefore the same-column face \(abc\) is absent, regardless of the remaining conditional.
* With two positions in each of L and R, survival would make the highest L position blue and the highest R position red. Whichever comes first is the singleton of a face deleted by the final conditional. Their opposite colors force different rows, so a row tie cannot invalidate this comparison.
* With occupancies two, one, one, the two faces using the repeated pair require opposite colors from its same highest position. They cannot both survive.

These cases exhaust four positions in three columns. They remain valid when positions have identical labels: no step requires distinct labels, and homogeneous rows resolve every potentially relevant ordering tie. In particular, \(iii\) is absent for every label. The proof therefore establishes the literal multiset legality required for the retained template convention, for any finite homogeneous row sequence and hence for RBRBR.

## Equality and calibration

The count of 15 accepted indexed column assignments for every ordered triple of rows is correct. There are six all-column assignments and \(3\varepsilon\) same-column assignments. Among the 18 two-column assignments, the directional test retains nine. The final conditional removes exactly the three choices whose singleton belongs to the earliest row when the first two row colors differ. If the first two rows tie, their colors agree and this deletion count is zero. If only the lower two rows tie, the upper singleton still strictly precedes them and the count is unchanged.

Thus the count is \(6+3\varepsilon+9-3\varepsilon=15\), including every repeated-row case. Summing over ordered row triples gives

\[
K=15S^3,\qquad Q=3S,\qquad K/Q^3=5/9
\]

for \(S>0\). Nonnegative row masses are permitted in the polynomial identity.

The five-unit-row calibration also checks directly.

* There are 15 labels, \(S=5\), \(Q=15\), and \(K=15\cdot125=1875\).
* Fix a doubled label in row \(r\). Let \(u\) count higher rows of the opposite color. Exactly \(u\) third labels in the same column are accepted. In the permitted neighboring column, the final conditional removes precisely those \(u\) higher opposite-color choices, leaving \(5-u\). Hence each doubled label has five permitted third labels, and there are \(15\cdot5=75\) edges with exactly two equal labels.
* There are no triply equal edges. Every repeated edge contributes three ordered terms to K, and every distinct edge contributes six, giving \((1875-225)/6=275\) distinct edges and 350 old edges in total.
* The number of old unordered pairs with repetition is \(15\cdot16/2=120\). Each distinct old edge gives a different three-variable link clause. Each repeated edge gives a different two-variable clause consisting of its doubled-label loop and its other pair. Consequently clause deduplication does not reduce the count of 350.
* At unit row masses the strict derivative condition is \(W>5S^2=125\). The score is integral, so its strict target is \(W\ge126\).

These are analytical dimensions and a target threshold. They are not an executed preflight, a five-row maximum theorem, or a certificate of a satisfying link.

## Two-row dependency

The retained row-pair lemma applies to any two ordered homogeneous rows and either lower color after normalizing the upper color by reflection. Its necessary zero conditions involve only those two rows, so adding a fifth row cannot weaken them. In particular,

\[
a_r\le5,\qquad a_r+b_{rs}\le10
\]

remain valid. The same source proves that every one-row or two-row principal quadratic form is copositive.

The diagonal-four classification follows from \(a=2m+\ell\), with at most two selected ordinary pairs and at most three loops: its only possibilities are \((m,\ell)=(1,2)\) and \((2,0)\). The internally permissible loops in the first case are exactly the two specified by the row color and the selected pair.

The saturation dependency was checked in the star source. With three cross zeros, two P rows would require four different loop zeros. Two E rows would force the three-zero pattern that fails the lower ordinary-pair requirements. For opposite colors, an upper E row likewise cannot accommodate the two required lower-P loop zeros. The remaining P/E patterns and their transpose give the stated phase rule. The E pair set uniquely determines the red-P or blue-P phase, so phase information propagates through a connected saturated component.

The claimed legal two-row E/E example with zero set \(\{01,10,12,21\}\) is also correct. With both ordinary-pair sets \(\{e_0,e_1\}\) and the upper row red, the eight ordinary-pair conditions are the edges of the cycle

\[
01-11-10-20-21-22-12-02-01.
\]

The displayed four zeros form a vertex cover of this cycle. There are no selected loops, each internal row omits its third ordinary pair, and these conditions cover all two-row old triples that could violate link legality. Thus the example has cross count five. It establishes the insufficiency of phase information alone; it does not claim realizability together with the other blocks of a five-row path.

## Star extension

After reflection and color exchange, every nonmonochromatic ordered triple has one of the retained types RBR, RBB, or RRB. The prior proof addresses every possible center in those types and uses only the selected three rows. It therefore applies equally to their occurrences in RBRBR.

For the new monochromatic red triple 024, both new center possibilities are correct in every ordering.

* For an E center, both P leaves have ordinary pair \(e_0\) and loops 0,2 after rotation. Their cross block has the four distinct loop zeros \(02,21,20,12\), and the upper ordinary pair requires a further zero in \(01\) or \(11\). This argument does not depend on the center's position.
* For a P center, orientation from P to each E leaf always gives zeros \(02,11,21\). When P is lower, this follows by transposing the same-color E/P pattern. Each of the five displayed witnesses has its two incident P pairs selected. The witnesses for leaf cells \(02,20\) use all columns; those for \(00,11,22\) have a red repeated-column pair and its predecessor singleton. The final conditional cannot apply because all three colors are red.

Thus the new highest-E and lowest-P possibilities are covered, as well as the center placements already possible in nonmonochromatic triples. The universal star implication is valid on every three-row support of the five-row seed.

## Five-path argument

On diagonal-four rows, each diagonal of C is one, and the row-pair lemma bounds every off-diagonal entry below by \(-1\). Integrality makes the negative entries exactly the saturated pairs. Their graph is bipartite by the P/E classification.

If every same-type pair within a component shares a neighbor, the star bound gives the entrywise comparison with the component sign outer product. Different components have nonnegative cross entries. This justifies the retained PSD-plus-nonnegative decomposition, including isolated vertices.

Otherwise choose a same-type pair without a common neighbor. Its shortest path has even length at least four. A component on at most five vertices can therefore only use a path of length four containing all its vertices. The sole possible bipartite chords are 14 and 25, and either gives endpoints 1 and 5 a common neighbor. The component must be exactly \(P_5\). The limit of five vertices is essential at this step.

The displayed lower matrix \(C_0\) has the correct entries: one on the diagonal and at distance two, minus one along the path, and zero at the remaining nonedges. Both expansions of its quadratic form are exact. If \(P\ge N\), the first expansion is nonnegative term by term. If \(P<N\), the inequality \(ad+be<ae\) would force \(a,e>0\), \(b<a\), and \(d<e\), contradicting \(N>P\). Hence the second expansion is nonnegative. This proves copositivity, and the entrywise surplus preserves it on nonnegative vectors.

The claimed obstruction to a PSD-plus-nonnegative decomposition of \(C_0\) is also correct. In any such decomposition, the PSD diagonal entries lie between zero and one. Each path entry would be at most minus one, so the PSD Cauchy inequality forces unit endpoint norms and equality at every edge. Along the connected path, the Gram vectors must alternate between one unit vector and its negative. The resulting entry 15 is one, which is incompatible with the zero entry of \(C_0\) and a nonnegative remainder.

This last result concerns the abstract lower matrix. It does not establish that any literal legal link attains \(C_0\), or that every actual five-row link matrix needs a decomposition beyond PSD plus an entrywise nonnegative remainder.

## Diagonal loss and scope

A diagonal-five coordinate has zero diagonal in C and nonnegative off-diagonal entries by the pair bound. Deleting it from a nonnegative mass vector cannot increase the quadratic form. After deleting all such coordinates, the proved diagonal-four exclusion therefore closes every link whose five diagonal counts lie in \(\{4,5\}\).

An improving link must have a negative support of size at least three by the retained row-pair lemma. After deleting diagonal-five coordinates, at least one retained diagonal count must be at most three, while every other retained count is at most four. The remaining rows outside a selected support have counts at most five. Consequently

\[
\sum_{r=0}^4a_r\le3+4+4+5+5=21.
\]

A minimal negative support cannot contain a diagonal-five coordinate, and it cannot consist entirely of diagonal-four coordinates. Its diagonal sum is therefore at most \(4k-1\) for \(k\in\{3,4,5\}\), as stated.

The conclusion concerns the fixed five-row old edge relation, row masses constant within each row, and the retained old-pair-link extension with outgoing \(xxi\) omitted. It supplies no unrestricted five-row unit-score maximum, no exclusion for supports with smaller diagonal counts, and no counterexample to or proof of the Turán conjecture. It does not extend the graph argument to more than five rows or incorporate any subsequent four-row result. No correction to the frozen note is required.
