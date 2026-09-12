# Continuous mixed-insertion frontier

Three analytic results narrow repeated-only insertion around the balanced cyclic baseline. A repair with at least one spoke strictly loses whenever every spoke's target mass is at most one third of its own weight. A separate comparison excludes repairs in which every spoke receives at most a specified majority threshold of incoming common-center mass. Finally, a three-common-center reverse chain ending at one spoke is excluded even outside both scalar conditions. All three statements have independent analytic review. No counterexample is produced.

An explicit seven-label template passes these two new necessary screens and has positive total reassigned common contribution. Its full density still loses, and the chain theorem excludes its entire incidence family. This diagnoses a limit of dropping the spoke terms or asserting that the common contribution is always nonpositive. It is not a claim that the template satisfies any unrelated residual conjunction elsewhere in the unit.

## Exact setup

The cyclic baseline has macrotypes \(AAB,BBC,CCA,ABC\), with equal macroclass totals \(s>0\). It has numerator \(15s^3\), total weight \(3s\), and density \(5/9\). All additions are repeated triples, written as directed arcs \(a\to b\) for \(aab\), and every addition is retained. Opposite new arcs are forbidden. The [exact star repair](multi-center.md) gives the best deletion of old edges; no distinct triple is inserted.

Work on positive support. For each active center \(a\), write \(x_a\) for its weight, \(y_a\) for internal-target mass, \(z_a\) for predecessor-target mass, \(t_a=y_a+z_a>0\), and \(u_a\) for incoming reverse mass from its successor macroclass. Partition the active centers into common centers \(C\) and spoke centers \(P\). Use the common branch at a tie, including an immaterial branch with \(u_a=s\). Set

\[
m_a=\begin{cases}
x_a,&a\in C,\\
2t_a,&a\in P.
\end{cases}
\]

Every genuinely cheaper spoke has \(2t_a<x_a\) and \(u_a<s\). The following identities also apply to prescribed branch choices when they use these coefficients consistently. In particular, reclassifying an immaterial branch as common changes both its own term and its credit to reverse sources; changing only one would be incorrect.

Reassigning incoming discounts gives

\[
\frac{\Delta K}{3}=\sum_{a\in C\cup P}g_a,
\qquad
g_a=x_a[x_at_a-z_a^2-sm_a+R_a],
\qquad
R_a=\sum_{a\to b\text{ reverse}\atop b\in C\cup P}x_bm_b.
\]

For every spoke, irrespective of target order,

\[
R_a\le\sum_{a\to b\text{ reverse}}x_b^2\le z_a^2,
\qquad
\boxed{g_a\le-x_at_a(2s-x_a)<0.}
\]

The previous [nonuniform theorem](nonuniform-insertion.md) proves that all-common repairs have nonpositive total change. Its proof does not imply that the common part \(\sum_{a\in C}g_a\) of an arbitrary mixed repair is nonpositive, because that part also receives spoke-target credits.

## One-third target-mass cap

**Theorem.** If every spoke satisfies \(t_p\le x_p/3\), then

\[
\boxed{\Delta K\le-3\sum_{p\in P}x_pt_p(2s-x_p).}
\]

The right-hand side is negative when \(P\ne\varnothing\). When there is no spoke, the earlier all-common theorem applies. The proof below establishes the stronger intermediate statement that the reassigned common part is nonpositive under this cap.

### Common reverse reward

Fix a common source of weight \(x\). Let \(M\) be the largest common-center weight in its predecessor class, or zero if none exists. In a selected reverse subset, let \(q\) be the mass of common targets and \(r\) the mass of other targets. The credit of a spoke target of weight \(w\) is at most \(2w^2/3\); passive targets have zero credit. Thus the total target credit is at most

\[
Mq+\frac23r^2.
\]

At fixed \(z=q+r\), this expression is convex in \(q\), so it is at most \(\max(Mz,2z^2/3)\). The reverse reward therefore satisfies

\[
\mathcal R(x)
\le\max\left(\frac{x(x+M)^2}{4},\frac{3x^3}{4}\right).
\]

There is a sharper bound

\[
\mathcal R(x)\le x^2M\qquad\left(x\le\frac{4M}{3}\right).
\]

