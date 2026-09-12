# Choosing the cyclic incoming subset

## Result and scope

For the designated-arc family with positive tail types contained in \(\{000,001,111\}\), varying the cyclic incoming subset is an exact finite directed-cut optimization. It gives a legal flip criterion and a transitive-tail restriction on a minimizing representative. A five-label tournament shows that a proper incoming subset can have lower energy than both already excluded endpoint choices. Thus interpolation between those endpoints alone does not prove the complete three-type family.

All statements below allow arbitrary finite support and real nonnegative weights. Delete zero-weight labels before applying statements about the number or ordering of labels. The subset optimization fixes every tail weight and tail arc; it is not an optimization over freely specified scores or flows. No strict density counterexample is supplied.

## Exact subset polynomial

In the complete tournament let \(M\to c\), with weights \(s,z>0\). Both endpoints point to the outgoing group \(P\), of mass \(p\). Every vertex of the incoming group \(I\), of mass \(u\), points to \(M\). Choose a subset \(C\subseteq I\) toward which \(c\) points, and put \(D=I\setminus C\); thus \(D\) points to \(c\). Write

\[
q=w(C),\qquad v=w(D),\qquad u=q+v,
\qquad \delta=s-p>0,\qquad k=\delta+z/2.
\]

The substantive regime is \(s>p>0\). The remaining endpoint and zero-mass cases are covered by the [inverse-split reduction](two-mark-collapse-reduction.md). Let \(e_i\) be the score of \(i\) inside \(I\cup P\), excluding both \(M,c\), and define

\[
J_C=\sum_{i\in C}w_i e_i,
\qquad Q_C=\sum_{i\in C}w_i^2.
\]

The score \(e_i\) is fixed as \(C\) changes. Let

\[
S(C)=\sum_iw_i^3+3\sum_iw_i d_i(C)^2
\]

be the full tournament energy. Relative to \(C=\varnothing\), the score of \(c\) increases from \(p\) to \(p+q\), and each chosen vertex's score decreases from \(s+z+e_i\) to \(s+e_i\). Every other score is unchanged. Therefore

\[
\boxed{S(C)-S(\varnothing)=3z\Psi(C),\qquad
\Psi(C)=q^2-2kq-2J_C.}
\]

For disjoint sets \(X,Y\), write

\[
A_{XY}=\sum_{i\in X,j\in Y\atop i\to j}w_iw_j.
\]

Every internal unordered pair contributes once to the weighted score sum, giving

\[
J_C=\frac{q^2-Q_C}{2}+A_{CD}+A_{CP}.
\]

Consequently the same exact objective is

\[
\boxed{\Psi(C)=Q_C-2kq-2A_{CD}-2A_{CP}.}
\]

The nonempty cut can lower energy below both endpoint choices; neither convex interpolation nor a claim of endpoint minimization follows from this formula.

## Legal endpoint comparison

At \(C=I\), the family is \(001/111\), excluded by [the complete incoming-family theorem](sink-closure.md). At \(C=\varnothing\), it is \(000/111\), a subfamily of [the dominating-arc theorem](dominating-arc.md). Both comparisons retain every actual tail arc and weight.

Subtracting the full-\(I\) objective gives

\[
\boxed{S(C)-S(I)=3z\{2kv-Q_D-2A_{CD}+2A_{DP}\}.}
\]

In particular, \(Q_D\le v^2\), \(A_{CD}\le qv\), and \(A_{DP}\ge0\) imply

\[
S(C)-S(I)\ge3zv(2k-2q-v).
\]

Thus either of the following sufficient conditions excludes a strict counterexample:

\[
2kv-Q_D-2A_{CD}+2A_{DP}\ge0,
\]

\[
q+u=2q+v\le2(s-p)+z.
\]

To connect this comparison to a template, use the inverse split \((w_a,w_b,w_c)=(p,s-p,z)\). The numerator is

\[
F(C)=N^3-S(C)+3zp^2,
\qquad N=s+z+p+u.
\]

All tail types remain in \(\{000,001,111\}\), so eligible saturation stays legal throughout each change of \(C\). No type \(101\) occurs. The optimized split dominates every other split of the same positive merged weight. Hence the energy comparisons apply to every legal edge subset and every core split represented by this family.

## Necessary structure at a minimizing subset

For fixed tail data, choose a subset \(C\) minimizing \(S(C)\), equivalently \(\Psi(C)\), among the finitely many subsets of \(I\). Put \(\theta=q-k\). Single removals and additions give

