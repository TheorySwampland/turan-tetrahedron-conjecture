# Optimal variance and two further complete families

## Status

The strict counterexample objective remains open. The best verified limiting density is still \(5/9\). This continuation determines the optimal coefficient in the joint single-missing-pair variance inequality and closes the full adjacent-pair families \(001/111\) and \(101/111\). Twenty of the twenty-eight two-type pairs are now excluded at arbitrary finite support and nonnegative real weights.

The continuation also gives a necessary extremizer structure for \(001/100\), two continuous repeated-insertion exclusions at balanced macroclass totals, a complete mixed-repair test at balanced integer denominator twelve, and an exact scalar endpoint filter. These results narrow the remaining task; they do not provide its required strict ordinary blow-up improvement. The [previous report](conditioned-variance-report.md) records the state at commit `a581c0b`, and the [entry](../ENTRY.md) retains the unchanged objective.

## Optimal single-pair coefficient

For one missing pair, merge its endpoints into a part and keep the remaining labels as singleton parts. Let \(N>0\) be total mass, \(Q\) the part second moment, \(F\) the template numerator, and

\[
\mu=\frac{N^2-Q}{2N},\qquad V=\sum_iw_i(d_i-\mu)^2,
\]

where \(d_i\) is the actual outgoing repeated-edge score. The [optimal coefficient theorem](../work/pair-variance-optimal.md), with [independent review](../work/pair-variance-optimal-review.md), proves

\[
\frac59N^3-F\ge\frac{3}{4N}(Q-N^2/3)^2+\beta_*V,
\qquad 2.07<\beta_*<2.08.
\]

This is the largest possible universal coefficient with the displayed moment term fixed. Its exact definition is

\[
\beta_*=3-\frac{b_*-b_*^2-2/9}{b_*^3(3/4-b_*)},
\qquad72b_*^3-135b_*^2+86b_*-18=0,
\]

where \(11/24<b_*<23/50\). The derivative of the cubic is strictly positive, so this root is uniquely specified. Rational bisection proves the stated decimal enclosure without a floating-point optimization.

The proof reduces the negative cubic-moment remainder to two heavy parts. Uniform incidence between them admits a stronger coefficient. Mixed incidence reduces, by retaining nonnegative portions of the actual masses and minimizing compatible score intervals, to a three-label path. Its split variance is an explicit square plus \(b^3(3/4-b)\), leaving precisely the one-variable maximization above. Every reduction is an inequality on actual scores; no independently chosen flow relaxation is treated as a realized template.

Sharpness is attained by the legal path with weights

\[
(w_M,w_c,w_B)=(b_*/2,\ 1-3b_*/2,\ b_*),
\]

and edges \(ccB,BBM,McB\). Rational approximations also rule out any larger coefficient for rational templates. The separate rational fixture \((11,15,22)\) checks the normalization and sharpness mechanism; it is not a counterexample to the density conjecture.

For the designated-arc target, let the merged marked weight be \(s\), its outgoing tail mass \(p<s\), the other endpoint weight \(z>0\), and incoming mass \(u>0\). The theorem gives the strict sufficient region

\[
z\le\frac{\beta_*su}{3(s+u)}.
\]

In particular, \(z\le69su/[100(s+u)]\) suffices. The coefficient is optimal for the joint inequality; this incoming region is not asserted to be optimal. The earlier obstruction using exact variance concerns the coefficient-two formula only and cannot be transferred unchanged to this stronger formula. The unrestricted designated-arc target remains open.

The primary and separate independent verifiers check eleven polynomial identities, the root enclosure, and 96 actual templates on 3,600 four-label multisets. The arbitrary-support conclusion follows from the analytic reduction, with an actual equality template certifying optimality.

## Complete family exclusion

