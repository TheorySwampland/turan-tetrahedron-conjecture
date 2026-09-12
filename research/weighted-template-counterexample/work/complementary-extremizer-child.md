# Auxiliary proof for the complementary extremizer

## Result and scope

This note supplies the outgoing-mass bound and compression step completing the \(001/100\) argument in [complementary-extremizer.md](complementary-extremizer.md). It also independently checks the preceding reduction of the \(100\) group to one label. Together these arguments reduce a hypothetical counterexample maximizer to at most seven positive labels with two adjacent missing pairs, contradicting the [seven-label adjacent-pair theorem](seven-label-adjacent.md).

The earlier [extremizer theorem](complementary-tail.md) provides the compact maximization setup and the initial strict weight inequalities. The [core polynomial](complementary-tail-child.md) provides the stationary equations. An independent analytic subagent verified both outgoing-mass identities, the strict inequalities, both compression stages, and all empty-subtype boundaries. The parent independently checked the same closing argument. All work in this note is analytic; it uses zero mathematical program executions and makes no change to an earlier artifact.

## Setup and stationary deletion

The core has missing repeated-edge pairs \(ab,ac\), arc \(b\to c\), and weights \(x,y,z\). The tail groups have incidences

\[
c\to I\to a,b,
\qquad a\to P\to b,c.
\]

Their masses are \(u,v\), and \(h=x+y+z\). The tail tournament is otherwise arbitrary. No type \(101\) occurs, so retaining all eligible distinct triples is legal.

Suppose a counterexample exists. As established in the earlier extremizer theorem, fix its finite support cap, maximize over the finite collection of saturated template polynomials on compact weight simplices, and choose a maximizer with the fewest positive labels. A zero core weight leaves at most one missing pair; an empty tail group is covered by the sole-type theorem. Therefore

\[
x,y,z,u,v>0,
\qquad x\le z.
\]

Every transfer between positive weights is stationary. A legal endpoint deleting a tail label has strictly smaller numerator: a larger value contradicts maximality, while equality contradicts the minimum positive support choice. An endpoint deleting a core label has strictly smaller numerator because its positive support has at most one missing pair and cannot be a counterexample.

For an oriented pair \(i\to j\) of weights \(a,b\), let \(D_i,D_j\) be their outgoing masses outside that pair, and let \(E\) be the total weight of labels forming an eligible distinct triple with the pair. Fix \(a+b\) and write the new weight at \(i\) as \(t\). Up to affine terms, the restricted polynomial is

\[
-3t^3+3(a+b+D_i+D_j-2E)t^2.
\]

Stationarity at \(t=a\) therefore gives the exact endpoint identity

\[
\boxed{
F(i=0)-F=3a^2\{b-a+D_i+D_j-2E\}.
}
\]

The endpoint adds the removed weight to \(j\) and leaves every orientation fixed.

## Independent audit of the singleton reduction

Put \(c_0=y+2(z-x)>0\). The earlier extremizer theorem proves, for each \(P\)-label of weight \(q_j\),

\[
q_j>c_0+r_P(j)+r_I(j),
\]

where \(r_P(j),r_I(j)\) are its outgoing masses into the two tail groups. It also proves that \(P\) is transitive, ordered from larger weights to smaller ones.

Apply the endpoint identity to \(a\to P_j\). The eligible third-label mass is exactly

\[
E=y+z+r_I(j).
\]

The two outgoing masses outside the pair are \(v-q_j\) and \(y+z+r_P(j)+r_I(j)\). Deleting \(a\) is a matching endpoint, so

\[
F(a=0)-F=3x^2\{v-h+r_P(j)-r_I(j)\}<0.
\]

For the last label \(j\) of the transitive order, \(r_P(j)=0\). Consequently

\[
q_j>c_0+r_I(j)>c_0+v-h=v+z-3x.
\]

If \(P\) has at least two labels, choose its first label \(i\) and last label \(j\). There are no eligible core or \(P\)-labels completing \(i,j\); the only eligible third labels lie in the \(I\)-cycle class \(P_j\to I\to P_i\). Its mass \(E\) is at most \(r_I(j)\). Hence

\[
\Lambda:=D_i+D_j-2E\ge2(y+z)-r_I(j).
\]

Deleting \(i\) and using minimum support gives

\[
q_i>q_j+\Lambda>2(y+z)+c_0=3y+4z-2x>3x-z.
\]

The final inequality uses \(y>0\) and \(z\ge x\). But the last-label inequality gives \(v-q_j<3x-z\), whereas \(v-q_j\ge q_i\). This contradiction proves that \(P\) has exactly one positive label. Each endpoint stays within the support cap and the legal \(001/100\) family unless a core label vanishes, in which case the matching theorem applies. All strict inequalities are justified by these endpoint facts.

## Outgoing mass of the remaining label

Let the sole \(P\)-label have weight \(v\), and let

\[
r=\sum_{i\in I:\ P\to i}w_i
\]

be its outgoing \(I\)-mass. The stationary core identity \(Q_P=v^2\) becomes

\[
v^2=2v(y+z+r)-2xz,
\qquad
r=\frac v2-y-z+\frac{xz}{v}.
\]

