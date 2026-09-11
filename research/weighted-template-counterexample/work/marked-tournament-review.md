# Independent review of the marked-tournament theorem

## Verdict

PASS on 2026-09-12. The [final theorem](marked-tournament.md), [exact checker](marked-tournament-check.py), and [retained result](marked-tournament-result.json) establish

\[
R+3\sum_iw_id_i^2\ge\frac49N^3+\frac59(s-d)_+^3
\]

for arbitrary finite complete tournaments and nonnegative real weights. The coefficient and the stated equality classification are correct. Two analysts independently checked the final proof, including its zero-weight conventions and the ordinary-tournament dependency. The implementation audit and exact replay also pass.

The [review record](marked-tournament-review.json) retains the reproduced counts, resource measurements, and reviewed artifact hashes.

The universal assertion follows from the analytic proof. The finite fixtures check identities, implementation, branch selection, and equality handling; they are not an exhaustive search over weights or support sizes.

## Incoming-group argument

The proof correctly uses the separately established [variance bound](marked-variance.md), \(S-4/9\ge15V/8\), after normalizing the total mass to one. Its quoted derivation covers every second moment. The variance result is independently reviewed in its own investigation; the marked argument does not require an optimal stability coefficient or a high-moment frontier.

When \(u\ge s\) and \(\delta=s-d>0\), both \(u\) and \(s\) are positive. Every incoming neighbor has score at least \(s\), so its group mean \(m_I\) satisfies \(m_I\ge s>d\). Jensen in that group and the exact two-group identity give

\[
V\ge\frac{su}{s+u}(m_I-d)^2
\ge\frac{s}{2}\delta^2\ge\frac12\delta^3.
\]

The square-completion step is valid for every global mean \(\mu\); no unproved comparison of \(\mu\) with \(s\) is used. Consequently this branch has the strictly stronger coefficient \(15/16\) when \(\delta>0\).

## Shift and dependency

Keeping every unmarked weight and arc fixed, an incoming tail score becomes \(e_i+t\), while an outgoing tail score remains \(e_i\). This gives exactly

\[
S(t)=t^3+3ut^2+3(d^2+2J)t+C_{\rm tail},
\qquad J=\sum_{i\to\mathrm{mark}}w_ie_i\ge0.
\]

