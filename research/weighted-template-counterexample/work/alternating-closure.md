# Closure of the alternating adjacent-pair family

## Theorem

Every legal weighted template with missing pairs \(ab,ac\), arc \(b\to c\), and positive tail types restricted to \(001,110\) has density at most \(5/9\). The support is arbitrary and the weights may be nonnegative real numbers. Every orientation inside and between the two tail groups is allowed.

Consequently the entire \(010/101\) family is also excluded, by its previously established strict reduction to \(001/110\). These are complete family exclusions, rather than additional weight regions. They do not exclude the remaining \(001/111\) family or solve the unrestricted counterexample problem.

The proof combines actual group-score bounds, a matching-boundary shift, and two exact polynomial certificates. It uses the already proved \(15/8\) single-pair variance coefficient; it does not depend on the concurrent improvement to coefficient \(2\).

## Reduction and notation

Delete zero-weight labels. If any core weight is zero, the positive support has at most one missing pair, so the matching theorem applies. Otherwise write the core weights as \((x,y,z)\), with \(s=x+y\), and collapse \(a,b\) into \(M\). The complete collapsed tournament has prescribed incidence

\[
M\to c,\qquad c\to I\to M,\qquad M\to P\to c.
\]

Here \(u,p\) are the masses of \(I,P\), and \(s,z\) are the masses of \(M,c\). All other arcs are arbitrary. Put

\[
N=s+z+u+p,\quad d_i=\sum_{i\to j}w_j,
\quad S=\sum_iw_i^3+3\sum_iw_id_i^2,
\quad A=\sum_{i\in I,\ j\in P\atop i\to j}w_iw_j.
\]

Thus \(0\le A\le up\), \(d_M=z+p\), and \(d_c=u\). The [exact inverse split](two-mark-collapse-reduction.md) gives the saturated original numerator

\[
F=N^3-S+3xz(2p-x),\qquad x+y=s.
\]

There is no type \(101\), so this saturation is legal and dominates every admissible distinct-edge subset. If \(p\ge s\), the maximizing split has \(y=0\) and is covered by matching. If \(p=0\) or \(z=0\), the ordinary tournament bound suffices. Hence assume

\[
s>p>0,\qquad z>0,
\]

and optimize to \(x=p,y=s-p\). The exact target is

\[
H(s):=S-\frac49N^3-3zp^2\ge0.
\]

If \(u=0\), then \(M\) is a source and the [source theorem](two-mark-collapse-reduction.md) applies. Thus the group-denominator formulas below are used only for \(u>0\). The small-incoming shift is also stated on its valid zero-\(u\) boundary.

## Atom comparison and internal stability

For a group of mass \(h\), second and third moments \(Q,R\), and external mean-score contribution \(b\), Jensen and the identity

\[
\begin{aligned}
&R+3h\left(b+\frac{h^2-Q}{2h}\right)^2-h^3-3hb^2\\
&=\frac12(h^3-3hQ+2R)
+3(b-h/2)(h^2-Q)+\frac3{4h}(h^2-Q)^2
\end{aligned}
\]

show that the group's full energy is at least \(h^3+3hb^2\) whenever \(b\ge h/2\). Here \(h^3-3hQ+2R\ge0\) and \(Q\le h^2\). This is the [existing group atom comparison](alternating-group-hard.md); the comparison changes a lower bound, not the actual orientation.

For the present two groups,

\[
b_I=s+A/u,\qquad b_P=z+u-A/p.
\]

When both comparisons apply, define

\[
\begin{aligned}
B(A)={}&s^3+z^3+u^3+p^3+3s(z+p)^2+3zu^2\\
&+3u(s+A/u)^2+3p(z+u-A/p)^2,
\end{aligned}
\]

so that \(S\ge B(A)\). The unconstrained minimum over \(A\) is

\[
B_*=s^3+z^3+u^3+p^3+3s(z+p)^2+3zu^2
+\frac3{u+p}(us+pz+up)^2,
\]

with

\[
A_* =\frac{up(z+u-s)}{u+p},\qquad
B(A)-B_* =\frac{3(u+p)}{up}(A-A_*)^2.
\]

Two atom bounds will be used:

* For \(p\le u\le2p\), \(s\ge p\), and \(z\ge0\), the [earlier ternary-gap identity](alternating-group-hard.md) gives \(B_*\ge4N^3/9+3zp^2\).
* For \(0<u\le p\le s\) and \(0\le z\le p/2\), the [small-group certificate](alternating-closure-small.md) gives \(B(A)\ge4N^3/9+3zp^2\) for every actual range value \(0\le A\le up\). If \(A_*<0\), the minimum on this interval is at \(A=0\), an actual four-label tournament already covered by the finite theorem after inverse splitting. If \(A_*\ge0\), put \(r=s-p\), \(v=p-u\), \(q=z-r-v\), and \(e=p-2z\). All four are nonnegative. The exact numerator \(9(u+p)(B_*-4N^3/9-3zp^2)\) then has a certificate with 28 positive coefficients. Thus the unconstrained minimum is valid in that branch without assuming its flow is realizable.

