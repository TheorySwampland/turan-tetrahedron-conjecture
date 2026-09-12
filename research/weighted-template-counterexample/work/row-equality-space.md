# Row equality space

## Status

Lacia derived the following obstruction by hand from the literal `present()` predicate in [row-link-model.py](row-link-model.py). An independent analytic subagent reproduced every codegree block, the weighted Fourier factorization, and the local equality argument. No mathematical program, import, finite enumeration, native solver, or proof checker was executed for this note.

For the fixed twelve-label red/blue/red/blue template, the positive row-homogeneous equality cone is an entire connected component of its positive equality locus. Near any positive point of that cone, equality requires the three weights in each row to remain equal. Thus no continuous positive equality deformation from the existing row-homogeneous seed provides a new equality mechanism.

This does not classify disconnected equality components, boundary points with zero weights, or remote weights with larger density. It supplies no counterexample.

## Numerator and perturbation

Rows are indexed by \(r=0,1,2,3\), with colors red, blue, red, blue; columns lie in \(\mathbb Z/3\mathbb Z\). Let \(x_{r,c}\) be the twelve label masses. The ordered-triple convention includes the repeated-label terms of the retained receiver:

\[
K(x)=\sum_{i,j,k}\mathbf1_{\{ijk\text{ is present}\}}x_i x_j x_k,
\qquad
Q(x)=\sum_i x_i,
\qquad
F(x)=K(x)-\frac59Q(x)^3.
\]

Thus \(F>0\) is the strict density target. Write a row-homogeneous vector as \(\bar z_{r,c}=z_r\), where \(z_r>0\), and put \(S=\sum_rz_r\). The retained [row mass identity](row-mass-mechanism.md) gives

\[
Q(\bar z)=3S,
\qquad
K(\bar z)=15S^3,
\qquad
F(\bar z)=0.
\]

The cyclic column symmetry makes the three derivatives of \(F\) in each row equal at \(\bar z\). Differentiating the identity \(F(\bar z)=0\) in that row then gives

\[
\nabla F(\bar z)=0.
\]

Decompose any real perturbation into its row means and a vector \(y\) with zero sum within every row. With \(\omega=e^{2\pi i/3}\), there is a unique \(u\in\mathbb C^4\) such that

\[
y_{r,c}=u_r\omega^c+\overline{u_r}\omega^{-c},
\qquad
\sum_{r,c}y_{r,c}^2=6\sum_r|u_r|^2.
\]

The four real row-mean directions are handled by the exact equality identity. The vector \(u\) describes the remaining eight real directions.

## Codegree block

Define the weighted codegree matrix

\[
B_{ij}(z)=\sum_k\mathbf1_{\{ijk\text{ is present}\}}\bar z_k.
\]

Repeated labels remain included in this definition, and

\[
\nabla^2K(\bar z)=6B(z).
\]

For a circulant block, use the convention

\[
\operatorname{circ}(a,b,c)_{i,j}=
\begin{cases}
a,&j=i,\\
b,&j=i+1,\\
c,&j=i-1.
\end{cases}
\]

Put \(z=(\alpha,\beta,\gamma,\delta)\). Directly from the predicate,

\[
B_{rr}=\operatorname{circ}(S,2S,2S),
\qquad B_{sr}=B_{rs}^{\mathsf T},
\]

and the upper blocks have the following first rows.

| Row pair | Same column | Next column | Previous column |
| --- | --- | --- | --- |
| \(01\) | \(S+\beta+\gamma+\delta\) | \(S+\alpha\) | \(2S\) |
| \(02\) | \(S+\beta\) | \(S+\alpha+\gamma+\delta\) | \(2S\) |
| \(03\) | \(S+\beta+\delta\) | \(S+\alpha+\gamma\) | \(2S\) |
| \(12\) | \(S+\gamma+\delta\) | \(2S\) | \(S+\alpha+\beta\) |
| \(13\) | \(S+\gamma\) | \(2S\) | \(S+\alpha+\beta+\delta\) |
| \(23\) | \(S+\delta\) | \(S+\alpha+\beta+\gamma\) | \(2S\) |

Every block has row sum \(5S\). At unit row masses, the off-row first rows are respectively \((7,5,8),(5,7,8),(6,6,8),(6,8,6),(5,8,7),(5,7,8)\).

The following counting argument establishes the table without enumerating label triples. For a diagonal entry \(B_{r_c,r_c}\), let \(U_r\) be the total mass of higher rows of the opposite color. Same-column third labels contribute \(U_r\). Third labels in the allowed neighboring column contribute \(S-U_r\), because the final exclusion removes precisely the higher opposite-color singletons. This gives \(S\). For two different columns in the same row, third labels in the missing column contribute \(S\); for each third row, exactly one choice among the two occupied columns is present, contributing another \(S\).

For \(r<s\), write \(\chi_t\) for row \(t\)'s color. The same-column entry is

\[
S+\sum_{r\le t<s:\,\chi_t\ne\chi_r}z_t
+\mathbf1_{\{\chi_s\ne\chi_r\}}\sum_{t\ge s}z_t.
\]

