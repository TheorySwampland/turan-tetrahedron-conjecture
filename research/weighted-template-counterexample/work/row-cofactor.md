# Row cofactor construction target

## Scope

This continuation implements the complete weighted first-order criterion proved in [row mass mechanism](row-mass-mechanism.md). The old twelve-label red/blue/red/blue edge relation stays fixed, every row has three equally weighted cells, and a thirteenth label has an arbitrary old-pair link. All outgoing repeated edges \(xxi\) are omitted. The four positive old row masses are unrestricted; there is no denominator grid.

The preceding checked unit maximum and weighted score-80 closure reduce every improving link to unit score at most 79. For its ordered row-count matrix \(A\), put \(C=5J-A\). A strict weighted improvement exists exactly when one of four three-row principal supports or the full support has

\[
D=\det C_I\ne0,
\qquad
\operatorname{sgn}\bigl((\operatorname{adj}(C_I)\mathbf1)_i\bigr)=-\operatorname{sgn}(D),
\qquad
(\operatorname{adj}(C_I)\mathbf1)_i\ne0\quad(i\in I).
\]

The [algebraic preflight](row-cofactor-preflight.md) proves the shared symmetric kernel, narrow signed widths, negative-dummy embedding, and exact witness conversion. The [source review](row-cofactor-model-review.md) separately addresses the actual implementation and safe cuts. No ordinary finite-count frontier is added to this formula. The unit-score cutoff depends on the preceding checked row-link and row-mass results, whose artifact ledger is pinned by the launcher.

## Encoding

The [model](row-cofactor-model.py) uses all 78 old-pair variables and 184 old-edge legality clauses. Exactly one of five selectors chooses a principal support. A triple is put in increasing original-row order and padded by a fourth diagonal entry \(-1\), with zero dummy cross entries. A bitwise multiplexer feeds one symmetric four-by-four kernel. Its determinant and adjugate row sums use shared two-by-two minors; strict sign and nonzero predicates impose the criterion above.

The [circuit helper](row-cofactor-circuit.py) supplies deterministic Tseitin gates, modular addition and subtraction, and exact signed multiplication. The model bounds every intermediate before narrowing it. Counts use unsigned four-bit words; only the residue of \(5-A_{rs}\) is interpreted as signed. The unit score uses eight bits and an exact selected-score upper-bound circuit.

Proved diagonal, ordered row-pair, and three-row cross-count cuts are imposed. A selected actual row must have diagonal count at most four; this also gives total diagonal count at most seventeen. These are necessary restrictions on an improving support and preserve completeness. They are not applied to the artificial dummy coordinate.

After a SAT assignment passes every CNF clause, the decoder reconstructs the original principal matrix and uses unbounded Leibniz and column-replacement Cramer determinants. It discards the dummy, applies the proved positive fourth-row lift for a triple, and checks the actual full quadratic gap. The final multiplier \(2\sum_rz_r\) gives positive integer weights. The complete literal receiver checks every repeated-label legality condition and the exact strict margin. A satisfying arithmetic control alone is not a legal template or counterexample.

## Prescribed preflight

Before a native launch, one fixed preflight will check the following controls against direct Boolean or unbounded integer expectations:

* Forty-eight signed-literal primitive gate cases.
* All 256 pairs of signed four-bit operands for multiplication, modular addition, and modular subtraction; 4,096 unsigned comparison checks and all 256 eight-bit unit-score cutoff cases within the same assignments.
* The eight symmetric matrices prescribed in the algebraic preflight, plus the reviewer's ninth matrix with negative determinant and exactly one zero adjugate row sum. The latter isolates the explicit nonzero guard.
* Twenty branch checks from four simultaneous permutations of the prescribed star matrix, and twenty-five branch checks from five fixed actual or synthetic primary link assignments.
* One actual legal nine-pair crossing-link extension, with \(Q=13\), \(K=1014\), and margin \(-1859\), received over all 1,820 four-label multisets. The clone link is also checked through its matrix \(A=5J\) and all five branches; no second literal fixture is claimed.

The independent arithmetic oracle uses permutation expansion and column replacement, rather than the circuit's shared-minor formulas. Static source review precedes this computation. Launcher changes must not trigger a repeated mathematical preflight automatically.

## Execution allocation

Before execution, the lead assigns this new complete-target route thirty aggregate mathematical CPU seconds, 200,000,000 bytes, and one worker. Native work is sequential. The [launcher](row-cofactor-run.py) reserves output records and archives the model, helper, and launcher exclusively. It pins the prior dependencies and requires a passing preflight with unchanged sources before the pilot.

The preflight parent CPU limits are four seconds soft and five hard. The pilot parent limits are five soft and thirty hard; the larger inherited hard limit allows the native child limits. One CaDiCaL call receives fifteen CPU seconds and sixteen wall seconds, with seed 6091207. A complete UNSAT trace is eligible for one eight-CPU-second, nine-wall-second DRAT check only while consumed pilot CPU is at most 15.5 seconds. The pilot aggregate watchdog is 24.5 seconds, leaving route reserve for the preflight and export. Native and parent output files have a 20,000,000-byte limit. The RSS guard is sampled while a native process is live and checked at boundaries; it is not an instantaneous operating-system memory cap.

Every process is killed and reaped on caught exits. Partial proof bytes and censored outcomes are retained. A solver timeout or incomplete solver trace is UNKNOWN. A complete UNSAT trace whose checker is skipped or censored remains UNSAT_UNCHECKED and cannot establish exclusion. This allocation authorizes one preflight and one native pilot, not an automatic retry or larger timeout.

