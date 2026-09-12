# Distinct insertion at the cyclic baseline

## Result

Two new restrictions apply to insertion followed by deletion repair at the cyclic three-class baseline.

* At balanced macroclass weight totals, every positive-weight coalition inserted entirely within the macroclasses strictly lowers the numerator. The inserted edges may have repeated or distinct labels, and their number and support are unrestricted.
* At arbitrary nonnegative weights, no coalition consisting only of missing distinct-label triples that share a fixed pair can give density greater than \(5/9\). Every old-edge deletion repair is covered.

The second statement includes fixed pairs in one macroclass and in different macroclasses. It does not cover a coalition with additional new edges outside that common-pair pattern. The first statement allows simultaneous internal insertions in all three classes, but does not cover reverse-macrotype insertions.

These are analytic family exclusions, not conclusions from a parameter grid. The [independent review](distinct-insertion-frontier-review.md) verifies the full repair classification, quantitative loss bound, and weight-transfer argument; a second analyst independently challenged the main reductions. The [fixed checker](distinct-insertion-frontier.py) and [result](distinct-insertion-frontier-result.json) provide nine actual examples and exact minimum repairs. No counterexample was found.

## Setup

Partition the labels into macroclasses \(\mathcal A,\mathcal B,\mathcal C\), with weights totaling \(A,B,C\). The cyclic baseline contains precisely the macrotypes

\[
AAB,\qquad BBC,\qquad CCA,\qquad ABC.
\]

Its ordered numerator is

\[
K_0=3A^2B+3B^2C+3C^2A+6ABC.
\]

This is a pullback of the three-label cyclic template, so \(K_0\le5(A+B+C)^3/9\), with equality at \(A=B=C\). A repeated-label edge \(iij\) has weight \(3w_i^2w_j\), while a distinct edge \(ijk\) has weight \(6w_iw_jw_k\).

Write the final template as \((E_0\setminus D)\cup S\), where \(D\) contains only old edges and every edge of \(S\) is new and retained. Final legality always means the complete four-position predicate, including repeated labels. If protected insertions already contain a forbidden multiset, no deletion of old edges can repair them. The statements concern legal final templates and do not assume arbitrary insertion sets are feasible.

For strictness, remove zero-weight labels and zero-weight insertions first. Such insertions cannot contribute a positive numerator improvement; their repair obligations can only impose additional loss.

## Internal coalition bound

Let \(F_A\) be the retained new edges lying entirely in \(\mathcal A\), and let \(J_A\) be their ordered numerator. For each positive-weight successor label \(x\in\mathcal B\), put a pair \(ij\), with loops allowed, into \(D_x\) exactly when the old edge \(ijx\) was deleted. Define its ordered pair weight

\[
L_x=\sum_{ii\in D_x}w_i^2+
2\sum_{\substack{ij\in D_x\\i<j}}w_iw_j.
\]

Each inserted triple \(ijk\in F_A\) must contain one of these deleted pairs: otherwise the four positions \(i,j,k,x\) form a forbidden tetrahedron. Summing the pair-cover inequality over ordered triples gives

\[
J_A\le3A L_x.
\]

The corresponding old-edge loss is exactly \(3w_xL_x\).

The repeated positions make the inequality quantitatively strict. If a loop \(ii\) is deleted, the constant triple \(iii\), which cannot be inserted, contributes slack \(3w_i^3\). A deleted nonloop \(ij\) is counted at least twice on each permutation of \(iij\) and \(ijj\), while its insertion indicator is at most one. Those patterns are disjoint for different pairs. With

\[
\mu_A=\min_{i\in\mathcal A}w_i>0,
\]

one therefore has

\[
\begin{aligned}
3A L_x-J_A
&\ge3\sum_{ii\in D_x}w_i^3+
3\sum_{\substack{ij\in D_x\\i<j}}w_iw_j(w_i+w_j)\\
&\ge3\mu_A L_x.
\end{aligned}
\]

If \(J_A>0\), then \(A>\mu_A\). Summing over the successor class forces

\[
\operatorname{loss}(AAB)\ge\frac{B J_A}{A-\mu_A}.
\]

The analogous charges for \(\mathcal B\) and \(\mathcal C\) use disjoint old macrotypes. Extra old-edge deletions only strengthen the loss. Thus, even for unbalanced totals,

\[
K-K_0\le
\sum_{X:J_X>0}\left(1-\frac{X_{\rm successor}}{X-\mu_X}\right)J_X.
\]

At balanced positive totals \(A=B=C=s\), this becomes

