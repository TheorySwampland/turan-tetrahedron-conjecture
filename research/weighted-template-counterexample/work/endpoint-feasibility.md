# Endpoint assignment feasibility

## Result

The corrected purposeful profile campaign found no negative assignment envelope. It completed 1,696 deterministic coarse profiles and eight weight-transfer sweeps, evaluating 4,431 distinct weight vectors. Of these, 3,555 had eligible endpoint rows; the exact row optimizer checked 115,531 nearest-row candidates over 66,951 attainable marked out-masses. No atom-cut, flow, or tail-optimization stage was eligible.

This is a bounded feasibility result, not a proof that all weight profiles or the unrestricted designated-arc target satisfy the bound. The new method optimizes necessary endpoint certificates directly. It does not repeat the earlier random tournament generator or its unrestricted energy repair.

The [corrected source](endpoint-feasibility-corrected.py) and [result](endpoint-feasibility-corrected.json) preserve the complete calculation and six actual diagnostic templates. An earlier normally completed run had an unjustified single-heavy restriction; its [source](endpoint-feasibility.py), [result](endpoint-feasibility-profile-result.json), and [issue ledger](endpoint-feasibility-issue.json) remain immutable. Both collections have independent exact replays, described in the [review](endpoint-feasibility-review.md).

## Exact objective

The [pre-execution design](endpoint-feasibility-plan.md) derives the assignment optimization and the proposed later variance-budget construction. Fix positive integer weights of total \(N=720\), designated endpoints \(M,c\) of weights \(s,z\), and \(M\to c\). Let

\[
h=N-s-z,\quad Q=\sum_iw_i^2,\quad R=\sum_iw_i^3,\quad
W=\frac{N^2-Q}{2}.
\]

Actual subsets \(P,C\) of the tail specify the outneighbors of \(M,c\); their masses are \(p,r\). All such two-row assignments are compatible. The four incidence groups are the intersections and differences of those subsets, so no atom is fractionally assigned to a type.

For \(0<p<\min(s,h)\), put \(K=W-s(p+z)-zr\). The actual-cubic endpoint margin is

\[
G_R=R+3\left[s(p+z)^2+zr^2+\frac{K^2}{h}\right]
-\frac49N^3-3zp^2.
\]

Its scaled integer numerator is

\[
J=9hR+27h\{s(p+z)^2+zr^2\}
+27K^2-4hN^3-27hzp^2.
\]

The envelope also includes the ordinary joint endpoint bound and the endpoint-conditioned version of the independently proved [coefficient-two single-pair theorem](pair-variance-coefficient.md). For the latter, use

\[
Q_{\mathrm{part}}=Q+2sz,\qquad
\mu_{\mathrm{part}}=\frac{N^2-Q_{\mathrm{part}}}{2N},
\]

\[
G_{\mathrm{pair}}=
\frac{(3Q_{\mathrm{part}}-N^2)^2}{12N}
+2\left[sp^2+zr^2+\frac{K^2}{h}
-N\mu_{\mathrm{part}}^2\right]-3z(s-p)^2.
\]

Deleting the designated arc changes the marked score to \(p\), as used here, and leaves the weighted tail score sum \(K\) unchanged. The executed coefficient was two; the earlier design discussed the preceding \(15/8\) version before the stronger proof passed review.

For fixed \(p\), these three margins have the same quadratic center

\[
r_*=\frac{W-s(p+z)}{N-s}.
\]

Each is an increasing affine function of \((r-r_*)^2\). Their maximum is therefore minimized by the nearest attainable tail subset sum on either side of \(r_*\). The global internal-energy bound and the exact, capped-part, and coefficient-two incoming bounds are constant in \(r\); adding them to the envelope preserves this minimum rule. The full list and all rational numerators are retained in the source.

The selection enforces the existing small-part and outer-individual-moment exclusions, the source boundary \(p=h\), elementary core completion, and marked reversal. The latter two give strict lower restrictions on attainable \(r\), so the nearest-sum rule is applied inside that allowed range. If there are two individual heavy vertices, the [heavy-vertex theorem](pair-heavy-bound.md) requires \(M\) to be one of them and its out-row to contain the other, unless the other is already \(c\).

For each fixed weight vector, this computes a global minimum of the stated scalar envelope under those mass and row restrictions. It does not optimize every type-dependent or tail-dependent theorem. One subset-mask witness is retained for the selected masses, preferring a cyclic intermediary when available. Other witnesses or more distant \(r\) values can matter to later structural filtering if their envelope remains negative. None of the corrected profiles had a negative minimum, so that distinction did not produce a continuation in this run.

