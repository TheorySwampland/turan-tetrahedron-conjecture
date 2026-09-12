# Lower flow face inequality

This note proves the strict scalar inequality needed for the lower flow face of the designated-arc three-type family \(\{001,110,111\}\). It assumes the face energy and its Karush–Kuhn–Tucker condition stated below; the reduction from a template to that face is a separate part of the parent investigation. The proof covers arbitrary nonnegative real masses under the displayed conditions and does not use a support bound or a numerical search. It is a restricted-family result, not a counterexample to the unrestricted Turán conjecture.

## Statement

Let \(p,z>0\), \(s\ge p\), \(u\ge p/2\), and write \(g=p+z\). Assume the lower flow face condition

\[
s\ge u+\frac{zp}{g}.
\]

Define

\[
C=s^3+z^3+u^3+p^3
 +3s(z+p)^2+3us^2
 +3g\left(u+\frac{zp}{g}\right)^2.
\]

Then

\[
C-\frac49(s+u+z+p)^3-3zp^2>0.
\]

The assertion includes \(s=p\). In particular, it applies when the original template reduction additionally requires \(s>p\) or \(u\le2s\).

## Normalization

The assertion is homogeneous of degree three. Divide every mass by \(p\) and the desired inequality by \(p^3\). In the rest of the proof reuse \(s,u,z\) for these normalized masses, so that

\[
p=1,\qquad g=1+z>1,\qquad h=\frac zg,
\qquad s\ge1,\quad u\ge\frac12,\quad s\ge u+h.
\]

Let \(G(s,u,g)\) denote the normalized difference. Direct expansion gives

\[
G(s,u,g)=T(s,u,g)+3z\left(2u-g-\frac1g\right),
\]

where

\[
T(s,u,g)=s^3+u^3+g^3+3sg^2+3us^2+3gu^2
 -\frac49(s+u+g)^3.
\]

The cyclic three-atom surplus \(T\) is nonnegative, with equality only when all three masses are equal. Here is a direct proof for completeness. Rotate the three variables cyclically until \(u\) is a minimum and set \(A=s-u\ge0\), \(B=g-u\ge0\). Then

\[
T=2u(A^2+B^2-AB)
 +\frac{5A^3-12A^2B+15AB^2+5B^3}{9}.
\]

The quadratic form in the first term is nonnegative. The derivative of the cubic numerator with respect to \(A\) is

\[
15A^2-24AB+15B^2
 =15\left(A-\frac45B\right)^2+\frac{27}{5}B^2\ge0.
\]

Thus the cubic numerator is at least \(5B^3\), and vanishes only at \(A=B=0\).

Consequently, the region

\[
u\ge\frac12\left(g+\frac1g\right)
\]

already has \(G>0\). If the added term is zero, then \(u=(g+1/g)/2<g\), so \(T>0\); otherwise the added term is strictly positive. It remains to treat

\[
\frac12\le u\le\frac12\left(g+\frac1g\right).
\]

## Branch below the seam

First suppose \(u\le1/g\). Set \(D=3G_s\). Differentiation gives

\[
D=5s^2+(10u-8g)s+5g^2-8ug-4u^2.
\]

For fixed \(s,g\), this is concave in \(u\), so it suffices to check the endpoints of \([1/2,1/g]\). At \(u=1/2\),

\[
D=5\left(g-\frac{4s+2}{5}\right)^2
 +\frac95(s^2+s-1)>0.
\]

At \(u=1/g\), consider two ranges of \(g\). If \(g\le3/2\), then

\[
D_s=10s+\frac{10}{g}-8g>0
\]

for \(s\ge1\), while

\[
D(1,1/g,g)=\frac{(g-1)^2(5g^2+2g-4)}{g^2}>0.
\]

If \(g\ge3/2\), use instead

\[
D(s,1/g,g)
 =5\left(s-\frac{4g-5/g}{5}\right)^2
 +\frac{9(g^4-5)}{5g^2}>0.
\]

It follows that \(G\) increases with \(s\ge1\) throughout this branch. The point \(s=1\) is feasible because \(u+h\le1/g+z/g=1\). We therefore need only bound \(G(1,u,g)\).

At the seam \(u_0=1/g\), direct expansion yields

\[
G_0:=G(1,1/g,g)
 =\frac{z^4(5g^2+8g+5)}{9g^3}.
\]

Moreover,

\[
G_u(1,1/g,g)
 =\frac{z^2(5+2g-4g^2)}{3g^2}
 \le\frac{z^2}{g^2},
\qquad
G_{uu}(1,u,g)=\frac{10u+10g-8}{3}\ge\frac73.
\]

The derivative bound uses \(5+2g-4g^2\le3\) for \(g\ge1\). Put \(w=1/g-u\ge0\). Taylor's lower bound and a square completion give

\[
\begin{aligned}
G(1,u,g)
&\ge G_0-\frac{z^2}{g^2}w+\frac76w^2\\
&=\frac76\left(w-\frac{3z^2}{7g^2}\right)^2
 +\frac{z^4\left[14g(5g^2+8g+5)-27\right]}{126g^4}
 >0.
\end{aligned}
\]

The bracketed polynomial is positive for \(g>1\); already its value at \(g=1\) is \(225\).

## Boundary above the seam

Now suppose

\[
\frac1g\le u\le\frac12\left(g+\frac1g\right).
\]

The face condition makes \(s_0=u+h\ge1\) the relevant lower boundary. Write

\[
w=u-\frac1g,\qquad v=g+\frac1g,
\qquad G_b=G(u+h,u,g).
\]

