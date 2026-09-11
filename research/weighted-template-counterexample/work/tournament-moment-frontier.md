# Optimal tournament stability and high-moment frontier

## Result

For a finite tournament with nonnegative weights of total one, put

\[
q=\sum_iw_i^2,\qquad R=\sum_iw_i^3,
\qquad d_i=\sum_{i\to j}w_j,
\qquad E=\sum_iw_id_i^2,
\qquad S=R+3E.
\]

The optimal universal stability coefficient is

\[
\boxed{S\ge\frac49+\frac54\left(q-\frac13\right)^2.}
\]

Equality holds exactly for a balanced directed three-cycle or a singleton positive support, with arbitrary zero padding. A singleton has \(q=S=1\), so no larger universal coefficient is possible.

There is also an exact fixed-moment frontier on a substantial interval:

\[
\boxed{
\min S=\Phi(q):=
\frac{1+3q-3(1-q)\sqrt{2q-1}}4,
\qquad \frac35\le q\le1.
}
\]

For \(3/5\le q<1\), its unique positive weighted tournament, up to labels, has two atoms

\[
a_0=\frac{1+\sqrt{2q-1}}2,
\qquad c_0=1-a_0,
\qquad a_0\to c_0.
\]

At \(q=1\), the optimizer is a singleton. Both statements cover arbitrary finite support and real nonnegative weights. The [independent review](tournament-moment-frontier-review.md) checks the case arguments, source flips, derivative, endpoint, equality conditions, and separate exact arithmetic. The [exact checker and rational API](tournament-moment-frontier.py) and its [record](tournament-moment-frontier.json) provide reproducible algebraic and finite checks. No exact frontier below \(3/5\) is claimed.

## Stability proof

Delete zero-weight labels. The mean score and variance are

\[
\mu=\sum_iw_id_i=\frac{1-q}{2},
\qquad V=E-\mu^2\ge0.
\]

The useful exact decomposition is

\[
S-\frac49=
\left(R-q+\frac29\right)+3V+
\frac34\left(q-\frac13\right)^2.
\]

### Small second moment

If \(q\le1/3\), use \(R\ge q^2\) and \(E\ge(1-q)^2/4\). The difference between this lower bound and the proposed target is

\[
q^2+\frac34(1-q)^2-\frac49-
\frac54(q-1/3)^2
=\frac12(q-1/3)(q-1)\ge0.
\]

It is strict for \(q<1/3\). At \(q=1/3\), equality forces three equal positive weights and equal outgoing scores, hence a directed three-cycle.

Assume \(q>1/3\) for the remaining cases. At least one weight exceeds \(1/3\).

### Large atom

Suppose a weight \(a\ge2/3\) is present. An incoming arc from weight \(b>0\) can be reversed. In terms of the original scores, its exact change is

\[
\Delta S=3ab\,[2(d_a-d_b)+a+b].
\]

Because \(b\to a\), we have \(d_b\ge a\) and \(d_a\le1-a-b\). Therefore

\[
\Delta S\le3ab(2-3a-b)<0.
\]

Reversing all such arcs makes \(a\) a source and cannot increase \(S\). Let \(c=1-a\le1/3\). The already established [ordinary weighted-tournament bound](structure.md) applied to the tail gives

\[
S\ge a^3+3ac^2+\frac49c^3.
\]

Also \(q\le a^2+c^2\). The stability target is increasing for \(q>1/3\), so it suffices to subtract that target at \(a^2+c^2\). The difference is exactly

\[
\frac c9(3-21c+58c^2-45c^3).
\]

The bracket has the positive decomposition

\[
3(1-3c)^3+6c(1-3c)^2+
13c^2(1-3c)+21c^3.
\]

Thus the target is strict for \(0<c\le1/3\). If \(c=0\), the support is a singleton and equality holds. This source argument uses only the earlier \(4/9\) theorem on the tail, not the stronger theorem being proved.

### One smaller heavy atom

Suppose exactly one weight \(a\) exceeds \(1/3\), and \(a<2/3\). Write

\[
a=\frac13+x,\qquad
\Delta=q-\frac13>0,
\qquad 0<x<\frac13.
\]

The other weights are at most \(1/3\). Convex packing of their squares up to this cap gives

\[
q\le a^2+\frac19+(2/3-a)^2
=\frac13+2x^2,
\qquad \Delta\le2x^2.
\]

The same capped packing for \(f(t)=t^2-t^3\), which is convex on \([0,1/3]\), gives \(q-R\le2/9\): the comparison list is \((a,1/3,2/3-a)\), whose sum of \(f\) equals \(2/9\).

