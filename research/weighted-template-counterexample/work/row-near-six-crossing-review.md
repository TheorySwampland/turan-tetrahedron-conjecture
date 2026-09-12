# Five-six one-five crossing obstruction: independent review

## Decision and frozen input

**PASS.** Lacia independently read the complete [primary proof](row-near-six-crossing.md), reconstructed its graph classification and literal contradictions by hand, and found no gap. No actual legal old-pair link on the fixed ordered RBRB seed has five crossing counts equal to six and the remaining count equal to five. All six physical placements of the deficient block are covered, independently of internal pairs, row masses, score bounds, and improvement.

The exact reviewed primary SHA-256, confirmed frozen by its author, is `69698acd7d68c8168728b548f3406747ed1fb85c8401e81f45897dd16dc51fd6`. The complete [entry](../ENTRY.md), four-cover graph proof, exceptional cover, all-six proof and its independent review were read. The literal `present()` predicate and `pair_data()` link-clause construction were read as source text. Relevant source pins are:

| Dependency | SHA-256 |
| --- | --- |
| [row-four-triangle-saturation.md](row-four-triangle-saturation.md) | `631a3531db33aaa66531887b7d14847f8720da48b34052ef1792e15cdca34e69` |
| [row-triple-cover.md](row-triple-cover.md) | `daed7d284cac39e902b0c3da7ef07da61bd64aa62417f6b7a83ec7bad7c743c7` |
| [row-all-six-geometry.md](row-all-six-geometry.md) | `6e79976e797ebb6403d5de1bdd9e5e4be3c79b9bc4655d9aa73da93d58c4febe` |
| [row-all-six-geometry-review.md](row-all-six-geometry-review.md) | `9aff73cc0b7ee02b0df180668883cee6dfa36c25467831a47d3a5e335f0b9734` |
| [row-link-model.py](row-link-model.py) | `2dd57647be2d0d5909e3b57ceb612ecda25eea78606e3fd2042702eef1762a17` |

A separate read-only hand reviewer independently rederived the one-pair repair witnesses, exceptional missing-cell table, all-column forcing condition, six physical placements, and literal witness survival, also finding no gap. No mathematical program, source import, AST processing, model generation, enumeration program, native solver, proof checker, or historical replay was used. Tool activity only read source and metadata and wrote this new review. No primary or older artifact was edited, and no mathematical execution is authorized by this review.

## Covers and the single defective component

Each retained nine-triple cover partitions the twenty-seven crossing pairs on its physical three-row support. On supports 012, 013, and 123 the cover consists of the sum-zero column triples: six all-column triples, returned true immediately by `present()`, and three same-column triples whose highest two rows have opposite colors. On support 023 the sum-two cover consists of predecessor-singleton triples. Their highest repeated-column vertex is red, and the final two-column deletion exception does not apply, as checked directly in the retained exceptional cover.

Thus the retained levels are correctly indexed by the omitted row as \(t=(0,2,0,0)\). With \(y_i=c_i+t_i\), all cover triples have transformed sum two and therefore multiset \(\{a,a,a-1\}\). Moving across a graph edge preserves the two shared coordinates and exchanges the omitted row with a displayed row of the same transformed value. This produces the three twelve-vertex components with fixed-minority triangles and exchange edges described in the primary. The graph construction itself requires no cover saturation.

Let \(pq\) be the physical deficient block and \(\{r,s\}\) its complementary row pair. The covers omitting \(p\) and \(q\) have crossing sum eighteen, so their nine missing pairs give selected degree exactly one at each cover vertex. The covers omitting \(r\) and \(s\) each have crossing sum seventeen, hence ten missing pairs. Literal legality gives degree at least one at each of their nine vertices, so each has exactly one degree-two vertex and eight degree-one vertices. In particular, neither deficient cover is incorrectly treated as an exact-one cover.

The two degree-two vertices must lie in the same component. If separated, each of their twelve-vertex components would have total selected degree thirteen, impossible because every selected edge contributes two to that sum. The remaining two components are perfect matchings. This parity argument uses all graph vertices and does not assume that a selected edge already joins the two exceptional vertices.

In the defective component, summing selected degrees over the three vertices with each fixed omitted row gives totals three at \(p,q\) and four at \(r,s\). A graph edge between omitted indices \(u,v\) belongs to their complementary physical pair block. Consequently the four incidence sums yield

