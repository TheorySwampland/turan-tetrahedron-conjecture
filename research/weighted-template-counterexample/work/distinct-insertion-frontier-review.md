# Independent review of internal and common-pair insertion

## Status and scope

The analytic arguments below pass independent review. The internal-only theorem applies to arbitrary finite support at balanced cyclic macroclass masses. Every distinct-only insertion coalition sharing a fixed pair is excluded at arbitrary nonnegative weights, using the established [complete six-label theorem](six-label-complete.md). Neither statement excludes every coalition involving distinct insertions across macroclasses.

All legality statements use four positions with repeated template labels allowed. Remove zero-weight labels before asserting strictness or defining a minimum atom weight. No numerical search was used to derive these results. A separate analytic reviewer also verified the internal pair-cover argument and its quantitative slack.

Write the cyclic macroclasses as \(\mathcal A,\mathcal B,\mathcal C\), with masses \(A,B,C\). The baseline contains exactly the macrotypes \(AAB,BBC,CCA,ABC\), including repeated labels when the macrotype permits them. Its ordered numerator is

\[
K_0=3A^2B+3B^2C+3C^2A+6ABC.
\]

The baseline is a pullback of the three-label cyclic template, so \(9K_0\le 5(A+B+C)^3\). At \(A=B=C=s\), equality holds.

## Arbitrary internal insertion

Consider any legal final template obtained by deleting old edges and adding edges entirely within individual macroclasses. Let \(F_A\) be the retained additions within \(\mathcal A\), and let \(J_A\) be their ordered weighted numerator. This formulation does not assert that an arbitrary protected set \(F_A\) is feasible: four positions entirely within \(\mathcal A\) may already obstruct it.

For every positive-weight label \(x\in\mathcal B\), let \(D_x\) be the unordered pairs \(ij\) from \(\mathcal A\), with loops allowed, for which the old edge \(ijx\) is deleted. Define

\[
L_x=\sum_{ii\in D_x}w_i^2+2\sum_{\substack{ij\in D_x\\i<j}}w_iw_j.
\]

Every inserted \(ijk\in F_A\) contains at least one pair from \(D_x\). Otherwise all four faces of \((i,j,k,x)\) would be present. If \(d_{ij}\) is the pair deletion indicator and \(f_{ijk}\) the insertion indicator, this gives the ordered pointwise inequality

\[
f_{ijk}\le d_{ij}+d_{ik}+d_{jk},
\qquad J_A\le3A L_x.
\]

The deleted old numerator associated with \(x\) is exactly \(3w_xL_x\): a loop has three ordered realizations, and an off-diagonal pair has six. Summing over \(x\) therefore forces loss at least \((B/A)J_A\) in macrotype \(AAB\).

There is useful strict slack. Put \(\mu_A=\min_{i\in\mathcal A:w_i>0}w_i\). In the ordered sum for \(3A L_x-J_A\), a deleted loop \(ii\) contributes at least \(3w_i^3\) on \((i,i,i)\), because a constant triple is forbidden. A deleted off-diagonal pair \(ij\) is counted twice on each permutation of \((i,i,j)\) and \((i,j,j)\), whereas the insertion indicator is at most one. These disjoint repeated patterns give

\[
\begin{aligned}
3A L_x-J_A
&\ge3\sum_{ii\in D_x}w_i^3
+3\sum_{\substack{ij\in D_x\\i<j}}w_iw_j(w_i+w_j)\\
&\ge3\mu_A L_x.
\end{aligned}
\]

Consequently, whenever \(J_A>0\),

\[
\operatorname{loss}(AAB)\ge\frac{B}{A-\mu_A}J_A.
\]

The denominator is positive: a class with just one positive atom cannot contain a positive-weight legal internal edge. The corresponding charged losses for the other two classes are \(BBC\) and \(CCA\), which are disjoint from \(AAB\). Simultaneous internal insertions cannot reduce any of these forced losses. Additional deletions only decrease the final numerator.

In particular, at balanced positive masses \(A=B=C=s\),

\[
K-K_0\le
-\sum_{X\in\{A,B,C\}:J_X>0}
\frac{\mu_X}{s-\mu_X}J_X<0
\]

whenever there is a positive-weight insertion. This excludes every nonempty positive-weight internal-only coalition at the balanced cyclic baseline, with arbitrary repeated and distinct insertions and arbitrary finite support. Additions supported only on zero-weight labels do not imply strictness.

## Exact mixed common-pair repair

Fix distinct labels \(a,b\in\mathcal A\), also writing \(a,b\) for their weights, with \(0<a\le b\). Let \(S_A\subseteq\mathcal A\setminus\{a,b\}\) and \(S_C\subseteq\mathcal C\) have masses \(y,z\). Set \(t=y+z\). Protect precisely the new distinct triples \(abc\) for \(c\in S_A\cup S_C\). Only old edges may be deleted; no other absent edges are inserted.

The insertion numerator is \(6ab t\). The following two families are all the new four-position obstructions.

