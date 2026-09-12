# Lower three-saturated crossing sum

## Result

No improving actual old-pair link on the fixed ordered RBRB equality seed has exactly three saturated crossing triangles and crossing-count sum below thirty-five. The only count patterns under the improvement premises have crossing sums thirty-four and thirty-three, and both are excluded by positive definite lower matrices.

Together with the retained sum-thirty-five and fully saturated closures, this gives the global necessary condition

\[
\boxed{N_{\mathrm{sat}}\le2.}
\tag{1}
\]

Here \(N_{\mathrm{sat}}\) counts the three-row supports whose crossing counts sum to eighteen. Thus every improving link in this fixed route has at most two saturated crossing triangles. The route retains every old seed edge, equal cell masses within each row, one new label, and omission of all outgoing repeated-new-label edges. The new lower-sum exclusions are hand deductions. The global consequence in (1) explicitly retains the previously verified finite C1/C2 exclusion at crossing sum thirty-five.

Lacia read the complete [entry](../ENTRY.md), the relevant retained count and literal theorems, and the full current [zero-boundary report](../output/row-zero-boundary-report.md), [assembly review](row-zero-boundary-report-review.md), and [execution review](row-zero-anchor-execution-review.md). A separate hand analyst independently checked both count patterns and square identities; the final note receives an [independent full review](row-three-saturated-lower-review.md). No mathematical program, source import, enumeration program, native solver, proof checker, or historical arithmetic replay was used. Only this new note and its authorized review are written.

## Count identity and exhaustion

Write \(a_i\) for the internal row counts, \(b_{ij}\) for the crossing counts, and

\[
B=\sum_{i<j}b_{ij},\qquad C=5J-A.
\]

The [triangle cover](row-triple-cover.md) bounds every physical three-row crossing sum by eighteen. Assume an actual link could improve in the stated route. The [large-cross theorem](row-large-cross-four.md) then gives \(b_{ij}\le7\). The older [count-seven endpoint theorem](row-seven-triangle.md) gives \(a_i,a_j\le2\) on every count-seven block of such a candidate. The [literal center theorem](row-seven-center.md) says that a triangle with two incident counts seven and leaf count four has internal count zero at the common center, in every physical support and center placement. We also retain the [endpoint inequality](row-count-geometry.md) \(a_i+b_{ij}\le10\).

Any three of the four row triples have one common row. Name it zero, so the saturated triples are \(012,013,023\), and put

\[
x=b_{01},\qquad y=b_{02},\qquad z=b_{03},
\qquad S=x+y+z.
\]

Their three exact sums give

\[
b_{12}=18-x-y,\qquad
b_{13}=18-x-z,\qquad
b_{23}=18-y-z.
\tag{2}
\]

Consequently

\[
B=54-S,\qquad
T_{123}=b_{12}+b_{13}+b_{23}=54-2S.
\tag{3}
\]

Each incident count is at most seven, so \(S\le21\) and \(B\ge33\). If \(B<35\), integrality gives \(S\ge20\). There are therefore only two possibilities:

| B | S | Incident count multiset | Crossing vector in order \(01,02,03,12,13,23\) | Unsaturated sum \(T_{123}\) |
| --- | --- | --- | --- | --- |
| 34 | 20 | \(\{6,7,7\}\) | \((6,7,7,5,5,4)\) | 14 |
| 33 | 21 | \(\{7,7,7\}\) | \((7,7,7,4,4,4)\) | 12 |

For \(S=20\), the three nonnegative integer deficits \(7-x,7-y,7-z\) sum to one, giving precisely \(\{6,7,7\}\). For \(S=21\), all three vanish. Substitution into (2) gives every other count in the table. This proves completeness without a count enumeration program. In particular, \(B<33\) is impossible for an improving candidate with three saturated triangles.

The index naming classifies count matrices. It does not assume that arbitrary physical row permutations preserve seed legality. Every literal premise used below already covers each actual physical placement.

## Crossing sum thirty-four

Name the incident count-six neighbor one. The crossing vector is

\[
(b_{01},b_{02},b_{03},b_{12},b_{13},b_{23})
=(6,7,7,5,5,4).
\tag{4}
\]

Triangle \(023\) has incident counts seven and seven and leaf count four, so its center has \(a_0=0\). The count-seven endpoint bound gives \(a_2,a_3\le2\). The endpoint inequality at \(b_{01}=6\) gives \(a_1\le4\). Therefore the actual deficit matrix is

\[
C=C_{34}+\operatorname{diag}(0,4-a_1,2-a_2,2-a_3),
\]

where

\[
C_{34}=
\begin{pmatrix}
5&-1&-2&-2\\
-1&1&0&0\\
-2&0&3&1\\
-2&0&1&3
\end{pmatrix}.
\tag{5}
\]

The diagonal difference is nonnegative. For arbitrary real coordinates \((p,q,u,v)\), the exact lower form is

\[
\begin{aligned}
(p,q,u,v)C_{34}(p,q,u,v)^{\mathsf T}
&=(q-p)^2+2(u+v-p)^2\\
&\quad+(u-v)^2+2p^2.
\end{aligned}
\tag{6}
\]

Expansion gives \(5p^2+q^2+3u^2+3v^2+2uv-2pq-4pu-4pv\), exactly the matrix form. If every square vanishes, the last term gives p zero, then q is zero, and the sum and difference of u,v both vanish. Thus \(C_{34}\) is positive definite on all real nonzero vectors. Adding the nonnegative diagonal preserves positive definiteness, contradicting improvement.

