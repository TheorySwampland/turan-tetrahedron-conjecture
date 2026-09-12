# Row equality space review

**Independent hand review PASS.** Lacia reviewed the [equality-space note](row-equality-space.md) against the fixed RBRB edge predicate and the retained homogeneous-row equality identity. This review performed no mathematical program, import, enumeration, or native call.

The same-column and neighboring-column counting formulas specialize correctly to all six off-row blocks. Their row sums are \(5S\), and the diagonal block is \(\operatorname{circ}(S,2S,2S)\), including repeated-label contributions. With the note's column-mode convention, substituting \(1+\omega+\omega^2=0\) in each block gives the displayed Hermitian matrix \(-D(z)\). The upper entries involving \(\omega^2\), particularly pairs \(12\) and \(13\), have the required conjugate orientation.

The four rows of \(T\) give the claimed Gram matrix. For example, its \(12\) entry is \(\alpha+\beta+(\gamma+\delta)\omega^2\), and its \(13\) entry is \(\alpha+\beta+\delta+\gamma\omega^2\). Taking row differences in the order \(T_2-T_0\), \(T_3-T_2\), and \(T_1-T_3\) isolates coordinates one, three, and two respectively, each with coefficient \(\omega-1\). Thus

\[
|\det T|^2=27,
\qquad
D(z)=T^*\operatorname{diag}(z)T\succ0
\]

for all four positive row masses. Positivity of every row mass is essential to this conclusion.

For a real transverse vector represented by \(y_{r,c}=u_r\omega^c+\overline{u_r}\omega^{-c}\), the oscillating terms sum to zero over the three columns. Consequently

\[
y^{\mathsf T}B(z)y=-6u^*D(z)u,
\qquad
\frac12y^{\mathsf T}\nabla^2F(\bar z)y=-18u^*D(z)u.
\]

The cubic mass term contributes nothing in these zero-total-mass directions. Cyclic symmetry and differentiation of the homogeneous equality identity imply \(\nabla F(\bar z)=0\). Differentiating this gradient identity along homogeneous row changes proves that those four directions are in the full Hessian kernel, including its mixed blocks. The negative transverse block makes the kernel exactly four-dimensional, or three-dimensional after fixing total mass.

The local conclusion correctly uses a uniform negative bound in a neighborhood of each chosen positive homogeneous point, together with the cubic remainder. No global uniform lower eigenvalue bound is needed near a zero mass. Row means give a unique decomposition into a nearby homogeneous vector and a transverse vector, so the Taylor estimate excludes both additional equality points and strict improvements in that neighborhood.

Finally, the positive homogeneous cone is connected and both open and closed relative to the positive equality locus. It is therefore an entire connected component, not merely a set of stationary points. A continuous positive equality path cannot leave it. This topological statement neither classifies disconnected components nor controls a path through a zero weight or a region of strict density loss.

The conclusion is a local and connected-component obstruction for the old twelve-label edge set. It does not decide the new-label link problem, exclude all remote weights, or supply the ordinary density counterexample.