\[
q_{pq}=q_{rs}+1,\qquad q_{pr}=q_{qs},\qquad q_{ps}=q_{qr},\qquad q_{rs}+q_{pr}+q_{ps}=3.
\]

These are valid surplus-degree identities. They impose no additional equality at either deficient cover. Set \(D=(q_{rs},q_{pr},q_{ps})\), keeping this coordinate order throughout the graph audit.

For an ordinary perfect-matching component, the exchange graph has every degree one or three. Its complement is empty, a triangle, or a four-cycle, giving a complete graph, a star, or an ordinary matching. A star or complete graph contributes one missing pair to each block; an ordinary matching contributes three to its two complementary blocks and zero elsewhere. Thus the two ordinary components contribute, up to opposite-type coordinate order, precisely \((2,2,2),(4,1,1),(6,0,0),(3,3,0)\). Subtraction from \((3,3,3)\), with every defective count nonnegative, leaves only

\[
D=(1,1,1)\quad\text{or a permutation of }(3,0,0).
\]

The first case requires two star-or-complete ordinary components; the second requires two different ordinary matching types. The subtraction is necessary for the proposed physical counts and is exhaustive.

## Complete nine-placement graph check

The degree-two vertex with omitted row \(r\) has minority row in \(\{p,q,s\}\), and the one with omitted row \(s\) has minority row in \(\{p,q,r\}\). These give nine placements. Two share minority \(p\) or \(q\); one is the exchange pair \((r,s),(s,r)\); the remaining six have no edge between the exceptional vertices in the underlying graph.

If their joining edge is selected, its removal reduces both degrees from two to one and leaves every other selected degree unchanged. It therefore restores a perfect matching. The edge joins omitted rows \(r,s\), so its physical block is exactly \(pq\). The full crossing assignment is then an all-six cover assignment with one additional missing cell in that deficient block.

In a shared-minority placement the joining internal edge must be selected. Without it, both degree-two vertices would require their only remaining internal edge to the third vertex, giving that normal vertex degree at least two. For the exchange-pair placement, if their exchange is absent, each exceptional vertex needs both internal edges of its minority triangle. All exchanges incident to minority rows \(r\) and \(s\) are therefore absent. The other two triangles are normal and must each have exchange degree one or three; the only available exchange is \(pq\), which must be selected. This proves the exceptional case \(H=\{pq\}\), including the critical absence of the exchange between the two degree-two vertices.

For the six nonadjacent placements, exchanging the abstract index names \(p,q\) and \(r,s\) gives two forms, with respective multiplicities two and four. This describes an explicit labeled graph and does not assert any permutation symmetry of the physical seed.

At a minority triangle with one degree-two vertex, an absent exchange at that vertex forces both its internal edges and forbids both other exchanges. A present exchange leaves exactly one internal edge, joining the unique other vertex without an exchange; exactly one of the other two exchanges is present. Normal triangles retain exchange degree one or three. These local rules uniquely determine all internal edges once the exchange set is fixed.

For form I, the exceptional vertices are \((r,p),(s,q)\). Write \((a,b,c,d,e,f)=(pq,pr,ps,qr,qs,rs)\) for exchange indicators. If \(a=0\), the exceptional rules give \(c=b,d=e\), and normality gives \(b+e+f\) odd. The four choices of \((b,e)\) yield the first four rows below. If \(a=1\), they force \(b=e=1,c=d=0\), and normality forces \(f=0\), giving the last row. The independently recounted ordered block counts are:

| Form-I exchange set | \(D=(q_{rs},q_{pr},q_{ps})\) |
| --- | --- |
| \(\{rs\}\) | \((2,0,1)\) |
| \(\{qr,qs\}\) | \((0,1,2)\) |
| \(\{pr,ps\}\) | \((0,1,2)\) |
| \(K_4\setminus\{pq\}\) | \((0,1,2)\) |
| \(\{pq,pr,qs\}\) | \((1,2,0)\) |

For form II, the exceptional vertices are \((r,p),(s,r)\). If \(b=0\), the first exceptional triangle forces \(a=c=0\). The choices \(f=0,1\) then force respectively \((d,e)=(0,1),(1,0)\). If \(b=1\), the second exceptional triangle forces \(f=1,d=0\), while the first gives \(a+c=1\); normality gives \(e=c\). This supplies exactly the other two rows:

