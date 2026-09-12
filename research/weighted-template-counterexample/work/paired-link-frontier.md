# Paired link frontier

## Result and scope

For the fixed twelve-label red/blue/red/blue seed, add two labels with link scores \(W_x=W_y=80\), retain every old edge and equal old weights, and omit \(xxx,xxy,xyy,yyy\). The balanced improving target has seven aggregate profiles before cross-link compatibility. Elementary compatibility excludes both profiles with eleven cross edges. Five aggregate profiles remain as necessary candidates, with additional restrictions below; none is asserted to be realizable.

This is an analytic deduction. Lacia read [ENTRY.md](../ENTRY.md) in full and used the retained [single-label obstruction](row-outgoing.md), [checked link maximum](row-link.md), and [finite bound transfer](finite-bound-transfer.md). The ordinary bounds \(b_{11}=102\) and \(b_{13}=174\) remain accepted external premises, not new local verifications of their original computations. No mathematical program, native search, solver, or proof checker was invoked for this note. An independent analyst reviewed the aggregate calculation and the cross-set arguments.

## Model and balanced margin

For \(a\in\{x,y\}\), let \(L^a_{ij}=L^a_{ji}\) select \(aij\), including old-label loops \(i=j\), and let \(R^a_i\) select \(aai\). Let \(C_i\) select \(ixy\). Set

\[
P_a=\{i:L^a_{ii}=1\},\quad \ell_a=|P_a|,
\qquad S_a=\{i:R^a_i=1\},\quad D_a=|S_a|,
\]

\[
W_a=\ell_a+2\sum_{i<j}L^a_{ij}=80,
\qquad C=\{i:C_i=1\},\quad E=|C|.
\]

Each link obeys all old-edge clauses, \(S_a\cap P_a=\varnothing\), and has no selected loop or pair inside \(S_a\). The additional two-label compatibility clauses are

\[
\neg L^x_{ij}\lor\neg L^y_{ij}\lor\neg C_i\lor\neg C_j
\qquad(i<j),
\]

\[
\neg L^x_{ii}\lor\neg L^y_{ii}\lor\neg C_i.
\]

These are exactly the conditions from \(xyij\) and \(xyii\). Other multisets involving both new labels have an omitted \(xxy\) or \(xyy\) face. In particular, exchanging the two new labels is a genuine symmetry; an arbitrary permutation of old labels is not assumed to preserve the seed.

Give each old label weight one and both new labels weight \(\varepsilon>0\). With

\[
B=D_x+D_y+2E,
\]

the exact numerator and margin are

\[
K=960+480\varepsilon+3B\varepsilon^2,
\qquad Q=12+2\varepsilon,
\]

\[
9K-5Q^3=\varepsilon^2(27B-720-40\varepsilon).
\]

Thus an actual legal assignment improves the density for sufficiently small balanced positive weights exactly when \(B\ge27\). At \(B=27\), old integer weights five and new weights one would give \(Q=62,K=132405\), and margin five. At \(B=28\), old weights two and new weights one would give \(Q=26,K=9768\), and margin 32. These are conditional conversions, not constructed certificates.

## Complete aggregate profile

The one-label inequalities give

\[
64\ge D_a^2+12-D_a+7\ell_a,
\qquad \ell_a\ge4.
\]

The parity of \(W_a=80\) makes \(\ell_a\) even. Since \(D_a^2-D_a\ge0\) for integer \(D_a\ge0\), the displayed bound gives \(\ell_a\le7\). Consequently

\[
\ell_a\in\{4,6\},\qquad
D_a\le\begin{cases}5,&\ell_a=4,\\3,&\ell_a=6,\end{cases}
\qquad D_a+\ell_a\le9.
\]

Take one physical vertex for each of the fourteen labels. The ordinary edge count is

\[
T=136+\frac{80-\ell_x}{2}+\frac{80-\ell_y}{2}+E
=216-\frac{\ell_x+\ell_y}{2}+E.
\]

Summing the fourteen thirteen-vertex restrictions counts every ordinary edge eleven times, so

\[
T\le\left\lfloor\frac{14\cdot174}{11}\right\rfloor=221,
\qquad E\le5+\frac{\ell_x+\ell_y}{2}.
\]

Define nonnegative integer slacks

\[
s_a=9-\ell_a-D_a,
\qquad t=5+\frac{\ell_x+\ell_y}{2}-E.
\]

Then \(B=28-s_x-s_y-2t\). Hence \(B\ge27\) requires \(t=0\) and \(s_x+s_y\le1\). This gives exactly the following seven profiles up to exchanging \(x,y\), with \(\ell_x\le\ell_y\) and, when equal, \(D_x\le D_y\).