The exact commands, run from the repository root, are recorded below. The shell uses no-clobber output redirection; the launcher also refuses existing stage records. A reproduction requires a fresh isolated copy of the frozen unit, with the named result paths absent.

```sh
set -C
/usr/bin/time -lp env UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project python research/weighted-template-counterexample/work/row-cofactor-run.py preflight > research/weighted-template-counterexample/work/row-cofactor-preflight-command.log 2> research/weighted-template-counterexample/work/row-cofactor-preflight.time
/usr/bin/time -lp env UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project python research/weighted-template-counterexample/work/row-cofactor-run.py pilot > research/weighted-template-counterexample/work/row-cofactor-pilot-command.log 2> research/weighted-template-counterexample/work/row-cofactor-pilot.time
```

No result is asserted in this pre-execution section. The complete ordinary counterexample goal remains open.

## Retained result

The prescribed preflight passed once. The formula has 12,478 variables, 42,117 clauses, and 12,394 recorded Boolean gates. All specified controls passed, including the independent determinant/Cramer comparisons and the full literal crossing-link receiver. The [result](row-cofactor-preflight-result.json), [execution record](row-cofactor-preflight-run.json), and archived sources retain the evidence. The complete command used 0.56 CPU second; its narrower invocation body records 0.520837 second.

One native pilot returned **UNKNOWN**. The solver exited with return code \(-25\), corresponding to the file-size signal, and its retained binary DRAT file is exactly 20,000,000 bytes. No SAT assignment or complete UNSAT trace was obtained. The wrapper's `censor_reason` is null because its own polling guard did not stop the process; the child's inherited file-size limit did. The launcher correctly records `trace_complete: false`, and no proof checker was invoked. The incomplete trace is historical search evidence and is not eligible for the earlier routes' checker-only recovery procedure.

The [pilot record](row-cofactor-pilot-run.json) pins the 705,070-byte CNF, partial trace, native log, and archived sources. The seed shown in the actual solver log agrees with 6091207. The complete pilot command used 12.52 CPU seconds; its invocation body records 12.473180 seconds. Across the two commands the total is **13.08 complete-command CPU seconds**, within the thirty-second allocation. The overlapping body measurements total 12.994017 seconds and must not be added to the complete-command total. The largest combined peak-RSS upper bound is 80,166,912 bytes, within the 200,000,000-byte allowance. There was one preflight, one solver call, no checker, no failed mathematical preflight, and no repeated solver search. Formula construction occurred in the preflight and again for the pilot's exported CNF, as the source prescribes.

| Frozen artifact | SHA-256 |
| --- | --- |
| Mathematical model | `c30bc3327fb9ed40c36bae8c44e0301703415d900e0d3350b7a1e822b5074656` |
| Circuit helper | `1b10d12a63e9c04e07444a20349887555608d08085f596f0412971512bb7c91a` |
| Launcher | `5b9cf49e71ba9e3a686c091b392d21ff94bd11641dfeb8c91dbcf33f892f9069` |
| Preflight result | `8ff3922c33fb3d9afd663e353a7511cd7b5357934b70d1da8dc1088a609047ec` |
| Pilot record | `bed1004b1ec9393a93bf92dc073af424d83ae7294f6912a107a31f3e4bbe646d` |
| CNF | `d6b8d627b0d09fc2c823f2f97688a4b7cb98e93262f9eddb45d193aafd2baa2a` |
| Incomplete DRAT trace | `ac9e8965cbde50579388e8afac020a7a0b9799e7efb9462f199ee5b5f1a805e4` |

The [independent execution review](row-cofactor-execution-review.md) audits these retained artifacts without replaying the model, controls, solver, or receiver. The [artifact ledger](row-cofactor-ledger.json) supplies the full file list and hashes.

The pilot does not justify an immediate larger trace cap, longer timeout, or denominator scan. The new capability is a complete, reviewed finite encoding of all old row masses in this fixed family, with an exact conversion for any satisfying assignment. Its feasibility remains unresolved. A future computation should first change the representation or establish additional sound structure that substantially reduces this arithmetic target. The ordinary counterexample objective remains open and the best verified actual limiting density is still exactly \(5/9\).

## Candidate representation change

An independent analytic collaborator proposed removing determinant circuitry from the SAT formula. Retain original legality, the ten row counts, the selected-score cutoff, and unconditional necessary cuts. For each returned count matrix \(A^*\), check all five cofactor supports with exact integer arithmetic outside SAT. A passing support goes to the existing exact decoder. If all five fail, the reviewed support theorem and one-/two-row bound establish that \(5J-A^*\) is copositive.

Every entrywise smaller matrix \(A\le A^*\) is then safe, since for nonnegative \(z\),

\[
z^{\mathsf T}(5J-A)z
=z^{\mathsf T}(5J-A^*)z+z^{\mathsf T}(A^*-A)z
\ge0.
\]

One clause can therefore remove the entire certified region:

\[
\bigvee_{0\le r\le s<4}(A_{rs}>A^*_{rs}).
\]

Under the proved legal ranges, at most 74 shared nonconstant count-threshold literals are needed: five for each of four diagonal counts and nine for each of six cross counts. Each rejection adds at most ten literals. This changes the representation and preserves every strict candidate. A rejected matrix eliminates itself, so exact iteration is finite. However, the crude range bound is still \(6^4\cdot10^6=1{,}296{,}000{,}000\) profiles; there may be many incomparable maximal safe matrices. Finite termination is not a practical resource estimate.

Every added clause would need a retained, independently checked exact copositivity record, in addition to a final UNSAT certificate for any completed strengthened formula. A failed support test alone would not justify a clause unless the complete support theorem's legality premises are checked. No implementation or pilot of this proposed representation belongs to the present batch, and no improved density or new exclusion is claimed.
