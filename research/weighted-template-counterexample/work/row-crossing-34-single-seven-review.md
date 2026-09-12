# Single count-seven block review

## Decision and method

**PASS** for the complete [primary proof](row-crossing-34-single-seven.md), SHA-256 `850b99aab5b4bef2da0fe7c3796da54eb6bb5fdfebdb8afd31db0e2edd49d620`. All five exclusions, coordinate reorderings, Schur calculations, equality-face restrictions, and final scope pass independent hand review. No correction is required.

Lacia read the full exploration entry and [current canonical report](../output/row-crossing-35-report.md), independently derived the five exclusions before reading the completed primary, and then checked every part of the pinned primary. An independent child derived a separate complete A3 proof without reading that primary. The full [twelve-pattern review](row-crossing-34-seven-review.md) and its primary's classification and survivor table were read for the separate completeness premise. No mathematical program, source import, AST processing, compilation, enumeration program, formula generation, native solver, proof checker, or historical arithmetic replay was used. Only this new review is written.

## Premise and coordinate

The endpoint implications are used only under assumed improvement. Proper-support closure and the full-support theorem give positive integer deficits, strict pair determinants, and positive semidefinite proper principals. A seven lies in a saturated triangle; the count-three endpoint theorem and positive-endpoint theorem then give endpoint deficits at least three with at least one equal to five. Neither this chain nor the conclusion is an unconditional restriction on every legal seven-block.

Directly assigning each new row its stated old index gives the following reordered crossing vectors:

| Tag | New row order | Reordered vector |
| --- | --- | --- |
| A2 | `(0,1,2,3)` | `(7,6,6,5,5,5)` |
| A3 | `(0,3,1,2)` | `(7,6,6,5,4,6)` |
| B2 | `(0,1,2,3)` | `(7,5,6,6,5,5)` |
| C1 | `(0,2,1,3)` | `(7,5,6,6,4,6)` |
| C2 | `(0,2,1,3)` | `(7,6,5,5,5,6)` |

Every displayed deficit matrix is exactly `5J−A` in that order, including the positive entries arising from crossing count four. Both locations of the zero internal endpoint remain in the proof. Algebraic relabeling transports quadratic forms and does not assume a symmetry of physical RBRB legality. C1/C2 refer to this table alone.

## Four direct Schur exclusions

For A2, eliminating the positive diagonal leaf block gives the stated scalar complement. Its lower bounds are exactly `5/3` and `1/5` in the two endpoint orientations. For B2, the two independent leaf eliminations give diagonal entries at least four and two, in either order, and off-diagonal minus two. Its determinant is at least four. All eliminated pivots and remaining complements are strictly positive.

For C1, strict positivity of the leaf pair implies `d_2d_3>1`. Integer leaf deficits therefore dominate `(1,2)` or `(2,1)` componentwise. Both lower leaf blocks have determinant one and precisely the inverses in the primary. Multiplying those inverses by coupling rows `(0,−1)` and `(−1,1)` gives the two matrices in equation (3), including off-diagonals minus two and minus one. The first determinant is at least four; the second has lower diagonal pairs `(3,2)` or `(1,4)`, giving determinant at least five or three. Adding the actual nonnegative diagonal increment preserves positive definiteness.

For C2, `d_2−1/d_3` is positive and at least one half. The proof correctly distinguishes the integer cases `d_2=1,d_3≥2` and `d_2≥2,d_3≥1`. Its reciprocal is therefore at most two. Successive elimination gives exactly the primary's final scalar complement and the same strict bounds `5/3` and `1/5` as A2. The independent derivation by a two-by-two endpoint complement also gives determinant at least `1/10`, consistent with the stated pivot proof.

## A3 and equality face

The reordered all-six face is `023`. Its forbidden deficit multisets are `{5,1,2}` for internal counts `043` and `{3,1,3}` for internal counts `224`. The retained literal theorems cover both multisets in every actual physical placement. Using those results does not replace positive semidefinite proper principals by an unjustified strict condition.

For both leaf deficits at least two, diagonal domination permits setting them to two. Leaf inversion gives equation (5): the endpoint corrections are two and two thirds, and the off-diagonal becomes minus one. The determinant lower bounds are six and `10/3`; both diagonals are positive.

For a deficit-one leaf, writing the other deficit as k and `q=1/(k−1)` gives a leaf inverse with determinant denominator `k−1`. Direct multiplication gives first endpoint correction `1+4q` in both orientations. The other correction is q or `1+q`, and the resulting off-diagonal is `−2+2q` or `−1+2q`. Thus both complete matrices in equation (6) are correct.

When `d=5,e=m`, the 043 exclusion removes `k=2`, leaving `q≤1/2`. Expanding the two determinants gives exactly

\[
4(m-1)(1-q),\qquad 4m-5-4(m-1)q.
\]

They are positive; the second is at least `2m−3≥3`. The first diagonal is at least two, and each second diagonal is positive.

When `d=m,e=5`, the proper all-six determinant is exactly `m(k−1)−(k+3)`. Its nonnegativity at `k=2` forces `m=5`, excluded by 043. At `k=3,m=3`, the equality is the excluded 224 face. The remaining cases are precisely `k=3,m≥4` or `k≥4,m≥3`. The two endpoint determinants expand to

\[
5m-9-(m+11)q,\qquad 4m-5-(m+11)q.
\]

At `k=3`, both minima are `7/2`. At `k≥4`, their minima are respectively `4/3` and `7/3`, since both increase with m and decrease with q. The first diagonal is at least one or two thirds in those two ranges, and the second diagonals are positive. Every surviving complement is positive definite.

Strict pair positivity excludes two deficit-one leaves. The above split therefore exhausts every integer possibility and both endpoint orientations. The independent A3 derivation additionally found copositive decompositions for the 043 boundary cases; the primary legitimately uses 043 as a sufficient retained premise and does not assert it indispensable. The 224 face contains a formal negative-extension case permitted by the matrix premises, so its literal exclusion supplies substantive information.

## Consequence and limit

The separately reviewed [twelve-pattern classification](row-crossing-34-seven.md), pinned by its review at `572a2ae854d1d349e3b0a62c844b283f87cae27320d0620164c9d0357d18c5ea`, closes seven multiple-seven cases and leaves exactly these five vectors. Combining that premise with the present positive definite comparisons excludes improvement for every count-seven pattern at crossing sum thirty-four. This is not a claim that all such crossing assignments are literally illegal.

At that sum, any remaining improving link consequently has all crossing counts at most six. The six nonnegative integer deficits from six sum to two, giving exactly one count-four edge, two adjacent count-five edges, or two disjoint count-five edges. These remain necessary aggregate cases, not constructions or exclusions. No smaller crossing sum is closed here, and no new unit-score calculation or internal-total cutoff is used in the five comparisons.

The fixed seed, retained old edges, equal cell masses within each row, one new label, and omission of every `xxi` remain essential scope conditions. The full route and ordinary counterexample objective remain unresolved, with best actual verified limiting density 5/9. No mathematical or scope blocker remains in the pinned primary.
