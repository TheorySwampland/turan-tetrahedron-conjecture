# All-six crossing geometry

## Result

No actual legal old-pair link on the fixed ordered RBRB seed has

\[
b_{ij}=6\qquad(0\le i<j\le3).
\tag{1}
\]

The obstruction already involves triples on three distinct old rows. It is independent of all internal loops and ordinary within-row pairs, of a unit-score bound, and of row masses. In particular, it excludes every formal negative diagonal type remaining in the [all-six assembly](row-saturation-assembly.md).

Lacia read the complete [entry](../ENTRY.md), the frozen [four-triangle graph proof](row-four-triangle-saturation.md), the all-six assembly, and the literal [old-edge predicate](row-link-model.py). The graph proof's SHA-256 is 631a3531db33aaa66531887b7d14847f8720da48b34052ef1792e15cdca34e69. The following argument is entirely by hand and receives a separate [independent full review](row-all-six-geometry-review.md). No mathematical program, source import, AST evaluation, enumeration program, native solver, proof checker, or historical arithmetic replay is used.

## The two graph regimes

Write columns in \(\mathbb F_3\), with physical row colors RBRB and row zero highest. The frozen graph proof sets

\[
(t_0,t_1,t_2,t_3)=(0,2,0,0),
\qquad y_i=c_i+t_i.
\tag{2}
\]

Every saturated cover equation belongs to one of three graph components indexed by \(a\in\mathbb F_3\), with displayed transformed-column multiset \(\{a,a,a-1\}\). A perfect matching in component \(a\) is represented by \(H_a\), which is either an ordinary perfect matching of the four row indices, a star, or \(K_4\).

If \(m\) components use ordinary perfect matchings and \(n_t\) counts those of opposite-pair type \(t\), the two blocks of that type have

\[
b_t=6+m-3n_t,\qquad \sum_t n_t=m.
\tag{3}
\]

Under (1), \(m=3n_t\) for every type. Thus either \(m=0\), with all three \(H_a\) stars or complete, or \(m=3\), with the three ordinary matching types appearing once each. These regimes have \(5^3=125\) and \(3!=6\) cover patterns, respectively. The counts identify the two symbolic regimes; the proof below does not enumerate their individual members.

For a physical block \(ij\), let \(rs\) be its complementary row pair. The frozen cell correspondence says that the missing cells in component \(a\) are exactly:

* \(y_i=y_j=a\), when \(rs\in H_a\).
* \(y_i=a-1,y_j=a\), when \(i\) has degree one in \(H_a\) and unique neighbor \(j\).
* \(y_i=a,y_j=a-1\), when \(j\) has degree one in \(H_a\) and unique neighbor \(i\).

Every physical crossing cell belongs to exactly one component. We apply this correspondence to additional old triples that were not required in the cover equations.

## Distinct matching types are impossible

Suppose the three \(H_a\) are the three different ordinary perfect matchings. For each row pair \(ij\), write \(f(ij)\) for the component containing its matching type. Complementary row pairs have the same \(f\)-value. The three edges of any row triangle have distinct types, hence distinct \(f\)-values.

In block \(ij\), its three missing cells are

\[
(y_i,y_j)=
(f(ij),f(ij)),\quad
(f(ij)-1,f(ij)),\quad
(f(ij),f(ij)-1).
\tag{4}
\]

In particular, every missing cell has an endpoint coordinate equal to \(f(ij)\). Set

\[
\alpha=f(23),\qquad \beta=f(03),\qquad \gamma=f(02).
\]

These three values are distinct. Consider the old triple

\[
0_\alpha,\qquad 2_\beta,\qquad 3_\gamma.
\tag{5}
\]

The shifts of rows 0, 2, and 3 are zero, so the transformed coordinates equal the displayed columns. On each of its pairs, the block's \(f\)-value is the third vertex's column, distinct from both endpoint coordinates. By (4), none of its three pairs is missing.

But (5) uses all three columns. The literal old-edge predicate returns true immediately for such a triple. Selecting its three link pairs violates that old edge's link-legality clause. This excludes the entire distinct-matching regime, without any internal-pair assumption.

## Stars and complete graphs force one center

Now suppose every \(H_a\) is a star or \(K_4\). Let \(h_a\) be its star center, or the symbol \(*\) when it is complete. The indicator \(\mathbf1_{\{h_a=i\}}\) is zero when \(h_a=*\). The cell correspondence reduces to one missing cell per component in every block:

