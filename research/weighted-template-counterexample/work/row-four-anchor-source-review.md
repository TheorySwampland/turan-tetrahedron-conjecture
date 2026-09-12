# Four-row anchor source review

## Decision and scope

**PASS for static source readiness of the prescribed preflight and pilot.** Lacia independently read the complete final model, preflight, runner, manifest, and allocation. This review used source reading, hand arithmetic, text editing, and file-hash metadata only. It did not execute or import a mathematical program, generate a formula, run or compile Python, enumerate mathematical cases by a program, replay an old certificate, or launch a solver or proof checker.

The source review establishes that the prescribed attempt correctly asks whether one of twelve exact row-count profiles has a legal realization in the fixed ordered RBRB seed. The formal positive margin is conditional on such a realization. This is neither an execution result nor a counterexample certificate. Verified UNSAT would exclude only those twelve profiles.

At review freeze, root is holding both execution stages pending independent review of a new hand argument that may already exclude these targets. This source-readiness PASS preserves that hold. A later execution decision would also require inspection of a complete passing prescribed preflight before the pilot.

The unit's full [ENTRY.md](../ENTRY.md) was read. The review remains within the allocated unit and does not alter a frozen source or proof. A second independent reviewer read the full new model and preflight and checked their encoding, controls, candidate reception, and arithmetic by hand; that reviewer also checked final manifest dependency coverage and reported PASS without execution or file changes.

## Frozen input

The reviewed SHA-256 values are:

| File | SHA-256 |
| --- | --- |
| [row-four-anchor-model.py](row-four-anchor-model.py) | ad80573a615c2e608ef345c89f2d839a8dac3150d0322b14b1d88d66661fb0b6 |
| [row-four-anchor-preflight.py](row-four-anchor-preflight.py) | a5d91d01849e1e82c544a3ccd33ec1916460c80508cc0b16f3a5dd4605126d74 |
| [row-four-anchor-run.py](row-four-anchor-run.py) | afb157c8b48894deb2f2c7ab5f7ea46104feae1d30c439a7e3f1f34e15a0a08f |
| [row-four-anchor-source.json](row-four-anchor-source.json) | 63fc430bce4d0593bf81aadab3b7a605e61327ff8f73df046a3c4111b3883878 |
| [row-four-anchor-experiment.md](row-four-anchor-experiment.md), before execution | 14de0dddefcdaa5b4630a23862c6a26fadaa9544985938b8d7c961bb87d642e3 |

The allocation hash pins the reviewed launch specification; that note may subsequently acquire an outcome record. The source manifest contains 99 file pins, all independently checked against the current bytes. Its three archived programs appear in the exact order model, preflight, runner. The manifest covers every direct model and preflight dependency, the imported frontier → geometry → completion → cone → cofactor/circuit/link/helper/template chain, the frozen native wrapper and helper, and the retained proof and evidence dependencies. Additional historical files are pinned without replaying their mathematical content.

The runtime is the existing Python 3.14.6 at /Users/Reiko/.local/share/uv/python/cpython-3.14.6-macos-aarch64-none/bin/python3.14, with SHA-256 58eea46bd68c84e30980ca1133d1b0efb139c878a4934a519dba0846b74069ef. The reviewed manifest also pins /opt/homebrew/bin/cadical to 601c9fa8ba5d09fd81bb00c89b3e54832f138bccc3422bd8652e8cda4d74d1fa and /Users/Reiko/.local/bin/drat-trim to f58f63b0f76945d4c4c9ff6e87afaf870f579e67c0f7cca589492df8fc7ebd47. These binary hashes were checked without launching the binaries. The runner compares the exact executable path, binary hash, and version string at admission, and rechecks each native executable before its launch. Its fixed seed is 6091207.

## Exact target and suffix

Write

\[
A=\begin{pmatrix}
2&6&6&4\\
6&4&5&6\\
6&5&4&6\\
4&6&6&3
\end{pmatrix},
\qquad
v=(3,8,8,6)^{\mathsf T},
\qquad C=5J-A.
\]

