# Endpoint hexagon

The designated-arc target holds whenever the total incoming tail mass \(u\) is at most the first endpoint weight \(s\). This assertion permits all four tail types \(\{000,001,110,111\}\), arbitrary finite support, and every actual tail orientation. The proof uses the existing lower-face and feasible stationary-point certificates from the three-type theorem.

This note also records the exact two-variable projection for a general incoming mass. It does not, by itself, prove the target when \(u>s\).

## Actual group bound

Take a complete weighted tournament with designated arc \(M\to c\), endpoint weights \(s,z\), outgoing tail group \(P\) of mass \(p\), and incoming tail group \(I\) of mass \(u\). It suffices to treat \(s>p>0,z>0\); the other regimes reduce to the [original matching or tournament boundary](two-mark-collapse-reduction.md).

The pooled formulas below assume \(u>0\). The case \(u=0\) is already covered by the general incoming shift theorem used at the end.

Let \(v\) be the incoming mass pointing to \(c\), and \(h\) the outgoing mass pointing to \(c\). Thus \(v\) has type \(000\), \(u-v\) type \(001\), \(h\) type \(110\), and \(p-h\) type \(111\). Let \(X\) be the actual flow \(I\to P\). Their ranges are

\[
0\le X\le up,\qquad 0\le v\le u,\qquad0\le h\le p.
\]

The two external group means and the score of \(c\) are

\[
a=s+\frac{X+zv}{u},\qquad
b=u+\frac{zh-X}{p},\qquad
k=u-v+p-h.
\]

The atom expression, including the marked vertex, is

\[
B=s^3+z^3+u^3+p^3+3s(z+p)^2+3ua^2+3pb^2+3zk^2.
\tag{1}
\]

For \(p/2\le u\le2s\), the [actual group comparison](triple-endpoint.md) applies to \(I\), since \(a\ge s\ge u/2\). The outgoing group needs a threshold when \(b<p/2\). At fixed \(v,h\), that threshold is

\[
X_0=up+zh-\frac{p^2}{2}\ge0.
\]

If \(X_0\ge up\), the atom bound applies everywhere. Otherwise the corrected lower bound

\[
L(X)=B(X,v,h)+3p^2(b-p/2)
\]

agrees with \(B\) at \(X_0\), is strictly convex in \(X\), and has

\[
L'(X_0)=6s+\frac{6z(v+h)-3p^2}{u}\ge0.
\]

Thus the actual energy \(S\) is bounded below by the minimum of \(B\) on the cube of displayed scalar ranges. This is a lower relaxation of actual scores; it does not assert that every cube point has a common finite realization.

For \(u>2s\), the same expansion used in the three-type proof gives

\[
S\ge\min B-\Phi,\qquad
\Phi=\frac{u(5u-9s)^2}{45}.
\tag{2}
\]

Indeed an incoming label's additional score is its outgoing \(P\)-mass plus \(z\) if it points to \(c\). This is nonnegative. Its weighted sum is \(X+zv\), so the internal-energy proof and Jensen term apply unchanged. The loss \(\Phi\) is independent of \(X,v,h\), and the threshold argument remains valid.

## Exact projection

Set

\[
y=X+zv,\qquad t=v+h.
\]

The atom expression depends only on \(y,t\), with

\[
a=s+y/u,\qquad b=u+(zt-y)/p,\qquad k=u+p-t.
\]

The exact projected domain is the hexagon

\[
0\le t\le u+p,\qquad
\max(0,z(t-p))\le y\le up+z\min(u,t).
\tag{3}
\]

For a fixed \(t\), the possible values of \(v\) form the interval \([\max(0,t-p),\min(u,t)]\). Adding the independent interval \(0\le X\le up\) gives precisely (3), proving both necessity and sufficiency for this scalar projection. Its vertices, in cyclic order, are

\[
(0,0),\ (up,0),\ (up+zu,u),\ (up+zu,u+p),\
(zu,u+p),\ (0,p).
\]

The original cube has a null direction \((\Delta X,\Delta v,\Delta h)=(-z,1,-1)\); it preserves all three pooled scores. This explains why varying the incidence mass alone need not force a closed three-type endpoint.

On the hexagon the quadratic part is positive definite. The derivatives are

