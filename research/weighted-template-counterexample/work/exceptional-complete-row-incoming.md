# Complete-row incoming seed with arbitrary old repeats

## Result and scope

Fix the distinct triples of the exceptional seven-label seed and require incoming repeats at every bottom label and outgoing repeats at every top label. The old repeated-label permissions are arbitrary subject to full legality. At fixed nonnegative weights, their exact optimal numerator is the explicit maximum in (6) below. It requires two bottom cycle choices and eighteen top state profiles; each value is attained by a legal template. The remaining inserted mass has the exact one-variable test (9).

This is a construction reduction, not a density exclusion or a counterexample. It permits old reverse repeats excluded by the cyclic deletion family in [the preceding incoming construction](exceptional-seed-cooperation.md). A concrete control attains a larger numerator than that cyclic choice, while remaining below the desired threshold. All deductions here are by hand, with no mathematical execution or historical replay. A separate [independent review](exceptional-complete-row-incoming-review.md) checks the full reduction and control.

The complete repeated-label closure in the preceding note is a direct premise. The [six-label theorem](six-label-complete.md) and its [review](six-label-complete-review.md) supply the bound on the old numerator used only in the final inserted-mass test. Both six-label documents were read in full; their finite evidence was not replayed.

## Fixed distinct edge and repeated permission

Indices are modulo three. The old labels are $T_i,B_i$, with column $C_i=\{T_i,B_i\}$, and the new label is $x$. The distinct old edges are every triple with one label in each column and every $T_iB_ic$ with $c\in C_{i+1}$. The distinct edges containing $x$ are exactly the nine triples $xT_iB_j$.

Require every $xB_iB_i$ and $xxT_i$. Omit every $xT_iT_i$, $xxB_i$, and constant triple. Thus the incoming set is exactly $I=B$ and the outgoing set is exactly $O=T$. Only the old repeats $aab$, with distinct old labels $a,b$, remain to be chosen. Write $a\to b$ for such a repeat.

For an old label $a\in C_i$, with column mate $a^*$, the retained exact closure says

\[
N^+(a)\subseteq C_{i+1}
\quad\text{or}\quad
N^+(a)\subseteq\{a^*,p\},\qquad p\in C_{i-1},
\tag{1}
\]

and forbids reciprocal old arcs. In addition, every old target of an incoming label must be in its own row. The required $O=T$ is a single row disjoint from $I=B$, so it already satisfies the remaining new-label conditions.

Consequently a bottom label has at most one old target, chosen from the other two bottom labels. Top neighborhoods have the possibilities in (1), with no extra incoming restriction. There are no reciprocal constraints between the choices of the two rows: every bottom old target is bottom, whereas a top-to-bottom arc has no reverse. Reciprocity within each row is the only coupling that remains.

For completeness, the old distinct link of $a$ is the complete join between $C_{i+1}$ and $\{a^*\}\cup C_{i-1}$, together with the pair within $C_{i-1}$. Its independent sets give (1). The multisets $aabc$ test those sets, $aabb$ forbids reciprocity, $xaab$ restricts incoming targets to their row, $xxab$ restricts outgoing support to a row, and $xxaa$ separates incoming and outgoing. Cases with a constant face are already safe. Four distinct labels use the fixed legal seed. These conditions are both necessary and sufficient for the full repeated-label template, not just for its distinct restriction.

## Exact bottom optimizer

Write $t_i=w(T_i)$, $b_i=w(B_i)$, $s=w(x)$, and

\[
U=\sum_i t_i,\qquad V=\sum_i b_i,\qquad N=U+V,\qquad A_i=t_i+b_i.
\]

At fixed bottom weights the old bottom contribution, before its coefficient three, is maximized by one of the two directed three-cycles:

\[
\Phi_B(b)=\max\left\{\sum_i b_i^2b_{i+1},\ \sum_i b_i^2b_{i-1}\right\}.
\tag{2}
\]