## Deterministic profile campaign

For each support size 7–12, the first coarse family splits a combined endpoint mass from 240 through 480 in steps of 30 into ratios \(1:5,2:4,3:3,4:2,5:1\). One tail weight ranges from 180 through 360 in steps of 30; the remaining mass is divided as evenly as possible among the other positive tail atoms. This transfers a potential heavy part into the endpoints while retaining a possible heavy cyclic intermediary.

The second family has marked weight \(s\) from 250 through 400 in steps of 30, another heavy weight from 250 up to but below \(s\) in steps of 30, and \(z\in\{5,15,30,60\}\). Again, the remaining mass is divided among positive light atoms. This covers the direction in which a heavy marked vertex can point toward the other heavy vertex without the existing heavy theorem immediately excluding it. Profiles without enough mass for positive remaining atoms are omitted.

At each size, eight sweeps test transfers of \(1,4,16,64\) units between every ordered pair of labels where positivity permits. Each sweep tests the full specified menu from the current best profile at that size, and the next sweep uses the best discovered profile. Every proposal reoptimizes the endpoint assignment. Tail weights are sorted for permutation-equivalent cache keys. The eight-sweep limit was reached; no final local-stationarity claim is made.

| Recorded quantity | Original restricted run | Corrected run |
| --- | ---: | ---: |
| Completed coarse profiles | 1,696 | 1,696 |
| Completed coordinate sweeps | 8 | 8 |
| Completed transfer proposals | 7,413 | 7,413 |
| Profile requests | 9,109 | 9,109 |
| Distinct evaluated weight vectors | 4,432 | 4,431 |
| Cache hits | 4,677 | 4,678 |
| Profiles with eligible endpoint rows | 2,942 | 3,555 |
| Small-part-moment rejections | 599 | 599 |
| Heavy-vertex profile rejections | 96 | 180 |
| No eligible endpoint rows | 795 | 97 |
| Attainable \(p\) sums examined | 60,808 | 66,951 |
| Nearest-row envelope evaluations | 107,209 | 115,531 |
| Negative-envelope profiles | 0 | 0 |

These counts describe two adaptive executions. Their profile sets overlap and their subsequent transfer paths differ, so they are not added to claim a combined count of distinct weight vectors. Both completed by their finite menu limits, with no time-censored start, partial sweep, or execution failure.

## Scope defect and correction

The first source forced every heavy tail atom into \(P\), even when it was the only individual heavy atom. That conclusion does not follow from the heavy theorem. It omitted the intended single-heavy cyclic configuration \(c\to i\to M\). Consequently its zero-negative result concerns only that extra heuristic restriction.

Independent source review caught the defect before publication. The initial source and normally completed result were preserved, and the parent task authorized one corrected execution of the same coarse grid and transfer menu. The corrected wrapper imports the immutable original implementation and replaces the row selector with the precise condition: force a heavy tail atom only when there are two individual heavy atoms and the marked vertex is one. It adds explicit one-heavy and two-heavy calibration cases and writes to a separate result file. An independent analyst read the correction before launch.

For the one-heavy calibration \((10,10;35,4,4,4,4)\), the corrected minimum occurs at \(p=8,r=35\), with the heavy atom incoming to \(M\), and equals \(3355889/153>0\). The old restriction incorrectly left no eligible row. For \((35,3;30,1,1,1,1)\), the genuinely required heavy outneighbor is present; the corrected minimum is \(367023/17>0\), at \(p=30,r=4\). These examples establish the implementation distinction, not a negative residual seed.

The known negative endpoint calibration from [the alternating obstruction](alternating-group-bound.md) also passes: \((2,1;450,450,100,1)\) has \(p=1,r=450\) and \(J=-29420697250\). Its two outside heavy atoms correctly exclude it. Thus the optimizer is capable of returning a negative endpoint bound, and such a sign alone is not mistaken for a counterexample.

## Retained actual template

Each saved profile receives a deterministic cyclic-order tail completion. Its endpoint rows remain exactly those selected by the profile optimizer. This completion is for an actual legal diagnostic object; it is not an optimized tail or a residual-feasible seed.

The inverse split has core weights \((p,s-p,z)\), missing pairs \(ab,ac\), and arc \(b\to c\). The exact numerator and counterexample margin are

\[
K_{\mathrm{template}}=N^3-S+3zp^2,\qquad
9K_{\mathrm{template}}-5N^3=-H,
\quad H=9S-4N^3-27zp^2.
\]

The corrected retained values are:

