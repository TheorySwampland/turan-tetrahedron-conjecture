# Incidence-type compression review

The proposed transfer identity and its compression consequence pass independent analytic review. The argument applies to actual finite weighted templates after replacing their distinct-edge set by an optimal repaired saturation. It does not assume that an arbitrary aggregate moment vector is realizable.

For exactly two adjacent missing pairs, every incidence type \(\sigma\) satisfying \(2L_\sigma\ge t\) can be reduced to one positive tail label without decreasing the optimal repaired density. Here \(t\) is the total tail mass, including every type, and \(L_\sigma\) is the core mass to which that type sends arcs. If every positive type satisfies this condition and at most four types have positive mass, the template has density at most \(5/9\). The bound on the number of types is a separate hypothesis.

## Object and repair

Let the missing pairs be \(ab,ac\), with \(b\to c\), and let the core weights be \(x,y,z\). Every other pair is oriented, so the tail induces a complete tournament. A bit \(\sigma_k=1\) means that core label \(k\) sends an arc toward the tail label. Define

\[
L_\sigma=x(1-\sigma_a)+y(1-\sigma_b)+z(1-\sigma_c),
\qquad t=\sum_{i\text{ in tail}}w_i.
\]

Let \(h_\sigma\) be the total mass of type \(\sigma\), and let \(F^*\) be the optimal homogeneous density numerator at fixed weights and orientations. If the total mass is \(N>0\), the actual limiting density is \(F^*/N^3\).