To prove it, maximize over all predecessor subsets with the actual target credits fixed. A subset with no common target has reward at most \(3x^3/4\le x^2M\). Otherwise, removal optimality at a selected common target of weight \(v\) says the mass \(q\) of its other targets is at most \(x/2\). Replacing \(v\) by a largest available common target \(M\), if needed, changes the reward divided by \(x\) by \((M-v)(x-2q)\ge0\). With \(M\) selected, the remaining target credit is at most \(q^2\), giving

\[
\frac{\mathcal R(x)}x
\le xM+(x-2M)q\le xM.
\]

This subset maximization is an upper-bound relaxation with frozen credits, not a proposed simultaneous change of activity or branch choices. At \(x=4M/3\), a singleton spoke target can tie the no-common bound; the proof does not assume uniqueness of the common target at that endpoint.

The two estimates also imply \(\mathcal R(x)\le x^2\max(x,M)\). For \(x>4M/3\), they give the stricter cubic estimate

\[
\mathcal R(x)\le\frac{49x^3}{64}.
\]

### Class bound

Sort the common weights in one class as \(x_1\ge x_2\ge\cdots>0\), with inclusive prefix \(P_j=\sum_{i\le j}x_i\). Optimizing internal common insertions gives an upper bound: every common source targets all noncommon labels, and heavier common centers target lighter ones. Protected opposites with spoke insertions can only reduce this value. Internal gain minus common-arc cost is then \(-\sum_jx_j^2P_j\).

Let \(L\) be the largest common weight in this class, and \(M\) its predecessor common maximum. An empty common class contributes zero. Otherwise its reassigned contribution is at most

\[
\begin{cases}
B(L,M)=L^2(M-L)+(M-L)_+^3/6,&L\le4M/3,\\
-15L^3/64,&L>4M/3.
\end{cases}
\]

The heavy case uses the cubic reverse estimate on the largest source. Every remaining source is nonpositive because \(P_j\ge L>M\) and \(\mathcal R(x_j)\le x_j^2\max(x_j,M)\). In the regular case, \(\mathcal R(x_j)\le x_j^2M\); after its largest term, the positive tail telescopes using

\[
x^2(R-x)\le\frac{R^3-(R-x)^3}{6},\qquad0\le x\le R.
\]

Its difference is \(x(3R^2-9Rx+7x^2)/6\ge0\). Subsequent terms after the running prefix exceeds \(M\) are nonpositive. The same identity implies that the positive part of any class is at most \(M^3/6\).

### Cyclic sum

If all three class maxima satisfy \(L\le4M/3\), summing the regular bound gives a nonpositive result because

\[
D=\sum L^3-\sum L^2M
=\frac13\sum(L-M)^2(2L+M)
\ge\frac13\sum(M-L)_+^3.
\]

Otherwise let \(H\) be a global maximum, \(G\) its predecessor maximum, and \(J\) the third maximum. Write \(c_0=15/64\).

If \(G<3H/4\), the \(H\) class is heavy and contributes at most \(-c_0H^3\). When \(J<G\), the \(G\) class is nonpositive and the \(J\) class contributes at most \(H^3/6\). When \(G\le J\le H\), their combined positive contribution is at most

\[
B(J,H)+\frac{J^3}{6}
=H^3\left(\frac16-\frac j2+\frac{3j^2}{2}-j^3\right),
\qquad j=J/H.
\]

The scalar maximum on \([0,1]\) is

\[
\kappa=\frac16+\frac{1}{12\sqrt3}<\frac7{32}<\frac{15}{64}.
\]

Thus the heavy class pays the entire possible positive contribution of the other two. The first strict comparison follows from \(64<75\).

If instead \(G\ge3H/4\), a violated ratio must occur at \(G\), so \(G>4J/3\). The \(H\) and \(G\) classes contribute at most \(-H^2(H-G)-c_0G^3\), while the \(J\) class contributes at most \(H^3/6\). For \(g=G/H\in[0,1]\),

\[
1-g+c_0g^3-c_0
=(1-g)[1-c_0(1+g+g^2)]\ge0.
\]

Since \(c_0>1/6\), this case is also negative. Empty common classes are included in these cases; if all are empty, their sum is zero. Therefore the common part is always nonpositive under the one-third cap. Adding the spoke bounds proves the theorem.

### Sharpness and previous finite result

