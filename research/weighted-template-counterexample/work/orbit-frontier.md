# Compact orbit frontier

The single compact pilot returned UNSAT, and DRAT-trim verified its retained proof. Under the accepted finite frontier premises, this excludes every strict uniform twelve-label template under the diagonal \(C_3\) action. The known cyclic equality control shows that this fixed-action maximum is exactly \(5/9\). No strict counterexample was found, and no unrestricted upper bound follows.

This continuation replaces the previous 120-edge-variable score search by an exact structural encoding. The preceding [pilot](constructive-cayley.md) ended UNKNOWN on a 115,030-clause formula. The new model eliminates all 76 distinct-triple orbit variables and the weighted score totalizer, leaving 261 variables and 3,508 clauses. It changes the mathematical encoding rather than extending the old timeout.

## Exact reduction

Labels are \((i,x)\in\{0,1,2,3\}\times\mathbb Z_3\), and the group simultaneously increments every \(x\). The accepted [finite frontier](next-finite-branch.md), with its stated ordinary finite-bound and eleven-label premises, leaves only

\[
(A,T,K)=(51,135,963)
\]

for a strict template with this action. Since vertex degrees are constant on rows, the outgoing row degrees must be \((5,4,4,4)\), up to row order. Thus the number of outgoing two-stars is exactly

\[
S=3\left[\binom52+3\binom42\right]=84.
\]

Anti-reciprocity implies that a distinct triple supports at most one outgoing two-star. The selected distinct triples must omit these 84 triples, and \(T=135\) leaves exactly one further omission from the 220 available triples. This extra omission is invariant. Every nonfixed triple orbit has size three, so the extra omitted triple is a full row. Each full row is star-free: its invariant internal arcs are empty or a directed three-cycle.

Consequently the distinct edge set is determined exactly by the repeated arcs and the deleted full row: include every star-free distinct triple except that row. This conclusion uses the strict frontier's defect one; it is not a general saturation assumption.

Permuting the four rows commutes with the action. Normalize the unique degree-five row to row zero. The remaining row permutations send any different deleted row to row one. Therefore the exhaustive relative cases are deletion of row zero or row one. One Boolean selector \(b\) represents both cases: \(b=0\) deletes row zero and \(b=1\) deletes row one.

Conversely, an anti-reciprocal arc assignment with these degrees, one selected row deletion, and legal reconstructed distinct triples has

\[
A=51,\qquad T=220-84-1=135,\qquad K=3A+6T=963,
\]

\[
\frac{K}{12^3}=\frac{107}{192}>\frac59,
\qquad 9K-5\cdot12^3=27.
\]

Thus every satisfying assignment is an actual strict candidate, and every strict template with the prescribed action has a representative satisfying the model, conditional on the accepted finite count reduction.

## Formula

The [pure source](orbit-frontier-model.py) uses 44 arc variables \(r_{i,j,d}\), with \(d\in\mathbb Z_3\), omitting \(i=j,d=0\). The variable represents all arcs \((i,x)\to(j,x+d)\). Each row has eleven outgoing variables. Opposite arc variables satisfy 22 binary exclusion clauses.

Exact degree \(d\) on eleven variables is encoded by a negative clause for every \((d+1)\)-subset and a positive clause for every \((12-d)\)-subset. These clauses respectively prohibit too many true and too many false variables. Degree five uses 792 clauses; each degree four uses 627, giving 2,673 degree clauses without counter auxiliaries.

There are 220 orbits of rooted two-stars. Four are full-row stars requiring opposite internal arc variables, so the anti-reciprocity clauses already make them impossible. For each of the remaining 216 pairs of arc variables \(r,s\), introduce \(h\leftrightarrow(r\wedge s)\) using

\[
(\neg h\vee r),\qquad(\neg h\vee s),\qquad(h\vee\neg r\vee\neg s).
\]

This contributes 648 clauses. Rooted stars retain their centers; an unrooted triple orbit would not identify the correct conjunction.

For each of the 165 four-distinct-label orbits, add a clause containing every possible rooted star inside the quartet. If it contains full row zero, also include \(\neg b\); if it contains full row one, include \(b\). No quartet contains two full rows. A quartet is incomplete exactly when one of these stars exists or its deleted row is a face.

All four-label multiplicity patterns are accounted for. The patterns \(aaaa\) and \(aaab\) contain an absent \(aaa\) face. The pattern \(aabb\) is covered by anti-reciprocity. For \(aabc\), the decoder excludes the distinct edge whenever \(a\to b\) and \(a\to c\) both exist. The four-distinct pattern is precisely the quartet clause. Thus the formula is equivalent to the full multiset predicate after reconstruction, with the stated degree and deletion conditions.

