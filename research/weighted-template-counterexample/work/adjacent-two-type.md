# Structural reduction for two tail types

## Result

For templates whose only missing repeated-edge pairs are \(ab,ac\), with \(b\to c\), twelve of the twenty-eight possible pairs of positive tail incidence types are excluded at arbitrary support and arbitrary nonnegative real weights. The result allows every orientation inside and between the two types.

The exclusions concern actual legal templates. They do not claim that the continuous two-type energy relaxation is bounded on the same support choices. The earlier [sole-type theorem](adjacent-one-type.md) remains the complete exclusion when only one positive type is present.

The two-type exclusions are

| Reason | Unordered type pair |
| --- | --- |
| No tail outneighbor of \(a\) | \(000/001,\ 000/010,\ 000/011,\ 001/010,\ 001/011,\ 010/011\) |
| No tail outneighbor of \(c\), additional pair | \(000/100,\ 000/110,\ 010/100,\ 010/110,\ 100/110\) |
| Weight interchange and exact repair | \(000/101\) |

Conditional repair and weight-transfer arguments give further exclusions inside several surviving pairs. For \(000/111\), there is an exact optimization of the core weights. Combining it with the new moment and tournament bounds gives a useful necessary inequality, but also a precise obstruction to using only collapsed score information.

No counterexample template or universal two-type theorem is claimed. The remaining sixteen type pairs are listed in the [exact record](adjacent-two-type-result.json).

## Convention and completion

Delete zero-weight labels first. If a core label disappears, the remaining positive support has at most one missing pair and is already excluded by the matching theorem. Hence the substantive case has positive core weights \(x,y,z\). Type bits record arcs from \(a,b,c\) toward a tail label, in that order. For fixed repeated-edge orientation \(D\), add every eligible distinct triple and make an optimal repair. The [exact adjacent-pair formula](missing-pair.md) gives the maximum legal density for this \(D\), so bounding this repaired saturation bounds every admissible distinct-edge set.

Only labels of type \(101\) cause an eligible tetrahedron. Put

\[
T=h_{101},\qquad m=\min(xy,xz,yz).
\]

The optimal density penalty is

\[
P=6\min(xyz,mT).
\]

One may delete the shared core face \(abc\), or delete a minimum-product private face \(abd,acd,bcd\) for every type-\(101\) label \(d\). The same core pair minimizes every private face cost. Ties permit either optimal choice.

Suppose a missing arc \(i\to j\) is added. The only newly forbidden distinct triples are retained triples \(ijk\) with an old arc \(i\to k\). If all such blockers are deleted, the resulting template is legal. Its density numerator changes by

\[
3w_iw_j\left(w_i-2\sum_{\text{retained blockers }k}w_k\right).
\]

There is now only one missing pair. A nonnegative change therefore reduces the density bound to the [arbitrary-support matching theorem](matching-theorem.md).

If \(a\) has no positive tail outneighbor, it has no positive outneighbor at all. Adding \(a\to b\) creates no blocker. The same argument applies to \(c\to a\) when \(c\) has no positive tail outneighbor. This proves the eleven baseline exclusions in the table. More generally, either argument works for any number of types contained respectively in

\[
\{000,001,010,011\},
\qquad
\{000,010,100,110\}.
\]

The weighted formula also gives convenient sufficient screens:

\[
x\ge2p_a,\qquad z\ge2p_c,\qquad
y\ge2(z+p_b),
\]

where \(p_a,p_b,p_c\) are the respective outgoing tail masses. Any one inequality suffices, using an \(a\)-source addition, \(c\to a\), or \(b\to a\). An existing repair can only decrease the retained blocker mass.

## The pair \(000/101\)

Fix the weighted tail, including every internal and cross-type arc. Let \(F^*(x,y,z)\) be the density numerator of its optimally repaired saturation. Except for \(3y^2z\), every term is symmetric in \(x,z\). The repair penalty is symmetric as well. Consequently

\[
F^*(z,y,x)-F^*(x,y,z)=3y^2(x-z).
\]

Interchange \(x,z\) if needed to arrange \(z\ge x\), without decreasing the density.

If the optimal repair deletes \(abc\), add \(b\to a\). Both tail types point toward \(b\), so its only old outneighbor is \(c\). The sole blocker \(abc\) is already absent.

