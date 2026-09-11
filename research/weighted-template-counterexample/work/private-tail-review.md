# Private-tail theorem review

## Result

PASS. The [private-tail theorem](private-tail-bound.md) excludes the entire \(001/101\) adjacent-missing-pair family at arbitrary finite support and arbitrary nonnegative real weights. Every admissible template with all three core weights positive has density strictly below \(5/9\). Zero-core cases follow from the matching theorem; the all-zero case is stated only as the homogeneous numerator inequality.

The complete note, [source](private-tail-check.py), and [primary result](private-tail-result.json) were audited. An independent replay reproduced all saved identities, counts, retained certificates, and dependency hashes without modifying the primary result. The [review record](private-tail-review.json) preserves the replay and provenance. A second analytic reviewer checked the final proof and its boundary conventions independently. No proof issue remains.

## Proof audit

Optimal repaired saturation dominates every admissible distinct-edge set with the specified repeated-edge directions. Thus proving the bound for that optimum covers arbitrary legal subtemplates. If a core weight is zero, deletion leaves at most one missing pair. For positive core weights, the \(v=0\) addition and all three non-private optimal-cover additions have the stated strictly positive gains. These arguments include repair ties. The remaining unique private-\(bc\) cover forces \(x>\max(y,z)\) and \(x>v>0\). When \(y>2z\), adding \(b\to a\) while deleting \(abc\) has gain \(3xy(y-2z)>0\). Equality \(y=2z\) is correctly retained for the strict polynomial argument. No condition \(x<2v\), compression theorem, swap comparison, or reversal is required.

The tournament on \(a\) and the actual tail is complete. Its outgoing score at \(a\) is \(v\), its total mass is \(r=x+u+v\), and its second moment is \(x^2+q\). Direct enumeration of the terms involving \(b,c\) gives the stated extension \(F_{bc}=r^3-S_T+3K\). In particular, the private repair removes the type-\(101\) contribution to the \(bc\)-tail faces. The second moment and score energy in the formula belong to this same actual tournament.

Normalization by \(v\) occurs only after establishing \(v>0\). The exact completed-square identity uses the homogeneous \(5/4\) stability theorem with the correct coefficient \(45/(4r)\) in the ninefold numerator deficit. The point \(q_*\) is only the center of a square; no realization or feasibility of that point is needed. This avoids promoting freely optimized moment data to an actual tail.

For \(C\le0\), the bounds \(\eta,\zeta\le k\) justify assigning the mixed term to the coefficient of \(\eta\). Its coefficient is the displayed positive sum of squares. The affine expression \(B+D\zeta\) is bounded by its two positive endpoint values for either sign of \(D\). Thus the argument covers the whole nonpositive-sign region, without an additional mass-ratio restriction.

For \(C>0\), the implication \(k+t<9/4\) gives \(D>27(k-1)\ge0\). The necessary condition \(\eta\le2\zeta\) then justifies all three substitutions involving \(B,C,D\). Both endpoint values of \(L+Q\eta\) on \([0,k]\) are positive. The shifted square decomposition of the second endpoint is exact. The cubic \(H\) is strictly positive for positive core weights, so no equality is introduced by the moment relaxation or any endpoint comparison. Both signs of \(C\), including \(C=0\), are covered.

The density assertion is explicitly restricted to positive total mass. At total mass zero, the homogeneous numerator inequality reads \(0\le0\). Empty tail types are included: \(v=0\) is handled before normalization, and \(u=0\) simply gives \(t=1\) in the polynomial proof. The final theorem is an arbitrary-support exclusion of this family, not a resolution of the unrestricted adjacent-missing-pair class or the original counterexample problem.

## Implementation replay