The [full \(001/111\) theorem](../work/sink-closure.md), with [external assembly review](../work/sink-closure-external-review.md), treats arbitrary tournaments within and between its two tail groups. After collapsing the equal-incidence core pair, write their masses as \(u,p\), the endpoint weights as \(s,z\), and assume \(s>p>0\). For the collapsed complete tournament, let \(S=\sum_iw_i^3+3\sum_iw_id_i^2\) be its energy. The target is

\[
S\ge\frac49N^3+3zp^2.
\]

Three mass ranges cover the whole domain. For \(u\le p/2\), a shift from the matching boundary has positive derivative. For \(p/2\le u\le2s\), the actual incoming-group external mean permits an atom comparison. The outgoing group needs a threshold correction when its external mean falls below half its mass; keeping that correction makes the subsequent cross-flow minimization valid. A realizable boundary or a positive polynomial remainder then closes the range. For \(u\ge2s\), internal energy with its explicit stability penalty gives another complete cone certificate when \(z\ge p\); the earlier conditioned bound handles \(z<p\). Zero masses reduce to earlier matching cases.

Five successful exact invocations retain the expansion, threshold identities, matching-boundary calculation, positive cone certificate, and five complete fixtures with 1,290 multiset checks. Independent source and analytic reviews verify the assembly without adding a search campaign. This is the nineteenth complete two-type exclusion.

The [full \(101/111\) theorem](../work/symmetric-private.md), with [independent review](../work/symmetric-private-review.md), closes all four optimal deletion covers. For positive core weights \(x,y,z\), private-cover optimality selects the appropriate largest core weight. The shared cover is affine under a fixed core sum; its zero-slope equality case is ruled out by the ordinary-tournament equality classification. An earlier theorem covers private \(bc\). Actual one-pair completions and positive square remainders settle private \(ab\) and the larger incoming-mass portion of private \(ac\).

The remaining private-\(ac\) branch is strictly concave in a core split. Its boundary is already covered, so only an interior stationary domain remains. The marked-tournament theorem gives a polynomial lower bound there. A rational map covers the entire closed domain by a cube; splitting one coordinate at \(1/2\) gives 192 strictly positive tensor Bernstein coefficients, with exact minima \(5/8\) and \(59/40\). An independent implementation reconstructs the polynomial directly and converts each half-cube separately. This certifies positivity throughout the real domain, including its boundary.

Thus \(101/111\) is strictly below \(5/9\) when all three core weights are positive, and is bounded by matching on a zero-core boundary. Absent types, cover ties, and positive-total normalization are explicitly handled. This is the twentieth complete pair. Twelve exact identities and 3,707 template objects covering 421,777 multisets passed both the primary fixture invocation and a separate replay. Those finite fixtures check the implementation; the complete proof and coefficient certificate establish arbitrary-support scope.

## Complementary tail restriction

The [\(001/100\) analysis](../work/complementary-tail.md), with [independent review](../work/complementary-tail-review.md), leaves that family open but substantially restricts a hypothetical maximizing counterexample. Let core weights be \((x,y,z)\), with types \(I=001\) and \(P=100\). Choose a counterexample maximizer among templates with support bounded by that of the proposed counterexample, then minimize its positive support. A legal core interchange gives \(x\le z\).

For each \(P\)-label of weight \(q_j\), moving all its weight to the middle core label gives an exact endpoint gain. Maximality and minimal positive support force

\[
q_j>y+2(z-x)+\sum_{j\to k\text{ in the tail}}w_k.
\]

Consequently the \(P\)-tournament is transitive. In its descending order, every weight exceeds a fixed positive offset plus the sum of all later \(P\)-weights and its outgoing \(I\)-weight. If it has \(m\) labels and total mass \(v\), then

\[
v>(2^m-1)\{y+2(z-x)\}.
\]

These are necessary conditions on the selected extremizer. They do not directly exclude every arbitrary input containing a \(P\)-cycle. Two further legal flips give moment-and-flow exclusions, but a retained six-label example has a strict interior core maximum. A separate scalar example satisfying weaker moment restrictions is unrealizable because it violates an actual directed product-square constraint. Both examples explain limits of specific reductions and are not counterexample candidates. Thirteen identities and 58 complete receiver objects covering 7,697 multisets verify the transformations and fixtures.

