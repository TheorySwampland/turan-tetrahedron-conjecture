# Residual designated-arc feasibility study

## Result

No seed passed the complete conjunction of the existing exterior restrictions, elementary and structural exclusions, and rational energy bounds. The two completed stages generated 24,000 positive integer-weight tournaments on 7–12 labels, at total weight \(N=720\). Among the 668 marked arcs surviving the inexpensive prefix, the cubic endpoint bound alone excluded all 668. No optimization trajectory in the requested residual region was started.

This is a finite feasibility diagnostic, not a proof that the residual region is empty or that the unrestricted counterexample does not exist. The [probe record](two-mark-residual-probe-result.json) and [guided record](two-mark-residual-guided-result.json) retain six boundary fixtures each, with full orientations, weights, exact bound values, and ordinary-template receivers. They were chosen by the smallest maximum bound margin at each support size among prefix survivors. They are excluded diagnostic fixtures, not feasible seeds, local optima, or counterexamples.

The implementation is [two-mark-residual.py](two-mark-residual.py). The separate [retrospective checker](two-mark-residual-retrospective.py) and [record](two-mark-residual-retrospective.json) apply subsequently completed theorems without changing the as-run filters. The [independent review](two-mark-residual-review.md) reconstructs the saved objects and arithmetic without importing the producer or rerunning a seed campaign.

## Target and normalization

For a complete tournament with weights \(w_i>0\), outgoing scores \(d_i=\sum_{i\to j}w_j\), and designated arc \(M\to c\), put

\[
N=\sum_iw_i,\quad s=w_M,\quad z=w_c,\quad p=d_M-z,\quad
S=\sum_iw_i^3+3\sum_iw_id_i^2.
\]

The substantive regime is \(0<p<s\), \(z>0\). The exact integer target is

\[
H=9S-4N^3-27zp^2<0.
\]

The [inverse split](two-mark-collapse-reduction.md) replaces \(M\) by core labels \(a,b\) of weights \(p,s-p\), retaining \(c\) of weight \(z\). The two new labels inherit \(M\)'s incidence toward every tail label; the core has only \(b\to c\), with \(ab,ac\) missing. Saturation gives the exact numerator

\[
K=N^3-S+3zp^2,\qquad 9K-5N^3=-H.
\]

Every saved object has positive integer weights and all four-label multisets checked, including repeated labels. The original support is one larger than the tournament support, hence 8–13 in this study. Dividing the weights by 720 gives rational probability weights; the signs of every degree-three comparison are unchanged.

## Method and fixed filter version

Both stages use the same exact conjunction. First, the frozen [exterior implementation](two-mark-exterior.py) requires the point to be outside every closed balanced-directed-triangle \(L^1\) ball of radius \(1/30\), to have \(9S<5N^3\), and to lie strictly between its small- and large-second-moment thresholds. At \(N=720\), the triangle distance is computed as \(2(N-\sum_{i\in C}\min(w_i,240))\), and must exceed 24 for every directed triangle \(C\). The moment interval is the exact integer version of

\[
\frac{9-4\sqrt2}{21}<\frac{\sum_iw_i^2}{N^2}<\frac35.
\]

Every oriented arc of a globally accepted tournament is then considered. The inexpensive prefix rejects source configurations, elementary core completions, the unanimous \(000/111\) family, the all-vertex marked bound, the marked reversal bound, small missing-pair second moment, two heavy singleton parts outside the marked pair, incoming variance, partial type compression, two exact incidence switches, global stability, and the previously established pure \(001/110\) strip and uniform-cross cases. The exact ordered predicates are retained in the source and in each saved fixture's `all_cheap_checks`. A rejection count refers to the first applicable predicate, not to every theorem applying at that point.

The main sources are the [marked theorem](marked-tournament.md), [small-part-moment theorem](quantitative-pair.md), [incoming variance bound](quantitative-pair-incoming.md), [compression theorem](type-compression.md), [alternating-group bound](alternating-group-hard.md), and the two-outside-heavy case of the [heavy-vertex theorem](pair-heavy-bound.md). Only that last theorem's two-outside-heavy case was in the as-run conjunction; its broader regions were classified retrospectively.

Two direct extensions make the prefix stronger without assuming a new theorem for unrestricted matching templates. Write \(y=s-p\), \(u=N-s-z-p\), and let \(Q_{\mathrm{part}},R_{\mathrm{part}}\) be the second and third moments of the parts \(\{M,c\}\) and the other singleton labels. The exact part-moment identity and incoming-score Jensen inequality give

\[
S-\frac49N^3-3zp^2
\ge R_{\mathrm{part}}-NQ_{\mathrm{part}}+\frac29N^3
+\frac{(3Q_{\mathrm{part}}-N^2)^2}{12N}
+3\left(\frac{su}{s+u}-z\right)y^2.
\]

