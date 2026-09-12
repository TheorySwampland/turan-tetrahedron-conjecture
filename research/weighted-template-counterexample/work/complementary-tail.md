# Transfer and extremizer structure for 001/100

## Result

This note gives two exact reductions from the remaining adjacent-pair family \(001/100\) to the already excluded \(001/110\) family. It also proves that a hypothetical counterexample maximizing density with the fewest positive labels has a transitive, sharply ordered \(100\) tail group. It does not exclude the complete family and supplies no counterexample.

The accompanying [core analysis](complementary-tail-child.md) gives the exact core polynomial, a legal example where core optimization has a strict interior maximum, and an infeasible scalar obstruction showing why second moments and a cross-flow interval alone do not complete a proof. The results below keep actual tail labels and directions throughout each template transformation.

## Exact transfer

The missing repeated-edge pairs are \(ab,ac\), the core arc is \(b\to c\), and the core weights are \(x,y,z\). The two tail groups have incidences

\[
c\to I\to a,b,
\qquad a\to P\to b,c.
\]

Let their masses be \(u,v\), their second moments \(Q_I,Q_P\), and their directional cross-flows

\[
A=\sum_{i\in I,j\in P:i\to j}w_iw_j,
\qquad B=uv-A.
\]

All orientations within and between the tail groups are unrestricted. We may retain every eligible distinct triple: no type \(101\) occurs, so this saturation is legal by the [exact adjacent-pair criterion](missing-pair.md). It dominates any legal subset of those triples. Write \(F\) for its homogeneous ordered numerator and \(N\) for total weight.

Reverse every \(P\to b\) arc. The resulting types are \(001/110\), with the same core weights and every tail weight and tail arc unchanged. Both saturations are legal. The exact gain is

\[
\boxed{F_1-F=3y(yv-Q_P+2B).}
\]

To verify it, only the score of \(b\) and the scores in \(P\) change: \(d_b=z\) becomes \(z+v\), and each \(P\)-score decreases by \(y\). With \(J_P\) the outgoing score energy of \(P\) restricted to the tail,

\[
J_P=\frac{v^2-Q_P}{2}+B.
\]

The change of the score-square sum is \(y(v^2-yv-2J_P)\), while the cube and missing-pair terms stay fixed. The saturation identity gives the displayed gain. Therefore the [complete alternating-family theorem](alternating-closure.md) proves

\[
Q_P\le yv+2B\quad\Longrightarrow\quad F\le\frac59N^3.
\]

In particular the whole region \(y\ge v\) is excluded, since \(Q_P\le v^2\).

A second transformation retains every tail label, weight, and tail arc, exchanges its type \(001\leftrightarrow100\), and exchanges the core weights \(x,z\). The core labels, missing pairs, and arc \(b\to c\) remain fixed. Thus

\[
(x',y',z';u',v',Q_I',Q_P',A')
=(z,y,x;v,u,Q_P,Q_I,B).
\]

The exact core polynomial in the accompanying note shows that its gain is \(3y^2(x-z)\): every other contribution is invariant. This is a comparison between two legal templates, not an assertion that their densities are always equal. Applying the preceding flip to the transformed template gives a second reference in \(001/110\), with total gain

\[
\boxed{F_2-F=3y\{y(u+x-z)-Q_I+2A\}.}
\]

Consequently \(Q_I\le2A+y(u+x-z)\) is another sufficient condition for exclusion. Each comparison is valid for nonnegative real weights, including an empty tail group. Vanishing core weights are separately covered by the [matching theorem](matching-theorem.md).

## Counterexample extremizer

**Theorem.** If the family contains a finite weighted counterexample, it contains a density-maximizing counterexample with a finite support cap, chosen to use the fewest positive labels among such maximizers, with the following properties:

* All three core weights and both group masses are positive, and \(x\le z\).
* Both transfer brackets above are strictly negative. In particular \(y<v\) and \(B<v(v-y)/2\).
* Every label \(j\in P\), of weight \(q_j\) and outgoing tail mass \(r_j\), satisfies

\[
\boxed{q_j>y+2(z-x)+r_j.}
\]

* The tournament on \(P\) is transitive. Ordering it as \(P_1\to P_2\to\cdots\to P_m\), its weights satisfy

\[
q_j>y+2(z-x)+\sum_{k>j}q_k
+\sum_{i\in I:P_j\to i}w_i.
\]

In particular

\[
v>(2^m-1)\{y+2(z-x)\}.
\]

**Proof.** Normalize \(N=1\) and fix a support cap equal to that of any supplied counterexample. There are finitely many type assignments and tail orientations under this cap. Their saturated density polynomials attain a maximum on their compact weight simplices. Choose a maximum with the fewest positive labels. It still exceeds \(5/9\).

A zero core weight leaves at most one missing pair. An empty group is covered by the [single-type theorem](adjacent-one-type.md). Thus all three core weights and both groups are positive. If \(x>z\), the legal interchange above strictly raises density by \(3y^2(x-z)>0\), contradicting maximality. Hence \(x\le z\). A nonnegative gain to either \(001/110\) reference is likewise impossible.

