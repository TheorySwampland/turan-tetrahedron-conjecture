# One-two-three-four row review

## Verdict

**PASS.** This independent full hand review accepts [the proof note](row-one-two-three-four.md), frozen at SHA256 `3263958986d03364c413a8e4d412dbe8966cab25d92666fcc8df031bc16854f3`. Its result concerns every actual legal old-pair link on the fixed RBRB seed, on every three-row support with exact diagonal-count multiset \((1,3,4)\) or \((2,3,4)\), including every placement of the three counts. The corresponding principal matrix \(C=5J-A\) is copositive.

Lacia reviewed the complete exploration [entry](../ENTRY.md), the full proof, its preceding [pair geometry](row-count-geometry.md), [star](row-star-frontier.md), [low-diagonal](row-low-diagonal.md), and [three-three-four](row-three-three-four.md) arguments, and the literal `present()` predicate in [the frozen row-link source](row-link-model.py). The algebra was independently checked before the new geometry was written. During this full review, separate agents checked the aggregate and L reduction, and the complete P catalogue and exceptional witnesses; both returned PASS. The E catalogue and every E witness family were independently checked directly. The final wording correction from “mass vectors” to “aggregate profiles” was inspected and introduces no mathematical change.

This review used hand reasoning and source reading only. No mathematical program, enumeration program, model import, native solver, or proof checker was executed. Only this new review artifact is written.

## Aggregate check

The pair bounds give all cross counts at most six for \((2,3,4)\). For \((1,3,4)\), only the low-to-count-three block can reach seven; a count of eight would require endpoint diagonal sum at most one, contradicting its sum four.

All three identities in equation (2) expand to the correct lower bounds for \(F_3\). Adding \(x^2\) gives the corresponding bounds for \(F_4\). Integrality then leaves only the all-six cross profile in the range \(p,q,t\ge-1\). In the remaining branch \(p=-2\), the triangle bound gives \(q+t\ge-1\), so \(q\ge0\) or \(t\ge0\). The two further baselines expand exactly as

\[
4x^2+2y^2+z^2-4xy-2yz=(2x-y)^2+(y-z)^2,
\]

\[
4x^2+2y^2+z^2-4xy-2xz=2(y-x)^2+(z-x)^2+x^2.
\]

These establish copositivity throughout the cross-count-seven branch. The converse witnesses are exact: the all-six profile gives gap \(-1\) at \((1,2,3)\) for \((1,3,4)\), with score \(181>180\), and at \((1,1,2)\) for \((2,3,4)\), with score \(81>80\). Thus the claimed aggregate classification is an if-and-only-if statement under the retained cuts, without a realizability assumption.

## Type-P check

The internal-type reductions are exhaustive. P has two loops, so a count-three L neighbor would force five distinct cross zeros, and a low two-loop neighbor would force four. At cross count six, the remaining neighbors are Q and S or D.

