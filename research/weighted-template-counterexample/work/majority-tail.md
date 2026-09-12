# An actual obstruction in the \(100/111\) family

## Result

The full \(100/111\) family remains open. This note proves an actual arbitrary-support obstruction to two specific approaches: moving only the core weights to a boundary, and paying for any direct one-pair completion using the optimal joint moment-and-variance formula. A finite menu of transformations to closed families also strictly decreases the numerator on this obstruction.

The family consists of core weights \((x,y,z)=(2,2,1)\), a singleton type-\(100\) label of weight \(2\), and an arbitrary actual tournament of type-\(111\) labels with total weight \(2\), all pointing toward that singleton. Every member is legal and has density at most

\[
\frac{130}{243}=\frac59-\frac5{243}.
\]

It is therefore not a counterexample. The result identifies a limitation of the specified proof methods; it does not rule out combinations of transformations, stronger cubic bounds, or a full exclusion by another method. In particular, the loss in a completion can be paid by its actual deficit, but the quoted universal joint formula is too small to certify that payment even when supplied with the exact actual variance.

## Exact reduction

For a general \(100/111\) template, delete zero-weight labels and assume positive total mass when discussing density. A zero core weight leaves at most one missing pair and is covered by the [matching theorem](matching-theorem.md). Write the positive core weights as \(x,y,z\), the missing pairs as \(ab,ac\), and the core arc as \(b\to c\). Put

\[
U=111,\quad V=100,\quad
u=\sum_{i\in U}w_i,\quad v=\sum_{i\in V}w_i,\quad t=u+v,
\]

\[
Q_V=\sum_{i\in V}w_i^2,\qquad
A=\sum_{i\in U,\ j\in V\atop i\to j}w_iw_j,\qquad q=Q_V+2A.
\]

Bits indicate arcs from the core toward the tail. Neither type is \(101\), so the [exact adjacent-pair formula](missing-pair.md) requires no deletion: the eligible saturation is legal and dominates every admissible distinct-edge subset. All subsequent identities concern that saturation. Let \(F_{\rm tail}\) be the numerator of the actual tail tournament. Direct counting gives

\[
\begin{aligned}
F={}&F_{\rm tail}+3tx^2+3u(y^2+z^2)+3q(y+z)\\
&+3y^2z+6xt(y+z)+6xyz.
\end{aligned}
\]

In particular, the tail dependence is actual: no independently selected score, moment, or cross-flow replaces it.

Merge \(b,c\) into a label of weight \(s=y+z\), which still points to \(U\) and receives from \(V\). This produces an actual one-missing-pair saturation \(L\), whose missing endpoints are \(a\) and the merged label. Then

\[
F=F_L+3yz(y+2x-2u).
\]

If instead the total core mass \(m=x+y+z\) is fixed, the same exact numerator is

\[
F=F_{\rm tail}+3tm^2+3qs-3vs^2
+3yz\{2(m-u)-y-2z\}.
\]

Every possible counterexample can be maximized over this compact core simplex while keeping its actual tail fixed. Every boundary is already excluded, so a counterexample maximum would be interior. Swapping \(y,z\) changes the numerator by \(3yz(z-y)\), allowing \(y\ge z\). The two stationary equations are

\[
q=2v(y+z)-2z(x-u),
\qquad
(y-z)(y+2x-2u)=yz.
\]

Thus an interior maximum has \(y>z\) and

\[
x-u=\frac{y(2z-y)}{2(y-z)}.
\]

These are necessary conditions on actual templates, not a sufficient feasibility test or a global exclusion. The elementary tail constraint \(0\le q\le v(v+2u)\) does not contradict them in general.

## A strict interior maximum with an actual tail

Fix \(u=v=2\), let \(V\) be a single atom, and direct every \(U\)-to-\(V\) arc toward \(V\). The internal tournament on \(U\) is arbitrary. Always

\[
t=4,\qquad A=4,\qquad Q_V=4,\qquad q=12.
\]

Fix total core mass \(m=5\). For \(s=y+z\), so \(x=5-s\), the exact formula becomes

\[
F=F_{\rm tail}+300+3f(s,z),
\]

\[
f(s,z)=-(z+2)(s-3)^2+18+z(z-3)^2,
\qquad 0\le z\le s\le5.
\]

If \(0\le z\le3\), then

\[
f(s,z)\le18+z(z-3)^2
=22-(4-z)(z-1)^2\le22.
\]

Equality requires \(z=1\) and \(s=3\). If \(3\le z\le5\), the constraint \(s\ge z\) gives

