# General designated-arc external review

**Verdict: PASS for the complete mathematical assembly.** The [general designated-arc theorem](endpoint-cube.md) proves

\[
S_T\ge\frac49N^3+3zp^2\qquad(0\le p\le s)
\]

for every designated arc \(M\to c\) of an arbitrary finite tournament with nonnegative real weights, where \(s,z\) are its endpoint weights and \(p=d_M-z\). The actual group reduction, geometric minimum classification, continuous scalar certificates, complete mass division, and zero-weight cases are valid. Its four-type adjacent-pair and quantitative single-pair consequences follow with the stated scope.

This external audit read the unit's [entry document](../ENTRY.md) in full, the primary assembly, every new component proof and source, the complete scalar records, the corrected fixed-fixture record, and its retained failure provenance. Existing theorem dependencies were checked for their exact applicable hypotheses and absence of circular dependence. Two additional analytic reviewers independently checked the full hexagon reduction and both complete scalar certificates. This reviewer subtree performed no mathematical execution, numerical scan, or program replay, changed no producer artifact, and made no commit.

## Actual group inequality

The means in the primary note are means of the same actual tournament. If \(I,P\) are the incoming and outgoing tails at \(M\), then their cross flows sum to \(up\). If their masses pointing to \(c\) are \(v,h\), their external means and the second marked score are exactly

\[
a=s+\frac{X+zv}{u},\qquad
b=u+\frac{zh-X}{p},\qquad
k=u-v+p-h.
\]

There is no hidden restriction on the orientations inside either group or between them. The scalar cube contains every actual triple \((X,v,h)\); the proof does not require every cube point to have a finite tournament realization.

For \(p/2\le u\le2s\), the earlier Jensen identity bounds the incoming energy by its atom value because \(a\ge s\ge u/2\). For the outgoing group, the valid weaker lower bound below \(b=p/2\) adds \(3p^2(b-p/2)\). Its transition occurs at

\[
X_0=up+zh-p^2/2\ge0.
\]

If \(X_0\ge up\), the direct atom bound holds everywhere. Otherwise the corrected lower bound is convex and its derivative at the threshold is

\[
6s+\frac{6z(v+h)-3p^2}{u}\ge6(s-p)\ge0.
\]

Hence its value for \(X>X_0\) is at least the atom expression at another feasible cube point \((X_0,v,h)\). The endpoint thresholds \(X_0=0,up\) are included. This proves \(S_T\ge\min B\) without an invalid simultaneous compression of the groups.

For \(u>2s\), let \(e_i\) be an incoming label's internal score and \(a_i\ge0\) its outgoing \(P\)-mass plus \(z\) if it points to \(c\). Thus \(\sum_{i\in I}w_i a_i=X+zv\). Expanding \((s+e_i+a_i)^2\) discards only the nonnegative term \(6\sum_iw_ie_i a_i\) and uses Jensen on \(a_i\). Completion in the actual incoming second moment gives

\[
\begin{aligned}
S_I+3s(u^2-Q_I)
&\ge u^3-\Phi
 +\frac{5}{4u}\left(Q_I-\frac{u^2}{3}-\frac{6su}{5}\right)^2,\\
\Phi&=\frac{u(5u-9s)^2}{45}.
\end{aligned}
\]

The loss is independent of all three cube coordinates. The same outgoing threshold argument therefore proves \(S_T\ge\min B-\Phi\). The possible extra incidence \(I\to c\) preserves all signs in this argument.

## Projection and boundary

The change of coordinates \(y=X+zv\), \(t=v+h\) projects the cube exactly onto

\[
0\le t\le u+p,\qquad
\max(0,z(t-p))\le y\le up+z\min(u,t).
\]

For a proposed point, the complete inverse fiber is

\[
(X,v,h)=(y-zr,r,t-r),\quad
\max\left(0,t-p,\frac{y-up}{z}\right)
\le r\le\min\left(u,t,\frac yz\right).
\]

The interval is nonempty precisely on the displayed hexagon, including all six edges and vertices. This argument works for all relative sizes of \(u,p\). The pooled formulas are used only when \(u,p,z>0\).

The Hessian has positive leading entry and determinant \(36z(u+p+z)/(up)>0\). Direct differentiation gives \(B_y=6(a-b)\), \(B_t=6z(b-k)\). All open edges except \(y=0,0<t<p\) have the claimed feasible descent directions. On the lower slope, either increasing \(y\) decreases the value, or the inward sign gives \(a\ge b=u+z>k\), so decreasing \(t\) along that slope decreases it.

