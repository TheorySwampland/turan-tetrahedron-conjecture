# Endpoint frontier reduction and review

## Status

This continuation of the [endpoint feasibility study](endpoint-feasibility.md) first established the analytic results below without mathematical execution. A subsequent finite source and result audit is recorded at the end of this note. No weight campaign or random initialization was run by the reviewer. The results are a scalar reduction, its precise finite-atom equality conditions, a strict exclusion under equal endpoint weights and a tail concentration bound, and an independent check of two near-boundary identities. They do not exclude all equal-endpoint profiles or produce a counterexample.

The [new alternating closure](alternating-closure.md) excludes the entire \(001/110\) family and, by the earlier reduction, \(010/101\). Those complete closures must be applied before retaining any proposed endpoint family as residual. The [conditioned-variance report](../output/conditioned-variance-report.md) records the current scope.

## Elimination of the second endpoint row

Fix positive masses \(s,z,p,u\), with \(s>p\). Write

\[
N=s+z+p+u,\qquad h=p+u,\qquad b=N-s=z+h.
\]

The outgoing tail subset \(P\) has mass \(p\), and its complement \(I\) has mass \(u\). For actual tail atoms put

\[
q=\sum_{\rm tail}w_i^2,\qquad R_T=\sum_{\rm tail}w_i^3,
\qquad A_0=su+zh+\frac{h^2}{2}.
\]

Since \(W=(N^2-s^2-z^2-q)/2\),

\[
W-s(z+p)=A_0-q/2=:A.
\]

For any second endpoint outgoing tail mass \(r\), completing the square gives

\[
zr^2+\frac{(A-zr)^2}{h}
=\frac{A^2}{b}+\frac{zb}{h}\left(r-\frac Ab\right)^2.
\]

Consequently the actual-cubic endpoint margin satisfies

\[
\begin{aligned}
G_R&\ge C+R_T+\frac{3(A_0-q/2)^2}{b},\\
C&=s^3+z^3+3s(z+p)^2-\frac49N^3-3zp^2.
\end{aligned}
\]

Equality in this first step requires \(r=A/b\). The right side minimizes over every real \(r\); subset-sum gaps, strict completion/reversal restrictions, or other allowed-row constraints can only raise the actual minimum. It is a valid necessary filter without any assumption that this center is attainable.

## Outgoing-subset moment envelope

The fact that \(P\) is an actual subset imposes a useful constraint on \(R_T\). Set

\[
m=\min(p,u),\qquad l=\max(p,u),\qquad h=m+l.
\]

Let the two groups have second moments \(q_m,q_l\). Weighted Cauchy and the fixed group masses give

\[
R_T\ge\frac{q_m^2}{m}+\frac{q_l^2}{l},\qquad
q_m+q_l=q,\qquad0\le q_m\le m^2,\quad0\le q_l\le l^2.
\]

The unconstrained minimizer is \((q_m,q_l)=(mq/h,lq/h)\). It reaches the smaller group's cap first, at \(q=mh\). Thus

\[
R_T\ge f(q):=
\begin{cases}
q^2/h,&0\le q\le mh,\\[2pt]
m^3+(q-m^2)^2/l,&mh\le q\le m^2+l^2.
\end{cases}
\]

Every actual positive finite decomposition has \(q>0\). Including \(q=0\) is a relaxation for purposes of a lower bound, not an attainable positive-support point. A prescribed finite support gives additional restrictions not included in \(f\).

Combining the two steps reduces the necessary actual-cubic bound to

\[
L(q)=C+f(q)+\frac{3(A_0-q/2)^2}{b}.
\]

Each branch is a strictly convex quadratic. Its stationary point is respectively

\[
q_1=\frac{6hA_0}{4b+3h},\qquad
q_2=\frac{6lA_0+4bm^2}{4b+3l}.
\]

To obtain the exact minimum over a closed permitted moment interval, intersect that interval with each branch, discard empty intersections, and clip the corresponding stationary point to the remaining interval. All these operations use rational arithmetic when the masses and interval endpoints are rational. The unrestricted branch minima, before adding \(C\), are

\[
\frac{12A_0^2}{4b+3h},\qquad
m^3+\frac{12(A_0-m^2/2)^2}{4b+3l}.
\]