* For \(x\in\mathcal B\) and a selected target \(c\), the four labels \(a,b,c,x\) force deletion from \(\{abx,acx,bcx\}\). At fixed \(x\), deleting the common edge costs \(6ab w_x\). If that edge is retained, at least one of the two target-specific edges is needed for each \(c\); choosing \(acx\) uniformly is cheapest and costs \(6a t w_x\). The exact total for these clauses is \(6aB\min(b,t)\).
* For \(c,d\in S_C\), allowing \(c=d\), the four positions \((a,b,c,d)\) force deletion from \(\{acd,bcd\}\). Different unordered target pairs give disjoint old edges. Choosing the \(a\)-edge uniformly is cheapest. Including both diagonal and off-diagonal pairs gives total cost \(3az^2\).

The first family deletes \(AAB\) or \(ABC\) edges; the second deletes \(CCA\) edges. Hence their costs are independent. A quartet with one selected target in \(\mathcal A\) and one in \(\mathcal C\) still has its other two \(AAC\) faces absent. Quartets entirely within \(\mathcal A\) have an absent internal face. Repeating \(a\) or \(b\) leaves an absent internal repeated edge, and a repeated selected \(\mathcal C\) target is exactly the diagonal case in the second family. Any new violation must contain an inserted edge, so this also establishes sufficiency of the stated repairs.

The optimal net change is therefore exactly

\[
\boxed{\Delta=6ab(y+z)-6aB\min(b,y+z)-3az^2.}
\]

A uniform optimal repair is a pullback on the seven groups

\[
a,\ b,\ S_A,\ \mathcal A\setminus(\{a,b\}\cup S_A),\ \mathcal B,\ S_C,\ \mathcal C\setminus S_C.
\]

This is an existence assertion for an optimal uniform repair; arbitrary optimum repairs need not be uniform. No irreducibility claim about the seven groups is needed. If either target group is empty, there are at most six groups.

At balanced macroclass masses the mixed fan already strictly loses. For \(t\le b\),

\[
\frac{\Delta}{3a}=2(b-s)t-z^2<0
\]

when \(t>0\). For \(t\ge b\), use \(y\le s-a-b\) to obtain

\[
\frac{\Delta}{3a}
=2b(t-s)-z^2
\le-(z-b)^2-2ab-b^2<0.
\]

## Arbitrary-weight closure of the distinct fan

The seven-group description can be reduced further by domination. If \(\Delta\le0\), the cyclic baseline bound already suffices. Suppose \(\Delta>0\), and let \(r\) be the residual mass in \(\mathcal A\setminus(\{a,b\}\cup S_A)\). Write

\[
\Delta=3a\bigl(2bt-2B\min(b,t)-z^2\bigr).
\]

Transfer residual mass into the lighter endpoint \(a\), keeping \(b,y,z,B,C\) fixed, until either \(r=0\) or \(a=b\). The macroclass masses and total mass stay fixed, so \(K_0\) is unchanged. The parenthesized coefficient is positive and independent of \(a\), including its branch threshold. Thus the optimal numerator increases throughout the transfer. A zero residual group leaves a legal template on at most six groups and invokes the six-label theorem.

At the other endpoint, \(a=b\), use a different feasible template: replace the two equal endpoints by a single center of weight \(x=2a\), and insert the repeated edges \(xxc\) toward the same target groups. The new \(\mathcal B\)-clauses are \(\{xxv,xcv\}\). Their common-edge cost is \(3x^2B\), and their target-specific cost is \(6xtB\). The selected \(\mathcal C\)-pair clauses force deletion of all \(xcd\), of total cost \(3xz^2\). The same absent-face checks as above show that these repairs are sufficient. Hence

\[
\Delta_{\rm rep}
=3x^2t-3xB\min(x,2t)-3xz^2
=2\Delta\qquad(x=2a=b+a).
\]

This repeated-center template is a pullback on at most six groups: the center, \(S_A\), residual \(\mathcal A\), \(\mathcal B\), \(S_C\), and residual \(\mathcal C\). It is a dominating construction, not a literal quotient of the original distinct-edge template. It preserves \(K_0\) and total mass and has strictly larger gain when \(\Delta>0\). The six-label theorem therefore bounds the original template as well. A second analytic reviewer independently checked both the transfer and the repeated-center legality argument.

Thus no protected common-pair distinct fan with targets in \(\mathcal A\cup\mathcal C\), under any old-edge deletion repair and arbitrary finite nonnegative weights, has density exceeding \(5/9\). A distinct-insertion coalition escaping this argument needs a different support pattern; merely enlarging either target group or its number of atoms does not escape it.

## Cross-class fixed pair

The remaining fixed-pair case has \(a\in\mathcal A\) and \(c\in\mathcal C\), after cyclic relabeling. The only absent distinct triples containing this pair have their third label \(b\) in \(\mathcal A\setminus\{a\}\). Let the selected target set have mass \(y\). Targets in \(\mathcal B\) or \(\mathcal C\) already give baseline edges and are not insertions.

For every \(x\in\mathcal B\), the clauses are \(\{abx,acx,bcx\}\). Deleting the common edge \(acx\) costs \(6acw_x\), while uniformly taking the cheaper target-specific edge costs \(6\min(a,c)yw_x\). On the repeated quartet \((a,b,c,c)\), the clause is \(\{acc,bcc\}\). The common-edge choice costs \(3ac^2\), and all target-specific choices cost \(3yc^2\). The two clause families use disjoint old edges, so the exact gain after minimum repair is