The six corner checks do not borrow open-edge stationarity conditions. In the cyclic vertex order used in the hexagon note, the respective directions are

\[
(0,1),\ (0,1),\ (-1,0),\ (-1,0),\ (0,-1),\ (0,-1).
\]

Their derivatives are respectively

\[
-6zp,\ -6z(u+p),\ -6(s+p+z),\ -6(s+p),\ -6z(u+z),\ -6z^2,
\]

all strictly negative, and every direction is feasible for a sufficiently small step. The only remaining boundary minimum has \(t=p^2/(p+z)\) and \(s\ge u+zp/(p+z)\), exactly the hypotheses of the already certified lower-face lemma.

For an interior minimum, all three scores equal \(\lambda\). When \(u\le s\), feasibility gives \(\lambda>s\ge u\), \(\lambda<u+p\), and

\[
\lambda-(s+p)=\frac{z(u-s)-p(s+p)}{u+p+z}<0.
\]

Consequently \(X'=u(\lambda-s)\), \(h'=u+p-\lambda\), \(v'=0\) lie strictly inside the old three-type rectangle. They reproduce all three pooled scores and the unchanged cubic part. Its interior certificate therefore applies, with positive denominator \(p-\beta=h'\). This includes \(u=s\). The earlier incidence-independent incoming-profile theorem covers \(0\le u\le p/2\), including zero. Together these arguments prove the claimed entire range \(u\le s\).

For every cube point, not just a feasible stationary point,

\[
ua+pb+zk=(u+p+z)\lambda
\]

and therefore

\[
B-B_{**}=3\{u(a-\lambda)^2+p(b-\lambda)^2+z(k-\lambda)^2\}\ge0.
\]

This independently confirms the direction of the unrestricted scalar lower bound used for the middle and large ranges.

## Continuous scalar certificate

Both scalar notes, all three mathematical sources, and their complete coefficient records were read. The second analytic reviewer independently checked the same material. The middle certificate clears the positive denominator by \(9D\), with \(D=u+p+z\), after normalization \(s=1\). Its affine map covers exactly the closed box \(12/25\le p\le1\), \(1\le u\le2\), \(0\le z\le1/2\). The 125 tensor coefficients have 121 positive and four zero entries. The independent verifier reconstructs the quartic using integer mass scaling by fifty, divides by \(50^4\), and uses triangular elimination in the explicitly expanded Bernstein basis. Its coefficient agreement and zero residual certify the whole continuous box. The zero coefficients are not used to infer an equality classification.

The large certificate is exactly \(45D(B_{**}-\Phi-4N^3/9-3zp^2)\). Its map covers the complete closed box \(2\le u\le3\), \(4/9\le z\le1/2\), \(12/25\le p\le1\). All 100 Bernstein coefficients are positive, with minimum \(737317/6561\). The forward and inverse binomial formulas and index ranges are correct; all power coefficients, including omitted zeros, are reconstructed. No subdivision was executed. Since \(D\le9/2\), its uniform cubic gap is exactly at least \(1474634/2657205\) in normalized coordinates and \(1474634s^3/2657205\) before normalization.

The optional conditional stationary appendix in the middle note also passes independent analytic review, including its \(t=3/2\) split and the implication \(u-s>2d/3\). It is not a dependency of the complete assembly. In particular, it is not substituted for the large-group statement with \(\Phi\).

## Mass division and dependency

The committed common-incoming flip theorem permits all four incidences and proves the target for \(p\le12s/25\) or \(z\ge s/2\). Its proof uses the previous three-type theorem and incoming variance, so there is no circular use of the present four-type conclusion. Outside that screen, \(12s/25<p<s\) and \(0<z<s/2\). Every incoming mass then belongs to a covered range:

| Incoming mass | Applicable complete argument |
| --- | --- |
| \(0\le u\le s\) | Actual hexagon theorem and the small incoming shift. |
| \(s\le u\le2s\) | Unpenalized actual group bound and the middle scalar box. |
| \(u\ge3s\) | Incoming coefficient-two theorem, since \(2su/[3(s+u)]\ge s/2>z\). |
| \(2s<u<3s\) with \(z\le2su/[3(s+u)]\) | The same incoming theorem, including equality at its threshold. |
| Remaining \(2s<u<3s\) | Necessarily \(4s/9<z<s/2\), so the penalized actual group bound and large scalar box apply. |

