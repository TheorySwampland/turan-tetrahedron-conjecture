# Fifth row

## Result

The fifteen-label RBRBR seed is legal, including every repeated-label case, and has density \(5/9\) for every positive homogeneous row-mass vector. However, adding this fifth row does not open the proposed diagonal-four link mechanism: every legal link whose row diagonal counts lie in \(\{4,5\}\) remains non-improving for every nonnegative row-mass vector.

The new graph case is a five-vertex path. Its natural lower matrix is copositive even though it has no decomposition into a positive semidefinite matrix plus an entrywise nonnegative matrix. Thus the limitation of the earlier four-row decomposition does not supply an improving link.

Lacia read the complete [entry](../ENTRY.md), the literal [row-link predicate](row-link-model.py), the [row mass mechanism](row-mass-mechanism.md), and the [star frontier](row-star-frontier.md). An independent analytic subagent proved the seed identity and legality, with a further independent legality check. A separate analytic subagent reviewed the new monochromatic star case and both five-path matrix arguments. The complete final note receives an independent [review](row-fifth-row-review.md) that records its exact file hash. All reasoning below is by hand or source inspection. No mathematical program, import, enumeration program, native solver, or proof checker was executed. Only this new note and its review were written for this task.

## Seed legality

The following proof works for any finite sequence of homogeneous red/blue rows, so it applies directly to RBRBR. Interpret repeated labels as ordered positions carrying the same row, column, and color. In a two-column triple, write the occupied columns as \(L,R=L+1\). The predicate's directional rule requires the highest \(L\)-position to be blue for a triple of shape \(LLR\), and the highest \(R\)-position to be red for a triple of shape \(LRR\). If those two highest colors are blue/red and the singleton precedes both paired positions, the final conditional deletes that triple.

Every four-label multiset has one of the following column occupancies.

* **Four in one column.** Order its positions \(a\le b\le c\le d\). If \(abc\) and \(acd\) are both present, the color of \(a\) differs from those of both \(b\) and \(c\). Thus \(b,c\) have the same color, and \(bcd\) is absent.
* **Three plus one.** Order the three positions in the repeated column as \(a\le b\le c\), and call the singleton \(x\). If both \(abx\) and \(bcx\) survive the directional rule, \(a,b\) have the same required color. Their same-column face \(abc\) is absent.
* **Two plus two.** Let \(a\le b\) occupy \(L\), and \(c\le d\) occupy \(R\). Survival of all faces would require \(a\) blue and \(c\) red. If \(a<c\), the final conditional deletes \(acd\); if \(c<a\), it deletes \(cab\). Their opposite colors force distinct rows, so the two highest positions cannot tie.
* **Two plus one plus one.** The two faces containing the repeated-column pair have their singletons on opposite sides of that column. Their directional requirements demand opposite colors from the same highest paired position. At least one face is absent.

This exhausts the possible occupancies in three columns and proves literal multiset legality. No assumption that the four labels are distinct enters the proof.

## Seed identity

Fix an ordered triple of row positions, allowing repeated rows, and temporarily sort its rows as \(r\le s\le t\). Put \(\varepsilon=1\) when the colors of \(r,s\) differ, and zero otherwise. Count the 27 indexed assignments of columns to these positions.

* Six assignments use all three columns and are present.
* Three assignments use one column; they contribute \(3\varepsilon\).
* Eighteen assignments use two columns. Choosing the pair of positions and its column gives nine possibilities, and the directional rule permits exactly one singleton side for each.
* Of these nine survivors, the final exclusion deletes exactly \(3\varepsilon\). Its singleton must be the earliest position, hence the position in row \(r\); the paired positions lie in \(s,t\). Deletion occurs exactly when the first two row colors differ.

Equal-row ties do not change the last count: equal rows have equal colors, and the final exclusion compares opposite colors. Hence exactly

\[
6+3\varepsilon+9-3\varepsilon=15
\]

assignments are present for every ordered row triple. Giving each cell in row \(r\) mass \(z_r\), and writing \(S=\sum_rz_r\), proves

\[
Q=3S,\qquad
K=\sum_{r,s,t}15z_rz_sz_t=15S^3=\frac59Q^3.
\tag{1}
\]