The unequal diagonal entries 2 and 3 identify their two rows. Interchanging the two diagonal-four rows fixes both the matrix and its mass vector, and this is the entire stabilizer. The 24 simultaneous row/column permutations therefore give twelve distinct profiles. The source retains the first lexicographic representative of each; the preflight reconstructs the same targets independently by assigning the physical positions of the diagonal-two and diagonal-three rows. The physical RBRB color order stays fixed. It is the target counts and associated masses that occupy different physical positions.

The model preserves the frozen 1188-variable, 4121-clause base. It allocates twelve selectors externally to the deterministic base circuit, with IDs 1189 through 1200. If the stored signed literal \(\ell_{rs,t}\) means \(A_{rs}\ge t\), the two clauses

\[
(\neg s_i\lor\ell_{rs,a}),
\qquad
(\neg s_i\lor\neg\ell_{rs,a+1})
\]

encode the exact target count \(A_{rs}=a\) whenever selector \(s_i\) holds. All ten unordered entries receive both bounds. The needed diagonal thresholds have indices at most 5 and the crossing thresholds at most 7, so each is available and nonconstant in the retained threshold interface. Negation acts on the stored signed literal, including when that literal is negative.

One clause requires at least one selector. There are \(1+12\cdot10\cdot2=241\) new clauses, hence 1200 variables and 4362 clauses in total. Distinct exact profiles cannot hold simultaneously, so an additional at-most-one selector encoding is unnecessary. The returned base clauses and its 1188-variable gate circuit remain unchanged.

The anchor's diagonal sum is 13, full unit score is 79, crossing triple sums are 17, 16, 16, and 17, and every crossing count is at most 6. Only two diagonals are four. Consequently the anchor survives the retained numerical pair, triple, diagonal-frontier, and diagonal-four star filters under each placement. These checks establish compatibility with necessary count conditions; they do not establish literal realizability.

## Prescribed preflight

The preflight is a focused check of the new suffix and exact formal controls. It generates the new formula once and compares the complete old prefix against the pinned saved 1188-variable, 4121-clause base CNF. It also checks that the old clause list and circuit variable count were not mutated. The prior frontier PASS is admitted only through its pinned source, result, run, and manifest linkage. The preflight does not call the old preflight or a historical certificate checker.

The twelve targets and the 241-clause suffix are reconstructed independently of the model's corresponding output. For each target, the source prescribes:

* One correct-selector suffix control.
* One all-selectors-false control, whose sole failure is the initial disjunction.
* Eleven wrong-selector controls, giving 132 over all targets.
* Twenty one-count perturbations, one step above and below each of the ten entries, giving 240 controls whose unique violated binary clause is the corresponding upper or lower bound.

The perturbation controls change a symmetric matrix entry correctly, without incrementing a diagonal twice. The index of the expected failed suffix clause agrees with the documented selector/entry/lower-upper ordering. The synthetic threshold assignments are checked for consistent meanings when signed literals alias. These are suffix controls only; neither positive nor negative synthetic controls claim to be complete legal primary assignments.

The preflight also checks twelve exact formal extension calculations and uses the old saved legal diagonal-sixteen anchor only as a profile-mismatch control. Its counters require zero candidate decoding, literal reception, native solver calls, proof-checker calls, historical certificate replays, and old preflight replays. Import defines functions; the prescribed work begins only when its explicit entry point is called. Failure is retained and re-raised. The runner admits the pilot only after the unchanged preflight source, result, manifest, archives, empty candidate list, invocation counts, and final resource guard all pass.

## Candidate reception and arithmetic

The model requires a complete assignment for variables 1 through 1200 and checks every extended clause. It independently evaluates the base circuit from the 78 primary inputs, requires exactly the 1188 base variables, compares all supplied native base values with that canonical assignment, and checks the base clauses again. The frozen count-building route allocates only defined gates and its constant, so no free base auxiliary assignment is omitted by this evaluation.

The decoder checks the exact list of 78 old-label pairs, reconstructs the symmetric twelve-label Boolean link, and recounts the row matrix directly. Loops contribute once and ordinary within-row pairs twice to a diagonal row count. It checks every count word, the full score word, and all 74 signed threshold meanings. The selected selector set must be precisely the unique profile matching that recounted matrix.

