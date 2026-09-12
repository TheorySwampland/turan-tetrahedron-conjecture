# Complete exclusion of the cyclic incoming deletion family

## Result and premise

**Theorem.** Every template in the cyclic incoming deletion family defined below has ordinary limiting density at most $5/9$, for arbitrary nonnegative real weights. The inequality is strict whenever all seven labels have positive weight. This includes incoming permissions in both rows and every legal outgoing subset in the family.

The proof first reduces the exact permission maximum to one fixed cyclic template. A cubic averaging argument reduces every interior maximum of that template to weights uniform within each old row. An explicit scalar inequality then completes the exclusion.

This is a hand derivation developed on 2026-09-13. No mathematical program, enumeration, source import, solver, replay, or commit was used. Independent hand analysts checked the averaging lemma, the scalar inequality, and the permission reduction. A separate [full review](exceptional-three-column-incoming-review.md) records the assembled audit.

The retained computational premise is the [complete six-label theorem](six-label-complete.md), with its [accepted review](six-label-complete-review.md): every legal multiset template on at most six positive labels satisfies $K\leq5Q^3/9$ for arbitrary nonnegative real weights. The previous [exceptional-seed note](exceptional-seed-cooperation.md) and its [review](exceptional-seed-cooperation-review.md) supply the already accepted legality and missing-column reduction. Their direct identities are:

| Source | SHA-256 |
| --- | --- |
| `six-label-complete.md` | `54fde4b881bf5bc7dd02e80d2110ef11a4dcba489c9514f524bd5f681294d939` |
| `six-label-complete-review.md` | `6de89fe2455c266c4c8ce157bba54ba61e565f4843946d8fa97c0cef87430046` |
| `exceptional-seed-cooperation.md` | `eeda2d244db8ecc33eae49c4b7ef9fbf51172b987777d1c16e338de38eee2eff` |
| `exceptional-seed-cooperation-review.md` | `e208fab575c062593dcf7e625a4630b3749c4114205b4dcc44379e3d51e42bc0` |

These are retained premises, not newly replayed certificates. The ordinary strict-density objective remains open outside the family proved here; the best actual density remains $5/9$.

## Literal family and its attained maximum

Let $C_i=\{T_i,B_i\}$ for $i\in\mathbb Z_3$, and let $x$ be the seventh label. Begin with the full cyclic old template: allow every triple with one old label in each column, and every triple multiset $abc$ with $a,b\in C_i$, $c\in C_{i+1}$, allowing $a=b$.

Choose an incoming set $I$ of old labels. For every $a\in I\cap C_i$, delete exactly the old repeat $aab$ whose target $b\in C_{i+1}$ lies in the opposite row from $a$, and include $xaa$. Retain the same-row successor repeat. Include all nine distinct triples $xT_iB_j$. Choose $O$ contained in one row and disjoint from $I$, and include $xxa$ exactly for $a\in O$. No other triple is allowed; in particular all constant triples are absent.

This is a legal multiset template. The old part is obtained by deletion from the legal cyclic template. With one $x$ and three distinct old labels, the bipartite link cannot contain all three pairs. If $xaa$ is present, every remaining outgoing old repeat from $a$ points within its row, where the corresponding $xab$ is absent. Two copies of $x$ and distinct old labels are safe because $O$ lies in one row, and $xxaa$ is safe because $I\cap O=\varnothing$. The remaining repetitions contain a missing constant face.

Write

$$
t_i=w(T_i),\quad b_i=w(B_i),\quad s=w(x),\quad
A_i=t_i+b_i,\quad U=\sum_i t_i,\quad V=\sum_i b_i,\quad Q=U+V+s.
$$

For an old label $a$, let $q_a$ denote the weight of its opposite-row successor: $q_{T_i}=b_{i+1}$ and $q_{B_i}=t_{i+1}$. The homogeneous ordered-edge numerator, with coefficient six for a distinct triple and three for a repeated triple, is

$$
K=K_{\rm cyc}(A)+6sUV
+3\sum_{a\in I}w_a^2(s-q_a)+3s^2W(O),
$$

where

$$
K_{\rm cyc}(A)=6A_0A_1A_2+3\sum_i A_i^2A_{i+1}.
$$

At fixed weights, choose an outgoing row $R\in\{T,B\}$. Saturating $O$ to $R\setminus I$ is legal and does not decrease $K$. The exact attained permission maximum is

$$
K_{\rm cyc}(A)+6sUV+
3\max_{R\in\{T,B\}}
\left\{
s^2W(R)+\sum_a
\left[w_a^2(s-q_a)-s^2w_a\mathbf1_{a\in R}\right]_+
\right\}.
$$

Incoming choices are independent in this specified family. A nonpositive marginal can be omitted by restoring its deleted old repeat and, when appropriate, restoring its outgoing edge. Hence a maximizing choice may retain only strictly positive incoming marginals.

## Reduction to one fixed template

If any weight is zero, the six-label premise already applies. Assume henceforth that all seven weights are positive. The accepted missing-column argument excludes a cleaned incoming support that omits an old column. Its strictness in the present positive regime follows directly: a nonempty proper column support gives a strictly convex transfer through an interior point, so a six-label endpoint has strictly larger numerator; empty support has the earlier strict one-label scalar bound.

Thus it suffices to consider a maximizing choice whose strictly beneficial incoming support meets every column. By interchanging row names, take its chosen outgoing row to be $T$.

An incoming $B_i$ is beneficial exactly when $s>t_{i+1}$. A beneficial incoming $T_i$ instead requires

$$
t_i(s-b_{i+1})>s^2.
$$