The identity holds for arbitrary nonnegative real row masses, with \(S>0\) needed to define density.

For five unit rows, the analytical calibration is \(Q=15,K=1875\). A doubled label has exactly five permitted third labels: the higher opposite-color choices in its own column and the remaining choices in its permitted neighboring column. Thus there are \(15\cdot5=75\) repeated edges. The number of distinct edges is

\[
\frac{1875-3\cdot75}{6}=275.
\]

An omitted-\(xxi\) link formulation would therefore have 120 old-pair variables and 350 legality clauses. Its strict integer score target would be \(W\ge126\), since equality is \(5S^2=125\). These are hand-derived dimensions, not an executed preflight or an upper bound on arbitrary links.

## Diagonal-four structure

For a legal link, retain the row coefficients

\[
a_r=\sum_{i\text{ in row }r}L_{ii}
+2\sum_{i<j\text{ in row }r}L_{ij},
\qquad
b_{rs}=\sum_{i\text{ in row }r,\ j\text{ in row }s}L_{ij},
\qquad
C=5J-A.
\]

The pair lemma depends only on the two selected rows. It therefore remains valid with five rows:

\[
a_r\le5,\qquad a_r+b_{rs}\le10.
\tag{2}
\]

A row with \(a_r=4\) has one of the two internal types used in the prior star proof: P has one ordinary pair and two loops, while E has two ordinary pairs and no loops. A cross count \(b_{rs}=6\) between two such rows requires opposite P/E types. If their colors differ, P is the higher endpoint.

The prior phase rule also depends only on two rows. With \(e_i=\{i,i+1\}\), a red P row having ordinary pair \(e_i\) can saturate only against an E row with pair set \(\{e_i,e_{i+1}\}\); a blue P row requires \(\{e_i,e_{i-1}\}\). Consequently, throughout a connected component of saturated pairs, all E rows have the same ordinary-pair set and all P rows have the same pair of loop columns.

That phase observation alone does not settle the fifth row. For example, two E rows with common pair set \(\{e_0,e_1\}\), with the upper row red, can have a legal two-row cross block with exactly the four zeros

\[
01,\quad10,\quad12,\quad21,
\]

and hence cross count five. An E-to-E path of length four therefore needs an additional argument.

## Monochromatic star

Every nonmonochromatic three-row support is already covered by the retained star argument: after exchanging colors and reflecting columns if needed, its ordered color type is RBR, RBB, or RRB. The new three-row color type in RBRBR is the monochromatic red support \(024\). We verify every possible center position on that support.

Normalize a red P row to ordinary pair \(e_0\) and loops at columns 0 and 2. Its saturated cross matrix, oriented from P to E, has the zero set

\[
Z_{P,E}=\{02,11,21\}.
\tag{3}
\]

This orientation is valid whether P is above or below E: the same-color E-to-P pattern in the prior pair classification is exactly its transpose. The E row's ordinary pairs are \(e_0,e_1\).

If the center has type E, its two P leaves have this same phase. Between those red P leaves, the upper loops force zeros \(02,21\), and the lower loops force zeros \(20,12\). The upper ordinary pair additionally forces a zero in \(01\) or \(11\). The leaves therefore have cross count at most four, independently of the center's row position.

If the center has type P, write the two E leaves as \(E,F\). The following five old triples force five distinct zeros between them, using (3).

| Old triple | Forced zero in EF |
| --- | --- |
| \(P_2E_0F_0\) | \(00\) |
| \(P_1E_0F_2\) | \(02\) |
| \(P_0E_1F_1\) | \(11\) |
| \(P_1E_2F_0\) | \(20\) |
| \(P_1E_2F_2\) | \(22\) |

The second and fourth triples have all three columns. In each other triple the paired-column highest position is red, and the singleton occupies its predecessor column. All colors are red, so the final exclusion cannot apply. Thus every displayed triple is old in every ordering of the three rows. Its two incident P-to-leaf pairs are selected by (3).

The monochromatic blue argument follows by reflection and color exchange. We have established, for every three-row support and center in the five-row seed,

\[
a_r=a_s=a_t=4,\quad b_{rs}=b_{rt}=6
\quad\Longrightarrow\quad b_{st}\le4.
\tag{4}
\]

## Five-path matrix

