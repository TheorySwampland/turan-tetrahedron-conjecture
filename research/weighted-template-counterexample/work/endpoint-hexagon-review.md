# Endpoint hexagon analytic review

**Verdict: PASS.** The complete final [primary note](endpoint-hexagon.md) was read and independently checked. Its actual-group lower bound, exact scalar projection, complete boundary classification, and designated-arc theorem for \(u\le s\) are valid. The primary SHA-256 reviewed here is `241d5bf0133725da573135cd7dacc21d8063acb227568cdcef3a27d98a5cbc32`.

The review does not, by itself, certify the separate scalar extensions for \(u>s\), the parent assembly of the full four-type family, or the unrestricted counterexample objective. The note's unrestricted stationary value is correctly used as a lower relaxation, and its large-group loss must be retained wherever that bridge is applied.

## Scope and independent work

The reviewer read the unit's root [entry document](../ENTRY.md) in full, followed by the complete primary note, [common incoming flip](common-incoming-flip.md), [three-type theorem](triple-endpoint.md), [interior lemma](triple-endpoint-interior.md), [incoming profile](incoming-profile.md), [tournament stability theorem](tournament-moment-frontier.md), and [inverse split](two-mark-collapse-reduction.md). The lower-face lemma was authored and independently reviewed during the earlier frozen task; its complete proof and scope remain the cited dependency here.

The reviewer checked both the geometry and the actual-group bridge. A child independently checked the complete primary note, all six edges, all six vertices, the Hessian, and the stationary map; that child also delegated a separate exact fiber audit. Those geometric checks agreed. The final primary revision explicitly excludes \(u=0\) from formulas dividing by \(u\) and makes the mapped rectangle coordinates strict. These were clarifications of the existing argument, with no substantive mathematical repair required.

No reviewer in this subtree performed a mathematical process execution, numerical search, solver call, or fixture enumeration. File reads, metadata checks, and writing this review were the only tool operations. Earlier exact records remain dependencies and were not replayed.

## Actual score bridge

Work in the substantive regime \(s>p>0\), \(z>0\). The inverse-split theorem separately handles \(p\ge s\), \(p=0\), and \(z=0\). The pooled calculation assumes \(u>0\); the incoming-profile theorem handles \(u=0\) without a division by that mass.

For an actual tournament, the weighted outgoing flow from \(I\) to \(P\) is \(X\), and its reverse flow is exactly \(up-X\). The incoming group's extra outgoing mass toward \(c\) has weighted sum \(zv\), while the outgoing group's corresponding sum is \(zh\). Hence the external means are precisely

\[
a=s+\frac{X+zv}{u},\qquad b=\frac{up-X+zh}{p},
\]

and the marked scores are \(d_M=z+p\) and \(d_c=k=u-v+p-h\). All these formulas concern the same actual tournament. There is no independent selection of moments or flows.

For a group of mass \(m\), moments \(Q,R\), and external mean \(b_0\), the previous group comparison follows from Jensen and the exact identity

\[
\begin{aligned}
&R+3m\left(b_0+\frac{m^2-Q}{2m}\right)^2-m^3-3mb_0^2\\
&=\frac12(m^3-3mQ+2R)
 +3\left(b_0-\frac m2\right)(m^2-Q)
 +\frac{3}{4m}(m^2-Q)^2.
\end{aligned}
\]

The first and last terms are nonnegative, and \(0\le m^2-Q\le m^2\). Thus the atom energy is a lower bound above the threshold, while below it the correction \(3m^2(b_0-m/2)\) is valid. This argument permits nonuniform external scores and arbitrary internal orientation.

When \(p/2\le u\le2s\), the incoming group is above its threshold because \(a\ge s\ge u/2\). For the outgoing group, the displayed \(X_0=up+zh-p^2/2\) is nonnegative. If it lies within \([0,up]\), the corrected bound has

\[
L''=6\left(\frac1u+\frac1p\right)>0,
\qquad
L'(X_0)=6s+\frac{6z(v+h)-3p^2}{u}
\ge6(s-p)\ge0.
\]

