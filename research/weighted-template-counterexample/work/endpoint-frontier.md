# Scalar endpoint frontier

## Result

This continuation gives a new analytic exclusion and an exact scalar feasibility filter. It does not find a counterexample or a profile surviving the pinned residual conjunction.

If the designated endpoint weights are equal, \(s=z=t>0\), and the actual tail second moment satisfies \(Q_T\le h^2/5\), then the actual-cubic endpoint bound is strictly positive for every admissible outgoing tail mass and every second endpoint row. Thus equal endpoints with five or more equal tail atoms cannot provide a seed for a negative combined endpoint envelope. The conclusion covers arbitrary finite tails obeying that moment condition, but does not exclude all equal-endpoint profiles.

The [independent analytic review](endpoint-frontier-review.md) gives the complete proof, including the three scalar ranges and every positivity certificate. The [exact program](endpoint-frontier.py) implements a more general one-variable relaxation and tests five named actual tournaments. All five inverse splits are legal; none is a residual counterexample candidate. The [result](endpoint-frontier-result.json) retains the full weights, rows, edges, rational margins, predicate classifications, and scalar pieces.

This is an analytic and fixed-fixture continuation of the [corrected endpoint study](endpoint-feasibility.md). It does not repeat its coarse profiles or transfer sweep.

## Scalar reduction

Let \(M\to c\) have endpoint weights \(s,z>0\), and let the tail split into the actual outgoing subset \(P\) of mass \(p\) and its complement \(I\) of mass \(u\). Work in the substantive regime

\[
s>p>0,\qquad u>0,\qquad h=p+u,\qquad N=s+z+h.
\]

Write \(q=Q_T\), \(R_T=\sum_{\rm tail}w_i^3\), and \(r=d_c\). The actual-cubic endpoint gap is

\[
G_R=s^3+z^3+R_T+
3\left[s(z+p)^2+zr^2+\frac{K^2}{h}\right]
-\frac49N^3-3zp^2,
\]

where

\[
K=\frac{N^2-s^2-z^2-q}{2}-s(z+p)-zr.
\]

Put \(b=N-s=z+h\) and \(A_0=su+zh+h^2/2\). Completing the endpoint square gives the exact identity

\[
G_R=C+R_T+\frac{3(A_0-q/2)^2}{b}
+\frac{3zb}{h}\left(r-\frac{A_0-q/2}{b}\right)^2,
\]

\[
C=s^3+z^3+3s(z+p)^2-\frac49N^3-3zp^2.
\]

The outgoing subset gives more information than an unstructured tail moment. For \(m=\min(p,u)\), \(l=\max(p,u)\),

\[
R_T\ge f(q)=
\begin{cases}
q^2/h,&0\le q\le mh,\\
m^3+(q-m^2)^2/l,&mh\le q\le m^2+l^2.
\end{cases}
\]

This follows by minimizing \(Q_P^2/p+Q_I^2/u\) subject to \(Q_P+Q_I=q\) and the actual capacities \(Q_P\le p^2,\ Q_I\le u^2\). It is a necessary relaxation of finite atoms. At its first branch equality, every tail atom has the same weight and both group counts must be integers. At its second branch equality, the smaller group is one atom and the larger group has equally weighted atoms with an integer count. The review states the exact counts. A negative relaxed minimum is not asserted to be attainable.

The program's `scalar_lower` accepts rational intervals for \(q\) and \(r\), intersects the moment interval with \([0,p^2+u^2]\), and splits it at

\[
q=mh,\qquad q=2(A_0-br_{\min}),\qquad q=2(A_0-br_{\max}).
\]

On each resulting closed interval, the minimizing \(r\) is either its lower endpoint, its upper endpoint, or \((A_0-q/2)/b\). The remaining objective is a strictly convex rational quadratic. The program clips its stationary point to that interval and compares the finitely many exact values. Degenerate intervals and coincident breakpoints are included.

Every actual row must obey \(0\le r\le h\). For the old completion and reversal exclusions, a potential survivor also satisfies the strict inequalities

\[
r>\frac z2,\qquad
r>\frac{5(s-p)^3+27z\{sz-(s-p)^2\}}{54zs}.
\]

