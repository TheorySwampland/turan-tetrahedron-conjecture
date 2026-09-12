# Independent review of the complementary-tail reduction

## Scope

This is an analytic review of [the transfer and extremizer theorem](complementary-tail.md) for a hypothetical counterexample maximizer in the \(001/100\) adjacent-pair family. The exact family polynomial is recorded in [the core note](complementary-tail-child.md). The review uses no mathematical program execution and does not exclude the whole family.

The claim passes with the global maximum and minimum positive support hypotheses stated below. The interchange used to obtain \(x\leq z\) is a legal operation with a computable gain, rather than an automorphism of the template.

## Global maximum

Fix a support cap that is at least the support size of a proposed counterexample. Optimize over all templates in this family within that cap, all tail orientations, and all nonnegative weights of fixed total mass. Include the boundary with empty groups or zero core weights. This is a finite union of compact simplices, so the maximum exists. If a counterexample exists within the cap, its maximum exceeds \(5N^3/9\). Among the maximizers, choose one with the smallest number of positive-weight labels and delete its zero-weight labels.

The three core weights \((x,y,z)\), attached to \((a,b,c)\), are positive at such a counterexample: deleting any core label leaves at most one missing pair, which is already excluded by the matching theorem. Every transfer between two positive weights is stationary at the maximizer.

## Core interchange

Let \(I=001\), \(P=100\), with masses \(u,v\), second moments \(Q_I,Q_P\), and cross-flow \(A=W_{IP}\). Independently counting repeated edges and eligible distinct triples gives

\[
\begin{aligned}
F={}&F_T+3y^2z+6xyz+3uz^2+3Q_I(x+y)+3vx^2+3Q_P(y+z)\\
&+6uz(x+y)+6vx(y+z)+6x(uv-A)+6zA.
\end{aligned}
\]

In this count, no distinct triple containing two labels from one tail group and one core label is eligible. Cross-group triples containing \(b\) are also blocked. Those containing \(a\) are eligible for \(P\to I\), and those containing \(c\) for \(I\to P\).

Keep the core labels and the arc \(b\to c\), retain every actual tail label, its weight, and every tail arc, exchange the core weights \(x,z\), and change every tail type \(001\leftrightarrow100\). The new template is again in the same family and has no forbidden type \(101\). Its full eligible saturation is therefore admissible. The induced substitution is

\[
(x,z,u,v,Q_I,Q_P,A)\longmapsto(z,x,v,u,Q_P,Q_I,uv-A).
\]

Every term of the displayed polynomial is invariant except \(3y^2z\). Consequently

\[
F_{\rm new}-F=3y^2(x-z).
\]

Since \(y>0\), a global maximizer must satisfy \(x\leq z\).

## Transfer to the second core label

Fix a positive label \(j\in P\) of weight \(q\). Write

\[
r_j=\sum_{k\in I\cup(P\setminus\{j\}):\ j\to k}w_k,
\qquad r=y+q.
\]

Transfer mass between \(b\) and \(j\), keeping their sum \(r\) fixed, and let \(t\) be the new weight at \(b\). The orientation and the saturated edge set stay fixed throughout \(0\leq t\leq r\); admissibility is independent of weights. At the endpoint \(t=r\), deleting the zero-weight label \(j\) preserves the same family and support cap.

The pair \(bj\) has the repeated edge \(jjb\). Among distinct triples containing both \(b,j\), only \(abj\) is eligible:

* \(bcj\) is blocked because \(j\to b,c\).
* For any other tail label \(k\), both \(j,k\) point to \(b\); whichever points to the other tail label blocks \(bjk\).
* The triple \(abj\) is eligible because \(ab\) is missing and \(a\to j\to b\).

The outgoing mass of \(b\) outside \(\{b,j\}\) is \(z\), while that of \(j\) is \(z+r_j\). The terms of degree at least two in \(t\) are therefore exactly

\[
3t(r-t)^2+3zt^2+3(z+r_j)(r-t)^2+6xt(r-t).
\]

All other contributions are affine in \(t\). Thus the restricted numerator has the form

\[
F(t)=3t^3+3(2z+r_j-2x-2r)t^2+\alpha t+\beta.
\]

