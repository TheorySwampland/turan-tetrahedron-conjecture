# Heavy vertex region for the quantitative missing-pair bound

## Result

Let a complete tournament have total positive weight \(N\), a designated arc \(M\to c\), positive endpoint weights \(s=w_M,z=w_c\), and

\[
p=d_M-z,\qquad 0\le p<s,\qquad
S_T=\sum_iw_i^3+3\sum_iw_id_i^2.
\]

Suppose two individual vertices have weights \(a,b>N/3\). There can be no third such vertex. Put \(\tau=a+b-2N/3>0\).

**Theorem.** If either \(M\) is not one of these two heavy vertices, or the other heavy vertex points toward \(M\), then

\[
\boxed{
S_T-\frac49N^3-3zp^2>\frac{7N}{36}\tau^2>0.
}
\]

Deleting the designated arc and saturating gives a legal one-missing-pair template. The [exact collapse identity](two-mark-collapse-reduction.md) makes the displayed quantity equal to

\[
\frac59N^3-F_{\rm pair}-3z(s-p)^2.
\]

Any legal distinct-edge subset has a numerator at most the saturation's, so the same strict quantitative conclusion holds for it. The weights and support are unrestricted. The theorem concerns individual tournament weights, which must be distinguished from the part masses used by the matching theorem.

In terms of the one-missing-pair template, the theorem excludes all the following two-heavy-part cases:

* Both heavy parts are singleton labels outside \(\{M,c\}\).
* The paired part \(s+z\) and another singleton of weight \(b\) are heavy, and \(z>N/3\).
* The paired part and that singleton are heavy, \(s>N/3\), and \(b\to M\).

These regions include cases outside both the [small-part-moment theorem](quantitative-pair.md) and the [one-heavy-part incoming-variance theorem](quantitative-pair-incoming.md). The unrestricted designated-arc inequality remains open.

## Heavy tail inequality

Normalize \(N=1\) until homogeneity is restored. Name the heavy vertices so that \(a\to b\), without imposing a numerical order on their weights, and let

\[
h=1-a-b<\frac13,\qquad
\delta=h^2-\sum_{i\text{ light}}w_i^2,\qquad
\varepsilon=h^3-\sum_{i\text{ light}}w_i^3.
\]

The term “light” denotes every other vertex. Nonnegative weights give \(\delta\ge0\) and

\[
0\le\varepsilon\le\frac32h\delta.
\]

For example, the difference \(3h\delta/2-\varepsilon\) equals three times the sum of products over triples of distinct light weights.

Put

\[
\mu_0=ab+h(a+b),\qquad r_0=a^3+b^3+h^3.
\]

The [heavy-part score relaxation](matching-bound.md) has score intervals \([b,b+h]\) for \(a\), \([0,h]\) for \(b\), and \([0,a+b]\) for the light aggregate, with weighted mean \(\mu_0\). Write its minimum energy as \(E_0\), and set \(S_0=r_0+3E_0\). For \(h>0\), the tail-concentration lemma gives

\[
S_T\ge S_0+3\lambda\delta-\varepsilon
\ge S_0+\left(3\lambda-\frac32h\right)\delta,
\]

where \(\lambda\) is the clipping parameter for the score relaxation.

### Baseline margin

Every feasible score vector in the relaxed problem has total weight one and mean \(\mu_0\). The losing heavy vertex has score at most \(h\). Therefore

\[
E_0-\mu_0^2\ge b\Delta^2,
\qquad \Delta=\mu_0-h=ab-h^2.
\]

Write

\[
a=\frac13+x,\qquad b=\frac13+y,\qquad
\tau=x+y\in(0,1/3],\qquad k=xy\le\frac{\tau^2}{4}.
\]

The exact identities used in the [noncyclic matching proof](matching-cross-case.md) are

\[
\Delta=\tau+k-\tau^2\ge\frac23\tau,
\]

\[
J:=\frac49-(r_0+3\mu_0^2)
=3\{k\tau-(\tau^2-k)^2\}
\le\frac34\tau^3\le\frac14\tau^2.
\]

