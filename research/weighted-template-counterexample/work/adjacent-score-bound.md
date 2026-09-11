# Score bound for two adjacent missing pairs

## Scope and result

Suppose the missing graph consists exactly of \(ab,ac\), orient \(b\to c\), and write \(x=w_a,y=w_b,z=w_c\), with all weights summing to one. The other labels form a tournament. This note gives arbitrary-support sufficient conditions for density at most \(5/9\), together with exact obstacles to extending the matching score proof by elementary relaxation alone. It does not exclude the entire adjacent-pair class.

The [matching-template theorem](matching-theorem.md) already excludes every missing matching. The [adjacent repair formula](missing-pair.md) gives

\[
F_{\max}=F_{\mathcal B}-P,\qquad
P=6\min(xyz,mT),\qquad m=\min(xy,xz,yz),
\]

where \(T\) is the mass of labels \(d\) with \(a\to d\), \(c\to d\), and \(d\to b\). All bounds below retain this exact repair cost unless explicitly stated otherwise.

## Exact overlap defect

Define the local missing-neighborhood masses

\[
\ell_a=x+y+z,\qquad \ell_b=x+y,\qquad
\ell_c=x+z,\qquad \ell_d=w_d\quad(d\notin\{a,b,c\}).
\]

Put

\[
q=\sum_iw_i^2+2x(y+z)=\sum_iw_i\ell_i,
\qquad
r=\sum_iw_i^3+3xy(x+y)+3xz(x+z).
\]

If \(d_i\) is the weighted outgoing score, then

\[
\mu=\sum_iw_id_i=\frac{1-q}{2},\qquad
F_{\mathcal B}=1-r-3\sum_iw_id_i^2.
\]

The overlap has the exact identity

\[
r+2xyz=\sum_iw_i\ell_i^2.
\]

Consequently, with \(V_\ell=\sum_iw_i(\ell_i-q)^2\) and \(V_d=\sum_iw_i(d_i-\mu)^2\),

\[
\boxed{\quad
F_{\max}=\frac59+2xyz-P-V_\ell-3V_d-h(q),
\qquad
h(q)=\left(q-\frac13\right)\left(\frac{7q}{4}-\frac{11}{12}\right).
\quad}
\]

This formula is exact. It identifies the overlap term that prevents using \(r\ge q^2\) without qualification.

### Sharp conditional defect

Let \(s=x+y+z>0\). The weighted mean of the three local masses within the central triple is

\[
\bar\ell=\frac{s^2-2yz}{s}.
\]

Their unnormalized conditional variance is

\[
V_{\rm core}
=\sum_{i\in\{a,b,c\}}w_i(\ell_i-\bar\ell)^2
=\frac{yz\{x(y+z)+(y-z)^2\}}{s}.
\]

Conditional variance decomposition gives \(V_\ell\ge V_{\rm core}\), and therefore

\[
\boxed{\quad
r-q^2\ge-K,\qquad
K=\left(1+\frac{x}{s}\right)xyz-\frac{yz}{s}(y-z)^2.
\quad}
\]

Equality holds exactly when every positive tail label has weight \(\bar\ell\); the no-tail case also gives equality. Indeed,

\[
V_\ell
=V_{\rm core}+s(\bar\ell-q)^2+
\sum_{d\notin\{a,b,c\}}w_d(w_d-q)^2.
\]

For example, weights \((x,y,z,w_d)=(3,3,3,7)/16\) attain the bound, with \(q=7/16\), \(r=187/1024\), and \(q^2-r=9/1024=(4/3)xyz\).

One immediate exclusion criterion is

\[
P+h(q)\ge K.
\]

When \(q\le1/3\), \(h(q)\ge0\), so \(P\ge K\) suffices. For positive \(xyz\), a simpler condition that discards the favorable \((y-z)^2\) term is

\[
q\le\frac13,\qquad
T\ge \frac{1+x/s}{6}\max(x,y,z).
\]

The shared-face deletion branch \(T\ge\max(x,y,z)\) is included. These are sufficient conditions, not equivalences.

## A component-mass exclusion

Collapse the three central labels only for the purpose of recording masses: use one component of mass \(s=x+y+z\), and one singleton component per tail label. Write

\[
q_0=s^2+\sum_{\rm tail}w_d^2,\qquad
r_0=s^3+\sum_{\rm tail}w_d^3.
\]

No oriented template is changed by this notation. Direct expansion gives

\[
q-r=(q_0-r_0)+yz\{3(s+x)-2\}.
\]

**Proposition.** If at most one of these component masses exceeds \(1/3\), and \(s+x\le2/3\), then \(F_{\mathcal B}\le5/9\). Hence every legal template with these masses is also excluded, irrespective of \(T\).

The capped-mass lemma proved in [structure.md](structure.md) gives \(q_0-r_0\le2/9\). The correction above is nonpositive, so \(q-r\le2/9\). Score Jensen now yields

\[
r+3\sum_iw_id_i^2-\frac49
\ge r+\frac34(1-q)^2-\frac49
=\left(r-q+\frac29\right)+\frac34\left(q-\frac13\right)^2
\ge0.
\]

A second sufficient condition, requiring no cap on the component masses, is

\[
yz\{2-3(s+x)\}\ge\frac1{36}.
\]