At the positive maximizer, \(F'(y)=0\). Exact cubic expansion at \(t=y\), with \(r-y=q\), gives

\[
F(r)-F(y)=3q^2\{y-q+2(z-x)+r_j\}.
\]

This difference is strictly negative. A positive value contradicts maximality; a zero value gives another maximizer with one fewer positive label, contradicting the chosen minimum support. Hence

\[
\boxed{\qquad q_j>y+2(z-x)+r_j\qquad(j\in P).\qquad}
\]

## Consequence

Because \(x\leq z\) and \(y>0\), every arc \(j\to k\) inside \(P\) implies \(q_j>q_k\). Consequently the tournament induced by \(P\) is transitive, ordered by strictly decreasing weight. More precisely, each weight satisfies

\[
q_j>
\sum_{k\in P:\ j\to k}q_k
+y+2(z-x)
+\sum_{i\in I:\ j\to i}w_i.
\]

This is necessary structure for a hypothetical counterexample maximizer. It does not follow for an arbitrary stationary point or an arbitrary member of the family: the argument uses global maximality, the minimum support choice, and the comparison with the transformed template.

Writing \(c=y+2(z-x)>0\) and \(R_j=\sum_{k\geq j}q_k\), the stronger inequalities give \(R_j>2R_{j+1}+c\). The terminal value is \(R_{m+1}=0\). Induction therefore proves the claimed strict suffix bound

\[
v>(2^m-1)c.
\]

Both group masses are positive at a counterexample, because the [sole-type theorem](adjacent-one-type.md) excludes every single tail type and the empty tail. This supplies a direct reference for the corresponding hypothesis in the main theorem.

## Two flip comparisons

Reverse all \(P\to b\) arcs while retaining the core, weights, and tail arcs. The new family is \(001/110\), with legal eligible saturation. Let

\[
J_P=\sum_{j\in P}q_jr_j=\frac{v^2-Q_P}{2}+B,
\qquad B=uv-A.
\]

The score of \(b\) changes from \(z\) to \(z+v\), while every \(P\)-score decreases by \(y\). Thus the change in the weighted score-square sum is

\[
y\{(z+v)^2-z^2\}
+\sum_{j\in P}q_j\{(z+r_j)^2-(y+z+r_j)^2\}
=y(v^2-yv-2J_P).
\]

The cube and missing-pair corrections are fixed. The saturation identity therefore gives

\[
F_1-F=3y(yv-Q_P+2B).
\]

First apply the legal core interchange, then this flip. Its gain is the sum of \(3y^2(x-z)\) and the transformed first-flip gain, hence exactly

\[
F_2-F=3y\{y(u+x-z)-Q_I+2A\}.
\]

Both displayed reference templates belong to the already excluded alternating family. Their gains must consequently be strictly negative at any positive-core counterexample. The first bracket and \(Q_P\leq v^2\) give

\[
B<\frac{v(v-y)}2,\qquad y<v.
\]

## Stationary and completion screen

The exact stationary core identities in the main note give

\[
\begin{aligned}
yv-Q_P+2B&=2z(x-v)-vy,\\
y(u+x-z)-Q_I+2A&=(2x+y)(z-u)-y(x+y).
\end{aligned}
\]

The strictly negative brackets and the positive denominators \(2z,2x+y\) prove precisely

\[
x<v\left(1+\frac{y}{2z}\right),
\qquad u>z-\frac{y(x+y)}{2x+y}.
\]

The three earlier completion screens also have direct local checks. Completing the missing pair with \(a\to b\), \(c\to a\), or \(b\to a\), respectively, changes the numerator by

\[
3xy(x-2v),\qquad3xz(z-2u),\qquad3xy(y-2z).
\]

Each reference has just one missing pair. A counterexample must therefore have all three gains strictly negative, yielding \(x<2v\), \(z<2u\), and \(y<2z\). These checks confirm the stated screens without asserting that they complete the remaining optimization.

## Checker and result audit

**PASS.** The [checker source](complementary-tail-check.py), [recorded result](complementary-tail-result.json), and its receiver dependency were independently inspected without reexecution. Its thirteen exact rational polynomial checks match the analytic identities: core elimination, the interchange, two flips, the three Hessian entries, the stationary moment sum, the two stationary flip brackets, the stationary core value, the Euler expression, and the stationary \(b,P\) endpoint gain. The sparse polynomial arithmetic and differentiation implement these identities correctly.

The receiver builds repeated edges from directed pairs, adds precisely the distinct triples without an outgoing star, and checks every four-label multiset by deleting each of its four positions. This includes all repeated-label patterns and retains zero-weight labels in the legality check. It evaluates the ordered numerator with factors three and six for repeated and distinct triples, respectively. The fixture arc lists are complete on each tail and consistent with their declared types. Original templates and both reference transformations use actual labels and arcs.

The five fixtures account for the receiver totals as follows; these counts were reconciled by reading the construction and transfer loops, rather than by rerunning them.

| Fixture | Receiver objects | Four-label multisets |
| --- | ---: | ---: |
| `core_interior` | 9 | 1,023 |
| `first_transfer` | 13 | 1,527 |
| `interchange` | 12 | 1,401 |
| `mixed_groups` | 12 | 2,345 |
| `zero_core` | 12 | 1,401 |
| Total | 58 | 7,697 |

The moments, flow values, original numerators, and three comparison gains in all five records agree with the independently derived core formula. All nine recorded transfer curves have the expected second and third differences wherever those differences are available. Six curves have four sampled values and three have three; the checker explicitly checks the four-value curves, while the analytic cubic identity covers all transfers.

For the interior-core fixture, the tail numerator is \(8736\), the full numerator is \(16827\), and the deficit from \(5N^3/9\) is \(3138\). The stationary core identities and strict global concavity hypotheses both hold. This supports the stated obstruction to deleting a core label while optimizing only the core; it is not a full-weight stationary counterexample.

The scalar point has \(Q_I=229961/10000\), \(Q_P=607/200\), \(N=214/25\), and \(L=411511/10000\). Direct rational arithmetic gives

\[
5N^2-9L=-\frac{39919}{10000},
\qquad Q_IQ_P-A^2-B^2=\frac{21416327}{2000000}>0.
\]

Its individual moment bounds and interval \(0<A<uv\) hold, but the necessary product-moment inequality fails. The strict dominant-atom bounds also place both possible directional flows outside the required interval. The source and result correctly identify this point as unrealizable, and use it only to obstruct a scalar relaxation.

## Resource and startup audit

The successful checker records 0.028587 process CPU seconds before export and 23,298,048 bytes peak RSS. The preserved [initial source](complementary-tail-attempt-1.py) differs from the successful checker only in the address-space limit and its replacement by a measured-RSS check, together with the resource-ledger text. Its hash agrees with the originally recorded failed source hash. The five-second CPU cap precedes the failing address-space-limit call; receiver import and every mathematical check follow that call. The [startup record](complementary-tail-attempt-1.json) retains the exact command, working directory, operation, and error.

The failed startup did not measure process CPU or peak RSS. Its one-second budget charge is explicitly an accounting allowance, based on the reported 0.1-second tool wall time, and is not presented as measured CPU. The main note and ledger consistently distinguish the accounted total of 1.028587 seconds from the successful process measurement. No mathematical diagnostic ran in the failed startup.

This independent review used direct algebra, edge-incidence checking, and read-only source and result inspection. No mathematical checker or numerical search was executed. Additional mathematical execution CPU is zero.

## Frozen source

The following SHA-256 values were checked from the final files. The audit applies to these versions.

| File | SHA-256 |
| --- | --- |
| `complementary-tail.md` | `047de82cb09c49f81fc452359f1a1089eecf21f967bee25173e09334d9e79c9a` |
| `complementary-tail-child.md` | `c1b073f219cba1c77b7381a3ea238095f6ccea589b92ce251471d43f21410bd4` |
| `complementary-tail-check.py` | `c136871fbe2bbd151817fc3251a23409e9950fe94bea6e3acb46edc2eb7a66e7` |
| `complementary-tail-result.json` | `58cd4bb4fc0cfb477c68d0b92ad16a4a7c6bc9d18a0fff29bc70c0f4f5fc2b02` |
| `complementary-tail-attempt-1.py` | `0b1b5f10e2aa094f0f6f76cdb3323cc21920a99d6e76d79a1a5c928f5a945a4a` |
| `complementary-tail-attempt-1.json` | `5c2286fda1819c5dab7076fceaf3f782042a51a75c592ceca703a6ff90de1c5b` |
| Receiver dependency `quantitative-pair-check.py` | `19be901e7f383737a1be3559fa05c93d5c1e3e5bbc40a3e6e524f3bad8b5b797` |
