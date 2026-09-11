# Obstruction to the assembled type relaxation

## Result

The complete bound in [adjacent-type-energy.md](adjacent-type-energy.md), including incidence, type moments, pair-atom constraints, and all \(M,I,\Psi,\Gamma\) terms, can exceed \(5/9\) with only two positive tail types and positive core weights.

The exact example below has jointly realizable rational incidence, moment, and flow data. Its excessive upper value comes from loose simultaneous energy estimates. It is not a counterexample template.

A universally valid refinement closes this particular gap: apply the energy bound after every partition of the incidence types into larger blocks, while retaining the exact original core contribution. For the example, putting the whole tail into one block lowers the upper bound strictly below \(5/9\). This partition refinement and the exact example passed two independent analytic reviews. The full arbitrary-support adjacent-pair class remains unresolved.

## Exact point

The missing pairs are \(ab,ac\), with \(b\to c\). Set

\[
x=y=z=\frac1{1000},\qquad
h_{001}=\frac1{50},\qquad h_{010}=\frac{977}{1000},
\]

and set the other six type masses to zero. The type bits indicate arcs from \(a,b,c\) toward a tail label. Prescribe

\[
Q_{001}=h_{001}^2=\frac1{2500},\qquad
Q_{010}=\frac7{16}h_{010}^2=\frac{6681703}{16000000},
\]

\[
A_{001,010}=\frac3{10}h_{001}h_{010}
=\frac{2931}{500000},\qquad
A_{010,001}=\frac7{10}h_{001}h_{010}
=\frac{6839}{500000}.
\]

All masses are positive on the declared core and two types, their total is one, and \(0<Q_\sigma\le h_\sigma^2\). The flows are nonnegative and sum to the type-mass product. The pair-atom inequality has strictly positive slack:

\[
A_{001,010}^2+A_{010,001}^2-Q_{001}Q_{010}
=\frac{54408153}{10^{12}}>0.
\]

The incidence equations give \((p_a,p_b,p_c)=(0,977/1000,1/50)\), and \(T=h_{101}=0\). Thus the repair cost vanishes. Both types have outgoing core mass \(\ell_\sigma=1/500\).

Substitution into every branch of the complete type bound gives

\[
B_{001}=\frac{26165203}{5000000000},\qquad
B_{010}=\frac{436559513543}{1024000000000}.
\]

In particular, the mixed correction is retained: \(\Gamma_{010}=60135327/20000000000>0\). The exact resulting upper expression is

\[
\boxed{\quad
\widehat F_{\rm type}
=\frac{2895711449373}{5120000000000}
=\frac59+\frac{461403044357}{46080000000000}
>\frac59.
\quad}
\]

The [exact result](adjacent-flow-obstacle-result.json) records all \(M,I,\Psi,\Gamma,L\) values and both competing branches, rather than checking only the active branch.

### Joint realization

Use one label of type \(001\). Split the type \(010\) mass into six labels in proportions

\[
\frac1{40}(6,6,25,1,1,1).
\]

The sum of their squared proportions is \(7/16\). Direct the singleton toward the first two labels, of combined proportional mass \(3/10\), and direct the other four toward the singleton. This realizes exactly the stated \(h,Q,A\) data with rational weights.

For a complete concrete realization, orient the six labels within type \(010\) transitively. On the integer scale 40,000, the weights are

\[
(40,40,40,800,5862,5862,24425,977,977,977).
\]

The first three labels are the core, the fourth is type \(001\), and the rest are type \(010\). Add every eligible distinct triple. Since \(T=0\), the resulting template is legal. The complete edge set is in the exact result and passes the independent full-multiset checker. Its actual density is

\[
\frac{1466788861089}{6400000000000}<\frac59.
\]

The internal transitive orientation is only a witness that the aggregate data are jointly realizable; it is not asserted to optimize their density.

## Partition refinement

Let \(e_i\) be the outgoing score of tail label \(i\) inside the whole tail. For a label of original incidence type \(\sigma\),

\[
d_i=e_i+\ell_\sigma.
\]

Put

