# Complete exclusion of 001/100

## Theorem

Every admissible finite weighted template whose only missing repeated-edge pairs are \(ab,ac\), whose core arc is \(b\to c\), and whose positive tail types lie in \(\{001,100\}\), has density at most \(5/9\). The weights are arbitrary nonnegative real numbers, and the tail support and all tail orientations are unrestricted.

This closes the entire family left open by the [complementary-tail analysis](complementary-tail.md), adding one complete two-type exclusion. It does not prove strictness for every positive-core template, exclude additional whole pairs, or resolve the unrestricted counterexample objective.

## Extremizer and deletion identity

Let the core weights be \(x,y,z\). The two tail incidences are

\[
c\to I\to a,b,
\qquad a\to P\to b,c.
\]

Write \(u=w(I)\), \(v=w(P)\), and \(h=x+y+z\). No type \(101\) occurs, so the full eligible distinct-edge saturation is legal by the [adjacent-pair repair criterion](missing-pair.md). It dominates every legal distinct-edge subset at the same nonnegative weights.

Suppose a strict counterexample exists. Normalize its total mass to one, fix a support cap equal to its number of labels, maximize the saturated density over the finitely many type assignments and tail orientations with that cap, and then minimize the number of positive labels among maximizers. Compactness of the weight simplices gives such a maximizer. All its positive weights are interior variables, so every fixed-sum transfer between two positive labels has zero derivative at the maximum.

A zero core weight leaves at most one missing pair, and an empty tail group is covered by the [single-type theorem](adjacent-one-type.md). These cases cannot be counterexamples. Thus \(x,y,z,u,v>0\). The [previous extremizer theorem](complementary-tail.md) supplies

\[
x\le z,
\qquad
q_j>c_0+r_P(j)+r_I(j)
\quad(j\in P),
\qquad c_0=y+2(z-x)>0,
\]

where \(q_j\) is the label weight and \(r_P(j),r_I(j)\) are its outgoing masses in the two tail groups. In particular the tournament on \(P\) is transitive in descending weight order.

We use one general exact identity. Let \(i\to j\) be an arc with positive weights \(\alpha,\gamma\), and let \(D_i,D_j\) be their outgoing masses outside the pair. Let \(E\) be the total weight of labels \(k\) for which \(\{i,j,k\}\) is a retained eligible distinct triple. Fix \(R=\alpha+\gamma\), put the weight of \(i\) equal to \(t\), and keep every other weight and every arc fixed. The restricted numerator is

\[
f(t)=-3t^3+3(R+D_i+D_j-2E)t^2+\lambda t+\kappa.
\]

At an interior stationary weight, exact expansion gives

\[
\boxed{
f(0)-f(\alpha)
=3\alpha^2\{\gamma-\alpha+D_i+D_j-2E\}.
}
\]

Deleting a core label gives a matching template, whose density is strictly below the hypothetical counterexample value. Deleting a tail label must also strictly lower this selected value: an increase contradicts maximality, and equality contradicts minimal positive support. Every application below therefore has a strictly negative deletion gain. Legality persists throughout each transfer because its fixed saturation is legal independently of the weights.

## The P group is a singleton

Apply the deletion identity to \(a\to P_j\). Its relevant outside masses are

\[
D_a=v-q_j,
\qquad D_j=y+z+r_P(j)+r_I(j),
\qquad E=y+z+r_I(j).
\]

The core vertices \(b,c\) both give eligible triples with \(a,P_j\). An \(I\)-label gives one exactly when \(P_j\to I\); another \(P\)-label never does, since \(a\) is a source. Thus deleting \(a\) has gain

\[
3x^2\{v-h+r_P(j)-r_I(j)\}<0,
\]

and hence

\[
r_I(j)>v-h+r_P(j).
\]

Let \(j\) be the last label in the transitive \(P\)-order. Then \(r_P(j)=0\), so its previous weight inequality gives

\[
q_j>c_0+r_I(j)>c_0+v-h=v+z-3x.
\]

Suppose \(P\) has another label, and let \(i\) be its first label. For the arc \(P_i\to P_j\), no core label gives an eligible distinct triple, because the two labels have identical core incidence. No other \(P\)-label gives one, because the \(P\)-tournament is transitive. The only eligible third labels lie in \(P_j\to I\to P_i\).

Partition the remaining tail labels into the four relative directions as in the [interpolation lemma](type-compression.md). With masses \(A_0,B_0,C_0,D_0\), the quantity in the deletion identity satisfies

\[
D_i+D_j-2E=2(y+z)+2A_0+C_0-D_0
\ge2(y+z)-r_I(j).
\]

The negative gain from deleting \(i\), followed by the old inequality for \(j\), gives

\[
q_i>q_j+D_i+D_j-2E
>2(y+z)+c_0=3y+4z-2x>3x-z.
\]

The last strict inequality follows from \(3y+5(z-x)>0\). But \(v-q_j\ge q_i\), whereas the preceding bound on \(q_j\) gives \(v-q_j<3x-z\). This contradiction proves that \(P\) consists of one label, of weight \(v\).

## Its outgoing I mass is small

Let \(r\) be the outgoing \(I\)-mass of this single \(P\)-label. The stationary core identity from the [exact core polynomial](complementary-tail-child.md) becomes

\[
v^2=2v(y+z+r)-2xz,
\qquad
r=\frac v2-y-z+\frac{xz}{v}.
\]

The earlier legal flip into the excluded \(001/110\) family has gain

\[
3y(yv-v^2+2vr),
\]

which must be negative. Deleting \(a\) into this \(P\)-label also has negative gain \(3x^2(v-h-r)\). Therefore

