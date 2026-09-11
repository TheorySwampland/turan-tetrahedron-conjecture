# Adjacent partition probe

## Result

The bounded search found no rational point above \(5/9\) in the original partition-refined adjacent-pair energy relaxation. It visited all 84 supports with two or three positive tail types and all 70 supports with four positive tail types. Every partition was evaluated, including all 15 partitions in the four-type campaign. All 86 retained rational incumbents satisfy the exact aggregate constraints and have a strictly negative strongest upper-bound margin.

This is a heuristic search of continuous aggregates. It neither proves the relaxation is universally bounded by \(5/9\) nor constructs a counterexample. The strongest incumbents approach a boundary with vanishing core or tail masses; a limiting equality at \(5/9\) would supply neither conclusion.

## Domain

The missing pairs are \(ab,ac\), with the remaining core pair oriented \(b\to c\). The positive core masses are \(x,y,z\). A tail type \(\sigma\in\{0,\ldots,7\}\) records the three core-to-tail arc directions in binary order. The selected types have positive masses \(h_\sigma\), second moments \(Q_\sigma\), and directed flows \(A_{\sigma\rho}\), normalized by

\[
x+y+z+\sum_\sigma h_\sigma=1.
\]

The search imposes

\[
0<Q_\sigma\le h_\sigma^2,
\qquad A_{\sigma\rho}\ge0,
\qquad A_{\sigma\rho}+A_{\rho\sigma}=h_\sigma h_\rho,
\qquad Q_\sigma Q_\rho\le A_{\sigma\rho}^2+A_{\rho\sigma}^2.
\]

It uses the original moment and energy bounds from [the type-energy checker](adjacent-type-energy-check.py). The later sharper moment theorem is not substituted into this experiment, so the results remain comparable with the earlier flow-obstacle calculation. The constraints above are necessary aggregate conditions for actual weighted tails; they are not a sufficient realization criterion.

For \(r_\sigma=Q_\sigma/h_\sigma^2\), the feasible normalized flow fraction \(f=A_{\sigma\rho}/(h_\sigma h_\rho)\) lies in

\[
[0,d]\cup[1-d,1],
\qquad d=\frac{1-\sqrt{\max(0,2r_\sigma r_\rho-1)}}2.
\]

The producer parameterizes these intervals directly. At parameter zero it chooses the upper interval; the lower endpoint at \(d\) is approached from a negative parameter. This sign convention is retained in exact reconstruction.

## Bound

Write \(\ell_\sigma\) for the sum of core masses to which type \(\sigma\) points and \(A_\sigma=\sum_{\rho\ne\sigma}A_{\sigma\rho}\). Every partition retains the original core offset

\[
C=\sum_\sigma\left[6\ell_\sigma\left(\frac{h_\sigma^2-Q_\sigma}{2}+A_\sigma\right)+3h_\sigma\ell_\sigma^2\right].
\]

For each partition of the positive types, sum masses, second moments, and cross-block flows inside its blocks. Evaluate the original zero-offset type bound on these aggregate blocks, then add \(C\). In particular, merging types does not replace their different core offsets by a common averaged offset. The singleton partition recovers the original type bound exactly.

For completeness, one aggregate block with mass \(h\), moment \(q\), outgoing flow \(A\), external mass \(H\), and external second moment \(Q_{\mathrm{ext}}\) contributes

\[
\begin{aligned}
M&=\max\left(\frac{q^2}{h},\frac{3hq-h^3}{2}\right),\\
I&=\max\left(\frac{4h^3}{9},M+\frac{3(h^2-q)^2}{4h}\right),\\
L&=\frac{h^2-q}{2}+A,\\
\Psi&=\max\left(\frac{A^2}{h},HA-\frac{h(H^2-Q_{\mathrm{ext}})}2,
\sum_j\max\left(\frac{A_j^2}{h},h_jA_j-\frac{h(h_j^2-q_j)}2\right)\right),\\
\Gamma&=3\max\left(0,\frac{A^2}{H}-Hq\right),\\
B&=\max\left(M+\frac{3L^2}{h},I+3\Psi+\Gamma\right).
\end{aligned}
\]

Set \(\Gamma=0\) when \(H=0\). The density upper bound for a partition \(\mathcal P\) is

\[
U(\mathcal P)=1-R_{\mathrm{core}}-3E_{\mathrm{core}}-P-C-\sum_{B\in\mathcal P}B,
\]

where

\[
\begin{aligned}
R_{\mathrm{core}}&=(x+y+z)^3-3yz(2x+y+z),\\
E_{\mathrm{core}}&=xp_a^2+yp_b^2+zp_c^2,\\
P&=6\min\bigl(xyz,\min(xy,xz,yz)h_5\bigr).
\end{aligned}
\]

Here \(p_a,p_b,p_c\) are the respective outgoing tail masses, with an additional \(z\) in \(p_b\), and absent type 5 has mass zero. The optimized objective is \(\min_{\mathcal P}U(\mathcal P)\). Aggregate pair-atom constraints continue to hold after merging blocks: sum the original inequalities and use that a sum of nonnegative squares is at most the square of their sum.

## Campaign

Both producers use seeded coordinate mutations of masses, moment ratios, and flow parameters, with greedy improvement and repeated cooling schedules. They sample both small-core and more distributed initial mass vectors. They perform no exhaustive optimization of the continuous domain.

| Campaign | Support | Restart | Evaluation | CPU second | Wall second | Peak memory |
| --- | --- | --- | --- | --- | --- | --- |
| Original, seed 963001 | All 28 two-type and 56 three-type supports | 1,260 started | 757,120 | 22.022524 | 22.266948 | 27,639,808 bytes |
| Continuation, seed 963041 | All 70 four-type supports | 186 started, 185 completed | 74,304 | 10.601253 | 11.026854 | 29,016,064 bytes |

