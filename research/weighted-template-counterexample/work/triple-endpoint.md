# Three-type endpoint theorem

Every legal template in the full incidence family \(\{001,110,111\}\) has weighted ordered density at most \(5/9\), for arbitrary support, arbitrary nonnegative real weights, and every orientation inside and between its tail groups. This closes a three-type family, rather than only its three two-type boundaries. The unrestricted counterexample task remains open.

The proof retains the outgoing group's actual split relative to the second marked endpoint, together with the feasible flow rectangle. A threshold comparison transfers arbitrary group energy to a two-variable atom expression. Its feasible stationary points, flow faces, and alternating face admit exact nonnegative forms. A separate internal-energy bound handles a large incoming group.

## Setting

Use the [designated-arc reduction](two-mark-collapse-reduction.md). In the collapsed tournament, let the designated arc be \(M\to c\), with weights \(s,z\). The tail is divided into

* \(I\), of type \(001\) and mass \(u\), with \(c\to I\to M\);
* \(V\), of type \(110\) and mass \(v\), with \(M\to V\to c\);
* \(W\), of type \(111\) and mass \(p-v\), with \(M,c\to W\).

Write \(P=V\cup W\), so \(M\to P\), and let

\[
N=s+z+u+p,\qquad X=W_{I\to P},\qquad
0\le X\le up,\quad 0\le v\le p.
\]

For tournament scores \(d_i\), define

\[
S=\sum_i w_i^3+3\sum_i w_i d_i^2.
\]

The optimizing inverse split has core weights \((p,s-p,z)\), and its ordered numerator is

\[
F=N^3-S+3zp^2.
\]

The absence of type \(101\) guarantees legality in this reduction. Thus it suffices to prove

\[
H(s):=S-\frac49N^3-3zp^2\ge0.
\tag{1}
\]

If the original split is not optimal, its numerator is no larger. A zero core weight or an optimum on \(p\ge s\) reduces to the [matching theorem](matching-theorem.md). The \(z=0\) or \(p=0\) case has no positive bonus and follows from the ordinary tournament bound. Hence assume \(s>p>0\), \(z>0\). All divisions by \(u\) below occur after the zero-\(u\) case has been handled. We retain \(s\ge p\) when proving the scalar lemmas.

## Small incoming group

The matching-boundary shift used in [the sink proof](sink-closure.md) depends only on the fact that all of \(I\) loses to \(c\); it allows either incidence between \(P\) and \(c\). Put

\[
J_I=\frac{u^2-Q_I}{2}+X\ge0,\qquad \delta=s-p,
\]

where \(Q_I\) is the second moment of \(I\). At fixed tail and \(z\),

\[
H(p+\delta)=H(p)+\frac{c_0+18J_I}{3}\delta
 +\frac{b_0}{3}\delta^2+\frac59\delta^3,
\]

with

\[
b_0=p+5u-4z,\qquad
c_0=2p^2+2p(z+u)+5z^2-4u^2-8uz.
\]

Here \(H(p)\ge0\) is the matching boundary. The identities

\[
c_0=5\left(z+\frac{p-4u}{5}\right)^2
 +\frac95(p^2+2pu-4u^2),
\qquad
5c_0-b_0^2=9\bigl[(p+z)^2-5u^2\bigr]
\]

give a strictly positive shift derivative for \(0\le u\le p/2\). If \(b_0\ge0\), this is immediate. Otherwise \(z>(p+5u)/4\), and

\[
16\bigl[(p+z)^2-5u^2\bigr]
>25p^2+50pu-55u^2>0;
\]

completing the derivative square proves the claim. This includes \(u=0\). From now on assume \(u\ge p/2>0\).

## Group comparison and threshold

For a group of mass \(h\), moments \(Q,R\), and mean external outgoing score \(b\), Jensen gives group energy at least

\[
R+3h\left(b+\frac{h^2-Q}{2h}\right)^2.
\]

Subtracting the atom value yields the exact identity

