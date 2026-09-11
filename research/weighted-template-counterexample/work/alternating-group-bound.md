# Alternating-group bound and mean-loss obstruction

## Result

For the adjacent incidence pair \(001/110\), the designated-arc inequality holds with arbitrary finite support, arbitrary internal tournaments, and arbitrary directions between the two tail groups throughout the region

\[
0<p\le s,\qquad p\le u\le2p,\qquad z\ge p/2.
\]

Here the collapsed tournament has vertices \(M,c\) of weights \(s,z\), with \(M\to c\), an incoming group \(I\) of mass \(u\), and an outgoing group \(P\) of mass \(p\). Their prescribed incidence is

\[
c\to I\to M\to P\to c.
\]

Write \(N=s+z+u+p\), \(d_i=\sum_{i\to j}w_j\), and

\[
S=\sum_iw_i^3+3\sum_iw_id_i^2.
\]

The proved bound is

\[
S\ge\frac49N^3+3zp^2.
\]

The [split reduction](two-mark-collapse-reduction.md) gives the saturated original template the numerator \(F=N^3-S+3xz(2p-x)\), where \(x+y=s\). For \(0<p<s\), its optimum is \(x=p\), so the bound proves density at most \(5/9\) throughout the stated region. The endpoint \(p=s\) is harmless. The existing matching argument already treats the different case \(p>s\).

Two additional exclusions cover uniform cross orientation, with arbitrary internal support:

* If every cross arc points \(P\to I\), the target holds whenever \(u\ge p\).
* If every cross arc points \(I\to P\), the target holds whenever \(z\ge s^2/(2s-p)\), assuming \(0<p<s\).

Complete derivations, including exact orientation-change screens for \(001/110\) and \(001/111\), are in the [analytic note](alternating-group-hard.md). Neither full two-type family is excluded by this work. In particular, these continuous parameter regions do not change the count of wholly excluded incidence pairs.

## Group comparison

Let \(Q_I,R_I\) denote the second and third moments in \(I\), with analogous notation for \(P\), and let

\[
A=\sum_{i\in I,\ j\in P\atop i\to j}w_iw_j,\qquad 0\le A\le up.
\]

The weighted scores inside the entire tail have sums

\[
J_I=\frac{u^2-Q_I}{2}+A,\qquad
J_P=\frac{p^2-Q_P}{2}+up-A.
\]

The exact energy is

\[
\begin{aligned}
S={}&s^3+z^3+3s(z+p)^2+3zu^2+S_{I\cup P}\\
&+3us^2+3pz^2+6sJ_I+6zJ_P.
\end{aligned}
\]

Jensen within each group gives the lower bound

\[
B_J=s^3+z^3+3s(z+p)^2+3zu^2+R_I+R_P
+\frac{3(us+J_I)^2}{u}+\frac{3(pz+J_P)^2}{p}.
\]

The new argument proves \(B_J\) is sufficient in the stated region. For a group of mass \(h\), moments \(Q,R\), and external part \(b\) of its mean score, the exact identity

\[
\begin{aligned}
&R+3h\left(b+\frac{h^2-Q}{2h}\right)^2-h^3-3hb^2\\
&=\frac12(h^3-3hQ+2R)
+3(b-h/2)(h^2-Q)+\frac3{4h}(h^2-Q)^2
\end{aligned}
\]

is nonnegative when \(b\ge h/2\), because \(h^3-3hQ+2R=6\sum_{i<j<k}w_iw_jw_k\). In our region, \(b_I=s+A/u\ge u/2\) and \(b_P=z+(up-A)/p\ge p/2\). Replacing each group expression by its single-atom value therefore weakens the bound in a valid direction. This algebraic replacement makes no claim that the intermediate crossflow is realizable by two atoms.

The remaining expression is a quadratic in \(A\). Its unconstrained minimum is

\[
B_*=s^3+z^3+u^3+p^3+3s(z+p)^2+3zu^2
+\frac3{u+p}(us+pz+up)^2.
\]

Put \(r=s-p\), \(v=u-p\), \(L=r+v+z\), and

\[
P_3=5L^3-27(r^2z+rv^2+vz^2+2rvz).
\]

The ordinary three-cycle tournament bound gives \(P_3\ge0\) for nonnegative \(r,v,z\). The exact identity

\[
9(u+p)\left(B_*-\frac49N^3-3zp^2\right)
=(u+p)P_3+9p(p-v)L^2+54pvr(v+z)
\]

then proves the result when \(0\le v\le p\). The [standalone checker](alternating-group-hard-check.py) expands this identity, the quadratic completion, and the moment comparison exactly; all three checks [passed](alternating-group-hard-result.json).

## Exact limitation of the mean bound

The group-Jensen expression does not prove the target throughout the full family, even with feasible crossflow and the exact sharp third-moment minimum. The following actual tournament demonstrates the loss.

Take

\[
(w_M,w_c,w_{I_1},w_{I_2},w_{I_3},w_P)=(2,1,450,450,100,1).
\]

