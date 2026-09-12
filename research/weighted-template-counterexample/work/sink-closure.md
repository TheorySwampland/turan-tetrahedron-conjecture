# Closure of the common-outgoing adjacent-pair family

## Theorem

Every legal weighted template whose missing pairs are \(ab,ac\), whose remaining core arc is \(b\to c\), and whose positive tail types lie in \(\{001,111\}\) has density at most \(5/9\). The support is arbitrary, the weights may be nonnegative real numbers, and every orientation inside and between the two tail groups is allowed.

This closes one entire two-type family. Together with the preceding eighteen exclusions, the complete two-type count becomes nineteen of twenty-eight. The unrestricted strict-counterexample objective remains open. The proof uses the established coefficient-\(2\) theorem only through the earlier conditioned-endpoint region; it does not require a later improvement of that coefficient.

The essential new step is a comparison at the outgoing group's atom threshold. Below that threshold, the exact group-moment identity still supplies a lower bound whose minimum occurs at the threshold itself. This permits the central range to be treated by a genuine atom comparison without assuming that the actual outgoing group can be compressed.

## Reduction

Delete zero-weight labels. If a core weight vanishes, the positive support has at most one missing pair and the matching theorem applies. Otherwise write the core weights as \((x,y,z)\), put \(s=x+y\), and collapse \(a,b\) into \(M\). The complete tournament has incidence

\[
M\to c,\qquad c\to I\to M,\qquad M,c\to P.
\]

Write \(u,p\) for the masses of \(I,P\), and put

\[
N=s+z+u+p,\qquad d_i=\sum_{i\to j}w_j,
\qquad S=\sum_iw_i^3+3\sum_iw_id_i^2.
\]

The [exact inverse split](two-mark-collapse-reduction.md) gives

\[
F=N^3-S+3xz(2p-x),\qquad x+y=s.
\]

Saturation is legal because neither type is \(101\), and dominates every eligible distinct-edge subset. If \(p\ge s\), the maximizing split has \(y=0\) and matching applies. If \(p=0\) or \(z=0\), the ordinary tournament theorem applies. Thus it suffices to prove

\[
\boxed{H(s):=S-\frac49N^3-3zp^2\ge0}
\qquad(s>p>0,\ z>0).
\]

The optimizing split is \(x=p,y=s-p\). Throughout the substantive proof, \(u=0\) is included in the first branch before any division by \(u\).

Let

\[
A=\sum_{i\in I,\ j\in P\atop i\to j}w_iw_j,
\qquad 0\le A\le up.
\]

The endpoint scores are \(d_M=z+p,d_c=u+p\). For \(u>0\), the groups' external mean scores are

\[
b_I=s+A/u,\qquad b_P=u-A/p.
\]

## Small incoming group

Fix the actual tail, its weights and its arcs, and vary \(s\) from the matching boundary \(p\). Put \(\delta=s-p\) and

\[
J_I=\sum_{i\in I}w_i d_i^{\rm tail}
=\frac{u^2-Q_I}{2}+A\ge0.
\]

The [matching-boundary shift](two-mark-collapse-reduction.md) is

\[
H(p+\delta)=H(p)+\frac{c+18J_I}{3}\delta
+\frac b3\delta^2+\frac59\delta^3,
\]

where \(H(p)\ge0\) and

\[
b=p+5u-4z,\qquad
c=2p^2+2p(z+u)+5z^2-4u^2-8uz.
\]

Suppose \(0\le u\le p/2\). The two exact identities

\[
c=5\left(z+\frac{p-4u}{5}\right)^2
+\frac95(p^2+2pu-4u^2),
\]

\[
5c-b^2=9\bigl((p+z)^2-5u^2\bigr)
\]

show that the derivative is positive. Indeed \(c>0\) on this region. If \(b\ge0\), then

\[
3H'(p+\delta)\ge5\delta^2+2b\delta+c>0.
\]

If \(b<0\), then \(z>(p+5u)/4\), so

\[
16\bigl((p+z)^2-5u^2\bigr)
>25p^2+50pu-55u^2>0.
\]

The last polynomial is positive for \(0\le u\le p/2\); its negative last term is at least \(-55p^2/4\). Completing the \(\delta\)-square now gives the same strict derivative conclusion. Hence \(H(s)>H(p)\ge0\).

