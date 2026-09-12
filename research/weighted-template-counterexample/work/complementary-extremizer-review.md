# Independent review of the complementary extremizer closure

## Scope and status

**Final audit: PASS.** The argument in [the main proof](complementary-extremizer.md) and [auxiliary derivation](complementary-extremizer-child.md) excludes the whole \(001/100\) adjacent-pair family at arbitrary finite support and nonnegative real weights, assuming the previously established alternating-family, matching, sole-type, and seven-label theorems. The derivation below independently checks the new stationary deletion, singleton reduction, mass restriction, and compression argument. The coordinated checker and recorded result passed source inspection and independent hand checks without reexecution; their final hashes are pinned below.

The [entry](../ENTRY.md) was read in full. The audit also read [the existing complementary-tail theorem](complementary-tail.md), [the compression theorem](type-compression.md), and [the seven-label theorem](seven-label-adjacent.md). No mathematical execution was performed. A separate analytic reviewer independently checked the compression stage under the mass inequalities proved below and found no gap.

This closes one specified incidence family. It does not settle the general adjacent-pair problem or the unrestricted counterexample objective.

## Extremizer and stationary deletion

Normalize total mass and fix a support cap equal to that of a hypothetical counterexample. The family includes all tail type assignments, all tail orientations, and the nonnegative boundary. Its finitely many weight simplices are compact. Choose a global maximum, then choose a maximizer with the fewest positive labels. It is still a counterexample. The matching and sole-type results force positive core weights \(x,y,z\) and positive masses \(u,v\) of \(I=001\) and \(P=100\). The previously audited legal interchange gives \(x\leq z\).

All remaining positive weights are stationary under pairwise transfers. Fix an arc \(i\to j\), let their current weights be \(w_i,w_j\), and put \(s=w_i+w_j\). Let \(D_i,D_j\) be their outgoing masses outside the pair, and let \(E\) be the mass of third labels making an eligible distinct triple with the pair. With \(t\) the new weight at \(i\), the nonlinear contributions are exactly

\[
3t^2(s-t)+3D_it^2+3D_j(s-t)^2+6Et(s-t).
\]

Writing \(\Lambda=D_i+D_j-2E\), the restricted polynomial is therefore

\[
f(t)=-3t^3+3(s+\Lambda)t^2+\alpha t+\beta.
\]

Stationarity at \(t=w_i\) gives the exact endpoint gain

\[
f(0)-f(w_i)=3w_i^2(w_j-w_i+\Lambda).
\]

It must be strictly negative: a positive gain contradicts maximality, while zero gives another maximum with fewer positive labels. The fixed template remains legal for every weight along the transfer. At the endpoint its zero-weight label can be deleted; a vanishing core coordinate is an allowed boundary point and is already excluded by matching. Hence

\[
\boxed{w_i>w_j+D_i+D_j-2E.}
\]

## The outgoing group has one label

Put \(h=x+y+z\), and write

\[
c=y+2(z-x)>0.
\]

The earlier extremizer theorem gives a transitive ordering of \(P\) and, for each \(j\in P\),

\[
q_j>c+r_j^P+r_j^I,
\]

where \(r_j^P,r_j^I\) are its outgoing masses in the two tail groups.

For the arc \(a\to P_j\), the outgoing masses outside the pair and the eligible third mass are

\[
D_a=v-q_j,\qquad
D_j=y+z+r_j^P+r_j^I,\qquad
E=y+z+r_j^I.
\]

The eligible labels are precisely \(b,c\) and the labels of \(I\) reached by \(P_j\). Stationary deletion of \(a\) therefore gives

\[
r_j^I>v-h+r_j^P.
\]

Let \(j\) be the final vertex in the transitive ordering, so \(r_j^P=0\). Combining the last inequality with its old strict weight bound yields

\[
q_j>c+r_j^I>v+z-3x,
\qquad v-q_j<3x-z.
\]

