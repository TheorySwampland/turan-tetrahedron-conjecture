# Tail moment and tournament stability review

## Verdict

PASS for the sharp third-moment formula and the quantitative tournament inequality stated below. The arguments cover arbitrary finite support, arbitrary nonnegative real weights, zero padding, and all reciprocal endpoints. The moment minimum is attained; no compactness assumption on an unbounded union of support sizes is needed.

The [independent exact checker](tail-moment-review.py) imports no producer routine or external algebra package. Its [record](tail-moment-review.json) separates polynomial identities and implementation fixtures from the formal proofs in this note.

## Sharp moment

Let a finite nonnegative weight list have

\[
\sum_iw_i=h>0,\qquad \sum_iw_i^2=Q,\qquad R=\sum_iw_i^3.
\]

The feasible range over arbitrary finite lists is exactly \(0<Q\le h^2\). Choose an integer \(k\ge1\) with

\[
\frac{h^2}{k+1}\le Q\le\frac{h^2}{k},
\qquad
\delta=\sqrt{\frac{(k+1)Q-h^2}{k}}.
\]

Then the sharp minimum is attained by \(k\) copies of the larger weight \(a\), one smaller weight \(b\), and any number of zeros, where

\[
a=\frac{h+\delta}{k+1},\qquad
b=\frac{h-k\delta}{k+1}.
\]

Its value is

\[
R_{\min}(h,Q)=
\frac{3(k+1)hQ-2h^3-\dfrac{k-1}{\sqrt{k}}\bigl((k+1)Q-h^2\bigr)^{3/2}}
{(k+1)^2}.
\]

Away from reciprocal endpoints, \(k=\lfloor h^2/Q\rfloor\), both displayed weights are positive and unequal, and the positive multiset is unique up to permutation. At \(Q=h^2/j\), equality requires exactly \(j\) positive weights, each \(h/j\). At shared endpoints, adjacent formulas agree: the smaller atom either vanishes or merges with the larger ones. The outer endpoint \(Q=h^2\) uses only \(k=1\), with one atom of weight \(h\).

### Minimum and support

Fix the ambient number \(N\) of coordinates of any feasible list. The feasible set with the two prescribed moments is compact, so \(R\) has a minimizer. Restrict that minimizer to its positive support. If all positive entries are equal, their value and count are determined immediately.

Otherwise the gradients of the mass and second-moment constraints are independent. Lagrange multipliers give

\[
3w_i^2=\lambda+2\mu w_i.
\]

Thus there are exactly two positive values, say \(a>b>0\). There cannot be two copies of the smaller one. One independent argument uses the constrained Hessian: subtraction of the stationarity equations gives \(2\mu=3(a+b)\), while the tangent vector supported as \((1,-1)\) on two copies of \(b\) has second variation \(6(b-a)<0\). Constraint regularity makes it a valid local tangent direction, contradicting minimality.

The root's proposed explicit perturbation gives the same conclusion without invoking second-order necessity. Replace \((b,b,a)\) by

\[
(b+s+t,\ b+s-t,\ a-2s),\qquad
t^2=2(a-b)s-3s^2.
\]

Mass and second moment are unchanged, while

\[
\Delta R=-6s(a-b-2s)^2<0.
\]

For example, any

\[
0<s<\min\left\{\frac{a-b}{4},\frac{b^2}{8(a-b)}\right\}
\]

makes \(t\) real, keeps all three new coordinates positive, and makes the change strict. Indeed, \(t<b/2\) and \(a-2s>0\). Hence the smaller value occurs exactly once.

Writing the other positive coordinates as \(k\) copies of \(a\), the two moment equations yield the displayed formula. The inequalities \(0<b<a\) force the strict reciprocal interval, determining \(k\). At an endpoint, a nonuniform positive solution of this shape is impossible, so only the uniform minimizer remains.

This proof applies to the minimizer in every feasible finite ambient dimension. The stated optimizer has \(\lceil h^2/Q\rceil\) positive atoms, the least possible number by Cauchy–Schwarz, and can be padded to any larger feasible ambient dimension. Therefore arbitrarily large finite support cannot lower the value. Rational \(h,Q\) need not give rational attaining weights. If \(Q=0<h^2\), no finite list is feasible; allowing support to grow while also allowing \(Q\to0\) gives infimum zero for \(R\), but that is a different optimization problem.

### Rational support

For every integer \(j\ge1\), a globally valid bound without radicals is

\[
R\ge L_j(h,Q):=
\frac{(2j+1)hQ-h^3}{j(j+1)}.
\]

On the sharp branch with \(j=k\), direct algebra gives

\[
R_{\min}-L_k=
\frac{k-1}{k+1}\,b(a-b)^2\ge0.
\]

Outside that branch's reciprocal interval, the variance bound \(R\ge Q^2/h\) suffices because

\[
\frac{Q^2}{h}-L_j=
\frac{(jQ-h^2)((j+1)Q-h^2)}{h j(j+1)}\ge0.
\]

