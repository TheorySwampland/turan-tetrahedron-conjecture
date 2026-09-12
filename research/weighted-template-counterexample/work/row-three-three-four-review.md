# Three-three-four row review

## Verdict

**PASS.** This independent hand review accepts the exact-stratum result in [the proof note](row-three-three-four.md), frozen at SHA256 `17b71fe28bd5df3c3e56dd11d4d8fd09ab06cf2d36c7cd72e6a93d69bde5c38a`. Every actual legal old-pair link on the fixed RBRB seed has a copositive principal matrix \(C=5J-A\) on each three-row support with diagonal-count multiset \((3,3,4)\), for every position of the count-four row. Under saturation of its two incident cross blocks at six, the low-low cross count is at most five.

Lacia, acting as the independent aggregate reviewer, read the complete exploration [entry](../ENTRY.md), the full proof note, the preceding [geometry](row-count-geometry.md), [star](row-star-frontier.md), and [low-diagonal](row-low-diagonal.md) arguments, and the literal `present()` predicate in [the frozen source](row-link-model.py). A separate child reviewer independently checked the aggregate boundary, loop reduction, full type-E argument, and conclusion, also returning PASS. No mathematical program, model import, enumeration program, native solver, or proof checker was executed. Only this new review artifact is written.

## Aggregate check

The joint pair bounds exclude cross counts at least seven because every endpoint diagonal sum is six or seven. Thus the three mixed coefficients \(p,q,t\) are integers at least minus one. Direct expansion verifies

\[
F_{0,-1,-1}=(z-x-y)^2+(x-y)^2,
\qquad
F_{-1,0,-1}=(z-y)^2+(x-y)^2+x^2.
\]

Entrywise monotonicity on nonnegative masses and the symmetric case \(t\ge0\) cover every coefficient triple except \(p=q=t=-1\). At that remaining triple, the displayed witnesses give \(F(1,1,1)=-1\) and \(F(1,1,2)=-2\). The exact noncopositive aggregate profile is therefore the all-six cross triangle, without any assumption that an actual legal link realizes it.

The null-boundary claim is also correct. The second displayed baseline is positive definite, as is its symmetric counterpart. The first has null ray \((1,1,2)\); this ray has all coordinates positive, so increasing any mixed coefficient makes its contribution strictly positive there. Consequently the sole copositive profile admitting a nonzero nonnegative null vector has \(p=0,q=t=-1\), with that null ray.

## Internal type and type-P check

The L/Q and P/E internal types exhaust diagonal counts three and four. In the normalized pair-zero rules, upper loop zeros have column-minus-row offset \(-1\), whereas lower loop zeros have offset \(+1\) or \(0\). Distinct loops force distinct cells, including across endpoints. An L row and the other count-three row therefore force at least four low-low zeros, independently of the count-four row.

The retained saturated Q/P phase table agrees with the prior proof: after P is normalized red, red Q has zero set \(Z=\{02,01,21\}\), while blue Q has \(N=\{02,11,21\}\) and must be below P. The nonmonochromatic restriction excludes a lowest P; a middle P has a red upper leaf and a blue lower leaf. The three displayed table rows consequently exhaust the allowed positions and colors.

All twelve displayed type-P triples were checked individually against `present()`. Their P-incident cells lie in \(\{00,10,12,20,22\}\), which avoids \(N\cup Z\). They force exactly the four distinct low-low corner zeros \(00,02,20,22\). The same-column triples have differently colored highest two rows. Every other non-all-column triple has a red highest repeated-column vertex and a predecessor singleton, with both occupied-column highest vertices red. No final deletion applies.

## Type-E check

The three Q/E phases and their orientations agree with the prior pair classification. With E normalized red, red Q has phase N in either order, blue Q above E has phase H, and blue Q below E has inverse-color phase N with loop one. The latter loop is retained explicitly.

The reusable N/N and N/H all-column triples use selected incident pairs and force the stated zeros. The nine nonmonochromatic ordered cases are covered as follows; cell orientation is the one specified in the proof.

| Case group | Number of ordered cases | Forced low-low zeros |
| --- | --- | --- |
| Normal mixed phase | 3 | \(02,10,21\), plus \(00\) or \(22\) from the lower loop |
| Two upper blue leaves | 1 | \(20,11,10,02,01\) |
| Blue first below E | 2 | \(12,21,00,22\) |
| Red then blue below E | 1 | \(12,21,02,20\) |
| Red upper leaf and blue lower leaf | 1 | \(12,21,02,20\) |
| Blue leaves on opposite sides | 1 | \(20,01,12,21\) |

Every displayed triple and selected incident pair in these groups was checked against the literal predicate. The repeated-column triples use the permitted red predecessor or blue successor. Where the blue-left/red-right color condition occurs, the lowest two columns differ, preventing the final deletion. The loop-forced same-column triples in the mixed phase have different highest colors. In the opposite-side blue case, \(A_2B_1B_1\) has the selected inverse-color loop at \(B_1\), a blue repeated-column highest vertex, and a blue successor singleton; its forced zero \(21\) is distinct from the three all-column zeros.

## Scope check

The L reduction and both count-four types exclude the sole negative aggregate profile on every actual RBRB row triple. The cross counts are integral, each at most six, and cannot all equal six; hence their sum is at most seventeen and the uniform score is at most \(10+2\cdot17=44\). Copositivity for arbitrary nonnegative masses follows from the aggregate classification.

The proof correctly restricts this conclusion to the exact legal \((3,3,4)\) stratum. It supplies neither an equality-link realization nor an actual improvement, does not exclude the four-row pattern \((3,4,4,4)\), and establishes no new global encoded cutoff. No unresolved issue was found within the reviewed scope.