\[
S_\sigma=\sum_{i\in\sigma}w_i e_i
=\frac{h_\sigma^2-Q_\sigma}{2}
+\sum_{\rho\ne\sigma}A_{\sigma\rho},
\]

and define the exact core contribution

\[
C=6\sum_\sigma\ell_\sigma S_\sigma
+3\sum_\sigma h_\sigma\ell_\sigma^2.
\]

Then

\[
\sum_{\rm tail}w_i^3+3\sum_{\rm tail}w_i d_i^2
=\sum_{\rm tail}w_i^3+3\sum_{\rm tail}w_i e_i^2+C.
\]

This identity removes the possibly unequal core offsets before any types are joined.

For any partition \(\Pi\) of the positive incidence types, regard each block \(U\in\Pi\) as one group of tail labels and define

\[
h_U=\sum_{\sigma\in U}h_\sigma,\qquad
Q_U=\sum_{\sigma\in U}Q_\sigma,\qquad
A_{UV}=\sum_{\substack{\sigma\in U\\\rho\in V}}A_{\sigma\rho}.
\]

Every block is still a complete internal tournament. The flows between original types now inside one block contribute

\[
\sum_{\{\sigma,\rho\}\subset U}h_\sigma h_\rho,
\]

so its internal weighted score mean is exactly \((h_U^2-Q_U)/2\). Between different blocks, the aggregated flows retain \(A_{UV}+A_{VU}=h_Uh_V\).

Let \(B_U^{(0)}(\Pi)\) be the reviewed type-energy bound evaluated on these block data with every core offset set to zero. Its proof therefore applies to the tail-only scores, giving

\[
\sum_{\rm tail}w_i^3+3\sum_{\rm tail}w_i e_i^2
\ge\sum_{U\in\Pi}B_U^{(0)}(\Pi).
\]

Consequently,

\[
\boxed{\quad
\sum_{\rm tail}w_i^3+3\sum_{\rm tail}w_i d_i^2
\ge C+\max_\Pi\sum_{U\in\Pi}B_U^{(0)}(\Pi).
\quad}
\]

Use this expression in place of \(\sum_\sigma B_\sigma\) in the previous density bound. The original singleton partition is among the choices. In fact, both branches satisfy the exact translation identity

\[
B_\sigma(\ell_\sigma)
=B_\sigma(0)+6\ell_\sigma S_\sigma+3h_\sigma\ell_\sigma^2.
\]

Thus the partition refinement never weakens the existing bound.

The implementation must keep \(C\) from the original types and original flows. Replacing unequal offsets by block averages, or dropping flows that become internal during aggregation, would not preserve the displayed identity.

There are respectively one, two, and five partitions for one, two, and three positive types. The same theorem applies to all eight types; it does not depend on a support bound for the labels inside them. Zero-mass types are omitted. If the tail is empty, its energy and \(C\) are both zero.

### One block

Putting the whole tail into one block gives no external flow. If \(t=\sum_\sigma h_\sigma\) and \(Q=\sum_\sigma Q_\sigma\), its bound is exactly

\[
C+I(t,Q)\ge C+\frac49t^3.
\]

For the exact point above, \(t=997/1000\),

\[
C=\frac{5548767}{1600000000},\qquad
I(t,Q)=\frac49t^3.
\]

The resulting density expression is

\[
\boxed{\quad
\widehat F_{\rm partition}
=\frac{1593230173}{2880000000}
=\frac59-\frac{752203}{320000000}
<\frac59.
\quad}
\]

This inequality holds for every internal orientation realizing the prescribed moments and flows, not just the transitive witness.

## One-type subcase

There are also analytic exclusions in the simpler case of a sole positive tail type. Write its mass as \(h\), second moment as \(Q\), and outgoing core mass as \(\ell\). Its assembled contribution is

\[
I(h,Q)+3h\ell^2+3\ell(h^2-Q).
\]

Compare with the legal four-label template obtained by putting one empty label of weight \(h\) in this type, with the same optimal repair. The difference between the relaxed upper expression and this base's density is at most

\[
h^3-I(h,Q)-3\ell(h^2-Q)
\le\left(\frac{3h}{2}-3\ell\right)(h^2-Q).
\]

