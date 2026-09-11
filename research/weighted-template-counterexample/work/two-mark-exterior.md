# Exterior designated-arc search

No counterexample was found. Exact best-improvement sweeps replaced the earlier stochastic moves, and a second campaign imposed the new missing-pair moment restriction. All six final points are stationary for the specified integer neighborhoods. Retrospective cubic endpoint bounds nevertheless certify that each is below the target. This does not exclude the remaining intersection of necessary conditions.

The [independent review](two-mark-exterior-review.md) checks the saved templates and complete final integer neighborhoods. Earlier [two-mark search](two-mark-search.md) artifacts remain unchanged.

## Exact domain

For positive integer tournament weights \(w_i\) of total \(N\), write \(d_i=\sum_{i\to j}w_j\), \(Q=\sum_iw_i^2\), and \(S=\sum_iw_i^3+3\sum_iw_id_i^2\). A designated arc \(M\to c\), with \(s=w_M\), \(z=w_c\), and \(p=d_M-z\), has counterexample target

\[
H=9S-4N^3-27zp^2<0,\qquad 0<p<s,\quad z>0.
\]

Its inverse split has core weights \((p,s-p,z)\), missing pairs \(ab,ac\), and arc \(b\to c\). Both \(a,b\) inherit \(M\)'s tail incidence; \(c\) retains its own. Saturation is legal, and the ordered numerator satisfies \(K=N^3-S+3zp^2\), hence \(9K-5N^3=-H\). The [collapse proof](two-mark-collapse-reduction.md) supplies the general identity. Every retained object also has an explicit edge set and a full repeated-label multiset check.

All searches use \(N=720\) and \(w_i\ge1\). Initially a point had to pass these exact restrictions:

* It lies strictly outside every closed radius-\(1/30\) neighborhood of a balanced directed triangle, by the [local theorem](two-mark-local.md).
* It has \(9S<5N^3\) and \((9-4\sqrt2)/21<Q/N^2<3/5\), by the [moment review](two-mark-review.md).
* The marked vertex is not a source.
* It fails the sufficient marked-reversal screen:

    \[
    5(s-p)^3+27z\{s(z-2d_c)-(s-p)^2\}<0.
    \]

These are proved necessary conditions for a counterexample. The integer grid and neighborhood restrictions are computational choices, not global exclusions.

For each directed triangle \(C\), its exact distance from the balanced vector is

\[
D_C=\sum_{i\in C}|w_i-N/3|+\sum_{i\notin C}w_i
=2\left(N-\sum_{i\in C}\min(w_i,N/3)\right).
\]

Thus the integer exterior requires \(D_C>24\), equivalently \(D_C\ge26\), for every directed triangle. Along a transfer, the only distance breakpoints occur when a changing weight crosses 240.

## Complete integer neighborhood

For a transfer \(t\) from \(v\) to \(u\), define \(\eta_i=1_{i=u}-1_{i=v}\) and \(\varepsilon_i=1_{i\to u}-1_{i\to v}\). Then \(w_i(t)=w_i+\eta_it\) and \(d_i(t)=d_i+\varepsilon_it\). Every fixed marked-pair objective is an integer cubic.

The [interval source](two-mark-exterior.py) considers every oriented pair, including pairs that become eligible only after changing the weights. It intersects that pair's positive-weight and \(0<p<s\) intervals with all polynomial screens and all triangle exterior intervals, then minimizes its cubic on the complete resulting union of integer intervals. Thus pair reselection occurs throughout each line optimization.

The small-moment threshold uses the exact tests \(9N^2-21Q\ge0\) and \((9N^2-21Q)^2\ge32N^4\). All remaining polynomial restrictions have degree at most three. Integer square roots isolate derivative roots into short neighborhoods; the remaining pieces are monotone, so endpoint tests and integer bisection recover every feasible integer. Strict inequalities use an offset of one. The triangle-distance restrictions are piecewise affine.

Each sweep compares every weight-transfer line and every single arc flip. “Integer stationary” means that a complete sweep finds no smaller \(H\) on this positive integer grid. It does not mean real stationarity or global optimality.

Calibration checked 900 general cubic sign/minimum cases and complete marked-pair domains on 208 transfer lines of 16 actual tournaments. The 24,752 integer points included 5,686 newly eligible marked-pair incidences and 42 lines crossing a cycle-ball boundary. Every feasible set and minimum agreed with direct arithmetic.

## Initial campaign and polish

The [initial record](two-mark-exterior-result.json) retains all 48 planned seed slots, eight at each size 7–12, using seed 20260912031. Alternating rounds used perturbed three-cycles with positive outside mass and random positive integer compositions. Each slot allowed 160 attempts and 14 full sweeps.

