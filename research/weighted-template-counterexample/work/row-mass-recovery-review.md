# Row mass recovery review

Status: **PASS for one checker-only recovery under the lead's explicitly revised 26-CPU-second route allocation.** This is a static source review, not a successful proof check. The existing pilot remains `UNSAT_UNCHECKED` until execution evidence establishes otherwise.

Lacia read the complete recovery source and frozen native wrapper, inspected the imported resource functions and import guards, and compared file hashes. A separate analytic reviewer independently checked the shifted CPU baseline, inherited resource limits, and reserve arithmetic and found no blocker. No mathematical program, model generator, solver, or proof checker was executed for this review. The independent initial-run audit is separate.

## Reviewed identity

The reviewed [recovery source](row-mass-proof-recovery.py) has SHA256 `a79a2fcf932306a542597220b86b05534050d08c1c2976dce41280761a878768`.

The source pins the following identities, all of which matched direct read-only hash inspection:

| File | SHA256 |
| --- | --- |
| `row-mass-pilot-run.json` | `60017999e783fcefd4f8982e54ab4c4047c4680c4d5d26b4c018e7b640b8b4a7` |
| `row-link-pilot-runner.py` | `f478da284d2ee060045f8903b81479af51a0dd2cb8442e34587009dc52752ebe` |
| `constructive-cayley.py` | `732e6bf0bd50854cced715d27d53d469a646d0d54335084f98f725affd62a03b` |
| `row-mass-pilot.cnf` | `5b133c8c8fb5a704d851063505efce4da88b9f83cfb85f46aa77bc3facc51118` |
| `row-mass-pilot.drat` | `e1606121f1dc9e6e3544268de18ca357b159a16e2c3208a40f932af493224d37` |

The installed checker hash is `f58f63b0f76945d4c4c9ff6e87afaf870f579e67c0f7cca589492df8fc7ebd47`, matching the retained pilot record. The recovery checks that equality before launch.

The pinned pilot reports a completed solver exit 20, a complete 13,278,986-byte trace, and an initial checker exit `-24`, corresponding to `SIGXCPU`. Its status remains `UNSAT_UNCHECKED`. The recovery explicitly requires that status, the complete-trace flag, and the censored checker return code before continuing. This review does not replace the separate audit of the original command's timing or mathematical source.

## Scope and preservation

The source creates its new result record and source snapshot with exclusive creation. It rejects an existing recovery log before the frozen wrapper opens that log. It reads the original formula and trace directly, retains the original pilot record, and performs no write to an original artifact.

Only the old wrapper's `run_native()` function is called. The imported wrapper and helper have guarded command entry points; their import does not invoke a preflight or pilot. The helper's imported literal receiver likewise has a guarded entry point. No row-mass mathematical model is loaded, and no solver invocation is reachable in the recovery's selected call path. The native invocation counters begin at zero; the selected kind is `proof_check`.

After the checker returns, every pinned input is hashed again. A mismatch raises an exception and changes the recovery status to `FAILED`; it cannot leave the result reported as a verified exclusion. The recovery records the new log hash and source snapshot hash.

## Resource guard

The lead's explicit revision raises the complete local route allowance from 16 to 26 CPU seconds solely to verify the unchanged completed proof. The source records the previously measured 12.62 complete-command CPU seconds and separates this revision from the original allocation.

The checker receives a ten-second CPU limit through both `-t 10` and `RLIMIT_CPU=(10,10)`, together with an eleven-second outer wall limit. The parent uses `RLIMIT_CPU=(1,12)`: its hard limit permits the child to set its own ten-second limit, while a caught parent soft-limit signal raises an exception and reaches the native wrapper's cleanup.

The frozen wrapper ordinarily stops when

\[
\operatorname{measuredCPU}-\operatorname{budgetStart}
+\operatorname{liveCheckerCPU}>9.5.
\]

Here `measuredCPU()` includes parent CPU and reaped child CPU. In particular, the `/bin/ps` monitor invocations are included. The recovery passes its initial parent-plus-child baseline plus two seconds, making the stopping condition an elapsed invocation-body aggregate CPU total greater than 11.5 seconds. The live checker's CPU is included separately until that child is reaped, so this offset changes the intended threshold without omitting its work.

The resulting reserve arithmetic is

\[
26-12.62-11.5=1.88
\]

CPU seconds for polling overshoot and complete-command work outside the internal measurement interval. This is the source's resource arrangement, not a report that the future invocation stayed within its allocation. The full-command external timing must establish actual aggregate compliance after execution.

The imported child guard retains the 20,000,000-byte file-size limit. The frozen wrapper monitors checker RSS plus the producer's peak RSS against 200,000,000 bytes. It runs one checker with sequential monitor subprocesses. Its finalizer kills any live checker, waits for it, and retains its return code and child measurements on every caught exit; a parent soft CPU interruption follows this same cleanup path.

## Result interpretation

The source promotes the recovery to `UNSAT_VERIFIED` only when the checker returns zero and the new log contains `s VERIFIED`, followed by unchanged-input checks. A censored or unsuccessful check remains `UNSAT_UNCHECKED`, and an exception is recorded as `FAILED`. The outer finalizer retains producer CPU, reaped child CPU, wall time, peak RSS, and an explicit statement that the measurement excludes complete-command startup and final export.

One execution of this reviewed checker-only source is ready under the revised allocation. A successful result would verify the already retained CNF and complete DRAT trace; it would add no solver result or mathematical search. Actual verification status and complete-route resource compliance require a subsequent execution review.
