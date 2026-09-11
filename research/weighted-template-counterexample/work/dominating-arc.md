# Dominating arc bound

## Theorem

Let a finite complete tournament have nonnegative real vertex weights, total mass $N$, outgoing scores $d_i$, and energy

$$
S=\sum_iw_i^3+3\sum_iw_i d_i^2.
$$

Designate an arc $M\to c$ with positive endpoint weights $s,z$. Assume no positive-weight vertex $i$ satisfies $c\to i\to M$. Put $p=d_M-z$. Then

$$
\boxed{\qquad S>\frac49N^3+3zp^2\qquad\text{if }s>p>0.\qquad}
$$

Consequently, the entire adjacent-missing-pair family with positive tail types contained in $\{000,110,111\}$ has density at most $5/9$, with arbitrary support and arbitrary nonnegative real weights. The density is strictly smaller when all three core weights are positive. This excludes a full three-type family; it is not merely a collection of its already excluded two-type subsets.

The proof below splits according to the incoming mass at $M$. It combines a shift from the matching endpoint with a variance inequality that is justified here by uniform incidence between any two heavy parts. The latter inequality is not asserted for arbitrary matching templates. The [independent review](dominating-arc-review.md) checks both branches and the boundary conventions. The [exact coefficient check](dominating-arc-check.py) and [result](dominating-arc-result.json) verify the displayed shift algebra and a small obstruction example; no search or finite support inference is used.

## Reduction

Delete zero-weight labels. Partition the remaining tail into

* $I$: labels pointing to both $M,c$;
* $P$: labels with $M\to i\to c$;
* $Q$: labels receiving arcs from both $M,c$.

These exhaust the tail by the domination hypothesis. Write $u=w(I)$, $r=w(P)$, and $q=w(Q)$. Thus

$$
p=r+q,\qquad d_c=q\leq p,\qquad N=s+z+p+u.
$$

Set $\delta=s-p>0$ and

$$
H(s)=S(s)-\frac49(s+u+z+p)^3-3zp^2,
$$

where the weighted tail and all orientations are fixed while the weight at $M$ varies. At $s=p$, delete the arc $M\to c$. The exact [one-missing-pair comparison](two-mark-collapse-reduction.md) gives a legal saturated template with numerator $N^3-S+3zp^2$. The [matching theorem](matching-theorem.md) therefore gives $H(p)\geq0$.

## Incoming mass at most the marked weight

Assume $u\leq s$. Let $e_i$ be the outgoing score of tail label $i$ inside the tail, including $c$, and put

$$
B=\sum_{i\in I}w_i e_i.
$$

Every $i\in I$ points to $c$, so domination gives the additional information $B\geq uz$. The exact energy polynomial is

$$
S(s)=s^3+3us^2+3\{(z+p)^2+2B\}s+C,
$$

where $C$ is independent of $s$. Expanding at $s=p$ gives

$$
H(p+\delta)-H(p)=\frac{\delta}{3}G(u)+6(B-uz)\delta,
$$

with

$$
\begin{aligned}
G(u)={}&2p^2+2pz+5z^2+(p-4z)\delta+\frac53\delta^2\\
&+u(2p+10z+5\delta)-4u^2.
\end{aligned}
$$

For fixed $p,z,\delta$, this polynomial is concave in $u$. Since $0\leq u\leq s=p+\delta$, it is bounded below by the smaller of its two endpoint values. Both are positive:

$$
\begin{aligned}
G(0)&=2p^2+2pz+p\delta
+5\left(z-\frac25\delta\right)^2+\frac{13}{15}\delta^2>0,\\
G(p+\delta)&=12pz+5z^2+6z\delta+\frac83\delta^2>0.
\end{aligned}
$$

Thus $H(s)>H(p)\geq0$. This extends the earlier source case $u=0$ to every $u\leq s$.

## Incoming mass at least the marked weight

Assume $u\geq s$. Delete $M\to c$ and saturate the resulting single-missing-pair orientation. Denote this legal template by $L$. Its one nonsingleton part is $C_0=\{M,c\}$, of mass $t=s+z$; all tail labels are singleton parts. Let $D_i$ denote the outgoing scores after the deletion. Then