The replay passed nine polynomial identities and checked 10,913 original templates on 1,099 weighted-tail fixtures. Their proof cases split into 5,570 strict completions, 2,046 private moment proofs, and 3,297 zero-core cases. The private moment proofs include 1,910 instances of \(C\le0\) and 136 of \(C>0\). Including completed objects and the selected diagnostic, the receiver verified 16,484 templates and 3,356,275 four-label multisets. The actual tournament extension and stability inequality were checked 2,047 times each.

The source covers every type assignment and every orientation on zero through four tail labels for its stated integer tail weights, with its fixed finite core profiles. It is not an enumeration of all real weights. Its receiver checks repeated-label legality directly. The retained completed templates have the exact asserted positive gains, and the retained diagnostic agrees with the separately checked values \(535/1152\), \(241/432\), and \(4135/8448\) for the actual density, weaker marked upper bound, and conditional-moment upper bound, respectively.

The final replay used 2.595913 CPU seconds and 22.71875 MiB peak RSS. Its timed interval covers `symbolic_checks()` and `actual_checks()`, excluding module import and review export. Earlier successful review helpers used 0.000194 CPU seconds with 21,741,568 bytes peak RSS for the selected diagnostic, and 0.001312 CPU seconds with 21,626,880 bytes peak RSS for seven polynomial identities. One preceding polynomial helper failed on unsupported `Poly/2` after three assertions; no process CPU measurement was retained for that invocation. The measured successful review computation totals 2.597419 CPU seconds, excluding that failure and metadata work. No stochastic search, native solver, or dependency installation was used.

The final diagnostic wording correctly calls \(241/432\) an insufficient upper estimate, not a false inequality. The note also preserves the superseded mass-band route and the discarded coefficient estimate as history. Neither is a dependency of the final theorem. The primary source and result required no change during this final review.

Reproduce the exact verification without overwriting the primary result from the repository root:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache \
PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache \
uv run --no-project python - <<'PY'
import importlib.util
import json
from pathlib import Path

work = Path('research/weighted-template-counterexample/work')
spec = importlib.util.spec_from_file_location(
    'private_tail_review', work / 'private-tail-check.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
identities = module.symbolic_checks()
counts, retained = module.actual_checks()
primary = json.loads((work / 'private-tail-result.json').read_text())
assert identities == primary['identities']
assert counts == primary['counts']
assert retained == primary['retained']
print(json.dumps({'status': 'PASS', 'identities': len(identities), 'counts': counts}))
PY
```

## Provenance

The final note includes the explicit zero-mass convention, corrected diagnostic wording, resource record, and reproduction command. These SHA-256 hashes identify the reviewed artifacts and proof dependencies.

| File | SHA-256 |
| --- | --- |
| `private-tail-bound.md` | `0d3de33a33eb83a8a04cd8deb1fee7f87f21037de3abe4bbb71e6c6d70672dca` |
| `private-tail-check.py` | `ed40ab96905e6df175329574609301f0714f2fe9020571bfac65b78e15ba70d7` |
| `private-tail-result.json` | `b44f4f6c27e88e25f4e3a787cfc3d349431278efae767fb52a5c81e5a5149ddf` |
| `adjacent-two-type-check.py` | `e677581e09756f47c3c57e1ae2e41c8edadc4896130eabb1d2a1004c3387d478` |
| `template.py` | `49c8a5263b4f00841aaa710c3155489fd2cefbecd481e4929114d8b52b1972db` |
| `tournament-moment-frontier.md` | `b883f4fa9835461cd3136001d29f5d8e5f1f7d2cef930a1cabdf62ba103de023` |
| `matching-theorem.md` | `5b8eff8b0d7f1e25ceeda1e4236b217944e99481382ff4f5e5a89e0fc0835e74` |
| `missing-pair.md` | `7bdfeeb7b4281321e36d7622504d4c9f874826be6334b8df6bfda5bbe2f23726` |
| `private-repair-frontier.md` | `b2fd66c90e8aee94f6e4c88af4fb98814a8aa4f2edbe3ec65ee639af76b7a8b6` |