There were 1,883 seed attempts: 43 passed the screens, and five slots exhausted their attempt cap. Of the passing starts, 14 reached integer stationarity and 29 reached the sweep cap. All 580 attempted sweeps completed, giving 23,441 complete coordinate lines and 23,441 single-arc neighbors.

The producer saves six best filtered points and six raw exterior points. “Raw” means eligible exterior seeds and accepted states before imposing the other theorem screens, not every raw point examined inside a neighborhood. The six raw winners duplicate the filtered winners in this run.

The source would discard an unfinished neighborhood if its deadline interrupted a sweep. No such interruption occurred: there were no time-censored slots, incomplete sweeps, or lost partial improvements. A completed capped seed slot need not end at a stationary point.

The [separate deterministic polish](two-mark-exterior-polish.py) used only the six frozen incumbents and no new seeds. Its [record](two-mark-exterior-polish-result.json) contains 43 additional complete sweeps and 37 strict improvements. All six then became integer stationary. Its deadline checks occur only between complete neighborhoods.

| Tournament size | Polished \(H\) | Minimum \(D_C\) | \(3(Q+2sz)-N^2\) |
| --- | ---: | ---: | ---: |
| 7 | 4,694,517 | 26 | -3,636 |
| 8 | 6,255,441 | 26 | -5,178 |
| 9 | 7,817,823 | 26 | -6,666 |
| 10 | 9,406,206 | 26 | -8,220 |
| 11 | 10,960,002 | 26 | -9,684 |
| 12 | 12,621,933 | 32 | -10,866 |

The last column is retrospective: the new [quantitative missing-pair theorem](quantitative-pair.md) excludes all six, although it was not used in the initial campaign or polish.

## Fractional descent

The [diagnostic](two-mark-exterior-diagnostic.py) and [exact record](two-mark-exterior-diagnostic-result.json) show why integer stationarity is insufficient. At size eight, transferring \(t\) from \(c\) to \(M\) gives

\[
H(t)=6255441-2079t+12474t^2+27t^3.
\]

Its feasible integer minimum is at zero, but its derivative there is negative. The size-ten and size-eleven examples have the same phenomenon. Increasing \(M\) and decreasing \(c\) by \(1/120\) gives strict improvements, with changes in old \(H\) units

\[
-\frac{28440693}{120^3},\qquad
-\frac{5883813}{120^3},\qquad
-\frac{5870853}{120^3}.
\]

Scaling by 120 gives positive integer templates of total 86,400. All three pass the original screens and the full multiset receiver, but retain positive \(H\). These are exact diagnostic fixtures, not a further search or counterexamples.

Their part moment is unchanged:

\[
Q+2sz=(s+z)^2+\sum_{i\notin\{M,c\}}w_i^2.
\]

Consequently the new part-moment theorem also excludes all three rational descents.

## Campaign above the new part-moment threshold

The [new source](two-mark-exterior-pair.py) requires \(3(Q+2sz)>N^2\) for each chosen pair during seed selection, line optimization, and arc comparison. Its exact additional domain cut is

\[
N^2+1-3\{Q(t)+2s(t)z(t)\}\le0.
\]

This is a separate process and result; earlier artifacts and their filters remain unchanged. Calibration checked 184 complete lines from 18 actual tournaments, including the threshold profile \((40,20,20,20,20)\). It covered 4,048 globally unscreened integer points, 169 exact equality incidences, and 99 marked domains crossing both sides. Feasible sets and minima agreed with direct arithmetic.

With seed 20260912033, one fresh passing start was allowed at each size 7–12, with at most 256 attempts and 80 sweeps. Seeds had four large weights, positive smaller weights, and a prescribed nonsource arc pattern. All six seeds were found in 15 attempts. All six reached integer stationarity after 119 complete sweeps and 113 improvements. The [result](two-mark-exterior-pair-result.json) records 5,219 full coordinate lines and 5,219 single-arc neighbors; no time or sweep cap interrupted them.

| Tournament size | Final \(H\) | Minimum \(D_C\) | \(3(Q+2sz)-N^2\) |
| --- | ---: | ---: | ---: |
| 7 | 5,129,163 | 60 | 90 |
| 8 | 6,880,032 | 68 | 36 |
| 9 | 8,660,844 | 78 | 6 |
| 10 | 10,559,646 | 86 | 96 |
| 11 | 12,483,720 | 26 | 331,344 |
| 12 | 13,837,068 | 26 | 314,502 |

The best final tournament has weights \((241,1,26,213,1,237,1)\), marked arc \(0\to2\), and \(p=239\). Its eight-label inverse split has weights \((239,2,26,1,213,1,237,1)\), \(K=206790093\), density \(22976677/41472000\), and margin \(9K-5N^3=-5129163\). All winners retain complete tournament rows, scores, inverse-split arcs, edges, and exact values.

## Retrospective bound

