# Two outgoing labels from a clone link

## Result

Retain the twelve-label RBRB seed, with every old edge and positive homogeneous row masses. Let both new old-pair links be arbitrary sublinks of the clone link of the top red cell in column zero. Every actual legal two-label extension with outgoing weighted masses \(D_x,D_y\le S\) has density strictly below \(5/9\), at all positive new masses. Here \(S\) is the sum of the four row masses. The mixed link and the possible new-only edge are arbitrary subject to full multiset legality.

This includes a concrete family retaining outgoing edges: each new label may keep any subset of its natural clone outgoing set, the whole of column two, whose mass is \(S\). Arbitrary deletion of old-pair edges and arbitrary legal mixed edges enabled by those deletions are allowed. The result also permits outgoing sets outside column two whenever their weighted masses obey the same bounds.

The new step beyond the [omitted-outgoing theorem](row-two-label-low-score.md) is a literal deletion cost:

\[
\delta_x\ge(D_x-S)_+^2,\qquad
\delta_y\ge(D_y-S)_+^2,\qquad
\delta_x+\delta_y\ge(T-S)_+^2.
\tag{1}
\]

The mixed support cannot acquire large mass without losing enough old-pair score to defeat its interaction term. The closure above uses the third inequality, while the first two remain necessary conditions for outgoing sets larger than \(S\).

No improving actual pattern was obtained. The arbitrary outgoing case with \(D_x>S\) or \(D_y>S\), other clone images, and other structured old-pair links remain unresolved by this note. The ordinary asymptotic counterexample objective remains open, with best actual density \(5/9\). This was a bounded hand and source audit; no mathematical program, import, AST evaluation, enumeration, native solver, proof checker, or receiver execution was allocated or run. The [independent full review](row-two-label-outgoing-review.md) records the final check.

## Exact setting

Write \((r,c)\) for the old cell in row \(r\in\{0,1,2,3\}\), column \(c\in\mathbb Z/3\mathbb Z\). The physical row colors are red, blue, red, blue from top to bottom. Every cell of row \(r\) has mass \(w_{(r,c)}=z_r>0\). Thus

\[
S=\sum_r z_r,\qquad Q_0=3S,\qquad K_0=15S^3.
\]

Let \(v=(0,0)\), and let \(G\) be its clone old-pair link:

\[
G_{ij}=\mathbf 1_{vij\text{ is an old edge}}.
\]

All pair relations here include loops. The exact old relation is the retained `present()` predicate in the [row-link source](row-link-model.py). The [previous hand argument](row-two-label-low-score.md) gives \(W_G=5S^2\) for every homogeneous row-mass vector.

For \(j=x,y\), choose an old-pair sublink \(L_j\subseteq G\). Define its ordered pair score and deletion cost by

\[
W_j=\sum_{i,k\text{ old}}w_iw_k(L_j)_{ik},\qquad
\delta_j=5S^2-W_j
        =\sum_{i,k\text{ old}}w_iw_k\bigl(G_{ik}-(L_j)_{ik}\bigr)\ge0.
\]

An ordinary unordered pair has coefficient two in this sum; a loop has coefficient one. Put

\[
R_x=\{i:xxi\in E\},\quad R_y=\{i:yyi\in E\},\quad
C=\{i:xyi\in E\},
\]

and write \(D_x=w(R_x)\), \(D_y=w(R_y)\), \(T=w(C)\). These are actual subset masses, so each lies between zero and \(3S\). Let \(p=\mathbf1_{xxy\in E}\), \(q=\mathbf1_{xyy\in E}\). Full multiset legality forbids \(xxx,yyy\) and gives \(p+q\le1\).

## Top clone geometry

The following complete pair table follows directly from the old predicate. For two cells in the same column, the upper row is the smaller row index, including the coincident-row case for a loop.

| Location of the old pair | Membership in \(G\) |
| --- | --- |
| Columns zero and one | Always absent |
| Columns zero and two | Always present |
| Columns one and two | Always present |
| Both in column zero | Present exactly when the upper old row is blue |
| Both in column one | Present exactly when the upper old row is red |
| Both in column two | Always absent |

For pairs in columns one and two, the triple with \(v\) uses all three columns and is present. For a zero/one pair, the repeated column zero has the top red cell and the singleton lies one step to its right, so the triple is absent. For a zero/two pair, the singleton lies to the left of the repeated top-red column; the last excluded pattern cannot occur because the lower two positions occupy different columns whenever its color condition could hold.

