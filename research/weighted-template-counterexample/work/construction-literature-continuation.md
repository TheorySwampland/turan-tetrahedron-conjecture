# Construction literature continuation

Checked on 2026-09-13 by Lacia. This bounded check read the current `ENTRY.md` and `input/README.md`, consulted the primary sources linked below, and performed no mathematical execution. It does not update the canonical result: the best actual ordinary density remains $5/9$, and no certificate with $9K>5Q^3$ was obtained.

The useful conclusion is a precise obstruction to ordinary recursive mixing, together with a concrete exceptional seed outside the ordered-row family. The latter's natural completion also fails a short hand preflight. Neither statement closes arbitrary correlated substitution or the full ordinary problem.

## Recursive mixing

**Source-derived result.** Liu and Pikhurko define a pattern $P=(m,E,R)$ by allowed triple multisets $E$ and recursive cells $R$. Their mixed construction chooses a pattern at each node, inserts its complete multiset blow-up, and independently continues inside its recursive cells. For a finite family of minimal patterns, Lemma 15 in the linked HTML states

$$
\lambda_{\{P_i\}}=\max_i\lambda_{P_i}.
$$

Here each $\lambda_{P_i}$ already includes arbitrary recursion using $P_i$ alone. It is not merely the Lagrangian of its first-level edge set. The paper's finite forbidden-family realization and stability theorem does not identify that family with $\{K_4^{(3)}\}$. [Liu–Pikhurko, Definition 1, Theorem 2, and Lemma 15, arXiv v3](https://arxiv.org/html/2212.08636v3).

**Applicability.** Mixing such recursive patterns whose individual values are already at most $5/9$ cannot improve the target, regardless of the number of cells. The proof uses the node inequality

$$
e_i(p)\leq\lambda_{P_i}\left(1-\sum_{j\in R_i}p_j^3\right).
$$

This is a reason to discard a proposed gain from mixing alone. It does not discard rules in which edges between parent cells depend on the descendant colors: those rules need not satisfy the paper's construction definition. Legality and the individual recursive bound must both be established before applying this obstruction. [Liu–Pikhurko, proof of Lemma 15](https://arxiv.org/html/2212.08636v3).

## Fon-der-Flaass scope

**Source-derived result.** Razborov's interpretation takes an induced-directed-$C_4$-free oriented graph $\Gamma$ and declares a triple present when it contains an isolated vertex or a vertex of out-degree two. This gives the covering convention; its complement is ordinary $K_4^{(3)}$-free. Theorem 2.3(a) proves limiting covering density at least $4/9$ when the underlying undirected graph is complete multipartite. Thus its ordinary complement has limiting density at most $5/9$. The unrestricted asymptotic bound in Theorem 2.2 is only $7/16$ in the covering convention. [Razborov, introduction and Theorems 2.2–2.3](https://arxiv.org/html/1008.4707v1).

**Lacia's inference.** Rational weights, unequal part sizes, or additional parts do not escape Theorem 2.3(a) while the construction retains that representation: replace vertices by independent twin sets. A proposed extension must first establish whether it still has this representation. Failure to be an ordered-row construction alone does not establish failure to be a Fon-der-Flaass construction.

## Exceptional seven-vertex seed

**Source-derived construction.** Frohmader's Section 4 gives a concrete exception: start with two all-red rows of three vertices, then add $x$ whose link consists exactly of the nine pairs joining the two rows. He shows that this seven-vertex graph is outside his ordered-row family, including its induced subgraphs. This is a finite extremal example, not a weighted density improvement or a proof that the graph is outside every Fon-der-Flaass representation. [Frohmader, Construction 2.2 and Section 4](https://arxiv.org/html/0806.4208v1).

**New hand preflight, limited to one completion.** Write the old labels as $T_i,B_i$ for $i\in\mathbb Z_3$, and set $C_i=\{T_i,B_i\}$. Choose the cyclic indexing so that an allowed doubled column points from $i$ to $i+1$. The complete literal template on these six labels and $x$ is as follows; no unlisted triple multiset is allowed.