\[
f(s,z)\le18-2(z-3)^2\le18<22.
\]

Therefore \((x,y,z)=(2,2,1)\) is the unique global core maximum for every actual \(U\) in this family. Every different core distribution of total \(5\), in particular every zero-core endpoint, is strictly worse. The stationary conditions above hold there, with \(x=u=2\) and \(y=2z\).

Write the internal \(U\) moments and score energy as

\[
Q=\sum_{i\in U}w_i^2,\qquad
R=\sum_{i\in U}w_i^3,\qquad
E=\sum_{i\in U}w_i(e_i)^2,
\]

where \(e_i\) is the outgoing score inside \(U\). Since \(u=2\),

\[
0\le Q\le4,\qquad R\ge3Q-4,\qquad 0\le E\le\frac83.
\]

The middle inequality is the elementary identity \(8-6Q+2R=6\sum_{i<j<k}w_iw_jw_k\ge0\). The last follows from the nonnegative internal tournament numerator \(8-R-3E\).

The full tail numerator is \(F_{\rm tail}=8-R-3E+6Q\), so at the maximizing core,

\[
F=374-R-3E+6Q\le378+3Q\le390.
\]

The total mass is \(9\), proving the claimed density bound. Equality here requires \(Q=4\), hence a single positive \(U\) atom. The simplest witness has the five weights

\[
(a,b,c,U,V)=(2,2,1,2,2),\qquad U\to V,
\]

and exact numerator \(390\).

## Every direct joint-variance payment fails

For the same arbitrary \(U\) family, add one of the four possible missing arcs and delete exactly its newly forbidden distinct triples. This gives the actual one-missing-pair saturation, with numerator \(F_L\). The source numerator is \(F=F_L+p\), where the payment \(p>0\) depends only on total group masses.

For that completion let \(Q_{\rm part}\) be its part second moment, \(E_L=\sum_iw_i d_i^2\), and \(\mathcal V=E_L-(81-Q_{\rm part})^2/36\). The established [optimal joint theorem](pair-variance-optimal.md) supplies

\[
\frac59\,9^3-F_L\ge
J_{\beta_*}:=\frac{(Q_{\rm part}-27)^2}{12}+\beta_*\mathcal V,
\qquad \beta_*<\frac{52}{25}.
\]

The true endpoint scores and internal \(U\) data give the following exact table. The constants in \(E_L\) already include all core and \(V\) contributions.

| Added arc | Payment \(p\) | \(Q_{\rm part}\) | \(E_L\) |
| --- | ---: | ---: | ---: |
| \(a\to b\) | \(72\) | \(17+Q\) | \(128-2Q+E\) |
| \(a\to c\) | \(36\) | \(21+Q\) | \(106-2Q+E\) |
| \(b\to a\) | \(48\) | \(17+Q\) | \(120-2Q+E\) |
| \(c\to a\) | \(18\) | \(21+Q\) | \(100-2Q+E\) |

Expanding these expressions and using only \(Q\le4\), \(E\le8/3\) proves

| Added arc | Upper bound on \(J_2\) | Upper bound on \(\mathcal V\) | Upper bound on \(J_{\beta_*}\) |
| --- | ---: | ---: | ---: |
| \(a\to b\) | \(145/3\) | \(208/9\) | \(11291/225<72\) |
| \(a\to c\) | \(247/9\) | \(14\) | \(6427/225<36\) |
| \(b\to a\) | \(97/3\) | \(136/9\) | \(7547/225<48\) |
| \(c\to a\) | \(139/9\) | \(8\) | \(3619/225<18\) |

For example, the last row follows from the exact identities

\[
\mathcal V=\frac43Q-\frac{Q^2}{36}+E,
\qquad J_2=\frac{Q^2}{36}+\frac53Q+3+2E.
\]

The other rows differ by explicit constants and linear terms. Finally use

\[
J_{\beta_*}\le J_2+\frac2{25}\mathcal V.
\]

Every upper bound remains strictly below its payment. This holds uniformly over all actual finite \(U\) tournaments of total mass \(2\), with arbitrary real nonnegative atom weights and arbitrary internal orientations. Since the argument already uses the exact actual variance, substituting a stronger lower bound on that same variance cannot repair this proof method.

At the singleton witness, the four exact values of \(J_{52/25}\), in table order, are

\[
\frac{223}{5},\quad \frac{5171}{225},\quad
\frac{699}{25},\quad \frac{2363}{225}.
\]

Its actual reference deficits are respectively \(87,51,63,33\), which do exceed the payments. Thus there is no contradiction with the one-pair theorem or the actual source bound: it is the displayed universal lower estimate that loses too much information.

