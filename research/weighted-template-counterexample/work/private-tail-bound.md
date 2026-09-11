# Private-tail theorem

## Result

**Theorem.** Every finite weighted template whose only missing repeated-edge pairs are \(ab,ac\), whose remaining core arc is \(b\to c\), and whose positive tail types lie in \(\{001,101\}\), has density at most \(5/9\). The weights may be arbitrary nonnegative real numbers. If the three core weights are positive, the density is strictly smaller than \(5/9\).

Density is understood for positive total mass \(N\). Equivalently, the homogeneous numerator satisfies \(F\le5N^3/9\); at \(N=0\), both sides vanish.

The statement includes arbitrary support, empty tail types, and every orientation within or between the two tail types. It applies to every legal choice of distinct edges, by domination by optimal repaired saturation. This closes the whole \(001/101\) family, beyond the earlier [private core frontier](private-repair-frontier.md).

The proof keeps the actual complete tournament on \(a\) and the tail. Its moment, flow, and score energy belong to that same tournament. The decisive input is the independently established [optimal \(5/4\) tournament stability bound](tournament-moment-frontier.md), followed by two elementary polynomial comparisons. No independently specified moment tuple or attainment of a relaxed minimum is assumed.

The [independent review](private-tail-review.md) audits the complete proof and the [exact checker](private-tail-check.py); the [result](private-tail-result.json) retains identities, full template fixtures, hashes, and resources.

## Reduction to the private cover

Write the core weights as \(x,y,z\) on \(a,b,c\), and let \(u,v\) be the total weights of types \(001,101\), respectively. Type bits indicate arcs from the core toward the tail.

Delete zero-weight labels first. If a core weight vanishes, the positive support has at most one missing pair and the [matching theorem](matching-theorem.md) gives the bound. Thus assume \(x,y,z>0\). If \(v=0\), adding \(a\to b\) creates no blocker and increases the numerator by \(3x^2y>0\); matching again gives strictness.

Suppose \(v>0\). The [exact repair formula](missing-pair.md) allows four covers: delete \(abc\), or all type-\(101\) faces based on \(ab\), \(ac\), or \(bc\). If any of the first three is optimal, including a tie, the respective additions

\[
b\to a,\qquad a\to b,\qquad a\to c
\]

are safe. They increase the numerator by \(3xy^2,3x^2y,3x^2z\), respectively, and leave only one missing pair. Each case is therefore strict.

It remains to consider the unique private-\(bc\) cover, which deletes every \(bcV\) with \(V\) of type \(101\). Its strict optimality gives

\[
x>\max(y,z),\qquad x>v.
\]

If \(y>2z\), add \(b\to a\) and delete \(abc\). The only old outneighbor of \(b\) is \(c\), so this is legal and changes the numerator by

\[
3xy(y-2z)>0.
\]

This case is also strict by matching. Consequently the only remaining domain is

\[
x>\max(y,z),\qquad x>v>0,\qquad 0<y\le2z.
\]

No upper bound \(x<2v\), swap condition, or arc reversal is needed for the proof.

## The actual tournament on \(a\) and the tail

Let \(T\) be the induced complete tournament on \(a\) and all tail labels. Thus \(a\) points toward every type-\(101\) label and receives an arc from every type-\(001\) label. Put

\[
r=x+u+v,\qquad q=\sum_{\text{tail }i}w_i^2,
\qquad S_T=\sum_{i\in T}w_i^3+3\sum_{i\in T}w_i d_i^2.
\]

The saturated tournament numerator is \(r^3-S_T\). Directly adding the terms involving \(b,c\), with the private \(bc\) faces deleted, gives

\[
\boxed{\quad
F_{bc}=r^3-S_T+3K,
\quad}
\]

where

\[
K=y^2z+2xyz+(u+v)z^2+2(u+v)xz
+2uyz+2vxy+qy.
\]

Here \(F_{bc}\) is the homogeneous numerator; its density is \(F_{bc}/N^3\), where \(N=r+y+z\). The formula uses the actual second moment \(q\). All dependence on the internal tail orientations is retained in \(S_T\) and \(q\).

