# Crossing-sum-thirty-four boundary allocation

## Decision before execution

The preceding seventy-two-placement allocation is terminal. This fresh attempt addresses a complete new aggregate boundary, with no allowance carried forward. The [twelve-pattern proof](row-crossing-34-seven.md) and [single-seven proof](row-crossing-34-single-seven.md), each with a complete independent review, exclude every improving count-seven case at crossing sum thirty-four. The [remaining formal classification](row-crossing-34-low.md) leaves 26 normalized negative matrices with every crossing at most six. Two are exactly the previously excluded A0 and A1 targets, including all their 24 physical placements. The present target is the other **24 normalized types and 468 distinct physical matrix placements**.

The fixed old seed is the twelve-label ordered RBRB template, with all its old edges retained and equal masses within each row. One new label is added through old-pair edges, and every repeated-new-label/old-label edge `xxi` is omitted. Formal index permutations assign target counts to the four ordered physical rows; the seed itself is never permuted.

| Family | Crossing vector in order `01,02,03,12,13,23` | Normalized types | Physical placements | Placements with a zero internal count |
| --- | --- | ---: | ---: | ---: |
| One block four | `(6,6,6,6,6,4)` | 7 | 108 | 36 |
| Two adjacent blocks five | `(6,6,6,5,5,6)` | 13 | 264 | 108 |
| Two disjoint blocks five, beyond A0/A1 | `(5,6,6,6,6,5)` | 4 | 96 | 24 |
| Total | | 24 | 468 | 168 |

All six normalized types with a singular all-six internal-333 proper face remain in this union, accounting for 72 placements. Proper triple determinants may equal zero. Their explicit negative extension direction is retained; a positive-definite-proper-face restriction would omit part of the boundary.

No new hand implication is added as an unreviewed clause. Native UNSAT would exclude only these 468 exact matrices. A stronger crossing bound would additionally require the complete reviewed sum-thirty-four classification, both seven-block proofs, the retained A0/A1 exclusion, and the preceding crossing-sum-thirty-five report. Neither formal negative matrices nor failed finite search are counterexample certificates.

At preparation time, this batch has used hand reasoning, source reading, editing, and metadata only. No mathematical program, import, AST processing, compilation, enumeration program, formula generation, preflight, native call, or historical replay has run. Only the root may execute after the final three new programs, manifest, this allocation, and complete independent static PASS have been frozen and committed.

## Encoding and conditional witness

The actually preflighted frontier base remains unchanged at 1188 variables and 4121 clauses. The model adds selectors 1189 through 1656. Each implies all ten target counts exactly, using the retained signed threshold for `count >= k` and the negation of `count >= k+1`. Only a zero lower bound is tautological and omitted. There are 9192 nonconstant binary bounds and one selector disjunction, giving **1656 variables and 13314 clauses**. Distinct exact matrices cannot both hold, so no additional at-most-one constraint is needed.

The primary classification provides a strictly positive integer direction w for each type. Write `C=5J-A`, `d=-wᵀCw>0`, and `S=sum(w)`. The deterministic scale

\[
L=\left\lfloor\frac{45S+5}{27d}\right\rfloor+1
\]

gives `27Ld>45S+5`. Assign old row cell masses `Lw`, repeated in the row's three cells, and new-label mass one. For an actual legal realization, its exact margin is

\[
9K-5Q^3=27L^2d-45LS-5>0.
\]

Indeed the right side is greater than `5L-5`, which is nonnegative. The conditional values are `Q=3LS+1` and `K=15(LS)^3+3L²wᵀAw`. This convention does not assume `Cw` is a constant vector. Each target's automorphisms must preserve its associated masses.

SAT reception must check every native variable and clause, the canonical original base, direct counts of the 78 primary old pairs, every threshold and unit score, and the unique exact profile with its permutation and masses. The independent literal receiver must then check all 1820 four-label multisets and the exact positive margin. A candidate remains subject to independent full review before any counterexample claim.

## Focused preflight

The single preflight constructs physical profiles independently by the exceptional-edge, pendant, and matching roles. It compares the complete saved frontier prefix and the entire new suffix against that independent specification. It checks all 468 positive suffix profiles, 468 all-false selector controls, 9192 one-count shifts, and 218556 ordered wrong-selector choices. Every wrong choice must exhibit a differing entry and a false selected consequent.

The complete suffix topology is checked once. With one selected profile, all inactive implications have false antecedents; therefore positive and shifted controls need to evaluate only that profile's nineteen or twenty consequents. Wrong selectors use a directly false consequent instead of repeatedly scanning the full formula. Compact control summaries retain the complete counts and failure checks. These are semantic suffix controls, not legal primary fixtures.

Exact integer and rational arithmetic checks cover every normalized type and its physical placements, including all proper principal minors, the six singular types, positive raw directions, the scale, and the full margin. No historical mathematical suite, old certificate, cached cone, or native solver is invoked by this preflight.

