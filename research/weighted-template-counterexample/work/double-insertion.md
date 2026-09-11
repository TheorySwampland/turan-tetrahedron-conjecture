# Simultaneous insertion at the cyclic baseline

The single-insertion obstruction extends to an exact neighborhood theorem. At the balanced cyclic baseline with \(r\) unit-weight labels in each macroclass, no deletion repair retaining at most \(r\) new edges can improve density. In particular, at the 30-label baseline, the best repair retaining two insertions has \(\Delta K=-24\), and every repair retaining between one and ten new edges loses at least three numerator units.

A separate weighted calculation gives the exact repair cost for any collection of missing repeated edges with one common center. Such a collection always loses density when the three macroclass weight totals are balanced. Its optimally repaired template compresses to at most six labels, so the established six-label theorem also excludes a counterexample after arbitrary weight reoptimization, including reverse targets.

These are restrictions on a neighborhood and a specific family. They do not exclude arbitrary larger changes or all weighted templates.

## Setup

Use the [baseline](baseline-neighborhood.md) with cyclic macroclasses \(A\to B\to C\to A\), including precisely the macro edge types \(AAB,BBC,CCA,ABC\). For equal class sizes \(r\) and unit label weights, \(Q=3r\) and \(K_0=15r^3\). A repeated-label edge has numerator weight 3; a distinct-label edge has weight 6.

Write a repaired template as

\[
E=(E_0\setminus D)\cup S,
\qquad S\cap E_0=\varnothing,
\qquad k=|S|.
\]

Every edge in \(S\) is retained; \(D\) can be any set of old edges. This describes the final change even if an algorithm temporarily inserted other edges and later removed them. The repair is required to satisfy the full four-label-multiset predicate in [the foundation](foundation.md).

For a missing edge \(e\), let \(c_e\) be the exact minimum old-edge loss when only \(e\) is inserted and retained. The established baseline calculation gives:

| Insertion type | Added weight | \(c_e\) |
| --- | ---: | ---: |
| Repeated within one class | 3 | \(3r\) |
| Reverse repeated | 3 | \(3r+3\) |
| Distinct within one class | 6 | \(6r\) |
| Reverse distinct | 6 | \(6r+3\) |

Types requiring too many distinct labels are simply absent at small \(r\).

## Repair lower bound

For every \(e\in S\), the template \((E_0\setminus D)\cup\{e\}\) is a subtemplate of the legal repaired result. It is therefore legal, and

\[
\operatorname{loss}(D)\ge\max_{e\in S}c_e.
\]

This remains true when the optimal repairs for different inserted edges share deletions. Extra violations involving two or more new edges can only add obligations. Consequently

\[
\Delta K\le\sum_{e\in S}\operatorname{weight}(e)-\max_{e\in S}c_e.
\]

For two insertions, the repeated/repeated, repeated/distinct, and distinct/distinct bounds are respectively

\[
6-3r,\qquad 9-6r,\qquad 12-6r.
\]

For \(r\ge3\), the largest is \(6-3r\). It is attained by inserting \(aab,aac\), with \(a,b,c\in A\) distinct, and deleting all \(aax\), \(x\in B\). The only new outgoing fan has both targets in \(A\), where its distinct face is absent. No reciprocal arc is introduced, and no distinct edge is added. Thus the repair is legal, and its exact change is \(6-3r\).

## Exact insertion radius

For every \(r\ge1\), the best legal change with exactly \(k\) retained insertions, in the range \(1\le k\le r\), is

\[
\max\Delta K=
\begin{cases}
3(k-r),&1\le k<r,\\
-3,&k=r.
\end{cases}
\]

For \(k<r\), if every inserted edge is repeated, the gain is \(3k\), while the repair costs at least \(3r\). If any inserted edge is distinct, the gain is at most \(6k\) and the repair costs at least \(6r\), giving

\[
\Delta K\le6(k-r)\le3(k-r).
\]