\[
\begin{aligned}
&R+3h\left(b+\frac{h^2-Q}{2h}\right)^2-h^3-3hb^2\\
&\quad=\frac12(h^3-3hQ+2R)
 +3\left(b-\frac h2\right)(h^2-Q)
 +\frac{3}{4h}(h^2-Q)^2.
\end{aligned}
\tag{2}
\]

Both \(h^3-3hQ+2R\) and \(h^2-Q\) are nonnegative. Consequently the atom value is a lower bound for \(b\ge h/2\). If \(b<h/2\), (2) still gives the lower bound

\[
h^3+3hb^2+3h^2\left(b-\frac h2\right).
\tag{3}
\]

The two group means and the marked scores are

\[
b_I=s+\frac Xu,\quad
b_P=u+\frac{zv-X}{p},\quad
d_M=z+p,\quad d_c=u+p-v.
\]

Define

\[
\begin{aligned}
B(X,v)={}&s^3+z^3+u^3+p^3+3s(z+p)^2+3z(u+p-v)^2\\
&+3u\left(s+\frac Xu\right)^2
 +3p\left(u+\frac{zv-X}{p}\right)^2.
\end{aligned}
\tag{4}
\]

For fixed \(v\), the threshold \(b_P=p/2\) is

\[
X_0=up+zv-\frac{p^2}{2}\ge0.
\]

If \(X_0\ge up\), the \(P\)-atom comparison applies throughout the feasible interval. Otherwise \(X_0\in[0,up]\). For \(X>X_0\), use

\[
L(X)=B(X,v)+3p^2\left(b_P-\frac p2\right).
\]

It satisfies

\[
L(X_0)=B(X_0,v),\quad
L''(X)=6\left(\frac1u+\frac1p\right)>0,\quad
L'(X_0)=6s+\frac{6zv-3p^2}{u}\ge0,
\tag{5}
\]

because \(s\ge p\), \(u\ge p/2\). Therefore this lower bound never falls below its value at the feasible threshold. This is a comparison of lower bounds; it does not compress either actual group or prescribe mutually realizable moments.

In the middle range \(p/2\le u\le2s\), one has \(b_I\ge s\ge u/2\), so

\[
S\ge\min_{0\le X\le up,\ 0\le v\le p} B(X,v).
\tag{6}
\]

The first exact [expansion checker](triple-endpoint-expansion.py) verifies the threshold derivative and both successive square completions underlying (4).

## Rectangle minimum

For \(u,p,z>0\), \(B\) is a strictly convex quadratic in \((X,v)\). In particular, the sum of the squares with linear parts \(X/u\), \((zv-X)/p\), and \(-v\) has positive definite quadratic part. Its derivatives are

\[
B_X=6(b_I-b_P),\qquad
B_v=6z(b_P-d_c).
\tag{7}
\]

A minimum exists on the closed rectangle. The following cases exhaust it.

### Corner and zero-incidence face

At each corner, both \(I,P\) are atoms and their cross direction and their incidences to \(c\) are uniform. Thus \(B\) is the actual energy of a four-label tournament. Its legal inverse split has at most five positive labels, and the [established finite weighted theorem](five-label-bound.md) proves (1).

On the entire face \(v=0\),

\[
B_v=-6z\left(p+\frac Xp\right)<0.
\]

Increasing \(v\) is feasible, so no point of this face can minimize \(B\).

### Lower flow face

At an open-face minimum with \(X=0\), stationarity in \(v\) gives

\[
v_* =\frac{p^2}{p+z},\qquad
s\ge u+\frac{zp}{p+z}.
\]

The value is

\[
C_{\rm low}=s^3+z^3+u^3+p^3+3s(z+p)^2+3us^2
 +3(p+z)\left(u+\frac{zp}{p+z}\right)^2.
\]

The [complete lower-face lemma](triple-endpoint-lower.md) proves

\[
C_{\rm low}>\frac49N^3+3zp^2
\]

for \(s\ge p\), \(u\ge p/2\), and precisely the displayed KKT condition. Its proof normalizes \(p=1\), uses the ordinary cyclic three-atom surplus, and covers both sides of the seam \(u=1/(1+z)\). The remaining feasible strip has a positive boundary polynomial and a controlled Taylor extension in \(s\). All twelve stated polynomial identities are verified by [the lower checker](triple-endpoint-lower-check.py) and [its result](triple-endpoint-lower-check-result.json). A [separate analytic review](triple-endpoint-lower-review.md) checks this entire scalar lemma.