These expressions cannot replace the clipped values when their stationary points lie outside the branch. Strict moment restrictions can be relaxed to their closures for a valid lower bound. Nonnegativity of this relaxed minimum excludes every actual atom profile with the prescribed masses and those restrictions; negativity alone does not assert attainability.

If the complete actual atom list has at most one individual weight exceeding \(N/3\), the established moment inequality gives the additional lower bound

\[
R\ge NQ-\frac29N^3,
\qquad Q=s^2+z^2+q.
\]

One may therefore replace the cubic term by

\[
R\ge\max\left\{s^3+z^3+f(q),\ N(s^2+z^2+q)-\frac29N^3\right\}.
\]

The heavy-atom hypothesis must be checked on the actual decomposition. It does not follow just from the relaxed group moments, and it is different from counting heavy parts after merging the two endpoints.

## Finite equality and diagnostic family

Cauchy equality determines exactly when \(f(q)\) is attained by finite positive atoms.

* For \(0<q\le mh\), all tail atoms must have the same weight \(q/h\). The two group counts \(ph/q\) and \(uh/q\) must both be positive integers. Those conditions also suffice.
* For \(mh\le q\le m^2+l^2\), the smaller group is one atom of weight \(m\). The larger group has \(l^2/(q-m^2)\) equal atoms, and this count must be a positive integer. These conditions also suffice. At the branch boundary the two descriptions agree whenever the required count is integral.

One exact family for a later finite diagnostic takes \(k\ge4\) incoming atoms of unit weight and one outgoing atom of weight \(0<p\le1\). Choose \(s>p\). Let \(C\) contain the outgoing atom and exactly \(j\) incoming atoms, where \(3\le j<k\). The tail then has types \(000,001,111\), masses \(k-j,j,p\), and

\[
q=k+p^2,\qquad R_T=k+p^3=f(q),\qquad r=p+j.
\]

The second endpoint center is attained exactly if

\[
z=\frac{p^2+j(k+p)-sk-k(k-1)/2}{k-j}>0.
\]

This follows by setting \(A_0-q/2=(z+k+p)(p+j)\); it imposes no fractional type assignment. With \(2s<k+p\), the \(j\) cyclic incoming atoms are not compressed by the existing external-offset test. The other two positive types each contribute at least one compressed label, so \(j\ge3\) avoids that test's at-most-four threshold. Every additional mass, heavy, incoming, conditioning, and completion theorem must still be checked. No parameter of this family is claimed to give a negative combined envelope. It is a precise finite realization of the scalar moment envelope and center, suitable for a small exact diagnostic rather than another profile grid.

## Equal endpoint exclusion

Suppose \(s=z=t>0\), the tail mass is \(h>0\),

\[
0\le p\le\min(t,h),\qquad q\le h^2/5.
\]

Then the actual-cubic endpoint margin is strictly positive for every real \(r\). Hence the complete assignment envelope cannot be negative on this region. This covers arbitrary finite actual tail atoms satisfying the second-moment condition. In particular, an equal-atom tail with at least five atoms qualifies. It does not exclude all equal-endpoint profiles: tails with greater concentration are outside this theorem.

Scale by \(t\), and write \(H=h/t\), \(a=p/t\). After minimizing over \(r\), replacing \(q\) by its upper bound and dropping \(R_T\ge0\) give

\[
\frac{G_R}{t^3}\ge
\mathcal L(H,a):=5+6a+
\frac{3(2H+2H^2/5-a)^2}{1+H}
-\frac49(H+2)^3.
\]

The substitution in the square is valid because, before replacement,

\[
2H+\frac{H^2-q/t^2}{2}-a
\ge H+\frac{2H^2}{5}>0.
\]

The \(a\)-quadratic has center

\[
a_*=H-1+2H^2/5.
\]

For \(H\le3/4\), this center is at most \(-1/40\), so the minimum on the allowed interval is at \(a=0\). Its numerator is

\[
225(1+H)\mathcal L(H,0)
=8H^4+380H^3+900H^2-875H+325>0.
\]

The quadratic \(900H^2-875H+325\) has positive leading coefficient and discriminant \(-404375\), while the remaining terms are nonnegative.

For \(H\ge4/3\), the center is at least \(47/45>1\), so the minimum is at \(a=1\). Here

\[
225(1+H)\mathcal L(H,1)
=8H^4+380H^3+360H^2-2225H+2350.
\]

Putting \(H=4/3+v\) rewrites this as