The incoming variance theorem uses the entire incoming group at the designated endpoint and does not prescribe its incidence to the second endpoint. At \(u=2s\), the middle bound applies. At \(u=3s\), the incoming threshold is exactly \(s/2\). At the flip thresholds, the closed flip theorem applies. Thus there is no omitted transition or mass boundary.

The proof normalizes only after restricting to \(s>p>0,z>0\). At \(p=0\) or \(z=0\), the desired bonus is zero and the ordinary tournament theorem suffices. At \(p=s\), the maximizing inverse split has a zero core label and matching gives precisely the stated quantitative tournament inequality. Removing zero-weight labels and the zero-total-mass case require no division. For adjacent-pair splits with \(p>s\), optimization takes place at the matching endpoint rather than at the inadmissible split \((p,s-p,z)\).

## Single-pair consequence and scope

For a partial orientation with only the pair \(\{M,c\}\) missing, completing it by \(M\to c\) changes no other score. In the saturation identity, the cubic part moment increases by \(3sz(s+z)\) on forming the missing part, while the score energy decreases by \(s(2pz+z^2)\). Hence

\[
F_{\rm pair}^{\rm sat}=N^3-S_T+3sz(2p-s).
\]

Equivalently, deleting the repeated edge costs \(3s^2z\) and makes distinct triples of total weight \(6szp\) eligible. Both derivations have the same sign. For \(p\le s\), the theorem then gives

\[
\frac59N^3-F_{\rm pair}
\ge3zp^2-3sz(2p-s)=3z(s-p)^2.
\]

For \(p\ge s\), matching supplies the zero right side. The conclusion is therefore \(3z(s-p)_+^2\), also for a legal distinct-edge subset. Exchanging endpoints supplies another valid lower bound; taking their maximum is justified, whereas adding them is not.

The adjacent-pair consequence concerns exactly the family obtained by splitting one tournament label into two labels with identical tail incidence, leaving the two adjacent core pairs missing. Its tail types are \(000,001,110,111\); the absent repair type \(101\) ensures the inverse saturation is legal. This result does not cover all eight adjacent-pair incidences or general missing-pair graphs. It imposes no support size or rationality bound inside its actual four-type scope.

## Fixed calibration and failure record

The corrected calibration source and complete retained result pass read-only inspection. The four symbolic checks express weighted-score conservation, its weighted square completion, the corrected threshold derivative, and the single-pair deficit difference. Their polynomial formulas were independently derived during this audit.

Each of the seven prescribed tournaments has positive mass in all four tail types. Its ordinary saturation, optimized inverse split, and single-pair saturation give 21 receiver objects. Their multiset counts are 750, 2,431, 2,431, 1,155, 1,155, 2,431, and 1,155 by fixture, totaling 11,508. These agree with the support counts and with direct four-label-multiset construction in the shared receiver. All fixture weights are integers, so the core conversion's use of integers is exact on this fixed list.

The residual large fixture has \((s,z,u,p)=(20,9,41,15)\), with \(1640/183<9<10\), so it tests the intended residual box and retains nonzero \(\Phi=5125/9\). The threshold fixture has actual outgoing mean \(4/7<7/2\), transition flow \(X_0=141/2\), and verifies the corrected comparison through that feasible point. The final fixture has two positive single-pair floors, 6,480 and 2,160, compared by their maximum. The fixture record checks actual conversions and named branches; it is not a support search or a proof by sampling.

One initial mathematical invocation stopped at the symbolic assertion before any fixture ran. Its preserved source incorrectly multiplied the already weighted quantities \(ua,pb\) again in the conservation identity. The corrected identity is \(ua+pb+zk=K\), exactly as in the unchanged mathematical proof. Comparing the two retained sources shows that the only other changes are the failure ledger and its resource accounting. The initial snapshot hash agrees with the failure record and the traceback identifies the pre-fixture assertion.

The failed invocation has no exported CPU or RSS measurement; those fields are honestly null. Its record retains the exact historical command and the four-second CPU limit installed before source execution, and conservatively charges those four seconds. The successful calibration records 0.032905 process CPU seconds before export and 22,953,984 bytes peak RSS. Together with the three scalar invocations, the recorded successful CPU is 0.149706 seconds. Adding the conservative failure charge gives 4.149706 seconds; this is a charged total, not a measurement of the failed process. The largest measured successful RSS is 24,854,528 bytes. Export and teardown remain outside the CPU snapshots, and the failed process's peak RSS is unknown. This external audit adds zero mathematical executions.

