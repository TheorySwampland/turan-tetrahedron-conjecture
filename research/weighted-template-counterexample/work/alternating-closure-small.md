# Small incoming group at feasible atom flow

## Statement

This note proves the atom relaxation needed in the alternating \(001/110\) closure argument when

\[
0<u\leq p<s,\qquad 0\leq z\leq p/2.
\]

Here \(s,z\) are the weights of the distinguished vertices \(M,c\), and \(u,p\) are the masses of the incoming and outgoing tail groups. Put \(t=u+p\), \(N=s+z+u+p\), and

\[
C=s^3+z^3+u^3+p^3+3s(z+p)^2+3zu^2.
\]

For the real cross-flow variable \(0\leq A\leq up\), define the atom relaxation

\[
B(A)=C+\frac{3(us+A)^2}{u}
       +\frac{3\{p(z+u)-A\}^2}{p}.
\]

**Proposition.** Throughout this domain,

\[
B(A)\geq\frac49N^3+3zp^2.
\]

This is a bound on the atom relaxation. Applying it to a tournament with nontrivial tail groups additionally requires a valid comparison from its actual energy to \(B(A)\); that comparison is outside this note.

## Feasible minimum

Completion of the square gives

\[
\begin{aligned}
A_*&=\frac{up(z+u-s)}{t},\\
B_*&=C+\frac{3(us+pz+up)^2}{t},\\
B(A)&=B_*+\frac{3t}{up}(A-A_*)^2.
\end{aligned}
\]

The upper endpoint cannot be the constrained minimizer: \(z\leq p/2<s+p\) implies \(A_*<up\). If \(A_*<0\), then \(B(A)\geq B(0)\). At \(A=0\), both tail groups are single atoms with the cross-arc directed from the outgoing atom to the incoming atom. This is an actual tournament on four labels. Splitting its \(M\)-atom optimally produces an admissible template on at most five labels, whose numerator is \(N^3-B(0)+3zp^2\). The [five-label bound](five-label-bound.md), together with the [optimized split identity](two-mark-collapse-reduction.md), proves the required estimate at this endpoint.

It remains to treat \(A_*\geq0\), equivalently \(z+u\geq s\). Put

\[
r=s-p,\qquad v=p-u,\qquad q=z-r-v,\qquad e=p-2z.
\]

All four variables are nonnegative. Conversely, the substitution

\[
z=r+v+q,\qquad p=2(r+v+q)+e,\qquad s=p+r,\qquad u=p-v
\]

parametrizes precisely this feasible cone, including its nonnegative boundary, subject to the positive denominators \(u,p,t\).

## Positive polynomial certificate

Write

\[
H=9t\left(B_*-\frac49N^3-3zp^2\right).
\]

The preceding substitution gives the exact identity

\[
H=Q_0(r,v,q)+eQ_1(r,v,q)+9e^2(2r+q)^2,
\]

where

\[
\begin{aligned}
Q_0={}&196r^4+507r^3v+616r^3q\\
&+594r^2v^2+1251r^2vq+720r^2q^2\\
&+351rv^3+972rv^2q+972rvq^2+356rq^3\\
&+81v^4+270v^3q+351v^2q^2+213vq^3+56q^4,
\end{aligned}
\]

and

\[
\begin{aligned}
Q_1={}&170r^3+234r^2v+354r^2q\\
&+162rv^2+342rvq+240rq^2\\
&+54v^3+108v^2q+99vq^2+46q^3.
\end{aligned}
\]

Every coefficient is positive. Thus \(H\geq0\), proving the proposition in the remaining case. Since \(r=s-p>0\), this interior-minimum estimate is in fact strict: \(H\geq196r^4>0\).

## Verification and resource record

The [exact checker](alternating-closure-small-check.py) expands the direct definition

\[
H=9t(C-3zp^2)+27(us+pz+up)^2-4tN^3
\]

after the substitution and records all 28 nonzero coefficients in [the result](alternating-closure-small-result.json). It also checks equality with the independently supplied expansion in powers of \(z\). The checker uses the integer polynomial implementation in [the earlier identity checker](alternating-group-hard-check.py); both source hashes are recorded in the result.

There was one mathematical execution, with no search or grid. The authorized cap was 0.25 CPU seconds and 200 MB. Recorded process CPU at completion of the algebra was 0.020936 seconds, including 0.003568 seconds for the algebra and dependency loading; peak process RSS was 22,446,080 bytes on macOS. Reproduction uses:

```sh
uv run --no-project --cache-dir /private/tmp/weighted-template-small-u-uv-cache python research/weighted-template-counterexample/work/alternating-closure-small-check.py
```

The proof concerns a whole real cone. Its positive coefficient identity supplies the certificate; finite sampling is not used.