For a large \(I\)-group, use internal energy instead of atomizing it. Let \(e_i\) be the score inside \(I\), and \(a_i\) its outgoing mass in \(P\), so \(\sum_{i\in I}w_i a_i=A\). Then

\[
\sum_{i\in I}w_i^3+3\sum_{i\in I}w_i(s+e_i+a_i)^2
\ge S_I+3s(u^2-Q_I)+3us^2+6sA+3A^2/u.
\]

The discarded term \(6\sum w_i e_i a_i\) is nonnegative. The [optimal internal stability theorem](tournament-moment-frontier.md) gives

\[
S_I\ge\frac49u^3+\frac5{4u}(Q_I-u^2/3)^2.
\]

Completing the moment square yields

\[
S_I+3s(u^2-Q_I)\ge\frac49u^3+2su^2-\frac95s^2u.
\]

Therefore, whenever \(b_P\ge p/2\), the \(P\)-group atom comparison and this \(I\)-bound give

\[
\boxed{\quad S\ge B(A)-\frac{u(5u-9s)^2}{45}.\quad}
\]

The penalty uses the full square. Restricting the moment minimizer could strengthen it, but that is not needed here.

The [dominant-group certificate](alternating-closure-child.md) proves

\[
B_*-\frac{u(5u-9s)^2}{45}
\ge\frac49N^3+3zp^2
\]

throughout

\[
s\ge p>0,\qquad u\ge\max(2p,2s-p),\qquad z\ge5p/12.
\]

It splits this cone at \(s=3p/2\) and certifies the resulting quartic on each nonnegative parameter cone by positive quadratic forms, squares, and nonnegative coefficients. The source and exact coefficient records are linked from that note. Combined with the boxed energy bound, this proves the actual target on this cone whenever \(b_P\ge p/2\).

## Shift from the matching boundary

Fix \(z,u,p\), all tail weights, and every tail arc. Let

\[
J_I=\sum_{i\in I}w_i e_i^{\rm tail}
=\frac{u^2-Q_I}{2}+A\ge A.
\]

Here \(e_i^{\rm tail}\) counts the entire tail \(I\cup P\); \(I\) has no outgoing arc to \(c\). The [exact matching-boundary shift](two-mark-collapse-reduction.md), with \(\delta=s-p\), is

\[
H(p+\delta)=H(p)+C\delta+\frac b3\delta^2+\frac59\delta^3,
\]

where \(H(p)\ge0\), and

\[
b=p+5u-4z,
\qquad
3C=2p^2+2pz+2pu+5z^2-4u^2-8uz+18J_I.
\]

The nonnegative endpoint follows from matching, since the optimizing split has \(y=0\) there. Two uniform shift criteria cover the cases where the \(P\)-group cannot be atomized.

### Small incoming mass

Assume \(0\le u\le p/2\) and \(0\le z\le p/2\). Write

\[
c=2p^2+2pz+2pu+5z^2-4u^2-8uz.
\]

Then

\[
3H'(p+\delta)\ge5\delta^2+2b\delta+c.
\]

The polynomial \(c\) is concave in \(u\). At its two interval endpoints it is respectively

\[
2p^2+2pz+5z^2,
\qquad 2p^2-2pz+5z^2,
\]

both strictly positive. If \(b\ge0\), the derivative bound is positive for \(\delta\ge0\). If \(b<0\), then \(u<(4z-p)/5\le p/5\), and

\[
5c-b^2=9\bigl((p+z)^2-5u^2\bigr)>0.
\]

Completing the \(\delta\)-square again makes the derivative positive. Thus \(H(s)>H(p)\ge0\) whenever \(s>p\) in this small-incoming region, without any restriction on crossflow.

### Large crossflow

Assume \(p/2\le u\le4p\), \(0\le z\le p/2\), and

\[
A>p(u+z-p/2).
\]

Using \(J_I\ge A\), one obtains

\[
3C>f(u):=-7p^2+20pz+20pu+5z^2-4u^2-8uz.
\]

The function \(f\) is concave in \(u\). Its two interval endpoints are

\[
f(p/2)=2p^2+16pz+5z^2>0,
\qquad
f(4p)=9p^2-12pz+5z^2>0.
\]

For the second, \(z\le p/2\) already gives \(9p^2-12pz\ge3p^2\). Also \(b\ge3p/2>0\). Every increment term in the matching-boundary shift is positive for \(\delta>0\), so again \(H(s)>0\).

## Complete case division

### Endpoint weight at least half the outgoing mass