| Form-II exchange set | \(D=(q_{rs},q_{pr},q_{ps})\) |
| --- | --- |
| \(\{qs\}\) | \((0,2,1)\) |
| \(\{qr,rs\}\) | \((1,0,2)\) |
| \(\{pq,pr,rs\}\) | \((2,1,0)\) |
| \(\{pr,ps,qs,rs\}\) | \((0,2,1)\) |

Every table entry was rederived by the complementary-omitted-index rule. An exchange \(uv\) contributes to the complementary physical block; an internal edge between \((u,v)\) and \((w,v)\) contributes to block \(vk\), where \(k\) is the fourth row index. For example, form I with \(H=\{rs\}\) has the exchange contribution in \(pq\), exceptional-triangle internal contributions in \(pq,ps,pq,qr\), and normal-triangle contributions twice in \(rs\). Hence its ordered \(D\) is \((2,0,1)\), with \(q_{pq}=3=q_{rs}+1\). The same rule gives the other eight displayed rows and their required complementary equalities.

All nine table rows have coordinate multiset \(\{0,1,2\}\), incompatible with the necessary defective count types. The split covers all nine vertex placements and all local exchange choices. Therefore the only surviving cover mechanisms are an all-six assignment with one extra missing pair, and the exceptional \(H=\{pq\}\) component with two star-or-complete components.

## The one-pair repair obstruction

The retained all-six cover classification gives two exhaustive regimes: three distinct ordinary matching types, or three star-or-complete components. The new proof correctly strengthens the old literal contradiction to at least two violations with no crossing pair in common. A single additional missing pair can then repair at most one of them.

In the distinct-matching regime, each block \(ij\) has missing cells \((f,f),(f-1,f),(f,f-1)\), where \(f=f(ij)\). On physical rows 023, the primary's \(\alpha=f(23),\beta=f(03),\gamma=f(02)\) are distinct. The first witness has columns \((\alpha,\beta,\gamma)\), and each pair avoids its own block's \(f\)-value. In the witness shifted by minus one, each pair instead has endpoint-value set \(\{f,f+1\}\), still outside all three missing cells. Both triples use all three physical columns and are old edges by the first branch of `present()`. Corresponding physical pairs have different columns after the nonzero uniform shift, so the witnesses share no crossing pair.

For star-or-complete components, an active center \(h_a\in S=\{0,2,3\}\) blocks exactly the two all-column bijections satisfying \(p(a)=h_a\); an inactive center blocks none. At most two active centers cover at most four of the six bijections. With three active centers taking exactly two distinct row values, there are two single-bijection pair overlaps and no triple overlap, so the union has size four. With three distinct centers, all three pair overlaps and the triple overlap are the same single bijection, again giving union size four. Thus every pattern except a common active center leaves at least two unblocked all-column triples. Two distinct all-column triples on the same physical rows cannot share a crossing pair, since two assigned columns determine the third.

For a common center, the retained counteredge has three uniform cyclic column rotations. Uniform rotation preserves the literal predicate on three distinct physical rows: column equality and cyclic predecessor/successor relations are unchanged, and the physical row order is unchanged. It also preserves the common-star assignment, whose missing cells are exactly equalities of \(q_i=c_i+t_i-\mathbf1_{\{i=h\}}\). The three rotated witnesses have pairwise disjoint crossing pairs. At least two therefore survive any single additional missing pair. This excludes the repair mechanism without assuming any row permutation symmetry or internal completion.

## Exceptional cell check and all six physical placements

Uniform cyclic column rotation may set the defective component index to zero; the preceding literal invariance justifies this normalization. Put \(D=\{p,q\}\) for the deficient block endpoints and \(F=\{r,s\}\) for their complement. Here the set notation \(D\) is distinct from the earlier ordered count triple.

The exceptional missing-cell table follows directly from \(H=\{pq\}\) and the two degree-two vertices. The normal minority triangles \(p,q\) give the two \(pq\) cells \((2,0),(0,2)\). The exchange \(pq\) gives the \(rs\) cell \((0,0)\). The two internal edges at each exceptional minority triangle \(r,s\) give precisely one cell \((D=0,F=2)\) in each of the four mixed blocks. These are seven distinct selected graph edges: two in \(pq\), one in each other block. No cell comes from a selected \(rs\) exchange, which is absent.

