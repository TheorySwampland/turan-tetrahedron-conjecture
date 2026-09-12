# Three-type endpoint assembly review

**Verdict: PASS.** The complete [three-type endpoint theorem](triple-endpoint.md) proves that every legal template in the incidence family \(\{001,110,111\}\) has weighted ordered density at most \(5/9\), with arbitrary finite support, nonnegative real weights, and arbitrary orientations inside and between the tail groups. The proof covers the actual tournament energies, the feasible flow rectangle, and every boundary of its minimum. It does not resolve the unrestricted counterexample objective.

## Review scope

The reviewer read the unit's [entry document](../ENTRY.md) in full and audited the complete primary note, both auxiliary proof notes, all eight producer sources, and their retained result records. Two additional analytic reviewers independently checked the lower-flow proof and the stationary-cone and alternating-face arguments. Neither this reviewer nor these two reviewers executed a mathematical process, replayed a checker, enumerated support, or searched numerically.

The middle alternating-face endpoint argument was independently developed during this audit and supplied to the producer. That step is a proof contribution, rather than a wholly independent assessment of another author's argument. The producer's exact identity checks and the separate analytic review check that contribution. The lower-face note also has its own [review and contribution disclosure](triple-endpoint-lower-review.md); the additional lower-face audit here read and checked the complete assembled proof independently.

Only this review file was written by this audit. The producer's sources, results, and proof notes were left unchanged, and no commit was made.

## Actual template reduction

The three types have identical incidence to the two endpoints that are collapsed, and none is type \(101\). Thus the designated-arc reduction applies without a repair term. With the notation of the primary note, the actual collapsed tournament has

\[
M\to c,\qquad c\to I\to M,\qquad M\to P,
\qquad V\to c\to W,
\]

where \(P=V\cup W\). Its masses are \(s,z,u,p\), the mass of \(V\) is \(v\), and the actual flow is \(X=W_{I\to P}\). Consequently \(0\le X\le up\) and \(0\le v\le p\), without any assumptions on the internal or cross orientations.

Optimizing the inverse core split gives \((p,s-p,z)\) when \(0<p<s\), with numerator \(N^3-S+3zp^2\). The required inequality is therefore

\[
S\ge \frac49N^3+3zp^2.
\]

The matching and ordinary tournament theorems handle the zero core, zero bonus, and endpoint cases before any division by a vanishing group mass. The small incoming argument handles \(u=0\). The substantive scalar argument has \(s>p>0\), \(z>0\), \(u>0\). Empty \(V\) or \(W\) is allowed because the proof never divides by their masses separately.

## Group lower bound and threshold clamp

For a group of mass \(h\), second and third moments \(Q,R\), and mean external outgoing score \(b\), Jensen and the displayed expansion in the primary note give

\[
\begin{aligned}
&R+3h\left(b+\frac{h^2-Q}{2h}\right)^2-h^3-3hb^2\\
&=\frac12(h^3-3hQ+2R)
 +3\left(b-\frac h2\right)(h^2-Q)
 +\frac{3}{4h}(h^2-Q)^2.
\end{aligned}
\]

Here \(h^3-3hQ+2R\) is six times the sum of products over three distinct labels, and \(0\le h^2-Q\le h^2\). Thus the atom lower bound for \(b\ge h/2\) and the weaker affine correction for \(b<h/2\) have the asserted signs. No independence between a label's internal and external score is used.

The actual means are

\[
b_I=s+X/u,\qquad b_P=u+(zv-X)/p.
\]

In the middle range \(p/2\le u\le2s\), the first mean is at least \(u/2\). For the second mean, the threshold

\[
X_0=up+zv-p^2/2
\]

is nonnegative. When it lies below \(up\), the corrected lower bound \(L\) agrees with \(B\) at \(X_0\), is strictly convex in \(X\), and satisfies

\[
L'(X_0)=6s+(6zv-3p^2)/u\ge0.
\]

Hence an actual point above the threshold has energy at least \(B(X_0,v)\), a value at another feasible rectangle point. Below the threshold the actual point has energy at least \(B(X,v)\). This proves the lower bound by the rectangle minimum. It does not require the two groups to be simultaneously compressible to atoms, and it does not claim that a fractional flow is realized by an atom pair.

For \(u>2s\), expanding the actual incoming scores \(s+e_i+a_i\) discards only the nonnegative internal/external cross term and uses Jensen on \(a_i\). The established tournament stability bound and completion in \(Q_I\) give the constant loss

\[
\Phi=\frac{u(5u-9s)^2}{45}.
\]

It is independent of \(X,v\). The identical threshold comparison therefore gives \(S\ge\min B-\Phi\). No forbidden replacement of a negative square by a positive-part square occurs.

## Complete minimum classification

The quadratic part of \(B\) is positive definite. Its two derivatives are exactly

\[
B_X=6(b_I-b_P),\qquad B_v=6z(b_P-d_c).
\]

They give the following exhaustive classification in the middle range.