| \(\ell_x\) | \(\ell_y\) | \(D_x\) | \(D_y\) | \(E\) | \(B\) | Analytic status |
| ---: | ---: | ---: | ---: | ---: | ---: | --- |
| 4 | 4 | 5 | 5 | 9 | 28 | Necessary candidate |
| 4 | 4 | 4 | 5 | 9 | 27 | Necessary candidate |
| 4 | 6 | 5 | 3 | 10 | 28 | Necessary candidate; requires one loop outside \(C\) |
| 4 | 6 | 4 | 3 | 10 | 27 | Necessary candidate |
| 4 | 6 | 5 | 2 | 10 | 27 | Necessary candidate; requires one loop outside \(C\) |
| 6 | 6 | 3 | 3 | 11 | 28 | Excluded |
| 6 | 6 | 2 | 3 | 11 | 27 | Excluded |

Every row has \(T=221\). The table is complete for this balanced boundary target under the stated assumptions, not for arbitrary two-label extensions or unequal new weights.

## Old degree and restriction deficit

Every old ordinary vertex has degree 34. Indeed, deleting any old vertex from the 136-edge seed leaves an ordinary eleven-vertex hypergraph with at most 102 edges, so its degree is at least 34. The average is \(3\cdot136/12=34\), forcing equality at every vertex.

Write the nonloop degree of \(i\) in each new link as

\[
q_a(i)=\sum_{j\ne i}L^a_{ij}.
\]

Deleting old vertex \(i\) from the ordinary fourteen-vertex hypergraph leaves \(187-q_x(i)-q_y(i)-C_i\) edges. Thus

\[
\delta_i=q_x(i)+q_y(i)+C_i-13\ge0.
\]

All target profiles satisfy \(\ell_x+\ell_y=2E-10\), and summing gives

\[
\sum_{i\text{ old}}\delta_i=14-E.
\]

This is a small exact deficit budget: five, four, or three according as \(E=9,10,11\).

Let \(Z\) be the old-label complement of \(C\). Let \(m_C,m_{CZ},m_Z\) count selected nonloop pairs across both links within \(C\), between \(C,Z\), and within \(Z\), respectively. A pair selected in both links contributes two. Compatibility gives \(m_C\le\binom E2\); put

\[
H=\binom E2-m_C\ge0.
\]

Since the two links together have \(85-E\) selected nonloop pairs,

\[
m_C+m_{CZ}+m_Z=85-E,
\]

\[
\sum_{i\in C}\delta_i
=2m_C+m_{CZ}-12E
=\binom E2+85-13E-H-m_Z.
\]

This identity yields the following restrictions without a search.

* If \(E=11\), its right side is \(-3-H-m_Z<0\), a contradiction. Both eleven-cross-edge profiles are excluded.
* If \(E=10\), its right side is \(-H-m_Z\). Hence \(H=m_Z=0\), \(m_C=45\), \(m_{CZ}=30\), and every \(\delta_i\) in \(C\) vanishes.
* If \(E=9\), its right side is \(4-H-m_Z\). Hence \(H+m_Z\le4\), \(m_{CZ}=40+H-m_Z\), and \(\sum_{i\in Z}\delta_i=1+H+m_Z\).

For \(E=10\), the identity has a useful pointwise form. Every pair within \(C\) belongs to exactly one link. The pair formed by the two vertices of \(Z\) belongs to neither link. Each \(i\in C\) has \(q_x(i)+q_y(i)=12\), of which nine come from pairs within \(C\). Therefore exactly three of the four possible link edges from \(i\) to the two vertices of \(Z\) are selected. Each such \(i\) has precisely one missing cross-link edge.

## A loop-only exclusion at eleven cross edges

There is a second exclusion of \(E=11\) that uses no old ordinary degree calculation. Here \(\ell_x+\ell_y=12\), and \(Z=\{z\}\). Let \(u\) be the number of loops selected at \(z\), counting the two links separately. Common-loop compatibility on \(C\) forces \(u\ge1\).

The total missing ordered link weight across the two links is \(2(144-80)=128\). Compatibility on \(C\) forces at least 121 missing ordered positions. The diagonals inside \(C\) contribute an additional \(u-1\) beyond that baseline, because only \(12-u\) loops are selected there. The diagonal at \(z\) contributes \(2-u\). Every loop at \(z\) forces its four old outgoing pairs absent in the corresponding link, contributing another \(8u\); these pairs lie outside \(C\times C\), and all four targets differ from \(z\). Thus

\[
128\ge121+(u-1)+(2-u)+8u=122+8u\ge130,
\]