The same argument in fact covers \(u/p\le(1+\sqrt5)/4\). At its upper boundary, \(c=0\) is possible only at \(z=(4u-p)/5\), where \(b=9(p+u)/5>0\); the increment is still strict for \(\delta>0\). This sharper auxiliary range is not needed for the complete case division. It is the threshold of this particular bare \(J_I\ge0\) constant-term argument, not an obstruction beyond it.

## Comparison at the outgoing atom threshold

For a group of mass \(h>0\), second and third moments \(Q,R\), and external mean score \(b\), Jensen and exact expansion give

\[
\begin{aligned}
&R+3h\left(b+\frac{h^2-Q}{2h}\right)^2-h^3-3hb^2\\
&=\frac12(h^3-3hQ+2R)
+3(b-h/2)(h^2-Q)+\frac3{4h}(h^2-Q)^2.
\end{aligned}
\]

Here \(h^3-3hQ+2R=6\sum_{i<j<k}w_iw_jw_k\ge0\) and \(0\le Q\le h^2\). For \(b\ge h/2\), the group's full energy is at least \(h^3+3hb^2\). For \(b<h/2\), the same identity gives the valid, weaker bound

\[
R+3\sum_iw_id_i^2\ge h^3+3hb^2+3h^2(b-h/2).
\]

The inequality direction in the last term uses \(b-h/2<0\) and \(h^2-Q\le h^2\).

Assume now \(p/2\le u\le2s\). Since \(b_I\ge s\ge u/2\), the ordinary atom comparison always applies to \(I\). Define

\[
\begin{aligned}
B(A)={}&s^3+z^3+u^3+p^3+3s(z+p)^2+3z(u+p)^2\\
&+3u(s+A/u)^2+3p(u-A/p)^2.
\end{aligned}
\]

Put

\[
A_0=p(u-p/2)\in[0,up].
\]

If \(A\le A_0\), then \(b_P\ge p/2\) and \(S\ge B(A)\). If \(A>A_0\), the weaker comparison yields

\[
S\ge L(A):=B(A)+3p^2(u-A/p-p/2).
\]

These expressions match at the threshold: \(L(A_0)=B(A_0)\). Moreover,

\[
L''(A)=6(1/u+1/p)>0,
\qquad L'(A_0)=6s-\frac{3p^2}{u}\ge0,
\]

because \(s\ge p\) and \(u\ge p/2\). Therefore

\[
\boxed{S\ge B(A)\text{ if }A\le A_0,
\qquad S\ge B(A_0)\text{ if }A>A_0.}
\]

This is a lower-bound comparison at the actual threshold. It does not claim that the actual group can be replaced by a single atom while preserving every cross direction.

## The atom inequality

The unconstrained real minimum of \(B\) occurs at

\[
A_* =\frac{up(u-s)}{u+p},
\]

and equals

\[
B_*=s^3+z^3+u^3+p^3+3s(z+p)^2+3z(u+p)^2
+\frac{3u^2(s+p)^2}{u+p}.
\]

The exact square remainder is

\[
B(A)-B_* =\frac{3(u+p)}{up}(A-A_*)^2.
\]

If \(u\le s\), the feasible minimum on \(A\ge0\) is instead \(B(0)\). It is the actual energy of the four-label tournament with atom weights \(s,z,u,p\) and \(P\to I\). Its inverse split has at most five positive labels and is legal. The established finite weighted theorem therefore gives \(B(0)\ge4N^3/9+3zp^2\).

If \(u\ge s\ge p\), the following exact identity proves the stronger unrestricted minimum bound. Write

\[
p=a,\qquad s=a+b,\qquad u=a+b+c,\qquad z=d,
\]

with all four variables nonnegative, and let

\[
\mathcal P(v,w,r)=9(v^3+w^3+r^3+3vr^2+3rw^2+3wv^2)-4(v+w+r)^3.
\]

This is nine times the ordinary cyclic three-label tournament gap, so \(\mathcal P\ge0\). Define

\[
k=\frac9{10}a+\frac{21}{40}b+\frac{33}{20}c,
\]

\[
Q=\frac{459}{10}a^2+\frac{519}{160}b^2+\frac{1551}{40}c^2
+\frac{1071}{20}ab+\frac{693}{10}ac+\frac{1947}{40}bc,
\]

\[
C=c^3+15bc^2+48b^2c+14b^3+a(9c^2+36bc+36b^2).
\]

Then

