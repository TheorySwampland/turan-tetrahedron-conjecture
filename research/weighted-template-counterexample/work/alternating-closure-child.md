# Internal energy in the dominant incoming branch

## Result and scope

Consider the collapsed \(001/110\) tournament with

\[
M\to c,\qquad c\to I\to M\to P\to c,
\]

core weights \(s,z\), group masses \(u,p\), and arbitrary internal and cross-group orientations. Put \(A=W_{IP}\), so \(W_{PI}=up-A\), and define

\[
b_P=z+\frac{up-A}{p},\qquad N=s+z+u+p.
\]

**Dominant incoming theorem.** If

\[
s\ge p>0,\qquad
u\ge\max(2p,2s-p),\qquad
z\ge\frac{5p}{12},\qquad b_P\ge\frac p2,
\]

then

\[
S\ge\frac49N^3+3zp^2.
\]

This result allows arbitrary support. The condition on \(b_P\) is essential to the lower-bound argument used here; it follows automatically from \(z\ge p/2\), but must be imposed separately when \(5p/12\le z<p/2\). A separate exact lemma below proves the relaxed atom inequality for \(0\le u\le p\).

The proof uses the established [optimal tournament stability inequality](tournament-moment-frontier.md), exact score expansion, and two polynomial certificates. Its application to complete \(001/110\) closure also needs the complementary variance and flow arguments assembled by the parent route. No global conclusion about all designated arcs or the Turán conjecture follows from this note alone.

## The outgoing-group comparison

For any group of mass \(h>0\), second moment \(Q\), cubic moment \(R\), and external mean score \(b\), the internal mean score is \((h^2-Q)/(2h)\). The exact identity

\[
h^3-3hQ+2R=6\sum_{i<j<k}w_iw_jw_k\ge0
\]

gives

\[
\begin{aligned}
&R+3h\left(b+\frac{h^2-Q}{2h}\right)^2-h^3-3hb^2\\
&\quad=\frac12(h^3-3hQ+2R)
+3\left(b-\frac h2\right)(h^2-Q)
+\frac{3}{4h}(h^2-Q)^2.
\end{aligned}
\]

When \(b\ge h/2\), every term is nonnegative. Jensen on the actual full scores of \(P\), followed by this identity, therefore gives

\[
R_P+3\sum_{j\in P}w_jd_j^2\ge p^3+3pb_P^2.
\]

This comparison keeps the actual flow \(A\). It does not require independently chosen or unattainable moment data.

## Retaining incoming internal energy

For \(i\in I\), write its score as

\[
d_i=s+\alpha_i+\beta_i,
\]

where \(\alpha_i\) is its outgoing score within \(I\), and \(\beta_i\) is its outgoing score toward \(P\). Thus

\[
\sum_{i\in I}w_i\alpha_i=\frac{u^2-Q_I}{2},\qquad
\sum_{i\in I}w_i\beta_i=A.
\]

Let \(S_I=R_I+3\sum_{i\in I}w_i\alpha_i^2\) be the internal tournament energy. Expanding the full scores, discarding only the nonnegative correlation \(6\sum_iw_i\alpha_i\beta_i\), and applying Jensen to \(\beta_i^2\), gives

\[
R_I+3\sum_{i\in I}w_id_i^2
\ge S_I+3us^2+3s(u^2-Q_I)+6sA+\frac{3A^2}{u}.
\]

The optimal tournament stability inequality and an exact square completion imply

\[
\begin{aligned}
S_I-3sQ_I
&\ge\frac49u^3+\frac{5}{4u}\left(Q_I-\frac{u^2}{3}\right)^2-3sQ_I\\
&=\frac49u^3-su^2-\frac95s^2u
+\frac{5}{4u}\left(Q_I-\frac{u^2}{3}-\frac65su\right)^2\\
&\ge\frac49u^3-su^2-\frac95s^2u.
\end{aligned}
\]

No restriction on the minimizing formal value of \(Q_I\) is needed; discarding the square is valid for every actual moment.

Define