\[
(y_i,y_j)=
\left(a-\mathbf1_{\{h_a=j\}},\
a-\mathbf1_{\{h_a=i\}}\right).
\tag{6}
\]

Indeed, when the center is an endpoint, the unique zero is the internal contribution at the other endpoint; when the center lies outside the block, the complementary exchange edge supplies \((a,a)\). A complete \(H_a\) also supplies \((a,a)\).

Use the six all-column old triples on rows 0, 2, and 3. Such a triple is specified by a bijection

\[
p:\mathbb F_3\longrightarrow\{0,2,3\},
\]

where row \(p(a)\) carries column \(a\). Again \(y=c\) on these three rows. The pair with endpoint columns \(a,a-1\) can be missing only in component \(a\). Equation (6) says it is missing exactly when

\[
h_a=p(a).
\tag{7}
\]

Thus legality of all six all-column triples requires every bijection \(p\) to satisfy (7) for at least one \(a\).

For each \(a\), a choice \(h_a\in\{0,2,3\}\) matches exactly two of the six bijections; choices \(h_a=1\) or \(*\) match none. Three such conditions can cover all six bijections only if all three choices are active and their two-element sets are pairwise disjoint. If \(h_a\ne h_b\) for different \(a,b\), those two conditions are compatible and occur together in exactly one bijection, contradicting disjointness. Therefore

\[
h_0=h_1=h_2=h
\qquad\text{for some }h\in\{0,2,3\}.
\tag{8}
\]

Conversely, this condition does cover those six particular triples: a bijection assigns the common row \(h\) to exactly one column. The necessity of (8), rather than any assertion of full legality, is what is needed next.

## Each remaining center violates a literal old edge

Under (8), define

\[
q_i=y_i-\mathbf1_{\{i=h\}}
=c_i+t_i-\mathbf1_{\{i=h\}}.
\tag{9}
\]

If neither endpoint of a block is \(h\), its missing cells satisfy \(y_i=y_j\). If one endpoint is \(h\), (6) says its transformed coordinate exceeds the other's by one. Consequently the missing cells in every block are exactly those with

\[
q_i=q_j.
\tag{10}
\]

Every pair with different \(q\)-values is therefore selected. The following three old triples give contradictions for the three possibilities in (8):

| Common star center \(h\) | Old triple, in physical row order | Its \(q\)-values |
| ---: | --- | --- |
| 0 | \(0_1,1_0,2_1\) | \(0,2,1\) |
| 2 | \(0_0,1_2,2_0\) | \(0,1,2\) |
| 3 | \(0_0,1_2,3_0\) | \(0,1,2\) |

Each row of the table has distinct \(q\)-values, so all three of its crossing link pairs are selected. We check old-edge presence using the full literal predicate.

For center 0, the repeated column is 1 and its highest vertex is \(0_1\), red. The singleton \(1_0\) lies in predecessor column 0, so it is permitted by the directional two-column rule. The cyclic left-column highest vertex is blue and the right-column highest vertex red, but the lowest two positions have columns 0 and 1, which differ. The final deletion exception therefore does not apply.

For centers 2 and 3, the repeated column is 0 and its highest vertex is \(0_0\), red. The singleton \(1_2\) lies in predecessor column 2, so the directional rule again permits it. The cyclic left-column highest vertex is blue and the right-column highest vertex red, but the lowest two positions have columns 2 and 0, which differ. The final deletion again does not apply. This remains true when the lowest row is blue row 3: the directional rule uses the highest vertex in the repeated column, which is red row 0.

Thus all three displayed triples are old edges, each with all three link pairs selected. Every possible common center violates original link legality. Together with (5), this proves (1) impossible.

## Consequence

The proof closes all 131 cover patterns compatible with six crossing counts equal to six. It never needs to decide which internal loops or ordinary pairs they would permit, because their crossing pairs already violate an old edge. The seven formal negative diagonal types in the all-six assembly, including their singular proper-face case, therefore have no actual realization.

This is a statement about the fixed ordered RBRB old seed and its literal old-pair link. It does not classify other row color orders or links with fewer saturated triangle bounds. Combining it with the separately reviewed saturated-branch assembly excludes improvement when all four crossing-triangle bounds are saturated. It supplies no actual counterexample and authorizes no new mathematical execution.