Insert \(k\) internal arcs with one center \(a\in A\) and distinct targets in \(A\setminus\{a\}\), and delete the old arcs from \(a\) to \(B\). There are \(r-1\) possible targets. This attains \(3(k-r)\) and is legal because all new outgoing pairs have their distinct face wholly inside \(A\).

For \(k=r\), the same lower bound gives \(\Delta K\le0\). Equality is impossible, as follows.

* If all insertions are repeated, zero gain requires every insertion to be internal and the loss to be exactly \(3r\). For one internal insertion \(aab\), its \(r\) disjoint single-edge repair clauses are \(\{aax,abx\}\), \(x\in B\), with costs 3 and 6. Its unique minimum repair is therefore precisely the old fan \(\{aax:x\in B\}\). Every other insertion must have that same unique fan, hence the same center \(a\), but only \(r-1\) internal targets exist.
* If there is at least one distinct insertion, zero gain requires all \(r\) insertions to be distinct and internal. Otherwise either the gain is less than \(6r\), or one reverse distinct insertion forces loss at least \(6r+3\). Fix an inserted internal triple \(abc\subset A\). A repair of cost exactly \(6r\) deletes exactly one of \(abx,acx,bcx\) for each \(x\in B\), and nothing else. Every other inserted internal triple must lie in the same macroclass and contain the deleted pair of \(A\) labels for every \(x\). Already one fixed pair belongs to only \(r-2\) distinct triples of \(A\), fewer than the required \(r\). If internal distinct triples do not exist at the given \(r\), this case is absent.

All changes are multiples of three, so the upper bound improves to \(-3\). It is attained by inserting all \(r-1\) internal arcs from \(a\), together with one reverse arc \(a\to c\), \(c\in C\). Delete the \(r\) old arcs from \(a\) to \(B\) and the reciprocal old arc \(c\to a\). New target pairs are either wholly in \(A\), or one label in \(A\) and one in \(C\); their distinct faces with \(a\) are absent. There is only one new target in \(C\), so no further target-pair deletion is needed. The gain is \(3r\) and the loss is \(3r+3\).

## Weighted same-center formula

Allow arbitrary nonnegative weights and arbitrary macroclass totals. Fix a center \(a\in A\) of positive weight \(x\). Insert repeated edges \(aab\) for a collection of internal targets in \(A\setminus\{a\}\) of total weight \(y\), and reverse targets in \(C\) of total weight \(z\). Put \(t=y+z>0\), and let \(B\) denote the total weight of the successor macroclass.

The exact optimal change under deletion-only repair retaining all these insertions is

\[
\boxed{\Delta K=3x^2t-3xB\min(x,2t)-3xz^2.}
\]

For each successor label \(c\in B\), the repair clauses are \(\{aac,abc\}\), one for each selected target \(b\). They form a star: deleting the common edge \(aac\) costs \(3x^2w_c\); retaining it forces deletion of all spokes \(abc\), at cost \(6xtw_c\). The different successor labels have disjoint old-edge sets. Their total optimal cost is therefore \(3xB\min(x,2t)\).

Each selected reverse target \(b\in C\) also forces deletion of the old reciprocal edge \(abb\). Each pair of distinct selected reverse targets \(b,d\) forces deletion of the old distinct edge \(abd\). These deletions are disjoint from the successor repair groups, and their combined cost is

\[
3x\sum_{b\in C\text{ selected}}w_b^2
+6x\sum_{b<d\in C\text{ selected}}w_bw_d
=3xz^2.
\]

These are all new constraints. Internal/internal target pairs and internal/reverse target pairs have an absent distinct face already. Reverse/reverse target pairs have exactly the forced face deletions just described. The successor star choices remove every remaining outgoing fan. No opposite arc remains, and no distinct edge was added. This proves both the lower bound and an attaining legal repair.

When the three macroclass totals are balanced at \(s\), one has \(B=s\) and \(y\le s-x\). If \(2t\le x\), then

\[
\Delta K=3xt(x-2s)-3xz^2<0.
\]