A sole internal insertion of target mass \(t\) from a spoke of weight \(x\), with \(x\ge3t\) and \(x+t\le s\), attains the displayed quantitative bound exactly. Thus its coefficient cannot be increased uniformly.

At positive integer macroclass totals \((4,4,4)\), every strict spoke has \((x,t)=(3,1)\) or \((4,1)\). The theorem now supplies a retrospective analytic exclusion of every repeated-only move at that denominator and a loss of at least 45 numerator units whenever a strict spoke occurs. The sole internal \(3\to1\) insertion attains \(-45\). The earlier [Q12 experiment](nonuniform-insertion-mixed.md) remains a finite computational record; it is not relabeled as an unrestricted continuous enumeration.

## Incoming common-mass criterion

Retain only the insertions whose sources belong to \(C\), and recompute their all-common repair from the original cyclic baseline. Let its numerator change be \(\Delta K_C\le0\). Merely deleting spoke insertions from the already repaired final template would not define this comparison correctly.

For a spoke \(p\), let \(U_C(p)\) be the total weight of common sources in its successor class that insert reverse arcs toward \(p\). Reassigning credits gives the exact identity

\[
\frac{\Delta K}{3}
=\frac{\Delta K_C}{3}
+\sum_{p\in P}x_p\left[x_pt_p-z_p^2-2st_p+R_p+2t_pU_C(p)\right].
\]

The term \(2x_pt_pU_C(p)\) accounts for common-source credit lost when the spoke becomes passive. Credits from spoke sources remain in \(R_p\). Hence

\[
\boxed{\Delta K\le-3\sum_{p\in P}x_pt_p[2(s-U_C(p))-x_p].}
\]

If every \(U_C(p)\le s-x_p/2\), the change is nonpositive, and is strictly negative when a positive spoke exists. For strictness, if \(\Delta K_C<0\) there is nothing more to show. If \(\Delta K_C=0\), the all-common equality classification makes \(C\) empty or the canonical three-center switch. Its reverse insertions only target common centers, so \(U_C(p)=0\) for every spoke; the residual loss is then strict.

Consequently, any positive balanced move needs a spoke satisfying

\[
\frac{x_p}{3}<t_p<\frac{x_p}{2},
\]

and it also needs a spoke receiving \(U_C(p)>s-x_p/2\ge s/2\). These two spokes need not be the same. These are necessary conditions, not a complete residual characterization.

## Three-common-center chain

Consider exactly one spoke of weight \(p>0\) and three common centers, one per macroclass, of weights \(a,b,c\). Their reverse target sets are the singletons forming

\[
c\longrightarrow b\longrightarrow a\longrightarrow p,
\]

where \(c\) and \(p\) lie in the same class. Common internal insertions and the spoke's legal own-class and predecessor target subsets are arbitrary. There can be any number of passive labels. Put \(t\) for the spoke's target mass, with \(0<t<p/2\).

The common internal gain minus common cost is at most \(-a^3-b^3-c^3\). Their reverse rewards are \(c^2b\), \(b^2a\), and \(ap(a+2t-p)\). Using the universal spoke bound gives

\[
\frac{\Delta K}{3}
\le-a^3-b^3-c^3+c^2b+b^2a+a^2p-ap^2+pt(p+2a-2s).
\]

Any additional protected-opposite constraint only lowers this upper bound. Two scalar cubic maxima eliminate \(c\) and \(b\):

\[
c^2b-c^3\le\frac{4b^3}{27},
\qquad
ab^2-\frac{23b^3}{27}\le\frac{108a^3}{529}.
\]

Writing \(k=421/529\) and \(H=p+2a-2s\), the remaining bound is

\[
-ka^3+a^2p-ap^2+ptH.
\]

If \(H\le0\) and \(a>0\), this is at most \(-a(ka^2-ap+p^2)<0\), because \(k>1/4\). At \(a=0\), the original spoke term is strictly negative. If \(H>0\), use \(t<p/2\) and \(p\le s\) to obtain

\[
\frac{\Delta K}{3}
<-ka^3+a^2p-\frac{p^3}{2}
\le\left(\frac{4}{27k^2}-\frac12\right)p^3<0.
\]

The last constant is negative; even \(k>2/3\) suffices. This proves the entire prescribed-branch chain family nonimproving at arbitrary balanced weights, including configurations outside both earlier scalar screens.

