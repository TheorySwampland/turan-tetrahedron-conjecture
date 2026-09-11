# Independent review of alternating-group compression

## Scope and conclusion

This analytic review checks the interpolation with fixed outside vertices, both sequential-refinement regions for \(001/110\), and both uniform-cross regions for \(001/111\). All four reductions are valid with the stated hypotheses. The conclusions concern arbitrary finite support and arbitrary nonnegative real weights, subject only to the explicit orientation and mass restrictions.

The review read the unit entry in full and the existing type-compression and quantitative-pair notes. No mathematical program, solver, search, grid, or numerical check was executed. Computational allocation used by this review: zero CPU seconds. No frozen source or result was modified.

Write \(s=x+y\) for the combined \(a,b\) core mass, \(z\) for the \(c\) mass, and \(u,p\) for the type-\(001\) and other tail masses. Both studied families have missing pairs \(ab,ac\), arc \(b\to c\), and no type \(101\), so saturation requires no repair. It dominates every admissible unsaturated template at the same weights and repeated-edge orientation.

## Interpolation with fixed outside vertices

Let \(U\) be an ambient tail set of fixed total mass \(T\). Transfer weight between \(i,j\in U\), with \(i\to j\), keeping \(w_i+w_j=r\) and writing \(w_i=v,w_j=r-v\). Assume that \(i,j\) have identical incidence to every vertex outside \(U\). Let \(B\) be their common outgoing mass outside \(U\).

Every distinct triple containing \(i,j\) and an outside vertex is excluded by a source: the outside vertex is a source if it points toward both, and otherwise \(i\) is a source because \(i\to j\) and both point toward the outside vertex. The only nonaffine outside contribution is therefore

\[
3B\bigl(v^2+(r-v)^2\bigr).
\]

All remaining outside terms are affine in \(v\). This assertion needs common incidence only for the two moving labels; the other vertices of \(U\) may have different outside incidence.

Partition the other vertices of \(U\) by their incidence to \(i,j\), using masses \(A,C,D\) for common outneighbors, \(i\to k\to j\), and \(j\to k\to i\), respectively. The existing interpolation identity applies with

\[
\Lambda=2A+C-D+2B,
\]

\[
F(v)-\left(\frac{r-v}{r}F(0)+\frac vrF(r)\right)
=3v(r-v)(v-\Lambda).
\]

Since \(D\le T-r\),

\[
\Lambda\ge2B-T+r.
\]

If \(2B\ge T\), then \(\Lambda\ge r\), and the interpolation difference is strictly negative whenever both moving weights are positive. Thus at least one endpoint strictly increases the numerator. The chosen endpoint retains an existing label and all its pair directions. Repeating inside a fixed incidence subclass is valid because the ambient mass, outside weights, and common outside incidence stay fixed.

## Sequential refinement for 001/110

### Compress I first

Assume

\[
2s\ge u+p,\qquad 2z\ge p.
\]

The existing type-compression theorem first compresses \(I\) to one atom: its outgoing core mass is \(s\), and the entire tail mass is \(u+p\). Divide \(P\) into its at most two incidence subclasses relative to this atom.

For a transfer inside either subclass, take the entire \(P\) set as the ambient set \(U\), so \(T=p\). The fixed outside vertices are the original core and the one \(I\)-atom. The common outgoing outside mass is \(B=z\) or \(B=z+u\), depending on whether that subclass receives from or points toward \(I\). Therefore \(2B\ge p\) follows from \(2z\ge p\), and each subclass compresses to one atom.

The final support has at most one \(I\)-atom and two \(P\)-atoms, hence at most six original labels including the core. All type masses and original core weights are preserved.

### Compress P first

Assume instead

\[
2z\ge u+p,\qquad 2s\ge u.
\]

The original type-compression theorem compresses \(P\) to one atom. Divide \(I\) according to its incidence to that atom. Take the whole \(I\) group as the ambient set of mass \(u\). The two possible common outgoing outside masses are \(s\) and \(s+p\). Thus \(2s\ge u\) compresses each subclass to one atom, again leaving at most six original labels.

Both orders preserve the refined subclass incidence during every subsequent transfer. Existing pair directions between surviving labels are inherited. All saturated intermediate templates stay in the same legal incidence family. Every deletion of a positive label is a strict density improvement.

