# Ten-label near-threshold probe

The saturated-orientation branch with outdegrees \((3,3,3,3,3,4,4,4,4,4)\) is **UNSAT**, with both the original proof check and a fresh independent replay returning `VERIFIED`. Combined with the published ordinary ten-vertex bound, this proves that every full uniform ten-label template has \(K\le552\). The known cyclic baseline has \(K=549\); attainment of \(552\) remains unresolved.

## Scope

The unchanged [eleven_label_solver.py](eleven_label_solver.py) encodes anti-reciprocal arcs, the exact ordered degree profile, outgoing two-star equivalence, and the requirement that each four-label set contain an outgoing two-star. It includes all eligible distinct-label triples when receiving a model. Symmetry clauses compare relabelings that swap equal-degree vertices.

For this branch, the number of repeated-label edge types is \(A=35\), the outgoing two-star count is \(S=45\), and the saturated distinct-label edge count would be \(T=\binom{10}{3}-45=75\). Thus a received uniform template would have \(Q=10\) and \(K=3A+6T=555\), with limiting density \(111/200\). This is below \(5/9\), so a satisfiable model would have been passed immediately to fixed-edge rational-weight optimization. No model was produced and no weight optimization was run.

## Global transfer

Use the published ordinary bound \(T\le75\), whose provenance is recorded in [finite-bound-transfer.md](finite-bound-transfer.md). This remains an external premise, not a result established by the present SAT run. Since \(\binom d2\ge3d-6\) for every nonnegative integer \(d\), the outgoing-star inequality gives

\[
W:=K/3=A+2T\le A+150,
\qquad W\le A+2(120-S)\le360-5A.
\]

Consequently \(W\le185\). Equality would require \(A=35,T=75,S=45\). Equality in each degree inequality forces every outgoing degree to be three or four, hence five of each, and all eligible distinct triples must be present. The certified formula therefore covers every possible equality case. Its UNSAT result yields the integer bound \(W\le184\), or \(K\le552\). The [independent review](ten-label-near-threshold/review.md) checks this transfer and the completeness of the symmetry reduction.

This refines the ten-label finite bound without extending the already established primitive-denominator exclusion through eleven.

## Result

Exactly one native SAT call was authorized and executed, with a five-second native limit and a ten-second initial-checker limit. CaDiCaL returned UNSAT after 1.258108 CPU seconds; `drat-trim` verified its proof after 1.016842 CPU seconds. Neither limit was reached.

The formula has 1130 variables and 5235 clauses: 45 anti-reciprocity clauses, 1860 degree clauses, 1080 star-equivalence clauses, 210 quartet clauses, and 2040 symmetry clauses. [probe.json](ten-label-near-threshold/probe.json) records the commands, timing, status, and hashes. The [CNF](ten-label-near-threshold/probe.cnf), [solver log](ten-label-near-threshold/probe.log), [initial checker log](ten-label-near-threshold/probe.check.log), and [compressed trimmed proof](ten-label-near-threshold/probe.drat.gz) are retained.

* Encoder SHA-256: `257c2a7636d0b6eb601ea1d26844c627fe93e96f495a9d14cc8b589c652854a8`.
* CNF SHA-256: `15c72b8ff3e7a8a88564848b870550a6494732815af6357a43acc54812b1d18d`.
* Retained uncompressed proof SHA-256: `4f2c87531ee8ff06e010d45408a1d7f3837a1effcff01ae4d07aee3dab9158f9`.

The retained trimmed proof is 2015597 bytes before compression and 825114 bytes after compression. The initial checker checked the solver's original proof and emitted this trimmed proof. Independent review regenerated the CNF byte for byte, checked the encoder and artifact hashes, and replayed the actual archived proof successfully in 0.733 native CPU seconds. Its [result](ten-label-near-threshold/review-result.json) preserves the fresh checker output; no additional SAT search was run.

## Execution

The executed command, from the repository root, was:

```sh
UV_CACHE_DIR=/private/tmp/turan-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run research/weighted-template-counterexample/work/eleven_label_solver.py --degrees 3,3,3,3,3,4,4,4,4,4 --symmetry --seconds 5 --checker-seconds 10 --prefix research/weighted-template-counterexample/work/ten-label-near-threshold/probe
```

The encoder, direct template receiver, and pre-existing research artifacts were read without modification. No second SAT call was made.
