# Interior and alternating face inequality

This note proves two scalar lemmas used in the three-type family \(\{001,110,111\}\): positivity at every feasible interior stationary point of the pooled atom expression, and positivity on the alternating face in its middle-range Karush–Kuhn–Tucker region. The parameters are arbitrary real masses. The reduction from actual tournament groups to the pooled expression, the two flow faces, and the large-\(u\) argument belong to the surrounding proof. No support enumeration or numerical optimization is used here.

## Pooled expression

Let \(p,z,u>0\), \(s\ge p\), and \(N=s+z+u+p\). The designated vertices have masses \(s,z\). The incoming group has mass \(u\), and the outgoing group has mass \(p\). Of the latter, mass \(v\) points toward the \(z\)-vertex. Write \(X\) for the weighted flow from the incoming group to the outgoing group. The rectangle is

\[
0\le X\le up,\qquad 0\le v\le p.
\]

The relevant atom expression is

\[
\begin{aligned}
B(X,v)={}&s^3+z^3+u^3+p^3+3s(z+p)^2+3z(u+p-v)^2\\
&+3u\left(s+\frac Xu\right)^2
 +3p\left(u+\frac{zv-X}{p}\right)^2.
\end{aligned}
\]

At an interior stationary point, the three displayed non-designated scores agree:

\[
\lambda=s+\frac Xu
       =u+\frac{zv-X}{p}
       =u+p-v.
\]

Consequently,

\[
\lambda=\frac{z(u+p)+u(s+p)}{z+u+p},\qquad
X=u(\lambda-s),\qquad v=u+p-\lambda,
\]

and feasibility requires

\[
\max(s,u)\le\lambda\le\min(s+p,u+p).
\]

The stationary value is

\[
B_{**}=s^3+z^3+u^3+p^3+3s(z+p)^2
       +3(z+u+p)\lambda^2.
\]

**Interior lemma.** Every feasible stationary value with \(s\ge p\) satisfies

\[
B_{**}\ge\frac49N^3+3zp^2.
\]

The feasibility condition is essential. The formula for \(B_{**}\), minimized without the rectangle, is not a universal lower bound above the target.

## Feasible coordinate

Put

\[
r=s-p,\qquad \alpha=\lambda-s,\qquad\beta=\lambda-u.
\]

Then \(r\ge0\), \(0\le\alpha,\beta\le p\), and

\[
s=p+r,\qquad u=s+\alpha-\beta,\qquad
\lambda=s+\alpha,\qquad
z=\frac{u\alpha+p\beta}{p-\beta}.
\]

For an interior point \(v=p-\beta>0\). Let \(h=p-\beta\), \(Z=u\alpha+p\beta\), and define

\[
\widehat s=sh,\quad \widehat u=uh,\quad
\widehat p=ph,\quad \widehat\lambda=\lambda h,\quad
\widehat N=\widehat s+\widehat u+\widehat p+Z.
\]

The polynomial to be proved nonnegative is

\[
\begin{aligned}
J(p,r,\alpha,\beta)
={}&9\left[\widehat s^3+\widehat u^3+\widehat p^3+Z^3
 +3\widehat s(Z+\widehat p)^2
 +3(Z+\widehat u+\widehat p)\widehat\lambda^2\right]\\
&-4\widehat N^3-27Z\widehat p^2\\
={}&9h^3\left(B_{**}-\frac49N^3-3zp^2\right).
\end{aligned}
\]

All polynomials below are homogeneous of degree six. The three substitutions below exhaust \(0\le\alpha,\beta\le p\). Their boundary overlaps cause no problem. Division by \(h=0\) is never used: \(h=0\) is the face \(v=0\), rather than a substantive interior point.

## Cone with alpha at least beta

Set

\[
p=a+b+c,\quad r=d,\quad \alpha=a+b,\quad\beta=a,
\qquad a,b,c,d\ge0.
\]

Define