Restrict to any support \(I\) of at most five rows with diagonal counts four. Form the graph \(G\) whose edges are exactly the pairs with \(b_{rs}=6\). By (2), these are precisely the negative off-diagonal entries of \(C_I\), and each equals \(-1\). The graph is bipartite with its P/E types as the two parts.

Suppose first that every two same-type vertices in a connected component share a neighbor. The earlier decomposition still applies. Define \(s_H\) to be \(+1\) on the P vertices of component \(H\), \(-1\) on its E vertices, and zero elsewhere. Then

\[
C_I=\sum_Hs_Hs_H^{\mathsf T}+N,
\qquad N\ge0\text{ entrywise},
\]

because (4) gives \(C_{rs}\ge1\) for those same-type pairs. This proves copositivity.

Otherwise, a same-type pair without a common neighbor has a shortest path of even length at least four. On at most five vertices, that path has length four and uses its whole component. Label its vertices \(1,2,3,4,5\) in path order. The only possible extra bipartite edges are \(14\) and \(25\). Either would give endpoints \(1,5\) a common neighbor. Thus the component is exactly the path \(P_5\).

For this component, (4) supplies a lower bound of one at distance two. Nonedges have nonnegative entries. Consequently

\[
C_I\ge C_0=
\begin{pmatrix}
1&-1&1&0&0\\
-1&1&-1&1&0\\
1&-1&1&-1&1\\
0&1&-1&1&-1\\
0&0&1&-1&1
\end{pmatrix}
\quad\text{entrywise}.
\tag{5}
\]

We prove directly that \(C_0\) is copositive. For \(v=(a,b,c,d,e)\ge0\), set \(P=a+e\) and \(N=b+d\). Its quadratic form has two useful expressions:

\[
\begin{aligned}
v^{\mathsf T}C_0v
&=(a-b)^2+(d-e)^2+2bd+c^2+2c(P-N),\\
&=(c-(N-P))^2+2(ad+be-ae).
\end{aligned}
\tag{6}
\]

If \(P\ge N\), every term in the first expression is nonnegative. If \(P<N\), then \(ad+be\ge ae\): otherwise \(a,e>0\), and \(ad+be<ae\) forces \(d<e\) and \(b<a\), contradicting \(N>P\). The second expression is therefore nonnegative in this case. Equations (5) and (6) prove copositivity for the five-path component, completing every graph case.

The fifth row genuinely requires a different matrix argument. The abstract lower matrix \(C_0\) cannot be written \(H+N\) with \(H\succeq0\) and \(N\ge0\) entrywise. Such a representation would give \(0\le H_{ii}\le1\) and \(H_{i,i+1}\le-1\). The positive semidefinite Cauchy inequality forces equality throughout every path edge. In a Gram representation, all five vectors must therefore alternate between one common unit vector and its negative. This forces \(H_{15}=1\), contradicting \(C_{0,15}=0\) and \(N_{15}\ge0\). This observation concerns \(C_0\); it does not assert that a literal legal link attains every entry of \(C_0\).

## Necessary loss

We have proved that every diagonal-four support on five rows is copositive, with no unit-score premise. If \(a_r=5\), equation (2) gives \(C_{rr}=0\) and \(C_{rs}\ge0\) for all \(s\). Deleting that coordinate cannot increase a quadratic form evaluated on a nonnegative vector. Therefore every legal five-row link with all diagonal counts in \(\{4,5\}\) is non-improving for every nonnegative mass vector.

Any improving link needs a negative support containing at least three rows, by the pair lemma. After removing every diagonal-five coordinate, at least one retained row must have diagonal count at most three. In particular, every improving five-row link satisfies

\[
\sum_{r=0}^4a_r\le3+4+4+5+5=21.
\tag{7}
\]

A minimal negative support of size \(k\in\{3,4,5\}\) has all its diagonal counts at most four and at least one at most three, so its selected diagonal sum is at most \(4k-1\).

Adding the fifth row therefore preserves a legitimate equality seed while failing to evade the diagonal-four obstruction. Smaller diagonal counts and genuinely different edge or weight mechanisms remain outside this conclusion. The four-row unit-score theorem does not automatically become a five-row unit-score theorem, and no such extension is claimed here.
