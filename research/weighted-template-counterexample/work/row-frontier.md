# Diagonal-loss frontier

## Target

The [first low-diagonal theorem](row-low-diagonal.md), committed with its independent review in `3824937`, excludes every three-row diagonal pattern `(3,4,4)` on the fixed RBRB seed. Together with the earlier diagonal-four theorem and pair lemma, it proves the global improvement-necessary bound

\[
\sum_{r=0}^3a_r\le15.
\]

This continuation encodes that bound and the remaining eleven universal saturated-star implications. It retains the complete constructive scope: fixed old edges on twelve labels, arbitrary positive masses equal within each of four rows, one old-pair link, omitted outgoing repeated edges \(xxi\), and unit score \(W\le79\) after the closed score-80 boundary. The original objective is an actual ordinary tetrahedron-free family of density strictly above \(5/9\). It remains unresolved.

The separate [fifth-row proof](row-fifth-row.md), with independent review in `e09f92f`, establishes equality and legality for arbitrary homogeneous colored-row seeds and closes the diagonal-four mechanism on five rows. It introduces no new finite search or five-row implementation in this campaign.

## Encoding and completion

The [model](row-frontier-model.py) retains all 4,075 geometry clauses and all 1,188 variables. For each tuple \(1\le u_r\le5\) of sum 16, it adds the clause

\[
\bigvee_{r=0}^3\neg[a_r\ge u_r].
\]

The deficits \(5-u_r\) sum to four, giving \(\binom73=35\) clauses. A diagonal vector in the retained range violates the bound 15 exactly when it dominates one of these tuples. The eleven additional star clauses forbid three diagonals at least four, two center-to-leaf cross counts at least six, and a leaf cross count at least five. Ordered pair bounds make the premises exact; the universal star theorem forbids the conjunction. The fixed 012 center-zero clause was already present and is not duplicated.

Thus the new base has 4,121 clauses and no new variables. The bound 15 is necessary for improvement, not for legality. The new helper copies the reviewed completion core with its direct diagonal bound changed from 17 to 15 and its clause-membership and endpoint semantic checks extended. It does not delegate to an incompatible old guard. All other direct guards, monotone additions, signed cone clauses, and the two canonical endpoint audits retain their established meaning. The returned `row-completion-v1` record remains compatible with the worker/controller provenance audit.

The selected negative-triple bound ten is not imposed on every triple. It is a conditional analytical statement. No support-selector constraint or unrelated five-row condition is encoded here.

## Retained premise

The [history loader](row-frontier-history.py) reuses 256 independently verified cone theorems: 128 from the completion pilot and 128 from the geometry pilot. It calls the frozen earlier loader on a read-only view of the retained 4,075-clause prefix, then checks the next campaign's pinned source, execution audit, state, stream, ledger, initial formula, and replay. Every literal is mapped through the unchanged threshold meanings. No old support arithmetic or old model generation is repeated.

Each outer history call contains one inherited loader call. The three planned stages of use are preflight, worker, and controller, so the campaign has three outer and three inherited calls if it reaches the full pilot audit. These are provenance checks, not new certificate arithmetic.

The [worker](row-frontier-worker.py) exports the unseeded base and a separate 4,377-clause initial CNF with all 256 cached cones. The [controller](row-frontier-run.py) checks that exact initial assembly and every new certificate. New solve, completion, and cut counters start at zero. Every current-CNF check and positive reconstruction includes cached plus new cuts. A complete 384-profile cap would leave 640 retained cones and 4,761 replay clauses, without another solve after the last cut. These are planned dimensions, not a feasibility result.

## Prescribed delta control

The [preflight](row-frontier-preflight.py) generates the new formula once and checks the unchanged prefix and an independent suffix specification. Five diagonal partition shapes give the 35 minimal tuples independently of the model's product enumeration. Their triggers, every one-coordinate decrement, and the zero/all-five endpoints give 177 controls. Seven controls for each of eleven stars give 77 more. These 254 fixtures check signed threshold semantics and direct structural reasons; they make no legal-link claim.

Three cached final links must stay unchanged. A legal historical anchor with diagonal sum 16 must satisfy its old formula and prefix while failing the new CNF and initial completion guard. One genuinely new completion starts from the third completion-pilot raw link with its two historical cuts. Its first ordinary addition reaches diagonal sum 15; the next ordinary trial reaches 17 and a later loop trial reaches 16, both requiring rejection. Three canonical boundary checks verify these actual steps. Only this new final receives an independent support certificate check; a positive support is converted and retained through the exact receiver instead of being presumed safe. The old support suite and omitted-bit maximality campaign are not rerun.

## Execution allocation

Before mathematical execution, Lacia assigns this changed frontier representation forty aggregate CPU seconds, 200,000,000 bytes, one execution worker, one prescribed delta preflight, and one pilot of at most **384 new** returned SAT profiles. This cap is fixed before execution and includes no automatic continuation or retry. The stronger global diagonal bound, eleven star clauses, and reuse of 256 certified premises define a new target representation. The preceding measured per-profile costs support this bounded allocation; they do not guarantee its completion time or a global speedup.

The unit's existing `.venv-row-cone` environment is reused without installation, with its pinned Python 3.14.6, `python-sat==1.9.dev15`, `six==1.17.0`, native extension, and solver interface. Preflight controller limits remain four CPU seconds soft and five hard. Pilot controller limits are six soft and forty hard. The worker has fifteen CPU seconds and sixteen wall seconds, with a thirteen-process-CPU-second boundary between operations. The aggregate pilot watchdog is 30.5 CPU seconds. Files are limited to 20,000,000 bytes. Memory guards sample live processes and check sum-of-peak bounds; they are not instantaneous aggregate operating-system limits.

Only clean incremental UNSAT with exact audited replay equality admits the retained final proof path: one six-CPU-second CaDiCaL call while pilot consumption is at most fourteen seconds, then one eight-CPU-second DRAT check while consumption is at most twenty-two seconds. A verified exclusion needs that complete proof chain as well as every cone premise. A positive preflight candidate prevents the pilot and instead requires construction review. Failure, interruption, or the profile cap retains its actual status and authorizes no automatic rerun.

All five programs and dependencies are frozen before the first run and archived under both stage prefixes. Mathematical execution belongs to the root's sole prescribed sequence. Hand proofs, static source inspection, syntax parsing, and subsequent metadata reviews do not run the mathematical model. Complete external command timers include startup and export; their intervals overlap the nested controller/child/worker measurements and are not added to them.

## Reproduction

Use an isolated unit copy with the named outputs absent and the pinned environment available. From the repository root:

```sh
set -C
/usr/bin/time -lp env UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project --python research/weighted-template-counterexample/.venv-row-cone/bin/python research/weighted-template-counterexample/work/row-frontier-run.py preflight > research/weighted-template-counterexample/work/row-frontier-preflight-command.log 2> research/weighted-template-counterexample/work/row-frontier-preflight.time
/usr/bin/time -lp env UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project --python research/weighted-template-counterexample/.venv-row-cone/bin/python research/weighted-template-counterexample/work/row-frontier-run.py pilot > research/weighted-template-counterexample/work/row-frontier-pilot-command.log 2> research/weighted-template-counterexample/work/row-frontier-pilot.time
```

## Status

Source preparation and the explicit allocation precede execution. Actual outcomes will be appended from the retained campaign evidence. No mathematical program in this new source family has yet been executed.
