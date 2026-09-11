# Private-repair frontier review

## Result

PASS. The [note](private-repair-frontier.md), [checker](private-repair-frontier-check.py), and [primary result](private-repair-frontier-result.json) support the stated exact core reductions, orientation comparisons, and strict interior obstruction. The [review record](private-repair-frontier-review.json) retains the replay counts, resource measurements, and file hashes. Neither the review nor the finite fixtures prove an arbitrary-support bound for either remaining family.

The review read the unit's root entry in full. It checked the mathematics independently of the implementation and replayed the checker by importing its two verification functions, leaving the primary result unchanged. A second analytic reviewer independently checked the scalar frontiers and the four-cover obstruction.

## Analytic check

The exact private-cover polynomials agree with the saturated core terms after subtracting the private \(bc\) repair. The reduction to that cover uses the earlier safe completions for the other private covers and the established shared-cover exclusions. These statements apply to arbitrary admissible templates because a legal saturated repair dominates any subtemplate. Zero core weights lie in the already excluded matching family; no strict improvement is lost when requiring an interior core split.

For \(010/101\), completing the square gives the stated clipped optimizer. The reduced cubic has second derivative \(-s-t+3y/4<0\) throughout \(0\le y\le s\), so at most one interior stationary point can produce a violating maximum. The smaller quadratic root is the only possible root in that interval. The direct comparison with \(z=0\) correctly excludes \(2x+y\le2t\), including \(s\le t\). These are statements about an actual fixed tail; the moment and flow parameters are not treated as independent realizable data.

For \(001/101\), the coefficient of \(y^2\) is \(-(v+z)\). In the relevant region \(s>v>0\), the identity \(\ell(z)-2(v+z)(s-z)=B-2vs<0\) makes the upper clip inactive. The positive-part scalar formula and quartic derivative are exact. Both reviewers identified an omission in the original candidate enumeration: on an interval with \(\ell\le0\), the quadratic vertex \(z=A_0/(2u)\) can contribute to the exact scalar maximum. The final note includes that vertex explicitly and correctly observes that its reconstructed core has \(y=0\), so it cannot violate the density bound. No source or result change was required for this clarification.

The general reversal formula accounts separately for the repeated core edge, the four affected tail types, and the old and new optimal repair costs. Its private-cover specializations have the stated signs. In particular, the surviving \(010/101\) region is strictly dominated by an instance of \(001/110\); this does not exclude the target family. For \(001/101\), the region \(z\ge y+2u\) is excluded by comparison with the safely completable \(010/110\) family.

The six-label fixture is a unique global maximum over real nonnegative core weights with fixed core mass and fixed weighted tail, even after choosing the optimal repair again. The four displayed cover polynomials, their constrained vertices, and all boundary comparisons are correct. Its numerator is \(31893\); the exact best core-boundary numerator is \(191215/6\), a deficit of \(143/6\). The fixture has density \(31893/64000<5/9\). Reversing the core arc increases its numerator by \(60\), so the obstruction is specific to weight transfer with fixed pair directions.

## Exact replay

The replay reproduced all twenty polynomial identities, 224 general reversal identities, and 727 complete-template checks covering 68,264 four-label multisets. These include all 276 nonnegative integer core splits of total 22, with 66 boundary splits, and the four retained original/reversed fixtures. Every retained certificate and every recorded dependency hash matched the primary result exactly. The finite split enumeration checks the implementation; the real-weight global-maximum assertion rests on the analytic argument above.

The independent final replay used 0.065268 CPU seconds and 22.625 MiB peak RSS. This CPU interval covers `symbolic_checks()` and `actual_checks()` and excludes module import and review export. The earlier successful receiver helper used 0.004471 CPU seconds and 21,889,024 bytes of peak RSS; it verified both original and reversed fixtures directly. One preceding helper invocation failed during local-module import before checking a fixture, and its process CPU was not retained. Thus the measured successful review computation is 0.069739 CPU seconds, excluding that unmeasured startup and the later metadata work. No stochastic search, native solver, or dependency installation was used.

Reproduce the bounded verification without overwriting the primary result from the repository root:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache \
PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache \
uv run --no-project python - <<'PY'
import importlib.util
import json
from pathlib import Path

work = Path('research/weighted-template-counterexample/work')
spec = importlib.util.spec_from_file_location(
    'private_frontier_review', work / 'private-repair-frontier-check.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
identities = module.symbolic_checks()
counts, retained = module.actual_checks()
primary = json.loads((work / 'private-repair-frontier-result.json').read_text())
assert identities == primary['identities']
assert counts == primary['counts']
assert retained == primary['retained']
print(json.dumps({'status': 'PASS', 'identities': len(identities), 'counts': counts}))
PY
```

## Provenance

The audited note includes the corrected scalar candidate enumeration and final primary-resource paragraph. The following SHA-256 hashes freeze this review's dependencies.

| File | SHA-256 |
| --- | --- |
| `private-repair-frontier.md` | `b2fd66c90e8aee94f6e4c88af4fb98814a8aa4f2edbe3ec65ee639af76b7a8b6` |
| `private-repair-frontier-check.py` | `fbea8865aee7f77f8883ea2cb16414006b01be890c1e1127acdd286fd9a3a8f0` |
| `private-repair-frontier-result.json` | `4ba3a118eeb96d31c41135039949e800fd85cde6791420a16ff8cf5e962ef773` |
| `adjacent-two-type-check.py` | `e677581e09756f47c3c57e1ae2e41c8edadc4896130eabb1d2a1004c3387d478` |
| `adjacent-two-type.md` | `eed24ea99f1e925d4c130d884e767c5b40c64ab9597662a141e04729fc2747ba` |
| `template.py` | `49c8a5263b4f00841aaa710c3155489fd2cefbecd481e4929114d8b52b1972db` |
