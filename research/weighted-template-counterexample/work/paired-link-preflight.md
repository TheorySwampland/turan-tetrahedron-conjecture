# Two-label extension preflight

## Status and scope

The proposed legality clauses and exact positive-margin conversion pass analytic review. The accepted finite bound narrows the proposed improving target and excludes its six-loop/six-loop case, but the deductions below do not exclude every remaining target. No satisfying assignment, new infeasibility certificate, or counterexample is established by this preflight.

Lacia read [ENTRY.md](../ENTRY.md) in full, the retained [link result](row-link.md), its [model](row-link-model.py), the [single-label obstruction](row-outgoing.md), the [finite bound transfer](finite-bound-transfer.md), and the unchanged literal [receiver](template.py). The fixed old object is the twelve-label unit-weight red/blue/red/blue row seed with \(Q_0=12\), \(K_0=960\), 136 distinct edges, 48 repeated edges, and outgoing repeated-edge degree four at every label. The source baseline supplied for this review was `072857b`.

This review uses the already checked link bound \(W\le80\) and the previously accepted external ordinary premise \(b_{13}\le174\). It does not claim a new verification of the literature computation behind that premise. The review and its independent counting check use hand deductions and source inspection only; they run no mathematical program, solver, or proof checker. The Markdown style skill is applied to this retained note.

## Complete legality

Keep every old edge. For old unordered pairs, including loops, let \(L^x_{ij}\) select \(ijx\), and let \(L^y_{ij}\) select \(ijy\). Let \(R^x_i\), \(R^y_i\), and \(C_i\) select \(xxi\), \(yyi\), and \(xyi\), respectively. Omit \(xxx,yyy,xxy,xyy\).

For each \(z\in\{x,y\}\), require

\[
\neg L^z_{ab}\lor\neg L^z_{ac}\lor\neg L^z_{bc}
\qquad(abc\text{ an old edge}),
\]

\[
\neg R^z_i\lor\neg L^z_{ii},
\qquad
\neg R^z_i\lor\neg R^z_j\lor\neg L^z_{ij}
\quad(i<j).
\]

Also require

\[
\neg L^x_{ij}\lor\neg L^y_{ij}\lor\neg C_i\lor\neg C_j
\quad(i<j),
\qquad
\neg L^x_{ii}\lor\neg L^y_{ii}\lor\neg C_i.
\]

These conditions are necessary and sufficient for the full four-label multiset predicate. Partition such a multiset by the total number of new-label occurrences:

| New occurrence count | Multiset shape | Reason |
| ---: | --- | --- |
| 0 | Four old labels | The fixed seed is legal. |
| 1 | \(abcz\) | Its four faces give the old-edge clause, including repeated old labels and removal of duplicate literals. |
| 2 | \(iizz\) | The distinct faces are \(iiz\) and \(izz\), giving the binary \(R\)-loop clause. |
| 2 | \(ijzz\), \(i<j\) | The distinct faces are \(ijz,izz,jzz\), giving the ternary \(R\)-pair clause. |
| 2 | \(iixy\) | The distinct faces are \(iix,iiy,ixy\), giving the mixed loop clause. |
| 2 | \(ijxy\), \(i<j\) | Its four faces give the mixed nonloop clause. |
| 3 or 4 | Any remaining shape | A face consists entirely of new labels and is one of the four omitted triples. |

There are 192 primary Boolean variables: two copies of 78 pair positions, two copies of twelve \(R\)-positions, and twelve \(C\)-positions. Before objective encoding there are 602 distinct legality clauses: \(2\cdot184\) old-edge clauses, \(2\cdot(12+66)\) same-new-label clauses, and \(12+66\) mixed clauses. This count does not include totalizer auxiliaries.

## Exact conversion

Write

\[
W_z=\sum_iL^z_{ii}+2\sum_{i<j}L^z_{ij},
\qquad D_z=\sum_iR^z_i,
\qquad E=\sum_iC_i,
\qquad B=D_x+D_y+2E.
\]

Give each old label weight one and both new labels weight \(\varepsilon>0\). Then

\[
Q_\varepsilon=12+2\varepsilon,
\qquad
K_\varepsilon=960+3(W_x+W_y)\varepsilon+3B\varepsilon^2.
\]