Suppose \(P\) has at least two labels and choose its first vertex \(i\). For the arc \(i\to j\), both endpoints have common outgoing core mass \(y+z\). Every intermediate \(P\)-label has pattern \(i\to k\to j\), which contributes positively to \(D_i+D_j-2E\). Among labels of \(I\), the only negative contribution comes from \(j\to k\to i\); that class has mass at most \(r_j^I\). Thus

\[
\Lambda_{ij}\geq2(y+z)-r_j^I.
\]

Deleting \(i\) and using the old bound for \(q_j\) gives

\[
\begin{aligned}
q_i&>q_j+\Lambda_{ij}\\
&\geq q_j+2(y+z)-r_j^I\\
&>c+2(y+z)=3y+4z-2x.
\end{aligned}
\]

But \(q_i\leq v-q_j<3x-z\), whereas

\[
(3y+4z-2x)-(3x-z)=3y+5(z-x)>0.
\]

This is a contradiction. Consequently \(P\) consists of one positive label, whose weight is its group mass \(v\).

## Bound on the incoming mass reached by the singleton

Let

\[
r=w\{i\in I:P\to i\}.
\]

Then \(Q_P=v^2\), \(B=vr\), and \(A=v(u-r)\). Substituting these into the stationary core identity gives

\[
r=\frac v2-y-z+\frac{xz}{v}.
\]

The strictly negative first flip bracket gives

\[
v>v_0:=\frac{2xz}{2z+y}.
\]

Stationary deletion of \(a\), already proved above, gives \(r>v-h\). Substituting the displayed formula and using \(v>0\) yields

\[
v^2-2xv-2xz<0,
\qquad
v<v_1:=x+\sqrt{x^2+2xz}.
\]

For fixed positive \(x,y,z\), define \(g(v)=v/2-y-z+xz/v\). This function is strictly convex on the positive line. Its values at the two comparison endpoints are

\[
g(v_0)=\frac{v_0-y}{2}<\frac x2,
\qquad
g(v_1)=\sqrt{x^2+2xz}-y-z<x.
\]

The first inequality uses \(v_0<x\); the second uses \(\sqrt{x^2+2xz}<x+z\), which is strict because \(z>0\). Convexity on \([v_0,v_1]\) now gives

\[
\boxed{r<x.}
\]

These two endpoints are scalar comparison points. The proof does not assume that they are realizable stationary templates or permissible weight transfers.

The main proof replaces this convexity argument by two exact identities. Their independent expansion also passes. Put

\[
T=(2z+y)v-2xz>0,
\qquad U=2x(v+z)-v^2>0.
\]

The first sign is the negative flip comparison, and the second is stationary deletion of \(a\). If \(v\leq x\), then

\[
r=\frac{v-y}{2}-\frac{T}{2v}<\frac x2.
\]

If \(v\geq x\), then

\[
r=x-y-\frac{(v-2x)^2}{2x}
-\frac{(v-x)U}{2xv}<x.
\]

All denominators are positive. Both subtracted expressions in the second case are nonnegative, and \(y>0\) supplies its strict upper bound. The overlap \(v=x\) causes no exception. Thus the radical-free version establishes exactly the same bound \(r<x\).

## Bound on the whole incoming group

Fix any \(i\in I\), of weight \(q\), and let \(\rho_i\) be its outgoing mass in \(I\setminus\{i\}\). Write \(\varepsilon_i=1\) if \(i\to P\) and zero otherwise. For the arc \(c\to i\),

\[
D_c=u-q,
\quad D_i=x+y+\varepsilon_i v+\rho_i,
\quad E=x+y+\varepsilon_i v.
\]

The eligible third labels are \(a,b\), together with \(P\) exactly when \(i\to P\). Stationary deletion of \(c\) implies

\[
u<h+\varepsilon_i v-\rho_i\leq h+v.
\]

The old singleton weight bound is \(v>c+r\). Together with \(x\leq z\), it gives

\[
x+y+v-z>(z-x)+2y+r>0.
\]

Consequently

\[
\boxed{u<h+v<2(x+y+v).}
\]

## Compression with a larger fixed set