## Nonuniform repeated insertion

The [continuous insertion theorem](../work/nonuniform-insertion.md), with [independent review](../work/nonuniform-insertion-review.md), treats a cyclic baseline whose three macroclasses have equal total weight, allowing arbitrary finite support and real nonnegative weights. It proves two conclusions. First, a repeated-only modification cannot improve density if every active reverse target has weight at most its source weight. This includes equal active-center weights with arbitrary passive weights. Second, every prescribed all-common repair is nonimproving, even when a spoke choice would be cheaper.

The all-common proof optimizes internal insertions and bounds the reverse-subset reward by the largest available predecessor-center weight. A telescoping class bound and a cyclic cubic identity complete the comparison. Nonempty equality on positive support is the canonical switch of three equal-weight centers, with full internal fans and only the predecessor center as a reverse target. The proof distinguishes actual common deletions from unused formal designations; restoring unforced old arcs after removing an unused designation cannot decrease the numerator.

A remaining balanced real-weight improvement would require both a genuinely cheaper spoke branch and a common center receiving sufficiently large credit from a heavier active reverse target. A spoke center's own redistributed contribution is negative, but its effect on another center prevents simply removing it from the argument. Arbitrary real-weight mixed repairs therefore remain open.

The [separate mixed-repair test](../work/nonuniform-insertion-mixed.md), with [independent source and coverage review](../work/nonuniform-insertion-mixed-review.md), closes all positive integer weights with macroclass totals \((4,4,4)\). A strict spoke center must have weight three or four and exactly one unit-weight target. Exhausting these choices, all common-center designations, and all reverse subsets gives 4,878 optimized heterogeneous profiles; all are strictly negative. The all-common check separately covers 2,055 optimized profiles, and the continuous theorems justify the skipped cases.

The exact maximum change for every repeated-only move at this balanced denominator twelve is zero, attained by the empty move. The nonempty strict-spoke family has exact maximum \(\Delta K=-45\), attained by a retained legal template of density \(305/576\). This finite result does not exclude all denominator-twelve templates, unbalanced macro totals, or insertion of distinct-label triples. Every optimized value was compared with a literal repaired edge set; all retained case-best templates passed the complete receiver. The independent review checked coverage, source, counts, and attainment without independently replaying the enumeration.

## Scalar endpoint frontier

The [endpoint frontier](../work/endpoint-frontier.md), with [independent review](../work/endpoint-frontier-review.md), eliminates the continuous second endpoint row by completing a square. Keeping the actual outgoing-subset mass gives a two-branch lower envelope for the tail third moment in terms of its second moment. After splitting at the moment transition and clipped row transitions, each piece is a rational convex quadratic. The API returns its exact minimum over supplied closed intervals. A negative relaxed value is not an assertion that atom counts, moments, or endpoint rows can be realized.

A new analytic theorem excludes equal endpoint weights whenever the actual tail second moment is at most one fifth of squared tail mass. This includes five or more equally weighted tail atoms. A separate near-cycle calculation shows that its negative unanimous endpoint branch already satisfies the coefficient-two incoming exclusion. An actual three-type fixture attains both the relaxed moment envelope and the continuous row center, but still has a positive endpoint gap.

All five named actual fixtures fail the pinned residual conjunction. The sole negative actual-cubic endpoint value is \(-91/33\); its coefficient-two incoming gap is \(480771/4975>0\). Independent review checks the full five-template receivers on 926 multisets, all recorded predicates and numerical bounds, five exact all-cut optimality certificates, and 48 scalar pieces across 21 domains. The conjunction is explicitly the coefficient-two version at launch, before the concurrent improvements in this report. No weight campaign or tail search ran, and no global infeasibility conclusion follows.

## Resource and validation