Indeed, a legal bottom digraph has outdegree at most one and no reciprocal pair. It can be extended without reducing its nonnegative-weight score until it is either a directed three-cycle or a two-edge inward star. A two-edge directed path can be completed to a cycle, so it is not a further maximal case.

For a star of center weight $c$ and leaf weights $a\ge b\ge0$, compare its arcs $a\to c,b\to c$ with the cycle $a\to c,c\to b,b\to a$. The gain is

\[
b^2(a-c)+bc^2
=b\left[\left(c-\frac b2\right)^2+ab-\frac{b^2}{4}\right]\ge0.
\tag{3}
\]

It is positive when all weights are positive, since $ab\ge b^2$. Thus every star is dominated by a cycle. The same weak comparison covers zero weights. These cycle choices never affect top feasibility.

## Exact top optimizer

If $T_i$ has no top target, its best bottom-target mass is

\[
c_i=\max\{b_i+b_{i-1},\ b_{i+1}\}.
\]

Both alternatives are legal: they are respectively the mate and predecessor-bottom pair, or the successor-bottom singleton. If $T_i$ has a top target, it is either $T_{i+1}$ or $T_{i-1}$. Its complete permissible neighborhood is then respectively $\{T_{i+1},B_{i+1}\}$ or $\{T_{i-1},B_i\}$. Adding the indicated bottom target cannot create a reciprocal arc, so these saturations never reduce the optimum.

Define states $0,+,-$ and their target masses by

\[
\ell_i(0)=c_i,\qquad
\ell_i(+)=t_{i+1}+b_{i+1},\qquad
\ell_i(-)=t_{i-1}+b_i.
\tag{4}
\]

The state $0$ chooses an attaining bottom alternative in $c_i$. Ties can be resolved either way. The only incompatible successive states are $\sigma_i=+$ and $\sigma_{i+1}=-$, because they select the reciprocal pair $T_i\to T_{i+1}\to T_i$. Thus put

\[
\begin{aligned}
\mathcal S&=\{\sigma\in\{0,+,-\}^3:\text{ no successive }(+,-)\},\\
\Phi_T(t,b)&=\max_{\sigma\in\mathcal S}\sum_i t_i^2\ell_i(\sigma_i).
\end{aligned}
\tag{5}
\]

There are exactly eighteen profiles. With zero minus states there are eight choices. With one minus state its predecessor must be zero, giving six choices. With two minus states the remaining state must be zero, giving three choices. Three minus states give the final choice. This is a hand count of the complete state set, not a sampled catalogue.

Every permissible top neighborhood is dominated by one of these states without changing its top target. Conversely, every profile in $\mathcal S$ with its chosen bottom alternatives is legal and has the asserted score. Therefore (5) is exact. In particular, a singleton successor-bottom state must not be discarded: reciprocity may block its otherwise attractive successor-top augmentation. Requiring every top source to have two old targets would be an unjustified restriction.

## Attained complete numerator

The distinct old contribution is

\[
K_D=6A_0A_1A_2+6\sum_i t_ib_iA_{i+1}.
\]

The exact maximum over every legal old repeated-edge choice in the specified $I=B,O=T$ family is

\[
K_{\max}(t,b,s)
=K_D+3\Phi_B(b)+3\Phi_T(t,b)
+6sUV+3s\sum_i b_i^2+3s^2U.
\tag{6}
\]

Choose an attaining bottom cycle and top profile independently, then add the fixed incoming and outgoing edges. Section (1)'s full multiset conditions prove legality. The choices attain every term in (6) simultaneously. Thus this is an equality over actual templates, rather than a relaxation that optimizes incompatible permissions separately.

The two bottom directions and eighteen top profiles give thirty-six combinations of the displayed scores. The local maximum inside $c_i$ still chooses an actual neighborhood according to the old weights; the statement is not that thirty-six fixed templates suffice independently of those choices. In particular, the old permission optimization is independent of $s$, once $I=B$ and $O=T$ have been fixed.

