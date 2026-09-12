# Exceptional seed cooperation

## Status and premise

This note gives two exact restrictions on modifications of Frohmader's exceptional seven-vertex seed. First, two added labels with identical complete cross-row links cannot improve $5/9$ when incoming repeated-label edges are omitted, even if the old repeated edges are arbitrary. Second, a concrete family that allows incoming edges must use beneficial incoming labels in all three old columns before an improvement is possible. The latter restriction holds for arbitrary unequal old weights; the remaining cases are open.

The arguments were developed by hand on 2026-09-13. No mathematical execution, replay, or commit occurred. A separate [full independent review](exceptional-seed-cooperation-review.md) records the final audit. The ordinary strict-density objective remains open, with best actual density $5/9$.

The [accepted six-label theorem](six-label-complete.md) and its [independent review](six-label-complete-review.md) are used as a computational premise: every legal template on at most six positive labels satisfies $K\leq5N^3/9$ for arbitrary nonnegative weights of total $N$. Both direct notes were read in full; their programs and transitive evidence were not replayed. This premise applies to arbitrary old repeated-label permissions, not just cyclic completions.

Direct document identities are:

* `six-label-complete.md`: SHA-256 `54fde4b881bf5bc7dd02e80d2110ef11a4dcba489c9514f524bd5f681294d939`.
* `six-label-complete-review.md`: SHA-256 `6de89fe2455c266c4c8ce157bba54ba61e565f4843946d8fa97c0cef87430046`.
* [Accepted literature note](construction-literature-continuation.md): SHA-256 `366ad6769b969b6d67f1cae43082f842d8376322fb3e74cdcd6c2796c709434d`.

Throughout, $K$ is the homogeneous ordered-edge numerator: a distinct triple has coefficient $6$, a double-label triple has coefficient $3$, and the limiting density is $K/Q^3$ at total weight $Q$. Legality means that every four-label multiset has an omitted triple face. Constant triples are therefore absent.

## Two added labels without incoming repeats

Let the six old labels be partitioned into $T=\{T_0,T_1,T_2\}$ and $B=\{B_0,B_1,B_2\}$. Their old template $H$ is any legal multiset template. Give the two rows masses $U,V$, with $N=U+V>0$. Add labels $x,y$ of masses $s,t\geq0$, with $s+t>0$.

The complete template is specified by the following list, with every unlisted triple absent:

* Retain every triple of $H$.
* Include exactly $xT_iB_j$ and $yT_iB_j$ among triples with one new label and two distinct old labels, for all $i,j$.
* Omit every $xaa$ and $yaa$.
* Choose old-label sets $D_x,D_y,M$. Include $xxa$ for $a\in D_x$, $yya$ for $a\in D_y$, and $xya$ for $a\in M$.
* Optionally include $xxy$ and $xyy$, with indicators $\epsilon,\eta\in\{0,1\}$ respectively. Omit $xxx,yyy$.

**Exact legality condition.** Each of $D_x,D_y,M$ must lie entirely in one row, with the empty set permitted. Also

$$
\epsilon\eta=0,\qquad
\epsilon=1\Longrightarrow D_x\cap M=\varnothing,\qquad
\eta=1\Longrightarrow D_y\cap M=\varnothing.
$$

The cross-row four-multisets $xxT_iB_j$, $yyT_iB_j$, and $xyT_iB_j$ respectively give the three row restrictions. The multisets $xxyy$, $xxya$, and $xyya$ give the remaining conditions. Conversely, these conditions handle every four-multiset containing at least two new labels. If two old labels coincide, a missing $xaa$ or $yaa$ handles the case. With one new label and three distinct old labels, the bipartite link cannot contain all three pairs; a repeated old label again gives an omitted incoming face. The all-old case uses legality of $H$. Thus the conditions are sufficient as well as necessary.

**Theorem.** Every legal template just specified satisfies

$$
9K<5(N+s+t)^3.
$$

The inequality is strict whenever the total new mass is positive. In particular, altering any old repeated-edge permissions cannot escape this theorem while the stated new-label permissions remain in force.

Write $W(A)$ for the old weight of a set $A$. The exact numerator is

$$
K=K_H+6(s+t)UV+3s^2W(D_x)+3t^2W(D_y)
+6stW(M)+3\epsilon s^2t+3\eta st^2.
$$

Set $H_0=\max(U,V)$ and $L_0=\min(U,V)$. If $\epsilon=\eta=0$, the quadratic old-new terms are at most $3(s+t)^2H_0$. The [accepted one-label scalar obstruction](construction-literature-continuation.md) then applies with inserted mass $s+t$: its proof uses only $K_H\leq5N^3/9$ and the row masses.

Otherwise interchange $x,y$ if necessary so that $\epsilon=1$, $\eta=0$. The sets $D_x,M$ are disjoint and each lies in one row. For coefficients $\alpha,\beta\geq0$, their joint contribution is bounded by

$$
\alpha W(D_x)+\beta W(M)
\leq\max(\alpha,\beta)H_0+\min(\alpha,\beta)L_0.
$$

