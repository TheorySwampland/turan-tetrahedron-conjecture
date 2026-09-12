# Three-label cooperation review

## Status and source

**PASS.** Lacia independently read the entire frozen [primary note](row-three-label-cooperation.md), the complete [entry](../ENTRY.md), the [template statement](../input/statement.md), the literal `present()` and clone-link definitions in the [row source](row-link-model.py), the complete [row-mass mechanism](row-mass-mechanism.md), the [two-label note](row-two-label-low-score.md), and the complete support-at-most-three proof in [Structural reduction](structure.md). The primary note's SHA-256 is `f6a23f46882658c72b50d5c59263caaceb46bd67da9f1c99e56af10555c61e12`. Read-only SHA-256 checks agree with every source identity in its provenance table.

The result closes full-clone three-label extensions and the stated wider internal-pair family. It supplies exact compatibility and coefficient tests for the remaining setting; it supplies no cooperative improving construction. There is no mathematical blocker in the frozen note.

This review used hand derivation and source reading. No mathematical program, import, AST processing, enumeration, native solver, proof checker, or replay was run. Source reading, file hashing, and writing this review do not provide execution evidence for a mathematical candidate. The only file created or modified by this review is this new review file.

## Literal compatibility

The compatibility list is necessary and sufficient under the stated premises: the old seed and each old-pair link are separately legal, all repeated-new-label/old-label edges are omitted, and the induced new-only template is legal.

For two distinct new labels and two distinct old labels, the four faces are exactly the two individual-link edges and the two mixed edges. Repeating the old label reduces this to the displayed common-loop prohibition. Omitting that prohibition would leave a gap, but the note retains it. Repeating a new label instead supplies an absent outgoing face. With three distinct new labels and one old label, a tetrahedron occurs precisely when the new-only distinct triple and all three mixed memberships are present. Any repetition among those three new positions gives an absent outgoing or pure repeated face. Zero, one, or four new positions are covered by the separately stated legality premises. This accounts for every four-label multiset.

The new-only conditions are also complete: opposite repeated-edge arcs are forbidden, and a present distinct triple forbids two outgoing arcs from one vertex. Pure repeated triples are absent throughout.

## Numerator and insertion criterion

The coefficients in the primary note's identity (2) respect the ordered numerator. An old-pair loop contributes once to its link score and receives coefficient three after insertion; an ordinary old pair contributes twice and therefore receives coefficient six. Each mixed edge has three distinct labels and coefficient six. With outgoing edges omitted, these and the induced new-only numerator exhaust the new contributions.

Expanding the total-mass cube cancels the old constant and the zero-deficit linear contribution, leaving exactly

\[
F=-27\sum_j a_j\delta_j-45St^2+54\sum_{j<k}a_ja_kT_{jk}+9K_N-5t^3.
\]

Thus the fixed-ratio formula is \(F=t(-27\Delta+Ht-Gt^2)\), with the displayed definitions of \(\Delta,H,G\). Nonnegative individual deficits are equivalent to nonimprovement of each individual restriction for every positive insertion mass, since a negative deficit produces a positive linear term at sufficiently small mass.

The retained three-label theorem is sufficient for \(G\ge0\), and its equality classification is valid. The hand review checked its two-arc in-star reduction, directed-cycle polynomial decomposition, and absent-triple tournament argument. For the latter, the transitive bound reduces to the stated cubic in the tail mass; its derivative roots and critical values are correct. With positive new ratios and the distinct triple absent, \(G>0\).

The common-support argument forces that absence whenever \(H>0\). Consequently there is no missing exceptional case with \(H>0,G=0\) in the finite-mass test. Maximizing the bracket, rather than claiming to maximize \(F\), correctly gives the existence criterion

\[
H>0,\qquad H^2>108\Delta G.
\]

Equality in the second comparison gives zero margin. When all deficits vanish, the criterion reduces to a positive quadratic direction and permits sufficiently small positive mass. A positive deficit gives \(\Delta>0\) at every fixed positive ratio and excludes arbitrarily small insertion at that ratio. Rational inputs make the displayed successful bracket-maximizing mass rational; denominator clearing preserves legality and strictness for an already legal pattern.

## Common support and coefficient maximum

At an old label outside the common mixed intersection, at most two mixed ratio-products occur. Their sum is at most one quarter because two edges on three new labels share a center. At a label in the common intersection, the sum of all three products is at most one third. These upper bounds may be summed without assuming their simultaneous attainment. The result is exactly

