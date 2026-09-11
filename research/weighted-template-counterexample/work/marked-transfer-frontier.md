# Marked bound and the remaining type pair

## Result

The [optimal marked-tournament inequality](marked-tournament.md) gives an additional conditional exclusion for each of the remaining type pairs \(001/110\), \(001/111\), and \(110/111\). A legal two-label collapse proves the screen exactly. It does not exclude any of these entire pairs.

The same collapse also gives an explicit obstruction to applying only the marked inequality without retaining an additional tournament deficit. A legal five-label example has a positive collapse correction while the marked cubic correction vanishes at every label of its collapsed tournament. Its actual density is \(12/25<5/9\); it is an obstruction to that particular upper-bound argument, not a counterexample or an obstruction to stronger moment or partition bounds.

This note is a bounded analytic follow-up to [the earlier two-type reduction](adjacent-two-type.md). No search or code execution was used. An independent analyst checked the collapse identity, conditional screen, and stated screen example by direct counting.

## Collapse

Use core labels \(a,b,c\), weights \(x,y,z\geq0\), missing pairs \(ab,ac\), and arc \(b\to c\). Type bits record arcs from \(a,b,c\) toward a tail label. Suppose \(a,b\) have identical incidence toward every positive tail label, so all positive types lie in

\[
\{000,001,110,111\}.
\]

The argument permits any number of these types and any orientations within or between them. Write \(p=h_{110}+h_{111}\), the common outgoing tail mass of \(a,b\). No type \(101\) occurs, so eligible saturation is legal without repair. It dominates every legal template with this repeated-edge orientation.

Collapse \(a,b\) to a label \(M\) of weight \(s=x+y\), inheriting their common tail incidence and taking \(M\to c\). Keep every other orientation. The result is a complete weighted tournament, whose saturated numerator is \(F_T=N^3-S_T\), where \(N\) is the unchanged total mass. Its marked outgoing score at \(M\) is

\[
d_M=z+p.
\]

If \(F_*\) denotes the original saturated numerator, direct counting gives

\[
\boxed{\quad F_*=F_T+3xz(2p-x).\quad}
\]

Here is the full comparison. Contributions involving only one of \(a,b\) and two tail labels add linearly in \(x+y\). For a common outgoing tail neighbor, its repeated edges and the eligible triple \(abt\) combine into the repeated-edge term of weight \(3s^2w_t\). For a common incoming neighbor, \(abt\) is absent and its repeated contribution is already linear in \(s\). Within the core, the original contribution \(3y^2z+6xyz\), minus the new repeated contribution \(3s^2z\), is \(-3x^2z\). For each type \(110\) or \(111\) tail label, the original eligible \(act\) contributes the additional \(6xzw_t\); \(bct\) and \(Mct\) are both absent. For types \(000,001\), the remaining triple contributions agree after collapse. Summing proves the identity.

## Conditional exclusion

Apply the marked inequality at \(M\):

\[
S_T\geq\frac49N^3+\frac59(x+y-z-p)_+^3.
\]

Every admissible original template therefore satisfies

\[
F\leq\frac59N^3+3xz(2p-x)-\frac59(x+y-z-p)_+^3.
\]

In particular, the sufficient condition

\[
\boxed{\quad
3xz(2p-x)\leq\frac59(x+y-z-p)_+^3
\quad}
\]

excludes a density improvement. A strict inequality supplies an explicit strict deficit. Besides already excluded pairs in the four-type set, this applies to \(001/110\), \(001/111\), and \(110/111\). It does not require either type to consist of one atom.

This screen can hold when all three elementary completion screens in the earlier note fail. For example, in the \(110/111\) pair take

\[
x=z=1,\qquad y=3,\qquad h_{110}=\frac14,\qquad h_{111}=\frac34.
\]

Then \(p=1\), \(s=4\), \(d_M=2\), and the collapse gain is \(3\), while the marked allowance is \(40/9\). The total mass is \(N=6\), so every tail realizing these masses and incidences satisfies

\[
\frac{F}{N^3}\leq\frac59-\frac{13}{1944}=\frac{1067}{1944}<\frac59.
\]

Meanwhile the earlier inequalities all fail strictly:

\[
x=1<2p_a=2,\qquad
z=1<2p_c=\frac32,\qquad
y=3<2(z+p_b)=4.
\]

This comparison concerns those elementary completion screens only; it does not assert that every other established bound fails on the example.

## Obstruction to an unconditional transfer

Take five original labels \(a,b,c,U,V\), all of weight one, with \(U\) of type \(110\) and \(V\) of type \(111\). The repeated-edge arcs are exactly

\[
b\to c,\quad a\to U,\quad b\to U,\quad U\to c,
\quad a\to V,\quad b\to V,\quad c\to V,\quad V\to U.
\]

Only \(ab,ac\) are missing. Include every eligible distinct triple, which gives exactly

\[
abc,\quad abU,\quad abV,\quad acU,\quad acV,\quad cUV.
\]

This saturation is legal: opposite arcs are absent, a source excludes the relevant repeated-label obstruction, and an eligible four-distinct-label tetrahedron would require a type \(101\) tail label, which is absent. The eight repeated edges contribute \(24\), and the six distinct triples contribute \(36\). Thus \(F=60\), \(N=5\), and the exact density is \(60/125=12/25\).

After collapsing \(a,b\), the tournament has weights \((2,1,1,1)\) on \((M,c,U,V)\), with \(M\) pointing to all three others and a tail cycle

\[
c\to V\to U\to c.
\]

Its outgoing scores are \((3,1,1,1)\). Every label therefore has weight at most its outgoing score, so every marked cubic correction \((w_i-d_i)_+^3\) is zero. The marked theorem, even applied separately at every label, yields only \(S_T\geq4N^3/9\) here.

Nevertheless, \(x=z=1\), \(p=2\), and the collapse correction is \(3xz(2p-x)=9>0\). The proposed direct upper bound consequently gives only \(F\leq5N^3/9+9\). The exact collapsed energy is much larger than the marked lower bound:

\[
R_T=11,\qquad \sum_iw_id_i^2=21,\qquad S_T=74,
\qquad F_T=125-74=51.
\]

The exact identity correctly recovers \(F=51+9=60\). Thus the issue is discarded tournament slack. No infeasible scores, false density improvement, or failure of a stronger variance bound is involved.

## Symmetry and limit

Directly identifying all three positive core labels while preserving their incident orientations requires each tail type to be unanimous. This is exactly the \(000/111\) situation already handled by [the marked connection](marked-template-connection.md). Any mixed type points in opposite directions relative to different core labels, so a one-label image needs an orientation change and a new density comparison.

Core relabeling does not remove this obstruction. The two missing pairs identify their common endpoint \(a\), and the remaining arc orders \(b,c\). Even global reversal followed by exchanging \(b,c\) acts on types only by

\[
(\alpha,\beta,\gamma)\longmapsto(1-\alpha,1-\gamma,1-\beta),
\]

under which \(000/111\) is its own orbit. Reversal is also not generally density-monotone: a single repeated-edge term changes by \(3w_iw_j(w_j-w_i)\), of either sign. It can introduce a repair requirement, as the legal saturated sole type \(001\) becomes type \(101\) under that canonical reversal.

The conditional screen is established, but no additional whole two-type pair is excluded by this bounded analysis. A further unrestricted reduction must either control the positive collapse correction by additional tournament information or supply a different legal density comparison. This note does not rule out such a reduction.