The tournament stability theorem gives

\[
S_T\ge\frac49r^3+
\frac{5}{4r}\left(x^2+q-\frac{r^2}{3}\right)^2.
\]

To keep subsequent polynomials short, divide every weight by \(v\), and write

\[
k=\frac{x}{v}>1,\qquad
j=\frac{u}{v}\ge0,\qquad
\eta=\frac{y}{v},\qquad
\zeta=\frac{z}{v},\qquad
t=j+1,\qquad r=k+t.
\]

Reuse \(q,S_T,F_{bc},N\) for their normalized values in the remainder of the proof. The remaining domain is

\[
0<\eta,\zeta<k,\qquad \eta\le2\zeta,\qquad k>1,\quad t\ge1.
\]

Define

\[
\begin{aligned}
A&=6r^2+27k(k-2),\\
B&=15(k-t)^2+6kt,\\
C&=54-24r,\\
D&=15k-12t,
\end{aligned}
\]

and the positive cubic

\[
H=5\eta^3-12\eta^2\zeta+15\eta\zeta^2+5\zeta^3
=\eta(5\eta^2-12\eta\zeta+15\zeta^2)+5\zeta^3>0.
\]

The quadratic in parentheses is positive away from zero. Completing the square in the actual \(q\), with

\[
q_*=\frac{r^2}{3}-k^2+\frac65r\eta,
\]

gives the exact decomposition

\[
\begin{aligned}
5N^3-9F_{bc}
={}&G+\frac{45}{4r}(q-q_*)^2\\
&+9\left[
S_T-\frac49r^3-
\frac{5}{4r}\left(k^2+q-\frac{r^2}{3}\right)^2
\right],
\end{aligned}
\]

where

\[
G=A\eta+B\zeta-\frac65r\eta^2
+C\eta\zeta+D\zeta^2+H.
\]

The last two terms of the decomposition are nonnegative. No realization of \(q_*\) is required: it is only the center of a completed square. It remains to prove \(G>0\).

## Nonpositive mixed coefficient

Suppose \(C\le0\). Using \(\eta,\zeta\le k\),

\[
-\frac65r\eta^2+C\eta\zeta
\ge\eta\left(-\frac65rk+Ck\right).
\]

Also, for either sign of \(D\),

\[
B\zeta+D\zeta^2
\ge\zeta\min(B,B+Dk).
\]

The needed coefficients are positive because

\[
\begin{aligned}
A-\frac65rk+Ck
&=6\left(t-\frac{11}{10}k\right)^2+\frac{27}{50}k^2>0,\\
B&=15(k-t)^2+6kt>0,\\
B+Dk&=15\left(t-\frac65k\right)^2+\frac{42}{5}k^2>0.
\end{aligned}
\]

Therefore \(G>0\) in this case.

## Positive mixed coefficient

Suppose \(C>0\). Then \(k+t<9/4\), so

\[
D=15k-12t>27(k-1)\ge0.
\]

The earlier condition \(\eta\le2\zeta\) now gives

\[
B\zeta\ge\frac B2\eta,\qquad
C\eta\zeta\ge\frac C2\eta^2,\qquad
D\zeta^2\ge\frac D4\eta^2.
\]

Consequently

\[
G\ge\eta(L+Q\eta)+H,
\]

where

\[
L=A+\frac B2=\frac{27}{2}(3k^2+t^2-4k),
\qquad
Q=-\frac65r+\frac C2+\frac D4.
\]

The expression \(L+Q\eta\) is affine in \(\eta\in[0,k]\), so its minimum is at an endpoint. Both endpoints are positive:

\[
L=\frac{27}{2}\left[(k-1)(3k-1)+(t^2-1)\right]>0,
\]

and

\[
L+Qk
=\frac{27}{20}(23k^2+10t^2-12kt-20k)>0.
\]

For the second inequality, put \(p=k-1\ge0\), \(h=t-1\ge0\). The polynomial in parentheses becomes

\[
1+14p+8h+17p^2+4h^2+6(p-h)^2>0.
\]