### Upper flow face

At an open-face minimum with \(X=up\),

\[
v_* =\frac{p(u+p)}{p+z}.
\]

Its feasibility gives \(z>u\), and the inward KKT sign implies

\[
z(u-s)\ge p(s+p),
\]

so \(u>s\). The value is

\[
C_{\rm up}=s^3+z^3+u^3+p^3+3s(z+p)^2+3u(s+p)^2
 +\frac{3z^2(u+p)^2}{z+p}.
\]

An exact certificate proves the stronger scalar statement on the full cone \(s\ge p\), \(u\ge s\), \(z\ge u\). Set

\[
p=a,\quad s=a+b,\quad u=a+b+c,\quad z=u+d,
\qquad a,b,c,d\ge0.
\]

Then

\[
9(z+p)\left(C_{\rm up}-\frac49N^3-3zp^2\right)
=6(a^2-c^2)^2+R_{\rm up},
\tag{8}
\]

where all 31 nonzero coefficients of \(R_{\rm up}\) are positive. The [refinement source](triple-endpoint-refinement.py) verifies exact subtraction, and its [result](triple-endpoint-refinement-result.json) retains every exponent and coefficient.

### Alternating face

At an open-face minimum with \(v=p\),

\[
X_* =\frac{up(z+u-s)}{u+p},\qquad
X_*\ge zp.
\]

The latter inequality is the inward \(v\)-derivative condition. These conditions imply \(u\ge s\) and \(z\le s+p\). The stationary value is

\[
B_{\rm alt,*}=s^3+z^3+u^3+p^3+3s(z+p)^2+3zu^2
 +\frac{3(us+pz+up)^2}{u+p}.
\]

The [alternating-face lemma](triple-endpoint-interior.md) proves (1) for this value when \(s\le u\le2s\), \(z\le s+p\). It uses the existing ternary gap identity for \(u\le2p\); for \(u>2p\), the additional term is concave in \(z\), and both permitted endpoints have positive exact forms. The four identities in [the final checker](triple-endpoint-check.py) verify this extension. In the middle range, corners have already been handled as actual tournaments; the open-face lemma is never applied without its KKT consequences.

### Interior

At an interior stationary point,

\[
\lambda=b_I=b_P=d_c
=\frac{z(u+p)+u(s+p)}{z+u+p}.
\]

Put \(r=s-p\), \(\alpha=\lambda-s\), \(\beta=\lambda-u\). Feasibility gives \(r\ge0\), \(0\le\alpha,\beta\le p\), and

\[
u=s+\alpha-\beta,\quad
z=\frac{u\alpha+p\beta}{p-\beta},\quad p-\beta=v>0.
\]

The [interior lemma](triple-endpoint-interior.md) gives complete nonnegative forms for the polynomial obtained by multiplying the target gap by \(9(p-\beta)^3\). Its three nonnegative coordinate cones exhaust respectively \(\alpha\ge\beta\), \(\alpha\le\beta\) with \(\alpha+\beta\ge p\), and \(\alpha\le\beta\) with \(\alpha+\beta\le p\). The forms have 45 positive remainder coefficients, 61 positive raw coefficients, and 42 positive remainder coefficients, supplemented by displayed squares and positive quadratic forms. Their complete expansions and exact scaling are given in that note and in the [stationary](triple-endpoint-stationary-result.json) and [refinement](triple-endpoint-refinement-result.json) records. No division by a zero coordinate is used.

This exhausts every rectangle minimum in (6), proving the middle range.

## Large incoming group

Now suppose \(u>2s\). For \(i\in I\), write \(d_i=s+e_i+a_i\), where \(e_i\) is its score inside \(I\) and \(a_i\) its outgoing \(P\)-mass. Expansion and Jensen, discarding only the nonnegative term \(6\sum w_i e_i a_i\), give

\[
S_I^{\rm full}\ge S_I+3us^2+3s(u^2-Q_I)+6sX+\frac{3X^2}{u}.
\]

