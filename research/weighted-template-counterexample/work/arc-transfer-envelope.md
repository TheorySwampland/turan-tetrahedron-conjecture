# Energy bound by transferring an arc endpoint

## Result

Let a complete finite weighted tournament have total mass \(N>0\), designated arc \(M\to c\), endpoint weights \(s,z>0\), and \(p=d_M-z<s\). All other weights may be arbitrary nonnegative real numbers. Put

\[
h=s+z,\qquad k=h-p>z.
\]

Partition the other labels by their incidence to the two endpoints:

| Group | Incidence | Mass |
| --- | --- | --- |
| \(A\) | \(M,c\to i\) | \(a\) |
| \(B\) | \(M\to i\to c\) | \(b\) |
| \(C\) | \(c\to i\to M\) | \(q\) |
| \(D\) | \(i\to M,c\) | \(d\) |

Here \(q\) denotes a group mass, not a second moment. Let \(e_i\) be the outgoing score inside this entire tail, and define

\[
J_B=\sum_{i\in B}w_i e_i,\qquad
J_C=\sum_{i\in C}w_i e_i,
\qquad r=d_c=a+q,\qquad p=a+b.
\]

Set

\[
L=-h^2+2hp-2p^2+r^2+2(J_B-J_C)-2hq.
\]

The energy \(S=\sum_iw_i^3+3\sum_iw_id_i^2\) satisfies the explicit bound

\[
\boxed{
S-\frac49N^3-3zp^2
\ge \frac59k^3+3Lz+3(2k+b+q)z^2-3z^3.
}
\]

Thus nonnegativity of the polynomial on the right proves the [designated-arc target](two-mark-collapse-reduction.md). A convenient sufficient condition, valid at arbitrary support, is

\[
\boxed{
L\ge-\frac{11}{10}k^2
\quad\Longrightarrow\quad
S-\frac49N^3-3zp^2\ge\frac{k^3}{972}>0.
}
\]

The constant \(11/10\) is a sufficient rational choice; no optimality is asserted. These inequalities use the actual weighted tail and its directed score sums. They add a conditional region and do not exclude a further entire type pair.

## Exact endpoint transfer

Keep the tail, every arc, and the combined endpoint mass \(h\) fixed. For a parameter \(v\in[0,k]\), assign weights \(h-v,v\) to \(M,c\). Write

\[
H(v)=S(v)-\frac49N^3-3vp^2.
\]

The total \(N\), outgoing tail mass \(p\), and target score \(r\) are unchanged. The two endpoint scores are \(v+p,r\). The tail scores are, respectively,

\[
e_i,\quad e_i+v,\quad e_i+h-v,\quad e_i+h
\]

on \(A,B,C,D\). Direct expansion therefore gives

\[
H(v)=H(0)+3Lv+3(2k+b+q)v^2-3v^3.
\]

At \(v=0\), delete the zero-weight label \(c\). The remaining complete tournament has a marked vertex of weight \(h\), outgoing score \(p\), and excess \(h-p=k>0\). The [optimal marked theorem](marked-tournament.md) supplies

\[
H(0)=S(0)-\frac49N^3\ge\frac59k^3.
\]

Substitution at \(v=z\) proves the first bound. No endpoint score or tail flow is chosen independently of the original tournament, and no assertion of monotonicity along the transfer is needed.

## Rational sufficient condition

Let \(t=z/k\in(0,1)\) and \(\beta=(b+q)/k\ge0\). If \(L\ge-11k^2/10\), the preceding bound divided by \(k^3\) is at least

\[
g(t)+3\beta t^2,
\qquad
g(t)=\frac59-\frac{33}{10}t+6t^2-3t^3.
\]

The following exact identity has nonnegative terms throughout \([0,1]\):

\[
\begin{aligned}
90g(t)
={}&(1-t)\left[330\left(t-\frac7{18}\right)^2+\frac5{54}\right]\\
&+t\left[60\left(t-\frac7{18}\right)^2+\frac{16}{27}\right]
\ge\frac5{54}.
\end{aligned}
\]

Consequently \(g(t)\ge1/972\), proving the strict quantitative conclusion. The same algebra remains valid at the closed endpoints; the original substantive inverse split has \(0<z<k\). The case \(p=0\) is allowed, although it already follows from the ordinary tournament theorem. Zero tail labels can be removed without changing any quantity.

## Verification and scope

The [checker](arc-transfer-envelope-check.py) independently expands the endpoint contributions, checks the rational positivity identity, and compares the formula to direct energies on 1,088 deterministic actual tournaments through 4,992 rational endpoint transfers. It checks 1,137 applications of the uniform sufficient condition and reconstructs optimized inverse splits. The full repeated-label receiver validates 2,176 objects on 213,248 four-label multisets. Its [record](arc-transfer-envelope-result.json) preserves the exact counts, source hashes, and resource measurement. The finite fixtures calibrate the implementation; the proof gives the arbitrary-support scope. Two independent analysts checked the complete proof without computation.

The successful checker run used 0.407904 measured process CPU seconds and 26,083,328 bytes maximum RSS. A first launch reached the receiver after the symbolic checks and initial transfer identities, then failed because a repeated edge had not been put into sorted multiset form. Sorting those triples fixed the exporter; no mathematical formula changed. That failed launch had 0.050855375 seconds of reported tool wall time, but no retained process CPU measurement. A conservative one-CPU-second charge for it plus the measured successful run stays within the ten-CPU-second, 200 MB allocation. No numerical search, native solver, or dependency installation occurred.

From the repository root, reproduce into a fresh output record:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project python research/weighted-template-counterexample/work/arc-transfer-envelope-check.py --output <fresh-transfer-json>
```

The bound is obtained from the energy of a different, merged tournament. It need not equal a moment or score-variance bound on the original tournament. No claim that it improves their maximum on any retained search point is made without a separate exact comparison.
