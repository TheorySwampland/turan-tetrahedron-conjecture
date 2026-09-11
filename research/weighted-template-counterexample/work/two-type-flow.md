# Exact two-type flow realization

## Result

The masses and second moments of two finite weighted groups determine exactly which directed cross flows are realizable. This closes the moment-and-flow feasibility question for two groups, while leaving their cubic moments and score energies unspecified. The result strengthens the earlier necessary pair-atom inequality from [the type-energy bound](adjacent-type-energy.md).

Let groups \(X,Y\) have positive masses \(h,H\), second moments \(Q,R\), and directed flow

\[
A=\sum_{i\in X,\,j\in Y,\,i\to j}w_iw_j.
\]

Here \(R\) denotes the second moment of the second group, not a cubic moment. Assume \(0<Q\le h^2\), \(0<R\le H^2\), and \(0\le A\le hH\). Zero construction weights may be deleted.

**Theorem.** These data have a realization by finitely many nonnegative real weights and one orientation of every cross pair if and only if the following condition holds:

* If \(Q\le h^2/2\) or \(R\le H^2/2\), every \(A\in[0,hH]\) is allowed.
* If both second moments exceed these thresholds, set

\[
\alpha=\frac{h+\sqrt{2Q-h^2}}2,\qquad
\beta=\frac{H+\sqrt{2R-H^2}}2.
\]

Then the exact allowed set is

\[
\boxed{\quad A\in[0,hH-\alpha\beta]\ \cup\ [\alpha\beta,hH].\quad}
\]

The intervals can overlap. In that case every flow is allowed. In the high-moment case, at most three labels in each group suffice. Arbitrary internal orientations can then complete the two groups to a tournament. The theorem has [independent review](two-type-flow-review.md).

This is a realization theorem for \((h,Q,H,R,A)\) with real weights. It does not assert rational realization at the same prescribed data, fix either cubic moment, attain an energy lower bound, or characterize simultaneous flows among three or more groups. No counterexample density follows merely from satisfying this criterion.

## Necessary heavy pair

If \(Q>h^2/2\), some weight \(a\) in \(X\) exceeds \(h/2\): otherwise \(Q\le(h/2)\sum_iw_i=h^2/2\). This atom is unique. All other weights have total \(h-a\), so

\[
Q\le a^2+(h-a)^2.
\]

The right side is increasing for \(a\ge h/2\). Therefore \(a\ge\alpha\). Similarly the unique heavy atom in \(Y\) has weight \(b\ge\beta\). Their pair contributes \(ab\) to one of the two directional flows. Consequently

\[
\max(A,hH-A)\ge ab\ge\alpha\beta,
\]

which is exactly the stated union of intervals. No moment assumption beyond the two second moments is used.

## Sufficient high-moment construction

Fix \(t\in[0,1]\) and write \(r(t)=(1-t)^2+t^2\). Choose \(a(t)\) as the unique solution in \((h/2,h]\) of

\[
a^2+r(t)(h-a)^2=Q.
\]

It is explicitly

\[
a(t)=\frac{h\,r(t)+\sqrt{(1+r(t))Q-r(t)h^2}}{1+r(t)}.
\]

Indeed, the left side at \(a=h/2\) is at most \(h^2/2<Q\), it reaches \(h^2\) at \(a=h\), and it increases on this interval. The formula is continuous in \(t\). Define \(b(t)\) in the same way using \(H,R\).

Give \(X\) weights

\[
(a,\ (h-a)(1-t),\ (h-a)t)
\]

and \(Y\) weights \((b,(H-b)(1-t),(H-b)t)\). Call their labels the heavy, residual-zero, and residual-one labels. Their prescribed masses and second moments hold for every \(t\).

Orient the heavy pair from \(X\) to \(Y\). The only arcs in the reverse direction are from the heavy \(Y\) label to the residual-one \(X\) label, from the residual-one \(Y\) label to the heavy \(X\) label, and from the residual-one \(Y\) label to the residual-one \(X\) label. Every other cross arc points from \(X\) to \(Y\). The reverse flow is

\[
D(t)=t\{b(h-a)+a(H-b)\}+t^2(h-a)(H-b).
\]

This function is continuous, with

\[
D(0)=0,\qquad D(1)=hH-\alpha\beta.
\]

The endpoint identity uses \(a(0)=a(1)=\alpha\) and \(b(0)=b(1)=\beta\). The intermediate value theorem supplies every reverse flow between these endpoints. Hence \(A=hH-D\) fills \([\alpha\beta,hH]\). Reversing every cross arc fills \([0,hH-\alpha\beta]\). Monotonicity of \(D\) is unnecessary.

If a moment equals its squared total mass, its heavy atom has the full mass and both residual labels vanish throughout the path. If both moments have this value, the allowed flows are exactly \(0,hH\), as required for a single cross pair.