Since \(b>1/3\), these give

\[
S_0-\frac49\ge3b\Delta^2-J
>\frac49\tau^2-\frac14\tau^2
=\frac7{36}\tau^2.
\]

The same argument applies directly when \(h=0\), by omitting the zero-weight light coordinate.

### Clipping parameter

For two singleton heavy vertices, the parameter is explicit:

\[
\lambda=
\begin{cases}
a,&a\le b,\\[2pt]
\displaystyle\frac{a(b+h)}{a+h},&a>b.
\end{cases}
\]

If \(a\le b\), the three clipped scores are \((b,h,a)\); their weighted mean is \(\mu_0\). If \(a>b\), they are \((\lambda,h,\lambda)\), and the mean condition follows from

\[
(a+h)\lambda+bh=a(b+h)+bh=\mu_0.
\]

The required interval conditions hold because

\[
\lambda-b=\frac{h(a-b)}{a+h}\ge0,
\qquad b\le\lambda\le a,
\qquad \lambda<b+h
\]

in this second branch when \(h>0\). Thus these are exact minimizers by the clipping argument. In both branches \(\lambda\ge m:=\min(a,b)\). With \(L:=\max(a,b)\),

\[
2\lambda-h\ge2m-h>L,
\qquad 2m-h-L=3m-1>0.
\]

Combining this with the baseline margin proves the useful stronger inequality

\[
\boxed{
S_T-\frac49>\frac7{36}\tau^2+\frac32L\delta.
}
\]

When \(\delta=0\), strictness comes from the baseline margin. When \(h=0\), also \(\delta=0\), and the direct baseline argument proves the result without claiming a unique clipping parameter. Restoring arbitrary total mass changes the first margin to \(7N\tau^2/36\); the term \(3L\delta/2\) is already homogeneous of degree three.

## Designated arc application

Continue with \(N=1\), so every light weight is at most \(h<1/3\), whereas both heavy weights exceed \(1/3\).

### Light marked vertex

Suppose \(M\) is light. If \(c\) is also light, the condition \(p<s\) forbids either heavy vertex from being an outneighbor of \(M\): either one's weight alone would exceed \(s\). Hence all outneighbors contributing to \(p\) are light and distinct from \(c\). Their pair products with \(c\) occur in \(\delta\), giving

\[
\delta\ge2zp,\qquad p\le h<L.
\]

It follows that \(3L\delta/2\ge3Lzp\ge3zp^2\).

If \(c\) is heavy, the other heavy vertex cannot be an outneighbor of \(M\) for the same reason. Every contribution to \(p\) is again light. This time use its pair products with the light vertex \(M\):

\[
\delta\ge2sp,\qquad L\ge z,\qquad s>p.
\]

Then \(3L\delta/2\ge3Lsp\ge3zp^2\), strictly in the last comparison when \(p>0\). For \(p=0\), the positive baseline margin supplies strictness. Both cases prove the theorem with margin \(7\tau^2/36\).

### Heavy marked vertex receiving the other heavy arc

Suppose \(M\) is heavy and the other heavy vertex points toward it. The designated outneighbor \(c\) is necessarily light. Every contribution to \(p\) is also light. Thus

\[
\delta\ge2zp,\qquad p\le h<L,
\]

and the first comparison from the light-marked case applies unchanged. This completes the stated designated-arc coverage.

## Direct margin when both heavy parts are outside the pair

There is a stronger direct estimate for the first case in the result. Work in the original one-missing-pair template, with heavy singleton orientation \(a\to b\). The light total \(h\) contains both missing endpoints. In this paragraph let \(\delta_h=h^2-\sum_{P\text{ light}}w_P^2\) use **part** masses, and define \(\varepsilon_h\) similarly. The actual part moments and mean score satisfy

\[
r=r_0-\varepsilon_h,\qquad
\mu=\mu_0+\frac12\delta_h,
\qquad
r+3\mu^2\ge r_0+3\mu_0^2.
\]

