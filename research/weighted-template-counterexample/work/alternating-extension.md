# Sequential compression for alternating tail groups

## Result

The following regions are excluded for arbitrary finite support and arbitrary nonnegative real tail weights. They extend the [earlier alternating-group strip](alternating-group-hard.md), but do not exclude either complete incidence pair.

For \(001/110\), the designated-arc target holds under either condition

\[
\boxed{\quad 2s\ge u+p,\qquad 2z\ge p,\quad}
\tag{I-first}
\]

or

\[
\boxed{\quad 2z\ge u+p,\qquad 2s\ge u.\quad}
\tag{P-first}
\]

All internal tournaments and all cross directions between the groups are allowed. The proof compresses one group, then refines the other by its incidence to the surviving atom. The resulting original template has at most six positive labels.

For \(001/111\), two uniform-cross regions are excluded:

* If every cross arc points \(I\to P\), it suffices that \(u\le2(s+p)\). A terminal \(P\)-group can be replaced by a balanced directed triangle, and the \(I\)-group can be compressed to one atom. The resulting original template has at most seven positive labels.
* If every cross arc points \(P\to I\), it suffices that \(u\le2s\) and \(p\le2u\). Both groups compress to one atom, leaving at most five positive labels.

These last two conditions impose no additional restriction on \(z\). An [independent analytic review](alternating-extension-child-review.md) verifies the reductions and their boundary cases. No numerical or symbolic execution was used in this extension.

## Setting and target

The original core has missing pairs \(ab,ac\), arc \(b\to c\), and weights \((x,y,z)\). Put \(s=x+y\). Both incidence pairs give \(a,b\) the same incidence to the tail, so their collapse produces a complete tournament with distinguished arc \(M\to c\), weights \(s,z\), and groups of masses \(u,p\) satisfying

\[
c\to I\to M\to P.
\]

For \(001/110\), additionally \(P\to c\). For \(001/111\), instead \(c\to P\). Put

\[
N=s+z+u+p,\qquad d_i=\sum_{i\to j}w_j,
\qquad S=\sum_iw_i^3+3\sum_iw_id_i^2,
\qquad F_T=N^3-S.
\]

The [exact split reduction](two-mark-collapse-reduction.md) gives the original saturated template the numerator

\[
F=F_T+3xz(2p-x).
\]

Neither incidence pair contains type \(101\), so this saturation is legal. Every other legal distinct-edge subset is dominated by it. The cases \(p\ge s\) and zero core weights are already treated by the matching boundary argument. It suffices here to assume \(0<p<s\) and optimize the split to \(x=p,y=s-p\), giving

\[
F=F_T+3zp^2.
\]

All transformations below preserve \(s,z,u,p\). Hence they preserve the added term exactly, and increasing \(F_T\) increases \(F\) by the same amount. To prove the designated-arc inequality

\[
S\ge\frac49N^3+3zp^2,
\]

it is enough to transform to a legal original template of at most seven positive labels without decreasing \(F\), then apply the [seven-label adjacent-pair theorem](seven-label-adjacent.md).

## Fixed outside interpolation

Let \(U\) be a pool of tournament labels of total mass \(t\). Take two labels \(i\to j\) in \(U\) with identical incidence to every label outside \(U\). Let their common outgoing mass outside \(U\) be \(B\). Fix their combined weight \(r\) and set \(w_i=v,w_j=r-v\), keeping all other weights and directions fixed.

Among labels of \(U\setminus\{i,j\}\), let \(A,B_0,C,D\) denote the masses of the four relative direction patterns

\[
\begin{array}{c|c}
\text{Pattern}&\text{Mass}\\\hline
i\to k,\ j\to k&A\\
k\to i,\ k\to j&B_0\\
i\to k\to j&C\\
j\to k\to i&D
\end{array}
\qquad A+B_0+C+D=t-r.
\]

The outside labels have constant scores during the transfer. In the inside scores, the fixed outside contribution supplies \(3B(w_i^2+w_j^2)\), up to affine terms, to \(F_T\). Thus the [endpoint interpolation identity](type-compression.md) applies with

\[
\Lambda=2A+C-D+2B,
\]

and yields

\[
F_T(v)-\left(\frac{r-v}{r}F_T(0)+\frac vrF_T(r)\right)
=3v(r-v)(v-\Lambda).
\]

For clarity, the outside vertices need not have a common incidence to every label of \(U\). Only the two moving labels must agree with each other toward every outside vertex. The varying contributions from the other labels in \(U\) are exactly those included in \(A,B_0,C,D\).

If \(2B\ge t\), then

\[
\Lambda\ge2B-(t-r)\ge r.
\]

The interpolation difference is strictly negative for \(0<v<r\). At least one endpoint therefore strictly increases \(F_T\). Delete its zero-weight label and repeat within any class having fixed common incidence to the outside of \(U\). The mass of \(U\), the class mass, and the outside outgoing mass \(B\) stay fixed. The class reduces to one positive label after finitely many steps. A class that is initially empty is omitted.

This is a form of the existing interpolation theorem with an enlarged fixed core. It does not assume that the whole pool is a tournament module.

## Sequential refinement for 001/110

### I-first order

Assume \(2s\ge u+p\) and \(2z\ge p\). First take \(U=I\cup P\) and compress labels of \(I\). They agree toward the fixed vertices \(M,c\), with outgoing mass \(B=s\). The first hypothesis gives \(2B\ge t=u+p\). Thus all of \(I\) can be replaced by one surviving atom of mass \(u\).