Closing those strict lower bounds enlarges the feasible domain and preserves a valid exclusion. The program accepts those closed interval endpoints; it does not replace a real interval by an assumed attainable subset. Callers must supply a nonempty interval containing the actual point. Other moment or row restrictions can be supplied in the same way.

When the full actual atom list has at most one individual weight exceeding \(N/3\), the valid moment bound \(R\ge NQ-2N^3/9\) supplies a second rational quadratic relaxation. The API minimizes that relaxation separately and returns the larger of the two resulting lower bounds. This is valid but can be weaker than minimizing their pointwise maximum; no minimax equality is claimed. The heavy-atom hypothesis is checked on each retained actual fixture. Counting merged heavy parts would be a different condition.

## Analytic obstruction near the cycle

A small second endpoint is not enough to create a new seed near the balanced directed cycle. Take

\[
p=1,\quad s=1+xz,\quad u=1-(x+1)z,\quad
x,z>0,\quad u>0,\quad N=3,
\]

with one atom in each tail group and \(h=2-(x+1)z\).

For the alternating incidence \(001/110\), \(r=u\), and

\[
G_R=3(2x+1)z^3+\frac{3x^2(x+1)^2z^4}{h}>0.
\]

For the unanimous incidence \(000/111\), \(r=1\), and

\[
G_R=-3x^2z^3+\frac{3(x+1)^4z^4}{h}.
\]

The latter expression can be negative. Its negativity, however, forces \(z<1/8\) and \(xz<1/4\), which imply

\[
2su-3z(s+u)>\frac{13}{16}>0.
\]

Thus every negative endpoint value in this branch is excluded even by the unrestricted coefficient-\(2\) incoming bound. This is a direct obstruction to that mechanism, independent of its already closed unanimous type family. The review supplies the elementary denominator estimates. The tiny third-type split in the diagnostic set has positive actual-cubic endpoint gap; one example does not exclude all such perturbations.

## Attainable center family

The scalar optimum can be realized by actual endpoint rows, so it is useful to separate a subset-sum obstruction from failure of the endpoint inequality itself. Take \(k\ge4\) unit atoms in \(I\), one atom of weight \(0<p\le1\) in \(P\), and let \(c\) point to \(P\) and exactly \(j\) incoming atoms, where \(3\le j<k\). Then the positive types are \(000,001,111\), and

\[
q=k+p^2,\qquad R_T=k+p^3=f(q),\qquad r=p+j.
\]

Choose

\[
z=\frac{p^2+j(k+p)-sk-k(k-1)/2}{k-j}>0.
\]

This makes \(r\) exactly the continuous endpoint center. It is a finite realization with no fractional atom assignment. The fixed diagnostic uses \(k=4,j=3,p=1/2,s=3/4,z=19/4\). After scaling by \(12\), the tournament weights are

\[
(s,z;P,I_1,I_2,I_3,I_4)=(9,57;6,12,12,12,12).
\]

Its paired second moment is \(4968>120^2/3\), and its coefficient-\(2\) incoming gap is negative. Nevertheless its actual-cubic endpoint gap is \(113469>0\), despite attaining both the split-moment envelope and the continuous row center. This is a failed feasibility mechanism with fully attainable data. No scan of the remaining parameters was performed.

## Exact diagnostic

The five named fixtures have the following exact values. Here \(G=S-4N^3/9-3zp^2\) is the actual tournament target gap, so the inverse-split ordinary-template margin is \(-9G\).

| Fixture | Actual-cubic endpoint \(G_R\) | Actual gap \(G\) |
| --- | ---: | ---: |
| Near-cycle unanimous | \(-91/33\) | \(2373\) |
| Near-cycle alternating | \(299/33\) | \(603\) |
| Near-cycle three-type split | \(1960126170601/6600\) | \(2684547897\) |
| Equal endpoints, five equal tail atoms | \(97995\) | \(146595\) |
| Attainable continuous center | \(113469\) | \(196737\) |

The unique negative endpoint fixture has coefficient-\(2\) incoming gap \(480771/4975>0\). It is not a negative combined-envelope point. Every table row has negative ordinary-template strict margin.

For each fixture, the program constructs the complete tournament, performs the inverse split \((a,b,c)=(p,s-p,z)\), retains every eligible edge, and checks every four-label multiset, including repetitions. The five templates have \(5,5,6,8,8\) labels and cover 926 multisets. Direct numerator reconstruction verifies

