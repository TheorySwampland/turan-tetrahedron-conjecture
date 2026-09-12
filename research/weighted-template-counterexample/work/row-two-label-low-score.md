# Two labels below the boundary score

## Status

Two new labels cannot cooperate to improve the fixed RBRB equality seed when both old-pair links are nonimproving at the chosen homogeneous row masses and every edge containing two equal new labels and one old label is omitted. This holds for arbitrary positive and unequal new masses, every legal mixed old/new link, and every legal new-only edge. It applies beyond the unit-score-80 boundary treated in the [earlier paired result](../output/paired-link-report.md).

In particular, deleting arbitrary old-pair edges from two clone links produces a family with scores at most 80 at unit masses that is closed by this argument for every positive homogeneous row-mass vector. Each score is strictly below 80 when its own sublink has a nonempty deletion. The clones may have different images. The mixed old/new link may be any legal choice, including edges enabled by the deletions.

When repeated-new-label/old-label edges are allowed, an exact coefficient criterion below identifies what a fixed actual extension must satisfy. It does not supply an actual improving extension. The [current canonical report](../output/row-zero-boundary-report.md) remains unchanged: the best actual density is \(5/9\), and the broader arbitrary-row-mass problem remains open.

Lacia derived this note by hand and source inspection. No mathematical program, import, enumeration, native solver, proof checker, or literal-receiver execution was allocated or run for this task. The [independent review](row-two-label-low-score-review.md) records a full hand check of the final note.

## Literal setting and exact score

Retain the old twelve-label seed defined by `present()` in the [row-link source](row-link-model.py), with physical row colors RBRB. Give every old cell in row \(r\) mass \(z_r>0\), and write

\[
S=\sum_{r=0}^3 z_r,\qquad Q_0=3S,\qquad K_0=15S^3.
\]

The last identity is the retained homogeneous equality identity in the [row-mass note](row-mass-mechanism.md). The ordered numerator \(K\) counts an allowed unordered triple of three different labels with coefficient six and an allowed triple with exactly two equal labels with coefficient three. Write \(w_i=z_r\) for an old label in row \(r\).

Add two labels \(x,y\) of masses \(a,b>0\). Start with an actual legal template, meaning that every four-label multiset has an absent triple face. For its old-pair links define

\[
L^x_{ij}=\mathbf 1_{ijx\in E},\qquad
L^y_{ij}=\mathbf 1_{ijy\in E},\qquad
W_x=\sum_{i,j\text{ old}}w_iw_jL^x_{ij},\qquad
W_y=\sum_{i,j\text{ old}}w_iw_jL^y_{ij}.
\]

Thus an old loop contributes once to \(W_x\), and an ordinary old pair contributes twice. Set

\[
\begin{aligned}
\delta_x&=5S^2-W_x,&\delta_y&=5S^2-W_y,\\
D_x&=\sum_{i:\,xxi\in E}w_i,&D_y&=\sum_{i:\,yyi\in E}w_i,\\
T&=\sum_{i:\,xyi\in E}w_i,&t&=a+b.
\end{aligned}
\]

These are weighted sums, not unit counts. In particular \(0\le T\le3S\). Let \(p=\mathbf 1_{xxy\in E}\) and \(q=\mathbf 1_{xyy\in E}\). Legality of \(xxxx\) and \(yyyy\) excludes \(xxx\) and \(yyy\); legality of \(xxyy\) gives \(p+q\le1\).

For clarity, the mixed old/new legality includes repeated old labels. For an ordinary old pair \(i\ne j\), selecting both \(xyi\) and \(xyj\) forbids selecting both \(ijx\) and \(ijy\). For \(i=j\), selecting \(xyi\) forbids selecting both \(iix\) and \(iiy\). These are the clauses in the retained [paired-link model](paired-link-model.py). The argument below begins with a fully legal template and only uses consequences of legality; it does not assume that arbitrary choices of the displayed weighted sums are jointly realizable.

Partitioning triples by their new-label multiplicities gives the exact identities