The factor six for each distinct \(ixy\) edge explains the coefficient \(2E\) in \(B\). At \(W_x=W_y=80\),

\[
9K_\varepsilon-5Q_\varepsilon^3
=\varepsilon^2\bigl(27B-720-40\varepsilon\bigr)
=27\varepsilon^2\left(B-\frac{80}{3}\right)-40\varepsilon^3.
\]

Consequently a positive equal-weight improvement exists exactly when the integer \(B\ge27\). At the first value \(B=27\), every \(0<\varepsilon<9/40\) has positive margin.

Equivalently, assign weight \(M\) to every old label and weight one to each new label. The complete integer certificate would have

\[
Q=12M+2,
\qquad
K=960M^3+3(W_x+W_y)M^2+3BM,
\]

\[
9K-5Q^3=(27B-720)M-40
\qquad(W_x=W_y=80).
\]

For \(B=27,M=5\), this is exactly

\[
Q=62,\qquad K=132405,\qquad 9K-5Q^3=5.
\]

The same \(M=5\) works for every \(B\ge27\). These are conditional arithmetic identities, not certificates until actual primary values have been received by `template.inspect`. A legal received certificate gives ordinary tetrahedron-free blowups with limiting density \(K/Q^3\), by the complete multiset-to-blowup argument in [the statement](../input/statement.md).

The target concerns equal new weights and omission of the two mixed new-only edges. It does not exhaust two-label extensions. With unequal new weights \(a,b\), the exact quadratic part at \(W_x=W_y=80\) is

\[
(27D_x-180)a^2+(54E-360)ab+(27D_y-180)b^2,
\]

followed by \(-5(a+b)^3\). Failure of the equal-weight target would not by itself exclude a positive unequal-weight direction.

## Actual clone control

A source control must pull back the old edge relation under an actual label map. Choose old labels \(p,q\), and map \(x\mapsto p,y\mapsto q\). Set

\[
L^x_{ij}=\mathbf1_{pij\in E_0},\quad
L^y_{ij}=\mathbf1_{qij\in E_0},\quad
R^x_i=\mathbf1_{ppi\in E_0},\quad
R^y_i=\mathbf1_{qqi\in E_0},\quad
C_i=\mathbf1_{pqi\in E_0}.
\]

For this to be an exact clone control in the proposed family, both \(ppq\) and \(pqq\) must be old nonedges. Otherwise omitting \(xxy\) and \(xyy\) would delete clone edges. Pullback legality follows because every new four-label multiset maps to an old four-label multiset.

Two fixed controls satisfy that condition:

| Control | Old image \((p,q)\) | \((W_x,W_y)\) | \((D_x,D_y,E)\) | \(B\) | Unit-weight \((Q,K,9K-5Q^3)\) |
| --- | --- | --- | --- | ---: | --- |
| Two clones of one old label | \((0,0)\) | \((80,80)\) | \((4,4,4)\) | 16 | \((14,1488,-328)\) |
| Clones of distinct old labels | \((0,6)\) | \((80,80)\) | \((4,4,5)\) | 18 | \((14,1494,-274)\) |

The second control uses the red labels in rows zero and two of column zero. Both \(006\) and \(066\) are absent by the same-column color rule. Its outgoing and mixed sets are

\[
R^x=\{2,5,8,11\},\qquad
R^y=\{2,3,8,11\},\qquad
C=\{2,3,5,8,11\}.
\]

The link scores 80 follow from the retained clone-link result. These are analytic examples of exact two-clone controls. Any executed control must be tested as a complete fourteen-label object by the unchanged receiver, together with the model clauses and exact score identity. A control at its own \(B\) threshold satisfies the objective encoding, and the identical primary assignment at threshold \(B+1\) fails it. Both displayed examples fail the target threshold 27. No search is needed to prescribe these controls; the reviewed source below uses a fixed trio of clone and clone-deletion fixtures.

An independent analytic reader checked the displayed arithmetic, repeated-edge sets, both omitted mixed clone triples, and all twelve memberships of the distinct-clone \(C\)-set directly against `present()`. No discrepancy was found.

## Finite count restriction

