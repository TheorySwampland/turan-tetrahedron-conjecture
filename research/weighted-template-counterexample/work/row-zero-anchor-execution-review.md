# Zero-endpoint anchor execution review

## Decision and scope

**PASS.** The retained prescribed preflight is PASS, and the sole pilot is **UNSAT_VERIFIED** with a complete checked proof for the union of twenty-four C1 and twenty-four C2 exact placements. There is no remaining execution, provenance, or resource-accounting blocker in this record.

Lacia read the complete [entry](../ENTRY.md), all three new programs, [static source review](row-zero-anchor-source-review.md), [allocation and final outcome](row-zero-anchor-experiment.md), source manifest, both run records, retained control metadata, command logs, timers, and complete native logs. Inspection included current file hashes and sizes, saved-record comparisons, and CNF syntax and prefix comparison. It did not import a mathematical source, regenerate or evaluate clauses, recompute target determinants or density arithmetic, enumerate links, invoke a native solver or receiver, or replay a proof. A separate bounded reviewer independently checked the retained terminal and resource records and returned PASS without edits or mathematical execution. Only this new review is written.

The native result directly excludes precisely these 48 count-matrix placements in the fixed physical RBRB seed, with equal old cell masses within each row, one new-label old-pair link, and omitted `xxi` edges. It does not by itself exclude all links with the same diagonal multisets, every zero-endpoint seven-block, or the full weighted route. Any broader three-saturated boundary conclusion requires its separate complete hand reduction. The C2 face proof was not accepted by the root before execution, as recorded in the allocation outcome; C2 remained in the unchanged union and was not retired before the run. No actual strict-density template was received. The ordinary counterexample objective remains unresolved, with best actual verified density `5/9`.

## Source and artifact provenance

Source commit `329141f96abd42db9869a62aa925ce164b454bf0` contains the three programs, 170-pin manifest, pre-execution allocation, and complete static PASS. Every changed path in that commit is inside this research unit. The programs, manifest, and static review remain byte-identical to the commit. The allocation's historical SHA-256 is `f8c78d73b075ac1f7c62717675704b22c4f45a001d72bf23c23066e57b1dfb3b`; comparison against the commit shows that only its Outcome section changed.

All **170 source/dependency pins** match current bytes. The Python, CaDiCaL, and DRAT-trim binary hashes also match the manifest and both runtime records. The Python resolved path and version string agree between those records and the manifest. No binary was launched for this review.

All **eight runtime archives** match their originals: three program copies and one manifest copy in each stage. All thirteen controller-retained output hashes and sizes match current files. Adding the two run records, two command logs, and two external timers gives exactly **nineteen runtime artifacts**. No candidate or failed-run artifact appears in the scoped artifact set.

The preflight source/dependency pins, result hash, launcher record, and pilot admission hash form a consistent chain. The preflight records no candidate and has its final guard true. The historical prerequisite remains the actually passing frontier preflight, whose PASS, result/source/manifest linkage, and final guard agree with their pinned saved records. The earlier partial-anchor architecture is not substituted for that prerequisite and was not replayed.

## Saved formula and control record

The saved CNF is 70448 bytes, with header `p cnf 1236 5034`, exactly 5034 terminated clauses, and allocated variable range through 1236. All 4121 prefix clauses are identical as lines to the pinned saved frontier base. The suffix has one disjunction listing selectors 1189 through 1236 and 912 binary bounds, arranged as nineteen bounds per selector. Each guard is the prescribed negative selector and each bound is a base literal. This inspection checks retained bytes and syntax; it neither generates a formula nor evaluates a candidate assignment. The complete threshold semantics and independent suffix specification are supplied by the frozen static review and actual prescribed preflight.

The retained controls have the prescribed counts:

| Control | Recorded count |
| --- | ---: |
| Positive semantic suffix profiles | 48 |
| All-false selectors | 48 |
| Wrong selectors | 2256 |
| One-count shifts | 912 |
| Formal arithmetic records | 48 |
| Directed C1/C2 adjacencies within those shifts | 48 |

Every stored profile index, tag, permutation, count matrix, final old row masses, and prescribed Q/K/margin agrees between preflight and pilot. The 912 stored failed-bound indices cover indices 1 through 912 exactly once, with nineteen shifts per profile. Every cross-target adjacency changes the same physical diagonal corresponding to original row three, preserves the placement, and changes C1 to C2 upward or C2 to C1 downward. There are twenty-four in each direction. Its original selected target is rejected; matching the other family does not invalidate that control.

The stored per-tag constants match the reviewed source contract. In particular, C2's sorted proper triple minors retain `(0,6,10,28)`. The singular proper face was not silently discarded by a strict-positive-minor test. The final masses remain the prescribed values and are not doubled again. The cached old-profile mismatch is explicitly metadata-only. These synthetic suffix and formal arithmetic records are not legal-primary assignments or positive decoder tests.

## Native terminal record

The solver log identifies CaDiCaL 3.0.1, requested and displayed seed **6091401**, the expected 1236-variable, 5034-clause input, closure of the **545980-byte** binary DRAT trace, `s UNSATISFIABLE`, and exit 20. The run record reports the same command, exit 20, no censor or exception, and `trace_complete=true`.