If the sets use different rows this is immediate. If they use the same row, assign every weight in their union the larger coefficient; the same bound still dominates. Applying this with $\alpha=s^2$, $\beta=2st$, and using $W(D_y)\leq H_0$, gives

$$
K\leq\frac59N^3+6(s+t)UV+3(s+t)^2H_0
-3\min(s^2,2st)(H_0-L_0)+3s^2t.
$$

Normalize by

$$
\tau=\frac{s+t}{N}>0,\qquad r=\frac{s}{s+t}\in[0,1],\qquad
d=\frac{H_0-L_0}{N}\in[0,1].
$$

Let

$$
m=\min(r^2,2r(1-r)),\qquad k=1-2m,\qquad
C=5-27r^2(1-r).
$$

Then $k\geq1/9$ and $C\geq1$, the latter also following from

$$
C=1+27\left(r-\frac23\right)^2\left(r+\frac13\right).
$$

Direct expansion yields

$$
\frac{9K-5(N+s+t)^3}{N^3}
\leq\tau\left(-a+b\tau-C\tau^2\right),
$$

where

$$
a=\frac32+\frac{27}{2}d^2,\qquad
b=-\frac32+\frac{27}{2}kd.
$$

The quadratic discriminant is

$$
b^2-4aC
=\left(\frac{729}{4}k^2-54C\right)d^2
-\frac{81}{2}kd+\frac94-6C.
$$

It is strictly negative. To check its first coefficient, if $r\leq2/3$, then

$$
8C-27k^2=13-108r^2(1-r)^2\geq\frac{25}{4}>0.
$$

If $r\geq2/3$, put $q=1-r\in[0,1/3]$. Then

$$
8C-27k^2=13-216q^2(1-q)(1-2q)\geq5>0,
$$

because $q^2(1-2q)\leq1/27$. Thus the coefficient of $d^2$ is negative, the linear term is nonpositive, and the constant is at most $-15/4$. Since the leading coefficient $-C$ is negative, the quadratic is negative for every real argument. This proves the theorem.

## Old repeated-edge permission is not forced

The preceding theorem does not assume the old cyclic completion. For the incoming construction below, fix instead the distinct old triples of Frohmader's seed. Set $C_i=\{T_i,B_i\}$, with indices modulo three. Include the distinct triples with one old label in each column, and the distinct triples $T_iB_ic$ for $c\in C_{i+1}$. The exceptional vertex $x$ has exactly the nine distinct-old-pair links $xT_iB_j$. This is the source seed identified in the [accepted literature note](construction-literature-continuation.md); the repeated-label modifications below are new deductions.

For an old label $a\in C_i$, let $a^*$ denote its column mate. Write $R_{ab}=[aab]$, $I=\{a:xaa\}$ and $O=\{a:xxa\}$. The full repeated-label closure is:

* Each old outgoing neighborhood $N^+(a)$ lies in $C_{i+1}$, or in $\{a^*,p\}$ for one $p\in C_{i-1}$.
* No reciprocal old arcs are present.
* If $a\in I$, every member of $N^+(a)$ lies in the same row as $a$.
* The set $O$ lies in one row and is disjoint from $I$.

These conditions are necessary and sufficient. The fixed old link of $a$ is the complete bipartite graph between $C_{i+1}$ and $\{a^*\}\cup C_{i-1}$, together with the pair within $C_{i-1}$. Its maximal independent sets are exactly $C_{i+1}$ and the two sets $\{a^*,p\}$. The four-multisets $aabc$ therefore give the outgoing-neighborhood condition, while $aabb$ forbids reciprocity. The multisets $xaab$, $xxab$, and $xxaa$ give the new-label conditions. Four distinct labels containing $x$ are safe by its bipartite link, and constant-face cases are already omitted.

Thus a reverse old repeat can be legal. Omitting all old repeats and all outgoing repeats also permits all six incoming edges. The cyclic completion is a choice, not a consequence of the fixed distinct triples.

## A concrete incoming exchange

Start with the full cyclic old template: retain every old distinct triple just specified and every $aab$ with $a\in C_i$, $b\in C_{i+1}$. Choose any incoming set $I$. For each $a\in I$, delete exactly the repeat $aab$ whose target $b$ is in the opposite row in $C_{i+1}$, retain the same-row successor repeat, and add $xaa$. Include $xxa$ for any single-row set $O$ disjoint from $I$. Keep all nine $xT_iB_j$, and omit $xxx$. Every unlisted triple is absent.

This is legal by the complete closure above. Let $w_a$ be old weights, $s=w_x$, $A_i=w(T_i)+w(B_i)$, and let $q_a$ be the weight of the opposite-row successor of $a$. Then its exact numerator is

$$
K=K_{\rm cyc}+6sUV
+3\sum_{a\in I}w_a^2(s-q_a)+3s^2W(O),
$$

where

$$
K_{\rm cyc}=6A_0A_1A_2+3\sum_i A_i^2A_{i+1}.
$$

For fixed weights, outgoing support may be saturated in its chosen row except at incoming labels. The exact attainable maximum over $I,O$ in this family is therefore

