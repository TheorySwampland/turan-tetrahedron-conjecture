# Crossing-sum-thirty-four geometry: independent review

## Decision and frozen input

**PASS for the stated bounded result.** Lacia independently read the complete [primary proof](row-crossing-34-geometry.md) and checked every case by hand. Every all-six cover assignment requires at least three additional missing pairs for literal legality. Consequently every actual sum-thirty-four pattern considered in the note must have a cover component with no perfect matching. For the one-count-four pattern, the component-size regime \((8,6,6)\) is impossible. The proof does not exclude that pattern's split-surplus regimes or the remaining nonmatching regimes of the two count-five patterns.

The author confirmed the primary frozen at SHA-256 `41de5e555c5453a96450c00b45e47a5b93cbcdf7e66a3efc29ae5fc0ee68417f`. The complete [entry](../ENTRY.md) and [current report](../output/row-crossing-35-report.md) were read, together with the retained graph and all-six proofs and the literal `present()` and `pair_data()` definitions as source text. The retained near-six proof was already fully reviewed in this reviewer's preceding task. Source identities are:

| Source | SHA-256 |
| --- | --- |
| [Current crossing-sum-thirty-five report](../output/row-crossing-35-report.md) | `ed4520cba309d780ea524e9adb00e670e43ab8f4b4a22013fae539d2367f783c` |
| [Four-cover graph proof](row-four-triangle-saturation.md) | `631a3531db33aaa66531887b7d14847f8720da48b34052ef1792e15cdca34e69` |
| [All-six proof](row-all-six-geometry.md) | `6e79976e797ebb6403d5de1bdd9e5e4be3c79b9bc4655d9aa73da93d58c4febe` |
| [Near-six proof](row-near-six-crossing.md) | `69698acd7d68c8168728b548f3406747ed1fb85c8401e81f45897dd16dc51fd6` |
| [Literal model source](row-link-model.py) | `2dd57647be2d0d5909e3b57ceb612ecda25eea78606e3fd2042702eef1762a17` |

A separate read-only hand reviewer independently checked the exact crossing clauses, repeated-label completion, center forcing, both component completions, physical missing-cell table, and final witnesses, also finding no issue. This reviewer separately checked the entire repair obstruction and matching extraction, so the supplementary review's conditional scope leaves no part of the new proof unchecked. No mathematical program, import, AST processing, model generation, enumeration program, native solver, proof checker, or historical replay was used. Only this new review was written; no primary or older artifact was edited.

## Exact representation and surplus

The retained transformation \(y_i=c_i+t_i\), with \(t=(0,2,0,0)\), gives the three twelve-vertex components without assuming saturation. Each graph edge is a missing crossing pair in the block complementary to its omitted indices. Literal cover legality requires selected degree at least one, not exactly one at deficient covers.

At crossing sum thirty-four there are twenty missing pairs. The omitted-class surplus is the sum of deficiencies in that class's complementary triangle; its total is four because each deficient block appears in two covers. Direct substitution gives \((0,0,2,2)\), \((0,1,1,2)\), and \((1,1,1,1)\) for the three respective patterns. A component has at least six edges and even total surplus \(2|E|-12\). Thus only \((8,6,6)\) and \((7,7,6)\) are possible, and every six-edge component is a perfect matching.

The sixty-clause representation is exact. On supports 012 and 013, the all-column and same-column branches give the nine cover triples. Among two-column triples, the predecessor singleton survives in the last or middle physical position, giving exactly the six printed extras. A singleton in the first position would require the blue repeated-column rule and is then deleted by the blue-left/red-right exception. On 123 the colors reverse these directional choices, giving precisely the six successor extras. On 023, same-column triples are absent, all three predecessor-singleton positions survive and form the nine cover triples, and the six all-column triples are the extras. Thus each physical support contributes exactly fifteen old triples, with no missing or duplicated case.

