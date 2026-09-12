# Crossing-sum-thirty-five anchor source review

## Decision and method

**PASS for static readiness of the prescribed preflight and single pilot.** Lacia read the complete [model](row-b35-anchor-model.py), [preflight](row-b35-anchor-preflight.py), [runner](row-b35-anchor-run.py), [allocation](row-b35-anchor-experiment.md), [manifest](row-b35-anchor-source.json), exploration entry, and [target proof](row-seven-five-six-boundary.md) with its [full review](row-seven-five-six-boundary-review.md). The complete changes from the frozen zero-anchor architecture were also read. An independent child checked the runner's resource and terminal paths; the model author's independent reviewers separately read both complete model and preflight sources and the final documentation/hash correction. No blocker remains.

Methods were source reading, hand reasoning, and metadata inspection. No reviewed source was executed or imported; no AST processing, compilation, formula generation, preflight, solver, proof checker, mathematical enumeration, receiver, or historical arithmetic replay occurred. This verdict is source readiness, not a runtime PASS, native feasibility result, or verified exclusion. Root remains the sole executor after the prescribed source freeze and commit.

## Frozen identity

| File | SHA-256 |
| --- | --- |
| [Model](row-b35-anchor-model.py) | `59fb5265924deea496996b46adf74ef025fecb094ee12fa682feb7592e5cc4d0` |
| [Preflight](row-b35-anchor-preflight.py) | `0258e8e633ed8e6537fdd2b5cc20123304be0bae6d655666826305495e8d9906` |
| [Runner](row-b35-anchor-run.py) | `0e6d051101bf84c0954fff2b3bdd15cf1c25202a8bc45808039d11d6234090ef` |
| [Manifest](row-b35-anchor-source.json) | `7af6ae8bb11c83046c05f0f334fefe4b817f381b6711f543bffa9c1aa4a9bcb4` |
| [Allocation before execution](row-b35-anchor-experiment.md) | `0858a23f98cedaaa57f92a73b5e5afd708d8b19eaf5a10ddcc9d9e7a3c08f041` |

All **191 manifest file pins** match current bytes: 170 unchanged prior pins and 21 additions. Direct model/preflight dependencies agree with the manifest. The archive list is exactly the three new programs in model/preflight/runner order. The three runtime binary hashes also match, without launching those binaries. Python's resolved path, pinned 3.14.6 version string, and hash agree with the retained runtime; CaDiCaL and DRAT-trim retain their previous identities. The seed is 6091501. The allocation hash above records its pre-execution text; a later Outcome revision must retain this historical identity at the source commit.

The actual passing prerequisite is the retained frontier preflight. Its PASS result, clean run, final resource guard, source hash, model hash, result hash, and source-manifest linkage were checked as metadata. The saved 4121-clause frontier CNF is pinned. Prior zero-anchor sources and execution records provide immutable history and architecture; they neither replace the frontier prerequisite nor trigger an old mathematical replay. Broader hand deductions remain separate from the exact union and do not silently add base clauses.

## Profile and encoding

All three targets have crossing vector `(7,5,6,6,5,6)` in order `(01,02,03,12,13,23)`. Their distinct diagonal entries give 24 placements each. T2's diagonal multiset separates its orbit; T1 and T3 are distinguished by their crossing incidence at the unique zero and count-four rows. The model rejects any repeated matrix across tags or an automorphism changing associated masses. Thus its union contains exactly 72 distinct matrices. Each permutation places both counts and masses into the fixed physical RBRB rows, without claiming seed legality is invariant under row permutations.

The original 1188-variable/4121-clause base remains separate and unmodified. External selectors occupy IDs 1189 through 1260. Each target imposes all ten counts exactly through signed lower and upper thresholds. Only the unique zero count's tautological lower bound is omitted; its upper bound remains. Every included bound must be a nonconstant allocated base literal. Nineteen binary bounds per profile give 1368 clauses, and the selector disjunction gives 1369 suffix clauses: **1260 variables and 5490 clauses** overall. Distinct exact matrices cannot simultaneously hold, so no separate at-most-one constraint is needed.

The preflight independently constructs placements by zero, other seven-endpoint, count-four, and count-three roles. T3 correctly places its count-four row at canonical role three, while T1/T2 use role two. Sorting these role assignments agrees with the model's lexicographic permutation order. It compares the entire saved base, all selector IDs, all profiles, and the complete independently specified suffix.

## Prescribed control and exact witness

