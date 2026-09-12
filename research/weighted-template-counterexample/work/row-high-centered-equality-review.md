# Count-four centered equality review

## Verdict

**PASS.** Lacia independently checked the complete [primary proof](row-high-centered-equality.md) against the literal old-edge predicate. For every actual legal old-pair link on the ordered RBRB seed,

\[
a_A=a_B=3,\qquad a_H=4,\qquad b_{AH}=b_{BH}=6
\quad\Longrightarrow\quad b_{AB}\le4.
\]

The audit covers every physical three-row support and center position, P and E centers, L and Q leaves, all phase-compatible row orders, every stated selected-pair incidence, and the predicate's final deletion exception. The former count-five singular boundary is excluded by literal legality. No stronger star bound is inferred from copositivity alone.

## Source and method

The complete primary was reviewed and frozen at SHA-256

```text
537ce33727be00bf3f5269ea21ff7865843e02a6eb4872ce57b639adc10e407b
```

The [predicate source](row-link-model.py), read only as text, has SHA-256

```text
2dd57647be2d0d5909e3b57ceb612ecda25eea78606e3fd2042702eef1762a17
```

For this task Lacia reread the complete [entry](../ENTRY.md), [statement](../input/statement.md), preceding [three-three-four proof](row-three-three-four.md), and literal predicate, then independently derived the center/leaf reductions and checked the final primary. Previously read pair-phase and loop rules were checked against those sources. Shell commands only read source and calculated metadata hashes. No mathematical program, model import, model generation, enumeration, native solver, proof checker, or search was run. Only this new review was written; no primary, older file, or commit was changed.

## Phase and order

The L/Q and P/E classifications exhaust the internal possibilities at their stated diagonal counts. The selected-loop constraints and the prohibition on all three ordinary pairs agree with the literal repeated-label and all-column clauses. Reflection with color exchange and cyclic rotation preserve the relevant predicate, including its final exception; no actual row order is exchanged.

The P-centered saturation phases give every Q leaf loop 1, with the stated N or Z zero set and the opposite-color requirement that P lie above Q. The E-centered Q phases are N for red Q, H for blue Q above E, and the inverse N phase with loop 1 for blue Q below E. The red L phase \(D_-\) holds in either order. Blue L below red E would have three diagonal zeros and a further off-diagonal ordinary-pair requirement, so it cannot be saturated; blue L above E gives \(D_+\). These are necessary conditions only, as the primary states.

For E with L/Q leaves, normalization leaves six red-L/blue-Q orders, three blue-L/red-Q orders, and three blue-L/blue-Q orders. These are exactly the twelve table cases. For E with two Q leaves, the three nonmonochromatic leaf-color choices in each of the three E positions give the nine listed cases. P-centered orders are restricted exactly as in the earlier four-corner proof. Thus no center position or inverse-color phase is omitted.

## Center P

An L leaf would force five incident zeros together with P's two selected loops, excluding saturation. Both leaves are Q. Every prior four-corner witness has both P-incident pairs selected under either N or Z, and its actual row order passes the full predicate. The upper leaf's selected loop 1 then forces \(10\) if red or \(12\) if blue. This is a fifth distinct zero. The repeated-label witness has the allowed predecessor or successor singleton and different bottom two columns, so the final exception cannot delete it.

## Center E with L leaf

Two L leaves have six distinct loop-forced cross zeros, proving the stronger count bound three in that branch.

For one L and one Q, every all-column incidence in the twelve-case table checks directly. In the red-L/upper-blue-Q phase, the witnesses through E columns \(1,2,0\) force \(D_-\). In the blue-L/red-Q phase, E columns \(2,0,1\) force \(D_+\). The three diagonal zeros forced by a lower L of opposite color are disjoint from these sets. When L is upper in these cases, both E-incident diagonal cells at 0 and 2 are selected and the highest two row colors differ, forcing the two additional diagonal zeros.

For red L and blue Q below E, the all-column witness \(L_2E_0Q_1\) is selected and forces \(21\). The additional witness \(L_1E_2Q_2\) uses L-to-E cell \(12\), outside \(D_-\), and Q-to-E cell \(22\), outside N. It is old in all three possible L positions: E is the red highest repeated-column vertex at column 2, while L is its red predecessor singleton at column 1. The final exception is absent. It forces \(12\), which supplements exactly the loop zeros claimed in the third and fourth table rows.

For two blue leaves above E, the L-loop zeros in L-to-Q orientation are \(D_+\) in either leaf order. Both additional witnesses \(L_1Q_0E_0\) and \(L_0Q_2E_2\) have their E-incident pairs selected under \(D_+\) and H. Their repeated-column highest vertex and successor singleton are blue, so they survive the final exception and force \(10,02\). For \(L_B,E_R,Q_B\), the stated diagonal witnesses at 0 and 2 have selected incidences and different highest two colors. Every displayed set therefore contains at least five distinct forced zeros.

## Center E with two Q leaves

All nine rows of the final table pass the selected-pair and full-predicate checks.

* In the three normal N/H cases, the all-column witnesses force \(02,10,21\) in N-to-H orientation. The highest two actual row colors differ, and both diagonal E incidences at 0 and 2 are selected under N and H. The same-column triples therefore force both \(00,22\), giving the table's five zeros without a loop argument. Transposition gives the correct orientation in the other two orders.
* For blue leaves on opposite sides of E, the H-to-N all-column zeros are \(20,01,12\). Again the highest two colors differ and the selected diagonal incidences give \(00,22\). The lower blue inverse phase is correctly retained.
* For two upper blue leaves, all five witnesses through E column 2 have selected incident pairs. The two all-column triples are old directly. The remaining triples have a blue highest repeated-column vertex and successor singleton. In \(A_1B_1E_2\), the blue-left/red-right colors do not trigger deletion because the bottom two columns differ; in the other repeated-column triples both column-highest colors are blue.
* For the two N-phase cases with red upper leaf, the witnesses force \(12,21,02,20\) in both actual E/A orders. The repeated-column corner witnesses survive because their highest repeated-column color is red and their singleton is its predecessor; any exceptional color orientation has different bottom two columns. The selected lower blue loop 1 makes \(A_1B_1B_1\) an old same-column clause with different highest two colors, forcing the fifth zero \(11\).
* For E highest with first lower leaf blue, the all-column zeros \(12,21\) and same-column zeros \(00,22\) are valid. The final witness \(E_0A_0B_2\) uses N cells \(00,20\), both selected. Its red highest repeated-column vertex permits the predecessor singleton, and its bottom two columns differ even if that singleton is blue. It forces the distinct fifth zero \(02\).

## Consequence and limit

The proof establishes at least five missing leaf pairs in every branch, hence the stated bound. The former formal profile has complementary form \((z-x-y)^2+(x-y)^2\) and null ray \((1,1,2)\); these identities are correct but do not themselves establish its unrealizability.

With the proved bound, the primary's stronger estimate is also correct:

\[
2x^2+2y^2+z^2+2xy-2xz-2yz
=(z-x-y)^2+x^2+y^2.
\]

It is positive for every nonzero nonnegative mass vector: equality forces \(x=y=0\), then \(z=0\). This confirms the strict conclusion under the two stated saturated cross blocks. No general four-row classification or ordinary-density counterexample follows from this bounded result. The primary is frozen at the hash above, and this independent review is frozen on completion.