\[
\begin{aligned}
f(a,c)&=3c^2(a-c)^2
 +30\left(a^2-\frac25c^2\right)^2
 +\frac{51}{5}c^4+33a^3c,\\
q_1(a,c)&=75c^2-36ac+27a^2,\\
q_2(a,c)&=99c^2-9ac+153a^2,\\
D_2&=f+bcq_1+123a^3b+b^2q_2
      +b^3(54c+81a)+27b^4.
\end{aligned}
\]

The exact decomposition is

\[
J(a+b+c,d,a+b,a)
=d^3(a-c)^2(5a+18b+13c)+d^2D_2+dT_5+T_6,
\]

where

\[
\begin{aligned}
T_5={}&36ac^4+75a^2c^3+75a^3c^2+96a^4c+60a^5\\
&+b(36c^4+222ac^3+318a^2c^2+354a^3c+276a^4)\\
&+b^2(165c^3+486ac^2+585a^2c+519a^3)\\
&+b^3(279c^2+522ac+522a^2)+b^4(216c+297a)+81b^5,\\
T_6={}&18a^2c^4+40a^3c^3+66a^4c^2+84a^5c+40a^6\\
&+b(36ac^4+138a^2c^3+210a^3c^2+312a^4c+204a^5)\\
&+b^2(18c^4+174ac^3+357a^2c^2+492a^3c+426a^4)\\
&+b^3(76c^3+312ac^2+480a^2c+482a^3)\\
&+b^4(117c^2+279ac+333a^2)+b^5(81c+135a)+27b^6.
\end{aligned}
\]

The two quadratic forms are positive definite, since

\[
4\cdot75\cdot27-36^2=6804>0,\qquad
4\cdot99\cdot153-9^2=60507>0.
\]

Every other displayed term is nonnegative. The \(20+25=45\) coefficients of \(dT_5+T_6\) are the positive remainder recorded by [the stationary checker](triple-endpoint-stationary.py) and [its result](triple-endpoint-stationary-result.json).

## Cone with alpha at most beta and alpha plus beta at least p

Set

\[
p=2a+b+c,\quad r=d,\quad
\alpha=a+c,\quad\beta=a+b+c,
\qquad a,b,c,d\ge0.
\]

This substitution is exhaustive in the displayed region: \(a=p-\beta\), \(b=\beta-\alpha\), and \(c=\alpha+\beta-p\). The polynomial has the following positive-coefficient expansion:

\[
J(2a+b+c,d,a+c,a+b+c)
=d^3(5c^3+18ac^2)+d^2E_4+dE_5+E_6,
\]

where

\[
\begin{aligned}
E_4={}&30c^4+30bc^3+15b^2c^2
 +a(153c^3+120bc^2+36b^2c)\\
&+a^2(258c^2+126bc)+a^3(171c+27b)+54a^4,\\
E_5={}&60c^5+120bc^4+120b^2c^3+60b^3c^2+15b^4c\\
&+a(396c^4+660bc^3+498b^2c^2+168b^3c+18b^4)\\
&+a^2(1059c^3+1392bc^2+711b^2c+126b^3)\\
&+a^3(1476c^2+1356bc+351b^2)+a^4(1095c+504b)+342a^5,\\
E_6={}&40c^6+120bc^5+180b^2c^4+160b^3c^3
 +90b^4c^2+30b^5c+5b^6\\
&+a(324c^5+840bc^4+1032b^2c^3+708b^3c^2+273b^4c+48b^5)\\
&+a^2(1086c^4+2334bc^3+2193b^2c^2+1026b^3c+201b^4)\\
&+a^3(1944c^3+3216bc^2+2028b^2c+478b^3)\\
&+a^4(1974c^2+2190bc+687b^2)+a^5(1080c+588b)+248a^6.
\end{aligned}
\]

There are \(2+11+20+28=61\) positive coefficients. This proves the second cone.

## Cone with alpha at most beta and alpha plus beta at most p

Set

\[
p=2a+b+c,\quad r=d,\quad
\alpha=a,\quad\beta=a+b,
\qquad a,b,c,d\ge0.
\]

Here \(a=\alpha\), \(b=\beta-\alpha\), and \(c=p-\alpha-\beta\). Put

\[
U=b^2+\frac54ab
\]

and