Hence \(G>0\) here as well.

The two signs of \(C\) exhaust the remaining private cover. Restoring the normalization shows \(F_{bc}<5N^3/9\). Together with the strict completion cases and the zero-core matching case, this proves the theorem.

## An actual diagnostic for the weaker marked bound

Before the final stability proof, a weaker comparison used only the marked cubic bound on \(T\), together with \(q\le u^2+v^2\). The actual five-label fixture

\[
(a,b,c;001;101)=(11,1,1;1;10),
\]

with the type-\(101\) label pointing toward the type-\(001\) label, shows why that comparison alone is insufficient. It has \(r=22\), \(q=101\), \(K=599\), and actual \(S_T=6025\). The marked lower bound is only \(4733\), giving the insufficient upper estimate

\[
\frac{241}{432}=\frac59+\frac1{432}.
\]

The actual optimally repaired numerator is \(6420\), with density \(535/1152<5/9\). The moment cap is attained by this actual tail, so no independently unrealizable moments are involved.

A conditional moment estimate already rejects this particular diagnostic:

\[
S_T\ge
x^3+\frac{q^2}{u+v}+3xv^2+
\frac{3}{u+v}
\left[xu+\frac{(u+v)^2-q}{2}\right]^2
=\frac{62465}{11},
\]

giving density upper bound \(4135/8448<5/9\). The full theorem above uses the established \(5/4\) stability inequality instead and covers every actual tail in the family.

## Verification and limit

The exact checker verifies the tournament-extension identity, the completed moment square, both sign cases' polynomial identities, the strict completion comparisons, and full four-label-multiset legality on deterministic actual templates. The arbitrary-support theorem follows from the proof; finite fixtures check its implementation.

The first complete run passed nine polynomial identities and 10,913 original templates from 1,099 deterministic weighted-tail fixtures. It checked 5,570 strict completion comparisons, 2,046 private moment proofs, and 3,297 zero-core cases. The private proofs split into 1,910 cases with \(C\le0\) and 136 with \(C>0\). Including the completed objects and selected diagnostic, the independent template receiver checked 16,484 objects and 3,356,275 four-label multisets. The actual tournament-extension identity and its moment-stability bound were checked 2,047 times.

The fixture set includes every tail orientation and every assignment of types \(001,101\) on zero through four tail labels with the stated integer weights, together with the source's fixed core profiles. This is a bounded implementation check, not an exhaustive search over weights or arbitrary support. The complete run used 2.615414 process CPU seconds and 22.359375 MiB peak RSS before JSON export.

The initial marked-only route first proved an equal-tail-mass slice and then a wider mass band. The later stability argument superseded those restrictions. A preliminary high-mass estimate assigned a mixed term to the wrong endpoint and was discarded after an independent expansion found its coefficient error; reallocating the term produced the first sign-case proof above. A separate tail-compression argument remains recorded in [the general type-compression theorem](type-compression.md), but is not needed here. No stochastic search, native solver, or new dependency was used.

The exact result retains the selected diagnostic and all recorded computational attempts. The selected-diagnostic helper used 0.000194 CPU seconds and 21,741,568 bytes peak RSS. One preliminary polynomial helper failed on an unsupported polynomial division after three successful assertions; replacing division by exact rational multiplication corrected it. The successful corrected helper used 0.001312 CPU seconds and 21,626,880 bytes peak RSS. No process CPU measurement was retained for the failed invocation. The measured successful preliminary and primary computations total 2.616920 CPU seconds, excluding that invocation; the independent final replay is recorded separately in the review. The bounded work remains within the 20-second, 200-MiB allocation. No theorem relies on the failed helper, the discarded coefficient calculation, or the earlier unverified stationary tuple already disclosed in the preceding batch.

This theorem excludes one whole two-type family. It does not prove the unrestricted adjacent-missing-pair class or resolve the full counterexample task.

Reproduce the primary exact check from the repository root:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache \
PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache \
uv run --no-project research/weighted-template-counterexample/work/private-tail-check.py
```
