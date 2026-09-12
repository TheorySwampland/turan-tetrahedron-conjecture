# Row mass mechanism

## Status

Lacia derived the statements below by hand from the retained [row-link model](row-link-model.py), its [review](row-link-review.md), and the [paired extension report](../output/paired-link-report.md). No mathematical program, finite enumeration, native solver, or proof checker was run for this note. The row-pair lemma was developed with an independent analytic subagent; its same-color branch received a separate analytic check. The balanced-gradient closure and the finite cofactor criterion subsequently passed source-only analytic review, with the cofactor criterion and integer bounds also checked by that reviewer's independent subagent.

The main constructive representation is finite: an improving arbitrary row-mass link exists exactly when a legal Boolean link has one of five specified principal matrices with an inverse whose row-sum vector is strictly negative. Integer cofactors then give explicit improving masses. This avoids selecting a weight grid.

The additional structural result closes the zero-gradient case of a score-80 link. If its four row gradients agree, that link satisfies the density boundary for every nonnegative row-mass vector. A score-80 link with unequal row gradients remains an immediate constructive target. A lower-scoring link is outside that closure.

## Row matrix

Retain the four ordered homogeneous rows with colors red, blue, red, blue. Every cell in row \(r\) receives mass \(z_r\), and \(S=\sum_r z_r\). The old template has

\[
Q_0=3S,\qquad K_0=15S^3.
\]

For an arbitrary legal old-pair link \(L\), define the symmetric matrix \(A\) by

\[
a_r=A_{rr}=\sum_{i\text{ in row }r}L_{ii}
+2\sum_{i<j\text{ in row }r}L_{ij},
\qquad
b_{rs}=A_{rs}=\sum_{i\text{ in row }r,\ j\text{ in row }s}L_{ij}.
\]

Then

\[
W(z)=z^{\mathsf T}Az,
\qquad
5S^2-W(z)=z^{\mathsf T}Cz,
\qquad C=5J-A.
\]

Here \(J\) is the all-one matrix. Each \(b_{rs}\) is an integer from zero to nine. The lemma below gives \(0\le a_r\le5\), so \(C_{rr}\in[0,5]\) and \(C_{rs}\in[-4,5]\).

The 78 Boolean variables and 184 legality clauses remain precisely those of the original link model. Their legality does not depend on the positive row masses. If a rational vector \(z>0\) has \(z^{\mathsf T}Cz<0\), clearing denominators gives positive integer old masses. Put \(\delta=W(z)-5S^2>0\). Scaling these old masses by an integer \(M\) and giving the new label mass one yields

\[
9K'-5(Q')^3=27\delta M^2-45SM-5.
\]

After denominator clearing, \(\delta\) is a positive integer. The explicit choice \(M=2S\) makes the right side at least \(18S^2-5>0\). This is the unchanged strict-extension conversion, with every \(xxi\) edge omitted.

Entrywise comparison with \(5J\) is unavailable. Selecting all nine pairs between any two rows and no other pairs gives a legal triangle-free link with \(b_{rs}=9\). Its diagonal coefficients are zero; the diagonal loss must be accounted for.

## Row-pair lemma

For any two ordered homogeneous rows, including either color choice in either row, their link coefficients satisfy

\[
a\le5,\qquad c\le5,\qquad a+b\le10,\qquad c+b\le10.
\tag{1}
\]

Here \(a,c\) are the two diagonal coefficients and \(b\) is their cross-pair count. Consequently

\[
az^2+2bzw+cw^2\le5(z+w)^2\qquad(z,w\ge0).
\tag{2}
\]

For \(b\le5\), (2) follows term by term. For \(b=5+d>5\), (1) gives \(a,c\le5-d\), and the difference in (2) is at least \(d(z-w)^2\).

To prove (1), normalize the upper row \(A\) to red by reflecting the columns and exchanging colors if necessary; write \(B\) for the lower row. Indices below are modulo three. Let \(M_{ij}=L_{A_iB_j}\), and let \(q=9-b\) be the number of zero entries of this cross matrix.