## Dependence on a uniform module

Suppose an entire tail group \(G\) has uniform incidence to every outside vertex. Let its mass be \(g\), its squared moment be \(Q_G\), and its common outgoing outside mass be \(B\). The exact dependence of the full saturated numerator on its internal tournament and weights, at fixed mass \(g\), is

\[
F=F_G+3B Q_G+C,
\]

where \(C\) is independent of the internal structure and individual weights in \(G\). Repeated edges directed outward from \(G\) give the displayed quadratic term. Repeated edges directed into \(G\), and distinct triples containing one \(G\)-label, depend only on \(g\). A distinct triple containing two \(G\)-labels and an outside vertex has a source and is absent.

The formula for an entire uniform module has a constant remainder. This is stronger than the pairwise interpolation assertion above, which only requires an affine remainder during one transfer.

## Uniform-cross region for 001/111

### Every cross arc points from I to P

Assume every cross arc is \(I\to P\) and

\[
u\le2(s+p).
\]

The group \(I\) is a uniform module whose outside outgoing mass is \(s+p\). Applying the fixed-outside interpolation to ambient mass \(u\) compresses \(I\) to one atom.

The group \(P\) receives every outside arc: all three core labels and every \(I\)-label point toward it. Hence it is a terminal module with \(B=0\), so the exact module dependence reduces to \(F_P+C\). The ordinary tournament theorem gives

\[
F_P\le\frac59p^3.
\]

Replace \(P\) by a balanced directed three-cycle of total mass \(p\). This attains the upper bound while preserving every outside contribution and all original type masses. Its three labels all have type \(111\), and saturation remains legal. There are at most three core labels, one \(I\)-atom, and three \(P\)-atoms: at most seven labels.

The \(I\)-compression is strict if it deletes a positive label. The module replacement is strict unless the original positive \(P\)-support was already a balanced directed three-cycle, by the equality classification of the ordinary tournament theorem. When neither step is strict, the finite-support bound still applies.

### Every cross arc points from P to I

Assume every cross arc is \(P\to I\) and

\[
u\le2s,\qquad p\le2u.
\]

The group \(I\) has common outgoing outside mass \(s\), and \(P\) has common outgoing outside mass \(u\). Both groups are uniform modules. Apply fixed-outside compression with their own ambient masses \(u,p\), respectively, to reduce each to one atom. The hypotheses remain true after either group is compressed because all group masses are preserved.

The final template has at most five original labels. Every actual deletion of a positive label strictly increases the numerator. No condition on \(z\) is needed for this reduction.

## Density consequence and strictness

Every terminal object above has at most seven positive labels and at most the original two adjacent missing pairs. The existing seven-label adjacent-pair theorem bounds its density by \(5/9\). Since each transformation is legal and does not decrease the numerator at fixed total mass, the same bound holds for the original saturated template and therefore for every admissible subtemplate.

To obtain the designated-arc target, fix a collapsed tournament with \(s>p>0\), and choose the optimizing core split \(x=p,y=s-p\). The exact inverse-split formula is

\[
F_{\rm opt}=N^3-S+3zp^2.
\]

Every reduction preserves \(x,y,z,u,p\), so the density bound gives

\[
S\ge\frac49N^3+3zp^2.
\]

The resulting inequality is strict whenever the chosen reduction strictly improves the optimized template. Without an actual strict improvement, this review claims only the nonstrict consequence of the finite-support theorem. Zero-weight labels can be deleted; an empty group or zero core weight reduces the support and does not invalidate the density argument.

## Final artifact consistency

The final [main artifact](alternating-extension.md), SHA-256 `0cede9d56ae276640093da1735fa89d9d12388c08217c96a16190d9b39c2d8dc`, was read in full and passes this independent consistency audit. Its fixed-outside affine terms, empty-group conventions, support counts, and conditional strictness agree with the proof above. Its combined \(001/110\) region \(z\ge p/2\), \(0\le u\le\max(2p,2s-p)\), \(p<s\) is exactly the union of the I-first interval \(0\le u\le2s-p\) and the earlier strip \(p\le u\le2p\); those intervals overlap because \(2s-p>p\). The zero-\(p\) boundary has zero target gain and follows from the ordinary tournament bound. The hash was obtained by a read-only SHA-256 command; no mathematical computation or main-file edit was performed during this final audit.
