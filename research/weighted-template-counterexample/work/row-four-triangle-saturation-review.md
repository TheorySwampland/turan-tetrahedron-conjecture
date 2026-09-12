# Four saturated row triangles: independent review

## Decision and frozen input

**PASS.** Lacia independently read the complete [primary proof](row-four-triangle-saturation.md), checked every transformation and graph/count argument by hand, and found no gap in the stated theorem or its scope.

The reviewed primary SHA-256 is 631a3531db33aaa66531887b7d14847f8720da48b34052ef1792e15cdca34e69. The complete unit [ENTRY.md](../ENTRY.md), the literal predicate in [row-link-model.py](row-link-model.py), and the retained cover, geometry, and large-cross proof were read. Their relevant frozen hashes are:

| Dependency | SHA-256 |
| --- | --- |
| [row-triple-cover.md](row-triple-cover.md) | daed7d284cac39e902b0c3da7ef07da61bd64aa62417f6b7a83ec7bad7c743c7 |
| [row-count-geometry.md](row-count-geometry.md) | 1e89fa32c3a1c9ec2db0c1ff499108f99a3af5e329eb2d74c39dd81e6ee91547 |
| [row-large-cross-four.md](row-large-cross-four.md) | 8855b4ce96ba55878943b4738efaa03061d0c64c9ab4de10d72e3843e986c726 |

An additional independent reviewer checked the abstract component matching classification, physical pair-block correspondence, count list, and complete primary artifact by hand. That check prompted the final wording clarification explicitly confining the diagonal-sum bound to the (4,7,7) branch; the clarification was read and accepted. This review used reading, hand reasoning, metadata hashes, and writing only this new review. No mathematical program, import, compilation, enumeration program, native solver, proof checker, or historical arithmetic replay was executed.

## Literal cover and equality

The supports 012, 013, and 123 have oppositely colored highest two rows. Their all-column triples are old edges directly, and their same-column triples are old because the first two colors differ. Over the field of three elements, a column triple has sum zero exactly when all columns are equal or all are different. These are precisely the nine stated triples. Fixing a crossing pair uniquely fixes the remaining column, so they partition the 27 crossing pairs.

For support 023, its nine column-sum-two solutions are precisely the triples with two columns equal to \(i\) and singleton \(i-1\). The highest repeated-column vertex is red in all three possible singleton positions, permitting that predecessor. When the singleton belongs to row 0 or 2, its highest column vertex is red, preventing the final blue-left/red-right deletion. When it belongs to row 3, the lowest two positions have different columns. Thus the exact predicate retains all nine triples, and the same unique-completion argument gives their pair partition.

Consequently the omission-index levels are exactly \(t=(0,2,0,0)\), with the exceptional level attached to the support omitting row 1. On each saturated support, its nine cover inequalities have total missing-pair count \(27-18=9\). Since each summand is at least one, every inequality is an equality. This gives 36 equations in 54 Boolean crossing-pair indicators without using internal counts, a unit score, or a mass vector.

## Constraint graph and component partition

Each crossing-pair indicator appears exactly once in each of the two covers containing its endpoints. It therefore becomes an edge between the corresponding two equation vertices. Every equation contains three distinct pair indicators and has degree three. Requiring its sum to equal one is exactly the perfect-matching condition on selected missing-pair edges.

For adjacent equations omitting \(r\) and \(s\), their shared two columns remain fixed, and subtraction of their level equations gives

\[
c_r=c_s+t_s-t_r.
\]

Thus \(y_i=c_i+t_i\) gives \(y_r=y_s\), with the sign and omission indices as stated. Every equation's three transformed columns sum to \(\sum_i t_i=2\). All-equal and all-distinct multisets sum to zero, so the only possibility is a unique multiset \(\{a,a,a-1\}\). An adjacency preserves that multiset.

For fixed \(a\), its twelve nodes are exactly \((r,s)\) with \(r\ne s\): omitted row \(r\), minority row \(s\). Replacing a majority row \(u\) gives neighbor \((u,s)\); replacing the minority gives \((s,r)\). Hence the degree-three neighborhood is exactly the one in the primary. Fixed-minority nodes form four triangles, and the six exchange edges join those triangles according to the complete graph on their minority labels. Each such twelve-node graph is connected. The three values of \(a\) therefore give exactly three disjoint components.