The complete S/D table follows from the three available zeros. With P above the low row, its two loop zeros \(02,21\) leave exactly the alternatives N and Z. With a red low row above P, the low-to-P zeros \(20,12\) leave exactly their transposes. Applying the ordinary-pair conditions permits \(e_0,e_1\) for N and only \(e_1\) for Z; the singleton-loop entries also agree. With a blue low row above P, the two forced diagonal zeros \(00,22\) leave a third zero \(20\) or \(21\) in low-to-P orientation. The first permits only S with loop two, and the second only D with pair \(e_2\). Their transposes are precisely the exceptional masks T and \(T'\) in the proof.

For the normal N/Z phases, every incident cell in the retained four-corner table remains selected. That table depends on the masks and color/order restrictions, so reducing a leaf's internal count does not invalidate its use. The exceptional phases were checked separately:

| Exceptional case | All-column zeros, oriented Q to low | Additional necessary zero |
| --- | --- | --- |
| Blue S above P | \(01,02,20\) | \(10\), \(11\), or \(12\), according to the three listed Q/S orders and colors |
| Blue D above P, red Q above D | \(01,20\), then loop zero \(10\) | \(12\) or \(22\), from Q's upper red pair |
| Blue D above P, red Q below D | \(01,20\), then loop zero \(11\) | \(10\) or \(12\), from D's upper blue pair |
| Blue D above P, blue Q below P | \(01,12,20\) | \(00\) or \(10\), from Q's lower blue pair |

Every displayed all-column triple has both P-incident pairs selected. The singleton-loop triples obey the red predecessor or blue successor rule, or the different-highest-color same-column rule. The potential final deletion in \(Q_1Q_1S_0\), or the corresponding \(Q_1Q_1D_0\) loop pattern, fails because the bottom two columns differ. The pair-rule alternatives in the last column are outside the previously forced zeros. The Q/P order restriction makes these exceptional cases exhaustive. The independent P reviewer also checked every catalogue entry and witness against the literal predicate.

## Type-L check

With L and a low S or two-loop row, four distinct loop-forced zeros already exclude a saturated low block. For the remaining D/L/E case, normalizing L red forces exactly \(C=\{02,10,21\}\) in L-to-neighbor orientation whenever L is above the neighbor or a red neighbor is above L.

A blue ordinary-pair neighbor above L would instead have exactly the three diagonal zeros, which fail one of its required ordinary-pair zero conditions. This excludes a lowest L and leaves exactly the two position patterns stated in the proof. The selected C-incident pairs in the displayed triples force all three leaf diagonal zeros. The same-column witnesses have differently colored highest two rows; the shifted witnesses have a red repeated-column highest vertex and predecessor singleton, with red highest vertices in both occupied columns.

Those three diagonal zeros fail one required zero condition for any selected ordinary pair in the upper leaf. For red \(e_i\), the missing condition is in column \(i-1\) and rows \(i,i+1\); reflection gives the blue case. Hence the necessary fourth zero is distinct. The separate aggregate/L reviewer independently confirmed this reduction.

## Type-E catalogue check

The four masks A/B/K/T follow directly from the compulsory zero \(12\), the choice \(01\) or \(11\), and the choice \(10\) or \(20\). Transposing the lower-E conditions gives the same E-oriented catalogue for a red upper neighbor. Reflection \(c\mapsto2-c\), with color exchange, maps A, B, K, T respectively to \(\overline A,\overline B,K,V\), giving every blue-upper mask.

The internal-choice columns were checked independently:

* A red neighbor's loop at \(j\) forces E-oriented cell \((j-1,j)\). The three candidate cells \(20,01,12\) give exactly the loop sets recorded for A/B/K/T.
* A blue lower neighbor's loop forces \(jj\). Only \(11\) occurs, and only in K or T.
* A blue upper neighbor's loop forces \((j+1,j)\). The cells \(10,21,02\) give exactly the listed loop sets for \(\overline A,\overline B,K,V\).
* The ordinary-pair requirements permit only \(e_0\) with T in the first two catalogue rows, and only \(e_1\) with V in the reflected row.

Thus the Q phases and the restriction of a positive-count blue lower low row to K/T are justified; no missing-loop assumption is used.

## Type-E witness check

Every displayed tuple was checked for selected incident pairs for all masks permitted in its case, with orientation kept fixed. The complete witness coverage is:

| E position and case | Leaf-block orientation | Four forced zeros |
| --- | --- | --- |
| Highest | Q to low | \(12,21,20,02\) |
| Middle, upper leaf blue | Upper to lower | \(00,22,01,12\) |
| Middle, upper red leaf Q | Upper to lower | \(02,20,12,21\) |
| Middle, lower blue leaf Q | Upper to lower | \(02,20,21,11\) |
| Lowest, Q red and low blue | Q to low | \(00,22,10,21\) |
| Lowest, Q blue and low red | Q to low | \(22,00,12,01\) |
| Lowest, both leaves blue | Q to low | \(01,10,20,02\) |

The all-column witnesses are old in either leaf order. Every same-column witness has differently colored highest two rows. In the highest-E and mixed middle cases, the remaining witnesses have a red highest repeated-column vertex and predecessor singleton; wherever the exceptional blue-left/red-right color orientation occurs, the bottom two columns differ. In the both-blue lowest-E case, the repeated-column highest vertex and the highest singleton are both blue, and the singleton is the permitted successor. The repeated-label witness \(U_1Q_1Q_1\) uses the retained blue Q loop one and different highest colors.

These checks establish four distinct leaf zeros in every allowed E position, color pattern, mask, and placement of Q. The nonmonochromatic RBRB restriction excludes two red leaves when E is normalized red.

## Scope check

The P, L, and E arguments exclude every actual all-cross-six triangle in the two target strata. Combining that exclusion with the exact aggregate classification proves the stated copositivity, including the separate cross-count-seven branch for \((1,3,4)\).

The final conclusion correctly concerns negative aggregate profiles and does not claim that a mass vector itself is unrealizable. It neither supplies a strict improvement nor infers copositivity of an arbitrary four-row matrix from its three-row restrictions. No change to the frozen campaign or resolution of the ordinary Turán density conjecture is claimed. No unresolved issue remains within the reviewed scope.
