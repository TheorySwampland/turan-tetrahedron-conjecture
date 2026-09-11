# Exact bound for three four-label classes

## Scope

For a template with labels \(0,1,2,3\), write \(F\) for its homogeneous density cubic: a repeated-label edge \(iij\) contributes \(3w_i^2w_j\), and a distinct-label edge contributes \(6w_iw_jw_k\). This note proves \(F\le 5/9\) on the nonnegative unit simplex for the following three explicit templates, independently of any claim that they exhaust a class of legal templates:

* \(A=\{001,013,022,023,033,112,123\}\).
* \(B=\{011,013,022,023,033,112,123\}\).
* \(C=\{002,011,012,023,033,113,122,123\}\).

The accompanying [exact checker](four-label-hard-check.py) uses only the Python standard library. It verifies the two finite coefficient certificates and all polynomial identities below with integer arithmetic. No floating-point optimization enters these proofs.

## Coefficient bound

Let \(N\ge3\), and let \(\alpha\in\mathbb Z_{\ge0}^4\) have total \(N\). Define

\[
L_E(\alpha)=6\sum_{ijk\in E\atop i,j,k\text{ distinct}}\alpha_i\alpha_j\alpha_k
+3\sum_{iij\in E}\alpha_i(\alpha_i-1)\alpha_j.
\]

The coefficient of \(w^\alpha\) in \(F(w)(\sum_iw_i)^{N-3}\), divided by the coefficient of \(w^\alpha\) in \((\sum_iw_i)^N\), is exactly

\[
\frac{L_E(\alpha)}{N(N-1)(N-2)}.
\]

This follows directly by expanding the power of the sum and taking the ratio of multinomial coefficients. Consequently, a bound on these finitely many integers yields a global bound for every nonnegative weight vector.

| Template | Degree \(N\) | Number of coefficient indices | Maximum \(L_E\) | One maximizing index | Density bound |
| --- | ---: | ---: | ---: | --- | --- |
| \(A\) | 13 | 560 | 948 | \((4,2,2,5)\) | \(79/143<5/9\) |
| \(B\) | 12 | 455 | 720 | \((2,4,3,3)\) | \(6/11<5/9\) |

Thus both templates satisfy a strict upper bound below the target density. The finite enumeration is over all compositions of the stated degree; it is a coefficient proof on the full real simplex, rather than a grid restriction on the weights.

## Ternary inequality

Set

\[
T(s,b,c)=3(s^2c+sb^2+bc^2+2sbc),\qquad
P(s,b,c)=5(s+b+c)^3-9T(s,b,c).
\]

For all nonnegative \(s,b,c\), \(P\ge0\). In addition, if \(s\ge c\), then

\[
P(s,b,c)\ge4(s-c)^3.
\]

To prove the strengthened inequality, put \(t=s-c\ge0\). If \(b\ge c\), put \(u=b-c\ge0\). Direct expansion gives

\[
\begin{aligned}
P(c+t,c+u,c)-4t^3
&=18c(t^2-tu+u^2)+t^3+u(15t^2-12tu+5u^2)\\
&=18c((t-u)^2+tu)+t^3+
\frac{u}{5}\bigl(3(5t-2u)^2+13u^2\bigr)\ge0.
\end{aligned}
\]

If \(b<c\), put \(v=c-b>0\). Then

\[
P(b+v+t,b,b+v)-4t^3
=18b(t^2+tv+v^2)+t^3+3t^2v+6tv^2+13v^3\ge0.
\]

The ordinary inequality \(P\ge0\) follows as well: cyclically permute \(s,b,c\), under which \(P\) is invariant, to make \(c\) a minimum coordinate. The first displayed identity then applies with \(t,u\ge0\).

## Bound for template C

Write \((a,b,c,d)=(w_0,w_1,w_2,w_3)\) and \(S=a+b+c+d\). Direct expansion gives

\[
F_C=3(a^2c+ab^2+ad^2+b^2d+bc^2+2abc+2acd+2bcd),
\]

and the merge identity

\[
F_C=T(a+d,b,c)+3d^2(a-c).
\]

If \(a\le c\), the added term is nonpositive, so the ternary inequality gives \(9F_C\le5S^3\).

If \(a>c\), put \(t=a-c>0\). The strengthened ternary inequality and an exact factorization give

\[
\begin{aligned}
5S^3-9F_C
&=P(a+d,b,c)-27d^2t\\
&\ge4(t+d)^3-27d^2t\\
&=(2t-d)^2(t+4d)\ge0.
\end{aligned}
\]

Hence \(F_C\le5/9\) on the full nonnegative unit simplex. The value \(5/9\) is attained at \((a,b,c,d)=(1/3,1/3,1/3,0)\). This is a restricted-template exclusion, not a proof of the full Turán conjecture.