\[
\begin{aligned}
K&=5b^2-\left(\frac{37}{2}a+9c\right)b+30a^2+30ac+9c^2\\
 &=5\left(b-\frac{37}{20}a-\frac9{10}c\right)^2
   +\frac{1031}{80}a^2+\frac{267}{20}ac+\frac{99}{20}c^2.
\end{aligned}
\]

The exact positive-form identity is

\[
J(2a+b+c,d,a,a+b)
=(cd-U)^2\bigl[(18a+13c)d+K\bigr]
 +d^2R_2+dR_1+R_0,
\]

with

\[
\begin{aligned}
R_2={}&54a^4+45a^3c+39a^2c^2+36ac^3+9c^4+27a^3b,\\
R_1={}&b^3(81a^2+27ac)\\
&+b^2\left(\frac{2583}{8}a^3+\frac{5367}{16}a^2c
           +\frac{333}{2}ac^2+36c^3\right)\\
&+b\left(504a^4+735a^3c+423a^2c^2+\frac{189}{2}ac^3\right)\\
&+342a^5+615a^4c+516a^3c^2+219a^2c^3+36ac^4,\\
R_0={}&b^5(54a+27c)
 +b^4\left(\frac{3351}{16}a^2+\frac{243}{2}ac+9c^2\right)\\
&+b^3\left(\frac{13821}{32}a^3+\frac{5553}{16}a^2c+\frac{135}{2}ac^2\right)\\
&+b^2\left(\frac{5121}{8}a^4+\frac{5385}{8}a^3c
          +\frac{3471}{16}a^2c^2+18ac^3\right)\\
&+b(588a^5+750a^4c+336a^3c^2+54a^2c^3)\\
&+248a^6+408a^5c+294a^4c^2+112a^3c^3+18a^2c^4.
\end{aligned}
\]

The remainder has \(6+15+21=42\) positive coefficients. The multiplier of the square is nonnegative because the completed form of \(K\) is nonnegative. This closes the last cone and proves the interior lemma.

Both second-cone expansions and the completed square for \(K\) are verified exactly by [the refinement checker](triple-endpoint-refinement.py); [its result](triple-endpoint-refinement-result.json) gives the complete exponent/coefficient records.

## Alternating face

At \(v=p\), the pooled expression is the alternating atom expression

\[
\begin{aligned}
B_{\rm alt}(X)={}&s^3+z^3+u^3+p^3+3s(z+p)^2+3zu^2\\
&+3u\left(s+\frac Xu\right)^2
 +3p\left(z+u-\frac Xp\right)^2.
\end{aligned}
\]

Its unconstrained minimum in \(X\) occurs at

\[
X_*=\frac{up(z+u-s)}{u+p},
\]

and equals

\[
B_{\rm alt,*}
=s^3+z^3+u^3+p^3+3s(z+p)^2+3zu^2
 +\frac3{u+p}(us+pz+up)^2.
\]

At a rectangle minimizer on \(v=p\) with \(X\) in the interior of its interval, the derivative in the \(v\)-direction must be nonpositive:

\[
\left.\frac{\partial B}{\partial v}\right|_{v=p}
=6z\left(z-\frac Xp\right)\le0.
\]

Thus \(X_*\ge zp\), which implies \(zp\le u(u-s)\), and in particular \(u\ge s\). The other flow constraint \(X_*\le up\) implies \(z\le s+p\). The corners where \(X\) is an endpoint belong to the corresponding flow-face argument.

**Alternating-face lemma.** If

\[
0<p\le s\le u\le2s,\qquad 0\le z\le s+p,
\]

then

\[
B_{\rm alt,*}\ge\frac49N^3+3zp^2.
\]

To prove this, put \(r=s-p\), \(q=u-p\), \(L=r+q+z\), and use the ternary tournament gap

\[
\mathcal P(r,q,z)=5L^3-27(r^2z+rq^2+qz^2+2rqz)\ge0.
\]

Its nonnegativity is the ordinary three-vertex tournament bound; all three masses are nonnegative here. The [previous alternating identity](alternating-group-hard.md) gives