After the root reads the complete clean, resource-passing preflight and its control report, the sole pilot may generate its formula and call CaDiCaL once. A clean UNSAT result and complete proof permit one DRAT-trim call. Clean checker exit and the exact `s VERIFIED` terminal, with unchanged proof and CNF, establish the finite union exclusion.

## Resource and stop

The attempt receives **20 aggregate CPU seconds**, **200000000 memory bytes**, and **20000000 bytes per output file**. It permits one preflight command, one pilot command, one solver, and at most one conditional proof checker, sequentially. SAT permits one candidate reception inside the same pilot and resource allowance. There is no dependency setup, retry, repeated mathematical control, or automatic source revision after execution begins. Every failure, incomplete proof, rejected candidate, or censored result is retained.

Use the existing `.venv-row-cone` Python 3.14.6 runtime and pinned native binaries. The fresh seed is 6091601. Preflight controller CPU soft/hard limits are 4/5 seconds, and pilot limits are 2/20. Each native child has five CPU seconds, six wall seconds, and its native five-second option. Combined-body admission is at most six seconds for the solver and eleven for the checker. The retained wrapper's 9.5-second comparison, supplied with `baseline+9-prior_preflight_body`, gives an 18.5-second combined-body watchdog. The preflight body must stay at or below five seconds.

Complete external `/usr/bin/time -lp` measurements include startup and export omitted by body samples. The intervals overlap; do not add them. The conservative RSS bound is the controller peak plus twice the largest reaped-child peak, covering one native child and one synchronous `ps` monitor, with outer shell/time/uv launchers outside that explicit scope. The aggregate watchdog is sampled. Final export follows the final guard. Sources and outputs use exclusive creation.

The manifest pins the new programs, directly used runtime sources, actual passing frontier prerequisites, and the mathematical reduction and accepted result records. It need not reproduce the historical reports' entire transitive pin lists. Historical evidence remains immutable and is not replayed.

## Prescribed command

Execute the two commands separately from the repository root, with complete inspection of the first stage before the second. Existing output files prohibit replay.

```sh
set -C
/usr/bin/time -lp env UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project --no-sync --python research/weighted-template-counterexample/.venv-row-cone/bin/python research/weighted-template-counterexample/work/row-b34-boundary-run.py preflight > research/weighted-template-counterexample/work/row-b34-boundary-preflight-command.log 2> research/weighted-template-counterexample/work/row-b34-boundary-preflight.time
/usr/bin/time -lp env UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project --no-sync --python research/weighted-template-counterexample/.venv-row-cone/bin/python research/weighted-template-counterexample/work/row-b34-boundary-run.py pilot > research/weighted-template-counterexample/work/row-b34-boundary-pilot-command.log 2> research/weighted-template-counterexample/work/row-b34-boundary-pilot.time
```

## Outcome

The sources, manifest, allocation, and complete independent static PASS were frozen in commit `2d3ac8e`. The allocation at that commit has SHA-256 `bf9ecf093ea8fbb4d2db28afb0a37d5a83315c8bb953d158d48769cbe1573643`; only this Outcome section changed afterward.

The root executed exactly one preflight, read its complete resource-passing PASS report and controls, and then executed exactly one pilot. The result is **UNSAT_VERIFIED** for all 468 exact matrices, including the 72 singular-face placements. CaDiCaL exited cleanly with code 20; DRAT-trim exited cleanly with code 0 and the exact terminal `s VERIFIED`. There was no censor or exception. The complete 2996724-byte proof has SHA-256 `c17f83a2541d258f8832f291c032cad36f99296468ed319687785118c3965de7`; the 184269-byte CNF has SHA-256 `4106bd38d24cb016427f3dba75dda9aad4ff0262bff527ffe284a413ffdd76cb`.

The preserved external command timers report preflight CPU/wall of `0.32/0.34` seconds and pilot CPU/wall of `0.83/0.83` seconds, totaling **1.15 CPU seconds and 1.17 wall seconds** at displayed precision. The overlapping body samples total `1.074523` CPU seconds and are not added. The scoped conservative RSS upper bound is `150355968` bytes, from controller peak `34455552` plus twice the largest reaped-child peak `57950208`. This covers the controller, one native child, and one synchronous monitor; outer launchers remain outside that scope. Both final resource guards pass, and every file is below the per-file cap.

Nineteen runtime artifacts are retained, including six program archives and two manifest archives. There were two controller commands, two formula generations, one solver, and one checker. No dependency setup, failed mathematical invocation, retry, source revision, historical replay, candidate decoder, or literal receiver occurred. Candidate reception was statically reviewed but not exercised. The [independent execution review](row-b34-boundary-execution-review.md) records acceptance of this evidence.

This allocation is terminal and carries no unused balance forward. The finite exclusion contributes to the complete boundary deduction only with the separate accepted mathematical and historical premises. No counterexample was found; the best actual verified limiting density remains `5/9`.
