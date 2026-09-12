# Private-extension review

## Result

PASS. The final [extension note](private-extension.md), [checker](private-extension-check.py), and [primary result](private-extension-result.json) support the stated conditional exclusions and the quantitative private-\(bc\) theorem. Neither remaining pair is claimed to be completely excluded. The [review record](private-extension-review.json) retains the independent replay and artifact hashes.

The note and source were read in full. The cover reviewer audited the mathematics and implementation; its child `/root/missing_pair/cover_review/one_arc_audit` independently audited the final analytic statements, repair ties, boundary conditions, and diagnostics. The independent replay matched the entire primary payload except the newly measured CPU and RSS fields. The primary result and its timing were preserved.

## Analytic audit

The two \(100/101\)-to-\(001/101\) identities are exact for the same actual weighted tail. Their repair penalties agree under the core-weight exchange. The transfer for \(x\ge z\) inherits strictness from the full \(001/101\) theorem when all core weights are positive. Safe completions exclude the shared and private-\(ac\) optima, including ties. For \(v=0\), the private-\(ac\) cover is optimal; the ordering consequence for a private-\(bc\) optimum is used only when \(v>0\). Thus the remaining branch is uniquely private-\(ab\). Both completion thresholds, the negative swap bracket, its weaker mass inequality, and the core-reversal comparison have the stated signs and hypotheses.

For \(101/111\), the induced tournament on \(b\) and the actual tail includes all retained \(b\to U\to V\to b\) cycles. Its extension identity is correct. The proof uses the ordinary tournament theorem, with no free moment or flow parameters. After normalization by \(s=x+z>0\), the discriminant remainder is exact. Its two coefficients are positive on \(1/2\le p\le1\), yielding a ninefold numerator deficit at least \(13s^3/5\). Division by nine gives precisely the claimed improvement \(13s^3/45\). The argument allows zero core or tail weights within the proposition's stated domain. When \(s=0\), the remaining object is the reference tournament.

The shared-cover affine assertion also checks directly. Adding back the private-\(bc\) deletion and deleting \(abc\) gives

\[
F_{abc}=F(T_b)+3\left[y^2z+t(x+z)^2+2txy+2vyz\right].
\]

At fixed \(x+z\), every remaining term is affine in \(x\). A maximizing endpoint has a zero core weight, so matching applies. The swap identity and the private-\(ab\) and private-\(ac\) completion gains are correct. The private-\(ab\)/private-\(ac\) tie is explicitly excluded in the final note, which justifies the uniqueness of the two stated residual branches. For \(v=0\), the sole-type theorem applies; the shared-cover penalty is not zero in general.

The fixed-core-mass concave quadratic is an identity for the specified private cover. It does not assert that its stationary point is compatible with the optimum over all repair choices. Zero-core cases are separately covered by matching, and the numerator convention includes the zero-mass tournament extension without assigning a density to total mass zero.

The actual \(100/101\) diagnostic has numerator \(8784\), density \(1098/2197\), and satisfies the displayed necessary conditions. The moment-stability substitution has ninefold deficit \(-20393/22\), while the conditional-score estimate gives the valid density upper bound \(50217/96668<5/9\). This demonstrates a limitation of the moment-only substitution, not a counterexample or a failure of stronger combined bounds.

The discarded source identity omitted exactly \(6yA_{111,101}\). The retained five-label certificate has actual numerator \(108\), exceeding the erroneous bound \(931/9\). The corrected theorem retains that flow inside \(T_b\); it does not assume the flow vanishes or reverse it without justification.

## Correction resolved

The final audit requested three prose corrections, all applied before the final note hash was recorded:

* The \(101/111\) case \(v=0\) now invokes the sole-type theorem, replacing the incorrect claim that the shared cover had zero penalty.
* The private-\(ab\)/private-\(ac\) tie is explicitly excluded by the swap for \(y=z\le2u\), or the private-\(ac\) completion for \(y=z\ge2u\).
* The \(100/101\) private-\(bc\) ordering statement is qualified by \(v>0\); the optimal private-\(ac\) cover handles \(v=0\).

These corrections affect proof coverage and wording. No checker source, primary payload, or primary resource measurement changed, and no further replay was needed after the prose corrections.

## Exact replay and resource

One independent replay passed ten polynomial identities, 2,627 complete template objects, 304,955 four-label multisets, and 300 quantitative private-\(bc\) bounds. For each pair, the fixture set uses all tail-type assignments and orientations on zero through three tail labels, with the source's seven core profiles. This gives 525 instances of each original or transformed family. The retained diagnostic certificates also matched exactly. The finite fixtures verify implementation; the arbitrary-support results follow from the analytic proofs.

The replay used 0.257904 process CPU seconds and 23,232,512 peak RSS bytes. The primary measurement remains 0.258867 CPU seconds and 23,216,128 peak RSS bytes. The three earlier exact helpers used 0.001525 CPU seconds in total, with their individual resource values preserved in both records. The total of these measured runs is 0.518296 CPU seconds. CPU measurements exclude later JSON export and metadata work. There were no failed process runs, additional replays, searches, native solvers, or dependency installations in this batch.

The independent output is retained at `/private/tmp/private-extension-independent.json`. Reproduce the same check without overwriting the primary result:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache \
PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache \
uv run --no-project research/weighted-template-counterexample/work/private-extension-check.py \
    /private/tmp/private-extension-independent.json
```

## Provenance

The primary result's source and dependency hashes match the current files. Additional analytic dependencies are included below and in the review record, including the sole-type theorem required by the corrected boundary argument.

| File | SHA-256 |
| --- | --- |
| `private-extension.md` | `2c2fae128546ef9aa088fe6d408b7415fc64eb4ddf8376053ebe25c6c516c819` |
| `private-extension-check.py` | `87540eb7c906d88cf14fd476a9ae09e492daa30590c1573379db7015e3ed4d3f` |
| `private-extension-result.json` | `757b0bc4dbe996740afb78921cc701d8f1e1379bc64d8adfe69d63c8b8a08c93` |
| `adjacent-two-type-check.py` | `e677581e09756f47c3c57e1ae2e41c8edadc4896130eabb1d2a1004c3387d478` |
| `template.py` | `49c8a5263b4f00841aaa710c3155489fd2cefbecd481e4929114d8b52b1972db` |
| `private-tail-bound.md` | `0d3de33a33eb83a8a04cd8deb1fee7f87f21037de3abe4bbb71e6c6d70672dca` |
| `tournament-moment-frontier.md` | `b883f4fa9835461cd3136001d29f5d8e5f1f7d2cef930a1cabdf62ba103de023` |
| `adjacent-two-type.md` | `eed24ea99f1e925d4c130d884e767c5b40c64ab9597662a141e04729fc2747ba` |
| `private-repair-frontier.md` | `b2fd66c90e8aee94f6e4c88af4fb98814a8aa4f2edbe3ec65ee639af76b7a8b6` |
| `adjacent-one-type.md` | `75ef2c2dbfaa64c1654c62a2f7710dbcb9fad1600efce0c54b9c7bd97d3dcc73` |
| `matching-theorem.md` | `5b8eff8b0d7f1e25ceeda1e4236b217944e99481382ff4f5e5a89e0fc0835e74` |
| `missing-pair.md` | `7bdfeeb7b4281321e36d7622504d4c9f874826be6334b8df6bfda5bbe2f23726` |
| `structure.md` | `b9a28f346cbcc82e2f46470c27b5b8e00031d1df9652b7c0f484229689417a89` |