$$
D_M=p,\qquad D_c=q\leq p,\qquad D_i\geq t\quad(i\in I).
$$

For these part masses define

$$
Q_{\rm part}=\sum_A w(A)^2,\qquad
R_{\rm part}=\sum_A w(A)^3,\qquad
\mu=\frac{N^2-Q_{\rm part}}{2N},\qquad
V=\sum_iw_i(D_i-\mu)^2.
$$

The missing-pair saturation identity gives

$$
D_L:=\frac59N^3-F_L
=R_{\rm part}+3\sum_iw_iD_i^2-\frac49N^3.
$$

We first prove the variance estimate needed in this particular family:

$$
D_L\geq\frac{15}{8}V.
$$

Normalize $N=1$ temporarily and write $Q_{\rm part}=Q$, $R_{\rm part}=R$. The exact moment decomposition is

$$
D_L=\left(R-Q+\frac29\right)+3V+\frac34\left(Q-\frac13\right)^2.
$$

If at most one part is heavier than $1/3$, the capped-mass lemma used in the matching theorem gives $R-Q+2/9\geq0$. This proves an even stronger estimate with coefficient 3 on $V$.

Otherwise there are exactly two heavy parts. The hypothesis $u\geq s>p$ implies

$$
N=s+z+p+u\geq2s+z+p>3p.
$$

Every outgoing-tail label therefore has weight below $N/3$. Every heavy tail singleton lies in $I$. If the two heavy parts are both singletons, their cross-incidence is one arc. If one is $C_0$, the other lies in $I$ and points toward both of its endpoints. Thus in every case the cross-incidence between the two heavy parts is uniform.

Write the heavy masses as $a=1/3+\alpha$ and $b=1/3+\beta$, naming them so all arcs go from the first part to the second. Put $h=\alpha+\beta\in(0,1/3]$ and let the remaining mass be $c_0=1/3-h$. The elementary tail-moment calculation from [the tournament variance proof](marked-variance.md) depends only on part masses and gives

$$
R-Q+\frac29\geq-\frac14h^2,
\qquad
Q-\frac13\leq2h^2.
$$

There are no arcs inside a part. Every label in the losing heavy part therefore has score at most $c_0$: it loses to all of the other heavy part and can point only into the remaining mass. Let $m_b$ be its weighted mean score, so $m_b\leq c_0$. Also

$$
\mu-c_0=h-\frac12\left(Q-\frac13\right)
\geq h-h^2\geq\frac23h>0.
$$

Conditional Jensen, grouping the entire losing part against the remaining labels, now gives

$$
V\geq\frac{b}{1-b}(m_b-\mu)^2
\geq\frac{b}{1-b}(\mu-c_0)^2
>\frac29h^2.
$$

Consequently $R-Q+2/9+9V/8>0$. Substitution in the moment decomposition proves $D_L\geq15V/8$. Homogeneity restores arbitrary $N$. Uniform incidence between the heavy parts is essential to this argument; domination and the mass inequality established it here.

Finally let $m_C$ and $m_I$ be the weighted mean scores on $C_0$ and $I$. The score observations above give $m_C\leq p$ and $m_I\geq t$. Jensen inside these two groups and completion of a square imply

$$
V\geq t(m_C-\mu)^2+u(m_I-\mu)^2
\geq\frac{tu}{t+u}(m_I-m_C)^2
\geq\frac{tu}{t+u}(\delta+z)^2.
$$

Since $u\geq s$ and $(\delta+z)^2\geq4\delta z$,

$$
V\geq\frac{4st}{s+t}\delta z>2\delta^2z.
$$

The strict inequality follows from $2st/(s+t)>s>\delta$, because $t=s+z>s$ and $p>0$. The exact inverse-split comparison is

$$
H(s)=D_L-3z\delta^2.
$$

Therefore

$$
H(s)\geq\frac{15}{8}V-3z\delta^2
>\frac34z\delta^2>0.
$$

Together with the preceding branch, this proves the designated-arc theorem.

## Small cyclic intermediate mass