\[
9K-5N^3=-9G.
\]

The pinned conjunction comprises the exterior and cheap predicates from the previous residual route; its rational endpoint, group, and all-cut bounds; coefficient-\(2\) incoming, endpoint, and actual-variance bounds; the heavy-vertex theorem; domination and matching-shift bounds; transfer envelope; applicable uniform-cross and conditioned \(001/111\) regions; and the complete alternating and unanimous closures. The new complete \(100/101\) closure cannot occur in this representation because \(a,b\) have identical tail incidence; this fact is a representation restriction, not an omitted potential fixture. All applicable predicates are evaluated for every named fixture, including the unique negative endpoint example. No fixture survives.

The source/result pin the relevant theorem and helper hashes. This is the coefficient-\(2\) version of the conjunction at launch, based on the report at commit `a581c0b`. Concurrent improvements of that coefficient and unfinished family analyses were not silently added. This small fixed set gives no global infeasibility conclusion.

Calibration checks 12 scalar domains against 3,900 exact rational \(q,r\) points; checks 64 genuine equal-atom group profiles; verifies 16 evaluations of the two near-cycle identities; and checks each of three quartic identities at five exact points. The analytic proof, rather than these finite checks, establishes positivity throughout the equal-endpoint theorem.

## Review and resource

The [independent review](endpoint-frontier-review.md) includes the analytic derivation, an independent child check of the equal-endpoint positivity proof, and the separate source/fixture replay. The analytical phases used no mathematical execution. The final exact replay independently checked all five templates and 926 multisets, 213 classification predicates, 45 earlier rational bounds, 25 all-cut bounds, 30 additional numerical gaps, five independently constructed all-cut KKT certificates, and 48 quadratic pieces across 21 scalar domains. It did not rerun the producer calibration.

There were two producer invocations. The first stopped during imports, before any calibration or fixture work, because the new loader did not put `work/` on the module path required by the frozen transfer helper. The [failed source](endpoint-frontier-initial.py) and [failure/resource ledger](endpoint-frontier-ledger.json) retain its precise error, source hash, and command. The command installed `resource.setrlimit(resource.RLIMIT_CPU,(2,2))` before `runpy.run_path`, so the failed invocation had its CPU limit in place. It exported no CPU or RSS measurement; the ledger conservatively charges its full two-second allowance.

Adding the local import path resolved the issue. The successful finite invocation recorded 0.120465 process CPU seconds through its pre-export measurement and 25,559,040 bytes peak RSS at that point. A full external command report gave 0.12 user plus 0.01 system seconds at hundredth-second precision, and 25,755,648 bytes maximum RSS. The precise internal timer omits final JSON export and teardown; the external timing includes the wrapper. Neither is presented as a more precise complete runtime than it measures.

The independent review needed two invocations. Its first failed at a reviewer-side comparison between a serialized rational margin string and a numeric margin; it recorded 0.045348 process CPU seconds and 29,999,104 bytes peak RSS. The reviewer preserved that source and traceback, converted the input margin through `Fraction`, and completed the replay in 0.061823 process CPU seconds with 29,982,720 bytes peak RSS. The producer source and result were unchanged. The recorded review process intervals sum to 0.107171 seconds; like the producer counter, they end before export and teardown.

The ledger charges the full configured two-second limit for each producer invocation and the full one-second limit for each review invocation, totaling six CPU seconds of conservative allowance within the ten-second route allocation. The sum of the three available process measurements is 0.227636 seconds; the initial producer failure is unmeasured, so this is not a measured aggregate runtime. No numerical weight campaign, random generation, optimization restart, external solver, native dependency, or edit to an earlier source/result occurred. The existing all-cut helper does perform its small internal exact rational optimization. The failed producer import reached no mathematical fixture and therefore created no missing candidate record.

From the repository root, reproduce only the successful finite check with:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project python -c 'import resource,runpy; resource.setrlimit(resource.RLIMIT_CPU,(2,2)); runpy.run_path("research/weighted-template-counterexample/work/endpoint-frontier.py",run_name="__main__")'
```

This overwrites only the new result JSON. It performs no search. A future search design still needs a profile with negative combined bounds, realizable atom counts and endpoint rows, and no applicable exclusion. The scalar API narrows that feasibility question; it does not resolve it.