## Actual obstruction to a broader common-part claim

The retained seven-label example has macro map \([0,0,1,1,1,2,2]\), weights

\[
[35,15,25,18,7,10,40],
\]

and common centers \(\{0,2,5\}\) with full internal fans. Their reverse arcs are \(0\to6\), \(2\to0\), and \(5\to2\); the spoke insertion is \(6\to3\). It has \(s=50\), spoke ratio \(t/p=18/40=9/20\), and incoming common mass \(35>50-40/2=30\). Thus it lies beyond both new sufficient exclusions.

The common reassigned contributions, in units of \(\Delta K/3\), are \(525,6250,1500\), totaling \(8275>0\). The spoke contribution is \(-56160\), so

\[
\Delta K=-143655,\qquad K=1731345,\qquad Q=150.
\]

The exact counterexample margin is \(-1292895\). This legal template disproves the unrestricted assertion that a mixed repair's common part is always nonpositive. It is excluded by the chain theorem, so it is not an unresolved candidate family or a counterexample to the density conjecture. A second fixed fixture already has positive common part at spoke ratio \(3/8\), while satisfying the incoming-mass exclusion.

## Verification and resource

The one-third cap, incoming-mass comparison, branch convention, chain elimination, and the last example's arithmetic were independently reviewed before any mathematical execution. The investigation first obtained a weaker cap of \(3/10\), then sharpened the cyclic estimate to \(1/3\) before execution; there was no intermediate numerical campaign. The invalid unrestricted common-part assertion is retained above with an actual template, rather than used as a proof step.

The [checker](mixed-insertion-frontier-check.py) completed exactly five predetermined fixtures without a search or denominator-grid extension. It reconstructed the optimal repaired template and the recomputed common-only template, checked their exact scores and full multiset legality on 1,582 four-label multisets in total, reconciled the redistribution and incoming-credit identities, and evaluated the applicable rational class and chain bounds. All ten complete certificates and per-center quantities are retained in the [result](mixed-insertion-frontier-result.json).

| Fixed fixture | \(\Delta K\) | Common part \(\sum_C g_a\) | One-third cap applies | Incoming-mass criterion applies |
| --- | ---: | ---: | --- | --- |
| Sole internal spoke | \(-45\) | \(0\) | Yes | Yes |
| Previous Q12 mixed attainer | \(-45\) | \(0\) | Yes | Yes |
| Heterogeneous capped chain | \(-17205\) | \(-935\) | Yes | Yes |
| Positive common part at ratio \(3/8\) | \(-1056\) | \(8\) | No | Yes |
| Beyond both new sufficient conditions | \(-143655\) | \(8275\) | No | No |

The final three fixtures also satisfy the continuous chain bound. All ten receiver inspections report validity. The [durable independent review](mixed-insertion-frontier-review.md) distinguishes its analytic and source checks from the producer's executed receiver checks.

There was one successful mathematical invocation and no failed, censored, or expanded run. Its process-CPU snapshot was 0.161286 seconds, with peak RSS 37,109,760 bytes, within the one-second invocation guard and the five-second/200-MB route allocation. Export and shutdown occur after this recorded CPU snapshot. It used CPython 3.14.6 and one worker; the pre-run load and dependency hashes are retained in the JSON. Analytic review and read-only metadata extraction did not rerun the mathematical check.

Reproduce from the repository root, keeping the archived result unchanged:

```sh
UV_CACHE_DIR=/private/tmp/turan-mixed-insertion-frontier-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-mixed-insertion-frontier-pycache uv run --no-project python research/weighted-template-counterexample/work/mixed-insertion-frontier-check.py --output /private/tmp/mixed-insertion-frontier-recheck.json
```

SHA-256 values:

* `mixed-insertion-frontier-check.py`: `59651cb57637b48a0af1668e33bec0dbdb33d469e68bd87103f1e9c12ad6454d`.
* `mixed-insertion-frontier-result.json`: `60ea7e99c827c855f1a69f775ef11c0cd490e0693a7aefb2ea2fd1cfe660f3eb`.

The unrestricted balanced mixed-repair problem remains open beyond the proved conditions and chain family. Unbalanced macro totals, inserted distinct triples, and other baseline families remain separate possibilities.