\[
\begin{aligned}
Q&=3S+a+b,\\
K&=15S^3+3aW_x+3bW_y
       +3a^2D_x+3b^2D_y+6abT+3pa^2b+3qab^2,\\
F:=9K-5Q^3
  &=-27(a\delta_x+b\delta_y)
    +(27D_x-45S)a^2+(27D_y-45S)b^2\\
  &\qquad +(54T-90S)ab
    -5(a+b)^3+27(pa^2b+qab^2).
\end{aligned}
\tag{1}
\]

No distinct-label approximation is used in (1).

## No cooperation without outgoing repeated edges

Assume

\[
D_x=D_y=0,\qquad \delta_x\ge0,\qquad\delta_y\ge0.
\tag{2}
\]

The deficit assumptions are imposed at the particular old row masses \(z\). They are not consequences of a link having unit score below 80.

The quadratic contribution in (1) is bounded using only total old mass and \(ab\le t^2/4\):

\[
-45St^2+54Tab
\le-45St^2+162Sab
\le-\frac92St^2.
\tag{3}
\]

Since at most one mixed new-only edge is present, its cubic contribution is at most \(4t^3\). Indeed,

\[
4(a+b)^3-27a^2b=(a-2b)^2(4a+b)\ge0,
\]

and exchanging \(a,b\) gives the other case. Substitution in (1) proves

\[
F\le-27(a\delta_x+b\delta_y)-\frac92St^2-t^3<0.
\tag{4}
\]

Thus every extension satisfying (2) has density strictly below \(5/9\). The bound allows the mixed support to have its full possible old mass \(3S\), even when the literal clauses would permit less; this only enlarges the upper bound.

Equivalently, an actual two-label improvement with \(D_x=D_y=0\) forces \(W_x>5S^2\) or \(W_y>5S^2\) at the same old masses. That old-pair link alone already improves with a sufficiently small positive new mass: for the \(x\)-link, its one-label margin is

\[
27a(W_x-5S^2)-45Sa^2-5a^3.
\]

For rational old masses, sufficiently small rational \(a\) and denominator clearing yield an exact finite weighted template. If the original old masses are real, strict inequality and continuity first allow positive rational row masses. The link is legal independently of the weights. Consequently this two-label family cannot produce a construction unavailable to the one-label old-pair route. This assertion does not require the unit-score-80 finite exclusions used by the earlier paired proof.

## Deleted clone link

Fix any old label \(v\). Its full clone old-pair link is

\[
L^v_{ij}=\mathbf 1_{vij\text{ is an old edge}}.
\]

At every positive homogeneous row-mass vector,

\[
W_v=5S^2.
\tag{5}
\]

Here is a direct verification that includes loops and repeated old labels. Regard the old ordered numerator \(K_0\) as a polynomial in the twelve independently variable cell masses. Differentiation at an old cell gives

\[
\frac{\partial K_0}{\partial w_v}=3W_v.
\]

The literal seed rule is invariant under a simultaneous cyclic rotation of every column. At homogeneous row masses, the three cell partial derivatives within each row are therefore equal. Differentiating the restricted identity \(K_0(z)=15S^3\) with respect to \(z_r\) gives the sum of those three partials, namely \(45S^2\). Each cell partial is \(15S^2\), proving (5).

Now let \(L_x\) be any sublink of one full clone link and \(L_y\) any sublink of another. Every pair coefficient \(w_iw_j\) is positive, so deleting old-pair edges gives

\[
W_x\le5S^2,\qquad W_y\le5S^2
\quad\text{for every positive homogeneous }z.
\]

Each full clone has score 80 at unit old masses, since then \(S=4\). A nonempty deletion strictly lowers that unit score: deleting a loop subtracts one, and deleting an ordinary pair subtracts two. Deleting link edges preserves the individual old-triple legality constraints. Any subsequent mixed and new-only edges must still satisfy all paired multiset constraints.

It follows from (4) that every actual extension with these two sublinks and \(D_x=D_y=0\) is nonimproving for all positive old row masses and all positive new masses. This includes arbitrary legal mixed edges made possible by the deletions. No assertion is made that every low-scoring link is contained in a clone link.

## Exact criterion when outgoing edges are retained

For a fixed actual legal edge pattern and a fixed positive old row-mass vector, retain \(D_x,D_y\) in (1). Assume still that \(\delta_x,\delta_y\ge0\), and write