Thus every sole-type configuration with \(\ell\ge h/2\) is excluded by the [four-label theorem](four-label-bound.md). If the sole type is \(111\), then \(\ell=0\); the relaxed expression is at most the four-label base density plus \(5h^3/9\). The [marked-sink theorem](sink-template.md) excludes that case as well.

The sole type \(000\) is also completely excluded. Here \(\ell=s=x+y+z\), and the core contribution satisfies

\[
F_{\rm core}=3z\{(x+y)^2-x^2\}\le\frac49s^3.
\]

The relaxed expression is \(F_{\rm core}+3sQ+h^3-I(h,Q)\). The case \(s\ge h/2\) was covered above. Otherwise set \(d=s/h\in[0,1/2]\), \(v=Q/h^2\), and \(i(v)=I(h,Q)/h^3\). It suffices to show

\[
\frac{5(1+d)^3}{9}-\frac{4d^3}{9}-1-3dv+i(v)\ge0.
\]

The following bounds prove it in three exhaustive regions:

| Region | Bound used | Resulting lower bound |
| --- | --- | --- |
| \(v\le5/9\) | \(i(v)\ge4/9\) | \(5d^2/3+d^3/9\) |
| \(v>5/9,\ d\ge5/18\) | \(i(v)\ge(3v-1)/2\) | \(-1/9+5d^2/3+d^3/9>0\) |
| \(v>5/9,\ d\le5/18\) | \(i(v)\ge1/4+3v^2/4\) | \(1/27+5d^2/3+d^3/9>0\) |

In the second row, \(3/2-3d\ge0\) permits replacing \(v\) by \(5/9\). In the third row, \(3v/2-3d\ge0\) permits the same replacement. The lower bound in that row follows from \(M\ge(3hQ-h^3)/2\) and the internal Jensen term. The zero-tail case is simply the three-label core. These one-type conclusions also passed two independent analytic reviews.

## Verification and resource

Neither NumPy nor SciPy was available in the checked interpreter. The [standard-library proposal search](adjacent-flow-obstacle-probe.py) used 14.000242 CPU seconds for 1,326,336 floating evaluations and 1,473 local restarts. It visited all 92 choices of one, two, or three positive incidence types. The [proposal record](adjacent-flow-obstacle-probe-result.json) is exploratory evidence only; it supplies no exclusion or exact certificate. No further stochastic run was used.

The [exact checker](adjacent-flow-obstacle-check.py) evaluates every branch with rational arithmetic, verifies all incidence and flow constraints, and checks the explicit joint realization against the full-multiset receiver. It also evaluates every partition in the earlier 476 actual orientation-weight fixtures, giving 863 partition-bound comparisons. None of those small fixtures has a strict improvement; the explicit ten-label realization does. Its two partitions are additionally checked against its actual energy.

The exact result records source hashes, the complete rational fixture, all active and inactive type branches, its realizing template, and verification counts. The partition theorem and the one-type exclusions are analytic results; finite examples only exercise the implementation.

One measured exact replay used 0.196 CPU seconds and 24.7 MiB peak resident memory. The proposal run did not record peak resident memory; its state retains at most 92 fixed-dimension incumbents. The proposal phase and exact checks remained within the 30-CPU-second allocation. No native solver, external numerical package, or second stochastic campaign was used.

## Remaining gap

The original assembled relaxation is insufficient even with two tail types. Partition refinement adds a necessary compatibility condition between the internal tournament energies of different type groupings and closes the displayed false positive.

No universal \(5/9\) bound is claimed after this refinement. Its continuous optimization and any further moment or row-score compatibility constraints remain open. The verified one-type cases do not settle every sole-type orientation.

From the repository root, reproduce the exact record with:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project python research/weighted-template-counterexample/work/adjacent-flow-obstacle-check.py --output research/weighted-template-counterexample/work/adjacent-flow-obstacle-result.json
```

To reproduce the bounded proposal phase separately:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project python research/weighted-template-counterexample/work/adjacent-flow-obstacle-probe.py --cpu-seconds 14 --seed 732991 --output <fresh-proposal-result.json>
```