Suppose \(z\ge p/2\). The [previous strip and sequential compression](alternating-extension.md) prove the target whenever

\[
u\le\max(2p,2s-p).
\]

Otherwise \(u>\max(2p,2s-p)\). Here \(b_P=z+u-A/p\ge z\ge p/2\), since \(A\le up\). Also \(z\ge p/2>5p/12\), so the dominant-group certificate proves the target. This covers every \(u\ge0\) in the large-\(z\) half-plane.

### Endpoint weight below half the outgoing mass

Suppose \(0<z<p/2\). The [single-pair variance theorem](pair-variance-extension.md), applied after deleting \(M\to c\), already proves the target if

\[
z\le\frac{5su}{8(s+u)}.
\]

Assume the opposite strict inequality. Multiplying positive denominators gives

\[
u<\frac{4sp}{5s-4p}<4p,
\]

because \(s>p\). If \(u\le p/2\), the small-incoming shift proves the target. Hence assume \(p/2<u<4p\).

If \(A>p(u+z-p/2)\), the large-crossflow shift proves it. In the remaining case,

\[
A\le p(u+z-p/2),
\qquad b_P=z+u-A/p\ge p/2.
\]

If \(u\le2p\), then \(b_I=s+A/u\ge s>p\ge u/2\) as well. Both groups can be atomized. Use the earlier atom strip when \(u\ge p\), and the small-group coefficient certificate when \(u<p\). This proves the target throughout this branch.

Finally suppose \(u>2p\). The strict reverse variance inequality gives

\[
z>\frac{5su}{8(s+u)}>\frac{5p}{12},
\]

because \(su/(s+u)\) increases in each positive argument and \((s,u)>(p,2p)\) coordinatewise. Combining \(u>2p\) with the preceding upper bound on \(u\) also yields

\[
s<4p/3,
\qquad 2s-p<5p/3<2p<u.
\]

Thus \(u>\max(2p,2s-p)\), \(z>5p/12\), and \(b_P\ge p/2\). These are exactly the hypotheses of the dominant-group certificate. The final branch is excluded, completing the \(001/110\) theorem.

The cases overlap on harmless equality boundaries. Every denominator used above is positive in the substantive regime; empty groups were handled before any division by their mass. No case assumes a maximizing weight vector exists on unrestricted support.

## Consequence for 010/101

The [private-repair frontier](private-repair-frontier.md) already excludes every shared-cover branch and every private branch admitting a cheapest core pair \(ab\) or \(ac\). Any surviving \(010/101\) counterexample would therefore have a strictly cheapest private-\(bc\) cover and \(y<2h_{010}\).

In that region, reversing \(b\to c\), resaturating, and exchanging the names \(b,c\) produces a legal \(001/110\) template with exact numerator increase

\[
3yz\bigl(z-y+2h_{010}\bigr)>0.
\]

The new target family is now completely excluded. Therefore no counterexample exists in \(010/101\) either. This uses the previously independently reviewed reduction without altering its repair assumptions.

## Verification and resource

The main case division is analytic. The [independent external review](alternating-closure-external-review.md) passes the complete assembly, the two shifts, both polynomial certificates, the actual group-comparison hypotheses, and the \(010/101\) consequence. A [separate child audit](alternating-closure-child-assembly-review.md) checks the final assembly. The [small-group review](alternating-closure-small-review.md) independently expands its 28 coefficients and checks the feasible-minimum boundary. The dominant-group certificate also received a separate analytic audit of both cones, their quadratic forms and squared cubics, and every scaling factor. These reviews used no mathematical execution.

The following four successful exact-polynomial invocations are the entire mathematical execution ledger for this route:

| Attempt | Recorded process CPU before result export |
| --- | ---: |
| [Initial dominant-group expansion](alternating-closure-child-expansion-result.json) | 0.020508 s |
| [Refined cone expansion](alternating-closure-child-refinement-result.json) | 0.026441 s |
| [Final dominant-group certificate](alternating-closure-child-certificate-result.json) | 0.026886 s |
| [Small-group coefficient certificate](alternating-closure-small-result.json) | 0.020936 s |
| Sum of recorded intervals | 0.094771 s |

The initial direct monomial tests had negative coefficients and did not prove the inequalities. Both attempted expansions remain in their source and result records; the final positive-form decompositions resolve those signs. The maximum retained peak RSS was 22,626,304 bytes. The process timers include Python startup and algebra through their measurement point, but exclude final result serialization and process teardown; the displayed sum is not claimed as a complete measurement of those excluded portions. This was a bounded exact-algebra task with a five-CPU-second and 200 MB allocation, and no failed program invocation.

No finite template search, stochastic optimization, native solver, new dependency, or checker replay was used. Earlier files and result records were not edited. The full strict-counterexample objective remains open outside the proved families.