It remains to show \(V\ge\Delta^2/6\). Put

\[
A=a-\mu=x+\frac\Delta2,
\qquad B=1-a-\mu=\frac13-x+\frac\Delta2,
\qquad z=d_a-\mu.
\]

The mass pointing into \(a\) is \(B-z\). Each of those labels has score at least \(a>\mu\). Ignoring only nonnegative variance terms, we obtain

\[
V\ge a z^2+(B-z)A^2,
\qquad z\le B.
\]

If \(B\ge A^2/(2a)\), minimizing this quadratic gives

\[
V\ge BA^2-\frac{A^4}{4a}
\ge\frac{A^4}{4a}>\frac{\Delta^2}{6}.
\]

For the last comparison, \(\Delta\le2x^2\) implies \(A^2\ge\Delta(1/2+x)\), and

\[
(1/2+x)^2-\frac{2a}{3}=(x+1/6)^2>0.
\]

If \(B\le A^2/(2a)\), the constrained quadratic minimum is at \(z=B\), so \(V\ge aB^2\). Set \(b=1/3-x>0\) and \(s=\Delta/2\le x^2\). Then

\[
aB^2-\frac{\Delta^2}{6}
=b\,[ab+s(2a-s)]>0.
\]

Indeed, \(s\le1/9<2a\). In both branches, \(3V\ge\Delta^2/2\), and the exact decomposition with \(R-q+2/9\ge0\) proves the coefficient \(5/4\), strictly in this case.

### Two heavy atoms

Suppose \(a,b>1/3\), oriented \(a\to b\). Put

\[
a=\frac13+x,
\qquad b=\frac13+y,
\qquad z=x+y\le\frac13,
\qquad c=1-a-b=\frac13-z,
\qquad \Delta=q-\frac13>0.
\]

Tail merging gives \(\Delta\le2(x^2+xy+y^2)\le2z^2\). Since \(b\) loses to \(a\), its score is at most \(c\), and

\[
\mu-c=z-\frac\Delta2\ge z-z^2\ge\frac23z.
\]

Conditional Jensen at the label of weight \(b\) therefore gives

\[
3V\ge\frac{3b}{1-b}(\mu-c)^2
\ge\frac23z^2.
\]

Let \(\eta_2=c^2-Q_{\mathrm{tail}}\) and \(\eta_3=c^3-R_{\mathrm{tail}}\). The elementary tail identity gives \(\eta_3\le3c\eta_2/2\le\eta_2\). Consequently

\[
R-q+\frac29=-3xyz+\eta_2-\eta_3\ge-3xyz.
\]

Now \(3xyz\le z^2/4\), while \(\Delta^2\le4z^4\le4z^2/9\). Thus

\[
S-\frac49
\ge\frac34\Delta^2+\frac5{12}z^2
\ge\frac{27}{16}\Delta^2.
\]

This is strictly stronger than coefficient \(5/4\) because \(\Delta>0\). Empty tails are included. The four cases exhaust all possibilities and establish the equality classification.

## Exact high-moment frontier

Assume \(3/5\le q<1\), and let \(a\) be a largest weight. We have \(a\ge q>1/2\) and

\[
q\le a^2+(1-a)^2.
\]

Hence

\[
a\ge a_0:=\frac{1+\sqrt{2q-1}}2
\ge\frac{5+\sqrt5}{10}>\frac23.
\]

The source-flip argument applies. After making \(a\) a source, set \(c=1-a>0\) and \(t=q-a^2\), so \(0\le t\le c^2\). For the tail, the identity

\[
R_{\mathrm{tail}}=\frac{3ct-c^3}{2}+3e_3
\]

and score Jensen give the universal lower bound

\[
S_{\mathrm{tail}}\ge\frac{c^3}{4}+\frac{3t^2}{4c}.
\]

Therefore

\[
S\ge L(a):=a^3+3ac^2+\frac{c^3}{4}
+\frac{3(q-a^2)^2}{4c}.
\]

At fixed \(q\), put \(u=(q-a^2)/c\in[0,c]\). Differentiation gives

\[
L'(a)=3a^2-6ac+\frac94c^2-3au+\frac34u^2.
\]

Its difference from \(3(a^2-3ac+c^2)\) is

\[
(c-u)\left(3a-\frac34(c+u)\right)\ge0.
\]

Thus

\[
L'(a)\ge3(5a^2-5a+1)\ge0.
\]

