# Symmetric private-cover review

## Result

PASS. Independent review accepts the [full \(101/111\) theorem](symmetric-private.md), the exact stationary-domain certificate, and the [fixture checker](symmetric-private-check.py). Every admissible template in the stated family has density at most \(5/9\), with strict inequality when the three core weights are positive. The support and real nonnegative weights are unrestricted within the finite-template model. This excludes one complete two-type family and does not resolve the general adjacent-pair or counterexample objective.

The reviewer read the unit entry, the complete final note, both coefficient producers, the standalone independent coefficient reconstruction, the fixture checker, and their records. The child reviewer `/root/missing_pair/cover_review/one_arc_audit` independently reviewed the analytic components and then the complete assembled theorem. Both reviews passed. Both noticed the same convention omission: density must be defined only for positive total mass. The final note now explicitly states that convention and the homogeneous zero-total comparison. No mathematical source or result changed in response to the review.

## Analytic audit

The four fixed-cover numerators retain all tail cross-flow in the actual tournament induced by \(b\) and the tail. The exact repair maximum dominates every admissible edge subset, so proving the appropriate cover inequalities suffices. For \(v>0\), private-cover optimality gives the corresponding largest-core-weight ordering, including ties. For \(v=0\), the three private covers coincide and may be selected by the largest core weight. Zero core weights reduce to the matching theorem.

The shared-cover expression has the claimed affine slope. A nonzero slope gives a strict increase to a zero-core endpoint. At zero slope, the ordinary-tournament equality classification forces the only positive tail label at the \(x=0\) endpoint to have type \(101\), contradicting the positive \(111\) mass \(u=y/2\). This proves the shared branch strictly, including the otherwise inconclusive affine case. The earlier private-\(bc\) theorem supplies its stated quantitative margin.

The private-\(ab\) completion is the exact one-missing-pair saturation, with core scores \((y+t,z+u,t)\). Its payment and the endpoint score gap \(y\) give the small-\(u\) bound with the established variance coefficient two. Both large-\(u\) polynomial coefficients and the positive \(A+B\) identity are correct. The inequalities cover ordering ties and \(u=y/3\).

For private-\(ac\), the large-\(u\) argument keeps the correct sign when replacing \(q\), and both square completions are exact. The final concave polynomial has the stated endpoint values and proves the claimed strict margin. In the small-\(u\) branch, the two completions are exact one-pair saturations. Their score gaps give strictness even when the completion gain vanishes. The remaining fixed-sum quadratic is strictly concave, with the displayed stationary equation. Its interval boundaries are covered, and an interior point is strictly below a boundary maximum when no interior maximum exists.

The stationary normalization has no hidden feasibility assumption. It covers every remaining actual stationary point by the stated closed domain. The cube map covers that entire domain, including its boundary, and its denominator is positive. The domain implies \(0<u\le1/2\), so the marked correction is exactly \(5(1-u)^3\). Positivity of the cleared polynomial therefore proves strictness on the whole real stationary domain. An absent type, the ordering boundaries, and zero core weights are all accounted for in the assembly.

## Independent certificate

The [standalone reconstruction](symmetric-private-review.py) imports no producer or shared polynomial implementation. It constructs the marked deficit directly from the actual extension formula and matches the 25 saved monomials. It clears the denominator under the cube map, substitutes \(h=H/2\) and \(h=(1+H)/2\) separately, and performs an independent exact power-to-Bernstein conversion. This differs from the producer's midpoint subdivision procedure.

The [frozen coefficient review record](symmetric-private-review.json) verifies all 192 coefficients: 96 on each closed half-cube, with minima \(5/8\) and \(59/40\). The two half-cubes cover the whole domain. It also checks the two large-\(u\) square identities, for three independent identities in total. All coefficients are strictly positive, so this is a complete positivity certificate rather than a grid test. Its first and only execution used 0.042513 seconds of total process CPU, 0.021970 seconds within the checking interval, and peak RSS 22,249,472 bytes. This record was not overwritten during the final fixture audit.

## Fixture replay

The first and only independent fixture replay wrote the [separate replay record](symmetric-private-replay.json), preserving the primary result:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project research/weighted-template-counterexample/work/symmetric-private-check.py research/weighted-template-counterexample/work/symmetric-private-replay.json
```

It passed all 12 polynomial identities and reproduced every primary counter: 3,707 receiver objects and 421,777 four-label multisets; all four covers on 872 actual tail fixtures; 219 one-pair references; 101 stationary margin checks; and 54 prescribed actual rational stationary fixtures. The implementation independently checks the induced marked-tournament energy, fixed-cover identities, one-pair saturation and scores, completion payments, and branch margins. The retained actual certificate and every dependency hash also match. Payload comparison excluded only total process CPU, checking-interval CPU, and peak RSS. The finite fixtures verify implementation; the universal claim follows from the analytic proof and complete coefficient certificate.

The primary fixture run retains its original 0.346483 seconds of total process CPU, 0.322129 seconds within checking, and peak RSS 23,707,648 bytes. The replay used 0.344704 seconds of total process CPU, 0.320852 seconds within checking, and peak RSS 23,609,344 bytes. The two producer helpers retain their original 0.022455 and 0.030602 process CPU seconds. Thus the three primary runs total 0.399540 seconds, the two independent mathematical runs total 0.387217 seconds, and all five runs total 0.786757 seconds. These measurements exclude separate bookkeeping reads. The mathematical executions were sequential; there was no failed mathematical process, template search, numerical optimization, or native solver run.

## Provenance

The [machine-readable artifact audit](symmetric-private-audit.json) records every final dependency hash, all counters, the retained certificate, resources, and the payload comparison. All fourteen dependencies recorded by the primary checker were current at review; the exact adjacent-pair repair note is additionally recorded as an analytic dependency.

| Artifact | SHA256 |
| --- | --- |
| `symmetric-private.md` | `d7565990b4fb205c2b1e9818625ac56082392f6b162ad76635980ecef89f26ed` |
| `symmetric-private-check.py` | `bcb1cbf2426b751a19ef66f91e2fd6fdbce63a8ae6f80643d8c4dd76f779f911` |
| `symmetric-private-result.json` | `c6f3e8530857470f7dc20de89f8d1d57541b9b84b14bbc1ab5ec2d5b9c762c08` |
| `symmetric-private-replay.json` | `4e18745aea583d234c426d56e85c16f89c34bdce8b6f72801166954e338c4e20` |
| `symmetric-private-review.py` | `fe0c1589dd3a3480db03d83d363c6960422cdbd50c9226190c672f1f6522fb5e` |
| `symmetric-private-review.json` | `c268d27b764a4bc2cda0c83447e6f225b5974f56d2783c8aba12a77c39901fd8` |

Only the new review artifacts were written by this reviewer. The primary timing records and all earlier artifacts remain unchanged.