\[
9(u+p)\left(B_{\rm alt,*}-\frac49N^3-3zp^2\right)
=(u+p)\mathcal P+9p(p-q)L^2+54pqr(q+z).
\]

If \(u\le2p\), then \(0\le q\le p\), and every term on the right is nonnegative.

Otherwise put \(k=u-2p>0\). Then

\[
q=p+k,\qquad \frac k2\le r\le q,\qquad 0\le z\le r+2p.
\]

Define

\[
F(z)=6qr(q+z)-k(r+q+z)^2.
\]

The last two terms in the preceding gap identity equal \(9pF(z)\). The function \(F\) is concave in \(z\), so its minimum on \([0,r+2p]\) is attained at an endpoint. For the first endpoint,

\[
F(0)=6q^2r-k(r+q)^2,\qquad
\frac{\partial F(0)}{\partial r}
=6q^2-2k(r+q)\ge2q(3q-2k)>0.
\]

Hence

\[
F(0)\ge F(0)\big|_{r=k/2}
=k\left(2p^2+3pk+\frac34k^2\right)>0.
\]

For the second endpoint,

\[
F(r+2p)=(6p+2k)r(r+3p+k)-k(3p+k)^2.
\]

This increases with \(r\ge0\), so

\[
F(r+2p)\ge
F(r+2p)\big|_{r=k/2}
=\frac{k^2(3p+k)}2>0.
\]

Both endpoints are positive, proving the lemma. The proof uses the necessary KKT consequences \(u\ge s\) and \(z\le s+p\); it does not infer positivity on the whole rectangle merely from previously closed two-type boundaries.

## Verification and scope

The interior parameterization, cone coverage, hard-cone square absorption, and alternating-face argument were derived and checked analytically. This note's author performed no mathematical process execution, scan, solver call, or independent program replay. The first-cone square decomposition was supplied by the producer and independently inspected; the hard-cone absorption and edge extension were supplied analytically by this reviewer. The producer's separate exact polynomial checks verify the identities at every real input by coefficient equality.

The original [interior expansion](triple-endpoint-interior.py) and [result](triple-endpoint-interior-result.json) retain the two initial expansions, each with negative coefficients. They are diagnostic records rather than positivity certificates. The stationary record establishes the first cone and retains unsuccessful upper-face diagnostics. The refinement record completes the other two interior cones. The final counts used here are 45, 61, and 42 positive coefficients. The upper-flow calculation stored in the refinement record is separate from these counts.

The recorded process CPU before export is 0.026493 seconds for the original interior expansion, 0.028250 seconds for the stationary checker, and 0.026343 seconds for the refinement checker; their recorded peak RSS values are respectively 22,069,248, 22,200,320, and 21,970,944 bytes. These are entries in the producer's shared campaign ledger, not additional executions charged to this note. The retained source and result hashes are:

| File | SHA-256 |
| --- | --- |
| [Interior source](triple-endpoint-interior.py) | 95787f7e44d1ee7da2f6c8e0948d02138464f5953e5ea42bfe259c2f2adbc2bb |
| [Interior result](triple-endpoint-interior-result.json) | f62841dc89c6d23ca7f4a06b44ce399cb71f7fe9a47ac5939f83ddf3f764f18d |
| [Stationary source](triple-endpoint-stationary.py) | 20b3be409f0cddce3c68dadf17aa092aea1acf5e79920a400e5c6cc137a17859 |
| [Stationary result](triple-endpoint-stationary-result.json) | 53281bb7199612b0f03a9f36125188b296e8d10ceba6f5e9a3756e5e326cc33b |
| [Refinement source](triple-endpoint-refinement.py) | 91f8f9fb1ab3a2f1e10c49c625b9a72872600a166dd3fa96fe744aad8219f258 |
| [Refinement result](triple-endpoint-refinement-result.json) | 4eeca5e092536697a0f436d08a2ca44658f282fd7c24251a1bfafa3a49c35705 |

The lower-flow face is proved separately in [the lower-face note](triple-endpoint-lower.md). Neither these scalar lemmas alone nor their finite coefficient checks assert an unrestricted Turán theorem.