The [ordinary tournament theorem](structure.md#bound-for-every-weighted-tournament) applies homogeneously at the reference weight \(t=d\), whose total mass is \(u+2d\). It yields \(p_0=S(d)-4(u+2d)^3/9\ge0\). This uses only the ordinary theorem, not the marked theorem under review. If \(d=0<u\), delete the zero-weight reference mark. If \(d=u=0\), the reference tournament has zero total and \(p_0=0\) directly.

Expansion at \(s=d+\delta\) gives

\[
S(s)-\frac49(s+u+d)^3-\frac59\delta^3
=p_0+\left[6J+\frac23(d+2u)(d-u)\right]\delta
+\frac{d+5u}{3}\delta^2.
\]

The cubic term cancels precisely at coefficient \(5/9\). If \(d\ge u\), all terms on the right are nonnegative, and the quadratic term is positive for \(\delta>0\) unless \(d=u=0\). That exception is exactly the marked singleton.

If \(d<u\), set \(\varepsilon=u-d>0\). The branch hypothesis \(s\ge u\) gives \(\delta\ge\varepsilon\). After factoring \(\delta\) and dropping the nonnegative terms, the remaining bracket has positive slope \((d+5u)/3\) and value \(\varepsilon^2/3\) at \(\delta=\varepsilon\). This proves strictness. The condition \(d<u\) identifies the branch; it does not assert that the full linear coefficient remains negative after adding \(6J\).

The two conditions \(u\ge s\) and \(s\ge u\) exhaust every positive-deficit case. Their overlap is harmless.

## Boundary, equality, and optimality

For \(N=0\), all terms vanish. For positive total mass, a zero-weight mark or \(d\ge s\) reduces the assertion to the ordinary tournament theorem. That theorem's equality classification in `structure.md` is explicitly the balanced directed three-cycle on positive support.

Every positive-deficit branch is strict except the marked singleton. Thus equality consists exactly of a balanced positive three-cycle with arbitrary zero padding and any marked label, or a singleton whose positive vertex is marked. A zero-weight mark on singleton positive support is strict. A positive mark on the balanced cycle has \(s=d=N/3\); a zero-weight mark has \((s-d)_+=0\) regardless of its incident arcs.

The marked singleton has \(S=N^3\) and \((s-d)^3=N^3\), forcing any universal coefficient to be at most \(5/9\). It attains the proved coefficient. All quantities scale cubically, so normalization loses no case.

## Exact implementation audit

The complete source was read. The rational polynomial operations and four identities match the proof. The fixture generator produces every tournament orientation on one through five declared labels, with the documented deterministic weight profiles. Zero weights affect scores through their weight only; their incident arcs are retained and tested correctly.

The integer variance numerator is \(4NE-(N^2-Q)^2=4NV\). The code's factors in the global variance check and its incoming-branch test therefore have the correct scaling. Each marked fixture also reconstructs \(J\), the tail constant, the reference tournament, and the full shift identity directly from its arcs.

An independent import replay called `algebra_checks()` and `fixture_checks()` without invoking the primary file-writing entry point. It reproduced every identity, fixture count, and support-profile record exactly. The counts reconcile as follows:

| Check | Count |
| --- | ---: |
| Polynomial identity | 4 |
| Tournament orientation | 1,099 |
| Weighted tournament fixture | 20,600 |
| Marked fixture | 101,718 |
| Positive deficit | 18,657 |
| Incoming-group branch | 11,742 |
| Shift branch | 6,915 |
| Shift with \(d\ge u\) | 6,561 |
| Shift with \(d<u\) | 354 |
| Zero-weight mark | 37,507 |
| Balanced-cycle equality | 262 |
| Marked-singleton equality | 5,407 |
| All-zero equality | 5,405 |

The equality counts total 11,074. The balanced-cycle count includes 64 fixtures with a zero-weight marked label. The implementation checks both directions of its equality characterization in every fixture.

## Source and resource record

All recorded source and dependency hashes match the reviewed files.

| File | SHA-256 |
| --- | --- |
| `marked-tournament.md` | `b00062f3ec7a9c25af96a96a434b250fe369049896b23bc32e13112322e030ae` |
| `marked-tournament-check.py` | `8f767f3126a15d7da43fad33c82cb2f996c1a481d70148ba9c9c08760193afd5` |
| `marked-tournament-result.json` | `6f53385ebd65abcfd020c5cb20a4dee1938faf75aa4a363716a2c3f11b7a1efe` |
| `marked-variance.md` | `6b2300f23f87e4a3a692fac1489ff3624b520594ec775595c92fbb280353917c` |
| `structure.md` | `b9a28f346cbcc82e2f46470c27b5b8e00031d1df9652b7c0f484229689417a89` |

The independent replay used 0.647975 process CPU seconds and 21.96875 MiB peak resident memory under Python 3.14.6. No optimization, stochastic search, native solver, or extra fixture campaign was run. The reviewer added only this new review note and its JSON record, and did not modify the primary artifacts or make a commit.

Reproduce the independent replay from the repository root without overwriting the primary result:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache \
PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache \
uv run --no-project python - <<'PY'
import importlib.util
import json
from pathlib import Path

work = Path('research/weighted-template-counterexample/work')
source = work / 'marked-tournament-check.py'
spec = importlib.util.spec_from_file_location('marked_review', source)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
saved = json.loads((work / 'marked-tournament-result.json').read_text())
assert module.algebra_checks() == saved['identities']
counts, support = module.fixture_checks()
assert counts == saved['fixture_counts']
assert support == saved['support_profiles']
print('PASS')
PY
```