\[
\begin{aligned}
G&:=9(u+p)(B_*-4N^3/9-3zp^2)\\
&=(b+c)\mathcal P(b,b+c,d)
+a\left[\frac{15}{2}b(d-2b)^2+10d(d-k)^2+dQ+C\right]\ge0.
\end{aligned}
\]

The [exact certificate](sink-closure-certificate.py) verifies this polynomial identity. The parameterization covers every \(u\ge s\ge p\), without a hidden upper bound on \(u\) or a realizability assumption about \(A_*\). Together with the feasible \(u\le s\) minimum and the threshold comparison, it proves the entire middle branch \(p/2\le u\le2s\).

## Large incoming group

Suppose \(u\ge2s\). For \(i\in I\), write \(d_i=s+e_i+a_i\), where \(e_i\) is its internal score and \(a_i\) its outgoing \(P\)-mass. Expansion, nonnegativity of \(\sum w_i e_i a_i\), and Jensen give

\[
S_{I,\rm full}\ge S_I+3us^2+3s(u^2-Q_I)+6sA+3A^2/u.
\]

The [optimal tournament stability theorem](tournament-moment-frontier.md) gives

\[
S_I\ge\frac49u^3+\frac5{4u}(Q_I-u^2/3)^2,
\]

and completing this moment square implies

\[
S_{I,\rm full}\ge u^3+3u(s+A/u)^2
-\frac{u(5u-9s)^2}{45}.
\]

For \(j\in P\), let \(e_j\) be its internal score and \(o_j\) its outgoing \(I\)-mass. Independently,

\[
S_{P,\rm full}=S_P+6\sum_jw_je_jo_j+3\sum_jw_jo_j^2
\ge\frac49p^3+\frac{3(up-A)^2}{p}.
\]

Thus, with no outgoing-group atom hypothesis,

\[
\boxed{S\ge B_* -\frac{u(5u-9s)^2}{45}-\frac59p^3.}
\]

These losses concern disjoint groups. Set

\[
\mathcal R=5G-u(u+p)(5u-9s)^2-25p^3(u+p).
\]

Then \(H(s)\ge\mathcal R/[45(u+p)]\). On \(u\ge2s,z\ge p\), use the full-cone parameterization

\[
p=a,\quad s=a+b,\quad u=2a+2b+c,\quad z=a+d.
\]

The exact positive-form decomposition is

\[
\begin{aligned}
\mathcal R={}&75ad\left(d-\frac35a-\frac{13}{10}b-\frac75c\right)^2\\
&+25cd\left(d-\frac{33}{10}b-\frac65c\right)^2\\
&+50b(d-6b/5)^2(d+3b/5)+R_0,
\end{aligned}
\]

where all 23 nonzero coefficients of \(R_0\) are positive. Their complete values are retained in the [refinement result](sink-closure-refinement-result.json); the [checker](sink-closure-refinement.py) verifies exact subtraction. Hence \(H(s)\ge0\) whenever \(u\ge2s,z\ge p\).

If instead \(z<p\), the established [conditioned-endpoint region](pair-conditioned.md) applies directly:

\[
u\ge2s>2(s-p),\qquad z<p<s<5s/3.
\]

It supplies the strict quantitative missing-pair bound, equivalently \(H(s)>0\). This finishes the large branch and therefore the entire \(001/111\) family. The proof does not require the exact-variance formula to prove the whole family: its use is confined to this simple mass region, while the other branches retain cubic or atom energy.

## Retained route and check

The initial mechanism compared the actual sink family to the now closed [alternating family](alternating-closure.md). Reversing all \(c\)-to-\(P\) arcs, while retaining every actual tail arc and weight, gives the exact identity

\[
S_{\rm sink}-S_{\rm alternating}=3z(Q_P+2A-zp).
\]

Consequently \(Q_P+2A\ge zp\) is a valid auxiliary exclusion. The final proof above no longer needs this comparison, but its derivation and checker identity remain recorded.

The [initial expansion](sink-closure-expansion.py) and [result](sink-closure-expansion-result.json) retain four cone tests. Three had respectively eight, nine and six negative raw coefficients; the large-\(z\) atom test had none. The first [refinement](sink-closure-refinement.py) completed the \(u\ge2s,z\ge p\) certificate and retained a broader \(u\ge s,z\ge p\) internal-energy expansion with seven negative coefficients. These signs alone do not refute an inequality.

