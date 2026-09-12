# Large-cross anchor source review

## Decision and scope

**PASS for static source readiness of the prescribed preflight and pilot.** The complete final model, preflight, runner, allocation, source manifest, dependency coverage, runtime pins, and resource contract pass independent review. Root remains the sole executor, and the pilot additionally requires inspection of the complete passing prescribed preflight record.

Lacia read the complete [ENTRY.md](../ENTRY.md) and the complete three new programs, allocation, and final manifest. The review used source reading, hand arithmetic, metadata hashes, and edits to this note only. No mathematical program, import, compilation, AST evaluation, formula generation, preflight, native solver, proof checker, or historical arithmetic replay was executed. A second independent reviewer read the full model and preflight and checked their encoding, reception, arithmetic, and actual prior-PASS linkage by hand; that reviewer also read this note's complete draft and found its claims consistent with those sources.

This is a separately allocated realization attempt. The earlier twelve-profile anchor and its allocation were retired without executing their preflight or pilot. Their source architecture is available for comparison but supplies no passing prerequisite. The new attempt uses the actually executed frontier PASS and saved frontier base CNF.

## Frozen source

| File | SHA-256 |
| --- | --- |
| [row-large-anchor-model.py](row-large-anchor-model.py) | cdbe46e7287a0254d0789fd289aededf3929206f59c55e429632314a5786d065 |
| [row-large-anchor-preflight.py](row-large-anchor-preflight.py) | 579aa598273ae0a20f94570812fc7f7386125350375980e62fbe0d447ce04846 |
| [row-large-anchor-run.py](row-large-anchor-run.py) | bce6efe788840477b9f418f4be2ee3b74424ac7dd8b4050e2d166de2ff124516 |
| [row-large-anchor-source.json](row-large-anchor-source.json) | 208a1f00081762dd515aa0bef82400fca0a4c9c47ff4639f9cf5c77330c65ae5 |
| [row-large-anchor-experiment.md](row-large-anchor-experiment.md), before execution | 8b82b3741c24e2323b2fdaa400c35e26def284d01e287e483cf9d1e58521afcb |

The allocation hash pins the reviewed launch specification before its later outcome record. All 116 file hashes in the final manifest were independently checked against their current bytes. The three archived sources appear in the required order model, preflight, runner. Every direct model and preflight dependency is included with its required hash, as is the imported frontier → geometry → completion → cone → cofactor/circuit/link/helper/template chain and the frozen native wrapper and limits helper. Historical architecture and proof files are pinned without importing the retired anchor or replaying historical mathematics. The actual frontier run/result metadata were separately inspected and confirm their passing status and exact prerequisite linkage.

The runtime expectation is Python 3.14.6 at /Users/Reiko/.local/share/uv/python/cpython-3.14.6-macos-aarch64-none/bin/python3.14 with SHA-256 58eea46bd68c84e30980ca1133d1b0efb139c878a4934a519dba0846b74069ef. The native pins are /opt/homebrew/bin/cadical with 601c9fa8ba5d09fd81bb00c89b3e54832f138bccc3422bd8652e8cda4d74d1fa and /Users/Reiko/.local/bin/drat-trim with f58f63b0f76945d4c4c9ff6e87afaf870f579e67c0f7cca589492df8fc7ebd47. All three binary hashes were checked without launching them. The runner compares the exact resolved Python path, binary hash, and version string at admission, hashes both native binaries, and rehashes each before its launch. The final manifest's seed 6091213, allocation, archive list, dimensions, and preflight scope agree with the reviewed source and allocation.

## Exact profile encoding

The target is

\[
A=\begin{pmatrix}
3&7&5&6\\
7&0&6&5\\
5&6&3&7\\
6&5&7&1
\end{pmatrix},
\qquad v=(57,35,62,45)^{\mathsf T}.
\]

Every matrix automorphism fixes the unique diagonal-zero and diagonal-one rows. The two diagonal-three rows have different incidences, 7 and 6, to the zero row, so they cannot be exchanged. Hence all 24 simultaneous row/column permutations are distinct. The model returns them in lexicographic permutation order; the preflight reconstructs them independently by choosing the positions of the zero row, the one row, and one of the two remaining positions for the first diagonal-three row. The physical RBRB row order stays fixed while the exact count profile and its associated masses occupy each placement.

