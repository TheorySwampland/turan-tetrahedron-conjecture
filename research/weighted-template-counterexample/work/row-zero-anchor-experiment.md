# Zero-endpoint anchor allocation

## Decision before execution

The preceding partial-anchor allocation is terminal with a verified exclusion; its unused allocation is not carried forward. The new all-six geometry closes the fully saturated improving branch, and the positive-endpoint theorem requires every improving seven-block to have a zero internal endpoint. The [new formal anchors](row-zero-endpoint-anchor.md) respect these restrictions. Their exact union is a new finite realization question.

The two matrices are

\[
A_h=\begin{pmatrix}2&7&6&6\\7&0&5&5\\6&5&4&6\\6&5&6&h\end{pmatrix},\qquad h\in\{1,2\}.
\]

Each has three crossing-triangle sums eighteen and one sixteen. The crossing sum is thirty-five; the internal totals are seven and eight. The fixed physical RBRB seed is unchanged, and every distinct simultaneous placement of each count matrix is included. No physical row-permutation symmetry is assumed.

| Tag | Final old row cell masses | Placements | Q | K | Margin `9K−5Q³` |
| --- | --- | ---: | ---: | ---: | ---: |
| C1 | `(56,22,90,36)` | 24 | 613 | 127970424 | 1831 |
| C2 | `(11,4,18,9)` | 24 | 127 | 1138032 | 373 |

These are already final masses, repeated across the three cells of each row. They must not be doubled again. Each obeys `(5J−A)w=−2·1`; the new label has mass one, and every repeated-new-label edge `xxi` is omitted. C1 has all proper principal matrices positive definite. C2 has a singular positive semidefinite proper triple with internal counts `(2,4,2)` and all crossing counts six; its zero determinant must be allowed. All density values remain conditional until full literal reception.

A parallel hand proof of that C2 face is being written and independently reviewed. If accepted before execution it makes C2 redundant in this frozen union, without invalidating the formula or authorizing replacement targets. C1 remains an independent question. The separate Schur reduction of the three-saturated crossing boundary is also being reviewed; any broader deduction from UNSAT requires that full proof as a separate premise. Native output alone establishes only the exact union exclusion.

At allocation time no mathematical program, import, AST processing, formula generation, preflight, native solver, proof checker, or historical replay has run in this new batch. An earlier proposed all-six compressed classifier was retired after the hand obstruction, before its source or mathematical allocation was written. Only hand reasoning, text preparation, metadata operations, and review have occurred. The root alone may execute the following stages after the final sources, hand target calibration, manifest, and independent complete static review are frozen and committed.

## Encoding and reception

The model retains the actually preflighted frontier base of 1188 variables and 4121 clauses. Forty-eight selectors express the ten exact counts. Each target has one zero diagonal, so nineteen nonconstant threshold bounds per selector are needed. The 912 binary bounds and one disjunction give **1236 variables and 5034 clauses**. New hand implications are not added as unreviewed clauses.

One focused preflight reconstructs the targets independently, compares the entire saved base and complete suffix, and checks 48 positive suffix controls, 48 all-false controls, 2256 wrong-selector controls, 912 one-count shifts, and 48 exact arithmetic controls. The 48 directed C1/C2 adjacencies occur at the differing diagonal with the same placement; each fails exactly the original selector's boundary. These semantic suffix controls assert no legal primary fixture. C2's exact nonnegative proper-minor list includes zero. No historical mathematical suite is replayed.

Only an unchanged, resource-passing preflight with no candidate permits the pilot. The pilot emits one exact union CNF and calls CaDiCaL once. Clean UNSAT with complete trace permits one independent DRAT check. Complete verification of unchanged inputs establishes the finite forty-eight-placement exclusion. SAT requires the full native assignment, every CNF clause, canonical base agreement, direct counts and thresholds, the unique selected profile and prescribed masses, and `Cw=−2·1`. The literal receiver then checks all 1820 four-label multisets and exact Q, K, and positive margin. A received candidate still requires independent review before any counterexample claim.

## Resource and stop

This separate attempt receives **16 aggregate CPU seconds**, **200000000 bytes** of memory, and **20000000 bytes per output file**. It permits one preflight controller command, one pilot controller command, one native solver, and at most one conditional proof checker, sequentially. There is no dependency setup, retry, repeated mathematical control, or automatic source revision after execution begins. Failures, censoring, incomplete proof, and rejected reception are retained with their actual status.

The existing `.venv-row-cone` Python 3.14.6 runtime, native binaries, source dependencies, and seed 6091401 are pinned in the new manifest. Preflight controller CPU limits are 2/3 seconds; pilot controller limits are 2/16. Each native child receives five CPU seconds and six wall seconds, with its native five-second option. Solver admission requires combined preflight-body and pilot CPU at most four seconds; checker admission requires at most nine. The retained wrapper offset preserves a 14.5-second combined mathematical-body watchdog below sixteen.