The focused controls are 72 positive semantic suffix assignments, 72 all-false assignments, 5112 wrong-selector assignments, 1368 one-count shifts, and 72 formal arithmetic records. A shifted matrix retains its original selector and must violate precisely the corresponding lower or upper boundary. Diagonal shifts occur once, and zero has only its upward shift. Exactly 48 directed shifts connect T1 and T2 at original role one under the same permutation; T3 has no adjacent target. Signed threshold aliases must have consistent meanings. These are suffix controls, not legal primary fixtures or tests of whole-CNF satisfiability. The cached diagonal-sixteen record is used only for a metadata mismatch, with no old checker call.

The final masses and tag-specific normalization agree throughout model, preflight, runner reception, target proof, and allocation:

| Tag | Final old row cell masses | λ | S | W | Q | K | Margin |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| T1 | `(6,10,20,12)` | 2 | 48 | 11616 | 145 | 1693728 | 427 |
| T2 | `(36,50,130,82)` | 2 | 298 | 444616 | 895 | 398287728 | 2677 |
| T3 | `(17,21,32,46)` | 3 | 116 | 67628 | 349 | 23616324 | 4171 |

Direct hand multiplication confirms `Cw=−λ·1`. Hence `W=5S²+λS`, `Q=3S+1`, `K=15S³+3W`, and the margin is `(27λ−45)S−5`. T3's already integral final masses are not rescaled to force λ two. The preflight's full determinants `−5,−1,−3` and sorted proper-minor lists agree with the reviewed exact target record; its strict proper-minor checks are appropriate for these three targets. Failure details are retained and re-raised. Only unchanged PASS with the prescribed scope, no candidate, and a passing final resource guard admits the pilot.

## Full candidate reception

Clean SAT must supply a complete consistent assignment of all 1260 variables. The model checks every extended clause, reconstructs the canonical base from all 78 primary bits, requires exactly its 1188 variables, compares all native base values, and checks every base clause. It verifies primary pair ordering, directly reconstructs the symmetric twelve-label link, and checks all ten count words, the unit-score word, and every signed threshold against direct counts. Diagonal counts include loops once and ordinary pairs twice.

Selected selectors must equal the unique matching profile. Positive integer masses and λ, their permutation, exact `Cw`, and the generalized margin are checked. The fixed old seed is rebuilt using those final masses, all old edges are retained, and only selected old-pair/new-label triples are added with new mass one. The independent pinned receiver must verify literal legality, all 1820 four-label multisets, strict improvement, and exact Q/K/margin. The runner separately matches the received profile, tag, permutation, masses, λ, and constants. A formal positive margin or SAT status alone cannot become an accepted candidate. The positive decoder and receiver paths are statically reviewed here and are not invoked by the prescribed preflight.

## Resource and terminal contract

The allocation is separate and terminal after one attempt: **20 aggregate CPU seconds**, **200000000 memory bytes**, and **20000000 bytes per output file**, with one preflight command, one pilot command, one solver and at most one conditional checker. There is no setup, retry, automatic source revision, or expanded target. Controller limits are 4/5 CPU seconds for preflight and 2/20 for pilot. Both native children have five CPU seconds, six wall seconds, and their native five-second option.

The prior preflight body must be at most five seconds. Combined-body solver admission is at most six seconds; checker admission is at most eleven, checked after input hashing and again immediately before launch. Passing `baseline+9−prior_preflight_body` to the frozen wrapper's 9.5-second comparison implements the stated 18.5-second combined watchdog. No inherited old admission or watchdog constant remains in the active new paths. The pinned wrapper kills and reaps a live native child on caught exits.

Outputs and archives are reserved exclusively. Finalization hashes retained artifacts before the final samples, and any final resource or artifact-finalization failure overrides a stronger status. RSS is bounded by controller peak plus twice the largest reaped-child peak, covering one native child and one synchronous monitor. Outer launchers are excluded; polling is sampled. Body measurements omit interpreter/import startup and final JSON export/teardown, so root must inspect the external complete-command timers after execution and never add overlapping body intervals to them.

Clean solver exit 20 without censor or exception is required for a complete UNSAT trace. Verification additionally requires clean checker exit zero, exact `s VERIFIED`, and unchanged CNF/proof hashes. Incomplete, censored, unchecked, or rejected outcomes retain their actual unresolved or failed status. Any eventual verified UNSAT directly excludes only these 72 exact placements; a broader crossing-sum conclusion needs its separately accepted hand premises. The ordinary counterexample objective remains open. No runtime result is asserted by this review.