a contradiction. This independently confirms the exclusion using only the original four-outdegree rule and common-link compatibility.

## Further ten-cross-edge restriction

The old repeated-edge digraph has an arc \(i\to j\) exactly when \(iij\) is present. Ignoring orientation, it is the complete tripartite graph with three parts of size four:

\[
G_c=\{(0,c),(2,c),(1,c+1),(3,c+1)\},
\qquad c\in\mathbb Z/3\mathbb Z.
\]

Coordinates are row from the top and cyclic column. This follows directly from the colored-row rule: equal-color vertices fail to have an arc precisely when their columns agree, and red/blue vertices fail to have an arc precisely when the blue column is one step right of the red column. Every pair in different \(G_c\)'s has exactly one arc, and every vertex has four outgoing and four incoming arcs.

Assume \(E=10\), with \(Z=\{u,v\}\). No vertex has both link loops. Such a vertex cannot lie in \(C\) by compatibility. If it were in \(Z\), at least three of its four old outgoing targets would lie in \(C\); both corresponding cross-link edges would then be missing at each target, contradicting the single missing cross-link edge per vertex of \(C\).

Consequently the ten selected loops occur at ten distinct vertices, leaving exactly two old vertices with no loop. Let \(r\) be the number of looped vertices in \(Z\). Then exactly \(r\) vertices of \(C\) have no loop.

In fact \(r\le1\). To prove this, let \(a\in\{0,1\}\) indicate whether the pair \(uv\) supports an old arc. The total number of old arcs crossing \(C,Z\) is \(16-2a\). Each crossing arc whose source is looped forces a different missing cross-link edge; the source has only one loop and old reciprocal arcs do not exist. If \(r=2\), the two unlooped vertices lie in \(C\) and can remove at most four crossing arcs from that forcing count. This leaves at least \(12-2a\ge10\) forced missing cross-link edges. There are exactly ten in total. Equality requires \(a=1\) and both unlooped vertices to point to both vertices of \(Z\). Neither then receives an arc from \(Z\), so its required missing cross-link edge is unforced, a contradiction.

If \(r=1\), the two vertices of \(Z\) must belong to different old parts. Otherwise \(a=0\), and the unlooped vertex of \(Z\) removes exactly four crossing arcs from the forcing count. The unlooped vertex of \(C\) removes at most two. At least ten missing cross-link edges are therefore forced. Equality requires the unlooped vertex of \(C\) to point to both vertices of \(Z\), again leaving its own required missing cross-link edge unforced. This contradiction excludes \(r=1\) for a same-part pair \(Z\).

For either label with \(D_a\ge3\), one has \(|S_a\cap Z|\le1\): if both vertices of \(Z\) and a vertex \(i\in C\) belonged to \(S_a\), two cross-link edges at \(i\) would be missing.

Finally, the two profiles with \(D_x=5\) require \(r=1\). Suppose instead that \(r=0\). Then \(P_x,P_y\) partition \(C\), and \(S_x\cap C\subseteq P_y\). Any two vertices of \(S_x\cap C\) cannot support an old arc: their \(x\)-link pair is absent by \(S_x\), while the source's \(y\)-loop would make their \(y\)-link pair absent too. Thus \(S_x\cap C\) lies in one old part. The preceding bound and \(D_x=5\) force it to be an entire four-vertex part \(G\), together with one vertex of \(Z\) in \(S_x\).

The absent \(x\)-link edge to that vertex of \(Z\) uses the unique missing cross-link edge at every \(i\in G\). As every such \(i\) has a \(y\)-loop, it cannot point to either vertex of \(Z\). Both vertices of \(Z\) must therefore point to all four vertices of \(G\). If they lie in different parts, their mutual old arc gives its source at least five outgoing arcs. If they lie in the same part, their four outgoing arcs are exactly \(G\), and their four common predecessors form the third part. Those common predecessors lie in \(C\), have loops, and each force two missing cross-link edges. Both alternatives contradict the seed degree or the established cross-link shape.

## Remaining finite question

The two \(E=9\) profiles remain subject to \(H+m_Z\le4\), all single-link clauses, all common-link clauses, and the exact link scores. The three \(E=10\) profiles remain subject to the pointwise shape above, disjoint loop sets, at most one loop in \(Z\), and the stated restrictions on \(S_x,S_y\). In both \(D_x=5\) profiles there is exactly one loop in \(Z\), whose two vertices lie in different old parts.

These are genuine necessary restrictions suitable for an exact finite feasibility model. They do not certify that any surviving profile is legal, and no satisfying assignment or further infeasibility proof is supplied here. The balanced target is narrowed but not completely excluded.