If \(2t\ge x\), then

\[
\Delta K\le-3x(z^2-xz+x^2)
=-3x\left((z-x/2)^2+3x^2/4\right)
\le-\frac94x^3<0.
\]

Thus every such same-center repeated-edge coalition loses density at balanced macroclass totals, regardless of the number of targets or their individual positive weights. The strict statement requires \(x,t>0\); insertions supported only on zero-weight labels have zero density effect.

For unit weights, if there are \(i\) internal targets and \(j\) reverse targets, the formula simplifies to

\[
\Delta K=3(i+j-r-j^2)
=3\bigl(i-r-j(j-1)\bigr).
\]

Since \(i\le r-1\), this is at most \(-3\), including coalitions larger than the radius theorem covers.

## Arbitrary weights by compression

For internal targets only, \(z=0\). The cheaper successor-star branch is independent of the individual successor label, so an optimum can delete the common edge for every successor, or delete all spokes for every successor. At a tie, either uniform choice is optimal.

Group labels into

\[
\{a\},\quad S,\quad A\setminus(\{a\}\cup S),\quad B,\quad C.
\]

Using group labels \(0,1,2,3,4\), start with macro map \([0,0,0,1,2]\), insert `001`, and delete `003` in the common-edge branch or `013` in the spoke branch. The optimally repaired fine template is exactly the pullback of this five-label template. Empty groups have weight zero and may be dropped.

No group has an edge entirely within itself, so compression introduces no forbidden constant triple. Edge incidence is constant on the groups, including the distinction between a repeated fine label and two different fine labels in the same group. Expanding the weight sums preserves the density cubic exactly. This is a grouping argument valid for arbitrary real weights, not a denominator-grid approximation.

The established [five-label theorem](five-label-bound.md) bounds the compressed optimum by \(5/9\). Every other deletion repair has no greater density. Therefore this internal-fan family cannot yield a counterexample, even after arbitrary reoptimization of macroclass and individual weights.

The same reduction extends to reverse targets by using six groups:

\[
\{a\},\quad S_A,\quad A\setminus(\{a\}\cup S_A),\quad B,\quad S_C,\quad C\setminus S_C.
\]

Here \(S_A\) and \(S_C\) are the selected internal and reverse targets. Use group labels \(0,\ldots,5\), with macro map \([0,0,0,1,2,2]\). Starting from the grouped baseline, add `001` and `004`. In the common-edge branch delete `003`; in the spoke branch delete both `013` and `034`. In either branch delete `044`.

The `044` deletion represents both reciprocal edges and distinct faces between two selected predecessor labels. Its grouped contribution is exactly

\[
3x\left(\sum_{c\in S_C}w_c\right)^2
=3x\sum_{c\in S_C}w_c^2+6x\sum_{c<d\in S_C}w_cw_d.
\]

Every fine-label edge is present exactly when its group-label multiset is present in this six-label template. No group has an internal edge, and the grouped template remains formally admissible when some groups have weight zero. In particular, removing `044` eliminates the opposite arc to `004`; the common or spoke deletions eliminate the outgoing fans involving group 3; the faces on target groups 1 and 4 are either absent by their macrotype or removed explicitly. All other changes are deletions.

The full [six-label theorem](six-label-complete.md), with its [independent review](six-label-complete-review.md), therefore bounds the optimally repaired template by \(5/9\) at arbitrary real aggregate weights. Every other deletion repair is dominated by this optimum. **No coalition of missing repeated edges sharing one center can produce a counterexample by deletion-only repair, even after arbitrary reoptimization of all weights.** This conclusion does not restrict the original number of fine labels.

Away from balanced macroclass totals, a repair can increase density relative to its starting baseline while still remaining at most \(5/9\); the compression gives an absolute density bound, not a universal negative change. Coalitions with several centers or with inserted distinct-label edges remain outside this compression theorem.

## Exact computation and review