Indeed, the difference is \(-\varepsilon_h+3\mu_0\delta_h+3\delta_h^2/4\ge0\), using \(\varepsilon_h\le3h\delta_h/2\) and \(\mu_0>h\).

Let \(d=s-p>0\). Since \(\mu\ge\mu_0>h\ge s+z\), the marked label's raw variance contribution obeys

\[
s(\mu-p)^2\ge s(d+z)^2\ge4zd^2.
\]

The second inequality follows from the nonnegative remainder

\[
s(d+z)^2-4zd^2=s(d-z)^2+4zd(s-d)\ge0.
\]

The losing heavy singleton contributes at least \(b\Delta^2\) to the same variance. It is distinct from \(M\), so the two contributions may be added. The same estimate on \(J\) therefore gives the stronger homogeneous bound

\[
\boxed{
\frac59N^3-F_{\rm pair}-3z(s-p)^2
>\frac{7N}{36}\left(a+b-\frac{2N}{3}\right)^2
+9z(s-p)^2.
}
\]

The completed-tournament proof and this direct proof are independent ways of treating this entire branch. The latter uses the original part moments; the former's \(\delta\) uses individual light tournament weights. These quantities are not interchanged.

## Remaining region

This does not prove the full quantitative one-missing-pair theorem. If the original template has two heavy parts and escapes the present theorem, then one of them must be the paired part \(s+z\), and the other must be a singleton of weight \(b>N/3\). The remaining possibilities are

* Both endpoints satisfy \(s,z\le N/3\). The heavy part \(s+z\) then does not supply a heavy individual vertex for the completed-tournament argument.
* The marked weight satisfies \(s>N/3\), and \(M\to b\). In this case \(p\ge b\) and \(p<s\) force \(s>b\). The mass \(p\) is not confined to the light tail, so the cross-product argument above does not pay the entire target term.

The one-heavy-part region with \(Q_{\rm part}>N^2/3\) and \(z>su/(s+u)\) is also not settled here. No relaxation point or legal template violating the target was found or sought by numerical search in this batch.

## Check and review

The [checker](pair-heavy-bound-check.py) verifies nine rational polynomial identities by coefficient comparison. It also evaluates three explicitly chosen tournaments at total mass \(100\), one for each missing-pair case listed in the result. Their squared part moments are \(3460,3940,3940\), all greater than \(10000/3\), and each has two heavy parts. Thus both previous sufficient regions are inapplicable to these examples. They illustrate the new hypotheses; they are not optimization output or evidence for an unproved universal claim.

For each example the program recomputes the score vector, the heavy-tail lower bound and target comparison, removes the designated arc, constructs every eligible distinct triple, and directly checks the resulting missing-pair template. The [exact result](pair-heavy-bound-check.json) stores all weights, arcs, edges, fractions, and source hashes. The three templates require 750 four-multiset checks in total. The checker imports sparse polynomial arithmetic, score construction, encoding, and the direct template receiver from the frozen [earlier checker](quantitative-pair-check.py), without modifying or executing its main routine.

An independent analyst checked the heavy-tail concentration application, both clipping formulas and their intervals, the positive baseline margin, all endpoint incidence cases, the zero-tail and zero-score boundaries, and the distinction between individual weights and part masses. The same analyst independently derived the direct two-heavy-singleton margin, which the primary investigation checked separately. No independent numerical execution was needed for these analytic reviews.

There was one successful exact checker execution, using 0.038131 total process CPU seconds and 23,166,976 bytes maximum RSS on macOS. There was no failed or discarded execution, optimization campaign, native solver run, or modification to a prior artifact. The continuous theorems follow from the analytic arguments, rather than the three finite illustrations.

From the repository root, reproduce the check with:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project python -c 'import resource,runpy; resource.setrlimit(resource.RLIMIT_CPU,(10,10)); runpy.run_path("research/weighted-template-counterexample/work/pair-heavy-bound-check.py",run_name="__main__")'
```

The command overwrites only the new result JSON. It does not launch a search or alter the frozen dependency.
