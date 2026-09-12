# Row link review

Status: **PASS. The checked UNSAT proof and score-80 control establish an exact maximum link score of 80 for the fixed seed.** The original pilot record retains its initially unverified status; a separate proof-only recovery completed verification. Lacia independently read `ENTRY.md`, `input/statement.md`, the complete model, the literal receiver, and the imported weighted totalizer. A second analytic reviewer independently checked the link reduction, scaling, and clone calibration. Execution evidence is reviewed below; no mathematical program or native solver was run by this reviewer.

## Source

The primary reference is Andrew Frohmader, [More Constructions for Turán’s (3, 4)-Conjecture, arXiv:0806.4208v1](https://arxiv.org/html/0806.4208v1), dated 25 June 2008; Construction 2.1 supplies the exclusions, Construction 2.3 permits uniformly colored rows when the vertex count is divisible by three, and Theorem 2.6 establishes the stated finite edge count for those rows.

The reviewed file identity is:

* `row-link-model.py`: `2dd57647be2d0d5909e3b57ceb612ecda25eea78606e3fd2042702eef1762a17`.
* `template.py`: `49c8a5263b4f00841aaa710c3155489fd2cefbecd481e4929114d8b52b1972db`.
* `constructive-cayley.py`: `732e6bf0bd50854cced715d27d53d469a646d0d54335084f98f725affd62a03b`.

The mathematical review applies to those files. The subsequent source-only launcher review is recorded below. A change to the mathematical source requires reassessment.

## Clone interpretation

Replace row \(r\), whose three labels each have integer weight \(z_r\), by \(t z_r\) consecutive uniformly colored rows. This gives an ordinary Construction 2.3 object on \(3tS\) vertices, where \(S=\sum_r z_r\).

Each triple's status depends only on its original labels. In particular, the fourth exclusion can compare vertices across columns only when the two relevant highest vertices have opposite colors. They therefore belong to different original rows; ordering copies within a uniformly colored row cannot change that exclusion. Same-column comparisons within one label involve equal colors. Thus `present()` on repeated labels is the literal constant value on distinct physical clones.

For a doubled label \(a\) and another label \(b\), the rule can be written independently as follows.

* In the same column, \(aab\) is present exactly when \(b\) is above \(a\) and their colors differ.
* In different columns, \(b\) must be to the left of red \(a\), or to the right of blue \(a\). It is additionally forbidden for \(b\) to be above \(a\) with the opposite color.

All four row colors, including the bottom row's color, must be retained. Color irrelevance for the last row of a finite one-vertex-per-cell object does not remove the color of an entire block of clones.

Any four-label multiset can be realized using sufficiently many physical copies. Source tetrahedron-freeness therefore transfers to every repeated-label case, and the literal receiver checks these cases directly. Comparing the leading coefficient of the finite edge count

\[
\frac52(tS)^3-\frac32(tS)^2
\]

with the template blowup polynomial gives \(K=15S^3=5Q^3/9\), with \(Q=3S\). This argument applies to every positive integer balanced row mass.

## Link reduction

Let \(x\) be the new label, let \(L_{ij}\) indicate \(xij\), and omit every \(xxi\) edge. Old tetrahedra remain excluded. Any multiset with two or more copies of \(x\) has a missing face. The remaining cases give precisely

\[
L_{ab}+L_{ac}+L_{bc}\le 2\quad\text{for each old distinct edge }abc,
\]

and

\[
L_{aa}+L_{ab}\le 1\quad\text{for each old repeated edge }aab.
\]

There is no constraint from \(aaa\), since that old edge is absent. These conditions are both necessary and sufficient. `pair_data()` forms exactly these clauses by removing repeated literals. Loops have coefficient \(z_i^2\), and ordinary pairs have coefficient \(2z_i z_j\), so its score is

\[
W=\sum_i z_i^2L_{ii}+2\sum_{i<j}z_i z_jL_{ij}.
\]

The imported totalizer bounds the weight of missing pairs by \(\sum c-W_{\min}\), with the correct literal signs. The review also checked that importing the helper does not invoke its native pilot.

## Exact improvement

Scale each old weight by the positive integer \(M\) and give \(x\) weight one. Then

\[
K'=M^3K+3M^2W,\qquad Q'=MQ+1,
\]

and, at old equality,

\[
9K'-5(Q')^3=M^2(27W-15Q^2)-15MQ-5.
\]

