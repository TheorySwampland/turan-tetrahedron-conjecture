# Row cofactor preflight

## Status

This is an algebraic preflight specification for the complete five-support criterion in [row mass mechanism](row-mass-mechanism.md). Lacia read `ENTRY.md` in full and preserved the existing source and report files. No mathematical program, circuit generator, enumeration, native solver, or proof checker was run in preparing this note.

The shared kernel, support embedding, sign test, and stated bit widths are correct for the symmetric row matrix. An independent analytic collaborator checked the determinant expansion, cofactor identity, embedding, and bounds. Actual Boolean gates, source implementation, prescribed computational controls, and execution remain separate work.

## Input contract

For each Boolean old-pair link, construct the symmetric row matrix \(C=5J-A\). Even before imposing link legality, each row diagonal count \(A_{rr}\) lies between zero and nine, and each cross count \(A_{rs}\) lies between zero and nine. Consequently every raw matrix entry satisfies

\[
-4\le C_{rs}\le5.
\]

The smaller legal diagonal range \(0\le C_{rr}\le5\) is unnecessary for arithmetic correctness. A signed four-bit representation holds every raw entry. If the count \(A_{rs}\) is stored as an unsigned four-bit quantity, it must not first be interpreted as signed: counts eight and nine remain positive counts. Computing \(5-A_{rs}\) modulo 16 and then interpreting the four-bit result as signed gives the correct value in \([-4,5]\).

The kernel requires symmetry. Every row-count assignment and the support embedding below preserve it, independently of the legality clauses.

## Support selector

Choose exactly one of five supports: all four rows, or one of the four three-row principal supports. For the full support use \(B=C\). For the support omitting row \(q\), use the symmetric matrix

\[
B_{ij}=
\begin{cases}
C_{ij},&i,j\ne q,\\
-1,&i=j=q,\\
0,&\text{exactly one of }i,j\text{ equals }q.
\end{cases}
\]

After a simultaneous row and column permutation, this is \(C_I\oplus[-1]\). A one-hot representation must enforce exactly one choice; an encoded five-valued selector must exclude unused values. Either representation must make every selected entry a function of that single choice. A disjunction permitting an uncontrolled blend of multiple supports would change the problem.

For \(d=\det C_I\) and \(s=\operatorname{adj}(C_I)\mathbf1\), the embedded matrix satisfies

\[
\det B=-d,
\qquad
\operatorname{adj}(B)\mathbf1=(-s,d),
\qquad
B^{-1}\mathbf1=(C_I^{-1}\mathbf1,-1)
\]

whenever \(d\ne0\). Thus requiring all four coordinates of \(B^{-1}\mathbf1\) to be strictly negative gives exactly the three-coordinate criterion. The dummy coordinate adds no restriction.

Together with the previously proved exclusion of one- and two-row improving supports, this single selected kernel represents the complete five-support criterion. It is not limited to links attaining score 80 at uniform masses.

## Shared minor kernel

Index rows and columns by \(0,1,2,3\). Define the six top-row minors and six bottom-row minors by

\[
T_{ij}=B_{0i}B_{1j}-B_{0j}B_{1i},
\qquad
U_{ij}=B_{2i}B_{3j}-B_{2j}B_{3i}
\quad(i<j).
\]

Symmetry gives \(U_{01}=T_{23}\), so only eleven distinct two-by-two minors are needed. The determinant is

\[
\begin{aligned}
D={}&T_{01}U_{23}-T_{02}U_{13}+T_{03}U_{12}\\
&+T_{12}U_{03}-T_{13}U_{02}+T_{23}U_{01}.
\end{aligned}
\tag{1}
\]

This is Laplace expansion on the first two rows. The signs in column-pair order \(01,02,03,12,13,23\) are \(+,-,+,+,-,+\).

For a four-vector \(x\) and a six-minor vector \(M\), define

\[
\begin{aligned}
f(x,M)={}&(x_1-x_0)M_{23}+(x_0-x_2)M_{13}
+(x_3-x_0)M_{12}\\
&+(x_2-x_1)M_{03}+(x_1-x_3)M_{02}
+(x_3-x_2)M_{01}.
\end{aligned}
\tag{2}
\]

Write \(r_i\) for row \(i\) of \(B\). The required vector of adjugate row sums is

\[
N=\operatorname{adj}(B)\mathbf1
=\bigl(f(r_1,U),-f(r_0,U),f(r_3,T),-f(r_2,T)\bigr).
\tag{3}
\]

