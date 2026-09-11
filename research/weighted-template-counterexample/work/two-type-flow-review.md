# Two-type flow review

## Verdict

The proposed criterion is valid for finite collections of positive real atoms, with unrestricted finite atom counts. It exactly characterizes the two masses, two second moments, and one directional cross flow. It does not prescribe a cubic moment, internal orientation, score energy, or rational realization.

Construction formulas may contain zero entries at endpoints; those entries are omitted from the final atom lists. Positive total mass requires a positive second moment. The assumptions \(h,H>0\), \(0<Q\le h^2\), and \(0<R\le H^2\) are therefore essential.

## Criterion

If \(Q/h^2\le1/2\) or \(R/H^2\le1/2\), every \(A\in[0,hH]\) is realizable. Otherwise set

\[
\alpha=\frac{h+\sqrt{2Q-h^2}}2,
\qquad
\beta=\frac{H+\sqrt{2R-H^2}}2.
\]

The realizable flow set is exactly

\[
[0,hH-\alpha\beta]\ \cup\ [\alpha\beta,hH].
\]

The intervals may meet or overlap. In particular, two moments above their half thresholds need not produce a forbidden flow interval.

## Finite moment lemma

A positive mass \(s\) admits every second moment \(v\in(0,s^2]\) using finitely many positive real atoms. For \(v=s^2\), use one atom. Otherwise choose an integer \(n>s^2/v\) and set

\[
t=\sqrt{\frac{v/s^2-1/n}{1-1/n}}\in(0,1).
\]

The list

\[
s\left(\frac{1-t}{n}+t\right),
\quad
\underbrace{\frac{s(1-t)}n,\ldots,\frac{s(1-t)}n}_{n-1\text{ entries}}
\]

has positive entries, total mass \(s\), and second moment \(s^2[1/n+(1-1/n)t^2]=v\).

More generally, prescribing a subset mass \(f\in[0,H]\) permits exactly the total moments

\[
0<R\le f^2+(H-f)^2.
\]

Necessity follows by bounding the sum of squares in each part by the square of that part's total mass. For sufficiency, let \(s_1=f\), \(s_2=H-f\), and allocate

\[
R_i=\frac{R s_i^2}{s_1^2+s_2^2}.
\]

Every positive part has \(0<R_i\le s_i^2\), so the preceding construction applies. A zero-mass part is empty and contributes zero second moment.

If \(R\le H^2/2\), the inequality \(f^2+(H-f)^2\ge H^2/2\) makes this construction available for every \(f\). Choose \(f=A/h\), construct the target group with that subset mass, and orient all source atoms toward precisely this subset. Every remaining cross arc points toward the source group. The source's prescribed moment \(Q\) can be realized independently, and the cross flow is \(hf=A\). The symmetric construction covers \(Q\le h^2/2\).

## Heavy-atom necessity

If \(Q>h^2/2\), some atom has mass greater than \(h/2\): otherwise the sum of squares is at most \((h/2)h\). Such an atom is unique. If its mass is \(a\), then

\[
Q\le a^2+(h-a)^2.
\]

On \([h/2,h]\), the right side is increasing, giving \(a\ge\alpha\). Similarly, the other group has a unique heavy atom of mass \(b\ge\beta\). Their connecting arc lies wholly in one direction. Consequently either \(A\ge ab\ge\alpha\beta\) or \(hH-A\ge ab\ge\alpha\beta\). This proves the necessary union of intervals, including its endpoints.

## Heavy-atom sufficiency

Assume both moments exceed their half thresholds. For \(t\in[0,1]\), put \(r(t)=(1-t)^2+t^2\in[1/2,1]\). The equation

\[
a^2+r(t)(h-a)^2=Q
\]

has a unique solution \(a(t)\in(h/2,h]\). Indeed, its left side at \(h/2\) is at most \(h^2/2<Q\), its value at \(h\) is \(h^2\ge Q\), and it is strictly increasing to the right of \(h/2\). Solving the quadratic gives the proposed continuous expression