The original campaign recorded only its total started restart count; it did not record which final restart was partial or retain the incumbent for every support. It retains the best 16 supports. The four-type continuation records every support's start, completion, and evaluation count, and retains all 70 incumbents. Of its supports, 46 received three starts and 24 received two. Its search cap was 10.2 CPU seconds, followed by exact rationalization included in the reported 10.601253-second total; its wall cap was 20 seconds.

The original producer can initialize a mass below its mutation target floor of \(10^{-5}\), and does not assert strict positivity for discarded floating proposals. Its saved rational incumbents all pass strict positivity. The continuation initializes every mass above the floor before any transfer. The record therefore certifies the retained exact points, without claiming feasibility was checked for every discarded floating proposal.

The two main runs consumed 32.623777 CPU seconds in total. Original independent review used less than 1 CPU second; the two four-type audit passes used 0.301 and 0.222067 CPU seconds. These runs and audits therefore total less than 34.146844 CPU seconds, with small inspection calls remaining within the overall 35-CPU-second allocation. No further search or negative-incumbent realization campaign was run.

## Incumbent

| Campaign | Best types | Approximate core mass \((x,y,z)\) | Approximate positive tail mass | Strongest upper bound | Exact margin sign |
| --- | --- | --- | --- | --- | --- |
| Two/three types | 1, 7 | \((0.3333269002,10^{-5},10^{-5})\) | \((0.3333263762,0.3333267236)\) | 0.5555522223887439 | Negative, approximately \(-3.3331668123\times10^{-6}\) |
| Four types | 2, 3, 4, 5 | \((0.0471156731,10^{-5},0.3252584651)\) | \((10^{-5},0.3323739997,0.2952218621,10^{-5})\) | 0.5551907357910266 | Negative, approximately \(-3.6481976453\times10^{-4}\) |

The first incumbent has \(r_1=r_7=1\). The second has exact moment ratios

\[
(r_2,r_3,r_4,r_5)=\left(\frac{7224923}{8526719},1,1,\frac{3701553}{7967729}\right).
\]

Both attain their strongest bound at the singleton partition. The two/three-type winner concentrates on three masses near \(1/3\); the four-type winner has two tiny tail types and one tiny core mass. Their full exact normalized core masses, tail masses, moments, both directional flows, pair-atom slacks, and every partition's rational upper bound and margin are retained in the JSON records. The records contain strictly negative margins, rather than a floating-point comparison alone.

## Verification

Rational reconstruction approximates each coordinate with a fraction of denominator at most \(10^7\), renormalizes all masses exactly, and then decreases a moment if needed to satisfy a binding pair-atom inequality after rounding. Decreasing a moment preserves inequalities already established for other pairs. The exact checker verifies positivity, normalization, moment bounds, incidence, and pair-atom constraints before computing every partition bound using `Fraction` arithmetic.

An independent reviewer reproduced all 16 original exact records and their dependency hashes. Forty feasible rational two/three-type fixtures, including binding pair-atom constraints, matched every floating partition value to the exact checker within \(2.78\times10^{-16}\). The review also confirmed the retained core offset, minimum-over-partitions direction, singleton identity, and exact rounding correction.

The first four-type independent audit used 0.301 CPU seconds. It compared all 15 partitions on 12 feasible rational fixtures, with maximum floating discrepancy \(2.23\times10^{-16}\), and verified the source hashes and recorded counters. It independently reconstructed 40 of the 70 exact incumbents, specifically indices 0 through 38 and index 69, including the best and last. A second audit reconstructed all remaining 30 records, indices 39 through 68, in 0.222067 CPU seconds and rechecked the producer and dependency hashes. Every saved field and all 1,050 four-type partition values matched exact reconstruction. Together with the original audit, all 86 retained rational incumbents have now been independently reproduced, and all have negative exact margins. The last partial restart contains 119 evaluations, including its initial point and 118 proposals. Neither audit reran the search or changed a producer or result file.

The checker records a further necessary realization condition when a moment forces a unique heavy atom. If \(q>h^2/2\), let \(L\ge h/2\) satisfy \(L^2+(h-L)^2<q\); then some atom has mass greater than \(L\). Two such types require one of their directional flows to exceed the product of their strict lower bounds. None of the 86 retained points violates this condition. Passing it is not a realization certificate.

For example, \(h_1=h_2=1\), \(Q_1=Q_2=4/5\), and directional flows \(77/100,23/100\) pass the pair-atom condition with slack \(29/5000\). They cannot be realized: each type forces an atom greater than \(22/25\), since \(493/625<4/5\), while their connecting arc would contribute more than \(484/625>77/100\) to one direction. This example concerns realizability alone and is not a positive objective point found by the campaign.

## Reproduction

Run the original producer and its separate continuation with:

```bash
uv run --no-project research/weighted-template-counterexample/work/adjacent-partition-probe.py
uv run --no-project research/weighted-template-counterexample/work/adjacent-partition-probe-four.py
```

The stopping conditions use CPU time, so a rerun may complete a different number of seeded proposals. The frozen results contain the exact candidates and source dependency hashes needed to replay their arithmetic without repeating the search.

* [Original producer](adjacent-partition-probe.py) and [original result](adjacent-partition-probe-result.json).
* [Four-type producer](adjacent-partition-probe-four.py) and [four-type result](adjacent-partition-probe-four-result.json).
* Read-only dependency: [partition checker](adjacent-flow-obstacle-check.py).
* Read-only dependency: [original energy checker](adjacent-type-energy-check.py).