Otherwise choose optimal private repairs. Since \(xy\le yz\), a minimum-product core pair can be chosen as \(ab\) or \(ac\). If it is \(ab\), delete every \(abd\) with type \(101\) and add \(a\to b\). If it is \(ac\), delete every \(acd\) with type \(101\) and add \(a\to c\). In either case, the deleted triples are exactly the blockers, because the type-\(101\) labels are all of \(a\)'s tail outneighbors.

The repeated-edge addition increases the density numerator by \(3w_i^2w_j\). Each branch therefore reduces to one missing pair. This proves the twelfth unconditional exclusion, including repair ties. Zero core weights are also harmless: deleting their labels already leaves at most one missing pair.

## Conditional branch

### Shared repair

Suppose \(101\) is paired with another type, and deleting \(abc\) is optimal. For positive core weights this means \(T\ge\max(x,y,z)\); the repair formulation itself also covers zero weights.

If the other type is \(000,001,\) or \(100\), both types point toward \(b\). Adding \(b\to a\) is therefore safe after the shared deletion.

If the other type is \(000,010,\) or \(111\), the incidences of \(a,c\) toward every tail label agree. After deleting \(abc\), the repaired saturated density is affine in \(x\) while \(x+z\) is fixed. One of the endpoints \(x=0\) or \(z=0\) has at least the original density, and that endpoint has at most one missing pair on positive support.

Thus the shared-repair branch is excluded for \(101\) paired with

\[
000,\quad001,\quad010,\quad100,\quad111.
\]

For an arbitrary admissible distinct-edge set with \(abc\) absent, the transfer is convex rather than necessarily affine: omitting an eligible \(ac\)-tail triple contributes a nonnegative quadratic coefficient under this transfer. Alternatively, domination by the repaired saturation avoids any need to use that stronger observation.

### The pair \(010/101\)

Put \(u=h_{010}\). Its exact weight-interchange identity is

\[
F^*(z,y,x)-F^*(x,y,z)
=3y(y-2u)(x-z).
\]

If \(y\ge2u\), arrange \(z\ge x\) without decreasing the density. In the private-repair branch, a cheapest face can again be chosen on \(ab\) or \(ac\). Only type \(101\) consists of outneighbors of \(a\), so the corresponding addition is safe. The shared branch was already excluded by affine transfer. Therefore the entire pair is excluded whenever \(y\ge2h_{010}\).

Even without that weight inequality, the private branch is excluded whenever a cheapest core pair can be chosen as \(ab\) or \(ac\). Thus a counterexample in this pair would require the private \(bc\) face to be strictly cheaper than both alternatives, as well as \(y<2h_{010}\).

### The pair \(001/101\)

Put \(u=h_{001}\), \(Q_{001}=\sum_{i\in001}w_i^2\), and \(W=A_{101,001}\). The exact swap identity is

\[
F^*(z,y,x)-F^*(x,y,z)
=3(x-z)\left\{y^2+u(x+z+2y)-Q_{001}-2W\right\}.
\]

The asymmetric terms are precisely

\[
3y^2z+3uz^2+3Q_{001}x+6uyz+6Wx;
\]

all other terms and the optimal penalty are symmetric in \(x,z\).

If \(x\le z\), no swap is needed. If \(x>z\) and the displayed bracket is nonnegative, swapping does not decrease the density. In either situation the shared or private repair completes safely, just as for \(000/101\).

A counterexample in \(001/101\) must therefore satisfy

\[
x>z,\qquad
y^2+u(x+z+2y)-Q_{001}-2W<0,
\]

and must have the private \(bc\) face as its unique cheapest repair. These are necessary conditions, not an existence assertion.

## Exact core optimization for \(000/111\)

Write

\[
s=x+y+z,\qquad u=h_{000},\qquad v=h_{111}.
\]

Fix every tail weight and arc. Replace the three core labels by one label of weight \(s\), receiving all arcs from type \(000\) and pointing toward every type-\(111\) label. The result is a complete weighted tournament. Let \(F_T\) be the density numerator of its saturated template.

Direct counting gives

\[
F^*=F_T+J,\qquad
J=3yz(2x+y-2v)
=3yz\{2(s-v)-y-2z\}.
\]

In particular, all dependence on the distribution of the core mass is confined to \(J\). Its exact maximum is

\[
\boxed{\quad
\max_{x+y+z=s}J=\frac49(s-v)_+^3.
\quad}
\]