Therefore at every actual point with \(X>X_0\), the corrected lower bound is at least its value at the feasible threshold. At \(X\le X_0\), the atom comparison applies directly. If \(X_0\ge up\), that direct comparison applies everywhere. These cases prove \(S\ge\min B\) on the whole scalar cube, including \(X_0=0\) and \(X_0=up\).

## Large incoming bridge

The additional incidence to \(c\) does not invalidate the earlier large-group argument. For \(i\in I\), let \(e_i\) be its internal score and let \(a_i\ge0\) be its outgoing \(P\)-mass plus \(z\) if it points to \(c\). Then

\[
\sum_{i\in I}w_i a_i=X+zv=:A.
\]

Expanding \(d_i=s+e_i+a_i\), discarding only \(6\sum_iw_ie_i a_i\ge0\), and applying Jensen to \(a_i\) gives

\[
S_I^{\rm full}\ge S_I+3us^2+3s(u^2-Q_I)+6sA+\frac{3A^2}{u}.
\]

The homogeneous stability theorem supplies

\[
S_I\ge\frac49u^3+\frac{5}{4u}\left(Q_I-\frac{u^2}{3}\right)^2.
\]

Completing its square after adding \(3s(u^2-Q_I)\) leaves

\[
S_I+3s(u^2-Q_I)
\ge u^3-\frac{u(5u-9s)^2}{45}
 +\frac{5}{4u}\left(Q_I-\frac{u^2}{3}-\frac{6su}{5}\right)^2.
\]

Thus \(S_I^{\rm full}\ge u^3+3u(s+A/u)^2-\Phi\), with exactly the primary note's \(\Phi\). It is independent of \(X,v,h\), so the outgoing threshold comparison survives subtraction of this constant. In particular, \(S\ge\min B-\Phi\) is valid when \(u>2s\). This bridge alone does not establish the target in that region.

## Exact projection and fiber

Put \(A_0=up\). For any proposed projected point \((y,t)\), the complete inverse fiber is

\[
(X,v,h)=(y-zr,r,t-r),
\]

where

\[
\max\left(0,t-p,\frac{y-A_0}{z}\right)
\le r\le
\min\left(u,t,\frac yz\right).
\]

This interval is nonempty exactly on the primary hexagon. To see sufficiency without an open-boundary assumption, let \(a_0=\max(0,t-p)\), \(b_0=\min(u,t)\). The conditions \(0\le t\le u+p\), \(za_0\le y\le A_0+zb_0\) imply each lower endpoint is at most each upper endpoint. Conversely, any fiber point gives those inequalities directly. This establishes every boundary and vertex, as well as the interior.

For completeness, each boundary fiber is a singleton:

| Projected boundary | Original coordinates \((X,v,h)\) |
| --- | --- |
| \(t=0\) | \((y,0,0)\) |
| \(y=A_0+zt\), \(0\le t\le u\) | \((A_0,t,0)\) |
| \(y=A_0+zu\), \(u\le t\le u+p\) | \((A_0,u,t-u)\) |
| \(t=u+p\) | \((y-zu,u,p)\) |
| \(y=z(t-p)\), \(p\le t\le u+p\) | \((0,t-p,p)\) |
| \(y=0\), \(0\le t\le p\) | \((0,0,t)\) |

The six listed vertices are distinct when \(u,p,z>0\), regardless of the relative sizes of \(u\) and \(p\). The null direction is exactly \((-z,1,-1)\). At \(u=0\), the projection degenerates to the segment \(\{(0,t):0\le t\le p\}\); the final primary note correctly keeps that case outside the pooled formulas.

This is exactness for the scalar cube. It does not assert simultaneous realization of every cube point by a finite tournament.

## Convexity and boundary condition

Direct differentiation gives the primary derivatives and the Hessian

\[
\nabla^2 B
=6\begin{pmatrix}
1/u+1/p&-z/p\\
-z/p&z^2/p+z
\end{pmatrix},
\qquad
\det\nabla^2B=\frac{36z(u+p+z)}{up}>0.
\]

Thus the quadratic is strictly convex and attains a unique minimum on the compact hexagon. Every open edge except the left one has a decreasing feasible direction:

* On the bottom, \(B_t=6z(-p-y/p)<0\); increase \(t\).
* On the top, \(k=0\), \(b\ge z>0\); decrease \(t\).
* On the right, \(a=s+p+z\) and \(0\le b\le z\); decrease \(y\).
* On the upper slope, \(b=0<a\); decrease \(y\).
* On the lower slope, \(b=u+z\), \(0<k<u\). If \(B_y<0\), increase \(y\). Otherwise \(a\ge u+z>k\), so \(zB_y+B_t=6z(a-k)>0\), and decreasing \(t\) along that slope decreases the energy.

The corner checks require no open-edge stationarity assumption. At the first two vertices, increasing \(t\) is feasible and has negative directional derivative. At the next two, decreasing \(y\) is feasible and has negative directional derivative. At \((zu,u+p)\), decrease \(t\); at \((0,p)\), also decrease \(t\), using \(B_t=6z^2>0\). All these directions remain in the hexagon for a sufficiently small positive step.

On the remaining left edge, \(B_t=6z[(1+z/p)t-p]\). Its unique tangential stationary coordinate is therefore \(t_*=p^2/(p+z)\in(0,p)\). The inward derivative condition \(B_y\ge0\) is exactly

\[
s\ge u+\frac{zp}{p+z}.
\]

There \(a=s\) and \(b=k=u+zp/(p+z)\), so the value is precisely the frozen lower-face energy. Its lemma applies for \(u\ge p/2\). There is no omitted edge or corner minimizer.

## Interior and theorem coverage

The invariant weighted sum is

\[
ua+pb+zk=u(s+p)+z(u+p).
\]

At a stationary point, the two derivative equations force \(a=b=k=\lambda\), giving the primary formula for \(\lambda\) and for the unrestricted stationary value \(B_{**}\).

For a hexagon interior, \(y>0\) and \(t>0\), so \(\lambda>s\) and \(\lambda<u+p\). If \(u\le s\), then \(\lambda>u\), and the exact identity

\[
\lambda-(s+p)=\frac{z(u-s)-p(s+p)}{u+p+z}<0
\]

gives the other required strict bound. Therefore

\[
0<X'=u(\lambda-s)<up,\qquad
0<h'=u+p-\lambda<p,
\]

with zero common-incoming incidence, is genuinely inside the old three-type rectangle. The same masses and the same three equal pooled scores give the same energy. In the old interior lemma, \(p-\beta=h'>0\), so its scaling denominator is valid. No division by another possibly zero cone coordinate is used.

The lower-edge lemma and this interior map cover \(p/2\le u\le s\). For \(0\le u\le p/2\), the incidence-independent incoming-profile bound applies because \(1/2<(1+\sqrt5)/4\). It permits both incoming incidences to \(c\), and includes \(u=0\). Together with the original matching and tournament boundary regimes, this proves the stated theorem for every actual designated-arc template with \(u\le s\).

For \(u>s\), the unrestricted stationary value remains a valid scalar lower bound, but the mapping to the previous rectangle need not be feasible. A separate sign certificate is required there. The primary note states this limitation correctly and separately retains the large-group loss.

## Dependency snapshot

The following proof-note hashes were checked by file metadata, with no mathematical replay:

| Dependency | SHA-256 |
| --- | --- |
| [Three-type theorem](triple-endpoint.md) | `80116cf229222a5933d1000ccf8c7f427377d25b17815388ea4c5590a591c9a6` |
| [Interior lemma](triple-endpoint-interior.md) | `6e2ad414dd354013352f9db79ba27c8c88218521aac2b3e4e12c1381eb340c1d` |
| [Lower-face lemma](triple-endpoint-lower.md) | `a3f9984cfc366d7c4b56857949fe475014177e1c60743a35c3ec6a2688c66460` |
| [Incoming profile](incoming-profile.md) | `80e0970c730dd9e6efd52ec3da843893c5ac8028d6ff9375f9867ad977f79bda` |
| [Tournament stability](tournament-moment-frontier.md) | `b883f4fa9835461cd3136001d29f5d8e5f1f7d2cef930a1cabdf62ba103de023` |

This review created only this new document. It changed no primary proof, earlier artifact, source, or result and made no commit.