Let \(\ell_z=\sum_iL^z_{ii}\). The retained single-label missing-position inequality and ordinary thirteen-vertex bound give, at \(W_z=80\),

\[
\ell_z\ge4,
\qquad
80\le132-D_z^2+D_z-7\ell_z.
\]

Since \(80-\ell_z\) is even, these imply

\[
\ell_z\in\{4,6\},
\qquad
D_z\le
\begin{cases}5,&\ell_z=4,\\3,&\ell_z=6.\end{cases}
\]

Put \(h=\ell_x+\ell_y\). The ordinary hypergraph taking one physical vertex of each of the fourteen labels has

\[
T=136+\frac{80-\ell_x}{2}+\frac{80-\ell_y}{2}+E
=216-\frac h2+E
\]

distinct edges. Each distinct edge survives eleven one-vertex deletions. Applying \(b_{13}\le174\) to the fourteen restrictions gives

\[
11T\le14\cdot174=2436,
\qquad T\le221,
\qquad E\le5+\frac h2.
\]

Together with \(D_x+D_y\le18-h\), this yields \(B\le28\). Every target \(B\ge27\) must therefore satisfy

\[
E=5+\frac h2,
\qquad D_x+D_y\ge17-h,
\qquad T=221.
\]

Dropping \(E\) by even one would give \(B\le26\). The possible target statistics before the further restriction below are:

| \((\ell_x,\ell_y)\), up to interchange | \(E\) | Required \(D_x+D_y\) | Allowed target \(B\) |
| --- | ---: | --- | --- |
| \((4,4)\) | 9 | 9 or 10 | 27 or 28 |
| \((4,6)\) | 10 | 7 or 8 | 27 or 28 |
| \((6,6)\) | 11 | 5 or 6 | 27 or 28 |

## Local deletion restriction

Every old label has incoming repeated-edge degree four as well as outgoing degree four. The incoming count can be checked row by row: contributions from its own column, red sources in the neighboring column, and blue sources in the other neighboring column are respectively \((2,2,0),(1,1,2),(1,2,1),(0,2,2)\). The clone score identity is therefore

\[
80=4+2(4+t_i),
\]

so every old label has ordinary distinct-edge degree \(t_i=34\).

Write \(a_z(i)\) for the number of missing nonloop pairs of link \(z\) incident with old label \(i\). In a target, deleting any vertex from the ordinary fourteen-vertex graph leaves at most 174 edges, so every vertex has degree at least \(221-174=47\). For an old vertex this reads

\[
34+(11-a_x(i))+(11-a_y(i))+C_i\ge47,
\qquad
a_x(i)+a_y(i)\le9+C_i.
\]

Let \(C=\{i:C_i=1\}\) and \(U=[12]\setminus C\). Each pair inside \(C\) is missing from at least one link, by mixed legality. For a vertex in \(C\), those pairs already contribute \(E-1\) to \(a_x+a_y\).

If \((\ell_x,\ell_y)=(6,6)\), then \(E=11\). The ten internal neighbors of every \(C\)-vertex exhaust its bound of ten missing incidences. Thus every pair inside \(C\) is missing from exactly one link, and no pair between \(C\) and its single outside vertex is missing from either. This gives exactly \(\binom{11}{2}=55\) missing pairs counted with link multiplicity. However each link has \(66-(80-6)/2=29\) missing pairs, requiring total 58. This contradiction excludes the entire six-loop/six-loop target case.

If \((\ell_x,\ell_y)=(4,6)\), then \(E=10\), \(|U|=2\), and the total missing-pair multiplicity is \(28+29=57\). Let \(d\) count pairs inside \(C\) missing in both links, let \(f\) be missing multiplicity between \(C\) and \(U\), and let \(g\le2\) be missing multiplicity of the one pair inside \(U\). Counting all missing pairs and then summing the local bound over \(C\) gives

\[
d+f+g=12,
\qquad 2d+f\le10.
\]

Hence \(g\ge2+d\), forcing \(d=0,g=2,f=10\). Every pair inside \(C\) is missing from exactly one link; the pair inside \(U\) is missing from both; each \(C\)-vertex has exactly one missing incidence across to \(U\).