If \(s\le v\), the bracket is nonpositive and the maximum zero is attained with \(yz=0\). If \(s>v\) and the bracket is positive, apply AM–GM to

\[
y,\qquad 2z,\qquad 2(s-v)-y-2z,
\]

whose sum is \(2(s-v)\). Equality is attained at

\[
x=v,\qquad y=\frac23(s-v),\qquad z=\frac13(s-v).
\]

Thus \(s\le v\) is excluded by reducing to an endpoint and the matching theorem. If \(s\ge7v\), move to this maximizing core distribution; then \(z\ge2v=2p_c\), so the weighted \(c\to a\) completion screen excludes it. Only

\[
v<s<7v
\]

survives these two elementary comparisons.

### Moment and marked-score estimate

Let \(t=u+v\), \(N=s+t\), and \(q=Q_{000}+Q_{111}\). The collapsed tournament has second moment \(s^2+q\), and its core label has outgoing score exactly \(v\). The [new moment bound](tail-moment-bound.md) and conditional Jensen give

\[
S_T:=R_T+3\sum_iw_id_i^2
\ge
S_{\rm cond}:=
s^3+M_*(t,q)+3sv^2
+\frac3t\left\{su+\frac{t^2-q}{2}\right\}^2.
\]

The sum of the tail weighted scores is exactly \(su+(t^2-q)/2\). The baseline tournament stability inequality independently gives

\[
S_T\ge
S_{\rm stab}^{(3/4)}:=
\frac49N^3+\frac{3}{4N}\left(s^2+q-\frac{N^2}{3}\right)^2.
\]

The [optimal stability theorem](tournament-moment-frontier.md) strengthens the coefficient to \(5/4\); write the resulting expression as \(S_{\rm stab}^{(5/4)}\). Consequently the universally valid necessary bound

\[
\boxed{\quad
F^*\le
N^3-\max(S_{\rm cond},S_{\rm stab}^{(5/4)})
+\frac49(s-v)_+^3
\quad}
\]

combines exact core optimization with sharp rational moments and the marked core's score. It is weaker than retaining all type-level score constraints.

### Exact obstruction to the collapsed estimate

Use normalized masses

\[
s=\frac25,\qquad u=\frac4{15},\qquad v=\frac13,\qquad
q=\frac{41}{225}=u^2+v^2.
\]

Each tail type is one atom, so the prescribed masses and moments are jointly realizable. The exact sharp tail third moment is already attained; a better moment minimum cannot fix the following gap.

At this point,

\[
S_{\rm cond}=\frac{4501}{10125},\qquad
S_{\rm stab}^{(3/4)}=\frac{7501}{16875}.
\]

The collapsed estimate gives

\[
\widehat F_{\rm collapsed}
=\frac59+\frac1{30375}>\frac59.
\]

This diagnostic survives the stronger stability coefficient \(5/4\): since \(s^2+q-1/3=2/225\), its stability expression is exactly \(4501/10125\), equal to \(S_{\rm cond}\). The quoted stability theorem is proved separately; this note checks its effect on the displayed point. The collapsed second moment \(77/225\) lies below \(3/5\), so the separately established high-moment frontier does not apply.

The missing information is joint score variance. If the single type-\(111\) atom points toward the single type-\(000\) atom, their outgoing scores in the collapsed tournament are \(u\) and \(s\). Conditional Jensen omits the exact energy

\[
\frac{3uv}{u+v}(s-u)^2=\frac{16}{2025}.
\]

If the cross arc is reversed, that variance term is \(3uv(s+v)^2/(u+v)\), which is larger in this example. More generally, two singleton types force one of these two variance values; an arbitrary continuous interpolation of their scores is not realizable.

Choose the maximizing core weights and the first cross direction. The full integer-weight template has weights

\[
(15,2,1,12,15),\qquad \sum_iw_i=45,
\]

with the last two labels of type \(000,111\), and the last pointing toward the fourth. It is legal and has exact density

\[
\frac{16636}{30375}
=\frac59-\frac{239}{30375}.
\]

The full singleton partition already has exact energy for these tail atoms and excludes the point. This is an obstruction only to the explicitly displayed collapsed estimate, not a false positive of the full two-partition relaxation and not a counterexample template.

### Equivalent marked-tournament target