\[
a=\theta t,\qquad b=(1-\theta)t,\qquad 0<\theta<1.
\]

Define

\[
\begin{aligned}
\delta_\theta&=\theta\delta_x+(1-\theta)\delta_y,\\
H_\theta&=27\bigl[D_x\theta^2+D_y(1-\theta)^2
                       +2T\theta(1-\theta)\bigr]-45S,\\
G_\theta&=5-27\bigl[p\theta^2(1-\theta)
                       +q\theta(1-\theta)^2\bigr].
\end{aligned}
\]

The same new-only bound gives \(1\le G_\theta\le5\), and (1) becomes

\[
F=t\bigl[-27\delta_\theta+H_\theta t-G_\theta t^2\bigr].
\tag{6}
\]

There is some \(t>0\) with \(F>0\) at this fixed ratio if and only if

\[
H_\theta>0,
\qquad
H_\theta^2>108\delta_\theta G_\theta.
\tag{7}
\]

If \(H_\theta\le0\), the bracket in (6) is negative for every \(t>0\). Otherwise its maximum on the positive half-line occurs at \(t=H_\theta/(2G_\theta)\), with value \(H_\theta^2/(4G_\theta)-27\delta_\theta\), proving (7). When the old masses and \(\theta\) are rational, this choice is rational and gives an exact weight certificate if the inequalities hold for an actual pattern.

With outgoing edges present, nonnegative deficits only exclude a positive first derivative. They do not by themselves exclude a one-label improvement at a larger new mass. To distinguish cooperation from a one-label construction already available at the same old masses, the two one-label tests must also pass. For \(j=x,y\), set \(h_j=27D_j-45S\). Its one-label margin is

\[
s\bigl[-27\delta_j+h_js-5s^2\bigr].
\]

Under \(\delta_j\ge0\), this is nonpositive for every \(s>0\) exactly when

\[
\max(h_j,0)^2\le540\delta_j.
\tag{8}
\]

The proof is the same quadratic maximization. Thus (7), together with both conditions (8), is an exact test for improvement by a fixed actual paired pattern and ratio when neither individual restriction improves at those old masses. No legal pattern satisfying these inequalities has been produced here. In the omitted-outgoing family, (3) instead makes \(H_\theta<0\) for every ratio and closes that family outright.

## Scope and provenance

The result concerns the fixed old RBRB edge set with arbitrary positive homogeneous masses on its four rows. It closes all omitted-outgoing two-label cooperation under pointwise nonpositive individual derivatives, including the deleted-clone family with genuinely lower unit scores. It leaves actual realizability of an outgoing pattern satisfying (7) and (8) unresolved. It neither replays nor extends the historical fixed-score paired native calculation, and it does not settle insertions of three or more new labels or changes to the old edge set.

The following retained files were read as source or context; the new inequalities do not use the historical paired native exclusion as a mathematical premise.

| File | SHA-256 |
| --- | --- |
| [Entry](../ENTRY.md) | `12827446f6d9bb6c137a4ce3d6745de11111122b5f2830bd7a99eb9c100aebd1` |
| [Literal row source](row-link-model.py) | `2dd57647be2d0d5909e3b57ceb612ecda25eea78606e3fd2042702eef1762a17` |
| [Row-mass identity](row-mass-mechanism.md) | `c986ddf74433d838cd01adde98f73197ab5ab0e48254f085ab535fcd189c1afa` |
| [Literal paired source](paired-link-model.py) | `23a196073166656cb9a578af7dafd2a4577b14f50085b0e0f05865d8c90349ad` |
| [Earlier unequal-weight proof](paired-link-unequal.md) | `24dcc8c6d9f6b1929e7a99be11dfb88e3f7e0f5befc3b56661504b716c3c7680` |
| [Paired report](../output/paired-link-report.md) | `106fd8352e379cc64aca50a2ae6154d43be671b739fe0fb47aa4782796dabc87` |
| [Current canonical report](../output/row-zero-boundary-report.md) | `8b2b722d09502203d5319fbdb011426de31ddecac00e0cdf9588ce09e2ef38ad` |