\[
a(t)=\frac{h r(t)+\sqrt{(1+r(t))Q-r(t)h^2}}{1+r(t)}.
\]

Define \(b(t)\) analogously. The two lists

\[
\bigl(a,(h-a)(1-t),(h-a)t\bigr),
\qquad
\bigl(b,(H-b)(1-t),(H-b)t\bigr)
\]

preserve the masses and moments. Label the residual entries 0 and 1. Orient every cross pair from the first group to the second, except the three arcs from the second group's heavy atom to residual 1 of the first, from residual 1 of the second to the first group's heavy atom, and from residual 1 of the second to residual 1 of the first.

The reverse-direction flow is

\[
D(t)=t\bigl[b(h-a)+a(H-b)\bigr]+t^2(h-a)(H-b).
\]

This is continuous. Since \(r(0)=r(1)=1\), the heavy masses at either endpoint are \(\alpha,\beta\), and

\[
D(0)=0,
\qquad
D(1)=\beta(h-\alpha)+\alpha(H-\beta)+(h-\alpha)(H-\beta)
=hH-\alpha\beta.
\]

The intermediate value theorem supplies every reverse flow in \([0,hH-\alpha\beta]\). Thus the forward flow attains every value in \([\alpha\beta,hH]\); reversing all cross arcs gives the other interval. No monotonicity of \(D\) is needed. Necessity already rules out any unwanted value outside the stated union.

At \(Q=h^2\) or \(R=H^2\), the corresponding heavy mass equals the group's whole mass, and its zero residual entries are removed. At \(t=0,1\), zero residual entries are likewise removed. These cases give valid finite positive atom lists and include the extreme flow values. Three entries per group suffice throughout the heavy-atom case.

## Rational decision

The proposed quartic test is equivalent to the radical criterion, with no extraneous branch from squaring. In the case where both moments exceed their half thresholds, write

\[
p=\frac{2Q}{h^2}-1,\qquad q=\frac{2R}{H^2}-1,\qquad
m=\frac{\max(A,hH-A)}{hH},\qquad c=4m,\qquad z=c-1.
\]

Then \(0<p,q\le1\), \(c\in[2,4]\), and \(z\ge1\). The radical criterion becomes

\[
(1+\sqrt p)(1+\sqrt q)\le c,
\]

or \(\sqrt p(1+\sqrt q)\le z-\sqrt q\). Both sides are nonnegative because \(z\ge1\ge\sqrt q\). Squaring and rearranging gives

\[
D:=z^2+q-p(1+q)\ge2(z+p)\sqrt q.
\]

Here \(D\ge z^2-1\ge0\), since \(p\le1\). The right side is also nonnegative, so a second squaring is equivalent and yields

\[
D^2\ge4q(z+p)^2.
\]

All equalities and boundary cases are retained. For rational input data, this is an exact rational decision test. Although the displayed formula treats \(p\) and \(q\) differently, subtracting the right side and expanding gives the symmetric polynomial

\[
z^4-2(p+q+pq)z^2-8pqz+(p-q)^2-2pq(p+q)+p^2q^2.
\]

## Common interpolation parameter

The root's alternative moment-splitting formula is also valid. Let \(S=f^2+(H-f)^2\), assume \(0<R\le S\), and choose \(n=\lceil S/R\rceil\). If \(n=1\), then \(R=S\), so one atom in each nonempty part suffices. Otherwise put

\[
\lambda^2=\frac{nR/S-1}{n-1}\in[0,1).
\]

Replace each positive part of mass \(s\) by

\[
\frac{s[1+(n-1)\lambda]}n,
\quad
\underbrace{\frac{s(1-\lambda)}n,\ldots,\frac{s(1-\lambda)}n}_{n-1\text{ entries}}.
\]

