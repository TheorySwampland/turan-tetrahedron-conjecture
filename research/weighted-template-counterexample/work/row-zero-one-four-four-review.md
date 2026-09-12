# Zero-or-one and two count-four row review

## Result

**PASS.** Lacia independently audited the complete frozen [proof](row-zero-one-four-four.md) by hand. The proof establishes copositivity of every three-row principal matrix \(C=5J-A\) with diagonal-count multiset \((0,4,4)\) or \((1,4,4)\) in an actual legal old-pair link on the ordered RBRB seed. It covers all four row supports and every position of the low-count row.

The stronger local statement also passes: if P has one ordinary pair and two loops, E has two ordinary pairs and no loops, and \(b_{PE}=6\), then

\[
b_{PL}=6\Longrightarrow b_{LE}\le4,
\qquad
b_{EL}=6\Longrightarrow b_{PL}\le4.
\]

Here L may have arbitrary internal selection. Neither implication uses a selected loop or ordinary pair of L. In particular, the application to count zero or one does not introduce a missing loop or compare with a modified link.

The reviewed primary file has SHA256

```text
e836f78fb72003048247d39edeb12eba9c69bda5cb9be9184ac81c161b0c63e5
```

This digest was obtained independently by a metadata-only hash operation. The primary proof was not edited.

## Method

Lacia read the complete [entry](../ENTRY.md), [problem statement](../input/statement.md), primary proof, [row geometry](row-count-geometry.md), [star frontier](row-star-frontier.md), [low-diagonal note](row-low-diagonal.md), and [model source](row-link-model.py). The model was read strictly as text. The full audit was derived independently rather than accepted from earlier review conclusions; a separate hand analyst additionally checked reflection, the E-to-L phases, and order coverage.

No mathematical program, enumeration program, model import, native solver, proof checker, or search was run. Tool use was limited to ordinary text reads, file metadata, hashing, and writing this new review. The style-markdown skill was read and applied. Only this review file was written.

## Pair audit

A count-four row has the stated P or E type because its count is twice its number of ordinary pairs plus its number of loops. Each type requires at least three zeros in every incident block: P has two distinct loop zeros and a separate ordinary-pair requirement; E's two ordinary pairs require zeros in all three opposing columns or rows. Thus every cross count in the requested three-row support is at most six, independently of L's internal selection.

The saturated count-four pair classification is valid. PP needs four distinct loop zeros. For EE, upper-red E forces zeros \(12\), one of \(01,11\), and one of \(10,20\); requiring every zero row then leaves \(\{20,01,12\}\), which permits no lower ordinary pair. An opposite-color upper E and lower P are impossible because the E pattern permits only one diagonal zero, whereas lower P needs two. The surviving P/E phase normalizes to red P with pair \(e_0\), loops 0 and 2, E pairs \(e_0,e_1\), and P-to-E zero set \(N=\{02,11,21\}\). Blue E must lie below P.

Rotation preserves the literal predicate. Reflection \(c\mapsto2-c\) with color exchange swaps predecessor and successor and preserves its final exception: it exchanges the two occupied-column roles while exchanging red and blue. Sorting within a row causes no difficulty. When the two column-highest colors differ, their highest rows differ, and the bottom-two-column equality in the exception is equivalent to the singleton lying strictly above the repeated-column pair. This condition is preserved. The normalization therefore applies to the literal model, including repeated labels.

Directly applying the upper/lower rules to P gives exactly the stated necessary PL phases. In normal order its loop zeros are \(02,21\), with an additional zero in \(01\) or \(11\), hence saturated phase Z or N. For blue L above red P, its loop zeros are \(00,22\), with an additional zero in \(02\) or \(12\), hence X or Y. No L-internal premise appears.

For saturated EL, the same ordinary-pair rules give, in E-to-L orientation,

\[
\mathcal F=\{12,u,v\},\quad u\in\{01,11\},\quad v\in\{10,20\}
\]

when the upper EL row is red. If E is lower, the lower-pair rules give the same E-oriented pattern after transposition. Reflection leaves the unordered E pair set \(\{e_0,e_1\}\) invariant and gives precisely

\[
\mathcal F'=\{10,u,v\},\quad u\in\{21,11\},\quad v\in\{12,02\}
\]

when the upper EL row is blue.

## Star audit

For \(b_{PL}=6\), the normal cases force the four leaf-block corners \(00,02,20,22\). Lacia checked every displayed P-column witness against both N and Z. The incident pairs are selected, and the triples are all-column, different-highest-color same-column, or red repeated-column triples with predecessor singleton. The final exception does not delete any of them. E then supplies a fifth zero: its upper-red pair \(e_0\) requires \(01\) or \(11\); its upper-blue pair \(e_1\) requires \(11\) or \(21\); as lower leaf, its two pairs require a zero in upper-leaf row one. Each requirement lies outside the four corners.