Use the prescribed alternating incidence, direct every cross arc \(I\to P\), and set \(I_1\to I_2\to I_3\to I_1\). This specifies every pair of the complete tournament. Then

\[
(s,z,u,p)=(2,1,1000,1),\quad
(Q_I,Q_P)=(415000,1),\quad
(R_I,R_P)=(183250000,1),\quad A=1000.
\]

The value \(R_I\) is the [sharp minimum at these two moments](tail-moment-bound.md): \(\lfloor u^2/Q_I\rfloor=2\), and the minimizing atoms are precisely \(450,450,100\). The actual full scores are

\[
(d_M,d_c,d_{I_1},d_{I_2},d_{I_3},d_P)
=(2,1000,453,103,453,1).
\]

The exact comparisons are

\[
\begin{aligned}
N&=1004,& S&=539167037,\\
\frac49N^3+3zp^2&=\frac{4048192283}{9},&
B_J&=448210787,\\
B_J-\left(\frac49N^3+3zp^2\right)&=-\frac{14295200}{9},&
S-\left(\frac49N^3+3zp^2\right)&=\frac{804311050}{9}.
\end{aligned}
\]

Thus the sharp-moment mean bound fails, while the actual target holds with a large margin. The omitted within-group score variance contributes exactly

\[
S-B_J=90956250.
\]

The stronger expanded group estimate used in the diagnostics is \(461073287\), which exceeds the target by \(101467300/9\). The other recorded pooled-tail, global-moment, and global joint-variance estimates also exceed the target. The two direct marked bounds alone fall short by \(3\). This fixture therefore identifies a limitation of the mean-only method; it does not obstruct the stronger combined method.

Its part second moment is

\[
Q_{\rm pair}=\sum_iw_i^2+2sz=415010,
\qquad Q_{\rm pair}-N^2/3=237014/3>0.
\]

Consequently the separate [quantitative pair screen](quantitative-pair.md), \(Q_{\rm pair}\le N^2/3\), does not apply to this example. No necessity of that screen is asserted.

For an explicit original template, split \(M\) into \(a,b\) of weights \(1,1\), keep \(b\to c\), and leave only \(ab,ac\) missing. The three \(I\)-labels have type \(001\), and \(P\) has type \(110\). Saturate the eligible distinct triples. The [fixture checker](alternating-group-obstruction.py) preserves every arc and every template edge in its [exact result](alternating-group-obstruction.json), and checks all 126 four-label multisets for the collapsed template and all 210 for the split template. Both are legal. The split has

\[
K=472881030,\qquad
\frac{K}{N^3}=\frac{236440515}{506024032}<\frac59,
\qquad 9K-5N^3=-804311050.
\]

The example has six collapsed labels and seven original labels, so its exclusion was already covered by the existing finite-support theorem. Its purpose here is calibration of a proposed universal lower bound, not new finite-search evidence.

## Bounded diagnostic and resource record

Before the analytic strip identity and the exact obstruction were found, two fixed rational aggregate diagnostics compared necessary lower bounds. They used exact two-group flow feasibility, cubic-moment supports, internal-energy bounds, target moments, mixed terms, and marked or joint-variance bounds. They did not enumerate actual templates or infer universal claims from finite success.

| Attempt | Exact aggregate cases | Feasible flow cases | Cases where combined bound closes | Recorded process CPU |
| --- | ---: | ---: | ---: | ---: |
| [Initial diagnostic](alternating-group-diagnostic.py), [result](alternating-group-diagnostic.json) | 4,847 | 4,520 | 4,520 | 1.111556 s |
| [Boundary refinement](alternating-group-refinement.py), [result](alternating-group-refinement.json) | 8,796 | 7,646 | 7,646 | 2.612736 s |
| Two atom-polynomial derivation helpers | — | — | — | 0.015024 s |
| Three retained polynomial identity checks | — | — | — | 0.000551 s |
| One actual obstruction and both exact template checks | — | — | — | 0.009772 s |

Total recorded mathematical computation was \(3.749639\) process CPU seconds, below the 10-second allocation. The three parent runs recorded peak RSS at most 25,509,888 bytes, below the 200 MB allocation. The child polynomial checks were small standalone exact expansions; their record measures CPU, not RSS. One initial fixture-check launch stopped before Python because the default uv cache was inaccessible; the successful launch used a writable temporary cache. No further grid or random search was run.

Each retained result pins its executable source or source dependencies. To reproduce the fixture from the repository root:

```sh
UV_CACHE_DIR=/private/tmp/turan-weighted-uv-cache \
uv run --no-project python research/weighted-template-counterexample/work/alternating-group-obstruction.py
```

This writes only the task's fixture result. The diagnostic source files specify their complete finite grids and reproduction entry points. The analytic note gives the separate identity-check command.

## Remaining question

The full \(001/110\) and \(001/111\) families remain open. For \(001/110\), further progress must handle weights outside the proved strip and the module conditions, while respecting feasible crossflow and retaining enough within-group information. The exact example above shows why optimal cubic moments and two group means alone cannot be assumed sufficient. The stronger all-cut or joint-variance route remains compatible with these results.
