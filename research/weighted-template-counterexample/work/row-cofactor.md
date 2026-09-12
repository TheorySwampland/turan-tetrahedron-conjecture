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