| Location of a minimum | Necessary condition and valid bound |
| --- | --- |
| Corner | The corner value is the energy of an actual four-label tournament whose two tail atoms have uniform cross orientation and uniform incidence to \(c\). Its legal inverse split has at most five labels, so the finite weighted theorem applies. |
| Face \(v=0\) | \(B_v=-6z(p+X/p)<0\), so moving into the rectangle decreases \(B\). No minimum lies here. |
| Open face \(X=0\) | \(v=p^2/(p+z)\) and \(s\ge u+zp/(p+z)\). These are precisely the lower-face lemma's hypotheses. |
| Open face \(X=up\) | \(v=p(u+p)/(p+z)\), hence \(z>u\); the inward derivative implies \(z(u-s)\ge p(s+p)\), hence \(u>s\). The upper-flow certificate holds on the larger cone \(s\ge p,u\ge s,z\ge u\). |
| Open face \(v=p\) | \(X=up(z+u-s)/(u+p)\) and \(X\ge zp\). Thus \(u\ge s\) and \(z\le s+p\), which are the needed alternating-face hypotheses. |
| Interior | The three scores agree. Their feasible coordinates fall in one of the three certified cones. |

The first and fourth rows use different certificates; an open-face condition is not imposed on a corner. In the large incoming range, the classification is also complete. The face \(v=0\) is still impossible. The face \(X=0\) would require \(s>u\), and an interior point would require \(u\le\lambda\le s+p\); both contradict \(u>2s\). What remains is the entire face \(v=p\), including its corners, or the open upper-flow face.

For \(z\le5p/12\), the coefficient-two incoming theorem applies directly because

\[
z\le5p/12<4s/9\le\frac{2su}{3(s+u)}.
\]

For \(z\ge5p/12\), the established dominant-group alternating certificate bounds the entire \(v=p\) face after subtraction of \(\Phi\): using its unconstrained flow minimum is valid as a lower bound on that face. Its hypotheses \(u\ge\max(2p,2s-p)\) hold. The open upper-flow face is covered by the new large-cone certificate. The primary note correctly does not apply the unpenalized finite corner theorem after subtracting \(\Phi\).

## Scalar and certificate audit

The matching-boundary shift is valid for the mixed \(V,W\) group. Only the incoming scores depend on the shifted marked mass. The two identities involving \(c_0,b_0\) give a positive derivative for \(0\le u\le p/2\), including \(u=0\); the split according to the sign of \(b_0\) is exhaustive.

The complete [lower-face proof](triple-endpoint-lower.md) was checked, including its normalization, use of the ternary surplus, both sides of the seam, feasibility of each boundary point, derivative endpoint bounds, and final Taylor square loss. The separate audit here independently checked all denominator clearings in the twelve identities. In the last branch, subtracting the loss \(z^6/(96g^3)\) from the boundary lower bound \(5z^6/(36g^3)\) leaves \(37z^6/(288g^3)>0\). Its stated strictness is valid under \(p,z>0\).

The middle alternating face uses the ternary identity with nonnegative masses \(r=s-p\), \(q=u-p\), and \(z\). When \(u>2p\), set \(k=u-2p\), so \(k/2\le r\le q=p+k\). The remaining quadratic in \(z\) is concave on \([0,r+2p]\); both endpoint values increase in \(r\) and are positive at \(r=k/2\). This proves the whole required interval, including its endpoint, without extending the lemma beyond its KKT hypotheses.

For the interior, \(h=p-\beta=v>0\), and scaling every mass by \(h\) proves that the certified homogeneous polynomial is exactly nine times \(h^3\) times the target gap. The three cone inverses are valid on their respective regions and exhaust the square \(0\le\alpha,\beta\le p\). The first cone has 45 positive remainder coefficients and two positive definite quadratic forms, with discriminant margins 6804 and 60507. The second has 61 positive coefficients. The third has 42 positive remainder coefficients and the displayed square multiplier \(K\), whose completed form is nonnegative. All 148 displayed coefficients match the retained records. Zero cone coordinates cause no gap; division by \(h=0\) is not used.

For the middle upper-flow cone, the exact subtraction of \(6(a^2-c^2)^2\) leaves 31 positive coefficients. For the large upper-flow cone, multiplication by \(45(z+p)>0\) clears the target and \(\Phi\) denominators, and all 35 coefficients are positive. The latter substitution covers \(u\ge2s\), \(z\ge u\), \(s\ge p\). These coefficient identities support all real nonnegative cone coordinates, not merely sampled inputs.

## Fixed record and resource audit

The final checker contains four exact alternating-face identities and six prescribed actual tournaments. Inspection confirms the stated core and tail orientations, direct reconstruction of every eligible repeated and distinct edge, independent summation of the ordered numerator, and direct four-label multiset legality checking. The six multiset counts are 126, 495, 210, 126, 210, and 330, totaling 1,497. All six use integer weights, so the fixture helper's integer conversion of the optimized core is exact on its stated inputs.

