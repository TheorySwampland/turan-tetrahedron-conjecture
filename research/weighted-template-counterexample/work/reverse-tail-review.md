# Independent review of the \(010/111\) collapse

## Verdict

**PASS.** The complete proof in [reverse-tail.md](reverse-tail.md), the frozen [checker](reverse-tail-check.py), and its [retained result](reverse-tail-result.json) agree. Independent edge counting and square completion establish the arbitrary-support theorem. The fixed execution calibrates the implementation; no finite sample is used to infer the theorem.

This review inspected the source before its sole execution, predicted its object and multiset counts by hand, and then inspected the frozen source, proof, and result. No mathematical program was executed or replayed by the reviewer. Only this new review file was written.

## Analytic check

The two tail types give \(a,c\) identical incidence and make \(b\) point to every tail label. Saturation is legal: any four distinct labels not containing all three core labels have at least five arcs and therefore an outgoing two-star; a quartet containing \(a,b,c\) and a tail label \(i\) has \(b\to c,b\to i\). Anti-reciprocity and the eligible-triple rule cover repeated-label multisets.

After deleting \(b\), merging \(a,c\) into a label of weight \(x+z\) preserves the numerator exactly. For type \(111\), the eligible \(aci\) term supplies \(6xz w_i\), completing the outgoing repeated-edge square. For type \(010\), the incoming repeated-edge terms are linear in \(x+z\), and \(aci\) is excluded. Terms using just one twin and two tail labels are also linear in its weight, with unchanged eligibility.

The retained terms containing \(b\) are precisely \(bbc,bbi,abc,abi\). Their total is \(3y^2(z+t)+6xy(z+t)\). With \(r=x+z+t\), \(N=y+r\), and the actual merged tournament \(R\), this gives

\[
F_{\rm sat}=r^3-S_R+3y(y+2x)(r-x).
\]

The source-tournament correction and the full square identity both follow by direct expansion:

\[
F_{\rm sat}-F_T=3xy(2r-y-2x),
\]

\[
\frac59N^3-F_{\rm sat}
=\left(S_R-\frac49r^3\right)
+6y\left(x-\frac r2+\frac y4\right)^2
+\frac{y}{72}(13y^2+12yr+12r^2).
\]

The ordinary tournament theorem applies to the actual \(R\), preserving every tail arc. All three terms on the right are nonnegative. The last is strictly positive whenever \(y>0\), even if \(r=0\), a tail type is absent, or \(x\) or \(z\) vanishes. No ordering or threshold assumption is needed.

When \(y=0\) and \(N>0\), equality for saturation is exactly ordinary equality for \(R\): its positive support is a balanced directed triangle. For an arbitrary legal distinct-edge subset, equality additionally requires retaining every eligible distinct triple whose weight product is positive. Omitting only zero-contribution triples does not change the numerator. At \(N=0\), the homogeneous deficit is zero and no density is defined. These conditions agree with the final theorem statement.

## Source and record check

The source assigns exactly the core arc \(b\to c\), the two missing pairs \(ab,ac\), and type bits \(2=010\), \(7=111\). Its internal and cross-group rules orient each tail pair once; the three-label incoming fixture forms a directed cycle. The construction of \(R\) merges only the twins and preserves the tail arcs. The construction of \(T\) adds a source to this actual tournament.

The symbolic routine uses exact rational sparse polynomials and checks both displayed identities coefficient by coefficient. The imported polynomial dependency's main routine is not invoked. The separate receiver validates every four-label multiset and recomputes the numerator from sorted repeated and distinct edges. The producer also compares that numerator against a direct edge-weight sum and the collapse formulas. Zero-total objects bypass the positive-total receiver explicitly.

The following counts were predicted from the source before execution and match the retained record:

| Fixture class | Number | Positive-total receiver objects | Four-label multisets |
| --- | ---: | ---: | ---: |
| Empty tail, positive core | 1 | 3 | 21 |
| Two tail labels, including absent-type and zero-core cases | 7 | 21 | 840 |
| Five tail labels with mixed arcs and an internal cycle | 1 | 3 | 666 |
| Only \(b\) positive | 1 | 2 | 20 |
| Zero total | 1 | 0 | 0 |
| Total | 11 | 29 | 1,547 |

Each object with \(m\) labels requires \(\binom{m+3}{4}\) multiset checks, including zero-weight labels. There are four zero-total comparison objects: all three objects in the all-zero fixture and \(R\) in the only-\(b\) fixture. The two homogeneous equality fixtures are the all-zero fixture and the positive-total example with merged weights \((2,2,2)\) and cycle \(M\to111\to010\to M\). The latter has numerator \(120\), total mass \(6\), and density \(5/9\).

All 29 retained receiver answers are valid, with zero violations. The source, fixed fixture data, equality assertions, decomposition terms, and result counters are consistent. The record reports one successful mathematical invocation, no failed invocation, and no search or solver run.

## Resource and provenance

The producer recorded 0.028630 process CPU seconds before export, 0.002258 seconds in the checking interval, and 23,265,280 peak resident bytes. These match the note and result. Final serialization and teardown are outside the reported intervals. This review added no mathematical execution.

The following SHA-256 hashes were independently read from the frozen files. The source and dependency hashes agree with those embedded in the result.

| Artifact | SHA-256 |
| --- | --- |
| [Proof](reverse-tail.md) | 5503d875ee33f0a48849c55e21ed0f59259f87ed34d3fb90a5ed502097035132 |
| [Producer](reverse-tail-check.py) | 68c88df8ab7f62881de33afba4dbf88a2c17af9c403aa65c5559dc32c9cc4552 |
| [Result](reverse-tail-result.json) | 66349d8962e23c37a17b02665ad66673fae3269bef98937b293d35e55a773a30 |
| [Polynomial dependency](quantitative-pair-check.py) | 19be901e7f383737a1be3559fa05c93d5c1e3e5bbc40a3e6e524f3bad8b5b797 |
| [Receiver](template.py) | 49c8a5263b4f00841aaa710c3155489fd2cefbecd481e4929114d8b52b1972db |

The review supports the full restricted \(010/111\) exclusion and its stated equality classification. It makes no claim about other incidence families or the unrestricted counterexample objective.