The shift also gives a quantitative sufficient condition when domination is relaxed. Let $v$ be the mass of labels satisfying $c\to i\to M$, and keep $u$ as the full incoming mass at $M$. Then $B\geq z(u-v)$. If $u\leq s$, the same exact expansion gives

$$
H(s)-H(p)\geq\frac{\delta}{3}\{G(u)-18zv\}.
$$

Thus $18zv\leq G(u)$ proves the target nonstrictly, and a strict inequality proves it strictly. The simpler sufficient condition $18zv\leq\min\{G(0),G(s)\}$ follows from concavity. This screen permits positive cyclic intermediate mass; it does not extend the full-family conclusion to every orientation with such vertices. The matching endpoint $H(p)\geq0$ is valid without domination.

## Adjacent-pair consequence

Use the original core labels $a,b,c$, with missing pairs $ab,ac$, arc $b\to c$, and weights $x,y,z$. If every positive tail type is in $\{000,110,111\}$, the eligible saturation is legal: the only potentially offending type for this missing graph is $101$, which is absent. It dominates every legal distinct-edge subset.

Collapse $a,b$ to $M$ of weight $s=x+y$. The domination hypothesis holds, and the [exact collapse identity](two-mark-collapse-reduction.md) is

$$
F=F_T+3xz(2p-x),\qquad F_T=N^3-S.
$$

If $0<p<s$ and $z>0$, then $3xz(2p-x)\leq3zp^2$, so the theorem gives $F<5N^3/9$. If $p\geq s$, the maximum over $0\leq x\leq s$ occurs at $x=s$, where $y=0$ and the matching theorem applies. If $p=0$ or $z=0$, the correction is nonpositive or zero and the ordinary tournament theorem applies. These cases cover all nonnegative weights. Deleting a zero core label also directly leaves at most one missing pair. When $N=0$, the homogeneous comparison is $0\leq0$; a density ratio is used only when $N>0$.

When $x,y,z>0$, strictness holds in every case. In the $p\geq s$ case the matching endpoint exceeds the original numerator by

$$
3zy(2p-2s+y)>0;
$$

in the $p=0$ case the correction is $-3x^2z<0$. No equality classification for every zero-core boundary is needed for the full-family exclusion.

## Why the second branch is needed

Domination does not make the shift $H(s)$ increasing for all incoming masses. For labels $(M,c,P,I)$ with weights $(s,1/10,1,2)$, take arcs

$$
M\to c,\quad M\to P,\quad P\to c,\quad P\to I,
\quad I\to M,\quad I\to c.
$$

Here $p=1$, $u=2$, $z=1/10$, and $B=uz=1/5$. With $s=1+\delta$ the exact shift is

$$
H(1+\delta)-H(1)
=-\frac{31}{12}\delta+\frac{53}{15}\delta^2+\frac59\delta^3,
\qquad H(1)=\frac{5741}{1800}>0.
$$

Thus a proof using only monotonicity from the matching endpoint would fail even within domination. The variance branch above supplies the missing quantitative deficit and closes this family; the example is not an unresolved obstruction to the theorem.

## Scope and resource

The arbitrary-support conclusion is analytic, using the established matching theorem, saturation identities, and elementary moment inequalities. The final coefficient check passed six exact polynomial identities and one fixed rational example with three positive increments. It used 0.022365 total process CPU seconds before result export, including 0.001678 seconds in the checking interval, and 21,987,328 bytes peak resident memory, below the allocated five seconds and 200 MB. An initial successful calibration preceded the final addition of total-process CPU accounting; it used 0.004113 seconds in the measured checking interval and 23,756,800 bytes peak RSS. There were two successful invocations and no failed invocation; both had a five-second process CPU limit. No solver, optimization campaign, dependency installation, or other-unit write was used. The proof and independent audit are separate artifacts, and previously frozen source and reports remain unchanged.

Reproduce the retained coefficient check from the repository root:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv PYTHONPYCACHEPREFIX=/private/tmp/weighted-template-pycache uv run --no-project python research/weighted-template-counterexample/work/dominating-arc-check.py
```

The theorem restricts the orientation around the designated arc. It does not settle the larger four-type family containing $001$, where a positive directed triangle $M\to c\to i\to M$ is allowed, or the unrestricted counterexample task.
