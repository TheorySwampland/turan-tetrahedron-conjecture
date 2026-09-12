# All-six crossing geometry: independent review

## Decision and frozen input

**PASS.** Lacia independently read the complete [primary proof](row-all-six-geometry.md), reconstructed every case by hand, and found no gap. The theorem excludes every actual legal old-pair link with all six crossing counts equal to six on the fixed ordered RBRB seed. It is stronger than an exclusion of improvement.

The exact reviewed primary SHA-256 is `6e79976e797ebb6403d5de1bdd9e5e4be3c79b9bc4655d9aa73da93d58c4febe`. The complete [entry](../ENTRY.md), frozen graph proof, literal `present()` and link-clause construction, exceptional cover, saturated-branch assembly and its review, large-cross reduction, and count-seven center theorem were read as source. Relevant frozen dependencies are:

| Dependency | SHA-256 |
| --- | --- |
| [row-four-triangle-saturation.md](row-four-triangle-saturation.md) | `631a3531db33aaa66531887b7d14847f8720da48b34052ef1792e15cdca34e69` |
| [row-link-model.py](row-link-model.py) | `2dd57647be2d0d5909e3b57ceb612ecda25eea78606e3fd2042702eef1762a17` |
| [row-triple-cover.md](row-triple-cover.md) | `daed7d284cac39e902b0c3da7ef07da61bd64aa62417f6b7a83ec7bad7c743c7` |
| [row-saturation-assembly.md](row-saturation-assembly.md) | `415b82e238951906709fe1884511765d793c672e2c2d8ae9da3f89a379854596` |
| [row-seven-center.md](row-seven-center.md) | `f2e8163d9887fcc1472b03b1218061bee25e5669bdf7d450bb91813a624d15d8` |

This is a full hand review of the new primary, with frozen prior theorems used only at their stated scopes. A supplementary independent reviewer separately checked the zero-cell signs, bijection obstruction, and every displayed old-edge witness by source reading and hand reasoning, also finding no gap. No mathematical program, source import, AST processing, compilation, enumeration program, native solver, proof checker, or historical arithmetic replay was executed. Tool activity only inspected source and metadata and wrote this new review. No primary or older artifact was edited.

## Cover reduction and exhaustive regime

If every crossing count equals six, each three-row crossing sum is eighteen. Therefore all four cover equalities of the frozen graph proof apply without any score or internal-count assumption. On supports 012, 013, and 123, the nine sum-zero column triples are old edges: all-column triples return true immediately, and same-column triples have oppositely colored highest rows. On support 023, the nine sum-two triples have a repeated column and predecessor singleton, with the red highest repeated-column vertex and no final-deletion exception. Each cover partitions its twenty-seven crossing pairs. Its nine missing pairs consequently give exactly one missing pair in each of its nine old triples.

The graph transformation has the correct sign and omission indices: with \(t=(0,2,0,0)\) and \(y_i=c_i+t_i\), every equation has transformed sum two. Adjacency replaces one displayed row by the omitted row with the same transformed coordinate. Thus the three components have multisets \(\{a,a,a-1\}\). In a fixed component, the fixed-minority triangles and exchange edges give an exchange graph \(H_a\) with every degree one or three. Its complement has degrees zero or two, hence is empty, a triangle, or a four-cycle. These yield exactly \(K_4\), four stars, or three ordinary perfect matchings; each exchange graph determines its component matching uniquely.

An ordinary matching component contributes three missing cells to its own two complementary blocks and none to the others. A star or complete component contributes one to every block. Thus the stated count equation is exact:

\[
b_t=6+m-3n_t,\qquad n_1+n_2+n_3=m,\qquad 0\le m\le3.
\]

Setting every \(b_t=6\) gives \(m=3n_t\) for every type. Therefore either \(m=0\), or \(m=3\) with \(n_1=n_2=n_3=1\). There is no mixed intermediate case. The three component labels remain distinguished, giving \(5^3=125\) star-or-complete assignments and \(3!=6\) distinct-matching assignments. These are exactly the 131 all-six assignments in the cover relaxation, with no identification by physical row permutations and no claim of actual legality.

## Distinct matching contradiction

In the distinct-matching regime, each block \(ij\) has all its zeros in its unique type component \(f(ij)\). The complementary exchange edge and two internal matching edges give exactly the three cells in primary equation (4). Each has an endpoint equal to \(f(ij)\).

The edges 23, 03, and 02 are the three different opposite-pair types. Hence \(\alpha=f(23)\), \(\beta=f(03)\), and \(\gamma=f(02)\) are pairwise distinct. In the triple \(0_\alpha,2_\beta,3_\gamma\), every pair avoids its block's \(f\)-value at both endpoints: that value is precisely the third vertex's column. Rows 0, 2, and 3 have zero coordinate shift, so this statement uses the physical cells with no conversion error.

All three link pairs are selected, while all three physical columns differ. The first branch of literal `present()` makes the triple an old edge, and `pair_data()` requires at least one of its three pairs absent. This contradiction excludes all six assignments at once.

## Zero-cell formula and bijection obstruction