\[
\boxed{\quad
K-K_0\le-\sum_{X:J_X>0}
\frac{\mu_X}{s-\mu_X}J_X<0.
\quad}
\]

This closes every positive internal-only coalition, including arbitrary mixtures of repeated and distinct inserted edges. In the unbalanced case, a positive change requires at least one active class with \(X_{\rm successor}<X-\mu_X\); this necessary condition is not an absolute density bound.

## Fixed pair in one class

Fix two distinct labels in \(\mathcal A\), with weights \(0<a\le b\). Insert the distinct triples containing this pair and one selected target from \(\mathcal A\setminus\{a,b\}\) or \(\mathcal C\). Let those target masses be \(y,z\), and put \(t=y+z>0\). These are all the missing distinct triples containing a same-class pair; a successor-class target already gives a baseline edge.

For each \(x\in\mathcal B\) and selected target \(c\), the four labels \(a,b,c,x\) require deletion from

\[
\{abx,acx,bcx\}.
\]

At fixed \(x\), deleting the common edge costs \(6ab w_x\). Keeping it forces a target-specific deletion for every \(c\), optimally choosing the lighter endpoint \(a\), at total cost \(6atw_x\). The exact successor loss is \(6aB\min(b,t)\).

For every unordered pair \(c,d\) of selected \(\mathcal C\) targets, including \(c=d\), the four positions \(a,b,c,d\) require deletion from \(\{acd,bcd\}\). Choosing the lighter endpoint gives total cost \(3az^2\). These old \(CCA\) edges are disjoint from the successor repair. All remaining possible new quartets retain an absent internal or reverse-macrotype face, so there is no additional obligation. In particular, all inserted triples share the fixed pair and cannot themselves form a four-face violation.

The exact best change is

\[
\boxed{\quad
\Delta=6ab(y+z)-6aB\min(b,y+z)-3az^2.
\quad}
\]

An optimal repair can make the same common-versus-spoke choice for every successor label. It is a pullback on the seven groups

\[
a,\ b,\ S_A,\ \mathcal A\setminus(\{a,b\}\cup S_A),\
\mathcal B,\ S_C,\ \mathcal C\setminus S_C.
\]

Every incidence, including repeated fine labels and different fine labels within one group, agrees with that grouped template. An optimal uniform repair exists; other tied optima need not be uniform.

The seven groups do not leave a counterexample mechanism. If \(\Delta\le0\), the baseline bound suffices. If \(\Delta>0\), let \(r\) be the residual \(\mathcal A\) mass. In

\[
\Delta=3a\bigl(2bt-2B\min(b,t)-z^2\bigr),
\]

the bracket is positive and independent of \(a\). Transfer residual mass into the lighter endpoint until \(r=0\) or \(a=b\). This keeps every macroclass mass fixed and increases the optimized numerator. If \(r=0\), at most six groups remain, so the [complete six-label theorem](six-label-complete.md) applies.

If \(a=b\), construct a different feasible template with a single center of weight \(x=2a\), inserting repeated edges from that center toward the same target sets. The [same-center repair formula](double-insertion.md) gives

\[
\Delta_{\rm repeated}
=3x^2t-3xB\min(x,2t)-3xz^2
=2\Delta.
\]

This is a dominating repeated-edge construction, not a literal quotient of the distinct-edge template. It has the same macroclass masses and denominator and is a pullback on at most six groups. Since \(\Delta>0\), its numerator is strictly higher; the six-label theorem bounds the original construction. This proves the arbitrary-weight exclusion.

At balanced totals the direct change itself is strictly negative. For \(t\le b\), \(\Delta/(3a)=2(b-s)t-z^2<0\). For \(t\ge b\), use \(y\le s-a-b\) to obtain

\[
\frac{\Delta}{3a}\le-(z-b)^2-2ab-b^2<0.
\]

## Fixed pair across classes

After cyclic relabeling, let the fixed labels have weights \(a,c\) in \(\mathcal A,\mathcal C\). The only missing distinct triples containing them have a selected third label in \(\mathcal A\setminus\{a\}\), of total mass \(y\).

The successor-label clauses \(\{abx,acx,bcx\}\) cost

\[
6B\min\bigl(ac,\min(a,c)y\bigr).
\]

The repeated quartets \(abcc\) give the separate star clauses \(\{acc,bcc\}\). Their exact cost is \(3c^2\min(a,y)\). Quartets with two selected targets retain absent \(AAA\) and \(AAC\) faces, so these two stars are complete. Hence

\[
\boxed{\quad
\Delta_{\rm cross}
=6acy-6B\min\bigl(ac,\min(a,c)y\bigr)-3c^2\min(a,y).
\quad}
\]

