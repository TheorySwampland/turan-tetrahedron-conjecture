# Star compression

## Result

For any finite sequence of homogeneous ordered red/blue rows with the retained old-edge predicate, every legal old-pair link whose row diagonal counts all lie in `{4,5}` is non-improving for every nonnegative row-mass vector. This removes the earlier restriction to four or five rows. It uses no uniform-score bound, finite search, or positive-semidefinite decomposition.

The key is a support-reducing mass transfer. A saturated negative wedge forces a sufficiently positive coefficient between its leaves. Merging those leaf masses to one endpoint cannot increase the quadratic form. Repeating this operation reduces every potentially negative vector to a support whose negative graph is a matching, where negativity is impossible.

Lacia read the complete [entry](../ENTRY.md), the [row-pair proof](row-mass-mechanism.md), the [nonmonochromatic star proof](row-star-frontier.md), and the [monochromatic extension and seed identity](row-fifth-row.md). An independent agent checks the matrix argument and its arbitrary-row application in the [review](row-star-compression-review.md). This note is a hand proof. No mathematical program, model import, enumeration program, native solver, or proof checker was executed, and no frozen source or evidence was changed.

## Matrix lemma

Let C be a finite real symmetric matrix satisfying

\[
C_{ii}=1,\qquad C_{ij}\ge-1\quad(i\ne j),
\tag{1}
\]

and, for every three distinct indices,

\[
C_{ij}<0,\quad C_{jk}<0
\quad\Longrightarrow\quad C_{ik}\ge1.
\tag{2}
\]

Then C is copositive. The negative entries need not all equal minus one, and no bipartiteness assumption is required.

To prove the claim, suppose that `v≥0` and `vᵀCv<0`. If two positive coordinates i,k have `C_ik≥1`, transfer mass between them while keeping their sum fixed:

\[
v(t)=v+t(e_i-e_k),\qquad -v_i\le t\le v_k.
\]

The coefficient of \(t^2\) in its quadratic form is

\[
(e_i-e_k)^{\mathsf T}C(e_i-e_k)
=2(1-C_{ik})\le0.
\tag{3}
\]

Thus the quadratic is concave, including the affine case `C_ik=1`. Its value at the interior point `t=0` is at least the smaller endpoint value. At one endpoint the quadratic value is therefore still negative, while one positive coordinate has vanished. All coordinates remain nonnegative and total mass is preserved.

Repeat whenever such a pair exists. Every transfer reduces the positive support by one, so the process stops in finitely many steps. Let u be the final nonnegative vector, still with `uᵀCu<0`, and let I be its positive support. No distinct i,k in I satisfy `C_ik≥1`.

On I, join i,j by an edge when `C_ij<0`. If a vertex j had two neighbors i,k in this graph, (2) would give `C_ik≥1`, contradicting the stopping condition. Hence every connected component is a single vertex or a single edge. Terms between components have nonnegative coefficients. For an edge ij, (1) gives

\[
u_i^2+u_j^2+2C_{ij}u_iu_j
\ge(u_i-u_j)^2\ge0.
\]

The isolated coordinates contribute their squares. Therefore

\[
u^{\mathsf T}Cu
\ge\sum_{ij\text{ an edge}}(u_i-u_j)^2
+\sum_{i\text{ isolated}}u_i^2\ge0,
\tag{4}
\]

a contradiction. This proves the lemma in every finite dimension. The transfer is an argument on the mass vector of one fixed matrix; it does not modify a link or assume that row types can be permuted.

## Local row premise in arbitrary dimension

Take any finite ordered homogeneous red/blue row sequence, with three cyclic columns per row and the literal predicate from the [row-link source](row-link-model.py). The earlier seed proof establishes repeated-label legality and the exact identity

\[
Q=3S,\qquad K=15S^3=\frac59Q^3,
\qquad S=\sum_r z_r,
\tag{5}
\]

for arbitrary nonnegative homogeneous row masses, with `S>0` for density. This identity is already proved for every finite color sequence, independently of the new matrix lemma.

For a legal old-pair link, let `a_r` and `b_rs` be its diagonal and cross counts, and put `C=5J−A`. The pair proof is local to two ordered rows and covers both colors in either position. It therefore gives, without a restriction on the total number of rows,

\[
a_r\le5,\qquad a_r+b_{rs}\le10.
\tag{6}
\]

The star implication is local to three rows. After reflecting columns and exchanging colors if their top row is blue, every ordered color triple is one of `RRR`, `RRB`, `RBR`, and `RBB`. The [earlier star proof](row-star-frontier.md) treats the last three types with every possible center. The [monochromatic proof](row-fifth-row.md) treats `RRR` with every center, and reflection supplies `BBB`. Its displayed old triples use only relative row order and column/color data, so inserting other rows does not change their status. These cases exhaust every triple in every finite row sequence. Consequently

\[
a_r=a_s=a_t=4,\qquad b_{rs}=b_{st}=6
\quad\Longrightarrow\quad b_{rt}\le4
\tag{7}
\]

holds for every three distinct rows and every center s in this arbitrary-size seed.

Restrict C to any set I of rows with diagonal count four. Its diagonal entries are one. Equation (6) gives `b_rs≤6`, so every off-diagonal entry is at least minus one. Counts are integers, so each negative entry is exactly minus one and corresponds to `b_rs=6`. Equation (7) gives precisely the wedge implication (2). The matrix lemma proves copositivity of `C_I` for any finite I.

If a row has count five, (6) instead gives `C_rr=0` and `C_rs≥0` for every other row. Removing its coordinate from a nonnegative vector cannot increase the quadratic form. Delete all such coordinates; if every remaining row has count four, the preceding argument applies. This proves the stated `{4,5}` exclusion in arbitrary dimension.

## Consequence for construction

For an old-pair link L and homogeneous row masses z, its weighted score is `W(z)=zᵀAz`. The theorem gives

\[
W(z)\le5S^2
\]

whenever every row diagonal count is four or five. In the extension with a new label of positive mass t and all outgoing repeated edges `xxi` omitted, the seed identity yields

\[
9K'-5(Q')^3
=27t\bigl(W(z)-5S^2\bigr)-45St^2-5t^3<0.
\tag{8}
\]

Thus every such legal extension stays strictly below \(5/9\), for every positive new mass. This corollary changes neither old edges nor the omitted-`xxi` assumption.

More generally, an improving link on n rows must have a minimal negative support of size `k≥3`, because the pair lemma excludes supports of size one or two. No row of this support has count five, and the new theorem forces at least one count at most three. Therefore

\[
\sum_{r\in I}a_r\le4k-1,
\qquad
\sum_{r=1}^{n}a_r\le(4k-1)+5(n-k)
\le5n-4.
\tag{9}
\]

The global inequality is necessary for improvement when `n≥3`; seeds with at most two rows have no negative link direction at all. The selected-support inequality is conditional on that support being minimal negative. Neither bound is a universal legality restriction.

## Scope and remaining mechanism

The earlier four-row positive-semidefinite-plus-nonnegative construction and five-row path calculation remain valid historical proofs. The five-path lower matrix still has no such decomposition. Mass transfer bypasses that decomposition question and proves the larger arbitrary-row exclusion directly.

Increasing the number of diagonal-four rows cannot evade this obstruction. A strict improving support must contain actual lower diagonal counts, or a construction must change another assumption such as old relative cell weights, old edges, or the extension family. This theorem does not prove copositivity of supports containing counts below four and does not claim that those remaining supports are realizable or improving. The ordinary counterexample objective remains open.