\[
\begin{aligned}
B_{\rm atom}(A)={}&s^3+z^3+u^3+p^3+3s(z+p)^2+3zu^2\\
&+3u\left(s+\frac Au\right)^2
+3p\left(z+u-\frac Ap\right)^2.
\end{aligned}
\]

Combining the core scores \(d_M=z+p,d_c=u\) with both group bounds yields

\[
\boxed{\quad
S\ge B_{\rm atom}(A)-\frac{5u}{9}\left(u-\frac95s\right)^2.
\quad}
\]

This internal-energy correction is different from replacing the incoming group only by its cubic moment and a common full score. The latter relaxation can lose essential internal variance.

## Eliminating the crossflow

The unrestricted real minimizer of \(B_{\rm atom}(A)\) is

\[
A_* =\frac{up(z+u-s)}{u+p}.
\]

The minimum is

\[
\begin{aligned}
B_*={}&s^3+z^3+u^3+p^3+3s(z+p)^2+3zu^2\\
&+\frac{3}{u+p}(us+pz+up)^2.
\end{aligned}
\]

The exact difference is \(3(u+p)(A-A_*)^2/(up)\). The formal minimizer need not satisfy \(0\le A_*\le up\), or the condition on \(b_P\). This causes no problem: the group bounds were first applied at the actual feasible \(A\), and subsequently minimizing over a larger set only lowers the resulting bound.

Set

\[
\mathcal R=45(u+p)\left(B_*-\frac49N^3-3zp^2\right)
-u(u+p)(5u-9s)^2.
\]

It follows that

\[
S-\frac49N^3-3zp^2\ge\frac{\mathcal R}{45(u+p)}.
\]

The remainder \(\mathcal R\) is a homogeneous quartic. The following two cones cover all masses in the dominant incoming theorem.

## First cone certificate

If \(r=s-p\le p/2\), write

\[
s=3r+2b,\qquad p=2r+2b,\qquad
u=4r+4b+t,\qquad z=\frac56(r+b)+q,
\]

with \(r,b,t,q\ge0\). These coordinates cover the complete first cone because \(b=p/2-r\), \(t=u-2p\), and \(q=z-5p/12\).

Define

\[
Q_1=1200b^2+350t^2-240bq-\frac{865}{2}tq+150q^2,
\]

\[
Q_2=900b^2+630bt+470t^2-345bq-\frac{1015}{2}tq+150q^2.
\]

Then

\[
\mathcal R=rqQ_1+bqQ_2+5tq(15t^2-12tq+5q^2)+R_1,
\]

where all 22 nonzero coefficients of \(R_1\) are positive. Their complete exact values are retained in the certificate record.

For \(X=(b,t,q)^T\), the matrices representing \(4Q_1\) and \(4Q_2\) are

\[
\begin{pmatrix}4800&0&-480\\0&1400&-865\\-480&-865&600\end{pmatrix},
\qquad
\begin{pmatrix}3600&1260&-690\\1260&1880&-1015\\-690&-1015&600\end{pmatrix}.
\]

Their leading principal minors are respectively

\[
(4800,6720000,117960000),\qquad
(3600,5180400,269244000).
\]

Both quadratics are positive definite. The last quadratic has discriminant \(144-300<0\). Thus every term in this certificate is nonnegative.

## Second cone certificate

If \(r=s-p\ge p/2\), write

\[
s=3a+v,\qquad p=2a,\qquad
u=4a+2v+t,\qquad z=\frac56a+q,
\]

with \(a,v,t,q\ge0\). Here \(a=p/2\), \(v=s-3p/2\), \(t=u-(2s-p)\), and \(q=z-5p/12\).

The exact decomposition is

\[
\mathcal R=aC_1+(2v+t)C_0+R_2,
\]

where every coefficient of \(R_2\) is positive and every monomial in it has degree at least two in \(a\). Its ten nonzero coefficients are retained in the certificate record. The cubics have the following explicitly nonnegative forms:

\[
\begin{aligned}
480C_1={}&(120q-250v-173t)^2(5q+7v)\\
&+616580v^3+570980v^2t+164417vt^2+15600t^3\\
&+q(35500v^2+244540vt+18355t^2),
\end{aligned}
\]

\[
\begin{aligned}
5C_0={}&(5q-6v-6t)^2(5q+3v)\\
&+557v^3+354v^2t+42vt^2+q(720vt+195t^2).
\end{aligned}
\]

Hence \(\mathcal R\ge0\) on the second cone as well. Together the two certificates prove the dominant incoming theorem.

## Atom lemma for small incoming mass

The formal atom minimum satisfies

\[
B_*\ge\frac49N^3+3zp^2
\qquad(0\le u\le p,\ s\ge p>0,\ z\ge0).
\]

Put \(v=p-u\ge0\), \(r=s-p\ge0\), and

\[
H=9(u+p)\left(B_*-\frac49N^3-3zp^2\right).
\]

An exact polynomial identity is

\[
H=9u^2(r+z-v)^2+uC+vE,
\]

where

\[
C=(10r+17v)\bigl((r-v)^2+3z^2\bigr)-24(r-v)^2z+10z^3,
\]

\[
E=r(5r^2-12rz+15z^2)+v(13v^2-21vz+30z^2)
+5z^3+6v^2r+3vr^2+6vrz.
\]

For \(h=|r-v|\), one has \(10r+17v\ge10h\). Therefore

\[
C\ge2h(5h^2-12hz+15z^2)+10z^3\ge0.
\]

Both quadratics in \(E\) are positive definite, with discriminants \(144-300<0\) and \(441-1560<0\), respectively. Thus \(E\ge0\), proving the lemma. The expression \(B_*\) is well defined at \(u=0\), since \(u+p>0\), and the displayed polynomial proof includes that boundary.

This is an atom-relaxation statement. To apply it to an arbitrary actual tail, its group comparisons must first be justified; a small value of \(u\) alone does not justify atomizing \(P\).

## Verification and record

The [final certificate checker](alternating-closure-child-certificate.py) verifies the two cone decompositions by exact integer polynomial subtraction, the positive principal minors, the small-\(u\) atom identity, and the incoming stability square completion. The [result](alternating-closure-child-certificate-result.json) includes all 22 and ten positive remainder coefficients, source and dependency hashes, and measured resources. Coefficient enumeration here establishes a polynomial identity on complete cones; it is not a weight grid.

The retained [first expansion](alternating-closure-child-expansion.py) and [record](alternating-closure-child-expansion-result.json) explored the weaker threshold \(z\ge p/2\). Its raw coefficient expansions had five and six negative coefficients, so monomial positivity alone did not prove the inequalities. Those failed direct coefficient tests are preserved. The [refinement helper](alternating-closure-child-refinement.py) and [record](alternating-closure-child-refinement-result.json) verified positive-square decompositions for that threshold and exposed the stronger \(5p/12\) and small-\(u\) expansions. The final checker certifies the stronger results above.

The three successful mathematical invocations used, respectively, 0.020508, 0.026441, and 0.026886 process CPU seconds before result export, totaling 0.073835 seconds. The maximum retained peak RSS was 22,626,304 bytes. Each timer includes that Python process's startup up to export; final JSON serialization and process teardown lie outside the recorded measurement. All runs fit the allocated cumulative 1.5 CPU seconds and 200 MB. No numerical search, grid, solver, failed invocation, or package installation was used.

An independent analytic subagent checked the group expansion, the discarded nonnegative correlation, the outgoing-group comparison, the stability square completion, the unconstrained crossflow minimization, and the quartic scaling. The audit passed, with the explicit caveat that \(b_P\ge p/2\) must remain an actual hypothesis. That review used no mathematical execution. The two polynomial certificates are retained for a further independent implementation audit by the parent route.

Reproduce the final exact certificate from the repository root:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache \
PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache \
uv run --no-project python research/weighted-template-counterexample/work/alternating-closure-child-certificate.py
```

This command writes only its own certificate-result JSON. No frozen theorem file or result was edited by this route, and no commit was made.