At \(q=3/5\), the last polynomial vanishes only at the left endpoint \(a=a_0\); it is positive for every \(a>a_0\). Therefore the minimum is uniquely at \(a_0\), even at this threshold. There \(t=c^2\), so the tail consists of one positive atom. The source orientation attains the bound, and direct substitution yields the displayed \(\Phi(q)\).

If \(q=1\), the weights necessarily have singleton positive support and \(S=1\). This is handled directly, without dividing by \(c=0\).

### Limitation below the threshold

The two-atom formula cannot simply be used below this interval. At \(q=29/50\), the two-atom source with weights \((7,3)/10\) has

\[
S=\frac{559}{1000}.
\]

The transitive tournament \(0\to1\), \(0\to2\), \(1\to2\), with weights \((135,52,3)/190\), has the same second moment and

\[
S=\frac{3827539}{6859000}
=\frac{559}{1000}-\frac{3321}{3429500}.
\]

This is an exact attained obstruction to extending that formula indiscriminately. The exact frontier on \(1/3<q<3/5\) remains open in this record.

## Homogeneous bound and exact API

For total weight \(h>0\), the optimal stability bound is

\[
S\ge\frac49h^3+
\frac{5}{4h}\left(Q-\frac{h^2}{3}\right)^2.
\]

Compared with the [previous stability term](tail-moment-bound.md), this increases the guaranteed lower energy by exactly \((Q-h^2/3)^2/(2h)\). It is strict as a bound improvement unless \(Q=h^2/3\).

For \(Q\ge3h^2/5\), the exact frontier is

\[
\frac{h^3+3hQ-3(h^2-Q)\sqrt{2Q-h^2}}4.
\]

The API `frontier_parameters(h,Q)` returns its rational base, nonnegative coefficient, and radicand. `frontier_accepts(h,Q,S)` decides the comparison exactly: if the base minus \(S\) is positive, compare its square with the coefficient squared times the radicand; otherwise the inequality already holds. No floating square root is used.

For a direct rational replacement of the previous internal-energy API, `internal_lower(h,Q)` first takes the maximum of

\[
M_*(h,Q)+\frac{3(h^2-Q)^2}{4h}
\quad\text{and}\quad
\frac49h^3+\frac{5(Q-h^2/3)^2}{4h},
\]

where \(M_*\) is the largest rational moment support from the preceding note. For \(Q\ge3h^2/5\), it also includes rational supporting tangents to the exact frontier. It therefore dominates the entire previous internal-energy lower bound, although a finite tangent set may be weaker than the exact algebraic frontier.

The tangent construction is explicit. For rational \(u\in[1/\sqrt5,1]\), put

\[
q_0=\frac{1+u^2}{2},\qquad
\Phi(q_0)=\frac{5+3u^2-3u+3u^3}{8},\qquad
\Phi'(q_0)=\frac{3(3u^2+2u-1)}{8u}.
\]

Because

\[
\Phi''(q)=\frac{3(3q-1)}{4(2q-1)^{3/2}}>0,
\]

the corresponding tangent lies below \(\Phi\) throughout \([3/5,1]\). The default anchors are \(u=1/2,2/3,3/4,4/5,9/10,1\); all computations use rational arithmetic. The code applies these frontier tangents only on the proved high-moment interval.

The internal-energy and stability APIs return zero when \(h=Q=0\); the frontier APIs require \(h>0\). At \(h>0,Q=0\), there is no finite positive-mass realization; the internal-energy API uses the continuous bound value \(3h^3/4\). Existing files and their source hashes are unchanged.

## Verification and resource

Run from the repository root:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-review-uv PYTHONPYCACHEPREFIX=/private/tmp/weighted-template-review-pycache uv run --no-project python research/weighted-template-counterexample/work/tournament-moment-frontier.py
```

The program checks nine exact polynomial identities, 6,132 weighted-tournament fixtures, 1,228 exact high-moment frontier comparisons, 336 rational tangent comparisons, and the exact three-atom obstruction. The fixture set includes every tournament orientation through five labels with its retained weight profiles and a fixed six-label sample. Its direct internal-bound checks also verify domination of the preceding bound. These finite fixtures calibrate the implementation; the proofs above establish the arbitrary-support statements.

The retained final run used 0.398183 CPU seconds and 23,150,592 bytes of peak resident memory. Including the earlier complete run before the optional empty-anchor handling fix, both runs used 0.785066 CPU seconds in total. The allocation was 15 CPU seconds and 200 MB, with no native solver or stochastic search. The result strengthens tournament and internal-tail estimates; it does not prove a bound for arbitrary missing-pair templates or solve the unrestricted Turán conjecture.