Within either row, let \(m\) count selected ordinary pairs and \(\ell\) count selected loops. The all-column old triple gives \(m\le2\). Each selected ordinary pair forbids a distinct loop through the row's cyclic repeated-edge rule, so \(\ell\le3-m\). Therefore \(2m+\ell\le5\).

The mixed old-edge and repeated-edge rules give the following necessary zero conditions:

* A selected upper pair \(\{A_i,A_{i+1}\}\) requires a zero among \(M_{i,j},M_{i+1,j}\), separately for \(j=i+1,i-1\).
* A selected lower pair \(\{B_i,B_{i+1}\}\) requires a zero among \(M_{j,i},M_{j,i+1}\), separately for \(j=i+1,i-1\).
* An upper loop at \(A_i\) forces \(M_{i,i-1}=0\).
* A lower loop at \(B_j\) forces \(M_{j-1,j}=0\) if the lower row is red, and \(M_{j,j}=0\) if the lower row is blue.

These conditions follow directly from the literal `present()` predicate. The mixed distinct-triple conditions depend only on the upper row's color. The lower-loop condition is where the lower color changes the argument.

For either row, they imply the table

| Selected ordinary pairs \(m\) | Selected loops \(\ell\) | Required cross zeros |
| ---: | ---: | ---: |
| 0 | \(\ell\) | \(q\ge\ell\) |
| 1 | 0 or 1 | \(q\ge2\) |
| 1 | 2 | \(q\ge3\) |
| 2 | 0 | \(q\ge3\) |
| 2 | 1 | \(q\ge4\) |

For one ordinary pair, its two constraints occupy separate columns for the upper row, or separate rows for the lower row. They need two zeros. If both internally permissible loops are present, one forced loop zero lies outside both constraint supports, giving a third zero.

Two ordinary pairs can be rotated to \(\{0,1\}\) and \(\{1,2\}\). Their constraints occupy three columns or rows, giving at least three zeros. If the unique permissible loop is present, its zero in the shared column or row cannot simultaneously satisfy both constraints there, giving a fourth zero. More explicitly, in the upper case the loop forces \(M_{0,2}=0\); in the lower red case it forces \(M_{2,0}=0\); in the lower blue case it forces \(M_{2,2}=0\). Each lies in just one of the two shared supports.

Every table row gives \(2m+\ell\le q+1\). Applying this to each of the two rows proves \(a+b,c+b\le10\).

## Saturated gradient

At the unit row vector \(\mathbf1\), the checked old link theorem gives

\[
W(\mathbf1)\le80.
\]

For a link attaining 80, put \(h=A\mathbf1\). Then \(\sum_rh_r=80\). If the \(h_r\) are not all 20, there is a positive row derivative and a strict improvement arbitrarily close to \(\mathbf1\).

An exact direction that the lead is studying changes only a row with \(h_r\ge21\). For integer row masses four in every row except five in row \(r\),

\[
W(z)-5\Bigl(\sum_s z_s\Bigr)^2
=8(h_r-20)+(a_r-5)\ge3.
\]

The inequality uses \(a_r\ge0\). This construction still requires an actual legal link with the specified gradient. Neither the original score bound nor this note supplies one.

If instead \(h=20\mathbf1\), then \(C\mathbf1=0\). A negative quadratic direction would already give a local deformation, since

\[
(\mathbf1+t v)^{\mathsf T}C(\mathbf1+t v)
=t^2v^{\mathsf T}Cv.
\]

The row-pair lemma rules out such a direction, as the next argument shows.

## Balanced-gradient closure

Assume \(A\mathbf1=20\mathbf1\). Define

\[
d_r=5-a_r,\qquad w_{rs}=b_{rs}-5.
\]

