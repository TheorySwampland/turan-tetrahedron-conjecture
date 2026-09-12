# Certified row-count construction

## Target and change

The [preceding cofactor pilot](row-cofactor.md) left the complete weighted first-order target unresolved after its 20 MB trace cap. This continuation changes the representation: SAT retains the original 78 pair variables, all 184 legality clauses, ten row counts, score at most 79, and the proved unconditional count cuts. Exact determinant checks move outside the CNF. There is no denominator grid, required positive lower score, support selector, or imposed maximality assumption.

The target still allows arbitrary positive homogeneous row masses on the fixed twelve-label RBRB old edge set, with one arbitrary old-pair link and all outgoing repeated edges \(xxi\) omitted. The score-80 class was previously closed. The [complete support theorem](row-mass-mechanism.md) characterizes every remaining strict improvement by one of five principal inverse-sign tests.

For each SAT assignment, the [model](row-cone-model.py) checks every original and added clause and exports the primary link, row matrix, and all five exact determinant/cofactor records. The [independent checker](row-cone-certificate.py) reconstructs original legality and counts using its own predicate, then computes determinants and transposed cofactors by exact Gaussian elimination. It imports no producer model or arithmetic. The producer instead uses the frozen Leibniz/Cramer oracle.

An independently certified non-improving matrix \(A^*\) permits the clause

\[
\bigvee_{r\le s}(A_{rs}>A^*_{rs}),
\]

because every \(A\le A^*\) has

\[
z^{\mathsf T}(5J-A)z\ge z^{\mathsf T}(5J-A^*)z\ge0
\qquad(z\ge0).
\]

The 74 shared exact threshold literals express each rejection with at most ten literals. The [certificate specification](row-cone-certificate.md) proves the implication and specifies its evidence. Every profile record and clause is flushed before being added to the native solver. Positive support evidence never authorizes a rejection clause; it goes to the existing exact integer template conversion and full receiver.

## Environment