The [classification source](two-mark-exterior-classify.py) and [record](two-mark-exterior-classify-result.json) verify that all 21 earlier certificate records have \(Q+2sz<N^2/3\), whereas the final six have \(Q+2sz>N^2/3\). Duplicate stored copies count as records, not distinct templates.

The final six were then passed to the frozen [two-endpoint evaluator](two-endpoint-bound.py), without overwriting its result or running its campaign. The [new evaluation](two-mark-exterior-bound.py) and [record](two-mark-exterior-bound-result.json) store all bounds and exact cut certificates. Even the cubic endpoint bound before incidence cuts exceeds \(4N^3/9+3zp^2\) in every case:

| Tournament size | Cubic endpoint bound minus target |
| --- | ---: |
| 7 | \(85517305/151\) |
| 8 | \(18988821/25\) |
| 9 | \(424748229/446\) |
| 10 | \(505131264/443\) |
| 11 | \(335145009/242\) |
| 12 | \(388852410/253\) |

The joint variance versions are negative on these points; retaining the cubic moment is decisive. The cubic bounds with all cuts are also positive. These endpoint bounds were not trajectory filters, so their retrospective success does not classify every visited or discarded state.

The first four final points also satisfy the separately proved [incoming-variance region](quantitative-pair-incoming.md). With parts \([s+z]\) and the other weights, they have at most one positive part larger than \(N/3\), and \(z(s+u)\le su\), where \(u=N-s-z-p\). Their values of \(su-z(s+u)\) are \(39744,37110,34895,33747\). The last two fail, with values \(-54265,-53296\) and heavy-part counts one and two. The evaluation record stores the arithmetic predicate without assuming its theorem, which was separately confirmed after the evaluation.

Any remaining search point must also fail the sufficient endpoint bounds and applicable incoming-variance condition. This campaign did not search that final intersection with those bounds imposed. No assertion is made that it is empty or that a continuous local maximum has been found.

## Check and resource

All 27 stored certificate records passed 25,765 full four-label multiset checks, repeated independently. The independent replay used literal integer transfers rather than the producer's optimizer: all 36,469 transfer points for the polished states and again for the final six, with all marked domains, polynomial minima, and 251 single-arc neighbors in each set. The new six have 1,278 feasible marked domains; the pair-moment cut removes 77,815 previously feasible marked integer points. This certifies retained neighborhoods, not exhaustive tournament coverage.

The initial resource snapshot was eight logical CPUs and load 6.74, 6.84, 6.06. The later campaign observed load about 4.00, 5.20, 5.44. All computation used one standard-library Python process, without escalation, dependency installation, or native solvers. No computational run failed or was rerun.

| Retained computational run | CPU seconds | Peak RSS bytes |
| --- | ---: | ---: |
| Initial campaign, calibration, receivers | 12.752864 | 27,000,832 |
| Deterministic polish, receivers | 1.461456 | 32,260,096 |
| Fractional diagnostic | 0.007506 | 26,361,856 |
| New pair-moment campaign, calibration, receivers | 3.678926 | 24,543,232 |
| Part-moment classification | 0.017102 | 30,687,232 |
| Endpoint-bound evaluation | 0.005524 | 27,213,824 |

These six retained runs total 17.923378 measured CPU seconds. Timers start inside their main routines, excluding interpreter/import startup. The three independent replays used 0.246745, 0.245482, and 0.033550 seconds, for a combined recorded total of 18.449155 CPU seconds. All work remained within the 40-CPU-second, 200-MB allocation.

The initial search cap was 28 CPU seconds and 60 wall seconds; its fixed work took 12.344322 search CPU seconds. The polish allowed 120 sweeps per point and 12 CPU seconds, and finished in 1.325683 search CPU seconds. The last campaign allowed ten CPU seconds and 35 wall seconds, and finished in 3.386363 search CPU seconds. No additional search followed.

Each result pins its source and inputs. The new part-moment theorem was frozen at SHA-256 `ed26ca1bdab756476069ea1cd0176630068b138de0187311bad5e407ebc9b1cc`. The initial and final campaign results are `aba2380a54f6c09e29553c383fba6506a72e0df55da618e88848127537eb7097` and `e59744cda20a774674bda5725620f63e1c8cef9f32093c82e08ec3ea90439e49`. Sources and data were frozen before independent replay; later work used separate files.

Run a computational source from the repository root with:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project research/weighted-template-counterexample/work/<source.py>
```

The sources are `two-mark-exterior.py`, `two-mark-exterior-polish.py`, `two-mark-exterior-diagnostic.py`, `two-mark-exterior-pair.py`, `two-mark-exterior-classify.py`, and `two-mark-exterior-bound.py`. Each writes its corresponding new result; execute in that order only when deliberately replacing the batch's results. Mathematical data and deterministic histories reproduce when fixed work finishes before the time caps; timers need not match.
