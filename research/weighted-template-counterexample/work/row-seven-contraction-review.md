# Count-seven contraction obstruction review

## Status

**PASS.** Lacia independently read the complete [primary note](row-seven-contraction.md) and checked its matrix, contraction interface, retained literal premises, proper principal matrices, exact witness, normalization, conditional extension data, and placement count by hand. The reviewed primary SHA-256 is 1af3e5bcdd2224522e72a51ed6d57e708de2c3fd148764328453bb2256118cc4. No mathematical or scope issue remains in that version.

The complete exploration [entry](../ENTRY.md), latest [large-cross report](../output/row-large-cross-report.md), [large-cross contraction](row-large-cross-four.md), [proper-support closure](row-triple-closure.md), [full-support criterion](row-four-support.md), and relevant pair and centered-star premises were read as source. A separate analytic subagent independently checked the arithmetic and placement argument without tools. This review used source inspection and hand proof only: no mathematical program, import, AST processing, enumeration, native solver, proof checker, or external search was run. Shell activity only read source and calculated file hashes. Only this new review is written; no earlier proof, source, or evidence is changed.

## Aggregate condition and literal scope

The displayed matrices satisfy \(C_*=5J-A_*\). The diagonal counts are \((1,2,4,2)\), totaling nine, and the cross counts total thirty-five, giving unit score seventy-nine. Every internal count is at most four, the total is below the retained bound twelve and the separately proposed bound eleven, and every endpoint sum \(a_i+b_{ij}\) is at most ten.

The only count-seven edge is \(01\), with endpoint counts \(1,2\). It satisfies both proposed endpoint restrictions as well as the retained joint pair inequality. Its deficit endpoint diagonals are \(4,3\), so their sum is seven. The primary correctly keeps both proposed literal refinements conditional on their separate reviews; the present audit does not establish them.

The triangle crossing sums are exactly \((18,18,18,16)\) in support order \(012,013,023,123\). Hence both triangles incident to the count-seven edge are saturated, with other crossing counts \(6,5\). The corresponding outside deficit sums are both minus one. The triangle deficit sum is at least minus three, whereas the outside sum for a minus-two edge is at least minus one. The primary distinguishes these bounds correctly. The equal-endpoint contraction therefore has a negative outside coordinate and supplies no exclusion here. The minus-two graph consists of one edge.

The absent literal premises were checked against the complete proper-support list. Every classified type I contains two count-four rows; every classified type II contains a count-three row together with a count-four row. The control has only one count-four row and no count-three row. The all-count-four star and both newer centered-star theorems also have absent premises. These observations concern the specified retained implications; they do not claim that all possible literal consequences have been exhausted. An argument requiring all four crossing triangles to be saturated likewise has an absent premise because support \(123\) has sum sixteen.

## Proper principal matrix and negative direction

The six pair determinants are \((8,3,11,3,9,2)\), and the four triple determinants are \((5,21,2,6)\), in the stated lexicographic orders. With positive diagonals, the elementary square decomposition in the retained full-support criterion proves that every proper principal matrix is positive definite. Consequently every nonnegative proper-support quadratic value is nonnegative, including all retained weighted three-row tests. No singular proper-support case is used.

Direct expansion verifies the full identity

\[
x^{\mathsf T}C_*x
=(x_2-x_0-x_3)^2+2(x_3-x_0)^2
+x_0^2-4x_0x_1+3x_1^2.
\]

At \(x=(2,1,4,2)\), both squares vanish and the remaining term is \(4-8+3=-1\). Direct multiplication also gives \(C_*x=(0,-1,0,0)^{\mathsf T}\). This is a strictly positive full-support witness.

The block on \(23\) is

\[
B=\begin{pmatrix}1&-1\\-1&3\end{pmatrix},
\qquad
B^{-1}=\frac12\begin{pmatrix}3&1\\1&1\end{pmatrix}.
\]

Only coordinate zero couples to this block, through \((-1,-1)\), whose eliminated contribution is three. Thus the Schur complement on \(01\) is exactly \(\left(\begin{smallmatrix}1&-2\\-2&3\end{smallmatrix}\right)\), and the full determinant is \(2(-1)=-2\).

Direct multiplication confirms

\[
C_*(28,18,52,26)^{\mathsf T}=-2\mathbf1.
\]

Invertibility and the determinant therefore identify that vector as \(\operatorname{adj}(C_*)\mathbf1\). The formal matrix satisfies the complete determinant/cofactor sign criterion while retaining strictly positive proper minors.

## Normalization and conditional extension

The primitive vector \(u=(14,9,26,13)\) satisfies \(C_*u=-\mathbf1\), has sum \(62\), and gives

\[
W(u)=5\cdot62^2+62=19282.
\]

Using \(2u\) as the old cell masses gives row-mass sum \(124\) and \(W(2u)=77128\). Thus the conditional extension identities yield

\[
Q'=373,
\qquad
K'=15\cdot124^3+3\cdot77128
=28599360+231384
=28830744.
\]

The exact margin is independently

\[
9K'-5(Q')^3
=259476696-259475585
=1111.
\]

The same old masses are the canonical adjugate vector with multiplier one. The canonical formula gives \((27\cdot2-45)\cdot124-5=1111\), confirming the normalization independently. Applying multiplier two to the canonical vector would instead change the masses and all ensuing data, as the primary explicitly explains.

These calculations assume an actual legal old-pair link realizing the matrix and retain the omission of every \(xxi\) edge. They do not supply such a link or a complete literal template certificate.

## Placement and conclusion

Any simultaneous row-column automorphism fixes the unique count-one row and the unique count-four row. The two count-two rows are distinguished by their incidences to the count-one row, which are seven and six. The automorphism group is therefore trivial, giving twenty-four distinct labeled placements. This counting makes no claim that a physical row permutation preserves seed legality.

The proposed endpoint refinements would remove the preceding formal large-cross target: its count-seven endpoints include a count-three row, and one endpoint sum is four. They do not remove the present control. The hand result therefore establishes an obstruction to closing the branch using the stated aggregate conditions alone. It neither asserts literal feasibility of the two saturated triangles together nor excludes the remaining actual four-row route. No realization attempt or execution is authorized by this review, and no strict ordinary-density counterexample is claimed.