The fixtures cover the small incoming range, a distributed middle case, both large incoming branches, the uniform-incidence transformation obstruction, and a point whose actual outgoing mean is below its atom threshold. The last case checks the threshold comparison on the side where the uncorrected atom bound is unavailable. The small-\(z\) large-group fixture is not presented as a certificate for \(\min B-\Phi\) above the target.

The diagnostic with negative unconstrained flow has \(X=-10787/600000\), so its negative scalar gap is outside the feasible rectangle. The retained feasible lower-face value has positive gap \(2267807/333000000\). The uniform-incidence obstruction is an actual tournament with energy 363, while either proposed uniform switch gives 369; its actual target gap is positive. Neither is labeled a counterexample. The preliminary negative-coefficient expansions remain separate diagnostic records and are not used as positivity certificates.

The eight recorded resource snapshots total 0.203610 process CPU seconds before export, with maximum recorded peak RSS 22,691,840 bytes. These numbers agree with the primary ledger and result records. They exclude final serialization and teardown, as the primary note states. The historical shell limits and absence of other producer invocations are producer provenance; this audit did not rerun those commands. The recorded metadata correction was a failed file read, not a failed mathematical run. This review adds zero mathematical invocations.

## Frozen artifact

The following SHA-256 values were checked from the files after the producer declared the assembly frozen. Each result's source field agrees with its source file. The shared imported helper is [quantitative-pair-check.py](quantitative-pair-check.py), SHA-256 `19be901e7f383737a1be3559fa05c93d5c1e3e5bbc40a3e6e524f3bad8b5b797`; the producer sources do not invoke its main routine.

| Proof file | SHA-256 |
| --- | --- |
| [Main assembly](triple-endpoint.md) | `80116cf229222a5933d1000ccf8c7f427377d25b17815388ea4c5590a591c9a6` |
| [Interior and alternating face](triple-endpoint-interior.md) | `6e2ad414dd354013352f9db79ba27c8c88218521aac2b3e4e12c1381eb340c1d` |
| [Lower face](triple-endpoint-lower.md) | `a3f9984cfc366d7c4b56857949fe475014177e1c60743a35c3ec6a2688c66460` |
| [Lower face review](triple-endpoint-lower-review.md) | `31772f3a38002e2a6b2d1214e1a1cc9d658e4ff8741ece816f622cf56c9204b6` |

| Exact record | Source SHA-256 | Result SHA-256 |
| --- | --- | --- |
| [Expansion](triple-endpoint-expansion.py), [result](triple-endpoint-expansion-result.json) | `0873c7513f044e11c2ef942dfd234bcacdcbcf00d31a857cdb2558af3e6d7a63` | `aca1e865d79f05c433afaec541fa361d4d7bb080bdf9f58d8478449ec4a29e1b` |
| [Large cone](triple-endpoint-large.py), [result](triple-endpoint-large-result.json) | `4364e129eddf6221e30ad08b005533733b0cd855e5d2ef8ad72e2c7343a58cd0` | `7e2b75f1754e68f42e5ee1e92e2c6a7ad194181cacb1184a77baff8f08bfb891` |
| [Interior expansion](triple-endpoint-interior.py), [result](triple-endpoint-interior-result.json) | `95787f7e44d1ee7da2f6c8e0948d02138464f5953e5ea42bfe259c2f2adbc2bb` | `f62841dc89c6d23ca7f4a06b44ce399cb71f7fe9a47ac5939f83ddf3f764f18d` |
| [Stationary form](triple-endpoint-stationary.py), [result](triple-endpoint-stationary-result.json) | `20b3be409f0cddce3c68dadf17aa092aea1acf5e79920a400e5c6cc137a17859` | `53281bb7199612b0f03a9f36125188b296e8d10ceba6f5e9a3756e5e326cc33b` |
| [Upper diagnostic](triple-endpoint-upper.py), [result](triple-endpoint-upper-result.json) | `51e540452956ac447966529a254c6fa2a7572321ed4ab27fddf9855608e13052` | `7791ae6a77cbbd9399d73aef2704099f0658bac924ec75bdc9725ad9b653d654` |
| [Refinement](triple-endpoint-refinement.py), [result](triple-endpoint-refinement-result.json) | `91f8f9fb1ab3a2f1e10c49c625b9a72872600a166dd3fa96fe744aad8219f258` | `4eeca5e092536697a0f436d08a2ca44658f282fd7c24251a1bfafa3a49c35705` |
| [Lower identity](triple-endpoint-lower-check.py), [result](triple-endpoint-lower-check-result.json) | `1073e2cedbf15fc38338b40f80376bfe147334cfd941de1f5356dff52193cbc6` | `4c4bfb31096fda398855a60ab09196895019f94a94b5a7a146c40d3fbb6236ae` |
| [Final identity and fixture](triple-endpoint-check.py), [result](triple-endpoint-check-result.json) | `381f91dc90c80582ac4d77ec84d5c9d7e6ac78811a567cf674f3e6caaff18320` | `2428a9680ad639e3690e84ba7278fcf0a7167fbd8d6afc15293684554bf6e522` |