There is no ambiguity from multiple indicators joining the same equation pair: the two omitted rows and the two shared column values identify the physical pair uniquely. Conversely, every physical crossing cell appears in its two uniquely completed equations. Thus the graph matching and missing-cell assignments are in bijection, including across the component partition.

## Eight component matchings and 512 assignments

At the triangle with minority \(s\), the exchange-edge graph \(H\) externally matches exactly \(\deg_H(s)\) of its three nodes. The remaining nodes can be matched internally precisely when the degree is one or three. For degree one the two remaining nodes have a unique connecting edge; for degree three there are none. This proves both necessity and the unique converse.

The complement of \(H\) has every degree zero or two. On four vertices it is therefore empty, a triangle with one isolated vertex, or a four-cycle. These cases give \(H=K_4\), one of four stars, or one of three ordinary perfect matchings, respectively. The classification is exhaustive and has eight choices. Since the three components have disjoint edges and cells, their choices are independent and yield exactly

\[
8^3=512
\]

distinct Boolean assignments satisfying the 36 cover equations. This is a hand count of the cover relaxation. It is not a count of actual legal old-pair links, whose other crossing and internal-pair conditions remain to be imposed.

## Physical pair block and final count list

An edge between equations omitting \(r,s\) belongs to the physical pair block on the complementary rows \(i,j\). For a fixed component \(a\), the three cell descriptions in the primary are exact:

* An equal-value cell \(y_i=y_j=a\) is missing exactly when the complementary exchange edge \(rs\) lies in \(H\).
* A cell with minority \(i\) is the internal matching edge between omission nodes \(r,s\) in triangle \(i\); it is selected exactly when \(i\) has degree one and its unique \(H\)-neighbor is \(j\).
* The minority-\(j\) case is the corresponding transposed condition.

Across the three components, these three cells per component partition all nine cells of a physical block. A same-value pair selects its equal-value component; a different-value pair has a unique representation with values \(a,a-1\). The coordinate shifts permute those cells and preserve their number.

For an ordinary perfect matching \(H=\{ij,rs\}\), block \(ij\) receives the complementary exchange edge \(rs\) and the two internal edges at minority \(i,j\). It therefore has three missing cells, as does block \(rs\); all other blocks have zero. For a star, the three center-leaf blocks receive one internal edge each and the three leaf-pair blocks receive one exchange edge each. For \(K_4\), complementing its six exchange edges gives one missing cell in every block.

It follows that, when \(m\) components use ordinary perfect matchings and \(n_t\) counts those of type \(t\),

\[
n_1+n_2+n_3=m,\qquad
q_t=3-m+3n_t,\qquad
b_t=6+m-3n_t.
\]

Both blocks of each opposite-pair type have this same count. The integer partitions for \(m=0,1,2,3\) are exactly the seven rows shown in the primary. They give the six unordered patterns

\[
(6,6,6),\quad(4,7,7),\quad(2,8,8),\quad
(5,5,8),\quad(0,9,9),\quad(3,6,9).
\]

The pattern \((6,6,6)\) occurs in two distinct multiplicity regimes, \(m=0\) and \(m=3,n=(1,1,1)\), so seven table rows and six distinct patterns are correct. Every listed regime can be chosen among the independent component matchings, establishing exactness in the cover-equation relaxation. All six physical crossing counts are congruent modulo three in each regime.

## Consequence and limitation

The old formal target has opposite-pair values \((5,6,7)\), with all four triangle sums eighteen. It therefore violates the derived congruence in every simultaneous placement. This exclusion uses no internal-count or determinant premise. The argument is independent of native proof checking and does not treat arbitrary physical row permutations as symmetries of seed legality.

For an improving actual link, the retained large-cross contraction excludes any crossing count eight or nine. Under the all-four saturation premise, this leaves only \((6,6,6)\) and \((4,7,7)\). In the latter pattern the four count-seven edges form a four-cycle. Summing the four applicable joint endpoint inequalities \(a_i+a_j\le4\) counts each diagonal twice and gives \(2\sum_i a_i\le16\), hence \(\sum_i a_i\le8\).

The primary explicitly restricts this last diagonal-sum consequence to the (4,7,7) branch under the stated assumptions; it does not derive that bound for (6,6,6). It distinguishes improvement from arbitrary legality and neither proves realizability of either surviving pattern nor excludes links with fewer than four saturated triangle bounds. No later claim about a center incident to two count-seven blocks is used or imported into this review.