This exclusion needs no unit-score bound, positive-endpoint theorem, singular-face exclusion, or finite target result.

## Crossing sum thirty-three

Now every incident crossing count is seven and every leaf crossing count is four:

\[
(b_{01},b_{02},b_{03},b_{12},b_{13},b_{23})
=(7,7,7,4,4,4).
\tag{7}
\]

Each of the three saturated triangles has zero as its double-seven center and has leaf count four. The literal center theorem gives \(a_0=0\), and the endpoint theorem gives \(a_1,a_2,a_3\le2\). The actual deficit matrix is

\[
C=C_{33}+\operatorname{diag}(0,2-a_1,2-a_2,2-a_3),
\]

with

\[
C_{33}=
\begin{pmatrix}
5&-2&-2&-2\\
-2&3&1&1\\
-2&1&3&1\\
-2&1&1&3
\end{pmatrix}.
\tag{8}
\]

For arbitrary real coordinates \((p,u,v,w)\),

\[
(p,u,v,w)C_{33}(p,u,v,w)^{\mathsf T}
=(u+v+w-2p)^2+p^2+2(u^2+v^2+w^2).
\tag{9}
\]

The expansion has diagonal coefficients five at p and three at each leaf, mixed coefficient minus four between p and each leaf, and mixed coefficient two between every leaf pair. These are precisely the entries of (8). The separate squares of p,u,v,w make the form positive definite. The actual nonnegative diagonal difference preserves that property, again contradicting improvement.

This closes the last lower-sum case and proves the first stated result.

## Global saturated-triangle consequence

Suppose an improving link had at least three saturated crossing triangles.

If all four were saturated, it would belong to the already closed fully saturated improving branch. That retained result combines the [saturation assembly](row-saturation-assembly.md) with the [all-six literal obstruction](row-all-six-geometry.md).

If exactly three were saturated, their common-row identity (3) and \(b_{ij}\le7\) give \(B\ge33\). The fourth triangle has sum below eighteen. Equivalently,

\[
2B=18+18+18+T_{123}<72,
\]

so integral B is at most thirty-five. The present proof closes thirty-three and thirty-four.

At thirty-five, the retained [complete Schur reduction](row-three-saturated-boundary.md), with its [full review](row-three-saturated-boundary-review.md), places every improving link among the twenty-four C1 and twenty-four C2 exact matrix placements. The previously completed [exact-union execution](row-zero-anchor-execution-review.md) has status UNSAT_VERIFIED with independent execution review PASS and excludes all forty-eight placements. Combining those two retained results closes the whole sum-thirty-five three-saturated improving branch, as recorded in the accepted zero-boundary report.

Every case with at least three saturated triangles is therefore excluded, proving (1). This use of the finite union is limited to its exact reviewed scope and the separate complete hand reduction. No solver, formula, proof, or mathematical control was rerun for this deduction.

## Source pin and remaining scope

The frozen primary sources for the new lower-sum argument are:

| Source | SHA-256 |
| --- | --- |
| [Triangle cover](row-triple-cover.md) | daed7d284cac39e902b0c3da7ef07da61bd64aa62417f6b7a83ec7bad7c743c7 |
| [Large-cross reduction](row-large-cross-four.md) | 8855b4ce96ba55878943b4738efaa03061d0c64c9ab4de10d72e3843e986c726 |
| [Count-seven endpoint theorem](row-seven-triangle.md) | 303b7975aef9f4a509c6f59653f3c65a1e00b48e3da73bdbfe6f2c4cb8e661aa |
| [Double-seven center theorem](row-seven-center.md) | f2e8163d9887fcc1472b03b1218061bee25e5669bdf7d450bb91813a624d15d8 |
| [Pair geometry](row-count-geometry.md) | 1e89fa32c3a1c9ec2db0c1ff499108f99a3af5e329eb2d74c39dd81e6ee91547 |

The global corollary additionally retains these source and review identities:

| Source | SHA-256 |
| --- | --- |
| [Complete three-saturated reduction](row-three-saturated-boundary.md) | f6d96a6539f7d7bb57f0763856128fd14c8a423a09432e16c49b368a39914c06 |
| [Reduction review](row-three-saturated-boundary-review.md) | ff16f9806905b6f64251f4ca8f8c8724503c9e9c4b56ce0fd54f565a2b48b49e |
| [Exact-union execution review](row-zero-anchor-execution-review.md) | 717a455433ca84d8f3a801c2f37a169f2a1c4509fa0c985c9914b8d831ae9089 |
| [Zero-boundary report](../output/row-zero-boundary-report.md) | 8b2b722d09502203d5319fbdb011426de31ddecac00e0cdf9588ce09e2ef38ad |
| [Report review](row-zero-boundary-report-review.md) | 43c7d6983eb11a9cd587e13c35a18aa1adac0ad1cccc28abb140a0072788c6ac |

The corollary excludes improvement, not every legal link with three or four saturated triangles. It does not classify links with zero, one, or two saturated triangles, close any remaining lower-sum pattern in those cases, or establish an ordinary strict-density counterexample. The best actual verified density remains \(5/9\). This bounded hand task allocates no new mathematical execution.
