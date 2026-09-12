# Row mass deformation preflight

## Finding and scope

A boundary link with a nonconstant row gradient is a concrete constructive target outside the closed unit-weight extension theorem. Its existence remains undecided by this analytic investigation. Such a link would yield an explicit rational counterexample without a floating-point optimization. The constraints below narrow its structure; they do not prove that every boundary link has constant row gradient.

Lacia read [ENTRY.md](../ENTRY.md) in full and inspected the retained [row model](row-link-model.py), [equality argument and source review](row-link-review.md), and [single-link maximum](row-link.md). No mathematical program, model import, enumeration, native solver, or proof checker was executed. The old seed is the fixed red/blue/red/blue four-row construction with three cyclic columns. Row mass variation retains its entire edge relation.

## Row coefficient and target

Give each label in row \(r\) weight \(z_r\), and put \(S=\sum_rz_r\). The retained equality identity gives old mass \(Q_0=3S\) and old numerator \(K_0=15S^3\). It holds for positive real row masses by its polynomial identity, established from integer row expansion.

For any legal Boolean old-pair link \(L\), including old-label loops, define

\[
A_{rs}=\sum_{i\text{ in row }r}\sum_{j\text{ in row }s}L_{ij},
\qquad W(z)=z^TAz,
\qquad h_r=\sum_sA_{rs}.
\]

The matrix is symmetric. Diagonal blocks count their nonloop pairs twice, and cross-row blocks count each pair once. Consequently \(\sum_rh_r=W(\mathbf1)\). On the 78 unordered pair variables, the linear coefficients for \(h_r\) are as follows.

| Pair location | Coefficient in \(h_r\) |
| --- | ---: |
| Loop in row \(r\) | 1 |
| Nonloop pair entirely in row \(r\) | 2 |
| Pair with exactly one endpoint in row \(r\) | 1 |
| Pair entirely outside row \(r\) | 0 |

These coefficients sum to 36 for each row. Summing the four coefficient lists gives the unit link-score coefficients exactly.

Write the weighted excess as

\[
F(z)=W(z)-5S^2.
\]

At \(z=\mathbf1\) and \(W(\mathbf1)=80\),

\[
F(\mathbf1)=0,
\qquad \frac{\partial F}{\partial z_r}(\mathbf1)=2h_r-40.
\]

Thus a nonconstant row gradient gives a positive row-mass direction. For example, the mass-preserving direction \(d_r=h_r-20\) has derivative \(2\sum_r(h_r-20)^2>0\). Since the row coefficients are integers and sum to 80, every nonconstant gradient has at least one \(h_r\ge21\).

A complete finite first-derivative target is therefore

\[
W(\mathbf1)\ge80,
\qquad \bigvee_{r=0}^3 h_r\ge21,
\]

together with the original single-link legality clauses. The retained checked bound makes the first inequality equality. No outgoing repeated edge involving the new label is required. The four row alternatives are explicit; no unproved symmetry between the differently positioned rows is assumed. None of the retained conclusions states a row-gradient identity for arbitrary maximizing links.

## Exact counterexample conversion

Suppose a legal target link has \(h_r\ge21\). Set \(z_r=5\) and all other row masses to four, so \(S=17\). Direct expansion gives

\[
F(4\mathbf1+e_r)
=8(h_r-20)+(A_{rr}-5)\ge3,
\]

using only \(A_{rr}\ge0\). Thus \(W(z)\ge1448\), while \(Q_0=51\) and \(K_0=73695\).

Multiply all old weights by ten and add one new label of weight one, with exactly the selected old-pair link and no edge containing two or three copies of the new label. The resulting thirteen-label template has old weights fifty on the three labels of row \(r\), forty on the other nine labels, and

\[
Q=511,
\qquad K=73695000+300W(z)\ge74129400,
\]

\[
9K-5Q^3\ge445>0.
\]

Legality follows from the original complete old-edge link clauses and the absence of outgoing new-label repeated edges. These are conditional conversion values; no such link has been constructed here.

## Structural restriction

