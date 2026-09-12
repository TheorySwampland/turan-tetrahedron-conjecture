# Row mass report

## Result

The counterexample goal remains unresolved. No ordinary simple tetrahedron-free construction with limiting density greater than \(5/9\) was found, and the best actual verified limiting density remains exactly \(5/9\).

The new constructive route changes the old row masses of the fixed twelve-label red/blue/red/blue equality seed, then adds an arbitrary old-pair link for one new label. A complete checked SAT certificate and a separate analytic argument now show that every such link with score 80 at unit old weights is nonimproving for arbitrary positive row masses and every positive new weight, when outgoing new-label repeated edges are omitted. This changes the old weights and is distinct from the [preceding fixed-weight paired theorem](paired-link-report.md).

The remaining weighted link problem has an exact five-support cofactor representation. A satisfying legal link would directly produce integer row masses and a strict rational counterexample, without choosing a weight grid. That representation is proved and independently reviewed; no implementation or satisfying link for its remaining lower-score case is claimed.

## Exact experiment

Let \(A\) be the symmetric four-row matrix of selected ordered old-pair counts. If row \(r\) has common cell mass \(z_r\), put \(S=\sum_rz_r\). The old seed has \(Q_0=3S,K_0=15S^3\), and the link score is \(W(z)=z^TAz\).

At unit old weights, a score-80 link has four row sums \(h_r\) totaling 80. A row sum at least 21 would give a strict positive deformation. Set that row mass to five, the other masses to four, multiply all old weights by ten, and add a weight-one new label. A legal witness would have \(Q=511,K\ge74129400\), and margin \(9K-5Q^3\ge445\). These are conditional target values, not an actual certificate.

The [model and execution note](../work/row-mass.md) records the complete 78-variable link relation and 184 legality clauses, the existing score threshold, and four guarded row alternatives. No ordinary finite-count cut or unproved row symmetry enters the CNF. Its prescribed preflight passed four clone matrix checks, 32 clone selector/threshold checks, 24 synthetic guarded-row checks, and one actual weighted clone fixture with 1,820 literal four-label-multiset checks.

One solver returned UNSAT on the 1,581-variable, 10,586-clause instance and wrote a complete 13,278,986-byte DRAT trace. The first checker was censored at six CPU seconds. A separately reviewed checker-only recovery verified the unchanged formula and trace; no model generation, preflight, or solver search was repeated. The [source review](../work/row-mass-source-review.md), [recovery review](../work/row-mass-recovery-review.md), [execution review](../work/row-mass-execution-review.md), and [artifact ledger](../work/row-mass-ledger.json) retain these distinctions.

## Global row-mass deduction

The verified target implies \(A\mathbf1=20\mathbf1\) for every legal score-80 link. The [mechanism note](../work/row-mass-mechanism.md), with [independent review](../work/row-mass-mechanism-review.md), proves the local inequalities

\[
A_{rr}\le5,\qquad A_{rr}+A_{rs}\le10.
\]

For a flat row gradient, the matrix \(C=5J-A\) is a Laplacian whose possibly negative edge weights are \(A_{rs}-5\). The local inequalities force negative edges to form a matching and force compensating positive cross edges. An explicit sum of squares proves \(C\succeq0\). Hence

\[
W(z)\le5S^2
\]

for every positive row-mass vector, including masses far from uniform. A new label of positive weight \(a\), with outgoing repeated edges omitted, has margin

\[
9K-5Q^3
=27a\bigl[W(z)-5S^2\bigr]-45Sa^2-5a^3<0.
\]

This weighted boundary theorem uses the explicit checked formula and the literal row-pair proof. The optional thirteen-vertex finite bound used for a refinement in the [analytic preflight](../work/row-mass-preflight.md) is not needed for this conclusion. The conclusion does retain the old row edge relation, equal weights within each row, unit link score 80, and absence of outgoing new-label repeated edges.

## Full weighted representation

For any legal link, including one with unit score below 80, the same row-pair inequalities exclude improvements supported on one or two rows. An improving vector exists exactly when one of the four three-row principal supports or the full four-row support \(I\) satisfies

\[
\det C_I\ne0,\qquad C_I^{-1}\mathbf1<0
\quad\text{componentwise}.
\]

The integer vector

\[
v=-\operatorname{sgn}(\det C_I)\operatorname{adj}(C_I)\mathbf1
\]

is then positive and has \(v^TC_Iv<0\). Its coordinates are at most 150 for three rows and 3000 for four rows. A proved integer scaling adds a positive fourth mass to a three-row witness while preserving strict improvement. Once integer masses are obtained, the old-mass multiplier \(M=2S\) produces an exact strict thirteen-label extension. These are constructive bounds, not a proposed mass enumeration.

The criterion follows by choosing a negative simplex minimum of smallest support, proving its principal matrix invertible, and applying stationarity. The proof handles singular and boundary possibilities. Three-row cross-pair covering cuts further restrict legal coefficient matrices. A formal unit-score-78 matrix with a positive weighted score was rejected by one such cut before any execution; it is retained as an invalid aggregate example, not an incumbent.

Thus the next complete weighted-link target consists of the original Boolean legality clauses, unit score at most 79, and one of five cofactor sign conditions. Its solver representation still needs implementation and review. The score-80 gradient pilot should not be enlarged or rerun.

## Resource and handoff

| Invocation | Outcome | Complete-command CPU second |
| --- | --- | ---: |
| Prescribed preflight | PASS | 0.15 |
| Solver and first checker | UNSAT_UNCHECKED; checker hit its CPU cap | 12.47 |
| Checker-only recovery | UNSAT_VERIFIED | 6.72 |
| Total | One solver, two checker calls | 19.34 |

The initial allocation was sixteen CPU seconds. After the first censored check, the lead explicitly raised it to twenty-six solely to verify the already complete proof. The final 19.34-second total includes that censored check, exceeds the original allowance, and is within the revised allowance at the external timers' displayed precision. The maximum recorded combined producer/child RSS upper sum is 123,305,984 bytes, below 200 MB. Native execution was sequential, and the requested seed 6091206 appears unchanged in the solver log.

All original source snapshots, records, timings, and the empty first-checker log remain intact. The pilot's historical `UNSAT_UNCHECKED` status is not overwritten; the separate recovery establishes the successful proof status. Analytic derivation and metadata reviews added no mathematical invocation. The analytic mechanism and review were committed separately as `8698bb6`, followed by the computational batch `cde9b5e`. Final reporting uses a separate explicit-path batch, accounting for concurrent reviewers.

The [assembly review](../work/row-mass-report-review.md) checks the final result and handoff. Links with lower unit score, outgoing new-label repeated edges, old edge changes, and more general old mass patterns remain outside the new exclusion. The five-support construction gives a concrete next feasibility problem while the original counterexample objective stays open.