The next-column entry is \(2S\) if the upper row \(r\) is blue. If it is red, that entry is

\[
S+\sum_{t<r:\,\chi_t=\mathrm B}z_t
+\sum_{t<s:\,\chi_t=\mathrm R}z_t
+\mathbf1_{\{\chi_s=\mathrm R\}}\sum_{t\ge s}z_t.
\]

The previous-column formula follows by exchanging red and blue. These formulas specialize to the six rows of the table.

## Fourier factorization

The eigenvalue of \(\operatorname{circ}(a,b,c)\) on the column mode \(\omega^c\) is \(a+b\omega+c\omega^2\). Let \(D(z)\) be the negative of the resulting \(4\times4\) Hermitian block of \(B(z)\). Its diagonal entries are \(S\), and its upper entries are

\[
\begin{aligned}
D_{01}&=\alpha+(\beta+\gamma+\delta)\omega,
&D_{02}&=\alpha+\gamma+\delta+\beta\omega,\\
D_{03}&=\alpha+\gamma+(\beta+\delta)\omega,
&D_{12}&=\alpha+\beta+(\gamma+\delta)\omega^2,\\
D_{13}&=\alpha+\beta+\delta+\gamma\omega^2,
&D_{23}&=\alpha+\beta+\gamma+\delta\omega.
\end{aligned}
\]

These entries admit the exact factorization

\[
D(z)=T^*\operatorname{diag}(\alpha,\beta,\gamma,\delta)T,
\qquad
T=
\begin{pmatrix}
1&1&1&1\\
1&\omega&\omega&\omega\\
1&\omega&1&1\\
1&\omega&1&\omega
\end{pmatrix}.
\tag{1}
\]

Equivalently,

\[
\begin{aligned}
u^*D(z)u={}&\alpha|u_0+u_1+u_2+u_3|^2\\
&+\beta|u_0+\omega u_1+\omega u_2+\omega u_3|^2\\
&+\gamma|u_0+\omega u_1+u_2+u_3|^2\\
&+\delta|u_0+\omega u_1+u_2+\omega u_3|^2.
\end{aligned}
\tag{2}
\]

Subtracting suitable rows of \(T\) isolates its last three coordinates with coefficient \(1-\omega\). Hence

\[
|\det T|^2=|1-\omega|^6=27,
\qquad
\det D(z)=27\alpha\beta\gamma\delta>0.
\]

All four coefficients in (2) are positive, so \(D(z)\succ0\). At unit row masses, an additional check takes the first diagonal pivot \(4\); its Schur complement is

\[
\begin{pmatrix}
9/4&3/4&3/2\\
3/4&9/4&3/2\\
3/2&3/2&3
\end{pmatrix},
\]

which is positive definite and has determinant \(27/4\).

## Equality obstruction

Since \(Q(y)=0\), the quadratic term of \(F\) in the transverse direction is

\[
\frac12y^{\mathsf T}\nabla^2F(\bar z)y
=3y^{\mathsf T}B(z)y
=-18u^*D(z)u<0
\qquad(y\ne0).
\tag{3}
\]

Differentiating \(\nabla F(\bar z)=0\) along the row-homogeneous cone shows that its four linear directions lie in the Hessian kernel. Equation (3) shows that these are the entire kernel. With total mass fixed, that kernel has dimension three. The cubic polynomial vanishes identically along these kernel directions because sufficiently small changes stay within the known equality cone. First derivatives alone would miss this restriction, since the entire gradient vanishes at equality.

Equation (3) proves more than the absence of a linear extra direction. Let \(M\) be the positive row-homogeneous cone and \(W\) the real subspace whose entries sum to zero within each row. At any fixed \(\bar z_0\in M\), negative definiteness and continuity give a neighborhood in \(M\) and a constant \(\lambda>0\) such that

\[
y^{\mathsf T}\nabla^2F(\bar z)y\le-\lambda\|y\|^2
\qquad(y\in W).
\]

The exact cubic Taylor expansion is

\[
F(\bar z+y)
=\frac12y^{\mathsf T}\nabla^2F(\bar z)y+F(y).
\]

The fixed cubic satisfies \(|F(y)|\le C\|y\|^3\) for some \(C\). After shrinking the neighborhood,

\[
F(\bar z+y)\le-\frac{\lambda}{4}\|y\|^2,
\]

with equality precisely when \(y=0\). Thus every positive homogeneous equality point has a neighborhood in which there are neither extra equality weights nor weights exceeding the density boundary.

Finally, consider the positive equality locus

\[
E=\{x\in(0,\infty)^{12}:F(x)=0\}.
\]

The local result makes \(M\) open relative to \(E\), while its defining within-row linear equalities make it closed relative to \(E\). The cone \(M\) is connected. It is consequently an entire connected component of \(E\): every continuous path of positive equality weights beginning at a homogeneous row seed remains row-homogeneous.

This obstruction leaves the existing arbitrary row-mass link question unchanged. Any different positive equality seed with this same edge set would have to lie in a disconnected component, and any route leaving the homogeneous equality cone continuously must first pass through strict density loss or through a zero weight.