For inverse PL, the following independently checked zero lists are in L-to-E orientation; subscripts identify P-column witnesses.

| Order | Phase | Five zeros |
| :--- | :--- | :--- |
| \(L_B,E_R,P_R\) or \(L_B,P_R,E_R/E_B\) | X | \(00_1,02_1,10_2,12_1,20_1\) |
| Same order | Y | \(00_1,02_1,10_2,12_1,21_0\) |
| \(E_R,L_B,P_R\) | X or Y | \(00_2,02_1,10_2,11_0,12_2\) |

All incident pairs avoid the corresponding N and X/Y zero sets. In the first two lines, each repeated-column triple has blue highest repeated-column vertex, successor singleton, and different bottom columns. In the last line, the repeated-column vertex is red with predecessor singleton; the occupied-column highest colors are both red, or the bottom columns differ. Thus the final exception is absent in every case, and the zeros are distinct.

For \(b_{EL}=6\), the all-column witnesses in the proof have selected PE incident cells \(10,12,20,01\), respectively. Their EL incident cells are \(02,20,01,12\), which shows exactly when each witness is available. The following branch check accounts for every phase. “Pair requirement” means \(01\) or \(11\), outside the four individually listed zeros.

| PL order and EL phase | Checked P-to-L zeros |
| :--- | :--- |
| Normal, \(\mathcal F,v=10\) | \(02,21,12,10\), plus pair requirement |
| Normal, \(\mathcal F,v=20\), highest colors differ | \(02,21,12,00,22\) |
| Normal, \(\mathcal F,v=20\), highest colors agree | \(02,21,12,20\), plus pair requirement |
| Normal, \(\mathcal F',v=12\) | \(02,21,12,10\), plus pair requirement |
| Normal, \(\mathcal F',v=02\) | \(02,21,10,00,22\) |
| Inverse, \(\mathcal F',v=12\) | \(00,22,10,21,12\) |
| Inverse, \(\mathcal F',v=02\) | \(00,22,10,21,02\) |
| Inverse, \(\mathcal F\) | \(00,22,12,20\), plus the phase-dependent fifth zero below |

The selected EL diagonal pairs validate the same-column witnesses whenever the highest two row colors differ. When those colors agree in a normal \(\mathcal F\) case, the ordered colors must be RRB: BBR would put blue E above P. In all four allowed RRB placements, \(P_2E_0L_0\) is old, with red repeated-column highest vertex and red predecessor singleton, and forces \(20\). These RRB placements have upper EL row red, so cannot occur in the \(\mathcal F'\) branch that needs different highest colors.

Inverse \(\mathcal F\) has the unique order \(E_R,L_B,P_R\). Its fifth zero is \(10\) for \(v=10\), \(01\) for \(v=20,u=01\), and \(21\) for \(v=20,u=11\). The extra repeated-column witnesses \(E_0L_0P_2\) and \(E_1L_1P_0\) have both column-highest colors red and predecessor singleton, so the final exception is absent. Their incident pairs are selected in the stated phases.

Order coverage is complete. With P normalized red and blue E required below P, the nonmonochromatic possibilities give eight normal PL orders and four inverse orders. A normal lowest P would require both higher rows red and is impossible. The four inverse orders are exactly those in the inverse table. The actual supports 012, 013, 023, and 123 are respectively RBR, RBB, RRB, and BRB; color exchange with reflection covers the last support and any normalization that makes P red. No arbitrary row permutation is assumed.

## Aggregate audit

With \(c=5-k\ge4\) and integer \(p,q,t\ge-1\), the displayed quadratic form is correct. If \(t\ge0\), it dominates \((y-x)^2+(z-x)^2+(c-2)x^2\). If \(t=-1\) and \(p+q\ge0\), either both mixed coefficients are nonnegative, giving \(cx^2+(y-z)^2\), or one equals \(-1\) and the other is at least one, giving the displayed square plus \((c-1)x^2\).

The only remaining integral possibilities are \(t=-1\) with \(\{p,q\}=\{-1,0\}\) or \(\{-1,-1\}\), exactly the dangerous cross counts stated in the proof. Saturated PE forces the P/E classification, and the two audited implications exclude both possibilities. This proves copositivity for arbitrary nonnegative row masses, including boundary masses.

## Scope

The primary proof passes without a correction. Its conclusion concerns actual legal links and the stated strata; it does not follow merely from count inequalities. The stronger local star statement is independent of the third row's internal selection. This review supplies no counterexample, no exclusion of every remaining three-row or four-row profile, and no resolution of the Turán conjecture. The review is complete and frozen at the pinned primary digest.
