# Four saturated row triangles

## Result and scope

Let an actual legal old-pair link on the fixed ordered RBRB seed satisfy

\[
b_{ij}+b_{ik}+b_{jk}=18
\qquad\text{on all four three-row supports.}
\tag{1}
\]

Its six crossing counts occur in equal opposite pairs. The three opposite-pair values, listed without order, must belong to

\[
\boxed{(6,6,6),\ (4,7,7),\ (2,8,8),\ (5,5,8),\ (0,9,9),\ (3,6,9).}
\tag{2}
\]

In particular, all six crossing counts are congruent modulo three. This excludes the opposite-pair pattern `(5,6,7)` independently of internal counts and explains the preceding [proof-checked exact target exclusion](row-large-anchor-experiment.md) by a more general literal obstruction. Physical row permutations are not used as symmetries of the old seed.

The classification in (2) is exact for the cover-equality relaxation defined below. Additional old-edge and internal-pair conditions may exclude some of its members. No assertion is made that all six patterns have legal realizations. The existing [large-cross contraction](row-large-cross-four.md) further restricts an improving link to the first two patterns, but that improvement-only restriction is separate from (1).

Lacia read the complete entry and the retained [cover](row-triple-cover.md), [geometry](row-count-geometry.md), and large-cross notes. This is a hand proof, with a separate [independent hand review](row-four-triangle-saturation-review.md). No mathematical program, source import, enumeration program, native solver, proof checker, or historical arithmetic replay is used.

## Exact cover equation

Write row indices as `0,1,2,3`, column indices in the field of three elements, and `Z_ij(c,d)` for the indicator that the crossing pair is missing. For a three-row support whose two highest rows have different colors, the six all-column triples and three same-column triples are old edges. These nine triples are exactly the solutions of

\[
c_i+c_j+c_k=0.
\]

They partition the twenty-seven crossing pairs. This applies to supports `012`, `013`, and `123`. The exceptional support `023` instead uses the nine predecessor-singleton triples in the retained cover proof. Those triples are exactly the solutions of

\[
c_0+c_2+c_3=2.
\]

Their old-edge legality, including the final two-column deletion exception, and their pair partition were proved separately. Define the cover level for the support omitting row r by

\[
(t_0,t_1,t_2,t_3)=(0,2,0,0).
\tag{3}
\]

Every cover triple has at least one missing pair. Under (1), the total number of missing crossing pairs on its support is nine. Since the nine cover triples partition those pairs, each cover inequality is therefore an equality:

\[
Z_{ij}(c_i,c_j)+Z_{ik}(c_i,c_k)+Z_{jk}(c_j,c_k)=1
\quad\text{when}\quad c_i+c_j+c_k=t_r,
\tag{4}
\]

where r is the omitted row. There are thirty-six such equations in the fifty-four crossing-pair indicators. This deduction uses only literal legality and equality in the cover bound, without any diagonal or score premise.

## Constraint graph

Make one graph vertex for each cover triple. Each crossing-pair indicator appears in exactly two equations: one for each possible third row outside its endpoints. Represent that indicator by the edge joining those two equation vertices. Each vertex has degree three. Equation (4) says exactly that the edges whose missing indicators are one form a perfect matching of this graph.

The graph has a useful explicit decomposition. Set

\[
y_i=c_i+t_i.
\tag{5}
\]

On every cover triple, the sum of its three y-values is `T=∑t_i=2`. Moving from an equation omitting r to its neighbor omitting s preserves the two shared columns and replaces `c_s` by

\[
c_r=c_s+t_s-t_r.
\]

Consequently `y_r=y_s`: the move preserves the multiset of the three displayed y-values. A three-element multiset in this field with sum two must be

\[
\{a,a,a-1\}
\quad\text{for a unique }a\in\mathbb F_3.
\tag{6}
\]

Indeed, an all-equal or all-distinct multiset has sum zero, and the remaining case has two equal entries a and singleton `2−2a=a−1`.

For fixed a, label a vertex by `(r,s)`, where r is omitted and s carries the minority value `a−1`; the other two displayed rows carry a. Its three neighbors are

\[
(u,s)\quad(u\ne r,s),
\qquad (s,r).
\tag{7}
\]

The first two edges lie in a triangle with fixed minority row s. The last edge exchanges omitted and minority rows. Thus the entire constraint graph consists of three disjoint twelve-vertex components, each made from four triangles joined by the six exchange edges `(r,s)(s,r)`. This is an explicit graph description; the argument needs no graph-recognition theorem.

