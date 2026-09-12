# Private closure review

## Result

PASS. Independent analytic and implementation review accepts the [complete \(100/101\) theorem](private-closure.md), its [exact checker](private-closure-check.py), and the [primary result](private-closure-result.json). The theorem excludes the entire family at arbitrary finite support and nonnegative real weights, with strict inequality when all three core weights are positive. It supplies the sixteenth of the twenty-eight complete two-type exclusions; twelve remain unexcluded. It does not resolve the counterexample objective.

The reviewer read the unit entry and the complete final theorem note and checker. The child reviewer `/root/missing_pair/cover_review/one_arc_audit` independently read the final analytic note and returned PASS. Its review covered repair ties, zero masses, the actual completion, and strictness in both discriminant branches. No source correction was needed. The final note explicitly explains why an optimal private-\(bc\) cover transfers to the previously excluded family.

## Analytic check

The exact repair maximum dominates every legal choice of distinct edges. Shared and private-\(ac\) optima admit the stated strict one-pair completions, including ties. At \(v=0\), private-\(ac\) is optimal. For \(v>0\), an optimal private-\(bc\) cover has \(z\le x\) and therefore admits the old transfer to \(001/101\). After these cases, private-\(ab\) is uniquely optimal. The strict completion for \(z>2v\) and the new closed-domain bound together cover the boundary \(z=2v\). Removing a zero core weight leaves a matching of missing pairs. The zero-total statement is homogeneous and does not assign a density to total weight zero.

Adding \(a\to b\) and deleting the remaining \(ab\)-faces gives exactly the saturated template with sole missing pair \(ac\), retaining the actual tail. The payment \(3xy(2u-x)\) and its core scores \((y+u+v,z,v)\) are correct. The one-pair variance theorem applies to that template. Minimizing the contribution of those three scores over a common mean gives the displayed \(Q/(x+y+z)\); deleting the remaining variance and the nonnegative part-moment term has the correct direction. Thus strict positivity of the scalar polynomial pays for the entire completion loss.

The quadratic coefficients, normalization, and discriminant factorization are exact. In the negative-linear branch, the comparison with \((k-1)(3-2q)\) follows from \((2-k)(1+q)\ge0\), and the resulting lower bound \(319(k-1)^2/16\) is positive. The other branch is strictly positive because its quadratic term in \(p\) is positive. At \(k=1\), the negative-linear branch cannot occur. The proof includes \(k=2\), \(p=q=1\), and \(u=0\); zero \(x\) or \(y\) was already handled before division. Positivity holds for every real value of the quadratic variable, so in particular for every nonnegative actual type mass. The proof is independent of finite sampling.

## Exact replay

A single independent replay wrote `/private/tmp/private-closure-independent.json`, preserving the primary result:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project research/weighted-template-counterexample/work/private-closure-check.py /private/tmp/private-closure-independent.json
```

The replay passed all five polynomial identities and all 818 original cases: 237 zero-core cases, 325 strict completions, 97 transfers to the old theorem, and 159 applications of the new variance argument. It checked 1,399 receiver templates and 164,979 four-label multisets, together with four scalar boundary fixtures. The two retained certificates, all detailed counters, and all dependency hashes match the primary result. Comparison excluded only the three measured resource fields. The source independently constructs the one-pair saturation, verifies its exact edge set and core scores, and checks the full pair-variance inequality before using its weaker core-only consequence.

The primary run records 0.162893 seconds of total Python process CPU before export and 0.139439 seconds within the checking interval, with peak RSS 23,134,208 bytes. The independent replay records 0.163989 seconds of process CPU and 0.140465 seconds within the checking interval, with peak RSS 23,117,824 bytes. The two process totals sum to 0.326882 seconds. The earlier scalar helper reports 0.000979 seconds and peak RSS 21,610,496 bytes; its preserved record does not specify timer boundaries, so that interval is not relabeled as startup-inclusive process CPU. Adding that reported interval gives 0.327861 seconds across the three recorded mathematical runs, with that measurement-scope qualification. No failed numerical process, stochastic search, or native solver was used in this batch. Bookkeeping reads are separate from these mathematical-run measurements.

## Provenance

The [machine-readable review](private-closure-review.json) records the replay resources, complete counters, and frozen dependencies. All hashes below were checked against the final files.

| Artifact | SHA256 |
| --- | --- |
| `private-closure.md` | `8e563e9332d5fdf4cc2a93889356a1474ded9ad38e560e377482954598757b51` |
| `private-closure-check.py` | `fb4c5b408422e3149d232505def8d73773bfa3e684b3f1c2e77c19ca7e982b96` |
| `private-closure-result.json` | `6f2139c1230b31b5c5b725039b35974fd88fdef3678b9cfaba45d8971ed3d5eb` |
| `adjacent-two-type-check.py` | `e677581e09756f47c3c57e1ae2e41c8edadc4896130eabb1d2a1004c3387d478` |
| `template.py` | `49c8a5263b4f00841aaa710c3155489fd2cefbecd481e4929114d8b52b1972db` |
| `private-extension.md` | `2c2fae128546ef9aa088fe6d408b7415fc64eb4ddf8376053ebe25c6c516c819` |
| `private-tail-bound.md` | `0d3de33a33eb83a8a04cd8deb1fee7f87f21037de3abe4bbb71e6c6d70672dca` |
| `pair-variance-extension.md` | `4d1ed4c7bc85998a4e9f2b421c913e61900c7560c6b88a1d0294133018f65ced` |
| `pair-variance-extension-review.md` | `25485cb544d56826d1d3d9ca92bdccd5a0db1bcd13bef3160092256900ab0a04` |
| `matching-theorem.md` | `5b8eff8b0d7f1e25ceeda1e4236b217944e99481382ff4f5e5a89e0fc0835e74` |
| `missing-pair.md` | `7bdfeeb7b4281321e36d7622504d4c9f874826be6334b8df6bfda5bbe2f23726` |

The independent replay JSON has SHA256 `f52c3120de5d75191dfe73c951944441626c4b7b3ba6251f08789cb0012ac120`. No earlier artifact was edited by this review.