In particular $t_i>s$. Therefore $B_{i-1}$ cannot be a beneficial incoming label. Since its column must have a beneficial incoming label, $T_{i-1}$ must be incoming. Repeating around the three-cycle forces all three $T_i$ to be incoming and all three $B_i$ to be absent from $I$.

There are consequently only two possibilities:

* No $T_i$ is incoming. Column coverage then forces $I=B$, and outgoing saturation gives $O=T$.
* Some $T_i$ is incoming. The propagation gives $I=T$, $O=\varnothing$. Adding all outgoing edges to $B$ is legal and strictly increases the numerator by $3s^2V$. After swapping the row names, this is again the fixed template $I=B$, $O=T$.

Hence the whole family is bounded once the fixed canonical template $I=B$, $O=T$ is bounded. Its numerator is

$$
K_*(t,b,s)=K_{\rm cyc}(A)+6sUV
+3\sum_i b_i^2(s-t_{i+1})+3s^2U.
\tag{1}
$$

The next theorem bounds this fixed legal template for all nonnegative weights, without imposing the beneficial-incoming inequalities. This larger domain is essential for the averaging argument.

## Cubic averaging lemma

Fix $U,V>0$ and $s\geq0$, and consider a polynomial $F(t,b)$ of degree at most three on

$$
\mathcal D=\left\{t_i,b_i\geq0:\ \sum_i t_i=U,\ \sum_i b_i=V\right\}.
$$

Suppose $F$ is invariant under simultaneous cyclic rotation of the three column indices. Let

$$
\mu=(U/3,U/3,U/3;\ V/3,V/3,V/3).
$$

**Lemma.** The maximum of $F$ on $\mathcal D$ is attained on the boundary or has value $F(\mu)$. More precisely, every interior local maximum has value $F(\mu)$.

Let $z$ be an interior local maximum and let $R$ denote the simultaneous cyclic rotation. The three points $z,Rz,R^2z$ are interior local maxima on the same affine space, whose tangent space is

$$
S=\left\{(\delta t,\delta b):\ \sum_i\delta t_i=\sum_i\delta b_i=0\right\}.
$$

Their Hessians restricted to $S$ are negative semidefinite. Since a cubic polynomial has an affine Hessian and $(z+Rz+R^2z)/3=\mu$, their average is precisely the restricted Hessian at $\mu$. It too is negative semidefinite.

The point $\mu$ is fixed by the cyclic rotation. Invariance therefore makes the gradient coordinates at $\mu$ constant within each row, so the gradient vanishes on $S$. Set $h=z-\mu\in S$. Along this line,

$$
F(\mu+\lambda h)=F(\mu)+q\lambda^2+c\lambda^3.
$$

Negative semidefiniteness at $\mu$ gives $q\leq0$. Interior stationarity and the local-maximum second-derivative condition at $\lambda=1$ give

$$
2q+3c=0,\qquad 2q+6c\leq0.
$$

Substitution gives $-2q\leq0$. Thus $q=c=0$, and $F(z)=F(\mu)$. Compactness of $\mathcal D$ gives the maximum assertion. The case $h=0$ is immediate.

## Exact bound at the row-uniform point

Apply the lemma to $K_*$ in (1), fixing $U,V,s$. It is a cubic invariant under the required simultaneous rotation. A boundary maximizer has at most six positive labels, including $x$, and is bounded by the retained six-label theorem.

At the row-uniform point write $t_i=t$, $b_i=b$. Then

$$
K_*=15(t+b)^3+54stb+9b^2(s-t)+9s^2t,
\qquad Q=3(t+b)+s.
$$

For $s>0$, set $r=t/s\geq0$ and $v=b/s\geq0$. Exact expansion gives

$$
\frac59Q^3-K_*
=s^3\left[(6+9r)v^2+(5-24r)v+15r^2-4r+\frac59\right].
\tag{2}
$$

The constant coefficient is strictly positive:

$$
15r^2-4r+\frac59
=15\left(r-\frac2{15}\right)^2+\frac{13}{45}.
$$

For $0\leq r\leq5/24$, the other coefficients are nonnegative, so the bracket in (2) is positive. For $r\geq5/24$, its discriminant as a quadratic in $v$ is $-P(r)/3$, where

$$
P(r)=1620r^3-1080r^2+492r-35,
$$

$$
P'(r)=4860\left(r-\frac29\right)^2+252>0,
\qquad P(5/24)=\frac{4515}{128}>0.
$$

The discriminant is therefore negative. Since the leading coefficient is positive, the bracket remains strictly positive. This proves a strict deficit at every row-uniform point with $s>0$.

If $s=0$, $U=0$, or $V=0$, the positive support already has at most six labels. Otherwise the averaging lemma and the boundary premise prove $K_*\leq5Q^3/9$ on the entire product of simplices. If all seven weights are positive and equality held, that point would itself be an interior global maximum on the fixed-$U,V,s$ domain. The lemma would equate its value with the strictly smaller row-uniform value. Thus equality is impossible with seven positive labels.

This proves the full canonical-template bound. The exact permission reduction, the accepted missing-column argument, and the six-label boundary cases prove the theorem for the entire cyclic incoming deletion family.

## Scope

The family proved here retains all old distinct triples, starts from the cyclic old repeated template, and deletes exactly the specified opposite-row successor repeat for each incoming source. The proof permits every incoming set and every legal outgoing subset in that family, with arbitrary weights. Its maximum remains $5/9$, attainable on the boundary by the old balanced cyclic construction.

The result does not cover arbitrary alternative old-repeat permissions from the larger legality closure, changed distinct old triples, changed cross-row links, or cooperation between two new labels with incoming repeats. Those are different construction mechanisms. No ordinary counterexample or strict-density certificate has been produced, and the full conjecture remains open.