The resulting count is

\[
44+216+1=261\text{ variables},
\qquad22+2673+648+165=3508\text{ clauses}.
\]

## Control correction

The literal cyclic equality template remains a legal \(K=960\) receiver and scoring control. Its row degrees are \((4,4,4,4)\), so the strict degree conditions reject it. Its arcs force only 72 distinct omissions, and the literal equality template has twelve additional omissions. Saturating those arcs would therefore not reproduce the equality template. This proposed positive-control error was corrected analytically before any new mathematical execution.

A positive compact-formula control instead orients the four rows transitively and each row internally as a directed three-cycle, with no additional deletion. Its row degrees are \((10,7,4,1)\), and its complete tournament has \(A=66,S=216,T=4,K=222\). This verifies the decoder and formula in a known satisfiable instance without pretending that a strict-frontier positive control is already known.

## Execution boundary

The independent source preflight is run once with a two-CPU-second limit. It checks the literal multiset reduction, exact conjunctions and row-degree clauses, and prescribed controls. The [launcher](orbit-frontier-run.py) then allows one native pilot with at most eight CPU seconds, one solver worker, and at most three CPU seconds reserved for an independent proof check. The aggregate computational allocation is twenty CPU seconds and the combined RSS boundary is 200,000,000 bytes. No longer seed campaign or ordinary finite-bound campaign is included.

Each computational invocation runs under `/usr/bin/time -lp`, with its resource output retained even if the invoked process fails. The launcher also monitors active-child CPU and RSS, uses supported native CPU and file-size limits, and always kills and waits for a surviving child in its `finally` block. A result reservation and automatic source snapshots preserve the exact model, auditor, launcher, receiver, and audit record before native execution. This host's unsupported advisory RSS limit is not called.

The external resource probe, source preflight, and native pilot are distinct recorded invocations. The pure model remains unchanged after its single successful preflight; any subsequent resource-only changes are reviewed by source comparison, without repeating the mathematical check. A SAT model must pass complete literal reception and the exact strict score. An unchecked proof or UNKNOWN yields no exclusion; a checked UNSAT proof excludes only this fixed action under the accepted frontier premises.

## Verification and result

The [independent audit](orbit-frontier-audit.json) passed in the single prescribed source preflight. It verifies the 1,365-multiset symbolic basis, 1,728 fan truth-table cases, all 2,673 degree clauses, both selector substitutions, and all sixteen high-row/deleted-row positions under the row symmetry. Four [literal control records](orbit-frontier-control.json) receive 5,460 multiset checks in each of the independent and existing receivers. The two invalid controls satisfy the exact strict score but fail quartet legality, so neither is a counterexample candidate. The [analytic review](orbit-frontier-audit.md) separately establishes the reduction and its control caveat.

The [native result](orbit-frontier-result.json) is `UNSAT_VERIFIED_FIXED_ACTION`, with one CaDiCaL 3.0.1 invocation and one DRAT-trim invocation. The [exact CNF](orbit-frontier.cnf) has 261 variables and 3,508 clauses. Its 979,599-byte [binary proof](orbit-frontier.drat) passes the [independent proof check](orbit-frontier-proof-check.log), which reports `s VERIFIED`. No second seed, branch solve, restart, or mathematical replay was used.

| Recorded invocation | Whole-process wall seconds | User CPU seconds | System CPU seconds |
| --- | ---: | ---: | ---: |
| External-time format probe | 0.00 | 0.00 | 0.00 |
| Single independent preflight | 0.12 | 0.07 | 0.01 |
| Pilot, including solver and proof checker | 0.76 | 0.72 | 0.05 |

The external time records report a computational CPU subtotal of 0.85 seconds at their displayed precision, within the twenty-second allocation. The controller separately measures 0.727864 CPU seconds for its own run and children, excluding interpreter startup, and a combined producer/child peak-RSS upper sum of 83,492,864 bytes. The differing timer scopes are retained explicitly; the external whole-process pilot time is not replaced by the shorter native-wrapper interval. Every source and audit record was copied automatically before native execution; hashes and the full invocation inventory are retained in the [ledger](orbit-frontier-ledger.json).

The fixed action is therefore closed for this uniform strict target, conditional on the accepted count frontier. The unrestricted constructive objective remains open; changing weights, group action, support, or representation requires a separate argument or search.