This retains the actual part cubic moment, whose contribution can be negative; it does not replace that contribution by zero when two parts are heavy. The separate `full_incoming_variance` predicate does use the nonnegative capped-part contribution, and therefore requires at most one part heavier than \(N/3\).

For the incidence switches, index the tail by \(\sigma\in\{000,001,110,111\}\), and write \(h_\sigma=\sum_\sigma w_i\), \(D_\sigma=\sum_\sigma w_id_i\), and \(r=d_c\). Reversing the \(c\)-incidence of types \(001,110\) produces a \(000/111\) tail and changes the energy by

\[
S_{\mathrm{old}}-S_{\mathrm{new}}
=3z\{r^2-p^2-2D_{001}+2D_{110}-z(h_{001}+h_{110})\}.
\]

Reversing the \(c\)-incidence of types \(001,111\) makes \(c\) a sink toward the entire tail and changes it by

\[
S_{\mathrm{old}}-S_{\mathrm{new}}
=3z\{r^2-2(D_{001}+D_{111})-zr\}.
\]

Both preserve \(p\), so a nonnegative change reduces the target to the corresponding excluded family. These identities are calibrated against direct energies; their validity follows by expanding the changed endpoint and tail scores.

## Rational energy stage

Every prefix survivor is tested against nine rational lower bounds for \(S\), all compared with the same target \(4N^3/9+3zp^2\):

* The global internal-energy bound from [the moment frontier](tournament-moment-frontier.md).
* The joint-variance, cubic-moment, and actual-cubic bounds using the aggregate tail score.
* The corresponding three bounds using the actual score sum in each nonempty incidence group.
* The pooled-tail internal-energy bound, with all fixed endpoint offsets retained.
* A sum of expanded group-versus-complement bounds, using the actual group flows.

For example, let \(t=N-s-z\), \(Q=\sum_iw_i^2\),

\[
C=sd_M^2+zd_c^2,\qquad
K_T=\frac{N^2-Q}{2}-sd_M-zd_c,
\]

and let \(M(h,q)\) be the rational supporting-line lower bound for a cubic moment from the frozen frontier API. The cubic endpoint bound is

\[
S\ge s^3+z^3+
\max\left\{M(t,Q-s^2-z^2),\ \sum_\sigma M(h_\sigma,Q_\sigma)\right\}
+3\left(C+\frac{K_T^2}{t}\right).
\]

Replacing \(K_T^2/t\) by \(\sum_\sigma D_\sigma^2/h_\sigma\) gives the group version. This uses the actual tournament's group score sums. They are feasible for the [all-cut score program](two-endpoint-bound.md), so their energy is at least that program's optimum. Thus requiring all three actual-group bounds to fail also forces the corresponding all-cut bounds to fail. Every retained fixture additionally stores a direct exact all-cut evaluation.

The expanded group bound applies the [group-energy inequalities](adjacent-type-energy.md) to one group and its entire tail complement. For a group of mass \(h\), second moment \(q\), common outgoing endpoint offset \(L\), complement mass \(b\), complement second moment \(q_b\), and outgoing crossflow \(A\), it uses the maximum of the direct score-mean cubic bound and

\[
I(h,q)+3hL^2+3L(h^2-q)+6LA
+3\max\left\{\frac{A^2}{h},\ bA-\frac h2(b^2-q_b)\right\}
+3\max\left\{0,\frac{A^2}{b}-bq\right\},
\]

where \(I\) is the rational internal-energy API. Empty complements are handled separately. Crossflow is computed from the actual orientation, never optimized independently of its weights or arcs. A full-conjunction seed would require every bound-minus-target value to be strictly negative. None did.

## Seed construction and completed coverage

The deterministic seeds are 20260912040 for the probe and 20260912041 for the guided refinement. Each stage completed 500 seeds for each of the 24 combinations of support \(7,\ldots,12\) and these four regimes:

* A uniformly sampled positive integer composition of 720 with a random tournament.
* Three near-balanced major weights forming a directed triangle, with positive outside mass from 14 through 180 distributed among the remaining labels.
* Four random major weights and remaining individual weights between 1 and 8.
* Three groups of total weight 240 each, with cyclic cross incidence and random internal orientations and positive weights.

The guided stage first performs at most 20 steepest energy-decreasing arc flips at fixed weights. For \(a\to b\), the exact change is

\[
\Delta S=3w_aw_b\{2(d_b-d_a)+w_a+w_b\}.
\]

It stops the repair when no negative change exists. These moves construct seeds before applying the unchanged conjunction; they are not optimization trajectories constrained to that conjunction. The guided stage made 127,311 such flips. The two stages have distinct random seeds but can produce identical tournaments or repeated equivalent configurations; the seed counts are not uniqueness counts.