Let \(\ell_r\) and \(m_r\) be the selected loop count and selected nonloop pair count within row \(r\). Then \(A_{rr}=\ell_r+2m_r\). The old row consists of the three-column cyclic construction: its distinct triple is present, and its three repeated edges form a directed cycle. The distinct triple prevents all three link pairs from being selected. Every selected loop forces the corresponding outgoing pair absent. Therefore

\[
A_{rr}\le5,
\qquad A_{rr}=5\ \Longrightarrow\ (\ell_r,m_r)=(1,2).
\]

Indeed, zero, one, two, or three selected loops allow at most two, two, one, or zero selected nonloop pairs respectively.

There is a stronger consequence of the accepted ordinary bound \(b_{13}\le174\). Suppose \(A_{rr}=5\), and choose another row \(s\). Expand row \(r\) with multiplicity three and row \(s\) with multiplicity one, omitting the other rows. The twelve ordinary old vertices form four homogeneous colored rows, so the retained ordinary construction identity gives 136 old edges. Add one physical vertex with link \(L\). Its ordinary link size is the weighted ordered-pair count minus the diagonal copy correction, divided by two:

\[
\frac{9A_{rr}+6A_{rs}+A_{ss}-3\ell_r-\ell_s}{2}
=21+3A_{rs}+m_s.
\]

The bound on the resulting thirteen-vertex ordinary hypergraph implies

\[
136+21+3A_{rs}+m_s\le174,
\qquad A_{rs}\le5.
\]

Thus every saturated diagonal row satisfies \(h_r\le20\). A row witnessing \(h_r\ge21\) must itself have \(A_{rr}\le4\). Furthermore, if three diagonals were saturated and the fourth deficient, every cross-row block would have at least one saturated endpoint and hence be at most five. This would give \(W(\mathbf1)\le79\). A boundary link with an imbalanced row gradient therefore needs at least two deficient diagonal blocks, compensated by denser cross-row blocks.

If all diagonals are saturated, all matrix entries are at most five; their sum 80 forces \(A=5\mathbf1\mathbf1^T\). The clone-link controls have exactly this matrix, as also follows from their weighted identity \(W(z)=5S^2\). They must fail the proposed strict row-gradient target. The deficient-block alternatives are not excluded by the argument above; this is the unresolved finite feasibility question.

## Weighted joint margin and evidence

For two new labels of positive weights \(a,b\), let \(W_x(z),W_y(z)\) be their old-pair scores. Define the linear weighted sums

\[
D_x(z)=\sum_i z_{r(i)}R_i^x,
\qquad D_y(z)=\sum_i z_{r(i)}R_i^y,
\qquad C(z)=\sum_i z_{r(i)}C_i.
\]

Let \(u,v\) indicate \(xxy,xyy\); legality implies \(u+v\le1\), with \(xxx,yyy\) absent. Every legal complete assignment has exact margin

\[
\begin{aligned}
9K-5Q^3={}&27\bigl[aF_x(z)+bF_y(z)\bigr]\\
&+27\bigl[D_x(z)a^2+2C(z)ab+D_y(z)b^2\bigr]
-45S(a+b)^2\\
&+27\bigl[ua^2b+vab^2\bigr]-5(a+b)^3,
\end{aligned}
\]

where \(F_t(z)=W_t(z)-5S^2\). At unit row masses this reduces to the retained paired formula. Away from that point its weighted coefficients need fresh justification; the unit finite-count cuts cannot simply be copied.

For the proposed single-link target, any implementation should preserve the original legality clauses and use the four exact guarded row inequalities. A prescribed independent preflight should check the row coefficient identity directly from literal pair endpoints, the guard semantics, unchanged old-edge legality, and the flat clone controls. A SAT assignment would then need exact reception of its explicit thirteen-label integer certificate. An UNSAT claim would need its retained complete proof and independent check. These are evidence requirements, not executions reported by this note.

An exclusion of the row-gradient target would establish only that every unit-boundary link has \(h_r=20\). It would leave second-order row deformation and links with unit score below 80 open. For a flat gradient,

\[
F(\mathbf1+t d)=t^2d^T\bigl(A-5\mathbf1\mathbf1^T\bigr)d
\]

exactly. A positive value would still provide a weighted escape. No feasibility, matrix-sign, or lower-score conclusion is asserted here. The counterexample goal remains unresolved.