## Final alignment and frozen artifact

The final primary revision was read in full after the producer froze its calibration and resource disclosure. It agrees with the proved hypotheses, complete mass division, seven-fixture record, and preserved failed invocation. The local route charge of 4.102792 seconds excludes the separately allocated large scalar producer; the aggregate charge above includes it. Historical shell guards and allocation changes are producer provenance, distinct from the measured successful snapshots. No additional correction is required.

The following SHA-256 values were checked from the frozen files. This review pins all seventeen producer and component-review artifacts without changing them.

| Artifact | SHA-256 |
| --- | --- |
| [Main assembly](endpoint-cube.md) | `212b2333228088359a7eb04b9525700140521b88d5ef2e24aa8bdd87f144acaa` |
| [Hexagon proof](endpoint-hexagon.md) | `241d5bf0133725da573135cd7dacc21d8063acb227568cdcef3a27d98a5cbc32` |
| [Hexagon review](endpoint-hexagon-review.md) | `0527f1db3fbadba38359f5df58117ef2695afbd3d5babcdf82a68bc2895e990c` |
| [Middle scalar note](endpoint-cube-middle.md) | `8cd8a036f06e6dee40d150f44dfb1c9bf85b581b2756699c1c4793a602b26206` |
| [Middle producer](endpoint-cube-middle.py) | `19d63ea47b9f9ee07a3b07e42794dcf4f371bee8bd44966438a7dd8ac1f57678` |
| [Middle result](endpoint-cube-middle-result.json) | `dffd6b1b4b430cc7f28792483ee80e9f12b82351c1eecfaaf44f76aad1c6a5ad` |
| [Middle verifier](endpoint-cube-middle-review.py) | `9a6a1d3d4868df430c039bf0f20a5fef2b127f6145b900ba8dba91efd0ff58b6` |
| [Middle verifier record](endpoint-cube-middle-review.json) | `31178d1073e6130eeb974aea5972739110ae1251dcec3478e59dfaa35758de20` |
| [Middle review](endpoint-cube-middle-review.md) | `cd4aac1ea63d2e4631d6516cec729138ae3f7463801c2bac830863a590e4022d` |
| [Large scalar note](endpoint-cube-large.md) | `336a756952a97c154863762fd15881d96bc6b3be35d7658b933869ce658991ea` |
| [Large producer](endpoint-cube-large.py) | `4c5d55bdd18dc2b44897d815829d8c483d0e8f71911c2699a1fa617227ac7a58` |
| [Large result](endpoint-cube-large-result.json) | `3742210c35f66e00e5ffbb97ee4c68921e82bb916c8c1cf0eb1a55c5a2d49447` |
| [Large review](endpoint-cube-large-review.md) | `d66dd17cf166bb1e199a3b12fa08b220523c03c757f937b738e59935ed8cbbf0` |
| [Corrected fixed checker](endpoint-cube-check.py) | `30baf148c27c36e9fa40e998916257c1c40b64747ba291d10a9a97bf91cc3497` |
| [Fixed result](endpoint-cube-check-result.json) | `c7cab4af304ea22b16f0260399c36135557351bd1a7536fb9a1984a78f71e061` |
| [Initial checker snapshot](endpoint-cube-check-initial.py) | `ea3bb1bb24396702f52d91584d38f5f60c4b1d5d3274db1567176c801a7403fe` |
| [Failure record](endpoint-cube-check-failure.json) | `9b64835f5298f75cbcd4188de4b58b06a361693b0165f50dffb2dca8d8a600bb` |

The unchanged helper used by the middle producer and fixed checker is [quantitative-pair-check.py](quantitative-pair-check.py), SHA-256 `19be901e7f383737a1be3559fa05c93d5c1e3e5bbc40a3e6e524f3bad8b5b797`. The independent middle verifier and large producer import no such mathematical helper. The earlier arbitrary-incidence dependencies were also checked at these hashes:

| Dependency | SHA-256 |
| --- | --- |
| [Common incoming flip](common-incoming-flip.md) | `d0e077be8044354ad732f1ec7e1e2f3b1d7346109ab6e286995d781afee0a363` |
| [Coefficient-two variance](pair-variance-coefficient.md) | `e6f97de3e308a75b03e0d309dee56fe795c9f22502237c0e1c1145206b277fae` |
| [Incoming profile](incoming-profile.md) | `80e0970c730dd9e6efd52ec3da843893c5ac8028d6ff9375f9867ad977f79bda` |