## Sufficient low-moment construction

First consider two prescribed subset masses \(f,g\ge0\), with \(f+g>0\). Every second moment

\[
0<R\le T:=f^2+g^2
\]

is attainable while preserving both subset masses. Choose \(n=\lceil T/R\rceil\). If \(n=1\), use one atom per nonempty subset. Otherwise put

\[
\lambda^2=\frac{nR/T-1}{n-1}\in[0,1]
\]

and give a subset of mass \(s\) the \(n\) weights

\[
\frac{s}{n}(1+(n-1)\lambda),\qquad
\underbrace{\frac{s}{n}(1-\lambda),\ldots,\frac{s}{n}(1-\lambda)}_{n-1}.
\]

Its second moment is \(s^2\{1+(n-1)\lambda^2\}/n\), so the two subsets have total second moment exactly \(R\). Empty subsets contribute no positive atom. The same formula with one subset realizes any single group's admissible total and second moment.

Suppose \(R\le H^2/2\). For the desired flow \(A\), put \(f=A/h\) and \(g=H-f\). Since

\[
f^2+g^2\ge H^2/2\ge R,
\]

the preceding construction realizes \(Y\) with these subset masses. Realize \(X\) with total \(h\) and moment \(Q\). Direct every \(X\) label toward the first \(Y\) subset and direct the second subset toward every \(X\) label. The flow is exactly \(hf=A\). When \(Q\le h^2/2\), interchange the group roles and request reverse flow \(hH-A\). This proves all remaining cases and includes the threshold equality.

## Exact rational decision

Rational input can be tested without numerical square roots. In the high-moment case define

\[
p=\frac{2Q}{h^2}-1,\quad q=\frac{2R}{H^2}-1,\quad
c=\frac{4\max(A,hH-A)}{hH},
\quad d=(c-1)^2+q-p(1+q).
\]

Here \(0<p,q\le1\), \(2\le c\le4\), and \(d\ge(c-1)^2-1\ge0\). The exact heavy-pair condition is

\[
(1+\sqrt p)(1+\sqrt q)\le c.
\]

Move \(1+\sqrt q\) to the right. Because \(c-1-\sqrt q\ge0\), the first squaring is equivalent to

\[
2(p+c-1)\sqrt q\le d.
\]

Both sides are nonnegative, so a second squaring gives the equivalent rational test

\[
\boxed{\quad d^2\ge4q(p+c-1)^2.\quad}
\]

The [implementation](two-type-flow.py) uses this test and first rejects malformed mass, moment, or flow ranges. A valid low-moment case returns true directly. These decisions include the exact radical boundary and do not use a tolerance or bisection.

## Relation to the old relaxation

Every realized flow obeys \(QR\le A^2+(hH-A)^2\), so the complete criterion makes this earlier pair-atom condition redundant for two groups. Its converse fails even well inside the moment ranges.

For \(h=H=1\), \(Q=R=3/5\), and \(A=1/2\), the old condition has positive slack \(7/50\). Nevertheless

\[
\alpha\beta=\left(\frac{1+1/\sqrt5}{2}\right)^2>\frac12,
\]

so no realization exists. The previously recorded example \(Q=R=4/5,A=77/100\) also passes the old condition, with slack \(29/5000\), and fails the exact criterion. These examples are infeasible aggregate data, not positive density constructions.

For a template with exactly two positive tail incidence types, the new condition completely resolves the feasibility of its masses, second moments, and cross flow before any score-energy optimization. For more groups it remains a necessary pairwise condition; the two-group sufficiency proof does not provide one common realization for all pairs. Even with two groups, the simultaneous attainability of separate cubic and energy bounds remains an independent issue.

## Verification and resource

The [primary exact record](two-type-flow-result.json) checks 361 pairs of integer weight lists, each with at most three labels, and all 60,098 cross orientations on those lists. Equal flow values at fixed weights are combined, giving 6,313 distinct flow cases, each checked in both group orders. It also checks 174 exact radical-boundary comparisons, 48 low-moment cases including equality, 128 finite moment-splitting fixtures, and 33 rational points on the heavy-weight construction. Both old pair-atom false points are rejected exactly.

These fixtures exercise the decision procedure and construction identities. Finite coverage does not replace the necessity and sufficiency proof above. The primary run used 0.086414 CPU seconds, 0.107346 wall seconds, and 25,804,800 bytes of peak resident memory. Its timer precedes final serialization. No numerical search, new dependency, or native solver was used. The primary source is hashed in the result; the independent review retains its own proof and arithmetic record.

From the repository root:

```sh
uv run --no-project research/weighted-template-counterexample/work/two-type-flow.py --output <fresh-result-json>
```