An old triple with two positions in one row contains a same-row pair. Setting every such link pair absent satisfies its link clause even when positions repeat the same old label and clause literals coincide. Omitting repeated-new-label edges handles the corresponding repeated-new-label cases. Therefore satisfaction of the sixty distinct-row clauses really is equivalent to crossing-only legality and would permit the stated empty-internal completion. The note does not assert that any remaining assignment satisfies them.

## Three pair-disjoint violations in every all-six regime

The star-or-complete case split is exhaustive. An active center blocks two of the six all-column bijections on physical rows \(S=\{0,2,3\}\). Zero or one active center leaves at least four; two different active centers leave three. The only cases requiring an additional witness are two equal active centers with an inactive third, three active centers with a repeated value, three distinct active centers, and a common active center. The primary treats each.

When two centers agree, uniform cyclic rotation places the exceptional component at zero. The two remaining all-column violations place the common center at column zero, even when the exceptional center is active at a different row. The additional old triple \(0_1,1_0,j_1\) has transformed values \((1,2,1)\), so component zero cannot affect any pair. Subtracting one at the common center gives three distinct values. Its only pair wholly in \(S\) has equal columns, and its other pairs involve row one; hence it shares no pair with either all-column violation. The red predecessor rule and unequal bottom columns establish literal old-edge presence for every prescribed \(j\).

With three distinct active centers, choose component \(a\) centered at physical row zero. The witness \(0_a,1_{a-1},2_a\) has transformed values \((a,a+1,a)\). Its equal-value pair is selected because the component-\(a\) center is an endpoint. Either remaining pair could be missing only if component \(a+1\) were centered at row one, which is excluded by activity. Its equal-column pair and row-one pairs make it disjoint from both all-column witnesses; its literal predecessor check passes. With one common center, the retained witness's three uniform rotations are selected old edges and pair-disjoint. Uniform column rotation preserves the physical row order and cyclic predicate; no row permutation is used.

Both distinct-matching orientations were checked independently after normalizing \(f(23)=0\). In the first orientation, \(f(12),f(13),f(23)=(1,2,0)\); the third witness's transformed cells \((0,2),(0,1),(2,1)\) avoid their respective three-cell zero sets. Its 23 cell differs from both all-column witnesses' cells. Its repeated column has highest vertex blue row one and a successor singleton, with unequal lowest columns. In the second orientation, \(f(01),f(02),f(12)=(0,1,2)\); the third witness's cells \((0,1),(0,0),(1,0)\) likewise avoid the zero sets. Its 02 cell differs from both preceding witnesses' cells, and the literal red predecessor check passes. The first two witnesses in each orientation are the retained pair-disjoint all-column pair.

Thus every all-six cover assignment has three old-edge violations whose crossing-pair sets are pairwise disjoint. Two additional missing pairs cannot block them all. This is a necessity claim, not an assertion that three repairs suffice.

## Perfect-matching extraction and count-four reduction

If all three selected component graphs contain perfect matchings, retaining one per component leaves eighteen missing pairs and restores exactly two link pairs. The extracted cover assignment has crossing counts dominating the target. The retained opposite-pair classification excludes every extracted pattern except all-six: one ordinary matching component gives two count-four blocks; two give count-two blocks or four count-five blocks; three with a repeated type give a count at most three. None can dominate a target with only one count-four block or two count-five blocks and all other counts six. Both remaining regimes are all-six. The repair obstruction therefore proves that an actual target needs at least one nonmatching component.

For the one-count-four \((8,6,6)\) case, the defective component's omitted-class degree totals are \((3,3,5,5)\). Incidence counting gives \(q_{pq}=q_{rs}+2\), equal other opposite counts, and \(D=(q_{rs},q_{pr},q_{ps})\) with coordinate sum three. Subtracting the two ordinary components' possible contributions leaves \(111\) or a permutation of \(300\). Each physical block has only three cells in a component, so \(q_{pq}=x+2\le3\) removes \(300\), leaving \(111,030,003\). In either latter case the six cells in two full complementary blocks are exactly an ordinary matching component; the remaining two cells are in \(pq\). Removing them returns an all-six assignment, already excluded.