* The old triples are all $abc$ with $a\in C_0$, $b\in C_1$, $c\in C_2$, together with all $abc$ with $a,b\in C_i$ and $c\in C_{i+1}$, allowing $a=b$.
* The triples with one $x$ are exactly $xT_iB_j$ for all $i,j\in\mathbb Z_3$. In particular, every $xaa$ is omitted.
* For a set $D$ of old labels, the triples with two $x$ are exactly $xxa$ for $a\in D$. The triple $xxx$ is omitted.

The old part is the full cyclic Turán multiset template, whose restriction to six distinct labels is the source's all-red six-vertex graph. Legality is equivalent to $D$ lying in one row, including the empty-set case. Indeed, if $T_i,B_j\in D$, every face of $xxT_iB_j$ is present. Conversely, consider two $x$ and two old labels. Equal old labels give a missing $xaa$ face. An old label $a$ outside $D$ gives a missing $xxa$ face. If both old labels belong to $D$, their pair lies outside the bipartite link. With one $x$ and three distinct old labels, the link is bipartite and cannot contain all three pairs; a repeated old label gives a missing $xaa$ face. Three or four $x$ give a missing $xxx$ face. The all-old case is legal because the column distributions $4$, $3+1$, $2+2$, and $2+1+1$ respectively have an omitted same-column face or an omitted face against the cyclic direction.

Let the old row masses be $U,V$, let $N=U+V>0$, and give $x$ mass $s>0$. Choose the outgoing row to be $T$ by renaming. The homogeneous ordered-edge numerator satisfies

$$
K\leq\frac59N^3+6sUV+3s^2U.
$$

Explicitly, for $a_i=w(T_i)+w(B_i)$, the old numerator is $6a_0a_1a_2+3\sum_i a_i^2a_{i+1}\leq5N^3/9$. The other terms deliberately allow the entire permitted link and outgoing row. Set $u=U/N$ and $\tau=s/N$. Then

$$
\frac{9K-5(N+s)^3}{N^3}
\leq\tau\left(A+B\tau-5\tau^2\right),\qquad
A=54u(1-u)-15,\quad B=27u-15.
$$

Here $A\leq-3/2$ and

$$
B^2+20A=-3(117u^2-90u+25)
=-351\left(u-\frac5{13}\right)^2-\frac{300}{13}<0.
$$

Thus this completion has strictly negative margin whenever $s>0$. This is an original hand derivation, without an execution certificate; the [independent source and hand review](construction-literature-continuation-review.md) records PASS. It excludes only the stated completion. Changing old repeated-edge permissions, allowing a different old template, or adding cooperating new labels is not covered. Any future use of the exceptional seed must supply such a substantive change; merely assigning weights to this completion is insufficient.

## Current uniform result

**Source-derived scope check.** The September 2026 preprint *Solution of uniform Turán's Tetrahedron Problem*, v2, proves $\pi_{\mathrm{unif}}(K_4^{(3)})=1/2$. Its density premise applies to every sufficiently large vertex subset. This differs from the ordinary density objective here. Its binary palette lower construction has edge $ijk$, with $i<j<k$, exactly when $c_{ij}\ne c_{ik}$. [Theorem 1 and the introductory lower construction](https://arxiv.org/html/2609.08336v2).

**Lacia's inference.** Even arbitrary correlations between pair colors do not help that specific rule. If $r_i,b_i$ count the two colors from $i$ to later vertices, then

$$
e(H)=\sum_i r_i b_i\leq\sum_{m=0}^{n-1}\left\lfloor\frac{m^2}{4}\right\rfloor
=\frac{n^3}{12}+O(n^2).
$$

Its ordinary limiting density is therefore at most $1/2$. A different vertex-dependent edge rule remains outside this observation.

## Decision

Do not start a computation for recursive mixing of already bounded recursive patterns, for mere reweighting within the complete-multipartite Fon-der-Flaass representation, or for the exceptional seed's completion specified above. The bounded literature check produced no ready counterexample mechanism. Its concrete residual lead is to alter the exceptional seed's repeated-edge or cooperative extension structure; no claim of a positive derivative, density gain, or comprehensive local noncoverage is made. The ordinary $5/9$ goal remains open.