The one conditional DRAT-trim invocation reads the same CNF and proof paths. Its log reports 1236 variables, 5034 clauses, and 545980 proof bytes, followed by the exact line `s VERIFIED`. Its recorded exit is zero, without censor or exception. The current CNF and proof hashes match the pre-check input pins and final retained-output pins. Both stage guards are true and neither record has a finalization error.

The records support exactly one preflight controller command and one pilot controller command, two formula generations, one native solver, and one native proof checker. The recorded launch-attempt counts also equal one for each native program. Decoder, literal receiver, old preflight replay, and historical certificate replay counts are zero. There is no dependency setup, failed mathematical invocation, retry, or source revision during execution. The positive SAT reception branch remains statically reviewed and unexecuted. Native trailing spaces and checker carriage returns remain preserved in the raw logs.

## Resource account

| Stage | Complete command CPU | Stage body CPU | Complete command wall |
| --- | ---: | ---: | ---: |
| Preflight | 0.68 | 0.635347 | 0.72 |
| Pilot, including solver and checker | 0.29 | 0.255225 | 0.31 |
| Total | **0.97** | **0.890572** | **1.03** |

Complete CPU uses the external timers' displayed values: `(0.66+0.02)+(0.25+0.04)=0.97`, within the separate sixteen-second allocation. Pilot body CPU is `0.044298+0.210927=0.255225`, including reaped children. The narrower preflight control-only sample is 0.605028. The body, control-only, and native child intervals overlap the complete commands and are not added again.

The maximum retained mathematical-process RSS bound is **136527872 bytes**, namely controller peak `31309824` plus twice maximum reaped-child peak `52609024`, below 200000000. Preflight's corresponding bound is 34111488 bytes. This conservative sum of individual peaks covers the controller, one native child, and one synchronous `ps` monitor; it is not a simultaneous whole-launcher RSS measurement. Outer shell/time/uv processes are outside that stated memory scope. The external timer's single-process maximum is a distinct statistic and is not substituted for the process-family bound.

Body CPU excludes interpreter/import startup and final JSON export/teardown, which are covered by the external command intervals. Final CPU/RSS guard samples precede JSON export. All nineteen retained files are below the 20000000-byte per-file cap. The uv notice about `--no-sync` with `--no-project` is informational and caused no setup or failed invocation. Hand proof, metadata, editing, Git, and review work lie outside the measured mathematical command intervals and are not claimed to cost zero.

The allocation is terminal. Its unused balance authorizes neither a repeat nor an enlarged union.

## Final pin

| Artifact | SHA-256 |
| --- | --- |
| [Final allocation](row-zero-anchor-experiment.md) | `296b872e1c60e77cd7ae98a299bb5ec62c01572e346518faca01ea4747d2f76f` |
| [Source manifest](row-zero-anchor-source.json) | `22e711ccf83c99b393824ae3d016e456f835ecf3299c2a7c7511a163fff071e3` |
| [Static source review](row-zero-anchor-source-review.md) | `8389463cc0adbde310ff8f7582347974da5c3155ac7153a790557b045e51925b` |
| [Preflight result](row-zero-anchor-preflight-result.json) | `6658ed512bf8925b98cc81ceede23d7b49c58d38a02d9bc25f041d72a74cef59` |
| [Preflight run](row-zero-anchor-preflight-run.json) | `78b17d53a2f01ab8a535f715b72f0e8d9122880d90262cc36fcd00ab5a25633e` |
| [Pilot run](row-zero-anchor-pilot-run.json) | `e503d61e49d7fa332c656f4832da5859929f63d5bdf23532c4c55028161dcd7e` |
| [CNF](row-zero-anchor-pilot.cnf) | `09692848a36b5aabd0023628dbc8421d7b9505ea696bb4e60dea36ea310b47a5` |
| [Complete proof](row-zero-anchor-pilot.drat) | `f1e51f6e1dd7c4fe5a6efb5abe305cfee272436fa540e346c4b22d03c8bcb85e` |
| [Solver log](row-zero-anchor-pilot.log) | `a547b30176d8a7f08e957c6ef7cc09a9b9d780c6f0069f1e554b152a144fa867` |
| [Checker log](row-zero-anchor-pilot-check.log) | `5a5560c3547b7fd20b86e231d21bef54da84ac7ba0b74d6d1da7bcb0a2ece801` |
| [Preflight command log](row-zero-anchor-preflight-command.log) | `679b3aa495b052b53dbcff635332d051fc92da42c80689f09a79aaa793d55726` |
| [Preflight timer](row-zero-anchor-preflight.time) | `d57d99d97c6e65b0376b430c76ccca3f0e87ea8dfe6e3dddb0710e3292e7695e` |
| [Pilot command log](row-zero-anchor-pilot-command.log) | `5b23a0a4779c59a200048ae11bf891f14ed4462f70662566ffa4119bd76632fb` |
| [Pilot timer](row-zero-anchor-pilot.time) | `51c4c398cb63ed4df43b7901ab66bbba410e48cf6448c4c0a8b0c01e04c138e5` |

The source manifest pins the three programs and all retained dependencies; both archived manifest copies and all six program archives match those pins. This review is frozen after its full final read and hash, with ownership returned to the root for the scoped evidence commit. Its PASS accepts the recorded exact union exclusion and no larger research conclusion.
