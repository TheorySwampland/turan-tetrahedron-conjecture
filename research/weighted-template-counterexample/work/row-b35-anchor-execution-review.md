# Crossing-sum-thirty-five anchor execution review

## Decision

**PASS for the recorded exclusion of the 72 exact T1/T2/T3 placements.** The sole preflight passed its prescribed controls, and the sole native attempt ended `UNSAT_VERIFIED`: uncensored CaDiCaL exit 20, followed by uncensored DRAT-trim exit zero and the exact `s VERIFIED` terminal. The saved formula has 1260 variables and 5490 clauses; the retained complete proof has 545732 bytes. The recorded complete command CPU, memory upper bound, and file sizes satisfy the fresh allocation.

This is an independent audit of the stored execution, source contract, and artifact identities. It does not replay the proof or run mathematical code. The native result excludes this finite union. Closing the entire crossing-sum-thirty-five stratum additionally uses the separately reviewed complete hand reductions and the other crossing-pattern exclusions. No ordinary counterexample is certified here.

## Method and frozen source

The reviewer read the unit's `ENTRY.md` in full, the complete [allocation](row-b35-anchor-experiment.md), the complete [static source review](row-b35-anchor-source-review.md), and the three frozen programs as text. The reviewer inspected both complete run records, every saved formal arithmetic and shift control, every pilot profile, both complete native logs, both command logs and external timers, the saved CNF header and complete suffix, and source and runtime metadata. An independent second reader separately audited the allocation, static review, native terminals, timers, and resource accounting. Neither reviewer imported a mathematical source, generated a formula, invoked a solver or checker, or replayed a historical suite.

Source commit `8ef85b6` contains the three programs, manifest, pre-execution allocation, and independent static PASS. A current comparison with that commit finds no change in the programs, manifest, or static review. The allocation subsequently acquired only its Outcome section. Its pre-execution SHA-256 was `0858a23f98cedaaa57f92a73b5e5afd708d8b19eaf5a10ddcc9d9e7a3c08f041`; its completed Outcome version is `1106a43842e9ecc9b5bf9a0d14ba55befdfd6ed0ae98ba5abc1b7abf760f2da6`.

| Frozen object | SHA-256 |
| --- | --- |
| [Model](row-b35-anchor-model.py) | `59fb5265924deea496996b46adf74ef025fecb094ee12fa682feb7592e5cc4d0` |
| [Preflight](row-b35-anchor-preflight.py) | `0258e8e633ed8e6537fdd2b5cc20123304be0bae6d655666826305495e8d9906` |
| [Controller](row-b35-anchor-run.py) | `0e6d051101bf84c0954fff2b3bdd15cf1c25202a8bc45808039d11d6234090ef` |
| [191-pin manifest](row-b35-anchor-source.json) | `7af6ae8bb11c83046c05f0f334fefe4b817f381b6711f543bffa9c1aa4a9bcb4` |
| [Full static review](row-b35-anchor-source-review.md) | `3d45efb1f634c595e41adf9361df64b015dd0e3dbb528f58a3f81ff3cde78c51` |

All 191 manifest file pins were independently checked against current bytes, including a check after execution. Both stages retained byte-identical copies of all three programs and the manifest, giving eight archives. The interpreter and native executables were independently hashed as files, without launching them:

| Runtime | SHA-256 |
| --- | --- |
| Python 3.14.6, `/Users/Reiko/.local/share/uv/python/cpython-3.14.6-macos-aarch64-none/bin/python3.14` | `58eea46bd68c84e30980ca1133d1b0efb139c878a4934a519dba0846b74069ef` |
| `/opt/homebrew/bin/cadical` | `601c9fa8ba5d09fd81bb00c89b3e54832f138bccc3422bd8652e8cda4d74d1fa` |
| `/Users/Reiko/.local/bin/drat-trim` | `f58f63b0f76945d4c4c9ff6e87afaf870f579e67c0f7cca589492df8fc7ebd47` |

The prerequisite is the actual passing frontier: its stored preflight result and run record both say PASS, their final guards pass, and their result/source/model links agree with the pins. The frontier result is `6de72bb0f559a7d8b57cbeada2a1a2d344853a1ff93bd28f7a4d1b044e1820b0`; its run record is `b99550202702322a67e588eefadcb116d498def6f19607cb6365173044c00e45`. This check establishes the retained prerequisite rather than treating an old unexecuted anchor source as a passing preflight. No older mathematics was replayed.

## Exact formula and control record

The fixed physical seed is RBRB, with its original twelve labels and all old edges retained. New link counts have crossing vector `(7,5,6,6,5,6)` in order `(01,02,03,12,13,23)`. New-label mass is one, old masses are constant within each row, and all `xxi` are omitted. The target masses below are final cell masses. In particular, T3 uses λ three without another scaling.

