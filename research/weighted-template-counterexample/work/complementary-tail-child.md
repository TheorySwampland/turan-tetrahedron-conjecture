# Core optimization and flow obstruction for 001/100

## Status

This analytic note derives the exact core dependence for the two-type family \(001/100\), an actual rational obstruction to a blanket core endpoint reduction, and a separate obstruction to a scalar relaxation of full weight stationarity. It does not exclude the whole family and does not construct a counterexample. The [current report](../output/conditioned-variance-report.md) and [entry](../ENTRY.md) retain the surrounding research scope.

All derivations in this note used zero mathematical program executions. An independent analytic subagent checked the core polynomial, Hessian, actual rational fixture, and positive-core scalar obstruction with its dominant-atom contradiction. The exact scalar values below are intended for a separate coordinated checker; no floating-point search was used.

## Exact core dependence

Let the missing repeated-edge pairs be \(ab,ac\), retain \(b\to c\), and assign core weights \(x,y,z\). The incoming type \(I=001\) has \(c\to I\to a,b\), and the other type \(P=100\) has \(a\to P\to b,c\). Put

\[
u=w(I),\quad v=w(P),\quad Q_I=\sum_{i\in I}w_i^2,\quad Q_P=\sum_{j\in P}w_j^2,
\quad A=\sum_{i\in I,\ j\in P:\ i\to j}w_iw_j.
\]

The tail is an arbitrary complete weighted tournament. Let \(F_T\) denote its saturated numerator. There is no type \(101\), so the saturated adjacent-pair template needs no tetrahedron repair. Direct counting gives

\[
\begin{aligned}
F={}&F_T+3y^2z+6xyz+3uz^2+3Q_I(x+y)+3vx^2+3Q_P(y+z)\\
&+6uz(x+y)+6vx(y+z)+6x(uv-A)+6zA.
\end{aligned}
\]

The last two terms are the distinct triples with one vertex in each tail type: those containing \(a\) survive exactly for \(P\to I\), and those containing \(c\) survive exactly for \(I\to P\). None containing \(b\) survive. A triple containing two labels from one tail type and one core label is transitive and does not survive.

At fixed \(h=x+y+z\), eliminate \(y=h-x-z\). Then

\[
\begin{aligned}
F={}&F_T+3h(Q_I+Q_P)\\
&+3\{[2v(h+u)-Q_P-2A]x-(v+z)x^2\\
&\qquad+[h^2+2uh+2A-Q_I]z-(u+2h)z^2+z^3\}.
\end{aligned}
\]

For fixed \(z\), the maximizing \(x\) is the projection onto \([0,h-z]\) of

\[
x_* =\frac{v(h+u)-A-Q_P/2}{v+z},
\]

when \(v+z>0\). A boundary optimizer removes a core label and reduces to the matching theorem. An interior optimizer need not move to that boundary.

The Hessian on the core triangle is

\[
\nabla^2_{x,z}F=-6
\begin{pmatrix}
v+z&x\\
x&u+2h-3z
\end{pmatrix}.
\]

For \(h>0\), this polynomial is concave throughout the triangle exactly when

\[
u\ge h,\qquad v(u+2h)\ge h^2.
\]

Indeed, at fixed \(z\), the smallest determinant occurs at \(x=h-z\) and equals

\[
v(u+2h)-h^2+(u+4h-3v)z-4z^2.
\]

This is concave in \(z\). Its endpoint values are \(v(u+2h)-h^2\) and \((v+h)(u-h)\). The stated conditions are therefore necessary and sufficient; strict inequalities give strict concavity.

## Actual obstruction to core endpoint reduction

Use integer weights

\[
(a,b,c;I_1,I_2;P)=(2,1,3;19,2;6),
\]

with both \(I\)-labels pointing toward \(P\), and orient \(I_1\to I_2\). Then

\[
h=6,\quad u=21,\quad v=6,\quad Q_I=365,\quad Q_P=36,\quad A=126.
\]

At the displayed positive core weights,

\[
F_x/3=36-2(9)(2)=0,
\qquad F_z/3=175-4-198+27=0.
\]

Moreover, \(u>h\) and \(v(u+2h)=198>36=h^2\). Consequently this is the unique global maximizer over all core weights with total mass six, and all three maximizing weights are positive.

Direct counting gives

\[
F_T=8736,\qquad F=16827,\qquad N=33,
\qquad \frac59N^3-F=3138>0.
\]

An independent analytic count obtains repeated-edge contribution \(13101\) and distinct-edge contribution \(3726\). This is an actual legal six-label template, already excluded by the finite-support theorem. Its role is only to disprove a general claim that optimizing the core at fixed tail must delete a core label. Reversing the internal \(I\)-arc changes only \(F_T\), so it preserves this core optimizer.