The universal \(000/111\) exclusion is equivalent to the following marked-vertex strengthening of the weighted-tournament inequality:

\[
\boxed{\quad
S\ \mathrel{\stackrel{?}{\ge}}\
\frac49N^3+\frac49(s-d_{\rm mark})_+^3,
\quad}
\]

for every complete weighted tournament of total mass \(N\), every marked vertex of weight \(s\), and its outgoing score \(d_{\rm mark}\), where \(S=R+3\sum_iw_id_i^2\). This inequality is an unproved target in this record.

Indeed, partition the other tournament labels into the marked vertex's in- and outneighbors. They become types \(000\) and \(111\) when the marked vertex is replaced by the three-label core. Put \(v=d_{\rm mark}\). At the maximizing core distribution already computed above, the repaired saturation has density numerator

\[
\max F^*=N^3-S+\frac49(s-v)_+^3.
\]

Thus the target implies the full \(000/111\) bound, while that bound implies the target whenever \(s>v\) and both tail groups are nonempty. If \(s\le v\), the target is the existing ordinary tournament inequality. Zero-mass, empty-group, and endpoint cases follow from the existing matching or sole-type theorems, or by continuity. No new search or proof of the marked inequality is asserted.

## Verification and limit

The analytic reductions and the final implementation passed independent review, including a further independent audit of the branch conditions and scalar minimizer. The [checker](adjacent-two-type-check.py) verifies three symbolic swap identities, three shared-repair affine identities, and two core-optimization identities. It tests the core formula and explicit completion on 1,248 orientation-weight examples across the twelve excluded type pairs. Original and completed templates undergo 368,256 full four-label-multiset checks.

The examples exhaust the tail orientations for group sizes \(1+1,1+2,2+1\), using four fixed core-weight fixtures. For group sizes \(2+2\), they use eight stated orientation codes with the same weight fixtures. They are implementation checks; the arbitrary-support exclusions follow from the structural proof.

The completed examples exercise 624 safe \(a\)-source additions, 520 safe \(c\)-source additions, 44 private \(ab\) repairs, 26 private \(ac\) repairs, and 34 shared repairs. Twenty-six examples interchange the \(a,c\) weights before completing. The separate exact obstruction adds a legal five-label realization with 70 multiset checks.

The collapsed diagnostic used a fixed rational grid of denominator thirty, with 154 points in \(v<s<7v\). It evaluated the conditional-moment minimizer in \(q\) at each point against the baseline \(3/4\) stability term, retained the displayed obstruction, and then checked that point exactly against the new \(5/4\) term. This is a finite diagnostic of that weaker estimate, not a search over actual templates or a universal optimization claim. For reproducibility, with \(\alpha=su/t^2\), the chosen \(q\) is

\[
q=
\begin{cases}
\frac49t^2+2su,&\alpha\le1/36,\\
t^2/2,&1/36\le\alpha\le1/4,\\
\min(2su,u^2+v^2),&\alpha\ge1/4.
\end{cases}
\]

These choices minimize \(M_*(t,q)+3\{su+(t^2-q)/2\}^2/t\) over \(0<q\le u^2+v^2\): below \(q/t^2=1/3\) the function decreases, and its only remaining active moment supports are \(k=2\) and \(k=1\). Their stationary points and common endpoint give the three cases above. The comparison with the additional stability term is evaluated at that same \(q\), without claiming to minimize their maximum.

One preliminary exact diagnostic used 0.003843 CPU seconds. The first complete checker used 0.270854 CPU seconds; the frozen final replay used 0.263280 CPU seconds and 25.484375 MiB peak resident memory before its final JSON export. These primary runs total 0.537977 recorded CPU seconds. No stochastic search, native solver, or new dependency was used. Source and dependency hashes are retained in the result. The [final artifact audit](adjacent-two-type-review.md) records its independent mathematical and implementation checks. The batch remains within its 30-CPU-second, 250-MB allocation.

The unconditional result reduces twenty-eight two-type support choices to sixteen for actual templates. The conditional screens and core reduction further restrict some of those families. They do not prove the full two-type class, even after the new [exact two-group flow-feasibility criterion](two-type-flow.md); feasible incidence and moments still need compatible score energies.

From the repository root, reproduce the exact record with:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project python research/weighted-template-counterexample/work/adjacent-two-type-check.py --output research/weighted-template-counterexample/work/adjacent-two-type-result.json
```
