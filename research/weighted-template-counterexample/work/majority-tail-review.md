# Majority-tail review

## Result

PASS. Independent review accepts the [actual obstruction note](majority-tail.md), its [primary checker](majority-tail-check.py), and the [primary record](majority-tail-result.json). The obstruction uses actual arbitrary finite tournaments inside \(U\), with nonnegative real weights of total \(2\). Its source density is at most \(130/243\), and it is not a counterexample. The full \(100/111\) family remains open.

The reviewer checked the complete note and source, the stored fixture metadata, the exact all-four completion table, and the final dependencies. The child reviewer `/root/missing_pair/cover_review/one_arc_audit` independently reviewed the analytic derivations and then the final note, including the precise eight-row transformation menu. Both reviews passed without a requested correction. The review writes only new artifacts and does not replace the original timing records.

## Analytic audit

Neither source type is \(101\), so eligible saturation is legal and dominates every admissible distinct-edge subset. The actual tail formula, the merge into one missing pair, and the fixed-core-total expression have the stated coefficients. Maximizing over a compact core simplex is valid at fixed tail and total mass. Boundary support reduces to the matching theorem, and the two stationary equations and ordering reduction are correct.

For the prescribed arbitrary-\(U\) family, \(q=12\) and \(t=4\) are independent of the internal tournament. The completed square proves that the core weights \((2,2,1)\) uniquely maximize the numerator at fixed core total \(5\). For \(z\le3\), equality requires \(s=3,z=1\); for \(z\ge3\), the constrained bound is strictly smaller. Thus every other core distribution, including every boundary, is worse for the same actual tail.

The internal moment inequalities follow from elementary symmetric products and the nonnegative tournament numerator. They prove \(F\le390\), with equality only when the positive \(U\) support is one atom. No independently selected or unrealizable moment tuple is used to construct the obstruction.

All four direct completions are actual one-missing-pair saturations. The listed payments depend only on the fixed group masses, and their exact score energies and part moments hold for every internal \(U\) tournament. Expanding those expressions gives the four variance and joint-bound polynomials. The elementary box \(0\le Q\le4\), \(0\le E\le8/3\) suffices to prove every displayed upper bound. Each completion has positive variance, and the independently established \(\beta_*<52/25\) applies with the part-moment term fixed. Hence the exact actual variance still gives a universal joint estimate below the payment in each of the four cases. Their actual deficits are larger; this is a limitation of that lower estimate, not a failure of the one-pair theorem.

The final transformation menu contains both comparisons with \(001/111\), including the same-weight gain \(-6\). It does not include the separate \(b,c\) weight swap. Direct edge counting verifies all eight gains, including the optimal repair cost for the two targets containing type \(101\). The \(Q\)-dependent gains are negative throughout the actual family because \(Q\le4\). All named target families are covered by the linked existing exclusions. This ledger addresses eight individual transformations from the source; it does not rule out other transformations, intermediate losses in a sequence, stronger bounds, or a full proof for \(100/111\).

The discarded marked-only scalar is indeed negative at its displayed rational point. That point is already on a completion boundary. The note correctly uses this evaluation only to reject positivity of that intermediate expression, without asserting simultaneous attainment of the marked estimate.

## Independent verification

The [standalone table verifier](majority-tail-review.py) imports no producer or shared polynomial module. It reconstructs the four variances from total score energy and the weighted mean, then constructs the joint coefficient-two formula. Its first and only execution passed eight polynomial identities, all four uniform bounds, and the four exact singleton values. The [separate table record](majority-tail-review.json) preserves every polynomial coefficient and rational bound. The proof of the arbitrary-support statement is analytic; these exact expansions verify its algebra.

The first and only primary-checker replay wrote [majority-tail-replay.json](majority-tail-replay.json), leaving the primary record unchanged:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project research/weighted-template-counterexample/work/majority-tail-check.py research/weighted-template-counterexample/work/majority-tail-replay.json
```

It reproduced all eight primary identities and the discarded scalar evaluation. The five prescribed actual sources, twenty completion references, and forty transformed targets passed all 13,858 four-label-multiset checks across 65 receiver objects. The full saved payloads, including every retained edge set, score, payment, and transformation gain, match the primary result. Comparison excluded only process CPU, checking-interval CPU, and peak RSS. All eight recorded primary dependencies were current.

The primary source checks the general \(c\to a\) polynomial identities and retains all four completions on each actual fixture. The independent table verifier supplies exact symbolic coverage for all four general completion formulas. The frozen primary source was not expanded or rerun merely to duplicate that additional coverage.

## Resource

| Run | Process CPU seconds | Checking CPU seconds | Peak RSS bytes |
| --- | ---: | ---: | ---: |
| Primary fixture checker | 0.039688 | 0.012491 | 23,871,488 |
| Independent all-four algebra | 0.021240 | 0.000375 | 22,069,248 |
| Independent fixture replay | 0.040976 | 0.013159 | 23,412,736 |

The two independent mathematical executions total 0.062216 process CPU seconds; all three recorded runs total 0.101904 seconds. Process measurements include startup through their snapshots and exclude final export and teardown. Checking intervals are recorded separately. Bookkeeping reads are outside these mathematical-run totals. The mathematical executions were sequential, with no failed mathematical invocation, template search, numerical optimization, native solver, package installation, or extra replay.

## Provenance

The [machine-readable audit](majority-tail-audit.json) records the complete final dependency hashes, fixture summary, resource data, and full-payload comparison. It adds the exact repair note, closed-target theorem notes, and optimal-coefficient review as analytic dependencies beyond those recorded by the primary checker.

| Artifact | SHA256 |
| --- | --- |
| `majority-tail.md` | `7e4a1b07fc8660f6497cf2b41d4d70717587a1b03d11383b9ada46c8dc4875cf` |
| `majority-tail-check.py` | `20ad5c0ca809ce282e334541c9cb246b3a246ffcaf2446b32ecd8771e3fc1d06` |
| `majority-tail-result.json` | `89eb5fa5fa54b61b8a424ff3e799733e61a77cbe59b5b7d57ea43eebd8ba6ace` |
| `majority-tail-replay.json` | `03707e043ea6694834ae571c88b3576e9c8185add59eb1db31effd245fbc4932` |
| `majority-tail-review.py` | `9e41495ee9f3759f85bf5ea8dbfccce4b7c28e1d71da33e9479b581dad3511af` |
| `majority-tail-review.json` | `4da0cbcfeae389e887a03078d830857b8548b81eb4cb6936bd713ba8017187d3` |

All reviewed primary files remained frozen during the final audit. No earlier artifact was edited by this reviewer.
