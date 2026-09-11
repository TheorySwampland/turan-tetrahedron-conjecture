# Review of the endpoint-transfer envelope

## Result

PASS. Two independent analysts checked the complete analytic derivation of the [endpoint-transfer envelope](arc-transfer-envelope.md). This review also inspected the final [checker](arc-transfer-envelope-check.py), its exact polynomial helper, the receiver construction, and the retained [result](arc-transfer-envelope-result.json). No checker or search was rerun for this review.

The result is a valid sufficient bound for complete finite weighted tournaments at arbitrary support. It does not prove the general designated-arc target, exclude another entire tail-type pair, or establish improvement over the maximum of earlier bounds on a retained search point. The finite fixtures support the implementation; the proof supplies the continuous and arbitrary-support scope.

## Analytic check

Use the primary note's notation, including group mass \(q\), which is not a second moment. During transfer the endpoint masses are \(h-v,v\), their scores are \(p+v,r\), and the four tail groups have scores

\[
e_i,\qquad e_i+v,\qquad e_i+h-v,\qquad e_i+h.
\]

Thus the change in the tail's squared-score energy is exactly

\[
2(J_B-J_C-hq)v+(b+q)v^2.
\]

Adding the endpoint cubes and endpoint squared-score contributions, then subtracting the target term \(3vp^2\), gives

\[
H(v)-H(0)=3Lv+3(2k+b+q)v^2-3v^3,
\]

with precisely the displayed

\[
L=-h^2+2hp-2p^2+r^2+2(J_B-J_C)-2hq.
\]

The total mass is unchanged. At \(v=0\), remove the zero-weight endpoint and retain \(M\)'s original incidence to the tail. The mark has mass \(h\), score \(p\), and positive excess \(k=h-p\). The [optimal marked theorem](marked-tournament.md) therefore gives \(H(0)\ge5k^3/9\). This is a legal complete tournament boundary, and no independent feasibility assertion about scores or flows is used.

The hypothesis \(p<s\) gives \(0<z<k\). Setting \(t=z/k\) and \(\beta=(b+q)/k\ge0\), the condition \(L\ge-11k^2/10\) gives

\[
\frac{H(z)}{k^3}\ge g(t)+3\beta t^2,
\qquad
g(t)=\frac59-\frac{33}{10}t+6t^2-3t^3.
\]

Both analysts independently expanded the primary square decomposition. Its two sides are exactly

\[
90g(t)=50-297t+540t^2-270t^3.
\]

The constants inside the two nonnegative square brackets are at least \(5/54\). Their weights \(1-t,t\) sum to one, so \(90g(t)\ge5/54\), and hence

\[
H(z)\ge\frac{k^3}{972}>0.
\]

The same algebra holds at \(t=0,1\); the original positive-endpoint problem uses the open interval. The normalization never uses \(k=0\). The case \(p=0\) and zero tail weights cause no division or boundary problem. No optimality of the rational constant \(11/10\) is claimed.

## Implementation check

The checker independently builds the endpoint and tail contribution polynomials in an exact rational coefficient ring and checks their residual against the stated cubic. Its second coefficient identity verifies the square decomposition and its factor of \(90\). Direct fixture energies are computed separately from outgoing arcs and weights.

The receiver inserts every repeated edge as a sorted multiset and inserts exactly the distinct triples without an outgoing two-edge fan. The inverse split replaces \(M\) by weights \(p,s-p\), copies its tail incidence to both new labels, retains the arc from the second split label to \(c\), and leaves the other two core pairs missing. This is the optimized split in the [collapse identity](two-mark-collapse-reduction.md). The code checks its direct receiver numerator against \(K_T+3zp^2\), as well as \(K_T=N^3-S_T\). Zero split mass at \(p=0\) is allowed. The full multiset receiver supplies the legality check, including repeated labels.

The retained record reports the following successful checks:

| Check | Count |
| --- | ---: |
| Exact coefficient identities | 2 |
| Actual five-label tournament fixtures | 1,088 |
| Rational endpoint-transfer evaluations | 4,992 |
| Uniform sufficient-condition comparisons | 1,137 |
| Original and split receiver objects | 2,176 |
| Four-label multisets examined | 213,248 |

The fixture count also follows directly from the source: the three fixed weight profiles retain \(512,256,320\) orientations after the \(p<s\) test. Each retained orientation gives one five-label receiver and one six-label split receiver. Consequently the multiset count is independently consistent with

\[
1088\left\{\binom84+\binom94\right\}=213248.
\]

The transfer parameter set is deduplicated before its rational evaluations; those evaluations are not additional coefficient identities or distinct tournament orientations. All receiver fixtures remain within previously excluded finite support sizes, so their success does not establish a new finite-support theorem or superiority over earlier screens.

## Record and resource

The successful record stores 0.407904 process CPU seconds for the checker's measured interval and 26,083,328 bytes maximum RSS. The timer covers the symbolic checks and fixtures, beginning after imports and argument parsing and ending before result export. The producer reports that its first invocation failed on unsorted repeated triples before any receiver returned; the final source fixes this with `tuple(sorted(...))`. The failed invocation's process CPU was not retained. Its reported tool wall time was 0.050855375 seconds, and the primary note separately charges one conservative CPU second, rather than treating wall time as measured CPU. No numerical search, native solver, or dependency installation was used. This independent review required only analytic reasoning, source and record reads, and file hashing.

The reviewed artifact hashes are:

| Artifact | SHA-256 |
| --- | --- |
| [Primary proof](arc-transfer-envelope.md) | `3c81d64c96a3845182c9ef2e379879e6004f3948fbe320f40d5b0e1b1c1ad131` |
| [Checker](arc-transfer-envelope-check.py) | `6ceb3ffc70da9925688a7709ed8a60c2f9fa553dc27eb02cafc354b7760e0e89` |
| [Result](arc-transfer-envelope-result.json) | `649a17126cad8a425835d60ae4f55daab9b412d4a20558994e55108f6644a3fb` |
| [Polynomial and artifact helper](adjacent-two-type-check.py) | `e677581e09756f47c3c57e1ae2e41c8edadc4896130eabb1d2a1004c3387d478` |
| [Multiset receiver](template.py) | `49c8a5263b4f00841aaa710c3155489fd2cefbecd481e4929114d8b52b1972db` |

The three source hashes embedded in the result agree with the inspected files. The primary proof and result hashes pin the reviewed versions independently of those embedded references.