The loop sets must also be disjoint. Mixed loop legality forbids a common loop in \(C\). A common loop at a vertex of \(U\) would force both links to miss its four old outgoing pairs. At least three of those destinations lie in \(C\), contradicting the just-established cross-incidence bound of one at each such destination.

The four-loop/four-loop and four-loop/six-loop cases remain unresolved by these inequalities. Their survival is only survival of necessary conditions; it supplies no assignment satisfying the complete legality system.

For the four-loop/four-loop case, the same notation has \(|C|=9\), \(|U|=3\), total missing multiplicity 56, and

\[
d+f+g=20,
\qquad 2d+f\le18,
\qquad g\le6.
\]

Thus \(g\ge d+2\) and \(d\le4\). This additional necessary restriction still supplies no realization of the seed-specific old-edge clauses.

## Pilot readiness

The mathematics supports a fixed, bounded SAT feasibility test of the remaining equal-weight target, subject to source and launcher review. A single target formula can require both link scores to equal 80 and \(B\ge27\); the preceding deductions may be added as redundant clauses only with their accepted finite premise explicitly recorded. The native result would concern this fixed old seed, its fixed equal old weights, the omitted new-only edges, and this equal-new-weight target.

Before execution, the model must retain exact primary-variable maps, separate auxiliary ranges for every objective encoder, the two complete clone controls, and literal reception of any SAT assignment after exact score conversion. A proof of UNSAT must be checked against the exact archived formula before being reported as an exclusion. An unchecked UNSAT result or timeout does not exclude the target. Source and generated-artifact hashes must remain tied to the invocation that produced them.

Resource and execution approval belong to the separately reviewed launcher and the parent task's explicit allocation. This analytic note does not run a model, establish a measured preflight pass, approve an unreviewed launcher, or expand any computational budget.

## Model source review

Static source review of [paired-link-model.py](paired-link-model.py) is **PASS** at SHA-256 `23a196073166656cb9a578af7dafd2a4577b14f50085b0e0f05865d8c90349ad`. This is a source conclusion before the single fixed preflight, not a report that its assertions have run.

`base()` assigns variables 1–78 to \(L_x\), 79–156 to \(L_y\), 157–168 to \(R_x\), 169–180 to \(R_y\), and 181–192 to \(C\). Its old-edge offsets preserve negative polarity; deduplication of mixed literals gives the correct loop clauses. The constructor's triples are sorted and cover precisely the stated extension family.

`literal_clauses()` inspects every one of the \(\binom{17}{4}=2380\) four-label multisets symbolically. A multiset containing a fixed absent face contributes no clause; otherwise its distinct variable faces form the necessary clause. An empty clause would identify an illegal all-old multiset. Comparison of this literal set with the 602 reduced clauses is an independent source-level test of the shape reduction.

`formula()` uses three instances of the retained forward weighted totalizer. The link objectives have available weight 144 and missing bound 64; the mixed objective has available weight 48 and missing bound 21. Every local primary variable is mapped to its intended global primary position. Each auxiliary range starts strictly after the previously assigned maximum, so neither primaries nor earlier auxiliaries are overwritten. Clause signs and merge-node signs are remapped consistently, and merge order remains valid for `canonical_extension()`.

The source requires \(W_x,W_y\ge80\), rather than inserting upper bounds. The already checked link theorem makes these equalities on legal assignments. Even without consulting that theorem during decoding, any scores satisfying those lower bounds and \(B\ge27\) give positive margin at \(M=5\). `decode_strict()` checks reduced legality, computes all scores, constructs the complete object, and requires the unchanged receiver to confirm the exact numerator and counterexample predicate.

The source's three prescribed fixtures are:

| Old images | Construction | \(E\) | \(B\) | Unit-weight \(K\) |
| --- | --- | ---: | ---: | ---: |
| \((0,0)\) | Exact two-clone pullback | 4 | 16 | 1488 |
| \((0,1)\) | Clone pullback with \(xyy\) omitted | 8 | 24 | 1512 |
| \((0,3)\) | Clone pullback with \(xyy\) omitted | 7 | 22 | 1506 |