The old base remains a separate 1188-variable, 4121-clause object. New selectors 1189 through 1212 are outside its deterministic gate circuit. For a positive target count \(a\), the selector implies the stored signed threshold for count at least \(a\) and the negation of the threshold for count at least \(a+1\). The unique zero diagonal needs only the latter bound, namely count less than one: nonnegativity is already intrinsic to its unsigned count word. No threshold indexed zero is accessed.

Thus each profile contributes nineteen binary bounds. One disjunction requires at least one profile, giving \(24\cdot19+1=457\) added clauses and final dimensions 1212 variables, 4578 clauses. All used bounds are allocated, nonconstant base literals; crossing count seven uses upper threshold eight, which is available. Signed literal polarity is handled correctly. Exact distinct profiles are mutually incompatible, so an additional at-most-one encoding is unnecessary.

The anchor has diagonal sum seven and full unit score 79. All four crossing-triple sums equal eighteen. Endpoint pair bounds hold, and the two count-seven edges have endpoint diagonal sums three and four, meeting the retained joint-pair condition. No diagonal-four star premise holds. These are necessary-count compatibility checks, not an assertion of a legal primary assignment.

## Focused preflight

The prescribed preflight checks source hashes and admits the old frontier prerequisite only through its pinned run, result, source manifest, model source, and final resource guard. It generates the new formula once, compares the entire old prefix with the saved 1188/4121 frontier CNF, and checks that the base clauses and circuit variable count remain unchanged. It does not call the old frontier preflight or the unexecuted earlier anchor preflight.

It independently reconstructs all 24 targets, their vectors and permutations, the selector IDs, and the entire 457-clause suffix. Its separate boundary-index table records the nineteen actual lower/upper bounds per profile, including only the upward perturbation at the zero diagonal. The prescribed controls comprise:

* 24 correct-selector semantic suffix assignments.
* 24 all-selectors-false controls, each failing only the disjunction.
* \(24\cdot23=552\) wrong-selector controls.
* \(24\cdot19=456\) one-count perturbations, each failing exactly the corresponding recorded lower or upper bound.
* 24 formal arithmetic controls, including full determinant, all six pair minors, all four triple minors, the exact negative vector, and the extension constants.
* One metadata-only mismatch against the old saved legal diagonal-sixteen profile.

The perturbation updates preserve symmetry and do not double-increment a diagonal. No negative count is tested at the zero diagonal. Synthetic threshold values are checked for consistency when signed literals share an underlying variable. These controls concern the suffix alone and make no legal-primary or full-CNF satisfiability claim.

The preflight retains failure details and re-raises errors. Its prescribed counters require zero candidate reception, literal verification, native calls, historical certificate replays, and old preflight replays. The pilot is admitted only after the new preflight's complete PASS, source/result/manifest linkage, archives, empty candidate list, counts, and final resource guard are checked.

## Full candidate reception

A native SAT result is processed only after a clean solver exit. The runner parses witness lines, rejects contradictory or out-of-range literals, and requires all 1212 variables. The model then checks every extended CNF clause. From the first 78 primary values it independently evaluates the deterministic base circuit, requires exactly the 1188 base variables, compares every native base value with its canonical value, and checks the base clauses.

The decoder verifies the exact order of the 78 unordered old-label pairs and reconstructs the full symmetric twelve-label Boolean link. It directly recounts each row block, counting loops once and ordinary within-row pairs twice on the diagonal. It verifies all ten count words, the full score word, and all 74 signed threshold meanings. The selected selectors must identify precisely the unique profile equal to this recounted matrix. Its associated vector must satisfy \((5J-A)v=-\mathbf1\).

The candidate uses the fixed RBRB seed at twice those row masses, retains every old edge, adds the new label of mass one, and adds precisely the selected old-pair/new-label triples. The pinned literal template receiver checks the complete resulting object, including all 1820 four-label multisets and exact density. Both the model and runner require \(Q=1195\), \(K=948050328\), strict margin 3577, validity, and strict improvement. A native SAT status alone cannot produce an accepted candidate.

## Independent arithmetic

Direct multiplication gives

