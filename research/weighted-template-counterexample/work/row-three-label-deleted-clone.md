# Three deleted clone links

## Result

Three arbitrary sublinks of the same specified top-red clone cannot improve the fixed RBRB seed when every repeated-new-label/old-label edge is omitted. This holds for all positive homogeneous old row masses, all positive new masses, every legal mixed support, and every legal new-only template. The links may have arbitrary deletions and strictly positive deficits.

The proof combines a weighted deletion cost on the common mixed support with two elementary bounds: a positive interaction coefficient prevents any new mass ratio from reaching \(5/8\), and omission of the distinct new-only triple leaves a uniform positive cubic loss. These inequalities close the necessary coefficient relaxation as well as every actual template in the stated family. No improving formal coefficient example or actual construction remains in that relaxation.

A separate short corollary below excludes up to six new labels whenever each old-pair link retains two ordinary pairs in every old row and has nonnegative deficit. Full clone links with arbitrary, possibly different, images satisfy that premise. This corollary uses the retained arbitrary-weight six-label theorem for its new-only cubic; the main three-deleted-clone proof does not.

Lacia used hand arguments, source reading, and file-hash metadata only. No mathematical program, import, AST processing, enumeration, native solver, checker, or historical replay was allocated or run. The [independent full review](row-three-label-deleted-clone-review.md) records the check. The broader ordinary counterexample objective remains unresolved, with best actual density \(5/9\).

## Common clone and exact margin

Retain all old edges of the twelve-label RBRB seed. Give each cell \(i\) in old row \(r\) mass \(w_i=z_r>0\), and put \(S=\sum_rz_r\). The old total mass and ordered numerator are \(3S\) and \(15S^3\).

Let \(G\) be the old-pair clone link of the top red cell in column zero. The retained [top-clone proof](row-two-label-outgoing.md) establishes

\[
W_G=5S^2,\qquad
g(A):=\sum_{i,j\in A}w_iw_jG_{ij}
\ge\bigl(w(A)-S\bigr)_+^2
\tag{1}
\]

for every old-label subset \(A\), including loops in the induced ordered score. Here \(h_+=\max(h,0)\). The graph is the complete join of column two with columns zero and one, with complementary upper-color relations within the latter columns. No analogous geometry for a different clone image is assumed.

Add three labels \(x,y,z\), and choose old-pair links \(L_x,L_y,L_z\subseteq G\). Write

\[
W_j=\sum_{u,v\text{ old}}w_uw_v(L_j)_{uv},\qquad
\delta_j=5S^2-W_j\ge0\qquad(j=x,y,z).
\]

Omit all \(xxi,yyi,zzi\) for old \(i\). Let \(M_{jk}\) be the old support of the mixed triples \(ijk\), and let \(T_{jk}=w(M_{jk})\le3S\). Define

\[
I=M_{xy}\cap M_{xz}\cap M_{yz},\qquad U=w(I).
\]

Give the new labels masses \(\alpha t,\beta t,\gamma t\), where \(t>0\), \(\alpha,\beta,\gamma>0\), and \(\alpha+\beta+\gamma=1\). Put

\[
\begin{aligned}
\Delta&=\alpha\delta_x+\beta\delta_y+\gamma\delta_z,\\
H&=54(T_{xy}\alpha\beta+T_{xz}\alpha\gamma+T_{yz}\beta\gamma)-45S,\\
G_N&=5-9K_N(\alpha,\beta,\gamma).
\end{aligned}
\]

Here \(K_N\) is the ordered numerator of the induced new-only template at the normalized ratios. The exact [three-label identity](row-three-label-cooperation.md) is

\[
F:=9K-5Q^3=t[-27\Delta+Ht-G_Nt^2].
\tag{2}
\]

The induced new-only template is legal because it is a restriction of the full legal template. The retained elementary three-label theorem gives \(G_N\ge0\).

## Weighted common-support deletion

For any old pair \(i,j\in I\), including \(i=j\), at most one of \((L_x)_{ij},(L_y)_{ij},(L_z)_{ij}\) is selected. If two were selected, the four-label multiset formed by that old pair and the corresponding two new labels would have all its faces present. This is exactly the mixed-pair or common-loop compatibility condition.