The new incremental backend is MiniSat 2.2 through `python-sat==1.9.dev15`, with `six==1.17.0`, in the unit-local `.venv-row-cone`. The [PySAT API](https://pysathq.github.io/docs/html/api/solvers.html) and installed source were checked for ordinary clause addition, solving, model extraction, and context-manager deletion. The special `incr=True` flag and proof logging are not used. This backend's provisional UNSAT answer requires a separately checked final proof.

The [versioned PyPI release](https://pypi.org/project/python-sat/1.9.dev15/) provides a macOS ARM64 wheel. Installation used `uv` with source builds disabled. The two retained setup commands used 0.28 CPU second at external timer precision, separately from mathematical execution. Their [creation](row-cone-environment-create.time) and [installation](row-cone-environment-install.time) records retain the commands' output and timing. The requirements file pins both installed packages; the execution manifest also pins the native extension and solver interface source hashes.

## Prescribed preflight

One [preflight](row-cone-preflight.py) is specified before any SAT call on the new target. It generates the complete count model once and checks 83 primary assignments, all associated threshold values, 110 raw count controls including the exact score boundary and exceptional triple, three complete cone certificates, and nine dominance-clause controls. Corrupted certificates, incomplete or contradictory assignments, and a forbidden score-80 certificate must be rejected. Three independent Gaussian controls include a singular matrix with a nonzero adjugate.

The independently transcribed old-edge predicate is compared with the frozen seed on all 364 old-label multisets of size three. An all-true link must fail its legality check. These controls test the new checker; the old literal receiver is not rerun without a candidate.

One MiniSat context makes four prescribed two-variable calls, returning SAT, SAT, UNSAT, UNSAT after successive clause additions. This checks the newly installed incremental interface. The preflight makes zero SAT calls on the row-count formula and does not execute the positive template decoder.

## Execution allocation

Before mathematical execution, the lead assigns this new representation forty aggregate CPU seconds, 200,000,000 bytes, and one execution worker. Environment installation is separately measured above. The preflight has parent limits of four CPU seconds soft and five hard. The pilot controller has limits six soft and forty hard, while its separately launched worker has fifteen CPU seconds and sixteen wall seconds. The worker stops at its between-operation boundary of thirteen CPU seconds or after 128 returned SAT profiles. Positive primary phases guide its heuristic without adding assumptions.

The worker records native solver instance counts, solve calls started and completed, returned and checked profiles, and logged and added cuts. Durable records precede every native state-changing action. A killed or interrupted native call leaves the last started/completed counters available. The controller rechecks every complete retained cone record and its exact clause. A logged but not yet added cone remains a safe constraint; it cannot itself justify an UNSAT claim.

Only a clean incremental UNSAT termination with a final CNF exactly matching the controller's reconstructed base-plus-certified-cuts formula is eligible for a final proof run. Admission requires at most fourteen consumed pilot CPU seconds. One six-CPU-second CaDiCaL call may then produce a proof; a subsequent eight-CPU-second DRAT check is admitted only while consumption is at most twenty-two seconds. The aggregate pilot watchdog is 30.5 seconds. Both native output and parent files have a 20,000,000-byte cap; combined RSS is sampled while a child is live and checked at boundaries. These are sampled guards, not instantaneous aggregate operating-system caps.

No repeated preflight, second profile campaign, or timeout expansion is assigned by this allocation. A final proof can establish exclusion only together with all independently checked cone premises. Otherwise the bounded profile stream is a calibration, with unresolved remainder. Source changes after the prescribed preflight invalidate the manifest and cannot silently reuse that preflight result.

The commands below run from the repository root, with exclusive output handling. Reproduction requires a fresh isolated unit copy with the named stage outputs absent and its pinned environment installed.

```sh
set -C
/usr/bin/time -lp env UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project --python research/weighted-template-counterexample/.venv-row-cone/bin/python research/weighted-template-counterexample/work/row-cone-run.py preflight > research/weighted-template-counterexample/work/row-cone-preflight-command.log 2> research/weighted-template-counterexample/work/row-cone-preflight.time
/usr/bin/time -lp env UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project --python research/weighted-template-counterexample/.venv-row-cone/bin/python research/weighted-template-counterexample/work/row-cone-run.py pilot > research/weighted-template-counterexample/work/row-cone-pilot-command.log 2> research/weighted-template-counterexample/work/row-cone-pilot.time
```

The [separate equality-space theorem](row-equality-space.md), with [independent review](row-equality-space-review.md), shows that a continuous positive equality deformation cannot escape the homogeneous-row cone of this old seed. It requires no new mathematical execution and does not decide the present link problem or exclude remote weights.

## Retained execution

The prescribed preflight passed. The compact formula contains **1,188 variables, 3,963 clauses, and 1,109 Boolean gates**, with 74 threshold keys. This replaces the preceding arithmetic formula's 12,478 variables and 42,117 clauses while preserving the complete constructive target. All specified count, predicate, certificate, corruption, and backend controls passed. The preflight's four tiny calls returned SAT, SAT, UNSAT, UNSAT; none solved the full row model.

The pilot completed **128 returned SAT profiles** and stopped normally with `PROFILE_LIMIT`. Each profile passed complete CNF reception, producer cofactor computation, and the independent Gaussian certificate checker. The controller separately rechecked all 128 saved certificates and their exact clauses. All 128 were non-improving; no positive support or literal counterexample was found. The profiles and cuts are distinct, and the 298,546-byte JSONL stream has no incomplete tail.

All 128 row-model solve calls returned SAT. After the last certified cut was added, the worker stopped at its prescribed profile limit. The final strengthened formula was not solved, so no terminal feasibility conclusion about that remainder is available. In particular, the last cut might or might not have exhausted it. The replay CNF has 1,188 variables and 4,091 clauses, exactly the original 3,963 clauses followed by the 128 certified clauses. No final CaDiCaL or DRAT call was made.

| Retained execution | Complete-command CPU second | Invocation-body CPU second |
| --- | ---: | ---: |
| Prescribed preflight | 0.73 | 0.615454 |
| 128-profile pilot, including controller certificate replay | 1.50 | 1.440098 |
| Mathematical total | **2.23** | **2.055552** |

These intervals overlap and are not added. The separate environment setup cost is 0.28 CPU second, giving 2.51 seconds including setup at timer precision. The largest recorded combined peak-RSS upper bound is 71,434,240 bytes. All route resource guards passed. There were two MiniSat instances overall: one with four tiny preflight calls and one with 128 row-model calls. The total is 132 completed solve calls, one external worker process, zero proof-checker calls, and no retry. The full compact formula was generated once in the preflight, once in the worker, and once for the controller's certificate/CNF audit. No positive SAT decoder or literal receiver was executed in this continuation.

| Artifact | SHA-256 |
| --- | --- |
| Frozen source manifest | `72494b93af964d9dc65721edef5cb7532db3e278efa720d8767a532a29c96959` |
| Preflight result | `e04e052cc96501dc3b9faa19c64b20cd4e0559d51035b511b3bc4643146a7e10` |
| Pilot record | `5cc00fa1386cd9b5a0ab040ba35e7639e894a030638e496446bb0e42a834d68b` |
| Worker state | `081f96009ba0c9bda07bca500bd5aa9ece983ad77fc916d1f4ddfe99d1b43299` |
| Complete profile stream | `bf599efb4167837a4149ac71b060318a02dc809e9239b6851b970c9e5210f16d` |
| Reconstructed strengthened CNF | `26b7bf62d13ed62252073cbac2e96293735684d8ef20b33040ce9a2ca34b4d3d` |

The [independent execution review](row-cone-execution-review.md) checks the saved sources, counters, records, native status, and exact textual CNF assembly without another mathematical run. The [ledger](row-cone-ledger.json) pins the full artifact collection. The ordinary density objective remains open, with best actual verified limit exactly \(5/9\).

## Upward-completion handoff

The retained anchors have unit scores between 45 and 65. This observation does not prove that any anchor is inclusion-maximal or non-maximal, and unit score alone does not decide weighted improvement. It motivates a concrete refinement before assigning a larger campaign: extend each returned legal primary link upward in a fixed greedy order, then certify the resulting larger anchor.

An addition must preserve all original negative legality clauses and every integer upper cut, including unit score at most 79 and total diagonal count at most 17. Thus this proposed completion stays inside the frozen lower-score domain; it does not send a score-80 link to the current certificate checker. Its recomputed canonical assignment must satisfy the full current CNF; a discrepancy after the direct guards pass is an implementation error. Existing cone clauses are upward closed in the row counts, so a genuine addition cannot invalidate them. The completed matrix \(A'\ge A\) satisfies

\[
z^{\mathsf T}A'z\ge z^{\mathsf T}Az\qquad(z\ge0).
\]

Every strict witness therefore survives accepted additions. If the completed anchor is instead certified non-improving, its safe downward cone contains the entire cone below the original anchor. The same independent certificate format certifies the final actual primary link; no maximality proof or intermediate greedy history is a premise of its validity. Initial and completed primaries and accepted additions should nevertheless be saved for provenance.

One pass is sufficient for inclusion-maximality relative to these base constraints: a rejected addition remains forbidden after later additions, since both original legality violations and positive-coefficient upper-bound violations persist upward. This property is not a claim that greedy completion maximizes score. Independent hand review confirms soundness, but neither a smaller incomparable frontier nor better runtime follows. No upward-completion implementation or second profile campaign was run in this batch.