Now take \(U=P\), with mass \(p\). Partition it according to its incidence to the surviving \(I\)-atom. There are at most two classes. Labels in either class have identical incidence to the fixed vertices \(M,c,I\), and their outgoing fixed mass is respectively

\[
B=z\quad\text{or}\quad B=z+u.
\]

The second hypothesis gives \(2B\ge p\) for both classes. Compress each class to one label. These operations preserve the two class masses and the surviving \(I\)-atom. There are at most three tail labels in total: one in \(I\), and two in \(P\). Restoring \(a,b,c\) gives at most six original labels, with only \(ab,ac\) missing. The desired density bound follows.

If \(u=0\), the first stage is omitted and the second has just one nonempty incidence class. The same conclusion holds.

### P-first order

Assume \(2z\ge u+p\) and \(2s\ge u\). First take \(U=I\cup P\) and compress \(P\), whose outgoing fixed mass toward \(M,c\) is \(B=z\). Then take \(U=I\) and partition it by incidence to the surviving \(P\)-atom. Its at most two classes have outgoing fixed masses

\[
B=s\quad\text{or}\quad B=s+p.
\]

The second hypothesis permits compression of each class. Again there are at most three surviving tail labels, so the original template has at most six positive labels and density at most \(5/9\).

Both orders preserve every surviving direction. If any positive label is removed, the transformed numerator is strictly larger, so the original template has density strictly below \(5/9\). In particular, strictness holds for every starting template with more than six positive labels in these regions.

### Relation to the earlier condition

Directly compressing both original types required both \(2s\ge u+p\) and \(2z\ge u+p\). The sequential order needs the latter threshold only on the still-variable pool. This yields a larger region. For example, \((s,z,u,p)=(2,1/2,1/2,1)\) satisfies the I-first condition while failing direct two-type compression and the earlier strip condition \(p\le u\). The P-first condition also allows \(u>2p\), beyond the earlier strip.

Combining with that strip, one obtains in particular the unrestricted-cross sufficient condition

\[
z\ge p/2,\qquad 0\le u\le\max(2p,2s-p),\qquad p<s,
\]

because \(2s-p>p\). The P-first region supplies further weights beyond this combined condition. These statements concern actual orientations with arbitrary support; they are not relaxations of group moments or crossflow.

## Uniform cross orientation for 001/111

For a tournament module \(G\) of mass \(g\), write \(Q_G=\sum_{i\in G}w_i^2\) and \(F_G=g^3-S_G\) for its internal tournament numerator. Let its common outgoing mass outside the module be \(B\). The [module identity](alternating-group-hard.md) implies that, when all outside data and \(g\) are fixed, the dependence of \(F_T\) on the module is exactly

\[
F_G+3B Q_G+\text{constant}.
\]

This follows equally by noting that each outside score depends only on the module's total mass, and that \(\sum_{i\in G}w_ie_i=(g^2-Q_G)/2\). It permits changing the module's internal tournament as well as its weights.

### Cross arcs I to P

Suppose every cross arc points \(I\to P\). The group \(P\) receives all outside arcs: \(M\to P\), \(c\to P\), and \(I\to P\). Thus it is a terminal module with \(B=0\), and its only variable contribution is \(F_P\). The ordinary tournament theorem gives

\[
F_P\le\frac59p^3.
\]

Replace \(P\) by a balanced directed triangle with three weights \(p/3\). It attains this bound, preserves the mass \(p\) and every outside incidence, and cannot decrease \(F_T\). Arbitrary real weights are allowed, so no denominator restriction is needed.

The group \(I\) is also a module. It points toward \(M\) and \(P\), and receives from \(c\), so its outgoing fixed mass is \(B=s+p\). If \(u\le2(s+p)\), the fixed outside interpolation with pool \(U=I\) compresses it to one atom. There are at most four tail labels and seven original labels. The seven-label adjacent-pair theorem proves the target.

The argument uses a three-label replacement for the terminal group; it does not assert that endpoint compression is valid when \(B=0\). It is strict for the original density if a positive \(I\)-label is removed, or if \(P\) did not already attain its internal ordinary tournament bound.

### Cross arcs P to I

Suppose every cross arc points \(P\to I\). Now both groups are modules with outgoing fixed masses

\[
B_I=s,\qquad B_P=u.
\]

If \(u\le2s\) and \(p\le2u\), each group can be compressed to one atom using its own mass as the pool mass. The other group's total mass is unchanged during either compression, so the hypotheses persist. The original template then has at most five positive labels, proving the target. Any positive-label removal gives strictness for the original density.

## Scope, obstacle, and resource

The new proofs use actual inherited directions, the exact interpolation law, and the terminal module's sharp ordinary tournament bound. No group moment or crossflow is chosen independently of an actual orientation. The four regions leave other weights and mixed-cross \(001/111\) configurations open; no whole incidence pair is newly excluded.

The generic fixed outside lemma also identifies the obstacle to repeating the procedure without its hypotheses. If the opposite group has not yet been compressed, refining by incidence to every one of its labels can create arbitrarily many classes. The finite-support conclusion then does not follow. The known failure of blanket endpoint compression below \(B=t/2\) also prevents silently dropping the displayed thresholds.

This was an analytic continuation. The unit entry and the current alternating, compression, and quantitative-pair notes were read before derivation. All retained attempts are the two sequential orders, the two module orientations, and the preceding failed unrestricted-refinement idea. No exact helper, finite grid, stochastic search, solver, or checker was executed; mathematical execution cost for this extension was zero process CPU seconds. The independent child audit likewise used no execution. No prior file or frozen result was edited, and no commit was made by this route.