The [exact adjacent-pair repair formula](missing-pair.md#two-adjacent-missing-pairs) is

\[
F^*=F_{\mathcal B}-P,
\qquad
P=6\min\{xyz,\min(xy,xz,yz)h_{101}\},
\]

where \(F_{\mathcal B}\) is the numerator obtained by retaining every eligible distinct triple. The only eligible tetrahedra are \(abcd\) with \(d\) of type \(101\). Their deletion clauses share \(abc\), while their other three faces are private to the corresponding \(d\). One may delete the shared face, or retain it and delete a cheapest private face for each such tail label.

A transfer within one type preserves all \(h_\sigma\), so both aggregate repair options and their minimum are constant. An optimal repair recipe can be chosen once for the entire transfer: select the same shared/private option and, in the private option, a fixed cheapest core pair. Individual private-face costs may vary with a transferred label's weight, but their sum stays constant. Ties and zero weights do not affect this argument.

Any original admissible distinct-edge set has numerator at most \(F^*\), so bounding this repaired saturation bounds every legal template with the stated orientation pattern.

## Transfer identity

Choose two labels in one type with \(i\to j\). Fix all orientations, the core weights, and every other tail weight. Write

\[
w_i=v,\qquad w_j=r-v,\qquad r>0,\qquad 0\le v\le r.
\]

The following masses contain only tail labels other than \(i,j\):

\[
\alpha=\sum_{i\to k}w_k,
\qquad
\beta=\sum_{j\to k}w_k,
\qquad
\gamma=\sum_{j\to k\to i}w_k.
\]

In particular, \(\alpha\) excludes \(j\); all three masses are constant during the transfer. Apart from terms affine in \(v\), direct edge counting gives

\[
\begin{aligned}
F^*(v)={}&C_0+C_1v
+3v^2(r-v)+3\alpha v^2+3\beta(r-v)^2\\
&+6\gamma v(r-v)+3L_\sigma\{v^2+(r-v)^2\}.
\end{aligned}
\]

The first nonlinear term is the repeated edge \(iij\). The next two count repeated edges from \(i\) and \(j\) toward other tail labels. A distinct triple containing both labels is eligible precisely when it forms the directed cycle \(i\to j\to k\to i\), giving the \(\gamma\) term. The final term counts repeated edges from the two labels toward the core. No distinct triple consisting of \(i,j\) and a core label is eligible, because the two labels have identical core incidences. All remaining edge contributions, including the constant repair penalty, lie in \(C_0+C_1v\).

Subtracting the endpoint chord therefore gives the exact identity

\[
\boxed{
F^*(v)-\frac{vF^*(r)+(r-v)F^*(0)}r
=3v(r-v)(v-D),
\qquad
D=\alpha+\beta-2\gamma+2L_\sigma.
}
\]

The signs can also be checked by classifying each other tail label:

| Relative orientation of \(k\) | Coefficient of \(w_k\) in \(\alpha+\beta-2\gamma\) |
| --- | ---: |
| \(i\to k,\ j\to k\) | 2 |
| \(k\to i,\ k\to j\) | 0 |
| \(i\to k\to j\) | 1 |
| \(j\to k\to i\) | -1 |

These four cases exhaust the possibilities because the tail is a tournament. Their total mass is \(t-r\), so

\[
D\ge2L_\sigma-(t-r).
\]

## Compression consequence

If \(2L_\sigma\ge t\), then \(D\ge r\). Whenever both selected weights are positive, \(0<v<r\), and hence

\[
F^*(v)<\frac{vF^*(r)+(r-v)F^*(0)}r
\le\max\{F^*(0),F^*(r)\}.
\]

Thus one endpoint strictly increases the repaired numerator and eliminates one positive label. The strict conclusion still holds at \(2L_\sigma=t\). The surviving label keeps its own incidences and tail arcs; no new missing pair is introduced. The chosen repaired template remains legal at the endpoint, and removing the resulting zero-weight label preserves legality.

Every step preserves the core weights, total tail mass, all type masses, and therefore every condition \(2L_\rho\ge t\). Repeating the operation finitely many times compresses the chosen type to one positive label. This works in the presence of any other types, regardless of whether they satisfy the condition. If every positive type satisfies it, every such type can be compressed in turn.

The condition is sufficient, not necessary. For an individual pair, the exact identity gives endpoint domination whenever the current source weight satisfies \(v\le D\); a uniform condition such as \(2L_\sigma\ge t\) is useful because it remains valid after every successive transfer. No preservation of second moments, cubic moments, or inter-type flows is claimed or needed.

## Finite-support conclusion and boundary

With at most four positive types, compression leaves at most four positive tail labels and the three core labels. The resulting template has at most seven positive labels and at most two missing pairs. The [seven-label adjacent-pair theorem](seven-label-adjacent.md), the [complete six-label theorem](six-label-complete.md), and the already established matching case cover this entire boundary. They imply

\[
F^*\le\frac59N^3.
\]

The original template is dominated first by repaired saturation and then by these endpoint transfers, so it satisfies the same density bound.

Zero-weight tail labels may be discarded initially. A zero-mass type requires no step; a singleton positive type is already compressed. If \(r=0\), both selected labels have zero weight and are discarded instead of using the chord formula. If \(t=0\), only the core remains. Zero-weight core labels may remain as formal incidence coordinates throughout the proof and be discarded afterward; alternatively, discarding any such core label immediately leaves at most one missing pair on positive support. All arguments use nonnegative weights and require only positive total mass.

The initial analytic review used no numerical execution, native solver call, or historical-file modification. The transfer polynomial was derived independently by edge type, and a separate reviewer checked the endpoint argument, repair invariance, iteration, and zero-weight boundary. The result does not settle the general adjacent-pair class when the type-mass condition or the four-type support hypothesis fails.

## Final artifact inspection

The completed [primary note](type-compression.md), [checker](type-compression-check.py), and [result](type-compression-result.json) were inspected in full. The checker was not rerun in this artifact audit. Its imported `bit`, `maximum_edges`, and `artifact` helpers were inspected, together with the complete independent receiver in [template.py](template.py). The helper constructs the correct fixed adjacent-pair orientation, enumerates eligible distinct triples, and implements precisely the shared/private minimum repair proved above. Every constructed template reaches the literal four-label-multiset receiver, which also computes its integer numerator.

The primary note's four classes \((A,B,C,D)\) give \(\Lambda=2A+C-D+2L_\sigma\), exactly the quantity called \(D\) in this review. Its omitted-affine polynomial \(3(r+\Lambda)v^2-3v^3\) agrees with the independent direct-edge derivation. The additional strict density corollary is valid: if a positive type initially contains at least two positive labels, a strict compression improvement followed by the seven-label upper bound forces the original density to be strictly below \(5/9\).

The recorded finite checks match the code's actual scope:

* Eight target types, sixteen relative-orientation patterns for two outside labels, and four core-weight fixtures give 512 fixtures. Seven positions on each transfer give 3,584 receiver calls; the five interior positions give 2,560 exact interpolation identities. The applicability condition holds in 288 fixtures, giving 1,440 strict comparisons.
* The compression fixtures contain all \(\sum_{k=1}^4\binom7k=98\) nonempty supports of size at most four among types \(000\) through \(110\). Each initially has two atoms per type. The number of transfers is \(\sum_{k=1}^4k\binom7k=294\), and their initial, endpoint, and final checks contribute \(2\cdot98+2\cdot294=784\) receiver calls.
* The sharpness template and its two endpoints add three checks. Thus the total is \(3584+784+3=4371\). The five repair-branch counters also sum to 4,371.

The multiset count independently reconciles to

\[
3584\binom{10}{4}
+\sum_{k=1}^4\binom7k
\left\{(2k+1)\binom{2k+6}{4}+\binom{k+6}{4}\right\}
+3\binom84
=1{,}226{,}435.
\]

These checks cover deterministic fixtures, with a fixed seed for the compression orientations. They are not exhaustive over weights or arbitrary tail tournaments. In particular, the zero-core and equality-threshold boundaries rest on the analytic proof, rather than being claimed as separately sampled fixtures. All 98 retained compression summaries have the stated support and strict score improvement. The recorded verifier time is 0.994424 CPU seconds and the recorded peak resident memory is 26,247,168 bytes; these are producer-run measurements, not a second execution by this reviewer.

## Sharpness audit

The constant \(1/2\) is sharp for the stated blanket endpoint-compression guarantee. Take a sole type \(000\), a two-label tail \(i\to j\), positive core mass \(L\), and tail mass \(t>2L\). With source weight \(v\in(2L,t)\), there is no other tail label and \(\Lambda=2L\). Either endpoint is the same one-atom weighted orientation up to relabeling, so its numerator is the same. Therefore

\[
F_*(v)-F_*(0)=F_*(v)-F_*(t)
=3v(t-v)(v-2L)>0.
\]

For every proposed coefficient \(c<1/2\), choose positive \(L/t\in(c,1/2)\), then choose \(2L<v<t\). This satisfies \(L\ge ct\) while defeating both endpoint merges. The argument is valid for real weights and can use rational choices throughout. It concerns this uniform compression rule, not the density theorem or simultaneous changes of other weights and directions.

The retained integer fixture \((a,b,c;i,j)=(2,2,2;13,1)\) is checked independently by its edge contributions. The core contributes \(3y^2z+6xyz=72\); repeated tail-to-core edges contribute \(3L(13^2+1^2)=3060\); and \(iij\) contributes \(3\cdot13^2=507\). Hence

\[
K=72+3060+507=3639.
\]

Either endpoint contributes \(72+3\cdot6\cdot14^2=3600\), giving the claimed loss of 39. There is no type \(101\), hence no eligible tetrahedron requiring repair. The retained edges have no reciprocal repeated pair, and their only distinct-label edge is the core triple, also verifying legality directly. Their normalized density is \(3639/8000\), with exact margin \(9K-5\cdot20^3=-7249\). A separate analyst independently confirmed the sharpness quantifiers, endpoint equality, arithmetic, and limited scope.

## Artifact pin

The following SHA-256 values were checked against the actual bytes after the final primary files were frozen. No primary correction was required.

| File | SHA-256 |
| --- | --- |
| [type-compression.md](type-compression.md) | `f0c6a3b418530a10cf5bc4f745d5ba7f7eb653d39979367e47c8630eff1cf96d` |
| [type-compression-check.py](type-compression-check.py) | `0b66e22460e906ad3f7abfca1d65acb5464ccf53509567dacf654e7d900d2412` |
| [type-compression-result.json](type-compression-result.json) | `72a32082837c9c2d1c32551155e147eb39302355bb1b67eed5f7a92e8628618f` |
| [adjacent-two-type-check.py](adjacent-two-type-check.py) | `e677581e09756f47c3c57e1ae2e41c8edadc4896130eabb1d2a1004c3387d478` |
| [template.py](template.py) | `49c8a5263b4f00841aaa710c3155489fd2cefbecd481e4929114d8b52b1972db` |

The two imported-file hashes and the checker hash agree with the dependency hashes retained in the producer result. The final analytic and artifact review passes within the scope stated above.