The sum of the two second moments is \(S[1+(n-1)\lambda^2]/n=R\). If \(S/R\) is an integer greater than one, then \(\lambda=0\) and the atoms within each part are equal. Zero-mass parts are omitted. This establishes finite real existence; the square root need not be rational.

## Joint obstruction

The [three-group obstruction](two-type-flow-joint.md) also passes independent review. All groups have mass one and moment \(17/25\), so their heavy atoms have mass at least \(4/5\). Prescribe forward flows \(16/25\) on pairs 1–2 and 2–3, and \(7/10\) on pair 1–3. Every pair individually satisfies the exact criterion, whose allowed set is \([0,9/25]\cup[16/25,1]\).

In the first pair, the heavy-heavy arc cannot lie in the direction with flow \(9/25\). Its product is at least \(16/25\), so it exhausts the other direction and equals \(16/25\). Both factors are at least \(4/5\), forcing both to equal \(4/5\). Each residual part has mass \(1/5\) and second moment \(1/25\), so equality between its squared sum and sum of squares forces exactly one positive atom. Pair 2–3 forces the third group to have the same two positive weights.

The four products on pair 1–3 are therefore \(16/25,4/25,4/25,1/25\). Every oriented flow is a subset sum and hence an integer multiple of \(1/25\), whereas \(7/10\) is not. The prescribed pairwise data cannot have one common realization, even with arbitrary real weights and arbitrary internal orientations. This verifies the claimed limit of two-group sufficiency by an explicit example.

The independent checker confirms all three pairwise criteria and old atom slacks, reconstructs all 12 distinct subset sums from the 16 orientations, and verifies exclusion of \(7/10\). The proof forcing the atom distributions is analytic; this finite check verifies its final arithmetic consequence.

## Exact check

[The independent checker](two-type-flow-review.py) compares the primary rational decision to a separate radical comparator using exact rational square-root enclosures, without evaluating the quartic in that comparator. It checks 1,700 radical comparisons, each in the original, reversed, and rescaled form, giving 5,100 decision calls. It also checks 200 exact radical boundaries, 85 common-parameter moment splits, 36 low-moment cases, and eight invalid input ranges. All 33 saved rational path records reproduce, including the three explicitly reversed cross arcs and their exact flow formula.

Both old pair-atom false points are rejected independently: moments \(3/5,3/5\) with flow \(1/2\), and moments \(4/5,4/5\) with flow \(77/100\). Their old slacks are respectively \(7/50\) and \(29/5000\). The independent recount confirms the primary coverage of 60,098 cross orientations on 361 weight-list pairs, yielding 6,313 distinct flow cases. Since each case is tested in both group orders, this part of the primary checker makes 12,626 feasibility calls.

The [final review record](two-type-flow-review-result.json) includes both the two-group checks and the joint obstruction. It records the checked primary and joint source/result hashes. The final checker run used 0.140427 CPU seconds and 23,134,208 bytes of peak resident memory. An earlier run before adding the joint obstruction used 0.139698 CPU seconds, so the two independent runs together used 0.280125 CPU seconds. Including the primary 0.086414-second run and its 0.000339-second joint check gives 0.366878 recorded CPU seconds. These timings precede final serialization. No search campaign was run.

The primary checker source hash is `435e46d3059ddb5722cd79155af8631f59845ae65348a0ce81a0cc0703c28fba`; the joint checker source hash is `1476df00b3afb5c6214ec5b4d9165c3f7c6d70e240931af3db4796a202b8a0d4`. Both match the frozen producer records.

## Review scope

The reviewer derived both directions analytically. A separate agent independently confirmed the moment-splitting lemma, heavy-atom necessity, and reversible quartic decision; the continuous three-entry construction was checked directly above. The primary and joint notes and sources were read in full. No numerical search or external theorem beyond the intermediate value theorem was used. The criterion is a two-group aggregate realization theorem, not an energy identity or a counterexample construction.