For a star with center \(h_a\), a block avoiding the center receives its equal-coordinate zero from the complementary exchange edge. A block containing the center receives its single zero from the internal matching at its leaf. If the center is \(i\), the zero is \((y_i,y_j)=(a,a-1)\); if it is \(j\), it is \((a-1,a)\). A complete graph gives \((a,a)\). These checks verify exactly

\[
(y_i,y_j)=\left(a-\mathbf1_{\{h_a=j\}},\ a-\mathbf1_{\{h_a=i\}}\right),
\]

with both indicators zero for the complete-graph symbol. The formula exhausts the zeros, because each component contributes exactly one cell in each block and different components partition the physical cells.

For an all-column triple on rows 023, write \(p(a)\) for the row carrying column \(a\). The pair with column values \(a,a-1\) lies only in component \(a\). Its zero in the displayed formula occurs exactly when the center is the endpoint carrying \(a\), namely \(h_a=p(a)\). The three choices of \(a\) describe the three different pairs of the triple, so legality is precisely the necessary condition that at least one such equality hold.

For fixed \(a\), an active center \(h_a\in\{0,2,3\}\) matches exactly two of the six bijections. Center 1 and the complete symbol match none. Three such conditions cover six bijections only if all are active and their two-element sets are pairwise disjoint. If two active centers at distinct component indices are different rows, fixing those two assignments determines exactly one bijection satisfying both conditions. Their sets then overlap, and the union has fewer than six members. Thus every pair of centers must agree. Conversely, three identical active centers cover all six bijections, since a bijection takes that row exactly once.

This establishes exactly the necessary surviving cases \(h_0=h_1=h_2=h\in\{0,2,3\}\). It proves neither that these cases satisfy other old edges nor that the preceding all-column test alone is sufficient for full legality. The primary uses only its necessity.

## Literal witness for every remaining center

For a common center \(h\), subtracting one from that row gives \(q_i=c_i+t_i-\mathbf1_{\{i=h\}}\). A block avoiding \(h\) is missing precisely at equal \(y\)-values; a block containing \(h\) is missing precisely when that endpoint has transformed value one larger than the other. Both conditions become \(q_i=q_j\). There are no additional zeros outside these cells. Every unequal-\(q\) pair is therefore selected.

Direct hand substitution gives the following physical witnesses; all values are in \(\mathbb F_3\).

| Center | Old triple | Integer labels | \(y\)-values | \(q\)-values |
| ---: | --- | --- | --- | --- |
| 0 | \(0_1,1_0,2_1\) | \((1,3,7)\) | \((1,2,1)\) | \((0,2,1)\) |
| 2 | \(0_0,1_2,2_0\) | \((0,5,6)\) | \((0,1,0)\) | \((0,1,2)\) |
| 3 | \(0_0,1_2,3_0\) | \((0,5,9)\) | \((0,1,0)\) | \((0,1,2)\) |

Each tuple already has the literal physical row order, so its last two entries are exactly the positions used in the final deletion test. The \(q\)-values are pairwise distinct in every row of the table, proving selection of all three crossing pairs.

For center 0, the repeated column is 1, and its highest vertex is red row 0. The singleton column 0 is its predecessor, so the red successor-forbidden condition is false; the blue condition is inapplicable. The cyclic left column is 0 with blue highest vertex at row 1, and the right column is 1 with red highest vertex at row 0. The final exception nevertheless fails because the lowest two columns are 0 and 1, which differ. Literal `present()` returns true.

For centers 2 and 3, the repeated column is 0 with highest vertex again red row 0. Singleton column 2 is its predecessor, so neither directional rejection applies. The cyclic left column is 2 with blue highest vertex at row 1, and the right column is 0 with red highest vertex at row 0. The lowest two columns are 2 and 0, so the final deletion condition is false. In the center-3 case, row 3 being blue changes neither the highest repeated-column color nor this final comparison. Literal `present()` again returns true in both cases.

Each witness therefore violates an original old-edge link clause. Its three vertices lie on distinct old rows; internal loops and ordinary within-row pairs cannot repair any of these violations. The witnesses exhaust all constant-center cases, closing the full star-or-complete regime.

## Final implication and limitation

The two exhaustive cover regimes both contradict crossing-only old-edge legality. Therefore no legal old-pair link on this fixed seed has all six counts equal to six, regardless of its internal pairs, unit score, row masses, or whether improvement is sought. In particular, every placement of all seven formal negative diagonal types in the assembly is unrealizable, including the type with singular proper faces. No determinant or proper-face test is required for this exclusion.

For the final saturated-branch implication, the separately reviewed assembly supplies the necessary statement that every improving actual link with all four triangle sums equal to eighteen must have all six crossing counts equal to six. Its alternative \((4,7,7)\) has a count-seven cycle, zero internal counts by the center theorem, and the displayed positive definite square decomposition. Applying the present impossibility closes that remaining improving branch. This does not say that every legal all-saturated link is impossible: the assembly's reduction to all-six is improvement-only.

The new theorem fixes the physical row order and colors RBRB and the literal old-pair model. Its extension consequence retains the assembly's old seed edges, equal cell masses within each row, one new label, and omission of repeated-new-label edges. No conclusion about fewer saturated triangle bounds, other color orders, or the unrestricted Turán conjecture follows. The review supplies no counterexample, mathematical execution, or authorization for one.
