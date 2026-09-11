# Adjacent missing-pair search

This campaign searches exactly two adjacent missing pairs on seven through twelve positive-weight labels. It follows the arbitrary-support matching exclusion and the continuous six-label exclusion in the [extension report](../output/extension-report.md). Its purpose is an actual strict weighted counterexample in a surviving class. A failed finite search supplies no upper bound for that class.

The [program](adjacent-search.py) and [result](adjacent-search-result.json) retain complete pair orientations, integer weights, emitted templates, exact margins, restart parameters, and resource measurements. No six-label orientations are searched.

## Representation

The missing pairs are fixed as \(01,02\); every other unordered pair has exactly one arc. An arc \(a\to b\) means the repeated edge \(aab\). Distinct triples are initially included whenever they have no source of outdegree two. The only possibly complete tetrahedra are \(012d\), where \(0\to d\) and \(1,2,d\) form a directed cycle. Let \(S\) be that set of labels and \(T=\sum_{d\in S}z_d\).

The [shared-face repair formula](missing-pair.md) is applied exactly. All conflict clauses share the triple \(012\), and their other three possible deletions are disjoint. At fixed orientation and weights the optimal numerator is

\[
\begin{aligned}
K={}&Q^3-\sum_i z_i^3-3\sum_i z_i d_i^2
-3z_0z_1(z_0+z_1)-3z_0z_2(z_0+z_2)\\
&-6\min(z_0z_1z_2,\ z_0z_1T,\ z_0z_2T,\ z_1z_2T),
\qquad d_i=\sum_{i\to j}z_j.
\end{aligned}
\]

The emitted template deletes either \(012\) or a cheapest other face independently for each conflict. Every saved incumbent is then checked by [the full multiset receiver](template.py), which does not depend on the conflict reduction. Integer arithmetic is used for scoring, choosing the deletion branch, and the acceptance test \(9K>5Q^3\).

## Exact coordinate step

At fixed orientation, \(S\) is fixed and \(T\) is linear in the weights. Thus \(K\) is the maximum of four cubic polynomials, one for each term in the minimum repair cost. If all weights except \(z_a,z_b\) are fixed and \(z_a+z_b=s\), write \(z_a=t,z_b=s-t\). Maximizing \(K\) over allowed integer \(t\) reduces to independently maximizing four ordinary cubics. Branch intersections need no separate candidates, because maxima over the branch and coordinate commute.

For one branch, let \(v_j=f(j)\), \(j=0,1,2,3\). Its polynomial is

\[
6f(t)=At^3+Bt^2+Ct+6v_0,
\]

where

\[
A=v_3-3v_2+3v_1-v_0,\quad
B=3(v_2-2v_1+v_0)-3A,\quad
C=6(v_1-v_0)-A-B.
\]

For \(A\ne0\), the stationary roots are \((-B\pm\sqrt{B^2-3AC})/(3A)\). Replacing the square root by its integer floor changes either root by less than \(1/(3|A|)\), including when \(A<0\). Testing the approximate floor and its two neighboring integers on each side therefore includes the integer candidates adjacent to each true stationary root. The interval endpoints are also tested. When \(A=0\), the quadratic root \(-C/(2B)\) is treated similarly if \(B\ne0\); otherwise endpoints suffice. A negative discriminant also leaves only endpoint candidates.

All coefficient construction and root bracketing use exact integers. Evaluating a branch at interpolation points outside the feasible weight interval is a formal polynomial operation; only the final selected coordinate must satisfy the positive-weight constraints. The code never sends those interpolation vectors to the template receiver.

Each coordinate step obtains the global integer maximum along that one coordinate. Alternating coordinates, repair branches, and orientations is a heuristic global search. In particular, the final two coordinate sweeps do not certify global optimality or terminal stationarity for every coordinate.

## Campaign design

The committed campaign uses denominator \(Q=3600\), support sizes \(7,8,9,10,11,12\), twelve deterministic seeds per size, and 16,000 iterations per restart. There are 72 restarts and 1,152,000 iteration slots.

Six restarts per size require every integer weight to be at least one. The other six require every weight to be at least \(\lfloor3600/(12m)\rfloor\), retaining a more distributed positive support. Initial weights alternate between equal and seeded unequal vectors. The initial orientation is random, cyclic between three color classes with remaining pairs filled, or a similarly filled Kostochka threshold orientation. Filling pairs is essential here: these are general repeated-edge orientation seeds with exactly the specified two missing pairs, and their legality comes from the shared-face repair and multiset check.