The [boundary diagnostic](sink-closure-boundary.py) and [result](sink-closure-boundary-result.json) retain attempts at \(u\ge2s-p\) and \(u\ge2s-2p\), with five and six negative raw coefficients. The [final coefficient record](sink-closure-certificate-result.json) verifies the atom identity used in the theorem and also completes the first boundary cone: on \(s=a+b,p=a,u=a+2b+c,z=a+d\), subtract

\[
50ad(d-3b/10-9c/10)^2
+25cd(d-33b/10-6c/5)^2
+50b(d-6b/5)^2(d+3b/5).
\]

Its remaining 24 coefficients are positive. That extension is valid but unnecessary to the final case division. The same record retains two further large-\(z\) atom-loss diagnostics; one has no negative coefficients and the other has eight. No conclusion in the full theorem relies on an unresolved diagnostic.

The [final checker](sink-closure-check.py) and [result](sink-closure-check-result.json) verify six exact identities: arc reversal, shift completion, shift discriminant, threshold derivative, flow square completion, and the group-moment identity. Five deliberately constructed actual tournaments illustrate the small branch, both sides of the middle atom minimum including a mixed-cross threshold failure, and both large-group branches. Each is inverse-split into its complete legal adjacent-pair template, its numerator is recomputed directly, and all 1,290 four-label multisets are checked. These fixtures calibrate the formulas; the continuous proof is the analytic case division and exact polynomial certificates, not the finite sample.

All helpers import only sparse rational arithmetic, score construction and the direct multiset receiver from the frozen [earlier checker](quantitative-pair-check.py), whose SHA256 is `19be901e7f383737a1be3559fa05c93d5c1e3e5bbc40a3e6e524f3bad8b5b797`. They do not invoke that earlier main routine. Every result pins its own source and this dependency.

## Resource and review

Five successful mathematical invocations comprise the entire producer execution ledger:

| Invocation | Process CPU before export |
| --- | ---: |
| Initial cone expansion | 0.025336 s |
| First positive-form refinement | 0.022966 s |
| Boundary-cone diagnostic | 0.023986 s |
| Atom identity and extended certificate | 0.024948 s |
| Final identity and fixture check | 0.024248 s |
| Sum of recorded intervals | 0.121484 s |

The peak retained RSS was 22,298,624 bytes. Each timer includes its Python process's startup and mathematics through measurement, and excludes final serialization and teardown. The displayed sum is not an exact measurement of those excluded portions. All runs were far below the allocated five process CPU seconds and 200 MB. No failed program invocation, weight scan, stochastic search, optimizer, native solver, new package, prior-file edit, or commit occurred in this route.

An independent analyst derived the atom decomposition and checked the threshold comparison, all branch boundaries, the large-group energy loss, and every coefficient of its 23-term positive remainder without mathematical execution. The [final independent review](sink-closure-review.md) records the complete source, result and prose alignment. A [separate external review](sink-closure-external-review.md) checks the full assembly independently of the atom-decomposition author.

The following are the five producer invocation commands, run from the repository root. Each wrapper installed its process CPU limit before `runpy` imported or executed the mathematical source:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project python -c 'import resource,runpy; resource.setrlimit(resource.RLIMIT_CPU,(5,5)); runpy.run_path("research/weighted-template-counterexample/work/sink-closure-expansion.py",run_name="__main__")'

UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project python -c 'import resource,runpy; resource.setrlimit(resource.RLIMIT_CPU,(4,4)); runpy.run_path("research/weighted-template-counterexample/work/sink-closure-refinement.py",run_name="__main__")'

UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project python -c 'import resource,runpy; resource.setrlimit(resource.RLIMIT_CPU,(4,4)); runpy.run_path("research/weighted-template-counterexample/work/sink-closure-boundary.py",run_name="__main__")'

UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project python -c 'import resource,runpy; resource.setrlimit(resource.RLIMIT_CPU,(4,4)); runpy.run_path("research/weighted-template-counterexample/work/sink-closure-certificate.py",run_name="__main__")'

UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project python -c 'import resource,runpy; resource.setrlimit(resource.RLIMIT_CPU,(4,4)); runpy.run_path("research/weighted-template-counterexample/work/sink-closure-check.py",run_name="__main__")'
```

Each command overwrites only its corresponding result JSON. These per-process guards do not implement the cumulative allocation by themselves; the recorded aggregate includes every run and is below that allocation. No source was replayed to add this invocation record. This full restricted-family theorem is not a counterexample or a proof of the unrestricted conjecture.