The already excluded \(001/110\) reference, obtained by reversing \(P\to b\), must have strictly smaller numerator. Its stationary gain is \(-3yT\), where

\[
T=(2z+y)v-2xz>0.
\]

The preceding endpoint deleting \(a\) gives \(r>v-h\). Substituting the stationary expression for \(r\), this is equivalent to

\[
U=2x(v+z)-v^2>0.
\]

These two strict inequalities imply the crucial bound

\[
\boxed{\quad 0\le r<x.\quad}
\]

There is an elementary two-case certificate. If \(v\le x\), then

\[
r=\frac{v-y}{2}-\frac{T}{2v}<\frac{x}{2}.
\]

If \(v\ge x\), then the exact identity

\[
r=x-y-\frac{(v-2x)^2}{2x}
-\frac{(v-x)U}{2xv}
\]

gives \(r<x\). Every denominator is positive, and the final term is nonpositive in this case. The overlap \(v=x\) is harmless.

Equivalently, \(v\) lies strictly between \(v_0=2xz/(2z+y)\) and \(v_1=x+\sqrt{x^2+2xz}\). The function \(r(v)\) is convex, with values \((v_0-y)/2<x/2\) and \(\sqrt{x^2+2xz}-y-z<x\) at those endpoints. The two-case identities above avoid introducing radicals into an exact checker.

## Total incoming mass

For a positive \(I\)-label \(i\) of weight \(w_i\), let \(r_{II}(i)\) be its outgoing mass inside \(I\), and let \(\varepsilon_i=1\) if \(i\to P\), and zero otherwise. For the arc \(c\to i\), the eligible third-label mass and outgoing masses outside the pair are

\[
E=x+y+\varepsilon_i v,
\qquad D_c=u-w_i,
\qquad D_i=x+y+r_{II}(i)+\varepsilon_i v.
\]

The stationary endpoint deleting \(c\) is a matching endpoint. Thus

\[
u-h+r_{II}(i)-\varepsilon_i v<0.
\]

Since \(I\) is nonempty, \(r_{II}(i)\ge0\), and \(\varepsilon_i\le1\), this implies

\[
u<h+v.
\]

Write \(\ell=x+y\). The strict original \(P\)-weight inequality now reads

\[
v>y+2(z-x)+r\ge y+2(z-x).
\]

Together with \(x\le z\), it gives \(\ell+v>z\). Therefore

\[
\boxed{\quad u<h+v<2(\ell+v).\quad}
\]

## Sequential compression

Use the [fixed-outside interpolation lemma](alternating-extension.md): in a complete tournament pool of mass \(H\), suppose two labels have identical incidences to every vertex outside the pool, with outgoing outside mass \(B\). Their same-type interpolation coefficient obeys

\[
\Lambda\ge2B-H+(\text{pair mass}).
\]

If \(2B\ge H\), some endpoint deleting a positive label strictly increases the numerator. Repeating is legal and preserves the pool mass and all incidences to vertices outside it. Contributions of the fixed outside labels are \(3B\) times the moving second moment plus affine terms; this is why their complete identical incidence, rather than just an equal total score, is used.

Partition \(I\) into

\[
J=\{i:i\to P\},\qquad O=\{i:P\to i\},
\qquad w(O)=r.
\]

First take the pool to be all of \(I\), of mass \(u\), and compress only pairs of labels in \(J\). They have identical incidences to the core and to \(P\), with outgoing outside mass \(\ell+v\). The strict bound \(u<2(\ell+v)\) supplies the lemma. Consequently \(J\) may be reduced to at most one label.

Next take the pool to be \(O\), of mass \(r\). If \(J\) has one surviving label, split \(O\) according to the direction of its arc to that label. There are at most two subtypes. Within each subtype, all incidences to the core, to \(P\), and to the surviving \(J\)-label are identical. The outgoing outside mass is at least \(\ell\). Since

\[
r<x<2\ell,
\]

the lemma compresses each subtype to at most one label. If \(J\) is empty, there is just one subtype and no split is required. If \(O\) is empty, this second stage is omitted. These alternatives cover \(r=0\) and \(r=u\); the earlier matching and sole-type reductions already cover an empty whole group or zero core weight.

Throughout both stages, the surviving labels inherit their old arcs, transfers stay within a fixed \(I\)-to-\(P\) incidence class, and no \(I\)-\(P\) arc is reversed. The values \(x,y,z,u,v,r\) remain fixed. Every resulting saturation is still legal in \(001/100\), and its only missing repeated-edge pairs remain \(ab,ac\). Thus the second-stage inequalities persist after the first stage; no new stationarity assumption is needed after a compression.

The final support contains at most one \(J\)-label, two \(O\)-labels, one \(P\)-label, and three core labels: at most seven positive labels with two adjacent missing pairs. Its numerator is at least the original numerator, and every actual positive-label deletion strictly raises it. The seven-label adjacent-pair theorem therefore contradicts the assumed counterexample. Equivalently, at the chosen maximal template any required strict deletion is already impossible, and the surviving support bound gives the same contradiction.
