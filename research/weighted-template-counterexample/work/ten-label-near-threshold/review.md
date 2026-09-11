# Ten-label near-threshold review

Independent review passed. Every legal full uniform ten-label template satisfies \(K\le552\), conditional on the reported ordinary ten-vertex bound \(T\le75\). The retained certificate excludes the only equality profile in the previous \(K\le555\) bound. The cyclic construction attains \(K=549\); this review does not decide whether \(K=552\) is attainable. It does not strengthen the already established denominator exclusion through eleven.

## Mathematical transfer

Use the notation and source premise of [the finite bound transfer](../finite-bound-transfer.md): \(A\) counts repeated-label edges, \(T\) counts distinct-label edges, \(d_i\) is the outgoing degree of label \(i\), and

\[
W=K/3=A+2T,\qquad S=\sum_{i=1}^{10}\binom{d_i}{2}.
\]

Full repeated-label legality forbids reciprocal arcs and forces every outgoing two-star to remove its distinct triple. Different stars remove different triples, so \(T+S\le120\). Since

\[
\binom d2-3d+6=\frac{(d-3)(d-4)}2\ge0
\]

for every nonnegative integer \(d\), one has \(S\ge3A-60\). Together with the literature premise \(T\le75\), this gives

\[
W\le360-5A,\qquad W\le A+150,
\]

and therefore \(W\le185\). Suppose equality holds. The second inequality gives \(A\ge35\), while the first gives \(A\le35\). Thus

\[
A=35,\qquad T=75,\qquad S=45.
\]

Equality in the summed integer inequality forces each \(d_i\) to equal three or four. Their sum is 35, so exactly five degrees are three and five are four. Equality \(T+S=120\) also forces every distinct triple without an outgoing two-star to be present: the template is saturated.

After relabeling, its degree vector would be \((3,3,3,3,3,4,4,4,4,4)\), exactly the profile in [probe.json](probe.json). The certified formula encodes anti-reciprocity, exact outgoing degrees, the equivalence defining each outgoing two-star, and the requirement that every four-label set contain a two-star. For saturated templates the last condition is exactly distinct-label tetrahedron exclusion. The remaining repeated-label cases are covered by anti-reciprocity and the definition of saturation, as established in [the independent encoder review](../eleven-label-review.md).

The degree-preserving lexicographic symmetry clauses cannot remove every representation of a template: a lexicographically least arc vector in its degree-preserving permutation orbit satisfies every encoded transposition comparison. Consequently, unsatisfiability of this profile excludes every legal template with \(W=185\). Since \(W\) is an integer,

\[
W\le184,\qquad K\le552,\qquad F\le\frac{552}{1000}=\frac{69}{125}<\frac59.
\]

The unresolved ten-label maximum therefore lies between 549 and 552. This is a bound for full uniform templates, not an identification of the ordinary ten-vertex extremal edge count or an arbitrary-weight ten-label theorem.

## Certificate replay

The fresh replay record is [review-result.json](review-result.json). The review invoked `replay_certificate` from [eleven_label_review.py](../eleven_label_review.py) directly, avoiding repetition of the previously completed calibration solves. No new SAT solve was run.

The review regenerated the formula from the manifest degree vector and symmetry flag, compared its entire DIMACS byte sequence with the retained CNF, checked the encoder source hash against the manifest, decompressed the retained proof, and checked its raw SHA-256. It then replayed that retained proof with `drat-trim`, under a five-second native CPU cap, a five-second wall timeout, and the checker's five-second internal limit. The result was `s VERIFIED`, using 0.733 native CPU seconds and 0.763 wall seconds for the fresh review operation.

| Artifact | SHA-256 |
| --- | --- |
| Encoder source | `257c2a7636d0b6eb601ea1d26844c627fe93e96f495a9d14cc8b589c652854a8` |
| Regenerated and retained CNF | `15c72b8ff3e7a8a88564848b870550a6494732815af6357a43acc54812b1d18d` |
| Retained decompressed DRAT | `4f2c87531ee8ff06e010d45408a1d7f3837a1effcff01ae4d07aee3dab9158f9` |
| Review helper source | `f46b487b86c7ca1d9ade1f3e34f192b700d756e0c73a6c1ba304393f31c5b616` |

The CNF has 1,130 variables and 5,235 clauses: 45 anti-reciprocity, 1,860 degree, 1,080 star equivalence, 210 quartet, and 2,040 symmetry clauses. The retained decompressed proof has 2,015,597 bytes. The replay verifies this formula's unsatisfiability; its application to templates uses the reviewed encoding and the equality deduction above. The external ordinary bound remains an explicit dependency and was not reproved by this replay.

## Reproduction

Run from the repository root. This command regenerates and compares the CNF and replays the retained proof, writes temporary proof data only under `/private/tmp`, and leaves all retained result files unchanged.

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-review-uv uv run --no-project python - <<'PY'
import hashlib
import json
from pathlib import Path
import resource
import subprocess
import sys
import tempfile
from unittest.mock import patch

work = Path('research/weighted-template-counterexample/work').resolve()
sys.path.insert(0, str(work))
from eleven_label_review import replay_certificate
from eleven_label_solver import build_formula

manifest = work / 'ten-label-near-threshold/probe.json'
record = json.loads(manifest.read_text())
assert hashlib.sha256((work / 'eleven_label_solver.py').read_bytes()).hexdigest() == record['source_sha256']
original_run = subprocess.run

def limit_cpu():
    resource.setrlimit(resource.RLIMIT_CPU, (5, 5))

def bounded_run(command, **kwargs):
    assert Path(command[0]).name == 'drat-trim'
    kwargs['timeout'] = 5
    kwargs['preexec_fn'] = limit_cpu
    return original_run(command, **kwargs)

with tempfile.TemporaryDirectory(prefix='ten-label-review-', dir='/private/tmp') as temporary:
    with patch('subprocess.run', bounded_run):
        result = replay_certificate(manifest, Path(temporary), build_formula)
print(json.dumps(result, indent=2))
PY
```