\[
\boxed{\Delta_{\rm cross}
=6acy-6B\min\bigl(ac,\min(a,c)y\bigr)-3c^2\min(a,y).}
\]

These are all the obstructions: two distinct selected targets leave both an internal \(AAA\) face and an absent \(AAC\) face; an unselected target leaves its corresponding fixed-pair triple absent; repeating either \(\mathcal A\) endpoint leaves an absent internal repeated face. Repeating \(c\) is the second clause family already included above.

The uniform optimum is a pullback on the six groups \(a,S_A,\mathcal A\setminus(\{a\}\cup S_A),\mathcal B,c,\mathcal C\setminus\{c\}\). Hence the six-label theorem directly excludes this case at arbitrary weights. A fixed pair is either in one macroclass or in two macroclasses, and cyclic relabeling covers every placement. Together with the preceding section, this proves the claimed exclusion of all distinct-only insertion coalitions sharing a pair. It allows arbitrary deletion of old edges but no additional new edges outside that specified coalition.

## Verification record

The statements above were derived analytically before fixed-fixture execution. The producer source was independently inspected before its first invocation, including the seven-group mapping, both cross-pair branches, transfer termination, and use of the different repeated-center template. No mathematical implementation defect was found on its fixed input scope. A prelaunch resource clarification noted that imports precede the invocation's `try/finally`, so that recorder does not cover a hypothetical import failure. No such failure occurred.

The [independent checker](distinct-insertion-frontier-review.py) then replayed the frozen [producer result](distinct-insertion-frontier-result.json), importing no producer or previous checker implementation. Its [result](distinct-insertion-frontier-review.json) is `PASS` on its first invocation. It verifies all nine named fixtures: five same-class-pair fans, two cross-class-pair fans, and two internal coalitions.

The replay contains 31 receiver occurrences and 8,604 literal four-label-multiset checks. Identical weight-and-edge certificates are sometimes retained in several roles; deduplicating those exact certificates leaves 18 certificates and 4,743 four-multiset checks. These counts include original and grouped certificates, separately reconstructed stored repairs, four prescribed transfer endpoints, and the repeated dominator with its grouped representation. The nine original certificates alone account for 3,105 multisets.

The checker independently reconstructs all nine stored repair costs and reduced obstruction-clause counts, all seven fan formulas, 11 internal pair-cover records, and 817 pullback positions. Every protected insertion is retained, every recorded deletion is an old edge, and every resulting template is legal. The four transfer endpoints preserve macroclass masses and do not decrease the gain; the one repeated dominator doubles its equal-endpoint distinct gain. All nine original absolute margins \(9K-5N^3\) are strictly negative, including the five fixtures with positive improvement over an unbalanced baseline.

No hitting-set solver or campaign was rerun. The seven fan optimum values are independently certified by the analytic clause lower bounds and legal repairs. For the two internal fixtures, the replay checks the retained repair and strict quantitative bound; it does not separately enumerate all repairs to reproduce minimum-cost optimality. The frozen producer's exact dynamic program was audited: branching on a still-uncovered clause covers every feasible choice, and selecting an old edge removes every clause containing it, preventing repeated charging of that edge.

The internal fixture gains are \(-111\) and \(-279\), compared with quantitative upper bounds \(-69/5\) and \(-63\). The latter bounds establish strict loss without needing the repair to be optimal.

The sole reviewer process used 0.041557 CPU seconds through its final measurement and peaked at 26,034,176 resident bytes. Its external wrapper reported 0.04 user and 0.00 system seconds, rounded, and 26,132,480 resident bytes. The process installed a one-second hard CPU limit before its substantive imports. There were no failed reviewer invocations. The final measurement includes process startup but precedes JSON export and teardown; the record explicitly states that imports before the main guard are outside its failure recorder.

The producer's corresponding available process counter is 0.050488 seconds, giving a measured subtotal of 0.092045 CPU seconds before the respective exports and teardowns. This is not an exact total including those later intervals. The configured hard-limit sum is three seconds for the single producer plus one second for the single reviewer, within the route's five-second allocation; both observed resident peaks are below 200 MB. Shell inspection and analytic proof work are separate from these mathematical Python process counters.

Frozen SHA-256 values are:

* Producer source: `ae8a6933384e7731ca6a9f78483c7a7071700f6f6538cc91416835adfbe70165`.
* Producer result: `9618a5a22d59b4b507587291d8fb74a69ba5df9461d7b6a2e4d11f2782b291f2`.
* Independent checker: `12a1d0178c461a2de3120ad28b944d2508899435805e01c06419d3909567002d`.
* Independent result: `8e2f0d3b6b819787bd17c3efa2e4a4eeb8a8bdb168d0201dd03bf6b56ea92260`.

All five recorded producer dependencies were hash-checked against their current bytes. The finite fixtures verify the implementation and examples; the family-wide conclusions use the proofs above and the previously established six-label theorem.