| Tournament labels | \(p,r\) | Exact minimum assignment envelope | \(9K_{\mathrm{template}}-5N^3\) |
| --- | --- | ---: | ---: |
| 7 | \(10,248\) | \(144383095/86\) | \(-18269280\) |
| 8 | \(7,248\) | \(103063444/85\) | \(-14091840\) |
| 9 | \(6,241\) | \(41686986/41\) | \(-15268878\) |
| 10 | \(16,248\) | \(5226947/2\) | \(-28162026\) |
| 11 | \(22,247\) | \(946640415/269\) | \(-40679307\) |
| 12 | \(22,247\) | \(947822088/269\) | \(-37768788\) |

At these six selected minima, the largest envelope term is the actual-cubic endpoint bound. The coefficient-two pair endpoint term is negative at all six. This identifies the bottleneck on the retained points only; no dominant-bound count was retained across the full profile stream.

All six diagnostic completions are additionally excluded by partial type compression, and the nine-label completion is also in a closed balanced-triangle ball. They are therefore explicitly labelled diagnostic objects. No claim is made that these completions lie outside the full conjunction. Every corrected weight vector and complete certificate differs from its original-run counterpart.

## Independent verification and resource

Each producer calibration checked 34 nearest-sum minima and 1,256 actual endpoint-mask assignments, including 1,256 variance-budget identities and 1,256 pair-endpoint identities. Both checked the known negative-but-excluded calibration; the corrected run added the two forcing cases. Calibration is a finite implementation check. The completed-square argument supplies the fixed-profile optimizer's general scope.

The [initial independent replay](endpoint-feasibility-review.py), [initial record](endpoint-feasibility-review.json), [corrected replay](endpoint-feasibility-review-corrected.py), and [corrected record](endpoint-feasibility-review-corrected.json) use separate arithmetic. They enumerate every attainable eligible mass pair on each retained profile rather than using the producer's nearest-sum shortcut: 1,496 pairs for the initial six and 1,454 for the corrected six. The initial minima are checked under the actual extra restriction; the corrected minima are checked under the valid stated filters.

Across both collections, the independent audit verifies 12 distinct complete templates on 11,452 four-label multisets, 79 saved envelope bounds, 108 completed-template bounds, 183 cheap predicates, and 24 direct incidence-switch identities. It also checks the scope calibration cases and source/dependency hashes. Aggregate stream counts are reconciled without rerunning either weight campaign.

| Invocation | Total process CPU seconds | Peak RSS bytes |
| --- | ---: | ---: |
| Original run, with scope defect | 1.025665 | 34,684,928 |
| Corrected producer | 1.056837 | 35,176,448 |
| Initial independent replay | 0.131261 | 29,261,824 |
| Corrected independent replay | 0.105619 | 28,377,088 |
| Total recorded computation | 2.319382 | 35,176,448 maximum |

These are total process CPU readings, including startup and imports, captured before final record export. Calibration is included and is not added again. Wall timers start inside the producer module or checker, so the corrected wrapper's earlier import time is included in CPU but precedes its inherited wall timer. The final few serialization/write operations after each timing snapshot are outside that snapshot. There were four successful invocations and no execution exception; the original mathematical scope defect is separately recorded rather than treated as an unmeasured crash.

The allocation was 40 aggregate process CPU seconds, 200 MB, and one worker. Each producer had a 12-second process deadline, a 45-second wall deadline, CPU signal guards, RSS checks, and persistent counters/candidates. Both finished well before those limits. No native solver, new dependency, random generator rerun, or other-unit write was used. The planning resource snapshot found eight logical CPUs, 24 GiB physical memory, and load averages 3.33/2.99/3.18; each run retains its own later snapshot.

## Reproduction and remaining scope

From the repository root, the corrected producer invocation was:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project research/weighted-template-counterexample/work/endpoint-feasibility-corrected.py --cpu 12 --wall 45 --beta 2 --sweeps 8
```

It deliberately pins and imports the original source; keep that historical source unchanged. The command writes the corrected result filename, so reproduce in a separate checkout to preserve its frozen timing and hash.

The proposed atom-cut and fractional-flow construction remains an analytically checked design. It was not implemented or run here because no profile passed the required negative assignment envelope. No additional profile refinement was run after the corrected campaign.

The open direction is to find a genuinely different actual weight profile that defeats the combined endpoint and moment certificates, or to prove a broader covering inequality for that envelope. The fixed-profile optimization theorem and exact diagnostics can support either route. They do not establish a full-family exclusion or a counterexample.