Every twelfth iteration applies an exact coordinate step to a random label pair. Other iterations evaluate four orientation proposals and select the best proposal before annealing acceptance. A proposal reverses one, two, or three independently selected existing arcs, with respective probabilities \(0.7,0.2,0.1\). This permits coordinated changes beyond an individual arc reversal. The score-energy change is updated at the endpoints, and the small conflict set is recomputed. Three cooling cycles permit some lower-density transitions. Floating arithmetic is restricted to these search probabilities; it has no role in the final certificate predicate.

At the end of each restart, up to two shuffled coordinate sweeps polish that restart's best saved state. The search does not enumerate all orientations: even at seven labels there are \(2^{19}\) possible orientations, and at twelve labels there are \(2^{64}\). Recorded proposal counts can include revisited states and do not represent distinct-state coverage.

Reproduce from the repository root:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache uv run --no-project research/weighted-template-counterexample/work/adjacent-search.py
```

The result includes the complete command arguments and source SHA-256. It reports CPU time and peak resident memory for the one-process implementation. A short prototype campaign preceded this recorded campaign and is not counted as an additional persistent result.

## Result

No strict counterexample was found. The campaign took 34.84 CPU seconds and 28,573,696 bytes of peak resident memory on the recorded macOS environment. It evaluated 4,223,808 orientation proposals and performed 101,200 exact integer coordinate maximizations.

The best saved template has seven positive labels and

\[
z=(1199,2,3,1201,1,1193,1),\quad Q=3600,\quad K=25911360120,
\]

\[
\frac{K}{Q^3}=\frac{215928001}{388800000}
=\frac59-\frac{71999}{388800000},
\qquad 9K-5Q^3=-77758920.
\]

Its outgoing-neighbor bitmasks are \((8,112,114,118,65,81,1)\), with bit \(j\) indicating an arc to label \(j\). The full template is retained in the result and passes all 210 four-label multisets. Its conflict set \(S\) is empty, so no deletion is needed after saturation.

| Support | Best density with minimum weight 1 | Best density with distributed minimum |
| --- | --- | --- |
| 7 | \(215928001/388800000\) | \(4261144493/7776000000\) |
| 8 | \(1079460011/1944000000\) | \(2827815601/5184000000\) |
| 9 | \(35531843/64000000\) | \(2818894933/5184000000\) |
| 10 | \(8632795627/15552000000\) | \(2811643433/5184000000\) |
| 11 | \(179819857/324000000\) | \(1683968573/3110400000\) |
| 12 | \(4314954469/7776000000\) | \(2800857917/5184000000\) |

All twelve size-and-minimum winners have empty \(S\). Their weights concentrate on three large labels, with smaller but positive additional weights. This is an observed attraction toward the known three-label boundary, not a theorem about optimal weights. Six of the 72 saved restart incumbents have nonempty \(S\); the best of those has nine labels, \(S=\{4\}\), and density \(4317118837/7776000000\), with exact margin \(-155582802\). The campaign is not a constrained optimization of that subregion and provides no separate optimum certificate for it.

## Independent check

The program exhausts all 272 orientations of the adjacent missing-pair class on four and five labels, using seeded positive integer weights. For each it compares the four-branch score with the explicit repaired template and runs the full multiset predicate. It also compares the proposed integer coordinate maximum against complete coordinate enumeration for every label pair, giving 2,656 coordinate cases. These calibration supports are small correctness checks, not new density searches or a claimed exclusion.

An independent reviewer rederived the shared-face repair, the four-cubic formulation, and the exact root-bracketing argument. A separate temporary implementation checked 10,000 seeded integer cubics, including negative and zero leading coefficients, against complete integer interval enumeration in 0.117 CPU seconds. The reviewer confirmed that branch intersections require no extra candidate and that negative interpolation weights are legitimate only inside the polynomial calculation.

After the final campaign, the reviewer independently reconstructed eligibility, repair costs, and exact scores for all 72 saved orientations, checked every emitted certificate with the full multiset predicate, verified the source hash, and reran the persistent 272-orientation calibration. A temporary probe also compared 7,200 random multiarc incremental-energy updates with complete recomputation. All passed in approximately 0.38 CPU seconds. These temporary probes are supplementary review evidence; the committed calibration and candidate data provide the persistent reproducible checks.

## Limitation

This representation optimizes the distinct-edge set exactly at any visited orientation and weights. It does not search other missing graphs, continuous weights between grid points, all orientations, or every integer weight vector. Even a strong near-threshold candidate remains merely an incumbent unless the full strict integer margin is positive. The arbitrary-support analytic adjacent-pair problem remains separate from this bounded search.