## A genuine gain from changing old permissions

Take

\[
(t_0,t_1,t_2)=(1,1,1),\qquad
(b_0,b_1,b_2)=(3,1,2),\qquad s=4.
\]

The forward and reverse bottom scores are $23$ and $25$, so choose the reverse cycle. The individually best top scores are $5,4,4$, attained simultaneously by profile $(0,0,+)$. Their neighborhoods are

\[
N^+(T_0)=\{B_0,B_2\},\quad
N^+(T_1)=\{B_1,B_0\},\quad
N^+(T_2)=\{T_0,B_0\}.
\tag{7}
\]

The bottom arcs are $B_0\to B_2$, $B_1\to B_0$, and $B_2\to B_1$. Together with all fixed distinct, incoming, and outgoing permissions, this is a complete legal object. Since each top score is individually maximal and the profile is compatible, the old permission optimum here is exactly $\Phi_T=13$, $\Phi_B=25$.

Here $(A_0,A_1,A_2)=(4,2,3)$, $K_D=246$, and the six terms in (6) are $246,75,39,432,168,144$. Hence $K_{\max}=1104$ and $Q=N+s=13$. The canonical cyclic incoming deletion choice has $K=1086$ at the same weights, so the old permission change gains $18$ in numerator. Nevertheless,

\[
9K_{\max}-5Q^3=9936-10985=-1049<0.
\]

This control demonstrates a real permitted improvement over the cyclic completion. It supplies no strict asymptotic density improvement over $5/9$.

## Exact remaining inserted-mass test

Fix nonnegative old weights with $N>0$, and set

\[
\begin{aligned}
K_*&=K_D+3\Phi_B+3\Phi_T, &\Delta&=5N^3-9K_*\ge0,\\
a&=15N^2-54UV-27\sum_i b_i^2, &b&=15N-27U.
\end{aligned}
\]

The inequality for $\Delta$ uses the accepted six-label theorem, since the old restriction attaining $K_*$ is legal. It imposes no additional assumption on the old repeats. Expanding (6) gives the exact deficit

\[
5(N+s)^3-9K_{\max}(t,b,s)=\Delta+as+bs^2+5s^3.
\tag{8}
\]

If $R=b^2-15a>0$, put $r=(-b+\sqrt R)/15$. Some positive inserted mass improves if and only if

\[
R>0,\qquad r>0,\qquad \Delta<r^2(b+10r).
\tag{9}
\]

When the first inequality fails, $r$ is not needed and improvement is impossible. To prove the test, the derivative of (8) is $a+2bs+15s^2$. A negative value of (8) on the positive half-line, starting from $\Delta\ge0$ and tending to infinity, requires a positive local minimum. Such a minimum exists only at the larger derivative root $r$ under the first two conditions of (9). The other root is a local maximum. At $r$, use $a=-2br-15r^2$ to obtain the minimum value $\Delta-br^2-10r^3$. Its negativity is exactly the last condition. If $R=0$, the derivative is a nonnegative square and no negative minimum occurs.

For rational old weights the old permissions chosen by (2) and (5) are exact. A strict successful test would also permit a nearby positive rational $s$ by continuity, after which all density and multiset data could be checked exactly. No old weights satisfying (9) have been obtained here.

## Next construction question

The cyclic incoming exchange is a strict subset of this arbitrary-old-repeat family. Its boundary does not justify fixing the old cyclic permissions during a new search. Equations (2), (5), and (9) eliminate those Boolean choices and the one-dimensional inserted-mass search without restricting the remaining old weights. They provide a concrete route for looking for an actual strict-density construction or a continuous bound on this larger family.

Other incoming supports, altered distinct links, and more than one new label remain outside this reduction. The full ordinary tetrahedron counterexample objective is unresolved, and the best actual verified limiting density remains $5/9$.