For a given \(Q\), the line belonging to its reciprocal interval is the largest of these lines: all other lines lie below \(Q^2/h\), while the active line lies above it. It is strictly above \(Q^2/h\) in the interior of that interval. The sharp radical bound is stronger still in the interior when \(k\ge2\). For \(k=1\), the line is already sharp throughout \(h^2/2\le Q\le h^2\).

For a fixed line with \(j\ge2\), equality holds exactly at its two reciprocal endpoints, with the corresponding uniform positive weights. For \(j=1\), equality holds exactly for lists with at most two positive weights. These bounds can be evaluated entirely with rational arithmetic when \(h,Q\) are rational.

## Tournament stability

Let a finite tournament have normalized nonnegative weights, and set

\[
q=\sum_iw_i^2,\quad R=\sum_iw_i^3,
\quad d_i=\sum_{i\to j}w_j,
\quad E=\sum_iw_id_i^2,
\quad S=R+3E.
\]

Then

\[
S\ge\frac49+\frac34\left(q-\frac13\right)^2.
\]

Equality holds exactly for a balanced directed three-cycle after deleting zero weights. This statement concerns tournaments and their internal scores; it does not assume that an arbitrary partially oriented template can be completed without changing its eligible triples.

### Second moment at most one third

The tournament mean is \(\mu=\sum_iw_id_i=(1-q)/2\). Jensen and the variance inequality give \(E\ge\mu^2\) and \(R\ge q^2\). Subtracting the proposed target leaves exactly

\[
q^2+\frac34(1-q)^2-\frac49-\frac34(q-1/3)^2
=(q-1/3)(q-2/3)\ge0.
\]

The inequality is strict when \(q<1/3\).

### At most one heavy atom

Assume \(q>1/3\) and at most one weight exceeds \(1/3\). The independently reviewed [tournament proof](structure.md) establishes \(q-R\le2/9\), by convex packing of \(t^2-t^3\) on \([0,1/3]\). Consequently

\[
S-\frac49-\frac34(q-1/3)^2
\ge R-q+\frac29\ge0.
\]

Equality would require all positive scores to equal \(\mu\). Let \(a\) be a heaviest positive weight. Since \(a\ge q>1/3>\mu\), no other positive label can point to it: that label would have score at least \(a\). Thus its score is \(1-a=\mu\), implying \(q=2a-1\). But \(q\ge a^2\), so \((a-1)^2\le0\) and \(a=1\). The singleton has \(R-q+2/9=2/9>0\), so equality is impossible in this branch.

### Two heavy atoms

Continue to assume \(q>1/3\). Orient the two weights exceeding \(1/3\) as \(a\to b\), write

\[
a=\frac13+x,\qquad b=\frac13+y,\qquad
c=1-a-b\ge0,
\quad x,y>0.
\]

The earlier proof's conditional Jensen argument and tail moment identity remain valid. In detail, let \(\delta=c^2-Q_{\mathrm{tail}}\) and \(\varepsilon=c^3-R_{\mathrm{tail}}\). The elementary expansion \(\frac32c\delta-\varepsilon=3e_3\ge0\) yields

\[
S\ge H:=a^3+b^3+c^3+3ab^2+
\frac{3c^2(a+b)^2}{1-a}.
\]

There is no ordering assumption between \(a\) and \(b\) beyond their arc. The denominator satisfies \(1-a=b+c>1/3\), including \(c=0\). The exact identity

\[
(1-a)(H-4/9)=3(x+y)^4+3x^3y+y^2(1+3x+2y)
\]

therefore gives \(S-4/9\ge3(x+y)^4/(1-a)\). Moreover,

\[
0<q-\frac13
\le2(x^2+xy+y^2)\le2(x+y)^2,
\qquad 1-a<\frac23.
\]

It follows that

\[
S-\frac49\ge\frac98\left(q-\frac13\right)^2,
\]

which is strictly stronger than the claimed coefficient \(3/4\) in this branch. The standing condition \(q>1/3\) is needed when squaring the upper bound on \(q-1/3\); two heavy atoms alone do not imply that condition.

Finally, equality can occur only when \(q=1/3\). Equality in \(R\ge q^2\) then forces exactly three positive equal weights, and score Jensen forces their orientation to be cyclic.

### Scaling

For a tournament of total weight \(h>0\), with unnormalized \(Q,R,E\), the bound becomes

\[
R+3E\ge\frac49h^3+
\frac{3}{4h}\left(Q-\frac{h^2}{3}\right)^2.
\]

At \(h=0\), all moments and scores vanish; that case is treated directly rather than substituting into an expression with denominator \(h\).

## Verification

Run from the repository root:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-review-uv PYTHONPYCACHEPREFIX=/private/tmp/weighted-template-review-pycache uv run --no-project python research/weighted-template-counterexample/work/tail-moment-review.py
```

The checker used 0.041713 CPU seconds and 22,429,696 bytes of peak resident memory, under a 10-second CPU cap and 250 MB allocation. It checked two perturbation identities, 192 symbolic branch identities, three stability identities, 1,000 finite moment fixtures, 24,000 supporting-line evaluations, and 360 integer-weighted tournaments, including 37 in the stronger two-heavy branch. These finite fixtures do not replace the arbitrary-support proofs above.