An exact expansion along this boundary is

\[
G_b=G_0+\frac{(v-2)(v+4)}3w
 +\frac{11+2/g-7g}{3}w^2+\frac{13}{9}w^3.
\]

The quadratic coefficient may be negative, so positivity of the individual coefficients is not assumed. Introduce the bounded coordinate

\[
t=\frac{2gw}{g^2-1}\in[0,1].
\]

Substitution and expansion in \(z=g-1\) give

\[
G_b=\frac{z^2}{72g^3}P(z,t),
\]

where

\[
\begin{aligned}
P(z,t)={}&144t^2
 +z(144t+72t^2+104t^3)\\
&+z^2(144+216t-204t^2+156t^3)\\
&+z^3(144+96t-186t^2+78t^3)\\
&+z^4(40+12t-42t^2+13t^3).
\end{aligned}
\]

Because \(0\le t\le1\), the last three coefficient polynomials satisfy

\[
\begin{aligned}
144+216t-204t^2+156t^3&\ge144+12t+156t^3>0,\\
144+96t-186t^2+78t^3&\ge144-90t+78t^3\ge54,\\
40+12t-42t^2+13t^3&\ge40-30t+13t^3\ge10.
\end{aligned}
\]

The remaining coefficient polynomials are nonnegative. In particular,

\[
G_b\ge\frac{5z^6}{36g^3}>0.
\]

## Extension above the boundary

It remains to allow \(s=s_0+r=u+h+r\), with \(r\ge0\). Define

\[
D_0=3G_s(s_0,u,g),\qquad
B_0=\frac{10u+5h-4g}{3}.
\]

The exact Taylor polynomial is

\[
G(s_0+r,u,g)=G_b+\frac{D_0}{3}r+B_0r^2+\frac59r^3.
\]

If \(B_0<0\), then \(u<2g/5\). The identity

\[
3G_s(s,u,g)
 =5\left(s+u-\frac45g\right)^2+\frac95g^2-9u^2
\]

is therefore strictly positive for every \(s\). This case reduces to \(G_b>0\). If both \(B_0\ge0\) and \(D_0\ge0\), all Taylor coefficients are nonnegative and the same conclusion follows.

Only the case \(D_0<0\) remains. In the coordinates above,

\[
\begin{aligned}
g^2D_0={}&6zt+z^2(3-9t+11t^2)\\
&+z^3(12-22t+11t^2)
 +z^4\left(5-8t+\frac{11}{4}t^2\right),
\end{aligned}
\]

and

\[
B_0=\frac{6+z(10t-3)+z^2(5t-4)}{3g}.
\]

The quadratic \(3-9t+11t^2\) is strictly positive because its discriminant is \(-51\), and \(12-22t+11t^2=11(t-1)^2+1>0\). The final coefficient has the factorization

\[
5-8t+\frac{11}{4}t^2
 =\frac{(11t-10)(t-2)}4.
\]

It is negative on \([0,1]\) only when \(t>10/11\), and decreases to \(-1/4\) at \(t=1\). Consequently, \(D_0<0\) implies

\[
t>\frac{10}{11},\qquad
\frac{D_0}{3}\ge-\frac{z^4}{12g^2},\qquad
B_0\ge\frac{z^2}{6g}.
\]

For the last inequality, \(10t-3>0\) and \(5t-4>6/11>1/2\). Discard the nonnegative cubic term and complete one final square:

\[
\begin{aligned}
G(s_0+r,u,g)
&\ge G_b-\frac{z^4}{12g^2}r+\frac{z^2}{6g}r^2\\
&\ge G_b-\frac{z^6}{96g^3}\\
&\ge\frac{37z^6}{288g^3}>0.
\end{aligned}
\]

These cases exhaust the permitted masses. Undoing the normalization proves the stated inequality.

## Verification and provenance

The lower-face agent derived the boundary polynomial and the final Taylor absorption. Its child agent independently developed the branch below the seam, then independently expanded and audited the boundary polynomial, derivative polynomial, sign split, and absorption constant. The lower-face agent separately checked the child's complementary branch. The parent agent also reported an independent analytic check of the derivative and Taylor arithmetic.

The note author and analytic reviewer performed no mathematical process execution, numerical scan, solver call, or support enumeration. Their tool operations were file reads and document writes. One attempted read used a shortened result filename that did not exist; reading the exact filename given by the checker resolved that metadata error without any mathematical execution.

The parent separately supplied [the exact identity checker](triple-endpoint-lower-check.py) and [its result](triple-endpoint-lower-check-result.json), both read in full for this note. One successful invocation verifies 12 rational polynomial identities covering the derivative, Taylor expansion, derivative square completion, endpoint derivative, seam value, boundary cubic, boundary polynomial, and boundary derivative calculations. The result records 0.026856 process CPU seconds and 22,069,248 bytes peak resident memory. It records the checker SHA-256 as `1073e2cedbf15fc38338b40f80376bfe147334cfd941de1f5356dff52193cbc6` and the read-only polynomial helper dependency SHA-256 as `19be901e7f383737a1be3559fa05c93d5c1e3e5bbc40a3e6e524f3bad8b5b797`. The six earlier CPU entries belong to other parent-owned three-type calculations, not to repeated invocations of this lower-face checker. The inequalities and complete case coverage are established by the proof above and its analytic review; the checker certifies the displayed algebraic identities.

The complete document receives a further source-level analytic read in [the independent review](triple-endpoint-lower-review.md).