\[
C=5J-A=
\begin{pmatrix}
2&-2&0&-1\\
-2&5&-1&0\\
0&-1&2&-2\\
-1&0&-2&4
\end{pmatrix},
\qquad Cv=-\mathbf1.
\]

Eliminating coordinates 0 and 2, whose block is \(2I_2\), leaves the Schur complement

\[
\begin{pmatrix}5/2&-2\\-2&3/2\end{pmatrix}.
\]

Its determinant is \(-1/4\), so \(\det C=-1\) and \(\operatorname{adj}(C)\mathbf1=v\). In pair order 01, 02, 03, 12, 13, 23 the principal determinants are \(6,4,7,9,20,4\). In triple order 012, 013, 023, 123 they are \(10,19,6,16\). Together with positive diagonals these establish positive definiteness of every proper principal.

The mass sum is 199, \(v^{\mathsf T}Cv=-199\), and \(W(v)=5\cdot199^2+199=198204\). Doubling the old cell masses gives row masses \((114,70,124,90)\), repeated across three columns, and row-mass sum 398. Therefore

\[
Q=3\cdot398+1=1195,
\qquad
K=15\cdot398^3+12\cdot198204
=945671880+2378448=948050328.
\]

Finally,

\[
9K-5Q^3=8532452952-8532449375=3577.
\]

These hand calculations agree with the source's prescribed formal controls. Every permutation preserves them. They remain conditional construction data until an actual realization passes complete literal reception.

## Runner and resource contract

The complete runner was read independently and its text changes from the previously reviewed source were inspected. Changes concern the new source and archive names, seed 6091213, 24 profiles/selectors, dimensions 1212/4578, and the new exact \(Q,K,\) margin. Admission, resource accounting, exclusive creation, clean-status interpretation, and failure handling are unchanged.

One preflight and one pilot are allocated, with one CaDiCaL call and at most one conditional DRAT-trim call, without a retry or automatic revision. Source archives, CNF, initial run record, candidate file, and native output reservations use exclusive creation. The native wrapper subsequently writes only its reserved log; the runner's final record replaces its own initial reservation. A preexisting output prevents an in-place replay.

The allocation is 16 aggregate CPU seconds, 200000000 bytes of memory, and 20000000 bytes per output file. Preflight controller CPU limits are 2/3 seconds; pilot controller limits are 2/16. Each native child receives CPU limit five seconds, wall limit six seconds, and the relevant native five-second option. Solver admission requires combined preflight-body and pilot CPU at most four seconds. Checker admission requires at most nine seconds after hashing inputs and again immediately before launch.

The frozen native wrapper kills and reaps a child on every caught exit. Offsetting its 9.5-second sampled comparison by the prior preflight body yields a combined mathematical-body watchdog of 14.5 seconds. After final artifact hashing, the final guard includes preflight body plus controller and reaped-child CPU; an exceeded allocation or finalization failure overrides any stronger status.

The final macOS memory bound is controller peak RSS plus twice the maximum reaped-child peak RSS. At most one native child and one synchronous ps monitor overlap the controller, so this sum bounds that explicit mathematical process family. Live polling covers controller and native child; final accounting also covers the monitor. This is a conservative sum of peaks, not a simultaneous OS measurement, and excludes outer launchers.

Initial interpreter/import work and final JSON export/teardown lie outside body CPU samples. External time records cover the complete commands and must be inspected after execution. Their overlapping CPU samples must not be added to the body samples. The launch specification uses the existing unit Python through uv with no project synchronization or dependency setup; shell noclobber preserves command logs and timers.

Clean solver UNSAT requires exit code 20 with no censor or exception. The reserved proof file alone is not a certificate: verified exclusion additionally requires a clean checker exit code zero, the exact line “s VERIFIED”, and unchanged CNF/proof hashes across checking. Timeout, incomplete proof, skipped or failed checking, failed reception, or a final resource failure never establishes a verified exclusion or accepted candidate.

## Interpretation

This source review asserts no mathematical execution outcome. Root alone may execute after final source freeze and full static PASS, and the pilot additionally requires inspection of the complete passing prescribed preflight record. A future accepted template requires an independent candidate review. Verified UNSAT would exclude only the 24 exact target placements in the fixed seed. All censored or unverified branches remain unresolved.