The [optimal tournament stability bound](tournament-moment-frontier.md), followed by completion in \(Q_I\), yields

\[
S_I+3s(u^2-Q_I)
\ge u^3-\Phi,\qquad
\Phi=\frac{u(5u-9s)^2}{45}.
\]

Thus

\[
S_I^{\rm full}\ge u^3+3u\left(s+\frac Xu\right)^2-\Phi.
\]

This is the same internal-energy bound used in [the alternating closure](alternating-closure.md). Since \(\Phi\) is independent of \(X,v\), the threshold argument (5) remains valid and gives

\[
S\ge\min_{\rm rectangle}B-\Phi.
\tag{9}
\]

If \(z\le5p/12\), the already proved [coefficient-two incoming-variance corollary](pair-variance-coefficient.md) directly gives the strict target, because

\[
z\le\frac{5p}{12}<\frac{4s}{9}
\le\frac{2su}{3(s+u)}.
\]

The required incoming group is exactly \(I\); no new hypothesis on its moments or cross directions is imposed. Hence assume \(z\ge5p/12\).

The only possible minimizers of \(B\) now lie on the entire face \(v=p\) or on the open face \(X=up\). Indeed \(v=0\) is excluded by its derivative; the lower-flow face would require \(s\ge u+zp/(p+z)\); and an interior point would require \(u\le\lambda\le s+p\), impossible when \(u>2s>s+p\). The two remaining corners with \(v=p\) are included in that whole face.

On \(v=p\), the unconstrained minimum \(B_{\rm alt,*}\) is a lower bound even if its minimizing flow is infeasible. The already reviewed [dominant-group scalar certificate](alternating-closure-child.md) proves

\[
B_{\rm alt,*}-\Phi\ge\frac49N^3+3zp^2
\]

when \(u\ge\max(2p,2s-p)\), \(z\ge5p/12\), \(s\ge p\). All these conditions hold. This also covers its two corners; the finite corner theorem alone would not suffice after subtraction of \(\Phi\).

On the open upper-flow face, use \(C_{\rm up}\). Set

\[
p=a,\quad s=a+b,\quad u=2a+2b+c,\quad z=u+d,
\qquad a,b,c,d\ge0.
\]

The exact polynomial

\[
45(z+p)\left(C_{\rm up}-\frac49N^3-3zp^2\right)
-u(z+p)(5u-9s)^2
\tag{10}
\]

has 35 positive nonzero coefficients. The [large-cone source](triple-endpoint-large.py) and [result](triple-endpoint-large-result.json) retain the complete expansion. Equation (10) proves \(C_{\rm up}-\Phi\) is above the target. Together with (9), this finishes the large range and the full theorem.

## Diagnostic and calibration

An unconstrained successive Jensen minimum is insufficient. At

\[
(s,z,u,p)=\left(\frac25,\frac1{20},\frac{23}{100},\frac8{25}\right),
\]

the unconstrained value lies below the target by \(4751/180000000\). But its flow is \(X=-10787/600000<0\). The feasible lower-face minimizer instead has \(v=256/925\) and positive gap \(2267807/333000000\). The exact [large result](triple-endpoint-large-result.json) retains this infeasible-summary obstruction; it is not an actual template or a failure of the theorem.

A direct transformation to either uniform \(c\)-incidence is also insufficient. The final checker retains an actual five-label collapsed tournament with weights \((s,z,u,v,p-v)=(3,1,3,1,1)\), both outgoing tail atoms pointing to \(I\), and the \(111\)-atom pointing to the \(110\)-atom. It has \(S=363\). Changing every \(P\)-incidence to type \(111\), or changing every one to type \(110\), gives \(S=369\) in each case. Thus neither boundary gives the required universal nonincreasing-energy transformation. The actual target gap is positive, so this is an obstruction to that proposed transformation only.

