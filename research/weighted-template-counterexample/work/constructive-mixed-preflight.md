# Mixed cyclic insertion preflight

Status: analytic and source-review **PASS** for the nine-insertion candidate in [the mechanism note](constructive-mixed.md) and [the producer](constructive-mixed.py). Initial preflight performed no mathematical execution or search. A second independent analytic and source review confirmed the clause structure, constructor, and state count. The subsequently authorized certificate replay is recorded below.

## Legality

Retain all nine insertions \(aac,bba,ccb,ppa,qqb,rrc,apc,bqa,crb\). The repeated multisets \(aacc,aabb,bbcc\) force deletion of \(cca,aab,bbc\).

Before these deletions there are exactly 33 newly complete four-label multisets: six with macroclass pattern \(2+2\), eighteen with pattern \(2+1+1\), and nine with pattern \(3+1\). The forced deletions discharge nine, leaving 24 clauses.

An internal insertion \(ppa\) creates exactly the clauses \(ppy\lor apy\) for \(y\in B\), with cyclic analogues. A fourth label in \(A\) leaves a missing all-\(A\) face. A fourth label in \(C\) leaves \(ppy\) absent, including the possible mixed-insertion multiset \(ppac\), whose face \(ppc\) is absent.

For the \(q\)-arm, the surviving clauses are precisely

\[
(aaq\lor acq),\quad(ppq\lor apq),\quad(acq\lor apq\lor pcq),\quad(qqc\lor bcq),\quad(abc\lor acq\lor bcq).
\]

A disjunction denotes old edges from which at least one must be deleted. The three residual arms contain the first three corresponding clauses, giving nine further clauses.

## Exact repair

Using the mechanism note's edge-cost notation, the local branches are

\[
A=U+\min(J,V),\qquad B=H+\min(V,J+W),\qquad R=\min(J_c,D).
\]

The three core edge supports are listed below. Each row is disjoint from the others, and their only shared edge outside the table is \(abc\).

| Arm | Old edge support |
| --- | --- |
| \(q\) | \(aaq,ppq,acq,apq,pcq,bcq,qqc\) |
| \(r\) | \(bbr,qqr,abr,bqr,aqr,acr,arr\) |
| \(p\) | \(ccp,rrp,bcp,crp,bpr,abp,bpp\) |

The residual supports and forced deletions are also disjoint. Consequently the exact core cost is

\[
C=\min\left(T+\sum_i[\min(A_i,B_i)+R_i],\ \sum_i\min(A_i+R_i,B_i+D_i)\right).
\]

The stated residual cost \(\beta F_a+\gamma F_b+\alpha F_c\) and complete numerator change follow. These identities hold at all nonnegative weights, including zero-weight boundaries. Deleting additional old edges cannot improve the objective.

## Source review

The producer's `delta()` matches this formula. `ARMS` implements the stated cyclic rotation, and `build()` realizes both central branches and every private minimum using the corresponding old-edge sets. Its literal receiver checks every four-label multiset and verifies the score change against the formula. No constructor, coefficient, or index defect was found by source inspection.

The grid generator lists the positive compositions of 12 into three parts. It has \(10+9+\cdots+1=55\) rows and therefore exactly \(55^3=166375\) planned states. The three fixed fixtures also have balanced macroclass totals.

The producer configures seven-second soft and eight-second hard process-CPU limits and a five-second search guard. Together with the one-second replay hard limit, the configured process limits total nine CPU seconds. The 200 MB allowance is assessed through observed memory usage rather than enforced. A hard CPU kill cannot execute the `finally` export; the mechanism note now states that limitation and external command logs preserve invocation outcomes. The recorded `ru_maxrss` byte interpretation is appropriate to Darwin.

## Preliminary discard

The earlier six-insertion proposal omitted \(ppa,qqb,rrc\). Holding the centers fixed, its optimized change is separately convex under transfers \(p\leftrightarrow\alpha\), \(q\leftrightarrow\beta\), and \(r\leftrightarrow\gamma\): insertion gain is affine in each transfer and optimal repair cost is concave. Successive endpoint choices leave at most six positive labels, bringing that proposal within the existing six-support exclusion. It was discarded before execution.

The nine-insertion PASS establishes complete legality constraints and an exact realizable objective. It does not establish a density improvement or an arbitrary-weight exclusion.

## Replay

After the producer finished, its parent authorized one independent retained-certificate replay. [The replay source](constructive-mixed-replay.py) received a second static review before that single invocation. It imports the literal receiver from `template.py`, never imports the producer, and does not rerun the grid or optimize weights.

[The replay result](constructive-mixed-replay-result.json) is **PASS**. All ten retained certificate occurrences passed all 495 four-label multisets each, for 4,950 literal checks and zero violations. All nine inserted edges are retained. Every stored inspection, exact numerator change, and exact margin matched direct reception. Source hashes match the executed producer and receiver.

The producer reports 166,375 visited states and zero positive changes. Replay verifies the consistency of those counters with the retained best and the declared grid size; it does not independently recompute the grid's values or establish that the reported best is globally optimal over that grid.

The retained best has

\[
(a,p,\alpha,b,q,\beta,c,r,\gamma)=(1,1,10,1,1,10,1,1,10),
\]

\[
\Delta=-279,\qquad K=25641,\qquad Q=36,\qquad K/Q^3=2849/5184,\qquad 9K-5Q^3=-2511.
\]

The replay used 0.149641 process-CPU seconds before export and recorded peak RSS of 35,864,576 bytes. [Its external command log](constructive-mixed-replay-command.log) records successful exit, 0.16 user CPU seconds, 0.02 system CPU seconds, 0.19 elapsed seconds, and peak RSS of 35,897,344 bytes. It followed the producer sequentially and stayed below its one-CPU-second hard limit and the 200 MB route allowance. No retry or additional mathematical run was performed.