All have \(W_x=W_y=80\) and \(D_x=D_y=4\). For the latter two, the old image of \(xxy\) is absent, and only the image of \(xyy\) is an old edge. Deleting that clone edge preserves legality. Thus their distinction from exact clones is explicit. Their mixed sets, checked by hand against `present()`, are respectively

\[
C_{0,1}=\{1,2,4,5,7,8,10,11\},
\qquad
C_{0,3}=\{2,3,5,6,8,9,11\}.
\]

The source's score assertion \(K=1464+6E\) is correct. All three assignments must reject threshold 27; the relaxed threshold 24 accepts exactly the \((0,1)\) fixture, so both acceptance and rejection exercise the remapped objective encoders. The preflight calls the receiver on three fourteen-label objects, giving 7140 literal four-multiset checks, in addition to 2380 symbolic multiset comparisons: 9520 inspections of four-label multisets in total. No fixture search or solver invocation occurs in this preflight.

## Launcher source review

Static review of [paired-link-run.py](paired-link-run.py) is **PASS** at SHA-256 `871198d0e97991982475d1e1fd58cdc777c54acf37db7089939b4831dbac93ea`. The mathematical source remains unchanged at the hash recorded above. An independent reader also checked the CPU arithmetic and native cleanup path. Neither review executed the source, a mathematical program, or a native tool.

The launcher reserves each stage record exclusively and then archives both its own bytes and the mathematical source with exclusive creation before importing the model. The reserved record prevents a second invocation of the same stage from replacing its retained artifact family. At review time, no paired-link invocation record, result, formula, or trace existed.

The launcher records all four dependency hashes. It compares the seed model, totalizer helper, and literal receiver against the successful mathematical preflight result before constructing the pilot formula. The fourth dependency, the native launcher helper, is separately pinned before either stage to the unchanged [row-link-run.py](row-link-run.py) hash `f478da284d2ee060045f8903b81479af51a0dd2cb8442e34587009dc52752ebe`. Thus the mathematical preflight gate and the fixed native-helper gate cover different, explicit dependencies. Execution remains one prescribed preflight followed by at most one pilot, with the parent inspecting the preflight's PASS result, stage record, source identities, and resource measurements before the pilot.

The allocated resource envelope is twenty aggregate CPU seconds, 200,000,000 bytes, and one worker. The preflight parent has soft/hard CPU limits of one/two seconds. The pilot parent has soft/hard limits of two/twenty seconds; this hard limit permits the inherited child setup to install solver and checker limits of ten and six seconds even though their limits exceed the parent's soft limit. Native stages are sequential, with outer wall limits of eleven and seven seconds.

Let \(b\) be the pilot body's initial producer-plus-reaped-child CPU baseline. The frozen helper stops when its measured producer and reaped-child CPU plus sampled live native CPU exceeds its supplied baseline by 9.5 seconds. Supplying \(b+8\) therefore gives the stated 17.5-second pilot-body watchdog. Reaped monitoring subprocess CPU is included in that arithmetic. The checker is attempted only after solver exit 20 and measured body CPU at most 10.5 seconds, leaving seven seconds to the watchdog for its six-second child limit and overhead.

These are sampled watchdogs with reserve, rather than an exact cap on the sum of two complete shell commands. The preflight hard limit plus the pilot watchdog totals 19.5 seconds; startup, polling overshoot, final hashing, and export must be reconciled using the retained external complete-command timings before reporting compliance with the twenty-second route allocation. Internal result fields explicitly measure the invocation body before export. The reused native monitor checks producer peak RSS plus current native RSS against 200 MB and records child and producer peaks; final resource fields are observations rather than a substitute for that live monitor.

On SAT, the launcher requires a signed value for every CNF variable, checks the complete formula including auxiliary constraints, and passes the primary values to the strict constructor and unchanged literal receiver. On UNSAT, it retains `UNSAT_UNCHECKED` unless the proof checker returns zero and prints `s VERIFIED`. An unknown or censored solver result does not become an exclusion. The target formula contains no finite-frontier cuts, so its potential checked UNSAT conclusion would concern the full encoded \(W_x,W_y\ge80,B\ge27\) system independently of the extra finite-count deductions in this note.