To verify (2), sum the four signed three-by-three cofactors along one row, expand each on its remaining upper or lower row, and collect coefficients of the six two-by-two minors. Formula (3) initially gives cofactor row sums. The cofactor matrix is symmetric because \(B\) is symmetric, so these are precisely adjugate row sums.

This symmetry condition must also govern arithmetic controls. On a general nonsymmetric matrix, (3) gives adjugate **column** sums instead. For example, with \(B=I_4+E_{01}\), the column-replaced Cramer vector is \((0,1,1,1)\), while (3) returns \((1,0,1,1)\). This is a diagnostic example of the kernel's symmetry precondition, not a failing control for the actual symmetric model.

The kernel uses at most 52 scalar multiplications before constant or square simplification: 22 for eleven minors, six for (1), and 24 for the four applications of (2). Its independent integer oracle can use Leibniz expansion of the determinant and four separate Cramer determinants obtained by replacing column \(i\) with \(\mathbf1\). These column-replaced matrices may themselves be nonsymmetric; only the oracle evaluates them. Their determinants equal \(N_i\).

## Signed width

The proposed six-term evaluation schedule has the following conservative bounds. Every bound applies to every raw primary assignment and every selected support, without using link legality.

| Quantity | Absolute bound | Proposed signed width |
| --- | ---: | ---: |
| Matrix entry | 5 | 4 |
| Difference of entries | 10 | 5 |
| Product of two entries | 25 | 8 |
| Two-by-two minor | 50 | 7 |
| Product of two minors | 2500 | 14 |
| Partial sum in (1) | 15000 | 15 |
| Difference times minor | 500 | 12 |
| Partial sum in (2) | 3000 | 13 |
| Final \(D\) | 15000 | 15 |
| Final \(N_i\) | 3000 | 13 |

For (1), any partial sum of its six signed products has absolute value at most \(6\cdot2500\). For (2), the analogous bound is \(6\cdot500\). These bounds cover sequential accumulation as well as a tree of additions. The final unary signs in (3) also fit within thirteen bits. Signed sixteen-bit arithmetic is therefore a safe common width, while the displayed narrower widths suffice for the specified schedule.

Operands must be sign-extended before a wider signed addition or subtraction. A four-by-four signed product naturally uses eight bits, a seven-by-seven product uses fourteen, and a five-by-seven product uses twelve; these full product widths are correct for every possible bit pattern at their respective operand widths. The smaller seven-bit minor and the fifteen- and thirteen-bit accumulation outputs use the proved input bounds.

There is no requirement to multiply determinant and cofactor values. Such a product can have absolute value up to \(15000\cdot3000=45000000\), which exceeds sixteen-bit range. The direct sign predicate below avoids this operation entirely.

For a three-row support, the three actual-row coordinates of \(N\) have the sharper bound 150, but the dummy coordinate equals \(\det C_I\) and has the separate conservative bound 750. The uniform kernel bound 3000 covers all four coordinates.

## Strict sign gate

The acceptance predicate is

\[
\bigl(D>0\ \land\ N_0,N_1,N_2,N_3<0\bigr)
\quad\lor\quad
\bigl(D<0\ \land\ N_0,N_1,N_2,N_3>0\bigr).
\tag{4}
\]

Equivalently, require \(D\ne0\), every \(N_i\ne0\), and opposite signs for \(D\) and each \(N_i\). In two's complement, a negative value is detected by its sign bit, while a strictly positive value additionally requires at least one nonzero bit. A sign-bit comparison alone cannot exclude zero determinants or zero cofactors.

Neither negative determinant alone nor a negative sum of inverse coordinates suffices. All four coordinates in (4) must meet the same strict sign branch.

## Prescribed arithmetic control

The following eight symmetric controls have hand-derived expectations and lie within the raw entry bound. They test the arithmetic predicate independently of whether their matrix is realizable by a legal link.

Let

\[
P=
\begin{pmatrix}
1&-1&-1\\
-1&1&0\\
-1&0&1
\end{pmatrix},
\qquad
Z=
\begin{pmatrix}
1&-1&0\\
-1&0&-1\\
0&-1&0
\end{pmatrix}.
\]

Here \(\det P=-1\), \(P^{-1}\mathbf1=(-3,-2,-2)\), \(\det Z=-1\), and \(Z^{-1}\mathbf1=(0,-1,-1)\).