Some integer \(M\) gives strict improvement exactly when \(W>5Q^2/9\). For the proposed \(Q=12\) seed this is the integer target \(W\ge81\). At \(W=81\), \(M=7\) gives \(Q'=85\), \(K'=341187\), and exact positive margin \(58\). `strict_extension()` computes this margin and then uses the literal receiver to validate the full extended object.

## Calibration

For an old label \(a\), the link \(L_{ij}=1_{\{aij\in E\}}\) is legal by old multiset legality and satisfies

\[
W_a=\frac13\frac{\partial K}{\partial z_a}.
\]

The identity \(K=15S^3\) under balanced row variation determines the sum of three derivatives in each row. Cyclic symmetry of the weighted seed makes those three derivatives equal. Consequently every clone link has \(W_a=5S^2=5Q^2/9\). Constant density under balanced row variation alone would not justify individual equality without this symmetry.

The fixed preflight requests four old seeds and four clone-link extensions, 45 clone scores, and 10765 literal four-label multiset checks. For four unit rows, the expected finite distinct-edge count is 136 and the repeated-edge count is 48, giving 184 legality clauses and \(K=960\). The 78 link variables comprise 12 loops and 66 ordinary pairs. The objective controls accept a score-80 clone link at threshold 80 and reject its canonical totalizer assignment at threshold 81.

These are preflight expectations established from the source, rather than reported execution results. An arbitrary accepted link need not belong to Frohmader's construction. Conversely, a failed finite search or an exact bound for this fixed seed does not settle the original conjecture.

## Launcher review

Status: **PASS for the corrected launcher source and route description.** This source inspection preceded the execution evidence below. The reviewed launcher is `row-link-run.py`, SHA256 `f478da284d2ee060045f8903b81479af51a0dd2cb8442e34587009dc52752ebe`. The reviewed `row-link.md` had SHA256 `500fc5f4cc38324681a4a6fefae5084e03f6800b0fb9d872cd316e7320b3acaf` at source review. The mathematical model remains unchanged at the hash above.

The first launcher inspection identified a caught parent interruption that could bypass cleanup of a live native child. The revised runner uses a local `run_native()` finalizer to kill a live child, wait for it, and retain its return code and resource usage before the outer record is exported. Native invocation counts increase after successful process creation; attempted launches are recorded separately. This resolves the identified failure-accounting gap without changing the mathematical source.

The review also confirms:

* Each stage exclusively reserves its record and archives model and runner bytes before model import. Signal and resource setup are inside the outer finalizer's scope.
* The pilot checks the preflight's model, receiver, and totalizer hashes against the current files.
* The pilot parent's CPU soft/hard limits are 2/12 seconds, so each child may lower the inherited hard limit to its requested 6/6 solver or 2/2 checker limits. The preflight retains 1/2 second limits.
* Native stages run sequentially, apply the file-size limit, monitor CPU and combined producer/native RSS, and have separate wall limits. The runner does not use the unsupported finite `RLIMIT_RSS` mechanism.
* The internal measurement interval is explicitly identified as narrower than the full command. The planned external time logs supply the full-command evidence; actual budget compliance must be read from retained execution records.

The source permits one fixed preflight and, after its successful inspection, one fixed-seed pilot. A solver timeout is not an exclusion result. No Python mathematical code, solver, or proof checker was executed during this review, and no additional mathematical preflight was requested for these launcher-only corrections.

## Retained execution

The retained [preflight result](row-link-preflight-result.json) and [invocation record](row-link-preflight-run.json) both report PASS. The model, receiver, and helper hashes match the reviewed sources; the archived model and runner hashes match too. All eight literal objects are valid, all 45 clone scores match their exact targets, and the reported 10765 four-label checks have no violation. The selected seed has 136 distinct edges, 48 repeated edges, and \(Q=12,K=960\). The exported strict instance has 78 link variables, 184 legality clauses, 899 total variables, and 8076 clauses. The preflight result hash was independently compared with its recorded SHA256, `82829e5a1f1392866b90b249010e54814051b00425d94b1b81de2ac76c69ed91`.

The retained [pilot record](row-link-pilot-run.json) reports **UNSAT_UNCHECKED**. The [solver log](row-link-pilot.log) contains the closed-proof message, `s UNSATISFIABLE`, and exit code 20. The complete solver-produced DRAT trace is 7965360 bytes. Independently read file hashes match the record:

* [CNF](row-link-pilot.cnf): `1887006378e874906ee168d199497b45903b947abb191ec34cef5d7a943a9355`.
* [DRAT](row-link-pilot.drat): `2a6f049a56a003f3b3f76dbe88a34d65d956e3a110a9db4c0a82696c06d50035`.

The first checker returned `-24`, corresponding to SIGXCPU, under its two-second CPU limit. Its retained [log](row-link-pilot-check.log) is empty. A complete producer trace does not itself establish successful checking; this initial attempt therefore did not certify the upper bound \(W\le80\).

The complete-command [preflight time report](row-link-preflight.time) records 0.07 user plus 0.01 system CPU seconds. The [pilot time report](row-link-pilot.time) records 5.22 user plus 0.35 system CPU seconds. Their reported total is 5.65 CPU seconds against the twelve-second route allocation. The pilot's narrower internal interval is 5.52541 aggregate CPU seconds, and its conservative combined producer/child peak RSS is 106938368 bytes, below 200000000 bytes. The native counts are one solver and one censored proof-checker invocation.

The 6.35 CPU seconds remaining from the displayed full-command reports supported the separately reviewed checker-only recovery below on the unchanged CNF and DRAT. The original censored attempt and its resource use remain retained. Recovery required no new solver, seed, mathematical model, or preflight. This reviewer has only read retained artifacts and has not executed the mathematical code or either native tool.

## Proof recovery source

Status: **PASS for one checker-only recovery.** This source inspection preceded the recovery execution recorded below. The reviewed source is [row-link-proof-recovery.py](row-link-proof-recovery.py), SHA256 `be18bf02a3d14e24e5a6555de70476744d69917e2609d81eec77a822012540fc`.

The source requires the retained unverified status and the first checker's SIGXCPU exit, pins the CNF, DRAT, archived runner, helper, and checker identity, archives its own bytes, and reserves a separate result. It imports no mathematical model and invokes no solver. It uses the reviewed runner's exception-safe native cleanup and preserves the original pilot record and censored checker log.

The parent soft/hard CPU limits of 1/6 seconds allow the child to lower its limits to 5/5 seconds; the child also has a six-second wall limit. The first recovery draft reused an invocation watchdog of 9.5 seconds without accounting for the already consumed route budget. The reviewed correction subtracts 3.5 seconds from its baseline, making that frozen watchdog enforce a 6.0-second recovery aggregate interval, including CPU used by reaped monitor processes. Together with the displayed prior 5.65 seconds, this leaves 0.35 seconds for the external command interval. Actual final compliance remains subject to the retained full-command report.

No mathematical preflight, solver, or checker was executed by this reviewer while assessing the recovery source.

## Final verification

The retained [recovery result](row-link-proof-recovery-result.json) reports **UNSAT_VERIFIED**, with checker exit code zero and no censor reason. Its [log](row-link-proof-recovery.log) reports `s VERIFIED` after reading the same 899-variable, 8076-clause formula and all 7965360 proof bytes. The log's SHA256 is `1e47df0686470c24c7fa5a7592b52f70d0f5d76276d8e75aa72de530ce3e006f`. The mathematical model, CNF, DRAT, recovery source, and source snapshot hashes were independently compared with their retained identities and agree. The recovery used the same checker binary as the first attempt.

The [recovery time report](row-link-proof-recovery.time) records 3.25 user plus 0.17 system CPU seconds, for 3.42 seconds. The complete route consumed 0.08 + 5.57 + 3.42 = **9.07 CPU seconds** at the external reports' displayed precision, including the censored first checker. The conservative combined peak RSS is 103251968 bytes for recovery, below the initial pilot's 106938368 bytes and the 200000000-byte allocation. The full route used one solver invocation and two sequential proof-checker invocations, with no repeated mathematical preflight.

The checked formula excludes \(W\ge81\) for every legal Boolean link on the fixed four-row red/blue/red/blue template with unit old-label weights. The 12 valid clone links already attain \(W=80\), so the exact maximum is

\[
\max W=80.
\]

This conclusion permits arbitrary new-label links, including loops, but retains the old seed and omits all \(xxi\) edges. At the maximum, the displayed integer-scale extension has margin \(-180M-5<0\) for every positive \(M\); it therefore cannot yield the requested strict counterexample. No claim is made about changing the old seed or its weight proportions, adding repeated-new-label edges, higher-order changes, or the unrestricted Turán conjecture.

Review complete and frozen after inspection of the recovery evidence. No further mathematical or native execution was performed or requested by this reviewer.