| Tag | Diagonal | Final old row cell masses | λ in `Cw=−λ·1` | Placements | Q | K | Margin |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| T1 | `(0,2,4,3)` | `(6,10,20,12)` | 2 | 24 | 145 | 1693728 | 427 |
| T2 | `(0,1,4,3)` | `(36,50,130,82)` | 2 | 24 | 895 | 398287728 | 2677 |
| T3 | `(0,2,3,4)` | `(17,21,32,46)` | 3 | 24 | 349 | 23616324 | 4171 |

Every simultaneous physical placement is included. The stored 72 formal arithmetic records match the pilot's 72 profiles exactly in tag, permutation, matrix, final weights, λ, and expected Q/K/margin. Their determinant and proper-minor records agree with the frozen [complete hand reduction](row-seven-five-six-boundary.md) and its [independent review](row-seven-five-six-boundary-review.md). This is a comparison of recorded exact values with the reviewed contract; it is not a fresh arithmetic run.

The unchanged frontier base has 1188 variables and 4121 clauses. The complete saved new CNF prefix of 4121 clauses is byte-identical to the complete saved frontier base body, whose file hash is `8021e3ebb2da4691dbca6d5f93b8d78574bce65f3458b37e12c82b259f565d8c`. There are 72 additional selectors, numbered 1189 through 1260. The complete suffix consists of one disjunction of these selectors and nineteen signed exact-count bounds per selector, hence 1369 clauses. Only each target's tautological zero lower bound is omitted. The actual header is `p cnf 1260 5490`, and the file contains 5490 clause lines. No new hand theorem was inserted as a base clause.

| Recorded control | Required and reported count | Audit |
| --- | ---: | --- |
| Positive suffix | 72 | All profile indices 0–71 retained |
| All selectors false | 72 | Passing aggregate record; source construction reviewed |
| Wrong selector | 5112 | Passing aggregate record; all 72×71 ordered alternatives specified in source |
| One-count shift | 1368 | Every saved record inspected; nineteen per profile |
| Formal exact arithmetic | 72 | Every record inspected and matched to pilot profile metadata |
| Directed cross-profile adjacency | 48 | Every saved record inspected; only paired T1/T2 placements |

Each saved one-count shift fails precisely its original selector boundary, with failed-boundary indices covering 1–1368. A zero entry has only its upward shift; the other nine entries have both shifts. The 48 directed adjacencies consist of T1→T2 at the differing original row-one diagonal with delta −1 and the reverse with delta +1, preserving the permutation. No T3 adjacency occurs. These controls distinguish rejection by the original selector from membership in the whole union; the 48 adjacent shifts may match the paired target. The controls are semantic suffix fixtures and do not assert legal primary links.

The preflight records one formula, zero native calls, zero proof checks, zero decoder calls, zero literal inspections, and zero historical or old-preflight replays. Its cached prior profile is explicitly metadata-only and does not match a new target; its certificate was not replayed. The full control report has PASS, no strict candidate, and a passing final guard. The root reports reading the complete clean preflight and full control report before starting the pilot, as required by the allocation.

## Native terminal and retained artifact

The pilot invoked CaDiCaL once with seed 6091501 and native `-t 5`, against the retained new CNF and proof paths. The complete log reports the expected dimensions, `s UNSATISFIABLE`, closed binary DRAT output of 545732 bytes, and exit 20. The run record marks the trace complete and has no censor or exception.

The one checker invocation used exactly that unchanged CNF and proof, with `-t 5`. Its complete log reports parsing 1260 variables and 5490 clauses, reading 545732 proof bytes, detecting the empty clause, and backward proof checking. It reports 1816 input clauses in the core, 5473 proof lemmas in the core, and zero RAT lemmas in the core. Its terminal is the exact `s VERIFIED` line, and the run record reports exit zero without censor or exception. The carriage-return formatting in the log does not change the exact terminal under the controller's text line reading. Both external command logs report their intended terminal and both complete commands exited zero.

All nineteen runtime artifacts were independently hashed and sized. The thirteen artifacts listed inside the two run records agree with their recorded hashes, and both run-record hashes agree with their downstream links. The eight source archives match the frozen identities above. The remaining eleven runtime artifacts are:

| File after prefix `row-b35-anchor-` | Bytes | SHA-256 |
| --- | ---: | --- |
| `preflight-command.log` | 121 | `0ffcf2e378e1ee005e3f76e3cc8859baef1f6b3ff5602d717bbc4e237b8133ee` |
| `preflight-result.json` | 260643 | `8bba45cdcf901a1f37b65a3c9adcb28113995400db5329394eef97d5e5ac7071` |
| `preflight-run.json` | 4401 | `65d81c79efc98aff64ff0fdb265ceca07f680a654b65494d6951f7bf01b85c60` |
| `preflight.time` | 823 | `0f84d282e03489049343321537a1663209606e90a30e23984ebbcc7bc3c5d090` |
| `pilot-check.log` | 453 | `4234bc1d918aa46ae856ce0096070e6142599b01e2ec594c1477b1b6f173643c` |
| `pilot-command.log` | 131 | `8160c13813495d48bd79dc2de52856005f9e3d0ef20867bbc39e0b04635d028b` |
| `pilot-run.json` | 52765 | `6e2305375ecd8535845c0fcea9d9a25e6c0b643f5ff0090b3009d9fa50ed3bcf` |
| `pilot.cnf` | 76712 | `9b4a9d96f82bc3135dd42461c1eb364b52bc5147b7578d36b25e91fb74830535` |
| `pilot.drat` | 545732 | `85ec4bfa454662e1a59897ce1c5c2457a9f44ccfa1c77198f6803818d6a0d069` |
| `pilot.log` | 11127 | `3478b377dfb7cd02386be00de32570d44a0f232707d1674c900dbab4495eca5f` |
| `pilot.time` | 823 | `8533614d7be01d630072150c091456cc8e065810a9b57ca152f533798b8e3bec` |

The archive sizes per stage are 13594 bytes for the model, 18983 for preflight, 22817 for the controller, and 21742 for the manifest. No candidate artifact exists in this attempt. The proof is the largest retained output and remains below the 20000000-byte per-file cap.

## Resource and stop audit

The allocation is fresh: 20 aggregate CPU seconds, 200000000 memory bytes, and 20000000 bytes per output, with no unused allowance inherited from an earlier attempt. Both prescribed commands ran sequentially, with no setup, mathematical failure, retry, or source revision after execution began.

| Complete command | User CPU | System CPU | CPU sum | Wall |
| --- | ---: | ---: | ---: | ---: |
| Preflight | 1.90 | 0.06 | 1.96 | 2.16 |
| Pilot including native children | 0.28 | 0.07 | 0.35 | 0.42 |
| Sum at displayed precision | 2.18 | 0.13 | **2.31** | **2.58** |

The 2.58-second figure is the sum of complete command wall times; it excludes the intervening root inspection and is not elapsed time for the entire workflow. The overlapping body measurements are 1.900228 seconds for preflight and `0.059787+0.231135=0.290922` for the pilot, giving 2.19115 seconds combined. The reaped pilot child total is `0.138695+0.09244=0.231135`. These body samples are not added to the external complete-command times. The preflight control report's internal pre-export sample also overlaps its enclosing preflight body.

The combined body samples before the solver and checker are 1.945379 and 2.0923 seconds, below their six- and eleven-second admission ceilings. The final combined sample is 2.19115 seconds. The frozen wrapper's offset implements the allocated 18.5-second combined-body watchdog; the preflight body is below five seconds. The prescribed controller and child limits, including each native child's five CPU seconds, six wall seconds, and native five-second option, are present in the reviewed source and recorded execution. Native elapsed walls are 0.156265042 and 0.101044417 seconds. Every final guard passes; no finalization error or guard downgrade is recorded.

The maximum recorded mathematical-process RSS upper bound is

\[
32538624+2\cdot52592640=137723904<200000000.
\]

It conservatively adds the controller peak and twice the largest reaped-child peak to cover one native process and one synchronous `ps` monitor. It is not a simultaneous RSS observation and excludes the outer shell, `time`, and `uv` launchers. The preflight controller peak is 34439168 bytes with no children. The external `time` maxima, 34504704 and 52592640 bytes, are not substituted for a family aggregate. The watchdog is sampled rather than a hard aggregate CPU limit, and final JSON export and teardown occur after the last body guard; the complete-command timers include those intervals.

Both timer files retain the routine uv notice that `--no-sync` has no effect alongside `--no-project`; neither contains a setup or execution failure. Hand reasoning, editing, metadata checks, Git, root inspection, and this review fall outside the mathematical command intervals and are not asserted to consume zero resources.

Exactly two formulas, one solver, and one checker ran. No decoder or literal receiver ran on this UNSAT branch, so the conditional SAT reception path contributes no exercised candidate validation. Its complete native-variable, canonical-base, count, profile, and 1820-multiset requirements remain covered by static review only. This allocation is terminal and authorizes no retry or expansion. The ordinary counterexample objective remains open; the best actual verified density remains `5/9`.
