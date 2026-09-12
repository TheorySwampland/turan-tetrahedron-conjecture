# Row count geometry review

## Status

Lacia independently checked [the final row count geometry note](row-count-geometry.md) against the literal `present()` rule in [the frozen row-link model](row-link-model.py). The reviewed main-note SHA256 is `1e89fa32c3a1c9ec2db0c1ff499108f99a3af5e329eb2d74c39dd81e6ee91547`, supplied by the lead after the final link-only change. The mathematical review is PASS. No mathematical program, enumeration, native solver, proof checker, or determinant evaluation was run for this review. An independent analytic subagent checked the joint pair bound and the RBR saturation argument below; the lead independently checked the exceptional nine-triple cover.

The exceptional three-row cross bound improves from 21 to 18. The new joint pair bounds also exclude aggregate matrices that pass the previously recorded cuts. All three explicit noncopositive matrices in the main note are relaxation obstructions, not legal links. A universal three-row unit-score bound of 45 is not established here. Only the exceptional cross-sum improvement is assigned to the next encoding batch; the other proved implications remain unencoded.

## Cover

Write the exceptional rows \(0,2,3\) as \(A,B,C\); their colors are red, red, blue. Columns are in \(\mathbb Z/3\mathbb Z\). Consider the nine old triples with column vectors

\[
T_i^A=(i-1,i,i),\qquad
T_i^B=(i,i-1,i),\qquad
T_i^C=(i,i,i-1),\qquad i\in\mathbb Z/3\mathbb Z.
\]

All nine triples are present. The highest vertex of the repeated-column pair is red, so its singleton predecessor column is permitted. If the singleton lies in the blue bottom row, the two lowest positions have different columns; thus the final exceptional deletion in `present()` does not apply. Otherwise, both occupied columns have highest vertices red, so that deletion again does not apply.

Their constituent pairs partition the 27 cross pairs between these three rows. A same-column cross pair with columns \(i,i\) occurs uniquely with remaining column \(i-1\). For a distinct-column pair, write its unordered column set uniquely as \(\{i,i-1\}\); it occurs uniquely with remaining column \(i\).

Each old triple permits at most two selected link pairs. Summing its nine inequalities therefore gives

\[
\boxed{b_{02}+b_{03}+b_{23}\le18.}
\]

Together with the previously proved bounds on \(012,013,123\), every three-row cross sum is now at most 18. This proof concerns ordinary old triples with one vertex in each row; it does not require a hypothesis on the diagonal scores.

## Pair

Normalize the upper row to red by reflecting columns and exchanging colors when necessary. Write \(q=9-b\) for its cross-matrix zero count, and let \(m_A,m_B\) count selected ordinary pairs and \(\ell_A,\ell_B\) count selected loops.

An upper loop at \(i\) forces zero \((i,i-1)\). A lower red loop at \(j\) forces zero \((j-1,j)\); a lower blue loop forces zero \((j,j)\). All loop-forced cells belonging to these two rows are distinct. Consequently,

\[
\ell_A+\ell_B\le q.
\]

An ordinary upper pair \(\{i,i+1\}\) requires zeros in both columns \(i+1,i-1\), with row coordinates drawn from \(\{i,i+1\}\). An ordinary lower pair \(\{j,j+1\}\) requires zeros in both rows \(j+1,j-1\), with column coordinates drawn from \(\{j,j+1\}\).

With \(q=2\), both rows cannot contain an ordinary pair. Otherwise, their two zero cells force

\[
\{j+1,j-1\}=\{i,i+1\},
\]

so \(j=i-1\). The permitted lower column set is then \(\{i-1,i\}\), which excludes the required upper zero column \(i+1\). One row also cannot contain two ordinary pairs with \(q=2\), because they require zeros in all three columns or all three rows. Thus \(m_A+m_B\le1\). With \(q\le1\), neither row can contain an ordinary pair.

Since \(a+c=2(m_A+m_B)+\ell_A+\ell_B\), this proves the universal implications

\[
\boxed{
b=7\Longrightarrow a+c\le4,\qquad
b=8\Longrightarrow a+c\le1,\qquad
b=9\Longrightarrow a=c=0.
}
\]

These bounds hold for either color in either ordered row. In particular, the proposed opposite-color exclusion of \(b=7,a=c=3\) follows from the stronger bound \(a+c\le4\).

The stated linear consequence \(3(a+c)+8b\le72\) is also valid. The respective upper bounds on its left side for \(b\le5\), \(b=6\), \(b=7\), \(b=8\), and \(b=9\) are \(70,72,68,67,72\). For the first two cases, the old diagonal and ordered-pair inequalities suffice.

## Saturation

For the ordered RBR rows \(0,1,2\), the following stronger conditional statement holds:

\[
a_0=a_1=a_2=4,\qquad b_{01}=b_{02}=6
\quad\Longrightarrow\quad
\boxed{b_{12}\le4.}
\]

A row of score four has exactly one of two forms: type \(P\), with one ordinary pair and two loops; or type \(E\), with two ordinary pairs and no loops.

For a pair of score-four rows with \(b=6\), exactly three cross cells are zero. Their types must differ. Two type \(P\) rows would require four distinct loop-forced zeros. For two type \(E\) rows, normalize the upper ordinary pairs to \(e_0=\{0,1\}\) and \(e_1=\{1,2\}\). The upper requirements occupy all three columns, while the lower requirements occupy all three rows. With only three zeros this forces