All six work groups finished their stated local allocations. The table reports process-CPU snapshots through measurement, before final export and shutdown. It does not measure all investigation or tool overhead. Calibration is included within the corresponding producer reading. Bookkeeping and source-only reviews are separate from mathematical execution.

| Work group | Recorded CPU seconds | Peak retained RSS bytes | Execution and limit |
| --- | ---: | ---: | --- |
| Optimal single-pair coefficient | 0.081784 | 27,033,600 | One producer and one independent verifier; separate five- and two-second allocations. |
| Complete \(001/111\) | 0.121484 | 22,298,624 | Five exact invocations and source-only independent assembly reviews, within five seconds. |
| Complete \(101/111\) | 0.786757 | 23,707,648 | Three primary runs, independent coefficient reconstruction, and separate fixture replay, within five seconds. |
| Complementary \(001/100\) | 0.028587, plus unmeasured startup failure | 23,298,048 | One successful mathematical run; one-second conservative failure allowance gives 1.028587 accounted seconds within five. |
| Nonuniform repeated insertion | 0.846588 | 39,682,048 | Two complete exact runs, each with a three-second scan allocation, within ten aggregate seconds. |
| Scalar endpoint frontier | 0.227636, plus unmeasured initial import failure | 29,999,104 | Two producer and two reviewer invocations; their configured CPU limits total six seconds within ten. |

The insertion route's later cumulative process-time read is 0.846589 seconds; its one-microsecond difference from the sum of displayed individual readings is preserved. All routes used one worker per mathematical invocation and allocations of approximately 200 MB or less as specified in their notes. The unmeasured setup failures prevent claiming a measured route-wide RSS maximum for their groups.

Three failed invocations remain recorded. The complementary checker initially failed while installing an unsupported macOS address-space limit, before mathematical work. The endpoint producer initially failed to locate an imported local helper. Its reviewer later failed on a serialized rational-string input expected to be numeric. Each failed source and error record is preserved; the corrected endpoint reviewer parses its copied input without changing the producer result. The one-second complementary allowance is an accounting estimate, while the endpoint ledger charges the complete configured hard CPU limits. Neither charge is presented as a measured runtime. No additional mathematical invocation is hidden by these successful-result summaries.

The rejected fixed-active-set insertion shortcut, infeasible complementary scalar profile, and negative raw monomial coefficients in the stationary proof are separately retained as diagnostic outcomes. They are not strict legal counterexamples. No earlier result or timing record was overwritten. Commits isolate each frozen work group by explicit path so concurrent work is not included accidentally.

A separate read-only synthesis review checked this report and the updated README against all six groups. Assembly checks parsed nineteen Python sources and twenty-one JSON records among the fifty-eight changed or new files, verified 331 local Markdown links, and checked display-math spacing and control characters. Of 197 recorded SHA-256 occurrences, 195 match 69 distinct retained files; the other two identify explicitly historical proof-document snapshots and were verified by reversing their documented backlink-only edits in memory. No mathematical producer was rerun for these assembly checks.

## Remaining task

The eight unexcluded two-type pairs are

\[
001/100,\quad010/111,\quad011/100,\quad011/101,
\]

\[
011/110,\quad011/111,\quad100/111,\quad101/110.
\]

The earlier complete three-type family \(\{000,110,111\}\) remains excluded. Other families with three or more positive tail types, more general overlapping missing graphs, balanced mixed repairs at arbitrary real weights, and unbalanced insertion patterns remain open. The global necessary conditions are unchanged: at least seven positive labels, at least four missing pairs on exactly seven positive labels, and primitive rational denominator at least twelve under the previously stated finite-bound premises.

Further work should use the optimal coefficient and both newly complete families when forming the residual conjunction. The complementary-tail extremizer restriction provides a structural route for one remaining pair; the scalar API separates necessary endpoint feasibility from actual atom and flow realization. A successful outcome still requires a complete legal construction with strict density above \(5/9\) and its ordinary simple-hypergraph blow-up argument.