Then \(d_r=\sum_{s\ne r}w_{rs}\), and \(C\) is the Laplacian with possibly negative edge weights \(w_{rs}\):

\[
v^{\mathsf T}Cv=\sum_{r<s}w_{rs}(v_r-v_s)^2.
\]

The signs in this expression matter: the Laplacian weights are \(b_{rs}-5\), while its off-diagonal matrix entries are \(5-b_{rs}\).

The row-pair bound gives \(w_{rs}\le d_r\). Because each vertex of this four-vertex graph has three incident edges, the other two incident edge weights have nonnegative sum. In particular, two negative edges cannot share an endpoint. If \(w_{12}=-u<0\), then every edge from \(\{1,2\}\) to \(\{3,4\}\) has weight at least \(u\).

If all weights are nonnegative, the Laplacian is positive semidefinite directly. If exactly one edge is negative, set \(v=0\) in the notation of the next paragraph and retain the nonnegative weight of edge \(34\) as a surplus term. If two edges are negative, relabel them \(12\) and \(34\), with weights \(-u,-v\). Each of the four cross edges has weight at least \(m=\max(u,v)\). The core energy is

\[
\begin{aligned}
&m\sum_{i\in\{1,2\},\,j\in\{3,4\}}(x_i-x_j)^2
-u(x_1-x_2)^2-v(x_3-x_4)^2\\
&\quad=m(x_1+x_2-x_3-x_4)^2
+(m-u)(x_1-x_2)^2+(m-v)(x_3-x_4)^2\ge0.
\end{aligned}
\]

All omitted surplus terms have nonnegative coefficients. Thus \(C\succeq0\), proving

\[
W(z)\le5\Bigl(\sum_rz_r\Bigr)^2
\qquad\text{for every real }z,
\tag{3}
\]

and in particular for every positive row-mass vector.

Therefore a score-80 link can escape the row-mass boundary exactly through an unequal row gradient. If a separate checked finite argument excludes that gradient target, every score-80 link is closed for arbitrary row masses. This note does not assert that such an exclusion has been run or established.

For an independent matrix check, whenever \(C\mathbf1=0\), positive semidefiniteness of \(C\) is equivalent to that of any fixed principal \(3\times3\) submatrix. Its diagonal entries are already nonnegative; only three \(2\times2\) principal minors and its determinant remain. The signed-Laplacian proof establishes these conditions structurally and avoids a new finite test.

## Finite representation for every row mass

The arbitrary row-mass problem, including links scoring below 80 at uniform masses, has an exact finite representation without a mass grid. Fix a legal link and its matrix \(C\). An improving nonnegative mass vector exists if and only if, for at least one of the following five supports \(I\),

\[
I\in\bigl\{\{0,1,2\},\{0,1,3\},\{0,2,3\},\{1,2,3\},\{0,1,2,3\}\bigr\},
\]

the principal matrix \(C_I\) satisfies

\[
\det C_I\ne0,
\qquad C_I^{-1}\mathbf1<0
\quad\text{componentwise}.
\tag{4}
\]

For necessity, minimize \(z^{\mathsf T}Cz\) on the nonnegative unit simplex, and choose a negative minimizer with smallest support \(I\). Equation (2) excludes supports of size one and two. Within its support, the minimizer has positive coordinates and satisfies

\[
C_Iz=\lambda\mathbf1,
\qquad\lambda=z^{\mathsf T}C_Iz<0.
\]

The quadratic form is positive definite on the tangent space \(\mathbf1^{\mathsf T}y=0\). It is initially positive semidefinite by minimality. If a nonzero tangent vector had zero quadratic value, stationarity would make the value constant along that line. Moving to a simplex boundary would produce a negative minimizer with smaller support, a contradiction.

Now \(C_I\) is nonsingular. Indeed, \(C_Iy=0\) would give \(\lambda\mathbf1^{\mathsf T}y=z^{\mathsf T}C_Iy=0\), so a nonzero kernel vector would be a tangent null vector. Therefore \(C_I^{-1}\mathbf1=z/\lambda<0\), proving (4).