The optimum is a pullback on six groups: \(a,S_A,\mathcal A\setminus(\{a\}\cup S_A),\mathcal B,c,\mathcal C\setminus\{c\}\). The six-label theorem closes it at arbitrary weights. Together with the same-class argument, this exhausts the possible placements of a fixed pair.

A distinct-only insertion mechanism escaping this theorem must have no pair common to all its new triples. Adding further targets to a fixed pair cannot escape it. Coalitions with additional repeated insertions, and general patterns without a common pair, remain outside this argument.

## Fixed computation

The program uses the frozen literal four-multiset repair routine to solve only nine named weighted instances. It checks complete edge sets, exact optimal repair cost, and numerator before and after repair. No orientation enumeration or weight grid is run.

| Instance | Optimal \(\Delta K\) | Final \(9K-5N^3\) |
| --- | ---: | ---: |
| Same-class spoke, transfer exhausts residual | \(33\) | \(-1814\) |
| Same-class common, transfer equalizes endpoints | \(21\) | \(-1922\) |
| Same-class branch tie | \(6\) | \(-1647\) |
| Balanced same-class, multiple targets | \(-51\) | \(-459\) |
| Same-class with lighter second endpoint | \(24\) | \(-1485\) |
| Cross-class common repair | \(-18\) | \(-490\) |
| Cross-class spoke repair | \(48\) | \(-2237\) |
| Internal mixture in one macroclass | \(-111\) | \(-999\) |
| Internal cycles in all three classes | \(-279\) | \(-2511\) |

Five unbalanced instances improve their starting baseline. Their absolute margins remain negative: a positive local change must still pay the initial three-class deficit. All nine original certificates pass the complete receiver on 3,105 four-label multisets. The stored seven pair-star pullbacks are checked on every nonconstant fine-label triple position. Four prescribed weight transfers and the equal-endpoint repeated dominator also pass exact score and legality checks.

The largest exact hitting-set cache has 4,391 states, in the three-internal-cycle fixture. The two internal examples retain every pair-cover set and its quantitative slack. This is fixed validation of the proofs and implementation, not an exhaustive neighborhood claim or a search result over independent weights.

## Review and resource

The [independent review](distinct-insertion-frontier-review.md) contains the analytic audit and [separate exact replay](distinct-insertion-frontier-review.json). It verifies the repeated-label obligations, all-old repair clauses, pullback semantics, unchanged macroclass totals under transfer, and the distinction between a quotient and a dominating template. The proofs were reviewed before the producer ran.

The independent replay checks 31 stored or reconstructed receiver occurrences, totaling 8,604 four-multiset checks. Deduplicating identical weights and edge sets leaves 18 certificates and 4,743 multisets. It checks all nine stored repairs, seven analytic fan formulas, 11 internal pair-cover rows, 817 pullback positions including the repeated dominator, four transfers, and one repeated dominator. It does not rerun the hitting-set solver. The seven fan repair optima have independent formula proofs; the two internal instances independently validate the retained repairs and quantitative bounds.

There was one successful producer invocation, with no failed or censored run. It recorded 0.050488 process CPU seconds through its pre-export measurement and 28,459,008 bytes peak RSS. An external full-command report gave 0.05 user plus 0.01 system seconds at hundredth-second precision, with 28,901,376 bytes maximum RSS. The internal process counter includes startup through the measurement but excludes final JSON export and teardown; its wall counter starts inside the script. The external report also includes the `uv` wrapper.

The independent replay also passed on its first invocation, recording 0.041557 process CPU seconds before export and 26,034,176 bytes peak RSS. Its wrapper reported 0.04 user plus 0.00 system seconds at hundredth-second precision and 26,132,480 bytes maximum RSS. The two internal process measurements sum to 0.092045 seconds, with final exports and teardown excluded.

The producer installs a two-second soft CPU guard and three-second hard limit before substantive local imports. Its `finally` record protects the main invocation after imports and state initialization; it is not claimed to catch an earlier import failure. No such failure occurred. The review installs a one-second hard limit. Their hard limits sum to four seconds within the five-CPU-second route allocation. The [resource ledger](distinct-insertion-frontier-ledger.json) retains both successful invocations, commands, hashes, and measurement limits. Both use one worker and a 200 MB allowance. There was no external solver, native dependency, new search campaign, or change to an earlier file.

From the repository root, reproduce the fixed producer with:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project python research/weighted-template-counterexample/work/distinct-insertion-frontier.py
```

This overwrites only the new result JSON. Its source and mathematical dependency hashes are pinned in that result. Further work must leave the two excluded insertion families; the full strict-counterexample objective remains open.