## Perfect matching in one component

Fix a. Record selected exchange edges as an ordinary graph H on the four row indices: include `rs` in H when the component's perfect matching uses `(r,s)(s,r)`. At the triangle with minority row s, exactly `deg_H(s)` of its three vertices are matched externally. The others must be matched inside that triangle. Hence

\[
\deg_H(s)\in\{1,3\}\quad\text{for every }s.
\tag{8}
\]

Conversely, every H satisfying (8) determines a unique perfect matching: at degree one, join the two remaining triangle vertices; at degree three, no vertex remains. To classify H, its complement in the complete four-vertex graph has all degrees zero or two. A nonempty such complement is a triangle or a four-cycle. Therefore H is exactly one of

* Three ordinary perfect matchings.
* Four stars, one for each center.
* The complete four-vertex graph.

There are eight choices per component and `8³=512` distinct missing-cross-pair assignments satisfying all thirty-six cover equations. This count follows from the explicit classification, without an executed enumeration. It concerns the cover equations alone.

## Contribution to a physical pair block

The block indexed by rows i,j corresponds to graph edges between equations omitting the complementary rows r,s. Its missing cells in component a have the following precise description:

* The cell `y_i=y_j=a` is missing exactly when the complementary exchange edge `rs` belongs to H.
* The cell `y_i=a−1,y_j=a` is missing exactly when i has degree one in H and its unique neighbor is j.
* The cell `y_i=a,y_j=a−1` is missing exactly when j has degree one in H and its unique neighbor is i.

The last two statements follow from the unique internal matching at the fixed-minority triangle. These are all possible cells: a same-value pair belongs to its equal-value component, and a different-value pair uniquely has the form `{a,a−1}`. The coordinate shifts in (5) permute cells within each block and do not change their counts.

If H is an ordinary perfect matching M, each of its two pair blocks gets three missing cells: one from the complementary matching exchange edge and two from the degree-one endpoints. Every other block gets none. If H is a star, its three center-leaf blocks each get one internal contribution, and its three leaf-pair blocks each get one external contribution. If H is complete, each block gets one external contribution. Thus a star or complete H contributes exactly one missing cell to every block.

Let m be the number of the three components in which H is an ordinary perfect matching. Label the three opposite-pair types by the three perfect matchings of the four row indices, and let `n_t` count the matching components of type t. Then

\[
0\le m\le3,\qquad n_1+n_2+n_3=m,
\qquad q_t=3-m+3n_t,
\qquad b_t=9-q_t=6+m-3n_t.
\tag{9}
\]

Here `q_t` and `b_t` apply to both physical pair blocks of that opposite-pair type. In particular, equality of opposite counts and the congruence modulo three both follow directly.

The partitions of m give the complete list:

| m | Unordered multiplicities `n_t` | Unordered crossing counts `b_t` |
| ---: | --- | --- |
| 0 | `(0,0,0)` | `(6,6,6)` |
| 1 | `(1,0,0)` | `(4,7,7)` |
| 2 | `(2,0,0)` | `(2,8,8)` |
| 2 | `(1,1,0)` | `(5,5,8)` |
| 3 | `(3,0,0)` | `(0,9,9)` |
| 3 | `(2,1,0)` | `(3,6,9)` |
| 3 | `(1,1,1)` | `(6,6,6)` |

Every row of this table is obtainable in the cover-equation relaxation by choosing the indicated matching types and any star or complete H in remaining components. This proves the stated exactness at that relaxation level, while retaining all additional legality requirements for an actual link.

## Consequence for construction

The previous formal `3031` target has opposite crossing counts `(5,6,7)` and makes every triangle sum eighteen. It violates (9) in every simultaneous placement. Thus its complete native exclusion now has a hand explanation independent of its internal counts and of the determinant/cofactor tests. The retained native proof and its resource record remain unchanged.

In an improving fixed-RBRB link, the already proved maximum crossing count seven leaves only `(6,6,6)` or `(4,7,7)` under (1). In the latter case the four count-seven blocks form a four-cycle. Applying the retained joint endpoint bound `a_i+a_j≤4` around that cycle gives `∑a_i≤8`. This final bound is necessary for the `(4,7,7)` pattern under the stated assumptions; it is not a global internal-count bound for arbitrary legal links.

The proof does not rule out the two surviving crossing patterns or links with fewer saturated triangles. Their literal internal-pair restrictions and their weighted full-support criterion remain the relevant construction question. No new search or native execution is authorized by this note.