\[
T:=(2z+y)v-2xz>0,
\qquad
U:=2x(v+z)-v^2>0.
\]

These inequalities give a short exact bound on \(r\). If \(v\le x\), then

\[
r=\frac{v-y}{2}-\frac{T}{2v}<\frac x2.
\]

If \(v\ge x\), then

\[
\boxed{
r=x-y-\frac{(v-2x)^2}{2x}
-\frac{(v-x)U}{2xv}<x.
}
\]

All denominators are positive and all subtracted terms are nonnegative; the second case is strict because \(y>0\). Thus in every case

\[
0\le r<x.
\]

We also need a bound on the entire \(I\)-mass. For any \(I\)-label of weight \(w\), write \(e\) for its internal outgoing \(I\)-mass, and put \(\varepsilon=1\) when it points toward \(P\), zero otherwise. In the arc \(c\to I_j\),

\[
D_c=u-w,
\qquad D_j=x+y+e+\varepsilon v,
\qquad E=x+y+\varepsilon v.
\]

Deleting \(c\) has gain \(3z^2(u-h+e-\varepsilon v)<0\). Since \(e\ge0\), this gives

\[
u<h+v.
\]

The old \(P\)-weight inequality is now \(v>y+2(z-x)+r\). Using \(z\ge x\), it implies \(x+y+v>z\), and consequently

\[
\boxed{u<h+v<2(x+y+v).}
\]

## Compression to seven labels

The [fixed-outside interpolation lemma](alternating-extension.md) applies to a pool of tournament labels of mass \(t\). Two moving labels must have identical incidence to each label outside the pool; their common outgoing mass there is \(B\). If \(2B\ge t\), one endpoint transfer strictly increases the numerator whenever both moving weights are positive.

The same lemma applies directly to the present saturated template. All missing-pair terms involve the fixed core weights and remain constant. Identical incidence to each fixed outside label makes its varying contribution affine apart from the term \(3B(w_i^2+w_j^2)\); the pool is a complete tournament. Thus the exact interpolation parameter is still \(2A_0+C_0-D_0+2B\), and the strict endpoint comparison is unchanged. No unproved simultaneous replacement by formal group moments is used.

Partition \(I\) into \(J=\{i:i\to P\}\) and \(O=\{i:P\to i\}\). Their masses are \(u-r\) and \(r\).

First use the entire \(I\) group as the pool. All labels of \(J\) agree toward the outside labels \(a,b,c,P\), and their common outgoing outside mass is \(x+y+v\). The preceding inequality gives \(u<2(x+y+v)\). Repeated endpoint transfers therefore compress \(J\), when nonempty, to one actual surviving label. The weights of the core and \(P\), and the two masses \(u-r,r\), stay fixed. Every surviving arc is inherited from the original template.

If \(J\) is nonempty, partition \(O\) according to its direction toward this surviving label. There are at most two classes. Use \(O\) itself as the pool, of mass \(r\). Within either class, all incidence toward the fixed labels \(a,b,c,P,J\) agrees. The common outgoing outside mass is at least \(x+y\), so

\[
r<x<2(x+y)
\]

permits the same compression of each class to one label. If \(J\) is empty, no refinement is needed: all of \(O\) has common outgoing outside mass \(x+y\) and compresses to one label. If \(r=0\), this second stage is empty.

The result has at most three \(I\)-labels, one \(P\)-label, and the three core labels: at most seven positive labels. It remains a legal saturated \(001/100\) template, has exactly the same two missing core pairs, and has numerator at least the hypothetical counterexample. The [seven-label adjacent-pair theorem](seven-label-adjacent.md), together with its smaller-support boundary theorem, bounds that result by \(5/9\), a contradiction. This proves the theorem.

## Route and verification

The initial continuation considered dominant-atom moment cuts and a second transitive ordering for \(I\). The useful advance was stronger: the two stationary deletion comparisons force the entire \(P\) group to one label. Its outgoing subset then has an exact scalar mass, and the two sign constraints above bound that mass strongly enough for actual sequential compression. No relaxation point is used as a candidate or as a realized template.

The [auxiliary derivation](complementary-extremizer-child.md) independently checks the singleton argument and derives the outgoing-mass comparison and compression. The [independent review](complementary-extremizer-review.md) audits the complete assembly, with a separate analytic child checking the fixed-outside reduction. The proof's arbitrary-support scope comes from these analytic reductions and the established seven-label theorem, rather than the finite fixtures below.

The [exact checker](complementary-extremizer-check.py) and [result](complementary-extremizer-result.json) verify eleven polynomial identities and nineteen restricted transfer curves in five deliberately constructed actual templates. Four singleton-\(P\) fixtures exercise both scalar branches, both empty-subtype cases, and all seven strict compression steps. One fixture starts with eleven labels and executes both compression stages to reach seven; another fixture with two \(P\)-labels checks the relevant pair-transfer coefficients without asserting extremizer stationarity. Original objects, transfer evaluations, endpoint choices, and compact final objects give 106 complete receiver checks and 44,631 four-label multiset checks. The recorded curves retain their four exact sampling weights, and the final objects retain actual edge sets and integer weights.

The first and only mathematical invocation passed, using 0.064288 process CPU seconds before export and 27,328,512 bytes peak RSS. It installed a five-second process CPU cap and checked measured peak RSS below 200 MiB. All analytic and source reviews used no mathematical execution. No failed invocation, scalar or orientation search, solver, dependency installation, or previous-file edit occurred in this continuation. The checker records caught execution failures separately rather than replacing the successful result.

From the repository root, reproduce into a separate result:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project research/weighted-template-counterexample/work/complementary-extremizer-check.py /private/tmp/complementary-extremizer-replay.json
```