Fix \(j\in P\) of weight \(q>0\), and keep \(r=y+q\) fixed while varying the weight \(t\) of \(b\); the weight of \(j\) is \(r-t\). Every other weight and every arc is fixed. The same saturation stays legal throughout \(0\le t\le r\). Only \(a\) can complete the pair \(b,j\) to an eligible distinct triple: at \(c\), the vertex \(j\) is a source; at any other tail label, either that label or \(j\) is a source. The relevant outgoing masses to labels other than \(b,j\) are \(z\) for \(b\), and \(z+r_j\) for \(j\). Therefore the restricted polynomial has the form

\[
f(t)=3t^3+3(2z+r_j-2x-2r)t^2+\lambda t+\kappa.
\]

The terms linear or constant in \(t\) need not be specified. Since both weights at the chosen maximum are positive, \(f'(y)=0\). Exact cubic expansion gives

\[
f(r)-f(y)=3q^2\{y-q+2(z-x)+r_j\}.
\]

If this gain were positive, maximality would fail. If it were zero, deleting the now zero-weight label \(j\) would give another maximum with smaller positive support. Hence it is strictly negative, proving the boxed inequality.

For each arc \(P_j\to P_k\), one has \(r_j\ge q_k\). Since \(y+2(z-x)>0\), the inequality forces \(q_j>q_k\). Every arc therefore points from a strictly larger weight to a smaller one. A directed cycle would give a strict cyclic ordering of real weights, which is impossible. Thus the tournament is transitive, and substituting its complete ordering gives the asserted stronger inequalities. Writing \(c=y+2(z-x)>0\), the suffix masses obey \(R_j>2R_{j+1}+c\), so induction gives \(v=R_1>(2^m-1)c\). \(\square\)

This theorem concerns an extremizer obtained after global maximization within the support cap. It does not assert that an arbitrary input whose \(P\)-tournament contains a cycle already has density at most \(5/9\); maximizing its weights or changing its template can lead to a different support or tail orientation.

## Stationary mass restriction and limitation

At a positive core stationary point the accompanying note proves

\[
Q_P=2v(y+z+u)-2A-2xz,
\qquad Q_I=2u(x+y)+2A+y^2+2xy-2z(x+y).
\]

Substitution into the two negative transfer brackets gives the additional necessary restrictions

\[
x<v\left(1+\frac{y}{2z}\right),
\qquad
u>z-\frac{y(x+y)}{2x+y}.
\]

These use actual moments and flows. They supplement the earlier completion screens \(x<2v\), \(z<2u\), and \(y<2z\). They do not complete the remaining optimization.

The exact core Hessian can be strictly negative definite with a positive interior optimizer; the retained legal six-label example proves that core endpoint deletion alone is unavailable. A separate strictly interior scalar point satisfies the stationarity, individual second-moment bounds, and cross-flow interval while violating the desired Euler bound. It is not realizable: every actual pair of tail groups satisfies

\[
Q_IQ_P\le A^2+B^2,
\]

obtained by partitioning the products \(w_iw_j\) by arc direction and then squaring their two directional sums. That inequality rejects the point exactly. A dominant-atom cut independently rejects it. The stronger ordinary-tail stability comparison in the accompanying note remains unproved on the residual domain.

## Verification

The [exact checker](complementary-tail-check.py) and [result](complementary-tail-result.json) verify thirteen polynomial identities and five deliberately constructed actual examples, including the legal six-label interior core maximum and mixed cross directions. The originals, references, and transfer values give 58 full repeated-label receiver objects and 7,697 four-label multiset checks. The scalar obstruction and its exact cross-moment violation are checked separately. These fixtures calibrate the transformations and the obstruction; they are not a finite search for a counterexample or a proof of arbitrary-support scope.

The single mathematical execution passed, using 0.028587 process CPU seconds before export and 23,298,048 bytes peak RSS. A preceding initialization attempt failed when macOS rejected the requested address-space limit, before any mathematical check or receiver import. Its exact command, error, and original source hash are retained in the [startup record](complementary-tail-attempt-1.json), with the [initial source](complementary-tail-attempt-1.py) preserved byte for byte. That startup did not export process CPU or RSS; the ledger charges it a conservative one-second CPU allowance based on the visible 0.1-second tool wall-time report. This allowance is not a measured process time. Including the successful measurement, the accounted total is 1.028587 seconds. The successful version retains the five-second process CPU cap and verifies measured peak RSS below 200 MiB. No solver, stochastic search, dependency installation, or discarded mathematical diagnostic was used.

The [independent review](complementary-tail-review.md) audits both actual transformations, the compact extremizer setup, endpoint strictness, stationary mass screens, and the transitive-weight conclusion. The core note also received a separate analytic audit. No earlier research artifact is modified by this batch.

From the repository root, reproduce while preserving the primary result:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project research/weighted-template-counterexample/work/complementary-tail-check.py /private/tmp/complementary-tail-replay.json
```