For a clean native SAT exit, the runner parses only witness lines, rejects contradictions and out-of-range variables, and requires all 1200 variables before invoking the model decoder. The decoder then rebuilds the old seed at the selected positive row masses and adds exactly the selected triples containing the one new label. It invokes the pinned literal template receiver on that complete object and requires validity, strict improvement, the prescribed exact values, and all 1820 four-label multisets checked. No native SAT status alone yields a candidate claim.

The arithmetic is independently verified by hand:

\[
C=\begin{pmatrix}
3&-1&-1&1\\
-1&1&0&-1\\
-1&0&1&-1\\
1&-1&-1&2
\end{pmatrix},
\qquad Cv=-\mathbf1.
\]

Eliminating the two diagonal-one coordinates leaves the Schur complement

\[
\begin{pmatrix}1&-1\\-1&0\end{pmatrix}.
\]

Thus \(\det C=-1\), \(\operatorname{adj}(C)\mathbf1=v\), and \(v^{\mathsf T}Cv=-25\). Since the sum of the four masses is 25, the link numerator is \(5\cdot25^2+25=3150\). Doubling the old cell masses gives row masses \((6,16,16,12)\), total old mass 150, old numerator \(15\cdot50^3=1875000\), and link contribution \(3\cdot4\cdot3150=37800\) after adding the new cell of mass one. Therefore

\[
Q=151,\qquad K=1912800,\qquad
9K-5Q^3=17215200-17214755=445.
\]

The same calculation applies to each simultaneous target/mass permutation. These are exact formal values until the literal receiver accepts an actual realization.

## Native result and resource admission

The prescribed route consists of one preflight and one pilot, with one solver invocation and at most one conditional proof-checker invocation. The runner contains no retry or adaptive source revision. All source archives, the CNF, candidate output, initial run record, and native output reservations use exclusive creation. The frozen wrapper subsequently overwrites only the empty native log file reserved for that invocation; the final runner record replaces its own initial reservation. Existing artifacts therefore prevent an in-place replay.

A clean UNSAT solver exit requires code 20, no censor reason, and no recorded exception. The reserved proof path is not by itself evidence of UNSAT: the strong status additionally requires a clean checker exit with code 0 and the exact output line “s VERIFIED”. CNF and proof hashes must remain unchanged across that check. A trace left incomplete, a skipped or failed check, a timeout, or failed candidate reception never produces verified exclusion or an accepted candidate.

The reviewed resource contract is 16 aggregate CPU seconds, 200000000 bytes of memory, and 20000000 bytes per output file. Preflight controller CPU limits are 2/3 seconds, pilot controller limits 2/16, and each native child receives CPU limit five seconds, wall limit six seconds, and the corresponding native five-second option. Solver launch requires combined preflight-body and pilot-body CPU at most four seconds; checker launch requires at most nine seconds, checked after input hashing and again immediately before launch.

The frozen wrapper's sampled comparison is offset by the prior preflight body so that its 9.5-second expression corresponds to a combined mathematical-body watchdog of 14.5 seconds. It kills and reaps a child on every caught exit. The final resource guard is evaluated after retained artifact hashes, includes preflight body plus controller and reaped-child CPU, and overrides a stronger status if the allocation is exceeded or finalization fails.

On the required macOS runtime, the conservative final memory expression is controller peak RSS plus twice the maximum reaped-child peak RSS. The native wrapper has at most one native worker and one synchronous ps monitor overlapping the controller, so this sum bounds that mathematical process family. It is not a measured simultaneous whole-OS peak. Live polling covers controller and native worker; the final accounting also covers the monitor. Outer shell, time, and uv launchers lie outside that explicit memory bound.

The CPU watchdog is sampled, and the body measurement omits initial interpreter/import work and final JSON export/teardown. The prescribed external time records cover the complete commands and must be audited after execution; their overlapping CPU samples must not be added to body samples. The launch commands use the existing unit interpreter through uv with no project synchronization or dependency setup, and shell noclobber preserves command logs and timers. The pilot command remains conditional on root inspection of the complete passing preflight record.

## Required interpretation after execution

No execution outcome is asserted by this review. A future accepted candidate still requires independent review of the retained complete template. A clean, resource-passing, proof-checked UNSAT result establishes only nonrealizability of the twelve exact prescribed profiles in this model. Any censored or unverified branch remains unresolved, and the ordinary-density counterexample objective remains open unless a fully received and independently reviewed construction is produced.