A pair in column zero gives a one-column triple whose top color is red, so its second color must be blue. For a pair in column one, the red-upper case is permitted and the blue-upper case is excluded by its left singleton. For a pair in column two, a red upper color excludes its right singleton; a blue upper color instead triggers the final excluded pattern, with \(v\) highest and the bottom two positions both in column two. This also proves the loop cases.

Consequently \(G\) is the complete join of column two and the other two columns. Column two is independent and loop-free. There are no zero/one pairs; the two remaining within-column relations have complementary upper-color rules. This description is specific to the chosen top clone. No permutation symmetry between arbitrary clone images is assumed.

## Induced score costs excess mass

For any subset \(U\) of old labels, let

\[
g(U)=\sum_{i,k\in U}w_iw_kG_{ik}.
\]

We claim

\[
g(U)\ge\bigl(w(U)-S\bigr)_+^2,
\qquad h_+=\max(h,0).
\tag{2}
\]

Let \(\alpha\) be the mass of the selected cells in columns zero and one, and \(\gamma\) the selected column-two mass. Then \(0\le\alpha\le2S\), \(0\le\gamma\le S\), and \(w(U)=\alpha+\gamma\). Let \(d\) be the sum of row masses for rows in which both zero/one cells are selected, and let \(n\) be the sum for rows in which neither is selected. Counting the selected zero/one cells by row gives

\[
\alpha-S=d-n,\qquad d\ge(\alpha-S)_+.
\]

Each doubled row contributes exactly one selected loop to \(g(U)\). Each pair of doubled rows contributes exactly one selected same-column ordinary pair: the upper row's color selects column zero or column one. These contributions have total ordered weight \(d^2\). All other within-column contributions are nonnegative. The complete join contributes \(2\alpha\gamma\). Therefore

\[
g(U)\ge2\alpha\gamma+(\alpha-S)_+^2.
\tag{3}
\]

If \(\alpha+\gamma\le S\), (2) is immediate. If \(\alpha\ge S\), subtracting \((\alpha+\gamma-S)^2\) from the right side of (3) gives \(2S\gamma-\gamma^2\ge0\). In the remaining case \(\alpha<S<\alpha+\gamma\), the positive number \(\alpha+\gamma-S\) is at most both \(\alpha\) and \(\gamma\). Its square is therefore at most \(\alpha\gamma\), which is at most the right side of (3). This proves (2) for every subset without enumeration.

## Literal restriction on outgoing and mixed support

For \(i\in R_x\), legality of \(xxii\) forces \((L_x)_{ii}=0\). For distinct \(i,k\in R_x\), legality of \(xxik\) forces \((L_x)_{ik}=0\). Thus \(L_x\) vanishes on the entire ordered square \(R_x\times R_x\), and

\[
\delta_x\ge g(R_x).
\]

The same argument gives \(\delta_y\ge g(R_y)\). For \(i,k\in C\), including \(i=k\), legality of \(xyik\) prevents \((L_x)_{ik}\) and \((L_y)_{ik}\) from both being one. Every selected \(G\)-pair inside \(C\) is therefore deleted from at least one sublink. Summing with its correct ordered coefficient gives

\[
\delta_x+\delta_y\ge g(C).
\]

Combining these facts with (2) proves all three inequalities (1). The common containing graph \(G\) is essential to the mixed deletion-cost argument.

Two additional necessary restrictions can be retained without claiming sufficiency. If \(p=1\), the multiset \(xxyi\) forces \(R_x\cap C=\varnothing\). Consequently

\[
D_x+T\le3S,\qquad
\delta_x+\delta_y\ge g(R_x)+g(C)
\ge(D_x-S)_+^2+(T-S)_+^2.
\tag{4}
\]

The two induced scores use disjoint pair positions, so their deletion costs do not overlap. If \(q=1\), the exchanged statement holds with \(R_y,D_y\). These filters do not determine full legality or produce a feasible coefficient vector.

## Closure with outgoing masses at most one column

Assume now \(D_x,D_y\le S\). Let the new masses be \(a=\theta t\), \(b=(1-\theta)t\), with \(t>0\), \(0<\theta<1\). The exact decomposition from the previous note is

\[
F:=9K-5Q^3=t\bigl[-27\delta_\theta+H_\theta t-G_\theta t^2\bigr],
\]

where