\[
H\le\frac92(U_I-S).
\]

Hence common mass at most \(S\) excludes improvement, including its equality boundary. A present \(xyz\) forces empty common intersection and gives the strict quadratic loss claimed in (7). For any two old positions in the common intersection, including a repeated old label, simultaneous selection by two individual links violates the corresponding mixed compatibility condition. Their selections there must therefore be pairwise disjoint.

The three-coefficient simplex calculation is exact. If one coefficient is at least the sum of the other two, the displayed bound by one quarter of that coefficient is attained on the appropriate boundary edge. Its value is below the improvement threshold because every coefficient is at most \(3S\).

Under strict triangle inequalities, for example,

\[
0<V+W-U<2\min(V,W)\le2\sqrt{VW},
\]

so \(D>0\). Eliminating one simplex coordinate gives the stated negative-definite Hessian. The stationary numerators in (8) are positive and sum to \(D\). Substitution into the stationary equations gives the common derivative \(2UVW/D\), and homogeneity then gives the maximum \(UVW/D\). Thus the strict threshold (10) is both necessary and sufficient for a positive quadratic direction, including exclusion of all dominant-coefficient boundary cases.

Monotonicity in the coefficients justifies comparison with \((2S,2S,3S)\) whenever two mixed masses are at most \(2S\). Its determinant expression is \(15S^2\), its maximum is \(4S/5\), and its quadratic coefficient is at most \(-9S/5\). Improvement therefore requires at least two mixed masses strictly greater than \(2S\). With positive deficits, maximizing this quadratic alone need not optimize the finite-mass criterion, as the note explicitly states.

The child reviewer `/root/row_equality_space/five_row_seed/literal_legality` independently read the entire primary note and checked this common-support argument and every case of the simplex maximum and threshold. Its hand review also passed without a blocker.

## Clone and identity link

The full-clone row lemma is correct for every target row, including coincidence of the clone image with a target-row label. The pair avoiding the clone column gives an all-column old edge. Exactly one of the remaining two pairs passes the directional exclusion. An earlier clone leaves distinct-column target cells in the last two positions, whereas a clone in or below the target row gives equal colors to both highest column occurrences. The final deletion therefore cannot remove the surviving pair.

Two such restrictions share an ordinary pair. Literal mixed compatibility forbids selecting both endpoints, giving at most two mixed-support cells in each old row and \(T_{jk}\le2S\). The same intersection argument requires only two selected ordinary pairs per row in each link, so its wider stated scope is valid. Loops add restrictions and cannot weaken this conclusion. Together with the new-only bound and \(ab+ac+bc\le t^2/3\), it yields exactly

\[
F\le-27\sum_j a_j\delta_j-9St^2<0.
\]

The polynomial-identity corollary is also valid. Equality \(W(z)\equiv5S^2\) on the positive row-mass cone equates polynomial coefficients, giving diagonal coefficient five in each row. The retained internal constraints follow from the old all-column edge and the cyclic repeated-edge rule: \(m\le2\), and the selected ordinary pairs forbid distinct loops, giving \(\ell\le3-m\). Therefore \(2m+\ell=5\) forces \(m=2,\ell=1\). Three identity links have zero deficits and satisfy the wider obstruction. Equality at a single positive row-mass vector does not justify that coefficient comparison, and the note does not make that inference.

## Remaining scope

The final scope is accurate. An actual improving omitted-outgoing pattern under nonnegative individual deficits must omit \(xyz\), have common mixed mass greater than \(S\), have at least two mixed masses greater than \(2S\), and satisfy the finite-mass inequality at a positive ratio. Every mixed support of mass greater than \(2S\) contains a whole old row; its two links cannot both retain two ordinary pairs in that row. Deleting clone edges can remove this intersection premise while retaining nonnegative deficits, so the full-clone proof does not close every deleted-clone family.

The corner \(T_{xy}=T_{xz}=T_{yz}=3S\) forces all three links to be pairwise disjoint on every ordered old pair, including loops. Their scores then sum to at most \(9S^2\), contradicting zero deficits and implying total deficit at least \(6S^2\) in general. This correctly prevents the formal positive quadratic at that corner from being presented as an actual zero-deficit construction. The note does not claim that a coefficient inequality proves realizability or that all positive-deficit patterns are excluded.

The best actual verified density remains \(5/9\) in the retained record. Arbitrary three-label cooperation, outgoing repeated-new-label/old-label edges, and changes to the old seed remain outside the proved exclusion. The frozen primary note is approved with precisely that scope.