The frozen helper's `finally` block kills a still-running native child, waits for its termination, and records native measurements before a caught exception propagates to the outer launcher. The outer `finally` hashes any retained trace even after a caught failure, marks trace completeness only when the solver returned 20, and records producer, reaped-child, aggregate CPU, wall time, and memory observations before exporting the final stage record. As with the inherited helper, an uncatchable hard kill or a new failure during final cleanup cannot be promised a completed export; no such event has occurred in this source-only review.

No concrete launch-blocking issue was found. This section approves the reviewed source structure for the already scoped fixed preflight; it does not assert that the preflight or pilot has run or passed.

## Initial execution review

The one prescribed mathematical preflight passed, and the subsequent initial native pilot is **UNKNOWN** after termination by the trace file-size limit. This review inspects the retained outputs and hashes; it reruns neither mathematical stage nor native process. The source-only conclusions above remain the record of review before execution.

The [preflight result](paired-link-preflight-result.json) and [stage record](paired-link-preflight-run.json) both report PASS. The retained three fixtures have the expected \((E,B,K)\) values \((4,16,1488),(8,24,1512),(7,22,1506)\), zero literal violations, and margins \(-328,-112,-166\), respectively. All 7140 receiver four-multiset checks and 2380 symbolic four-multiset comparisons passed, for the prescribed total 9520. The strict formula has 2056 variables and 17,558 clauses, including its 192 primary variables and 602 legality clauses. Its recorded objective is \(W_x,W_y\ge80,B\ge27\).

Both stages' archived model bytes have the reviewed hash `23a196073166656cb9a578af7dafd2a4577b14f50085b0e0f05865d8c90349ad`, and both archived launcher files have the reviewed hash `871198d0e97991982475d1e1fd58cdc777c54acf37db7089939b4831dbac93ea`. The preflight result's recomputed hash matches the stage record: `e49b05a36b6cf2db224f4029a23c2af21bcfa51adc10743ed9f152f25f14653e`. The seed, totalizer, receiver, and native-helper identities agree across the two run records.

The [pilot record](paired-link-pilot-run.json) contains exactly one solver invocation and zero proof-checker invocations. The native return code is \(-25\), corresponding to `SIGXFSZ` on this macOS host. The retained binary trace has exactly 20,000,000 bytes, matching the child file-size limit in the frozen helper. It is marked `trace_complete: false`, and the solver log ends during progress reporting without a SAT or UNSAT result. The polling helper's `censor_reason` is null because the operating-system file-size signal terminated the child; no polling watchdog termination is claimed.

The retained formula and incomplete trace identities were independently rehashed during this review:

| Artifact | SHA-256 |
| --- | --- |
| [Initial formula](paired-link-pilot.cnf) | `f8068a2ad4fa80b50a605e4dc98b0a1f8b2075f1363f735c7acb5b6c06c8d6fb` |
| [Incomplete trace](paired-link-pilot.drat) | `db20b37cbd1bc3af38eb9fe3b87f38b5aae71a3aa72d8c5ab0e56307c2a1776b` |

The pilot therefore establishes neither feasibility nor infeasibility of the target. Its preserved `UNKNOWN` status is correct; an incomplete DRAT trace is not an exclusion certificate. The initial formula contains no finite-frontier clauses.

| Initial invocation | External wall second | External user CPU second | External system CPU second | Internal aggregate CPU second before export |
| --- | ---: | ---: | ---: | ---: |
| [One fixed preflight](paired-link-preflight.time) | 0.31 | 0.11 | 0.04 | 0.073046 |
| [One file-size-censored pilot](paired-link-pilot.time) | 5.89 | 5.90 | 0.26 | 6.119740 |

The complete-command CPU total is 6.31 seconds at the displayed precision, leaving 13.69 seconds of the twenty-second route allocation. The narrower internal total is 6.192786 seconds and excludes startup and final export; it is not used to replace the complete-command total. The largest recorded producer-plus-child peak-RSS upper bound is 77,758,464 bytes, below 200 MB. The solver was one worker, and no native checker ran.

The original source archives, formula, log, incomplete trace, and invocation records remain retained without replacement. A proposed further pilot uses a separately reviewed strengthened formula and its remaining route allocation; this initial execution review approves no new formula or launcher and does not treat that proposed work as an executed result.