[double-insertion-check.py](double-insertion-check.py) uses only the Python standard library and the existing direct receiver. It enumerates all missing-edge pairs only at \(r=1,2\), where there are 3 and 276 pairs respectively. For each pair it constructs every newly complete four-label multiset literally, solves the resulting old-edge hitting problem by exact integer dynamic programming, and checks the repaired template with the independent receiver. It also verifies the radius attainment at \(r=2,3,10\), ten weighted instances of the same-center formula, and all internal-fan compressions in those instances.

The six-group extension checks 28 instances: the 25 earlier attainment/formula records and three additional fixtures covering empty residual groups, a branch tie, and the three-label boundary. For each, the receiver validates the grouped template, its exact numerator agrees with the fine template, and every nonconstant fine-label triple is compared directly with its group image. Across the instances, this checks 51,747 fine edge positions. These are implementation checks of the general analytic pullback argument; no finite weight grid is used to justify the arbitrary-real-weight conclusion.

| \(r\) | Missing-edge pairs | Feasible pairs | Best \(\Delta K\) |
| ---: | ---: | ---: | ---: |
| 1 | 3 | 3 | -3 |
| 2 | 276 | 273 | -3 |

The complete \(r=2\) optimum histogram is \(-3:12\), \(-6:48\), \(-9:90\), \(-12:99\), and \(-15:24\), with three infeasible pairs. Infeasibility means that the two inserted edges alone complete a forbidden multiset, so deleting old edges cannot retain both.

[double-insertion-result.json](double-insertion-result.json) stores every small pair, its exact optimum repair, the formula probes, receiver output, and a full 30-label certificate attaining the best pair change \(-24\). No source-scale pair scan was needed. The result at that scale follows from the analytic bound and the checked attaining witness.

An independent child audited the repair lower bound, the exact radius theorem including its equality cases, all extra same-center constraints, the weighted formula, and both compression reductions. It also reviewed the full-multiset clause construction and exact hitting-set recursion, including the handling of duplicate faces, infeasible retained pairs, and joint-insertion constraints. No discrepancy was found. The arbitrary-weight compression theorem explicitly depends on the existing six-label theorem; no new five- or six-label classification was run.

The initial experiment completed successfully in 0.328611 process CPU seconds and 0.340244 wall seconds, with peak RSS 38,502,400 bytes. Observed machine load averages before this attempt were 3.40, 3.99, and 4.95. A second attempt checked only the new six-group compression, preserving the earlier pair/hitting-set results; it used 0.289755 process CPU seconds and 0.300738 wall seconds, peaking at 30,720,000 resident bytes. Its recorded load averages were approximately 1.99, 2.65, and 3.54.

The cumulative ledger in the JSON retains both source hashes and both successful attempts: total measured process CPU time is 0.618366 seconds, with peak RSS 38,502,400 bytes across the two runs. Each used one worker and an 18-second process-CPU guard; the campaign stayed within the aggregate 20-second and 200-MB limits. There was no heavy dependency installation, large pair scan, failed run, or censored computation. The environment was CPython 3.14.6 on macOS 26.5.2 arm64.

Reproduce from the repository root:

```sh
UV_CACHE_DIR=/private/tmp/turan-double-insertion-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-double-insertion-pycache uv run --no-project python research/weighted-template-counterexample/work/double-insertion-check.py --output /private/tmp/double-insertion-recheck.json
```

This command regenerates all mathematical results, including the six-group checks, in one small run. The stored two-attempt history instead used `--refresh-compression` on the existing output for its second attempt. Compare mathematical fields, ignoring timing and historical process metadata. The output records the receiver hash as well as the source hash. Current SHA-256 hashes are:

* `double-insertion-check.py`: `36b1e84b52bb8ec63c85309a014a8f19340d3fe9480416f27919394d5ac195f7`.
* `double-insertion-result.json`: `a2eec1a9c6c2c59fdaf2b45e3d22d33715f7e1a6056cb821e1e0f78035b4d0ae`.