Body accounting includes controller and reaped children plus the previous preflight body. External `/usr/bin/time -lp` records cover complete commands and overlap those body samples, so they are not added. The memory bound is controller peak plus twice the maximum reaped-child peak, covering one native child and one synchronous `ps` monitor. This is a sum of peaks for that mathematical process family, excluding outer launchers. Final export follows the last guard sample. Archive and output creation is exclusive.

## Prescribed command

Run the commands sequentially from the repository root. Read the complete passing preflight record and control report before the pilot. Existing outputs prevent an in-place replay.

```sh
set -C
/usr/bin/time -lp env UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project --no-sync --python research/weighted-template-counterexample/.venv-row-cone/bin/python research/weighted-template-counterexample/work/row-zero-anchor-run.py preflight > research/weighted-template-counterexample/work/row-zero-anchor-preflight-command.log 2> research/weighted-template-counterexample/work/row-zero-anchor-preflight.time
/usr/bin/time -lp env UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project --no-sync --python research/weighted-template-counterexample/.venv-row-cone/bin/python research/weighted-template-counterexample/work/row-zero-anchor-run.py pilot > research/weighted-template-counterexample/work/row-zero-anchor-pilot-command.log 2> research/weighted-template-counterexample/work/row-zero-anchor-pilot.time
```

## Outcome

Source commit `329141f` froze the three programs, 170-pin manifest, pre-execution allocation, and complete independent static PASS before any mathematical stage. The root executed the prescribed preflight once, read its complete passing run and control record, and then executed the prescribed pilot once. Both commands exited zero. Every prescribed preflight control passed, with no candidate.

The final status is **UNSAT_VERIFIED**. CaDiCaL exited 20 without censor or exception; the single conditional DRAT-trim call exited zero and printed `s VERIFIED`. The unchanged 1236-variable, 5034-clause CNF and complete 545980-byte proof exclude all 48 exact C1/C2 placements. The broader three-saturated boundary deduction requires the separate complete hand reduction; this native result alone proves the exact union exclusion. The parallel two-two-four face proof was not yet accepted by the root before execution, so C2 remained in the unchanged union and was not retired before the run.

The frozen input and result identities are:

* Manifest: `22e711ccf83c99b393824ae3d016e456f835ecf3299c2a7c7511a163fff071e3`.
* Preflight result: `6658ed512bf8925b98cc81ceede23d7b49c58d38a02d9bc25f041d72a74cef59`.
* Preflight run: `78b17d53a2f01ab8a535f715b72f0e8d9122880d90262cc36fcd00ab5a25633e`.
* Pilot CNF: `09692848a36b5aabd0023628dbc8421d7b9505ea696bb4e60dea36ea310b47a5`.
* Complete DRAT proof: `f1e51f6e1dd7c4fe5a6efb5abe305cfee272436fa540e346c4b22d03c8bcb85e`.

| Command | External user CPU | External system CPU | Complete CPU | External wall |
| --- | ---: | ---: | ---: | ---: |
| Prescribed preflight | 0.66 | 0.02 | 0.68 | 0.72 |
| Pilot with solver and proof check | 0.25 | 0.04 | 0.29 | 0.31 |
| Combined at displayed precision | 0.91 | 0.06 | **0.97** | 1.03 |

The narrower body samples are 0.635347 CPU second for preflight and 0.255225 for the pilot, totaling 0.890572. They overlap the external command intervals and are not added. The maximum mathematical-process RSS upper bound is `31309824+2·52609024=136527872` bytes, below 200000000. This is the stated controller/native/monitor sum of peaks and excludes outer launchers. Both final guards passed, and every retained output is below the file cap. The routine uv notice about `--no-sync` alongside `--no-project` is retained in the timers and caused no setup or failure.

Exactly two formulas were generated, one per prescribed stage. There was one solver and one checker, no dependency setup, mathematical failure, source revision after execution began, retry, historical replay, candidate decoder, or literal receiver. Nineteen runtime artifacts preserve both three-program archives, both manifests, control and run records, CNF, proof, native logs, command logs, and timers. The [independent execution review](row-zero-anchor-execution-review.md) audits these retained records without rerunning mathematics.

This allocation is terminal. Unused time does not authorize a repeat or enlarged target family. Hand proof, editing, hashing, Git, and independent reviews lie outside the measured mathematical command intervals and are not asserted to cost zero. The ordinary counterexample objective remains unresolved; the best actual verified density is `5/9`.