## Interior stationarity

At a positive stationary core, the two derivative equations are

\[
\begin{aligned}
Q_I&=2u(x+y)+2A+y^2+2xy-2z(x+y),\\
Q_P&=2v(y+z+u)-2A-2xz.
\end{aligned}
\]

The actual external mean scores of the two groups therefore satisfy

\[
u b_I=z(x+y)-xy-y^2/2+Q_I/2,
\qquad v b_P=xz+Q_P/2,
\]

where \(b_I=x+y+A/u\) and \(b_P=y+z+u-A/v\), for positive group masses. These identities can test a group-energy comparison at its actual mean. They do not justify replacing both groups by atoms with an arbitrary fractional crossflow.

Adding the stationary equations eliminates \(A\):

\[
Q:=Q_I+Q_P=2u(x+y)+2v(y+z+u)+y^2+2xy-4xz-2yz.
\]

The numerator also simplifies to

\[
F=F_T+3hQ+3(v+2z)x^2+3(u+2h)z^2-6z^3.
\]

Let \(t=u+v>0\). The established optimal tail stability theorem gives a sufficient scalar condition \(D\ge0\), with

\[
\begin{aligned}
D={}&\frac59h^3+\frac53h^2t+\frac53ht^2-3hQ\\
&-3(v+2z)x^2-3(u+2h)z^2+6z^3
+\frac{5}{4t}(Q-t^2/3)^2.
\end{aligned}
\]

Here \(Q\) is the displayed stationary expression, not an independently optimized parameter. This note does not prove \(D\ge0\) on the residual region. It remains a stronger possible route than the Euler-only relaxation below.

The family-preserving interchange of core weights \(x,z\) and tail types \(I,P\) changes \(F\) by \(3y^2(x-z)\). A global maximizer can therefore be chosen with \(x\le z\). The operation changing every \(P\to b\) arc to \(b\to P\) maps to the already excluded \(001/110\) family; its gain is

\[
3y\{yv-Q_P+2(uv-A)\}
=3y\{2z(x-v)-vy\}
\]

at a stationary core. A residual point must have \(y<v\) and \(x<v(1+y/(2z))\), as well as the standard strict completion inequalities.

## Euler-only scalar obstruction

At a full positive stationary point of the weights with total mass \(N=h+t\), Euler's identity and the common core derivative give

\[
F=NL,\qquad L=2h(u+v)+2uv+y^2+2xy-2xz.
\]

The necessary group moment bounds and flow interval do not alone imply \(L\le5N^2/9\), even with the preceding residual inequalities. Take the following exact scalar data:

\[
x=z=1,\quad y=\frac1{100},\quad u=\frac{24}{5},\quad v=\frac74,
\quad A=\frac{153}{20}.
\]

The stationary equations prescribe

\[
Q_I=\frac{229961}{10000},\qquad Q_P=\frac{607}{200},
\]

with strict moment slack

\[
u^2-Q_I=\frac{439}{10000}>0,
\qquad v^2-Q_P=\frac{11}{400}>0.
\]

Also \(0<A<uv\), \(x\le z\), \(y<v\), \(x<2v\), \(z<2u\), and \(y<2z\). The remaining flip bracket is strictly negative:

\[
yv-Q_P+2(uv-A)=-\frac{607}{400}<0.
\]

Nevertheless,

\[
N=\frac{214}{25},\qquad L=\frac{411511}{10000},
\qquad 5N^2-9L=-\frac{39919}{10000}<0.
\]

This is a point in the stated scalar relaxation, not a stationary weighted template. Its actual flow is impossible, as either of the following necessary conditions shows.

For every actual pair of weighted tail groups,

\[
\boxed{\quad Q_IQ_P\le A^2+(uv-A)^2.\quad}
\]

Indeed, partition the products \(w_iw_j\) by the direction of their cross arc. Their sum of squares is \(Q_IQ_P\), whereas the sum of the two squared directional sums includes every such square and additional nonnegative terms. The displayed scalar point violates this inequality by

\[
Q_IQ_P-A^2-(uv-A)^2=\frac{21416327}{2000000}>0.
\]

There is also a direct dominant-atom cut. In any realization, the largest \(I\)-weight would be at least \(Q_I/u>19/4\), and the largest \(P\)-weight at least \(Q_P/v>17/10\). Their product would exceed \(323/40\). Depending on their mutual arc, one must therefore have either

\[
A>\frac{323}{40}
\qquad\text{or}\qquad
A<uv-\frac{323}{40}=\frac{13}{40}.
\]

The prescribed \(A=306/40\) lies strictly between these alternatives. Thus the obstruction specifically identifies information missing from the scalar relaxation; it provides no legal counterexample and does not invalidate the stronger ordinary-tail stability route.
