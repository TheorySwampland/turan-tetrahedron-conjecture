# Majority-extension review

## Result

PASS. Independent review accepts the [block replacement note](majority-extension.md), its [primary checker](majority-extension-check.py), and the [primary record](majority-extension-result.json). The proved statements are the two-atom replacement for outgoing outside mass at least one third of the block mass, and the two stated regions of the \(100/111\) family with every cross arc \(U\to V\). The full family, mixed cross orientations, and the two remaining uniform-cross regions remain open.

The reviewer read the complete final note and source. The child reviewer `/root/missing_pair/cover_review/one_arc_audit` independently checked the analytic derivations and final note. Both reviews requested the same necessary clarification: every block/outside pair must carry an arc, uniformly in direction for each outside label. Uniformly missing pairs would invalidate the claimed block objective. The final note now states this premise explicitly in both the result and exact-dependence paragraphs. Every present application already satisfies it; no formula, source, fixture, or execution record changed.

## Analytic audit

With the clarified outside-incidence premise, the internal dependence is exactly \(\Phi_T(\lambda)=F_T+3\lambda Q_T\). Triples with two block labels and one outside label have a source and are ineligible; other outside contributions depend only on the preserved block mass. The majority-family saturation is legal, requires no repair, and dominates every admissible distinct-edge subset.

For normalized \(\lambda\ge1/3\), the stability majorant on \(q\le3/5\) is increasing and is strictly beaten by the actual \(5/6\to1/6\) witness, with gap at least \(1/360\). For \(q\ge3/5\), the cited exact moment frontier supplies the actual two-atom replacement at the same second moment, with strict improvement for at least three positive labels. The derivative calculation gives the stated maximizing atom weights, including the singleton threshold and zero-mass convention. No low-outgoing-mass replacement theorem is claimed.

The two block replacements preserve each other's outside mass and reduce the rectangle to at most seven positive labels. The cited finite classification applies to arbitrary real weights, including algebraic replacement weights. Empty groups and vanished core labels have the stated sole-type and matching reductions. The dominant-cone argument starts from valid actual moment estimates; its completed square, negative discriminant, and nine positive coefficients prove the stated strict margin for \(s>0\), including \(x=0\). The two displayed uncovered regions are exactly the positive-mass complement of the accepted rectangle and cone.

The merged-reference calculations distinguish the successful atomic example from the prescribed cycle example whose joint estimate is insufficient. Both actual templates lie in the proved rectangle and are below \(5/9\). Replacing the cycle block by an atom is a valid improvement. The separate core/block cubic has its maximum at \(x=7/3\) and does not justify an endpoint reduction. These diagnostics have the limited scope stated in the note.

## Independent verification

The [standalone verifier](majority-extension-review.py) imports no producer or shared polynomial module. It independently reconstructs all eleven identities and all nine positive cone coefficients with exact rational polynomial arithmetic. It recovers the orientations from repeated-edge multiplicities, checks the prescribed weights and incidence profiles, reconstructs eligible saturation and the multinomial numerator, and then calls the frozen `template.inspect` receiver. Its [first and only record](majority-extension-review.json) passes all fifteen retained objects and 4,793 four-label multisets: four replacement pairs, three cone examples, and two source/merged pairs. It also checks the exact replacement gains, the high-moment preservation, the rational optimizer equation, the cone margins, and the two different joint-bound outcomes.

One primary-checker replay wrote [majority-extension-replay.json](majority-extension-replay.json) without replacing the primary result. Its complete payload matches the primary record after excluding only process CPU, checking-interval CPU, and peak RSS. Every edge set, weight, score, identity, coefficient, and diagnostic value agrees. All eight dependencies recorded by the primary execution were current. The analytic proof and cited finite theorem establish the arbitrary-support results; these fixed checks verify the implementation and displayed algebra.

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project research/weighted-template-counterexample/work/majority-extension-review.py
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project research/weighted-template-counterexample/work/majority-extension-check.py research/weighted-template-counterexample/work/majority-extension-replay.json
```

## Resource

| Run | Process CPU seconds | Checking CPU seconds | Peak RSS bytes |
| --- | ---: | ---: | ---: |
| Primary fixture checker | 0.033850 | 0.005780 | 24,100,864 |
| Independent arithmetic and receiver | 0.042372 | 0.007292 | 24,068,096 |
| Independent primary replay | 0.032091 | 0.005473 | 23,625,728 |

The independent executions total 0.074463 process CPU seconds; all three runs total 0.108313 seconds, with peak RSS 24,100,864 bytes. These are process snapshots through the recorded point, excluding final export and teardown; checking intervals are separate. Bookkeeping reads and hash generation are outside these mathematical-run totals. All mathematical executions were sequential and passed on their first invocation. There was no failed mathematical execution, stochastic search, numerical optimization, native solver, package installation, or extra replay. The two source corrections recorded in the primary note occurred before its first execution.

## Provenance

The [machine-readable audit](majority-extension-audit.json) pins the final artifacts and the eight primary dependencies. It additionally records the cited sole-type, matching, and seven-label review notes needed for analytic boundary and finite-classification scope.

| Artifact | SHA256 |
| --- | --- |
| `majority-extension.md` | `f079121060de5b19504af8990c26f50ad1e48de54d4eadf658d343086d31e274` |
| `majority-extension-check.py` | `0076ea1651a949ac6e7f93988474096a004ece5d536f091a9a379b4e3a43a8a9` |
| `majority-extension-result.json` | `46cc5dbe723b5de3483d7f0d2b80b9d2b519d15b8872cfa704e9574f74cff141` |
| `majority-extension-replay.json` | `577f219fc0a31b60a72756d3db5a6c636d3eccc2a3f96dc9a90c6bb1a7f99e9d` |
| `majority-extension-review.py` | `c2e15e5299784acc483bc695c4215fdabe15822a5e6916d44105adb98e597b60` |
| `majority-extension-review.json` | `64fcfe6507f81ee91837e24b5b73da8b6f0c6008eff89b034f11d2bb5a7c8d37` |

The corrected final note is frozen at the recorded hash. Primary source and result remained unchanged throughout this review. The reviewer created only new review and replay artifacts, leaving concurrent work untouched.