\[
e_i\ge\theta-\frac{w_i}{2}\quad(i\in C),
\qquad
e_j\le\theta+\frac{w_j}{2}\quad(j\in D).
\]

Indeed, removing \(i\) changes \(\Psi\) by

\[
w_i\{-2q+w_i+2k+2e_i\},
\]

and adding \(j\) changes it by

\[
w_j\{2q+w_j-2k-2e_j\}.
\]

Each change must be nonnegative. If \(i\in C,j\in D\) have equal positive weight, exchanging them preserves \(q\) and yields the further condition \(e_i\ge e_j\).

Suppose now \(q\le k\), and set \(\eta=k-q\ge0\). The addition inequality becomes

\[
\boxed{w_j\ge2\eta+2e_j\qquad(j\in D).}
\]

For any arc \(j\to\ell\) inside \(D\), this gives \(w_j\ge2w_\ell>w_\ell\). Every arc points from a strictly larger weight to a smaller one. Therefore the tournament on \(D\) is transitive. Order it as \(D_1\to D_2\to\cdots\to D_m\). Its actual scores then give

\[
w_j\ge2\eta+2\sum_{\ell>j}w_\ell
+2\sum_{i\in C\cup P\atop D_j\to i}w_i.
\]

For suffix masses \(R_j=\sum_{\ell\ge j}w_\ell\), one has \(R_j\ge2\eta+3R_{j+1}\). If \(D\) is nonempty, it follows that

\[
\boxed{v\ge\eta(3^m-1),\qquad
w_1\ge\frac{2v+2\eta}{3}.}
\]

The second bound follows directly from the first label's inequality \(w_1\ge2\eta+2(v-w_1)\). It remains meaningful at \(\eta=0\). For \(\eta>0\), a nonempty \(D\) with \(v<8\eta\) has only one label.

These restrictions concern a subset-minimizing representative, not every input template. If a counterexample exists for fixed tail weights and directions, replacing its subset by a minimizer preserves or increases its optimized inverse-split numerator. The minimizing subset must then be proper and nonempty, because both endpoints are excluded. If \(q\le k\), it must also satisfy the transitive and weight inequalities above. This does not prove that every input containing a directed cycle in \(D\) is already excluded.

## Actual interpolation obstruction

Take labels \((M,c,A,B,P)\) with weights

\[
(2,1,2,2,1).
\]

Fix \(M\to c\), \(M,c\to P\), \(A,B\to M,P\), and \(A\to B\). Only the two pairs \(cA,cB\) vary with \(C\subseteq\{A,B\}\). The fixed tail scores are \((e_A,e_B)=(3,1)\), and \(k=3/2\). The cubic weight sum is \(26\). Direct arithmetic gives:

| Chosen \(C\) | Full scores \((d_M,d_c,d_A,d_B,d_P)\) | Weighted square sum | Energy \(S(C)\) |
| --- | --- | ---: | ---: |
| \(\varnothing\) | \((2,1,6,4,0)\) | 113 | 365 |
| \(\{A\}\) | \((2,3,5,4,0)\) | 99 | 323 |
| \(\{B\}\) | \((2,3,6,3,0)\) | 107 | 347 |
| \(\{A,B\}\) | \((2,5,5,3,0)\) | 101 | 329 |

Thus the unique minimum occurs at a proper nonempty subset and lies below both closed endpoint values. Nevertheless \(N=8\), \(p=z=1\), and

\[
S(\{A\})-\frac49N^3-3zp^2=\frac{832}{9}>0.
\]

Its legal six-label inverse split has numerator \(F=192\), density \(3/8\), and strict counterexample margin \(9F-5N^3=-832\). The example is an obstruction to endpoint interpolation alone, not to a stronger density bound. It is already inside the established finite-support exclusion.

## Verification boundary

The subset identity, local changes, transitive-tail proof, and fixture arithmetic were derived analytically and independently checked within the review branch. The fixture table is direct score arithmetic, not a retained software receiver result. No mathematical program, optimizer, source replay, or search was executed to produce this note. The root's separate incoming-profile checker will include the fixed fixture; its execution and receiver coverage belong to that producer's record, not to this analytic note.

The whole \(\{000,001,111\}\) family remains open in this analysis. The statements established here are the legal flip criteria, necessary structure at a minimizing subset, and an actual obstruction to using the two endpoint families alone.