$$
K_{\rm cyc}+6sUV+
3\max_{R\in\{T,B\}}
\left\{
s^2W(R)+\sum_a
\left[w_a^2(s-q_a)-s^2w_a\mathbf1_{a\in R}\right]_+
\right\}.
$$

This is an equality, not an upper relaxation: choose every positive incoming alternative independently and choose $O=R\setminus I$. For a positive-weight old label, incoming outside the outgoing row is profitable exactly when $s>q_a$. Inside that row it requires $w_a(s-q_a)>s^2$, and hence $q_a<w_a/4$. No gain in the total density follows from a single positive alternative; the cost of inserting $x$ still has to be paid.

## Incoming support must occupy every column

**Theorem.** The concrete incoming family cannot improve $5/9$ if its incoming support misses an old column. More sharply, an improving choice in the exact optimizing formula must have a strictly beneficial incoming alternative in each of the three columns.

If $s=0$ or an old label has zero weight, the six-label premise applies immediately. Otherwise saturate outgoing support within a chosen row. Remove every incoming alternative with nonpositive marginal contribution, restoring its deleted old repeat and, when applicable, its outgoing edge. This does not decrease $K$. Every retained incoming label now satisfies $s>q_a$. If none remain, the accepted one-label obstruction applies.

Otherwise suppose an empty incoming column $i$ precedes an occupied column $j=i+1$. Put $t_i=w(T_i)$, $b_i=w(B_i)$ and transfer weights by

$$
(t_i,b_i,t_j,b_j)
\longmapsto
(t_i+\varepsilon,b_i-\varepsilon,t_j-\varepsilon,b_j+\varepsilon),
$$

with

$$
-\min(t_i,b_j)\leq\varepsilon\leq\min(b_i,t_j).
$$

Every column mass, both row masses, $s$, and total mass stay fixed. Hence $K_{\rm cyc}$ and $6sUV$ stay fixed. Outgoing terms are linear. Column $i$ has no incoming contribution. Incoming terms in the third column are linear, because only their target masses vary. The remaining contribution is quadratic with coefficient

$$
3\alpha_j,\qquad
\alpha_j=
\mathbf1_{T_j\in I}(s-b_{j+1})
+\mathbf1_{B_j\in I}(s-t_{j+1})>0.
$$

The coefficient uses target masses in the fixed third column. Thus this is a convex quadratic throughout the feasible interval, even if some marginal choices cease to be optimal away from the original weights. An endpoint has at least the original numerator and at most six positive labels. The fixed template remains legal at that endpoint, so the accepted six-label theorem bounds its density by $5/9$.

Every nonempty proper set of occupied columns has an empty-to-occupied transition. This excludes all incoming supports confined to one or two columns, including every one-edge and two-edge incoming modification, for arbitrary unequal weights.

## A further weight restriction

For any $a\in C_i\setminus(I\cup O)$ in the incoming family, transfer weight between $a$ and $x$ while holding their sum fixed. Neither $xaa$ nor $xxa$ is present, so the numerator is quadratic in this transfer. Its quadratic coefficient is exactly

$$
3\left[A_{i+1}+W(O)-2W_{\rm opp(a)}\right],
$$

where $W_{\rm opp(a)}$ is the total mass of the opposite row. The contributing quadratic terms are $3w_a^2A_{i+1}$, $6sw_aW_{\rm opp(a)}$, and $3s^2W(O)$; all their coefficient masses remain fixed along the transfer. If the displayed coefficient is nonnegative, an endpoint dominates and has at most six labels. Therefore any improving weights must satisfy

$$
A_{i+1}+W(O)<2W_{\rm opp(a)}
\quad\text{for every }a\notin I\cup O.
$$

For example, in the branch $I\subseteq B$, $O=T$, each nonincoming $B_i$ requires $A_{i+1}<U$. If $U\leq\min_i A_i$, that branch requires all three $B_i$ to be incoming. This condition supplements the occupied-column theorem; it is not a global solution of the remaining weighted optimization.

As a separate check, if all six old weights equal $1$, the exact optimized numerator is

$$
K=120+54s+9s^2+9(s-1)_+.
$$

Consequently

$$
9K-5(6+s)^3=-54s-9s^2-5s^3+81(s-1)_+<0
\qquad(s>0).
$$

For $s\leq1$ every displayed nonzero term is negative. For $s\geq1$, the margin starts at $-68$ and has derivative $27-18s-15s^2<0$.

## Remaining construction question

Two-label cooperation with the fixed complete cross-row links needs incoming repeated-label edges, a changed link, or a departure from the other explicit hypotheses. Arbitrary old-repeat changes alone do not suffice in the no-incoming model proved above.

The exact incoming family is a different legal mechanism. Any surviving weighted candidate must have beneficial incoming alternatives in all three columns and satisfy the additional merge restrictions; equal old weights are excluded. The optimization over these remaining unequal weights is not settled here. Broader old-repeat choices from the full closure, and two-label cooperation that includes incoming edges, are also open. No counterexample certificate has been produced.