| Quantity | Probe | Guided |
| --- | ---: | ---: |
| Completed seeds | 12,000 | 12,000 |
| Global exterior pass | 3,658 | 8,788 |
| First global energy rejection | 8,342 | 3,212 |
| Oriented arcs examined after global pass | 140,671 | 341,033 |
| Arcs with \(0<p<s\) | 16,826 | 57,305 |
| Ineligible arcs | 123,845 | 283,728 |
| Inexpensive-prefix survivors | 305 | 363 |
| Full-conjunction survivors | 0 | 0 |
| Retained boundary fixtures | 6 | 6 |

All planned seeds completed in both successful stages; no start or arc scan was censored by a time limit. The earlier failed 12-seed partial invocation is recorded separately and is not added to these coverage counts.

The first inexpensive rejection counts are:

| Predicate | Probe | Guided |
| --- | ---: | ---: |
| Source | 19 | 1,901 |
| Elementary \(c\) completion | 387 | 378 |
| Elementary \(b\) completion | 461 | 1,770 |
| Unanimous tail | 33 | 604 |
| All-vertex marked | 2,056 | 17,833 |
| Marked reversal | 36 | 1 |
| Small part moment | 4,824 | 16,273 |
| Full incoming variance | 342 | 3,185 |
| Exact part cubic plus incoming variance | 4,944 | 11,317 |
| Partial type compression | 2,378 | 2,710 |
| Global stability | 1,041 | 939 |
| Pure alternating uniform \(I\to P\) | 0 | 31 |

Every omitted first-rejection predicate has count zero. These rows sum to the interior-arc counts minus the prefix-survivor counts.

Among the prefix survivors, independent bound closure counts are:

| Bound | Probe | Guided |
| --- | ---: | ---: |
| Global internal energy | 301 | 346 |
| Joint endpoint | 35 | 101 |
| Cubic endpoint | 305 | 363 |
| Actual cubic endpoint | 305 | 363 |
| Joint actual-group | 280 | 118 |
| Cubic actual-group | 305 | 363 |
| Actual cubic actual-group | 305 | 363 |
| Pooled tail | 305 | 363 |
| Expanded group | 305 | 363 |

The largest margin came from the expanded group, actual-cubic group, and cubic group bounds on respectively 255, 34, and 16 probe records, and 1, 344, and 18 guided records. These counts show which bound was largest; the simpler cubic endpoint bound already rejected every one.

## Exact retained fixture

The following are unnormalized exact values. The final column is the positive lower-bound margin \(B_{\mathrm{cubic\ endpoint}}-(4N^3/9+3zp^2)\); a positive value certifies exclusion. Complete weights, orientations, all other bounds, and receivers are in the result files.

| Stage | Tournament labels | \(9K-5N^3\) | Cubic endpoint gap |
| --- | ---: | ---: | ---: |
| Probe | 7 | \(-29807595\) | \(662113665/251\) |
| Probe | 8 | \(-30057831\) | \(78939047/28\) |
| Probe | 9 | \(-28614600\) | \(670235382/251\) |
| Probe | 10 | \(-27030483\) | \(1998588457/753\) |
| Probe | 11 | \(-29766609\) | \(264431897/84\) |
| Probe | 12 | \(-33137370\) | \(4284868565/1506\) |
| Guided | 7 | \(-65005308\) | \(2009251620/281\) |
| Guided | 8 | \(-28444635\) | \(799176855/253\) |
| Guided | 9 | \(-21147372\) | \(584606503/249\) |
| Guided | 10 | \(-24175665\) | \(1007210873/375\) |
| Guided | 11 | \(-24129252\) | \(671713750/251\) |
| Guided | 12 | \(-22738590\) | \(631207107/250\) |

These are minima of the maximum of the nine bound margins within the sampled prefix survivors at each size, not minima of the cubic endpoint margin or of \(H\). The closest saved raw target gap is the guided nine-label fixture, with original-template density deficit \(21147372/(9\cdot720^3)>0\).

## Retrospective theorem version

After the two stages were frozen, the 12 boundary fixtures were classified against the completed [arc-transfer envelope](arc-transfer-envelope.md), the full [heavy-vertex theorem](pair-heavy-bound.md), the [dominating-arc theorem](dominating-arc.md) and its small-cyclic-mass shift condition, and the [alternating extension](alternating-extension.md). None of those predicates certifies any of the 12 fixtures. All have positive cyclic intermediate mass \(c\to i\to M\), and none has two individual heavy vertices.

The endpoint-transfer envelope is strictly negative on every fixture. The exact shift from the matching endpoint \(s=p\) is also strictly negative, while the matching endpoint itself has a positive deficit. The retrospective checker verifies both transfer identities directly. This supplies concrete distinctions between the newer certificates and the cubic endpoint bound; it does not show that either family contains the other on arbitrary tournaments.