| Selected kernel matrix \(B\) | \(D\) | \(N=\operatorname{adj}(B)\mathbf1\) | Predicate |
| --- | ---: | --- | --- |
| \(I_4\) | 1 | \((1,1,1,1)\) | Reject |
| \(-I_4\) | 1 | \((-1,-1,-1,-1)\) | Accept |
| \(0_{4\times4}\) | 0 | \((0,0,0,0)\) | Reject |
| \(J_4-4I_4\) | 0 | \((-64,-64,-64,-64)\) | Reject |
| \(2I_4-J_4\) | -16 | \((8,8,8,8)\) | Accept |
| \(P\oplus[-1]\) | 1 | \((-3,-2,-2,-1)\) | Accept |
| \(Z\oplus[-1]\) | 1 | \((0,-1,-1,-1)\) | Reject |
| \(\operatorname{diag}(-1,-1,-1,1)\) | -1 | \((1,1,1,-1)\) | Reject |

For \(J_4-4I_4\), the matrix has one zero eigenvalue and three eigenvalues \(-4\); its adjugate is \(-16J_4\). This singular control is particularly useful because all four cofactors are strictly negative. A gate that checks only opposite sign bits could incorrectly accept it with determinant zero.

For \(2I_4-J_4\), the eigenvalues are \(-2,2,2,2\), and the all-one vector has inverse image \(-\mathbf1/2\), giving the stated determinant and cofactor vector.

The table is a specification of expected results, not an execution report. A fixed preflight may compare the circuit with the independent integer oracle on these controls, check its primitive one-bit gate truth tables, and check all 256 input pairs of its four-by-four signed multiplier if those prescribed checks are in the lead's execution scope. This note does not run or authorize an additional batch.

## Selector and clone control

A selector control should verify that the omitted row's original diagonal and cross entries are replaced. For example, form

\[
C_*=
\begin{pmatrix}
1&-1&-1&5\\
-1&1&0&5\\
-1&0&1&5\\
5&5&5&5
\end{pmatrix}.
\]

The selector omitting row 3 must produce \(P\oplus[-1]\), which has the accepting values in the table. The full-support selector instead has

\[
\det C_*=-180,
\qquad \operatorname{adj}(C_*)\mathbf1=(0,0,0,-36),
\]

and rejects. These follow by using \(P^{-1}\mathbf1=(-3,-2,-2)\) in the last-row block equation: the full inverse image of \(\mathbf1\) is \((0,0,0,1/5)\). Simultaneous row and column permutations place the omitted coordinate in each of the four positions, giving exact expected selector behavior without changing the arithmetic oracle.

An actual old-label clone link has \(A=5J\), hence \(C=0\), by its equality polynomial for every balanced row mass. Its full-support matrix and every embedded three-support matrix have determinant zero. A fixed actual clone fixture therefore provides a legal rejected control connecting primary link bits, row counts, selector behavior, and the arithmetic predicate.

## Exact certificate conversion

If a legal link and selected kernel satisfy (4), recompute \(D\) and \(N\) in exact integer arithmetic before exporting a candidate. Set

\[
v=-\operatorname{sgn}(D)N>0.
\]

For full support, these are already positive integer old-row masses, and

\[
Cv=-|D|\mathbf1,
\qquad v^{\mathsf T}Cv=-|D|\sum_r v_r<0.
\]

For a three-row support, discard the dummy coordinate. The remaining vector is exactly \(-\operatorname{sgn}(\det C_I)\operatorname{adj}(C_I)\mathbf1\), with positive integer entries at most 150. The dummy value must not be used as the omitted real row's mass: its cross entries were artificially removed in the kernel.

To recover all four positive row masses, let \(T\) be the sum of the three retained coordinates and set \(R=20T+10\). Give each retained row mass \(Rv_i\), and give the omitted row mass one. The original full matrix then has quadratic value at most

\[
-R^2+10RT+5<0.
\]

In either support case, write the resulting integer masses as \(z\), put \(S=\sum_rz_r\), and compute the positive integer gap

\[
\delta=-z^{\mathsf T}Cz=W(z)-5S^2\ge1.
\]

Give every cell in row \(r\) old weight \(2Sz_r\), append one new label of weight one, and insert its old-pair edges exactly according to the accepted link. Omit every \(xxi\). The resulting margin is

\[
9K'-5(Q')^3
=27\delta(2S)^2-45S(2S)-5
\ge18S^2-5>0.
\]

The full repeated-label receiver must validate the exported object independently. This conversion is conditional on a satisfying legal link; the arithmetic controls in this note are not counterexample certificates.