For sufficiency, set \(u=C_I^{-1}\mathbf1<0\) and \(z=-u>0\). Then \(C_Iz=-\mathbf1\), so \(z^{\mathsf T}C_Iz=-\sum_i z_i<0\).

Condition (4) can be expressed entirely by integer cofactors. Put

\[
D=\det C_I,
\qquad v=-\operatorname{sgn}(D)\operatorname{adj}(C_I)\mathbf1.
\]

It is equivalent to \(D\ne0\) and every coordinate of \(v\) being positive. Moreover,

\[
C_Iv=-|D|\mathbf1,
\qquad v^{\mathsf T}C_Iv=-|D|\sum_i v_i<0.
\tag{5}
\]

Thus a satisfying Boolean link and support directly produce an exact integer mass witness. Since all entries of \(C\) have absolute value at most five, the elementary determinant expansion bounds every coordinate of this witness by

\[
v_i\le150\quad(|I|=3),
\qquad v_i\le3000\quad(|I|=4).
\]

For size three, each adjugate entry is a difference of two products bounded in absolute value by 25, and each coordinate sums three such entries. For size four, each adjugate entry has six products bounded by 125, and each coordinate sums four entries. These are conservative universal bounds.

A three-row witness also gives all four row masses positive. Let \(T=\sum_{i\in I}v_i\), choose \(N=20T+10\), give the selected rows masses \(Nv_i\), and give the omitted row mass one. Using (5) and \(|C_{rs}|\le5\), the full quadratic is at most

\[
-N^2+10NT+5<0.
\]

The selected masses are at most \(9010\cdot150=1351500\); the bound is only a constructive finiteness certificate. A particular witness will usually allow much smaller masses. Applying the strict-extension conversion then produces the requested full rational counterexample if any link satisfies (4).

This is an exact representation of the entire fixed-row-edge, omitted-\(xxi\), arbitrary-positive-row-mass route. It is not a claim that a satisfying link exists. It does not require enumerating a mass box: the target consists of the existing finite legality clauses together with one of five determinant/cofactor sign conditions. A future implementation would need a separately reviewed encoding and explicit execution scope.

## Three-row covering cut

Every triple of rows has six old all-column triples with one label from each row. A missing cross pair with different columns hits exactly one of these six triples, while a same-column missing pair hits none. Therefore

\[
b_{rs}+b_{rt}+b_{st}\le21.
\]

If the top two rows among the selected three have different colors, the three same-column triples are also old edges. They require at least three same-column missing pairs, in addition to the six required different-column missing pairs. In this case

\[
b_{rs}+b_{rt}+b_{st}\le18.
\]

For the retained RBRB order, the stronger bound applies to row triples \(012\), \(013\), and \(123\). The argument only yields 21 for \(023\).

These cuts matter beyond the pair lemma. For example, the abstract profile with all \(a_r=3\), cross counts \(b_{01}=b_{02}=b_{12}=7\), and other cross counts four has uniform score 78 and passes every inequality (1). At masses \((2,2,2,1)\), its formal score is \(255>245\). It cannot be realized by a legal link because its \(012\) cross sum is 21, exceeding the stronger bound 18. This rejected aggregate profile was identified and ruled out by hand, before any proposed execution. It is not a candidate construction.

## Remaining constructive question

The sharp immediate target is a legal score-80 link with unequal row gradients. If that target closes, balanced score-80 links need no further weight search by (3). The five-support cofactor representation still covers finite row-mass gains from a link with a smaller uniform score; the unit-weight single-label and paired-extension exclusions do not by themselves decide those sign conditions.

The row-pair lemma also identifies a structural requirement for any improving row-mass link: an improving support needs at least three rows. Concentrating mass on one row or on a pair of rows cannot work, even when the cross block has more than five selected pairs.