The retrospective result preserves the exact coefficients, margins, predicates, and hashes of the newly completed theorem notes. It changes neither seed generation nor a recorded rejection count.

## Calibration, failure, and resource

Each successful producer invocation first checked all 24 size/regime generators, 67 actual marked tournament fixtures, 603 rational bound values, and 134 exact orientation-switch identities. It compared the two endpoint bounds to the frozen implementation and verified that the group bounds dominate the corresponding exact all-cut bounds. Both saved collections then passed the full ordinary receiver: 5,726 four-label multisets per stage, hence 11,452 across 12 saved templates.

The independent replay passed all 12 templates and 11,452 multisets, 108 rational bounds, 24 direct incidence-switch identities, and 12 exact all-cut KKT certificates. It independently reconstructed all 12 retrospective records, 108 predicates, and 24 transfer identities. It checked aggregate counter consistency for the unsaved seeds without rerunning those seeds, their repair trajectories, or the producer calibration. Thus the finite campaign's global counts remain recorded execution evidence, while every retained object has a separate exact replay.

The [failure ledger](two-mark-residual-failure.json) preserves two setup failures. The first failed before a seed campaign because a pure-two-group branch accepted a sole-group fixture and accessed an absent group. Requiring both groups corrected it. The second passed an earlier calibration, then failed while constructing seed index 12 because one composition call omitted its random-generator argument. Seed indices 0–11 had completed, but their stage counters and full invocation CPU were not retained. The call was corrected and all 24 size/regime generator fixtures were added to calibration before either retained stage. The successful calibration inside the second failed invocation used 0.054507 recorded CPU seconds. Neither failed invocation has a complete retained CPU timer; their source hashes and limitations are explicit.

The allocation was one process at a time, 40 aggregate process CPU seconds and 200 MB, with no external solver, native compilation, new dependency, or permission escalation. The initial machine check found eight logical CPUs and load averages approximately 3.40/3.99/4.95. The successful probe recorded 2.718/2.995/3.779; the guided stage recorded 2.225/2.760/3.611. Both finished by seed count, before their respective 5- and 8-second study limits and 15- and 25-second wall limits.

| Successful invocation | Study CPU seconds | Recorded body CPU seconds | Peak RSS bytes |
| --- | ---: | ---: | ---: |
| Probe | 1.808283 | 1.863558 | 27,344,896 |
| Guided | 3.723246 | 3.778744 | 27,410,432 |
| Retrospective check | Not a search | 0.001856 | 26,001,408 |
| Independent replay | Not a search | 0.024337 | Not retained |

The four recorded successful bodies sum to 5.668495 CPU seconds. Their timers include calibration and final checks where applicable but exclude interpreter and import startup. The successful 0.054507-second calibration inside the second failed invocation is additional, making the full retained CPU subtotal 5.723002 seconds. The remaining body time of both failed producer invocations is unmeasured. A reviewer-only initial replay also failed because its group ordering differed from the stored all-cut evaluator's incoming-bit ordering; this was corrected without changing any producer data. Its [separate failure ledger](two-mark-residual-review-failure.json) records a tool wall interval of 0.083561084 seconds but no process CPU timer, and that wall interval is not added as CPU. Consequently the resource totals are explicit measured subtotals, not an exact aggregate for every invocation. The review also did not retain an RSS measurement; the maximum retained RSS across the other successful invocations is 27,410,432 bytes.

The successful source and results are frozen before independent replay. Source and dependency hashes are retained in each JSON record; the retrospective record additionally pins the heavy-vertex proof that was not included in the producer's original dependency list. No old source, result, root report, or other-unit file was changed by this route.

## Reproduction and next scope

From the repository root, the original successful producer commands were:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project research/weighted-template-counterexample/work/two-mark-residual.py --phase probe --seeds 12000 --cpu 5 --wall 15
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project research/weighted-template-counterexample/work/two-mark-residual.py --phase guided --seeds 12000 --cpu 8 --wall 25 --energy-flips 20
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project research/weighted-template-counterexample/work/two-mark-residual-retrospective.py
```

These commands write their fixed result filenames; preserve the frozen records before reproducing in a separate checkout. Timed execution can stop at different counts on a slower machine, although both retained stages completed their deterministic seed count here.

The requested conjunction was never relaxed. The bounded second stage improved global energy feasibility but produced no residual seed, so the authorized refinement ended. A useful next attempt must construct actual orientations and weights that defeat the cubic endpoint bound together with the other certificates, or prove that some of these inequalities already cover a larger region. More restarts of these seed families are not supported by a surviving example from this study.
