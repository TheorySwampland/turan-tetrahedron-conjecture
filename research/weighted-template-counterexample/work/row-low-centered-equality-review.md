# Count-three centered equality review

## Verdict

**PASS.** Lacia independently checked the complete [primary proof](row-low-centered-equality.md) against the literal `present()` predicate in [the frozen model source](row-link-model.py). Every actual legal old-pair link on the ordered RBRB seed satisfies

\[
a_U=3,\qquad a_A=a_B=4,\qquad b_{UA}=b_{UB}=6
\quad\Longrightarrow\quad b_{AB}\le4.
\]

The review covers all four three-row supports, every position of the count-three center, both center types L and Q, all high-row type combinations PP, PE, and EE, selected-pair incidence, and the final old-edge deletion exception. The stated singular high-high count-five profile is therefore unrealizable. This conclusion follows from literal legality; the previously established copositivity of the stratum would not suffice.

## Source and method

The reviewed primary is frozen with SHA-256

```text
9bf94bb41be322cf8005c96c668bba84bdac274935d4938ec74b71a8665addae
```

The predicate source read as text has SHA-256

```text
2dd57647be2d0d5909e3b57ceb612ecda25eea78606e3fd2042702eef1762a17
```

Lacia read the complete [entry](../ENTRY.md) and [statement](../input/statement.md), the full primary, the preceding three-three-four, low-diagonal, zero-or-one, saturated-star, and row-count geometry proofs, and the model source as text. The audit used independent hand reasoning. Shell commands only read sources and calculated metadata hashes; no mathematical program, enumeration program, model import, native solver, or proof checker was run. Only this new review was written. The primary and all older files were left unchanged.

## Internal type and pair phase

The internal classifications are exhaustive: ordinary pairs contribute two and loops contribute one, while the all-column old triple forbids all three ordinary pairs. Count three is therefore L or Q; count four is P or E. The red internal pair \(e_i\) permits precisely the loop positions used in the primary. Rotation, and reflection accompanied by color exchange, preserve the relevant literal predicate; no row-order permutation is used.

The saturated Q phase table was checked independently. With Q red and its pair \(e_0\), a red P must have \(e_2\), loops 1 and 2, and Q-to-P zeros S. A blue P must have \(e_0\), the same two loop positions, Q-to-P zeros V, and lie above Q. Both require Q loop 0.

For Q above E, its ordinary-pair requirements and the three distinct zero rows required by E force N and E pairs \(e_0,e_1\). With Q loop 0, zero \(02\) forces the remaining zeros \(11,21\). With Q loop 2, the alternative three-row zero pattern \(01,12,21\) supports only one lower ordinary pair, so it cannot be E. For red E above Q, its three-column requirements and Q's lower-pair conditions again force the transposed N pattern and the same E pairs. Reflecting the opposite-color order gives exactly J, E pairs \(e_0,e_2\), and Q loop 0. Thus neither the inverse phase nor the loop-2 restriction is omitted.

## Three-loop center and two P neighbors

An L/P incident block has five distinct zeros forced by its five selected loops, excluding cross count six. For L/E saturation the three L loops supply exactly D. Blue E above red L would instead have three diagonal zeros and an additional ordinary-pair requirement, so that order is impossible. This proves the stated position restriction on L.

Each of the three remaining L order cases forces all three high-high diagonal zeros using the witnesses in the primary. Their incident pairs avoid D. The repeated-column witnesses have a red highest repeated-column vertex and a red predecessor singleton, so the final exception does not apply. The upper E's two selected ordinary pairs then require two off-diagonal zeros in distinct columns. This establishes five distinct zeros without adding a loop or assuming a high-high saturation.

For Q with two P neighbors, both high rows have loops 1 and 2. All four loop zeros in each BB, BR, and RB table row were checked in the upper-to-lower orientation. The stated upper-pair requirement lies outside these four zeros in every case. RR is excluded by the actual nonmonochromatic support, and no condition on Q's position is needed beyond the already stated pair phases.

## One P and one E neighbor

Direct substitution into S, V, N, and J verifies every entry of the all-column witness table. The complete ordered table contains all six red-P/blue-E orders and all six blue-P orders allowed by P being above Q. Its seven grouped rows have respectively \(2,1,1,2,3,1,2\) members, totaling twelve.

Every additional Q-incident pair was checked in the actual phase. The two ordinary-pair clauses use selected P pairs: \(E_1P_0P_2\) uses \(e_2\) and has three columns, while \(P_0P_1E_0\) uses \(e_0\) with a blue repeated-column highest vertex and a blue successor singleton. Each forces a new zero outside the other four. The loop zeros used in the table have the correct orientation even when P is the lower high row.

The remaining repeated-column witnesses have the permitted predecessor or successor. Whenever their occupied-column highest colors are blue-left/red-right, the bottom two columns differ. The same-column witnesses have differently colored highest two rows. These are direct checks of the final predicate exception, not just its initial color rule.

The draft witness \(P_2E_2Q_0\) in the final grouped row is invalid because its Q-to-P cell \(02\) belongs to V. The primary records this rejected draft explicitly and uses the valid replacement \(P_0E_2Q_2\). For that replacement, Q-to-P cell \(20\) avoids V and Q-to-E cell \(22\) avoids J. In both \(P_BE_BQ_R\) and \(E_BP_BQ_R\), the repeated column is 2, its highest vertex is blue, and the column-0 singleton is blue; hence the triple survives the final exception and forces the required P-to-E zero \(02\). The companion witness \(P_0E_0Q_1\) also has both incident pairs selected and survives because its bottom two columns differ.

## Two E neighbors

The primary covers the nine possible position/color cases: three with Q highest, three with Q middle, and three with Q lowest. Every listed Q-column witness was checked against N or J in its actual endpoint orientation.

With Q highest, the blue-upper-E branch forces the four corners and then a fifth zero using the selected E pair \(e_1\). The red-upper-E branch's five direct witnesses all pass. With Q middle, the normal red/red/blue case has the same five direct zeros. In each inverse upper-blue case, the three all-column witnesses and the same-column witness force \(02,10,21,22\); the selected lower pair \(e_0\) in \(A_0B_0B_1\) forces \(00\) or \(01\). Even if B is red, that triple's bottom two columns differ, so the final exception does not remove it.

For Q lowest, all fifteen incident-pair checks in the RBR, BRR, and BBR table pass. The last RBR witness \(A_0B_2Q_0\) has a red highest repeated-column vertex and predecessor singleton; the last BRR witness \(A_1B_2Q_1\) has a blue highest repeated-column vertex and successor singleton. Both have different bottom two columns. In BBR, the first three witnesses have a blue repeated-column pair and its successor Q singleton, again with different bottom two columns; the last two have all columns. Every row therefore supplies five distinct zeros.

## Consequence and limit

All branches force at least five high-high missing pairs, proving the claimed bound. The formal count-five profile has complementary form \((y-x)^2+(z-x)^2\) and null ray \((1,1,1)\), so its exclusion is a substantive legality conclusion. Under the stronger proved bound the primary's estimate is correct:

\[
2x^2+y^2+z^2-2xy-2xz+2yz
=(y+z-x)^2+x^2\ge0.
\]

This review establishes only the stated fixed-seed, three-row implication. It supplies no strict density counterexample, no general four-row exclusion, and no native-search result. The reviewed primary is complete and frozen at the hash above; this independent review is frozen on completion.