On actual physical rows \(S=\{0,2,3\}\), transformed values equal physical columns. An all-column triple has an exceptional missing pair exactly when the row \(p(0)\) carrying zero belongs to the deficient endpoint set. If zero lies in \(D\), its pair with the row carrying two is either a \(D\)-to-\(D\) cell or a \(D\)-to-\(F\) cell in the table. If zero lies in \(F\), none of the unequal-coordinate zeros has the required orientation, and an all-column triple cannot contain the equal-coordinate \(F\)-to-\(F\) zero.

The normal components can block such a triple only through \(h_1=p(1)\) or \(h_2=p(2)\). If \(|D\cap S|=2\), the two remaining bijections place the sole \(F\) row at zero and interchange the two \(D\) rows at one and two. Blocking both forces the two normal centers to equal the same one of those \(D\) rows. If \(|D\cap S|=1\), four bijections remain. Each normal condition covers at most two, so both must be active and their two-element sets disjoint. Different centers overlap in one bijection; equal centers omit exactly the two bijections placing that center at zero. Thus this common center must be the unique row in \(D\cap S\). Both cases establish precisely \(h_1=h_2=h\in D\cap S\).

Because \(S\) omits only physical row 1, these cases explicitly cover all six deficient blocks:

| Physical deficient block | Possible forced common center |
| --- | --- |
| 01 | 0 |
| 02 | 0 or 2 |
| 03 | 0 or 3 |
| 12 | 2 |
| 13 | 3 |
| 23 | 2 or 3 |

Compare the exceptional assignment with the common-star all-six assignment centered at the forced \(h\). Write \(k\) for the other deficient endpoint. Components one and two agree. In component zero, block \(hk\) gains the zero \((h=2,k=0)\); each \(kF\) block replaces zero \((k=0,F=0)\) by \((k=0,F=2)\); the \(hF\) and \(FF\) zeros are unchanged. Every added zero therefore has transformed endpoint-value set \(\{0,2\}\). Removed zeros cannot destroy a selected witness pair.

The actual common-star witnesses are:

| Center | Physical old triple | Transformed values | Common-star \(q\)-values |
| ---: | --- | --- | --- |
| 0 | \(0_1,1_0,2_1\) | \((1,2,1)\) | \((0,2,1)\) |
| 2 | \(0_0,1_2,2_0\) | \((0,1,0)\) | \((0,1,2)\) |
| 3 | \(0_0,1_2,3_0\) | \((0,1,0)\) | \((0,1,2)\) |

Their \(q\)-values are pairwise distinct, so each has all three pairs selected in the common-star assignment. None of their transformed triples contains both zero and two; hence none uses an added exceptional zero. All three pairs of the applicable witness remain selected after the exceptional modification, for every deficient block in the physical placement table.

## Literal legality and final scope

For center 0, the repeated physical column is one and its highest vertex is red row 0; the singleton in column zero is its predecessor. For centers 2 and 3, the repeated column is zero with highest vertex again red row 0, and singleton column two is its predecessor. Thus the directional red successor rejection is false and the blue repeated-column rejection is inapplicable in every case.

The cyclic left column has blue highest vertex at row 1 and the right column has red highest vertex at row 0. The final deletion exception still fails: the two lowest physical positions have different columns, respectively \((0,1)\) or \((2,0)\). The center-3 witness is checked in its actual row order 013; its bottom blue vertex does not change the highest repeated-column vertex or the final unequal-column test. The literal predicate therefore accepts every displayed witness as an old edge.

Each witness uses three distinct old rows and all three of its crossing link pairs. Together with the new label it violates the corresponding original old-edge link clause. Changing internal loops, ordinary within-row pairs, or weights cannot repair that violation. Both exhaustive cover mechanisms are therefore impossible, proving the primary theorem for every physical placement independently of any improvement premise.

The conclusion excludes this exact five-six/one-five crossing skeleton in the fixed ordered RBRB seed. It does not exclude every other crossing-sum-thirty-five pattern, smaller crossing sums, other seed orders, or the full four-row route. It supplies no actual density improvement and does not resolve the ordinary Turán counterexample objective; the retained best actual verified density remains `5/9`.