The application uses the [fixed-outside interpolation](alternating-extension.md), with the same extension to the present legal saturation explained in the main proof. Let a movable tournament pool have mass \(T\), and take a subtype whose labels have identical incidence to every label outside that pool. Let their common outgoing mass into the fixed set be \(L\). For two labels of this subtype with combined weight \(s\), the interpolation parameter satisfies

\[
\Lambda\geq2L-T+s.
\]

Indeed, the common fixed labels contribute \(2L\). Inside the pool but outside the pair, the four relative incidence patterns have coefficients \(2,0,1,-1\), so their total contribution is at least \(-(T-s)\). The same exact interpolation identity from [the compression proof](type-compression.md) therefore shows that \(2L\geq T\) allows endpoint compression, with strict improvement whenever two positive labels are merged.

This argument does not require the fixed set to consist only of the original three core labels. In the present family there is no repair type \(101\), so the eligible saturation stays legal throughout. Terms involving only one moving label are affine; terms involving both moving labels and a common fixed label have precisely the dependence already included above.

Partition \(I\) into

\[
K=\{i\in I:i\to P\},\qquad O=\{i\in I:P\to i\}.
\]

First use the entire \(I\)-group as the movable pool, of mass \(u\). All labels of \(K\) have identical incidence to the fixed core and the singleton \(P\), with common outgoing fixed mass \(x+y+v\). The preceding bound on \(u\) permits compression of \(K\) to at most one surviving label.

The total mass of \(O\) is still \(r<x\). If \(K\) is nonempty, refine \(O\) into its two incidence subtypes relative to the final surviving \(K\)-label. If \(K\) is empty, no refinement is needed. Use \(O\) as the movable pool. Every such subtype has identical incidence to the fixed core, singleton \(P\), and surviving \(K\)-label, with common outgoing fixed mass at least \(x+y\). Since

\[
r<x<2(x+y),
\]

each subtype can be compressed to at most one label.

All core weights, \(v,u\), and both incidence subgroup masses \(w(K),w(O)\) are preserved. The aggregate flow between \(K\) and \(O\) need not be preserved and is not used after the compression. The second refinement is taken only after the first survivor has been chosen.

The resulting admissible template has at most

\[
3+1+1+2=7
\]

positive labels and the same two adjacent missing pairs. Empty \(K\) or \(O\) only lowers this count. The [seven-label theorem](seven-label-adjacent.md), together with its smaller-support boundary, excludes it for arbitrary real weights. Its numerator is at least that of the supposed counterexample, giving the required contradiction.

## Checker and recorded fixture audit

The [checker](complementary-extremizer-check.py) uses the previously reviewed exact rational polynomial arithmetic and full-multiset receiver. Its eleven formal identities match the independently derived deletion formula, both core-deletion brackets, the first/last \(P\) comparison, both scalar sign constraints, both scalar branches, and the first compression threshold.

For each actual transfer curve, the source evaluates the fixed edge set at \(0,R/3,2R/3,R\), where \(R\) is the pair mass. The finite-difference formulas correctly recover the cubic coefficient \(-3\) and quadratic coefficient \(3(R+D_i+D_j-2E)\). The eligible third mass is read directly from the receiver's actual edge set. The nineteen selected pair incidences and their recorded outside masses agree with the construction. These actual fixtures calibrate the coefficients; they need not be full-weight stationary extremizers.

Independent reading of the receiver-call loops gives the following exact count reconciliation.

| Fixture | Curves | Compression steps | Receiver objects | Four-label multisets |
| --- | ---: | ---: | ---: | ---: |
| `both_compression_stages` | 4 | 4 | 30 | 29,239 |
| `large_v_branch` | 4 | 1 | 21 | 6,810 |
| `empty_outgoing_subset` | 3 | 1 | 17 | 2,086 |
| `empty_incoming_subset` | 3 | 1 | 17 | 2,086 |
| `multiple_P_transfer_calibration` | 5 | 0 | 21 | 4,410 |
| Total | 19 | 7 | 106 | 44,631 |

Each compression step has three receiver calls: the current object and both actual endpoints. The first fixture retains eleven label positions during its 29 pre-compaction receiver calls, contributing \(29\binom{14}{4}=29029\) multiset checks, and adds one compact seven-label object with 210 checks. The remaining rows follow the same count, using their actual label counts. Zero-weight positions are included in the full legality receiver; only the final objects are relabeled onto their positive support.