Let \(M=\max(\alpha,\beta,\gamma)\). Every selected \(G\)-pair inside \(I\) is therefore deleted from links whose ratio weights sum to at least \(1-M\). Summing over ordered pairs gives

\[
\Delta\ge(1-M)g(I)
\ge(1-M)(U-S)_+^2.
\tag{3}
\]

Deletion contributions outside \(I\) are nonnegative because all three links are sublinks of the same \(G\). The common containing graph is needed here: this is not a deletion-cost bound for three arbitrary different clone links.

The retained common-support argument gives

\[
H\le\frac92(U-S).
\tag{4}
\]

Briefly, an old label outside \(I\) belongs to at most two mixed supports, whose ratio-products sum to at most \(1/4\). A label in \(I\) contributes at most \(1/3\). Their total weighted contribution is therefore at most \((3S-U)/4+U/3\), which yields (4). If the new-only distinct triple \(xyz\) is present, full legality forces \(I=\varnothing\), so \(H\le-9S/2<0\) and (2) is strictly negative.

## Two bounds when the interaction is positive

It remains to consider \(H>0\). By (4), \(U>S\), and the preceding paragraph forces \(xyz\) to be absent.

First, the bounds \(T_{jk}\le3S\) imply

\[
\alpha\beta+\alpha\gamma+\beta\gamma>\frac5{18}.
\]

For a fixed largest ratio \(M\), the other two ratios sum to \(1-M\), so

\[
\alpha\beta+\alpha\gamma+\beta\gamma
\le M(1-M)+\frac{(1-M)^2}{4}.
\]

The right side is decreasing for \(M\ge1/3\). If \(M\ge5/8\), it is at most \(69/256<5/18\), a contradiction. Consequently

\[
1-M>\frac38.
\tag{5}
\]

Second, every legal three-label new-only template with \(xyz\) absent satisfies

\[
K_N(\alpha,\beta,\gamma)<\frac12,
\qquad G_N>\frac12.
\tag{6}
\]

To justify this uniform bound, consider each unordered pair of new labels separately. Its possible repeated-edge contribution is zero or one of \(3\alpha_j^2\alpha_k\), \(3\alpha_k^2\alpha_j\). It is maximized by orienting the pair from the heavier label to the lighter label. Resolve equal weights using a fixed total order. The resulting maximizing orientation is transitive and is legal as an induced new-only template with its distinct triple absent. This is an upper bound on its score; it does not assert that such reorientation preserves an entire old/new extension.

The elementary transitive calculation in [Structural reduction](structure.md) gives

\[
K_N\le\frac{378+30\sqrt5}{961}<\frac12.
\]

For completeness, if the source, middle, and sink weights are \(a,b,c\) with total one, the score is \(3[a^2(b+c)+b^2c]\). Setting \(s=b+c\) and using \(b^2c\le4s^3/27\) bounds it by \(3s-6s^2+(31/9)s^3\). Its endpoints and two critical values are \(0\), \(4/9\), and \((378\pm30\sqrt5)/961\), all strictly below \(1/2\). This proves (6) without a new finite computation.

## Three-sublink exclusion

Combining (3) and (5), and using \(U>S\), gives

\[
\Delta>\frac38(U-S)^2.
\]

Equation (4) then yields

\[
H^2\le\frac{81}{4}(U-S)^2
<54\Delta<108\Delta G_N.
\tag{7}
\]

Thus the quadratic bracket in (2) has negative discriminant and negative leading coefficient whenever \(H>0\), and is strictly negative at every \(t>0\). If \(H\le0\) and \(xyz\) is absent, (6) makes it strictly negative directly. If \(xyz\) is present, the strict quadratic loss following (4) applies even when \(G_N=0\).

This proves \(F<0\) for every actual legal extension in the stated three-sublink family. Its individual restrictions also have negative margin at every positive inserted mass, since the deficits are nonnegative and all old-outgoing repeated edges are omitted. The theorem closes finite-mass cooperation, not only infinitesimal insertion.

Only the necessary bounds (3), (4), \(T_{jk}\le3S\), the legal new-only cubic, and the mixed compatibility implication \(xyz\in E_N\Rightarrow U=0\) were used. That implication is part of the coefficient relaxation; legality within the new-only template alone does not replace it. These combined conditions cannot furnish a formal improving example. No extra classification of the deletion patterns is required.