The initial expansion retained three raw negative-coefficient diagnostics with counts 15, 8, and 9. The initial interior record retained two such expansions with six negative coefficients each. The stationary record completed the first interior cone, while retaining an unsuccessful upper-flow parameterization and an unresolved five-negative-coefficient interior expansion. The latter is resolved by the final hard-cone square; the feasible upper-flow cone's single negative raw coefficient is absorbed by the square in (8). Negative coefficients alone never establish a counterexample, and no unresolved diagnostic is used as a certificate.

The [final checker result](triple-endpoint-check-result.json) contains six deliberately prescribed actual tournaments: a small incoming group, a distributed middle case, both large-group branches, the uniform-switch obstruction, and a case where the actual outgoing mean is below its atom threshold. Each is inverse-split, every eligible edge is reconstructed, the ordered numerator is independently summed, and all four-label multisets are checked directly. The six examples total 1,497 multiset checks. These calibrate the exact bridge and conversion; the continuous proof is the analytical case division and the polynomial identities.

## Verification and resource

The [interior and alternating-face note](triple-endpoint-interior.md) contains the complete positive forms and cone inverses. The [lower-face note](triple-endpoint-lower.md) and [its separate review](triple-endpoint-lower-review.md) give a complete analytical lower-face proof. The [external assembly review](triple-endpoint-external-review.md) independently checks the actual group bridge, complete rectangle case coverage, polynomial signs and scaling, large-group boundary handling, and the scope of every retained diagnostic. These analytical reviewers performed no mathematical process execution or scan.

Eight exact mathematical invocations were retained, with no failures, retries, numerical search, or solver call:

| Source and result | Process CPU before export | Peak RSS in bytes |
| --- | ---: | ---: |
| [Expansion](triple-endpoint-expansion.py), [result](triple-endpoint-expansion-result.json) | 0.023488 s | 21,921,792 |
| [Large cone](triple-endpoint-large.py), [result](triple-endpoint-large-result.json) | 0.023289 s | 21,823,488 |
| [Interior expansion](triple-endpoint-interior.py), [result](triple-endpoint-interior-result.json) | 0.026493 s | 22,069,248 |
| [Stationary form](triple-endpoint-stationary.py), [result](triple-endpoint-stationary-result.json) | 0.028250 s | 22,200,320 |
| [Upper-flow diagnostic](triple-endpoint-upper.py), [result](triple-endpoint-upper-result.json) | 0.022356 s | 21,889,024 |
| [Refinement](triple-endpoint-refinement.py), [result](triple-endpoint-refinement-result.json) | 0.026343 s | 21,970,944 |
| [Lower identity](triple-endpoint-lower-check.py), [result](triple-endpoint-lower-check-result.json) | 0.026856 s | 22,069,248 |
| [Final identity and fixture](triple-endpoint-check.py), [result](triple-endpoint-check-result.json) | 0.026535 s | 22,691,840 |

The aggregate recorded CPU is 0.203610 seconds and the largest RSS is 22,691,840 bytes. Each timer measures process CPU through the resource sample, including Python startup and imports, but excludes final JSON serialization and teardown; it is not a precise whole-process total. The first invocation installed a five-second process CPU limit in the shell wrapper before any source import; the remaining seven installed four-second limits in the same way. The measured aggregate remains far below the five-second mathematical allowance and the 200 MB memory cap. A mistaken metadata read of an abbreviated lower-result filename was corrected without any mathematical execution.

All eight sources import only the frozen sparse polynomial/direct-template helper [quantitative-pair-check.py](quantitative-pair-check.py), SHA-256 `19be901e7f383737a1be3559fa05c93d5c1e3e5bbc40a3e6e524f3bad8b5b797`, without invoking its main routine. Each result pins its own source and this dependency. The preliminary and completed coefficient records are preserved separately.

The exact invocation form from the repository root was the following, with `<source>` set in turn to the eight source links above and `<limit>` equal to 5 for the first and 4 thereafter:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project python -c 'import resource,runpy; resource.setrlimit(resource.RLIMIT_CPU,(<limit>,<limit>)); runpy.run_path("research/weighted-template-counterexample/work/<source>",run_name="__main__")'
```

These historical sources write their fixed result paths. A reproduction should preserve the retained originals before executing them. No source or result from an earlier research batch was modified, and no repository commit was made by this subtask.