\[
B_y=6(a-b),\qquad B_t=6z(b-k).
\tag{4}
\]

## Boundary minimum

The only possible boundary minimum is on the open segment \(y=0,\ 0<t<p\). All other edges and vertices have a decreasing feasible direction.

On the bottom edge \(t=0\), \(b-k=-p-y/p<0\), so increasing \(t\) decreases the energy. On the top edge \(t=u+p\), \(k=0\) and \(b\ge z>0\), so decreasing \(t\) decreases the energy.

On the right vertical edge \(y=up+zu\), \(a=s+p+z\) while \(0\le b\le z\). Decreasing \(y\) is feasible and decreases the energy. On the upper sloping edge \(y=up+zt,\ 0<t<u\), one has \(b=0<a\), with the same decreasing direction.

On the lower sloping edge \(y=z(t-p),\ p<t<u+p\), the inward condition for a minimum would require \(B_y\ge0\), hence \(a\ge b=u+z\). But its tangential derivative is

\[
zB_y+B_t=6z(a-k)>0,
\]

because \(k<u\). This contradicts stationarity along an open edge.

The six vertices are excluded without imposing open-face conditions. At \((0,0)\) and \((up,0)\), increase \(t\). At \((up+zu,u)\) and \((up+zu,u+p)\), decrease \(y\). At \((zu,u+p)\), decrease \(t\). At \((0,p)\), decrease \(t\), whose derivative there is \(B_t=6z^2>0\). Each direction lies in the hexagon for a sufficiently small positive step.

On the remaining open left edge, stationarity in \(t\) and the inward sign in \(y\) give exactly

\[
t_*=\frac{p^2}{p+z},\qquad
s\ge u+\frac{zp}{p+z}.
\]

The resulting energy is the lower-face expression in the [complete lower-face lemma](triple-endpoint-lower.md). That lemma proves the strict target for \(s\ge p,u\ge p/2,p,z>0\) under precisely these conditions.

## Interior minimum and small incoming theorem

An interior minimum has \(a=b=k=\lambda\), where

\[
\lambda=\frac{z(u+p)+u(s+p)}{u+p+z}.
\]

Feasibility implies \(\lambda\ge s\) and \(\lambda\le u+p\). If \(u\le s\), it also gives \(\lambda\ge u\), while

\[
\lambda-(s+p)=\frac{z(u-s)-p(s+p)}{u+p+z}<0.
\]

Therefore the same three equal scores occur at the feasible stationary point of the old three-type rectangle,

\[
0<X'=u(\lambda-s)<up,\qquad
0<h'=u+p-\lambda<p,\qquad v'=0.
\]

The strict bounds follow from \(y>0,t>0\) at a hexagon interior: \(\lambda>s\ge u\), \(\lambda<u+p\), and the displayed upper bound \(\lambda<s+p\). The atom expression and its cubic part are unchanged. In particular \(h'=t>0\), so the denominator \(p-\beta=h'\) in the [complete feasible interior lemma](triple-endpoint-interior.md) is positive. That lemma proves the target at this point; its other cone coordinates may vanish without division by them.

Combining the lower edge and interior proves the target for \(p/2\le u\le s\). The [general incoming shift theorem](incoming-profile.md) handles \(0\le u\le p/2\), since its stronger mass condition \(u\le(1+\sqrt5)p/4\) holds. Thus every actual designated-arc template with \(u\le s\) is bounded by \(5/9\).

For general \(u\), the unrestricted stationary value is

\[
B_{**}=s^3+z^3+u^3+p^3+3s(z+p)^2+
\frac{3[z(u+p)+u(s+p)]^2}{u+p+z}.
\]

It is always a scalar lower bound on the hexagon minimum, but it is not universally above the target. When \(u>s\), its stationary point can have \(\lambda<u\), outside the earlier three-type feasible cone. Any extension using this lower bound must prove the required sign on its stated mass domain, and must retain \(\Phi\) when \(u>2s\).

## Verification scope

The projection and boundary proof were derived analytically from actual group scores. No mathematical process, numerical scan, or solver was run to write this note. The new scalar extension and any exact coefficient checks are separate work. This note requires independent analytic review before it is used as an accepted theorem in that assembly.