## Up to six links retaining two pairs per row

The following is a distinct extension of the row-intersection argument. Add \(k\) labels, with \(1\le k\le6\), retaining the fixed old seed and homogeneous row masses and omitting every \(x_jx_ji\) with \(i\) old. Suppose every old-pair link selects two ordinary pairs in every old row and has \(\delta_j\ge0\) at the chosen masses. Begin with an actual legal extension, including its arbitrary mixed supports and new-only edges.

Any two such links share an ordinary pair within each old row. Their mixed support cannot contain both endpoints, so

\[
T_{j\ell}\le2S\qquad(j\ne\ell).
\]

Let the positive new mass ratios be \(\alpha_1,\ldots,\alpha_k\), summing to one. The same triple partition gives (2), with

\[
\Delta=\sum_j\alpha_j\delta_j,\qquad
H=54\sum_{j<\ell}T_{j\ell}\alpha_j\alpha_\ell-45S,
\qquad G_N=5-9K_N(\alpha).
\]

The induced new-only template has at most six positive labels and inherits every four-label multiset condition. The retained [complete six-label theorem](six-label-complete.md), with its [independent review](six-label-complete-review.md), therefore gives \(G_N\ge0\) for arbitrary positive ratios. This is an explicit historical computational theorem premise. The theorem and review notes were read in full; the classifications and certificates were not replayed here.

Using \(\sum_j\alpha_j^2\ge1/k\), we obtain

\[
\begin{aligned}
H&\le108S\sum_{j<\ell}\alpha_j\alpha_\ell-45S\\
&\le\bigl[54(1-1/k)-45\bigr]S\le0.
\end{aligned}
\tag{8}
\]

Thus \(F\le0\) for \(k\le6\), with \(F<0\) for \(k\le5\). At \(k=6\), this argument asserts nonimprovement and does not classify equality.

The retained full-clone row lemma holds for arbitrary clone images and says exactly that each clone link selects two ordinary pairs per old row. Full clones also have zero deficit at every homogeneous row-mass vector. Therefore the corollary covers up to six full clone links, with their images allowed to differ and their legal mixed and new-only edges unrestricted. Arbitrarily deleted links need not retain the two-pair premise. For \(k\ge7\), the upper bound in (8) may be positive, and the cited six-label new-only theorem no longer supplies the required general cubic bound. No conclusion for that setting is claimed.

## Provenance and remaining scope

The main three-deleted-clone theorem uses only retained elementary hand results and the literal clone graph. The separate up-to-six row-intersection corollary additionally uses the previously verified arbitrary-weight six-label theorem. Neither result supplies an ordinary asymptotic counterexample or changes the best actual density. General deleted links based on different clone images, three-label insertions with outgoing repeated-new-label/old-label edges, and larger families remain outside the main theorem.

All older records are unchanged. The entry and the following proof records were read in full; their hashes identify the retained premises.

| Source | SHA-256 |
| --- | --- |
| [Entry](../ENTRY.md) | `12827446f6d9bb6c137a4ce3d6745de11111122b5f2830bd7a99eb9c100aebd1` |
| [Three-label cooperation](row-three-label-cooperation.md) | `f6a23f46882658c72b50d5c59263caaceb46bd67da9f1c99e56af10555c61e12` |
| [Three-label review](row-three-label-cooperation-review.md) | `00241cad91842f738e2d57b04ef96f4ee0450a51da10f98cf8d027fa140d9a9f` |
| [Top-clone induced-score proof](row-two-label-outgoing.md) | `d9fb594270a9c04027b42550002f659e640d6e0845114be75ae35e15c687a198` |
| [Elementary support and transitive proof](structure.md) | `b9a28f346cbcc82e2f46470c27b5b8e00031d1df9652b7c0f484229689417a89` |
| [Complete six-label theorem](six-label-complete.md) | `54fde4b881bf5bc7dd02e80d2110ef11a4dcba489c9514f524bd5f681294d939` |
| [Complete six-label review](six-label-complete-review.md) | `6de89fe2455c266c4c8ce157bba54ba61e565f4843946d8fa97c0cef87430046` |