\[
\frac{76898}{81}+\frac{22613}{27}v+
\frac{5896}{3}v^2+\frac{1268}{3}v^3+8v^4>0.
\]

For the middle interval \(3/4\le H\le4/3\), minimizing over all real \(a\) only weakens the bound and gives

\[
U(H)=-\frac{14}{9}+\frac{11H}{3}
-\frac{4H^2}{15}-\frac{4H^3}{9}.
\]

This function is strictly concave for \(H\ge0\), and

\[
U(3/4)=\frac{617}{720}>0,\qquad
U(4/3)=\frac{2194}{1215}>0.
\]

It is therefore positive on the entire middle interval. The three cases prove the strict exclusion, including their common boundaries. An independent child audit checked every coefficient, center, endpoint value, substitution sign, and case boundary by hand; no mathematical program was invoked for that audit.

## Near-boundary identity check

The primary analysis considers

\[
p=1,\quad s=1+xz,\quad u=1-(x+1)z,
\qquad x,z>0,\quad u>0,\quad N=3,
\]

with one atom in each of \(P,I\). Set \(h=2-(x+1)z\). Direct expansion gives

\[
W=3+z-(x^2+x+1)z^2.
\]

For the \(001/110\) incidence, \(r=u\), the tail score sum is

\[
K=h-x(x+1)z^2,
\]

and exactly

\[
G_R=3(2x+1)z^3+
\frac{3x^2(x+1)^2z^4}{h}>0.
\]

For \(000/111\), \(r=1\), the tail sum is \(K=h-(x+1)^2z^2\), giving

\[
G_R=-3x^2z^3+\frac{3(x+1)^4z^4}{h}.
\]

If this latter quantity is negative, then

\[
z<\frac{2x^2}{D},\qquad
D=(x+1)^4+x^2(x+1).
\]

The elementary bounds

\[
D>16x^2,
\qquad
D-8x^3=x^2(x-3/2)^2+\frac{19}{4}x^2+4x+1>0
\]

imply \(z<1/8\) and \(xz<1/4\). Since \(s+u=2-z\),

\[
su-z(s+u)=1-3z+z^2-(xz)^2-(xz)z>\frac{17}{32}>0.
\]

Thus the capped incoming certificate covers every negative actual-cubic value in this branch. Indeed the unrestricted coefficient-two incoming condition already holds strictly:

\[
2su-3z(s+u)
=2-8z+3z^2-2(xz)^2-2(xz)z
>\frac{13}{16}>0.
\]

The branch cannot supply a negative combined envelope. The positivity of \(u\) is already assumed; the derived inequalities also imply \((x+1)z<3/8\). These calculations independently verify the two identities and their incompatibility with the complement of the incoming certificate.

## Source and finite-result audit

The [primary scalar program](endpoint-frontier.py) and [five-fixture result](endpoint-frontier-result.json) passed independent replay after the reviewer's serialization correction described below. The [final checker](endpoint-frontier-review.py) and [record](endpoint-frontier-review.json) preserve the arithmetic, counts, source hashes, and measured resource snapshots. The [primary note](endpoint-frontier.md) states the resulting scope. No producer calibration, fixture constructor, profile campaign, or orientation campaign was rerun by the reviewer.

Before producer execution, source review identified two implementation errors: the exterior helper returns a list rather than `None`, so the survivor condition needed `not status`; and two diagnostic totals were not divisible by three, as required by the frozen cycle-distance helper. The survivor condition was corrected and those two complete profiles were scaled by three. Both repairs preceded the first producer invocation and are listed in its [ledger](endpoint-frontier-ledger.json).

The final scalar API correctly partitions the moment interval at the split-moment transition and both clipped-row transitions. Its closed pieces include endpoint and degenerate intervals. Each piece has a strictly positive quadratic coefficient. When the one-heavy moment condition is enabled, the two relaxations are minimized separately and their minima are maximized; this is a valid lower bound without asserting equality with the minimum of their pointwise maximum. Incoming type keys \(11,10,01,00\) correspond to outgoing three-bit types \(000,001,110,111\), respectively. The source mapping agrees with direct reconstruction from every retained orientation.

The independent replay checks all five actual tournaments and converted templates on all 926 four-label multisets. It reconstructs weights, scores, incidence, repeated edges, saturated distinct edges, the exact numerator and density, and the identity \(9K-5N^3=-9G\). All 213 stored predicate values agree, including the exterior conditions, complete-family closures, matching shift, transfer envelope, actual and conditioned variance, and applicable uniform-cross conditions.