## Center forcing and the two completions

In the remaining \(111\) case, the defective component contains all three \(pq\) cells and one cell elsewhere. With its index normalized to zero, the \((1,2,1)\) witness forces \(h_2=1\) whenever \(h_1\) is active. In that case the all-column clauses would require two bidirectional blocks, while only \(pq\) can be bidirectional. Two inactive centers would require six arcs where at most four are available. Thus \(h_1\) is inactive and \(h_2=r\in S\).

The four remaining all-column clauses force exactly \(p\leftrightarrow q,r\to p,r\to q\). Therefore \(S=\{p,q,r\}\) and \(s\) is physical row one. In particular, deficient blocks containing row one have already been excluded; the surviving physical possibilities are \(pq=23,03,02\), with \(r=0,2,3\), respectively.

The graph completion argument was reconstructed directly. The three \(pq\) edges are \(R_sS_r,R_pS_p,R_qS_q\); the two forced arcs add \(Q_pS_p,P_qS_q\). The \(rs\) choice \(P_qQ_p\) repeats already covered omitted-\(p/q\) vertices and is impossible. Choice \(P_sQ_s\) forces \(Q_rR_q,P_rR_p\), giving the ordinary star at \(r\) plus two extra \(pq\) zeros. Choice \(P_rQ_r\) forces \(Q_sR_s,P_sR_s\), giving exactly the printed transformed-zero table. No other choice can keep all omitted-\(p/q\) degrees one. The latter graph really has no perfect matching: among its components are two three-vertex paths and a three-leaf star. It is correctly retained as a separate mechanism.

For \(h_1=*\), the witness with transformed values \((0,1,0)\) avoids the defective zeros: its equal-zero pair contains \(r\), and neither row-one pair has the required defective orientation. The complete component one supplies only equal-one zeros, and component two supplies cells containing two. Literal old-edge presence follows from the red predecessor rule and unequal bottom columns. Hence only \(h_1=1,h_2=r\) remains.

## Physical conversion, witness, and open scope

The final missing-cell table was independently recombined from all three components and converted with \(c_1=y_1-2\). In particular, the transformed D-to-row-one cells \((0,2),(0,1),(2,2)\) become physical \((0,0),(0,2),(2,0)\), while the transformed r-to-row-one cells \((2,0),(0,1),(2,1)\) become \((2,1),(0,2),(2,2)\). The other two block rows have zero shift and are correct as printed.

For \(r=0\), the final witness has oriented D-r, D-1, r-1 cells \((0,1),(0,1),(1,1)\); for \(r=2,3\) they are \((1,0),(1,1),(0,1)\). Each avoids its physical zero set. Every witness repeats column one with highest repeated vertex red row zero, has a predecessor singleton in column zero, and has unequal lowest columns. This checks the actual physical row order, including the bottom blue vertex when \(r=3\). Every permitted completion therefore violates an original old-edge link clause using three distinct rows, independently of internal pairs or masses.

The \((8,6,6)\) count-four regime is closed. Its remaining surplus splits are exactly \((2,0)+(0,2)+0\) and \((1,1)+(1,1)+0\), both with edge counts \((7,7,6)\); they remain open. A seven-edge component can have one degree-three vertex, so the old near-six two-degree-two analysis cannot silently replace this remainder. The adjacent-five and disjoint-five nonmatching regimes also remain open, with both component-size patterns still permitted by their surplus data.

The primary's exact sixty-clause formulation preserves this remainder without claiming a fixture or authorizing computation. The accepted report's \(B\le34\) and at-most-two-saturated-triangle bounds retain their improvement-only scope. This new note adds the two stated crossing-only obstructions and nothing approaching a full crossing-sum-thirty-four classification. The ordinary strict-density counterexample goal remains unresolved; the retained best actual verified density remains `5/9`.