## A finite menu of unsuccessful transformations

The following changes preserve the actual tail weights and arcs, and then use the optimal eligible saturation in the target family. Here \(Q\) remains the actual internal \(U\) second moment. Direct edge counting gives the gains shown.

| Transformation | Closed target type pair | Gain in numerator |
| --- | --- | ---: |
| Reverse \(b\)-to-\(V\) incidence | \(110/111\) | \(-48\) |
| Reverse \(a\)-to-\(V\) incidence | \(000/111\) | \(-24\) |
| Reverse \(c\)-to-\(V\) incidence and repair | \(101/111\) | \(-30\) |
| Change \(V\) to \(001\), exchange \(x,z\) | \(001/111\) | \(-12\) |
| Change \(V\) to \(001\), keep weights | \(001/111\) | \(-6\) |
| Reverse every \(a\)-to-tail incidence | \(000/011\) | \(6Q-96\le-72\) |
| Reverse \(b\)-to-\(U\) incidence and repair | \(100/101\) | \(6Q-72\le-48\) |
| Reverse \(c\)-to-\(U\) incidence | \(100/110\) | \(3Q-30\le-18\) |

The closed targets follow from the [baseline reduction](adjacent-two-type.md), [marked theorem connection](marked-template-connection.md), [designated-arc exclusion](two-mark-collapse-reduction.md), [private closure](private-closure.md), [common-outgoing theorem](sink-closure.md), and [full \(101/111\) theorem](symmetric-private.md). The two targets requiring repairs include their exact optimal deletion costs in the table.

For example, changing type \(100\) to \(101\) generally has gain

\[
3z\{v(z+2y)-Q_V-2A\}
-6\min(xyz,xyv,xzv,yzv).
\]

On the present family this is \(3(10-12)-24=-30\). For the two \(001/111\) comparisons the general identities are

\[
F_{001/111}(z,y,x)-F_{100/111}(x,y,z)
=3y(y-2u)(x-z),
\]

\[
F_{001/111}(x,y,z)-F_{100/111}(x,y,z)
=3(z-x)\{v(x+z+2y)-q\}.
\]

The table covers precisely these eight transformations, separately applied to the source. It does not assert that every legal transformation or sequence of moves decreases the numerator.

## Discarded marked-only bound

Let \(T\) be the actual tournament on the merged label of weight \(s=y+z\) and the tail. Its marked outscore is \(u\). Substituting only the marked-tournament bound into the merge identity gives

\[
\begin{aligned}
5N^3-9F\ge G:={}&5x^3+(15s-12t)x^2\\
&+(15s^2-24st+15t^2-54yz)x\\
&-27yz(y-2u)+5(s-u)_+^3.
\end{aligned}
\]

At the fixed rational point

\[
x=\frac35,\quad y=z=\frac12,\quad
u=\frac14,\quad t=\frac{26}{25},
\]

this lower estimate equals \(-9801/40000\). The point already has \(z=2u\), a completion boundary; it is not a surviving counterexample candidate. This exact calculation rejects a proposed universal positivity proof of the bare scalar expression. No numerical search was used to obtain it, and no conclusion above assumes that the marked bound is simultaneously attained.

## Verification and resource

The [primary checker](majority-tail-check.py) and [result](majority-tail-result.json) verify eight polynomial identities, the discarded scalar evaluation, and five prescribed actual \(U\) tournaments: one atom, two atoms, a balanced directed triangle, a transitive four-label tournament, and a cyclic four-label tournament. They retain the full source templates, all twenty completion references, and all forty transformed targets. The receiver checks 65 template objects against 13,858 four-label multisets, including repeated labels. There is no weight or orientation search.

The first and only primary invocation passed, using 0.039688 process CPU seconds and 23,871,488 peak RSS bytes. The resource timer includes startup and checking through its snapshot, and excludes final export and teardown. There was no failed invocation, numerical optimization, native solver, package installation, or unrecorded mathematical helper. The unsuccessful marked-only argument is preserved above as an analytic route, not a failed process run.

The general formulas, unique core maximum, arbitrary-support extension, all four uniform variance-payment bounds, and scope limits received independent analytic review by the cover reviewer and its child. The [final independent audit](majority-tail-review.md) records the separate all-four algebra check, primary replay, resources, and frozen source/dependency hashes. The primary replay checks implementation; the universal obstruction follows from the exact formulas and inequalities above.

Replay from the repository root without overwriting the primary result:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project research/weighted-template-counterexample/work/majority-tail-check.py /private/tmp/majority-tail-replay.json
```