\[
\begin{aligned}
\delta_\theta&=\theta\delta_x+(1-\theta)\delta_y,\\
H_\theta&=27\bigl[D_x\theta^2+D_y(1-\theta)^2
                    +2T\theta(1-\theta)\bigr]-45S,\\
G_\theta&=5-27\bigl[p\theta^2(1-\theta)
                    +q\theta(1-\theta)^2\bigr],
\qquad 1\le G_\theta\le5.
\end{aligned}
\tag{5}
\]

If \(H_\theta\le0\), (5) is strictly negative. Suppose instead that \(H_\theta>0\), and put

\[
u=\theta(1-\theta),\qquad m=\min(\theta,1-\theta),\qquad \Delta=T-S.
\]

The outgoing mass assumptions give

\[
0<H_\theta\le-18S+54u\Delta.
\tag{6}
\]

It follows that \(\Delta>0\). Since \(T\le3S\), we also have \(\Delta\le2S\); (6) then forces \(u>1/6\). On the other hand, \(u=m(1-m)\), and \(m\le1/5\) would give \(u\le4/25<1/6\). Thus

\[
m>\frac15.
\]

Using \(S\ge\Delta/2\) and \(u\le1/4\) in (6), we obtain

\[
H_\theta\le(54u-9)\Delta\le\frac92\Delta.
\]

The mixed deletion-cost bound gives

\[
\delta_\theta\ge m(\delta_x+\delta_y)
\ge m\Delta^2>\frac15\Delta^2.
\]

Consequently

\[
H_\theta^2\le\frac{81}{4}\Delta^2
<\frac{405}{4}\delta_\theta
<108\delta_\theta G_\theta.
\tag{7}
\]

This is the strict reverse of the necessary improvement inequality. The bracket in (5) is a quadratic with negative leading coefficient and negative discriminant, hence is strictly negative for every \(t>0\). Together with the \(H_\theta\le0\) case, this proves \(F<0\) for all positive new masses, including every legal new-only choice.

Each individual restriction is also globally nonimproving at the same old masses: \(\delta_j\ge0\) and \(27D_j-45S\le-18S\) make its exact one-label margin strictly negative at every positive new mass. Thus the result directly closes cooperation in this restricted family, rather than excluding only a positive initial derivative.

## Actual family and remaining gap

The natural outgoing set of the top clone is exactly column two, as follows by applying the pair table to \(G_{vi}\). Retaining any subset of it therefore satisfies the theorem for all positive homogeneous row masses.

A fully specified legal control is the complete pullback of the old seed under the map sending both \(x,y\) to \(v\) and fixing every old label. It has \(L_x=L_y=G\), \(R_x=R_y=C\) equal to column two, and \(p=q=0\). Every four-label multiset maps to an old multiset with an absent face, so the pullback is legal. Its exact margin is

\[
F=-18S(a+b)^2-5(a+b)^3<0.
\]

Deleting old-pair edges preserves legality before any additions are made. The theorem covers every subsequent legal mixed choice and every legal outgoing choice with \(D_x,D_y\le S\); it does not assume that arbitrary additions are legal. This gives a nonempty, explicitly defined family with outgoing edges retained, while allowing low-scoring sublinks and new interactions enabled by deletion.

For a cooperative improvement from two sublinks of this top clone, at least one outgoing weighted mass must exceed \(S\). Such a pattern must pay the deletion costs (1), and when applicable (4), while satisfying the previous note's exact paired criterion and both global one-label tests. No pattern satisfying all those requirements has been specified here. The present argument does not justify a native pilot or a general exclusion of outgoing extensions.

## Provenance

The proof uses the literal row predicate, the homogeneous equality identity and clone score, and the exact paired polynomial. No historical finite solver exclusion is a mathematical premise. The old records are unchanged.

| Retained file | SHA-256 |
| --- | --- |
| [Entry](../ENTRY.md) | `12827446f6d9bb6c137a4ce3d6745de11111122b5f2830bd7a99eb9c100aebd1` |
| [Literal row source](row-link-model.py) | `2dd57647be2d0d5909e3b57ceb612ecda25eea78606e3fd2042702eef1762a17` |
| [Literal paired source](paired-link-model.py) | `23a196073166656cb9a578af7dafd2a4577b14f50085b0e0f05865d8c90349ad` |
| [Prior exact two-label note](row-two-label-low-score.md) | `f5c533c61bc31e94b639826e47775afd04b978c6d85ecff437f34cafafcf5dbf` |
| [Prior independent review](row-two-label-low-score-review.md) | `de9e36a2d114d2afc156d0c1af3c76a03a8fcc58e87ab506b922f637ad7fa6e9` |