\[
Z=\{(0,1),(1,2),(2,0)\}.
\]

But this pattern permits no ordinary lower pair: lower pair \(e_j\) requires a zero in row \(j+1\) and columns \(j,j+1\), whereas the sole zero in that row has column \(j+2\).

For an upper red and lower blue pair, the upper type must be \(P\). Indeed, upper type \(E\) with pairs \(e_0,e_1\) forces the sole column-two zero to be \((1,2)\), and its column-zero zero to have row one or two. Thus its three zeros can contain at most one diagonal cell. Lower blue type \(P\) requires two diagonal zeros, a contradiction.

Apply this to rows \(0,1\): row zero is type \(P\), and row one is type \(E\). The pair \(0,2\) then forces row two to be type \(E\). Normalize row zero to ordinary pair \(e_0\) and loops zero and two. In each cross block from row zero, its loops force zeros \((0,2),(2,1)\). Its ordinary pair requires one more zero in column one. Since lower type \(E\) requires a zero in every row, the third zero is \((1,1)\). Therefore both cross blocks have exactly

\[
Z=\{(0,2),(1,1),(2,1)\},
\]

and both lower rows have ordinary pairs \(e_0,e_1\).

Write these three rows as \(A,B,C\). The present old triples

\[
A_0B_0C_0,\qquad A_1B_0C_2,\qquad
A_1B_2C_0,\qquad A_2B_2C_2
\]

force distinct zeros \(00,02,20,22\) in the \(B,C\) cross block. The first and last triples are present because their first two row colors differ; the other two have three distinct columns. Their two pairs incident to \(A\) are selected by the displayed cross pattern.

Finally, \(B_1B_2C_1\) is an old edge. Its repeated-column highest vertex is blue and permits singleton column two. The highest vertices in both occupied columns are blue, so the final exceptional deletion does not apply. Since ordinary pair \(B_1B_2\) is selected, this triple requires another zero at \(11\) or \(21\), outside the four already forced cells. At least five cross pairs are absent, proving \(b_{12}\le4\).

The main note's resulting copositive identity is exact:

\[
x^2+y^2+z^2-2xy-2xz+2(5-b_{12})yz
=(x-y-z)^2+2(4-b_{12})yz\ge0.
\]

This review does not assert the analogous conditional statement for every ordering of the center row; only the displayed RBR case has received the complete independent check above.

## Aggregate

The three matrices below use the main note's numbering. Their entries do not by themselves specify legal old-pair links.

The first matrix is

\[
A^{(1)}=
\begin{pmatrix}
3&4&7&7\\
4&3&4&4\\
7&4&3&7\\
7&4&7&3
\end{pmatrix}.
\]

Its unit score is 78, its diagonal sum is 12, and its three-row cross sums are \(15,15,21,15\) in order \(012,013,023,123\). It passes the initial row-cone cuts. At \(z=(2,1,2,2)\), its formal row-link score is \(255>245\). Equivalently,

\[
z^{\mathsf T}(5J-A^{(1)})z=26-48+12=-10.
\]

The new exceptional cross bound excludes it. Its cross-seven pairs also violate the new joint pair bound.

The second matrix is

\[
A^{(2)}=
\begin{pmatrix}
4&6&6&5\\
6&4&5&5\\
6&5&4&5\\
5&5&5&3
\end{pmatrix}.
\]

Its unit score is 79 and its diagonal sum is 15. It passes all strengthened cross bounds and the new joint pair bounds. For \(C^{(2)}=5J-A^{(2)}\),

\[
z=(3,2,2,1),\qquad
z^{\mathsf T}C^{(2)}z
=9+4+4+2-12-12=-5.
\]

Thus its formal row-link score is \(325>320\). Its \(012\) unit subset score is 46. However, it violates the independently proved saturation implication above: \(b_{12}=5\) is impossible when \(a_0=a_1=a_2=4\) and \(b_{01}=b_{02}=6\). It cannot be a legal link matrix.

The third matrix is

\[
A^{(3)}=
\begin{pmatrix}
3&7&6&5\\
7&3&5&5\\
6&5&3&5\\
5&5&5&4
\end{pmatrix}.
\]

Its unit score is 79 and its diagonal sum is 13. It passes the old diagonal and ordered-pair bounds and all strengthened cross bounds. Its three-row unit subset scores, in order \(012,013,023,123\), are \(45,44,42,40\). Nevertheless,

\[
z=(2,2,1,1),\qquad
z^{\mathsf T}(5J-A^{(3)})z
=8+8+2+1-16-4=-1.
\]

Its formal row-link score is \(181>180\). It is excluded by the new joint pair bound: \(b_{01}=7\), but \(a_0+a_1=6>4\).

These examples establish gaps in the older aggregate relaxation. They neither produce a counterexample nor show that the aggregate system with the new implications remains noncopositive.

## Boundary

The proposed universal three-row unit-score bound

\[
a_r+a_s+a_t+2(b_{rs}+b_{rt}+b_{st})\le45
\]

remains unproved here. The main note correctly treats it as hypothetical. Its third aggregate example satisfies those hypothetical bounds and still has a negative weighted quadratic direction, so that extra family of inequalities alone would not close the older aggregate relaxation. No complete closure of the system containing all newly proved implications is asserted.