The replay compares all 25 stored all-cut bound values and 30 additional recorded numeric gaps with independent rational formulas. It also reconstructs the 45 old-bound values and checks their stored predicate signs; those old numeric values themselves are not stored in the primary fixture records. Ten direct incidence reversals check the switch identities. Five independently constructed all-cut solutions satisfy every cut, total-score equality, nonnegative dual multipliers, stationarity, and complementary slackness, giving exact KKT certificates for their optimal energies. These certificates are retained in the review JSON and do not import the primary all-cut optimizer.

The unique negative actual-cubic endpoint fixture remains

\[
G_R=-91/33,\qquad
G_{\rm incoming}=480771/4975>0.
\]

All five actual target gaps are positive, so all ordinary-template strict margins are negative. Every saved survivor flag correctly evaluates to false. The center-attaining family has the exact positive endpoint gap \(113469\); the equal-endpoint five-atom fixture has gap \(97995\).

For scalar verification, the reviewer independently reconstructs every saved quadratic by evaluating its canonical polynomial continuation at three rational points. Those interpolation points need not themselves be feasible moments. Branch selection is fixed on each cell before interpolation, so the calculation checks polynomial coefficients without asserting realizability outside the cell. It then checks the clipped stationary point, optimal value, row value, piece coverage, winning piece, and combination of the two minima.

This covers the five stored fixed-moment domains and sixteen additional fixed API domains, with 48 quadratic pieces in total. Only the standalone producer `scalar_lower` API is called in the additional cases, to compare its output with the independent reconstruction; no producer `main`, calibration, or fixture constructor is called. Four additional conditional one-heavy cases check that branch's algebra, without asserting that every relaxed moment in their intervals has a corresponding actual atom decomposition. The producer's 3,900 calibration points are not replayed. The analytic positivity proof above and its child review remain independent of these finite checks.

## Failure and resource record

The producer's first invocation failed during import, before calibration or fixture construction. Its archived source and ledger retain the error and the command that installed a two-second process CPU limit before loading it. No producer CPU or RSS measurement was exported for that failed invocation; the ledger charges its entire configured two-second allowance. Adding the local module directory to the import path resolved that setup issue. The successful producer recorded 0.120465 process CPU seconds before export and 25,559,040 bytes peak RSS; its separate external wrapper timing has the coarser precision documented in the primary note.

The reviewer's first invocation reached the first complete receiver and all-cut certificate but stopped when a frozen helper compared the new producer's string-valued rational template margin with an integer. For example, the producer correctly stores the exact value `"-21357"`; the older helper expected a numeric value. This was a reviewer input-adaptation error, not a producer arithmetic or legality defect. The [failed reviewer source](endpoint-frontier-review-initial.py) and [failure record](endpoint-frontier-review-failure.json) preserve the traceback, source hash, 0.045348 process CPU seconds through the `finally` measurement, and 29,999,104 bytes peak RSS. The correction parses only the copied reviewer input margin as a `Fraction`; the producer result remains unchanged.

The second independent replay passed, recording 0.061823 process CPU seconds and 29,982,720 bytes peak RSS. Both reviewer invocations installed a one-second hard CPU limit before the substantive imports and recorded normal/error completion in `finally`. Their recorded process-CPU sum is 0.107171 seconds, within the separate one-second reviewer allocation. The failed and successful snapshots include process startup through their measurement points; final JSON export and teardown follow those measurements. No further replay was run.

Adding the successful producer snapshot gives 0.227636 seconds of recorded process CPU. This is not a complete route runtime: the producer's failed invocation was unmeasured, and final export/teardown are excluded from the precise snapshots. The final primary ledger instead sums the configured hard limits: two seconds for each producer invocation and one second for each of the two reviewer invocations, totaling six seconds of conservative allowance within the ten-second route allocation. The reviewer's actual recorded CPU remains 0.107171 seconds, within its separate one-second allocation. The largest retained reviewer RSS is 29,999,104 bytes; no route-wide measured RSS maximum can be asserted for the unmeasured failed producer.

The analytic derivation and child proof audit used no mathematical execution. The later exact replay did not perform a weight search or call an external solver. Earlier source and result files were not edited; the new failed attempts remain alongside the final artifacts.