To see this, each component mass \(u\) satisfies \(u(1-u)\le1/4\), so \(q_0-r_0=\sum u^2(1-u)\le1/4\). The stated condition again implies \(q-r\le2/9\), and the same argument applies.

## A score relaxation that remains insufficient

Let \(t=1-s>0\), \(Q=\sum_{\rm tail}w_d^2\), and \(R=\sum_{\rm tail}w_d^3\). Write \(d_R\) for the tail's weighted mean outgoing score, and set

\[
p_a=d_a,\qquad p_b=d_b-z,\qquad p_c=d_c,\qquad
\beta=\frac{t^2-Q}{2t}.
\]

Every actual orientation satisfies the following necessary constraints:

* \(0\le p_a,p_b,p_c\le t\), and \(\beta\le d_R\le s+\beta\).
* \(xd_a+yd_b+zd_c+td_R=(1-s^2+2yz-Q)/2\).
* \(R\ge Q^2/t\), by weighted Cauchy on the tail masses.
* \(Q\le p_i^2+(t-p_i)^2\) for \(i=a,b,c\): partition the tail into the corresponding outgoing and incoming sets and concentrate squares within each set.
* \(\max(0,p_a+p_c-p_b-t)\le T\le\min(p_a,p_c,t-p_b)\), by the union bound on the three relevant tail sets.

Replacing the actual tail cubic moment by \(Q^2/t\), and its score energy by \(td_R^2\), therefore gives the valid upper bound

\[
\widehat F=
1-s^3+3yz(s+x)-\frac{Q^2}{t}
-3(xd_a^2+yd_b^2+zd_c^2+td_R^2)
-6\min(xyz,mT).
\]

However, these necessary constraints do not force \(\widehat F\le5/9\). An exact feasible point of this relaxation is

\[
(x,y,z,t)=\frac1{25}(7,3,3,12),\qquad
Q=\frac{80}{625},\qquad
(d_a,d_b,d_c,d_R)=\frac1{25}(8,7,8,8),\qquad T=0.
\]

Here \((p_a,p_b,p_c)=(8,4,8)/25\). All three partition-square bounds hold with equality, and the lower bound on \(T\) is zero. Exact substitution gives

\[
\widehat F=\frac{26309}{46875}
=\frac59+\frac{802}{140625}>\frac59.
\]

This is an obstruction to the relaxation, not a template counterexample. Equality in the partition-square bound for \(p_b=4/25\) forces exactly two positive tail labels, of weights \(4/25\) and \(8/25\). The outgoing tail sets of \(a,c\), both of mass \(8/25\), must then each consist of the heavier label. The outgoing tail set of \(b\) consists of the lighter label. Hence the actual value would be \(T=8/25\), contradicting the declared value zero. The tail cubic-moment lower bound is also strict for these forced two unequal weights.

There is a direct joint-moment contradiction as well. Let \(A,B,C\) be the three outgoing tail sets. Since \(A,C\) each have mass \(8/25\) inside a tail of mass \(12/25\), their intersection has mass at least \(4/25\). The condition \(T=0\) puts that intersection inside \(B\), whose mass is exactly \(4/25\). Thus \(A\cap C=B\), the union \(A\cup C\) is the entire tail, and the only nonzero orientation types are \(111,100,001\), each of aggregate mass \(4/25\). Concentrating squares within each type gives

\[
Q\le3\left(\frac4{25}\right)^2=\frac{48}{625}<\frac{80}{625}.
\]

Thus even adding separate partition-square constraints for all three core scores does not replace the joint relation between tail weights, three orientation patterns, and repair mass.

## Saturation alone can exceed the matching bound

There is also a small exact reason not to transplant the matching bound \(F_{\mathcal B}\le9/16\). Take weights

\[
(w_a,w_b,w_c,w_d)=\frac18(1,2,2,3)
\]

and arcs \(a\to d,b\to c,c\to d,d\to b\). All four distinct triples are eligible, giving \(F_{\mathcal B}=291/512>9/16\). The unique cheapest repair deletes \(abc\), at cost \(24/512\), and gives \(F_{\max}=267/512\). The formula and repaired template were separately checked against the existing full-multiset checker.

## Verification and remaining gap

The sharp defect identity and its equality condition passed two independent analytic audits. Both mass criteria and the score-relaxation obstruction passed independent review. [adjacent-score-bound-check.py](adjacent-score-bound-check.py) checks the exact rational sharpness example, both relaxation obstructions, and every displayed constraint of the score-relaxation point; its output and source hashes are in [adjacent-score-bound-result.json](adjacent-score-bound-result.json).

The exploratory computation was a six CPU-second bounded search of a four-coordinate relaxation, followed by replacement of its floating incumbent with the simpler exact point above. Earlier preliminary moment probes took under one CPU second. Neither computation sampled actual templates or supplies a universal proof. The persistent checker uses exact rational arithmetic and no random sampling.

The [joint tail-type moment bound](adjacent-type-bound.md) develops this obstruction into an exact test for incidence masses and the tail second moment. It rejects the displayed relaxation point, but does not determine the simultaneous tail cubic moment or score energy. The arbitrary-support adjacent-pair class remains unresolved.

Reproduce the exact fixture checks from the repository root:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache uv run --no-project research/weighted-template-counterexample/work/adjacent-score-bound-check.py --output research/weighted-template-counterexample/work/adjacent-score-bound-result.json
```