The scalar values in the four singleton fixtures satisfy the recorded identity for \(r\), both positive quantities \(T,U\), and both compression mass bounds. The first has \((x,y,z,v,u,r)=(60,30,90,54,40,7)\), with \(T=540\), \(U=14364\). The second has \((12,3,12,18,7,2)\), with \(T=198\), \(U=396\). The two empty-subtype fixtures cover \(r=0\) and \(r=u\). These are direct checks of the hypotheses used in the scalar and compression calculations, without claiming all extremizer hypotheses for the fixtures.

Independent hand evaluation from tail scores and the exact core polynomial reproduces every original numerator and every compact final numerator in [the result](complementary-extremizer-result.json):

| Fixture | Original numerator | Final numerator | Final positive labels |
| --- | ---: | ---: | ---: |
| `both_compression_stages` | 9,465,774 | 9,774,879 | 7 |
| `large_v_branch` | 68,322 | 69,510 | 7 |
| `empty_outgoing_subset` | 942 | 1,086 | 5 |
| `empty_incoming_subset` | 52,365 | 52,452 | 5 |
| `multiple_P_transfer_calibration` | 1,956 | Not compressed | 7 |

The four final integer margins \(5N^3-9F\) are, in the same order, \(14880209\), \(77450\), \(1211\), and \(47047\), all positive. The seven selected compression gains are \(94320,209412,1377,3996,1188,144,87\), all strictly positive.

The first fixture's recorded endpoint lineage sends label 8 to label 9, then label 10 to label 9, then label 5 to label 4, and finally label 6 to label 7. Its positive original labels are consequently \(0,1,2,3,4,7,9\), with weights \((60,30,90,54,2,5,33)\). The last two \(O\)-classes are defined relative to the actual surviving label 9. The original \(P\)-label still points to the two \(O\)-survivors of total mass seven, and the \(J\)-survivor of mass 33 still points to \(P\). The compact final arc list agrees with these inherited directions.

The same source construction ensures fixed \(P\)-incidence for every endpoint in every compressed fixture. Transfers alter only labels within the recorded \(J\) group or a refined \(O\) class. Core and \(P\) weights remain unchanged, while the assertions separately check total mass and both incidence subgroup masses. No comparison depends on preserving aggregate flow between the two incoming subgroups.

## Resource record

The producer's first and only mathematical invocation passed. It recorded 0.064288 process CPU seconds before export and 27,328,512 bytes peak RSS, with a five-second process CPU cap and a measured-RSS check below 200 MiB. Its ledger reports no failed invocation, search, solver, or dependency installation in this continuation. The final wording correctly limits its future failure-recording claim to caught execution failures.

This review and the separate compression audit used no mathematical program execution, search, or solver. The checker was not rerun. Additional mathematical execution CPU is zero.

## Frozen source

The final SHA-256 values were checked directly from the files. This audit applies to these versions.

| File | SHA-256 |
| --- | --- |
| `complementary-extremizer.md` | `b0d9366de4e646b00b01a0a3d8396f64bc830d84f39f5a634ecd91fcd1aa3fbf` |
| `complementary-extremizer-child.md` | `22dde6ee8c8af33a0e5fd62c1a2e2cdf05b43f26a9504585505930c21fc2ad5a` |
| `complementary-extremizer-check.py` | `aa23870574db9eaf1483ab6f03e7e033b40ce4e0163cfef34736a34149c969ec` |
| `complementary-extremizer-result.json` | `95911167d7b3a992105955383914cdf9644beb56a515a18100a6f829bb9e14ca` |
| Arithmetic dependency `complementary-tail-check.py` | `c136871fbe2bbd151817fc3251a23409e9950fe94bea6e3acb46edc2eb7a66e7` |
| Receiver dependency `quantitative-pair-check.py` | `19be901e7f383737a1be3559fa05c93d5c1e3e5bbc40a3e6e524f3bad8b5b797` |
