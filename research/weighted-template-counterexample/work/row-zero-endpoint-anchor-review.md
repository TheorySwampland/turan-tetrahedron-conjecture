# Zero-endpoint count-seven anchor review

## Status

**PASS.** Lacia independently read the complete [primary note](row-zero-endpoint-anchor.md), checked its matrix arithmetic and scope, and reconstructed the displayed-placement literal argument from the cover coordinates and old-edge predicate. The reviewed primary SHA-256 is e1fac7aee863e395c4dddbc03a0f143f1a4e347c266ec13304819de95aa80f70.

The complete entry, current saturation report, relevant pair and centered-star premises, crossing-sum deduction, and literal predicate were read as source during this task. A separate analytic reviewer independently confirmed both arithmetic controls. This review does not assume acceptance of the full newer positive-endpoint theorem: the needed highest-ordinary-pair subcase is proved directly in the primary and checked below.

Source inspection, metadata hashes, and hand reasoning were the only methods used. No mathematical program, import, AST processing, grid, enumeration execution, native solver, proof checker, historical arithmetic replay, or external search ran. Only this new review is written; no primary, older artifact, or implementation is changed.

## Matrix and normalization

The determinant formula \(6d-26\), all six pair minors, and all four triple minors agree for both \(d=4\) and \(d=3\). Positive leading pivots prove positive definiteness of the stated proper blocks. For the second matrix, the displayed two-square identity on \(023\) is exact and has kernel \((1,2,1)\). It is the only singular proper triple; demanding strict triple determinants would incorrectly discard this formal boundary case.

Both matrix-vector products are correct. The final masses satisfy \(Cw=-2\mathbf1\), with sums \(204\) and \(42\). The adjugate normalization is explicit and correct: the first final vector is canonical, while the second is one quarter of its canonical adjugate vector.

The identity \(W=5S^2+2S\) gives \(W=208488\) and \(8904\). The resulting conditional values are respectively

\[
(Q,K,\text{margin})=(613,127970424,1831),
\qquad
(127,1138032,373).
\]

Both margins equal \(9S-5\). These are exact formal extension values under the retained old-edge and omitted-\(xxi\) convention, not received legal templates.

The crossing sum, triangle sums, endpoint bounds, internal totals, and unit scores all check. The empty endpoint prevents application of the proposed positive-endpoint implication. The four-row all-six theorem and the retained count-three centered equalities also have absent premises. Each matrix has trivial simultaneous row-column stabilizer: distinct diagonals suffice for the first; crossings seven and five to the fixed zero-count row distinguish the second matrix's two count-two rows. Thus there are twenty-four placements each, and their different diagonal multisets make the families disjoint.

## Literal coordinate check

On the displayed RBR support, a cover cell \((a,p)\) has \(t=-a-p\). Its three labels mean missing physical pairs \(AP(a,p)\), \(AT(a,-a-p)\), and \(PT(p,-a-p)\), respectively. This correspondence is bijective for each pair block. The nine cover triples partition the crossing pairs, so crossing sum eighteen makes their missing-pair conditions exact-one conditions.

If A contains ordinary pair \(01\), its AP constraints require a zero in column one and another in column two, both in rows zero or one. The four X sets in equation (7) therefore exhaust the two available AP zeros. Its AT constraints translate exactly to \(Y02\lor Y11\) and \(Y01\lor Y10\).

The three extra witnesses have the following cover coordinates:

| Physical APT columns | AP label | AT label | PT label |
| --- | --- | --- | --- |
| 002 | X00 | Y01 | Z10 |
| 221 | X22 | Y20 | Z02 |
| 101 | X10 | Y11 | Z20 |

Each witness has a highest red repeated-column vertex and predecessor singleton. In every case the two lowest columns differ, so the final deletion condition fails. All three are therefore old edges under the literal predicate.

If X01 is present, exact-one excludes Y01. The second ordinary-pair condition forces Y10, while the first witness forces Z10. Otherwise X11 is present. With X02, the second witness forces Y20 and the third forces Z20. With X12, the first ordinary-pair condition forces Y02, which again lets the second witness force Y20; the third still forces Z20. Each case contradicts exact-one labeling of a single cover cell. No loop at the empty endpoint P was assumed.

The displayed count-two row A must consequently have two loops. If its count-four neighbor T were type P, those two rows would each have two loops. Their forced zeros have disjoint cyclic offsets, giving four distinct zeros in a block that allows only three. Thus T must be type E. This proves the stated restriction for both displayed targets.

## Scope

The literal probe narrows the displayed physical placement only. It neither transfers this conclusion to every row permutation nor proves an exclusion of all forty-eight profiles. The singular proper face remains an aggregate condition, not a feasibility certificate. Both formal targets still require complete Boolean link legality and literal multiset reception before any construction claim. The primary correctly leaves that realization question unresolved and authorizes no mathematical execution.
