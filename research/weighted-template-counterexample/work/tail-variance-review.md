# Tail variance partition review

## Result

**PASS.** The new [tail partition bound](tail-variance-bound.md) applies the [joint tournament variance theorem](marked-variance.md) safely inside every partition block. The original core contribution is preserved exactly, the variance correction is confined to the internal energy of the expanded branch, and the existing moment/Jensen and external-energy bounds remain valid competitors. The conclusion applies to arbitrary finite weighted tail tournaments and does not depend on a bound on their positive support.

The [independent checker](tail-variance-review.py) and [exact record](tail-variance-review.json) verify the implementation on separately generated atom-level fixtures, including multiple atoms per original type, unequal core offsets, zero padding, and up to eight positive types. This review does not run an optimization search or prove a universal adjacent-missing-pair density exclusion. It also does not establish that the new term strictly improves the maximum over all partitions somewhere.

## Variance decomposition

Fix a block \(U\) of positive original types. For each atom \(i\), let \(e_i^U\) count only its outgoing mass within that block. Write

\[
m_{\sigma\mid U}=\sum_{i\in\sigma}w_i e_i^U,
\qquad \mu_\sigma=\frac{m_{\sigma\mid U}}{h_\sigma},
\qquad \mu_U=\frac{h_U^2-Q_U}{2h_U}.
\]

Counting the internal tournament pairs in each original type and the arcs between types gives

\[
m_{\sigma\mid U}
=\frac{h_\sigma^2-Q_\sigma}{2}
+\sum_{\rho\in U\setminus\{\sigma\}}A_{\sigma\rho},
\qquad
\sum_{\sigma\in U}m_{\sigma\mid U}=h_U\mu_U.
\]

The exact weighted variance decomposition is

\[
\begin{aligned}
V_U
&=\sum_{\sigma\in U}\sum_{i\in\sigma}
w_i(e_i^U-\mu_\sigma)^2
+\sum_{\sigma\in U}h_\sigma(\mu_\sigma-\mu_U)^2\\
&\ge V_U^{\rm between}
=\sum_{\sigma\in U}\frac{m_{\sigma\mid U}^2}{h_\sigma}
-\frac{(h_U^2-Q_U)^2}{4h_U}\ge0.
\end{aligned}
\]

The cross terms vanish separately in each original type. This proves the variance substitution without assuming equality in conditional Jensen. Internal flows between original types become internal scores of their common block; external block flows and core offsets do not enter this variance.

The joint tournament theorem has a positive coefficient on variance. Therefore

\[
R_U+3\sum_{i\in U}w_i(e_i^U)^2
\ge J_U:=
\frac49h_U^3+\frac{3(Q_U-h_U^2/3)^2}{4h_U}
+\frac{15}{8}V_U^{\rm between}.
\]

The safe replacement is \(I_U^{\rm new}=\max(I_U^{\rm frontier},J_U)\). Adding the variance term directly to the stronger frontier bound would not follow from either theorem. The joint term retains its proved coefficient \(3/4\) on the squared moment deviation; it does not replace that coefficient by \(5/4\).

For a block consisting of one original type, \(V_U^{\rm between}=0\). The frontier already contains the \(5/4\) stability term, so this singleton block receives no additional improvement from the new term.

## Energy assembly

Let \(f_i^U\) be an atom's outgoing mass in the other partition blocks. The exact zero-core-offset block energy is

\[
R_U+3\sum_{i\in U}w_i(e_i^U+f_i^U)^2
=R_U+3\sum_{i\in U}w_i(e_i^U)^2
+6\sum_{i\in U}w_i e_i^U f_i^U
+3\sum_{i\in U}w_i(f_i^U)^2.
\]

Applying \(I_U^{\rm new}\), the existing mixed bound \(\Gamma_U\), and the external-square bound \(\Psi_U\) to these three separate quantities is valid. The full-score Jensen branch bounds the same total block energy independently. Thus

\[
B_U^{\rm new}=\max\left\{
M_U^*+\frac{3L_U^2}{h_U},\;
I_U^{\rm new}+3\Psi_U+\Gamma_U
\right\}
\]

introduces no double counting. The external target groups in \(\Psi_U\) and \(\Gamma_U\) are the other partition blocks. The rational high-moment tangents remain restricted to \(5Q_U\ge3h_U^2\), through the previously reviewed frontier helper.

For each atom of original type \(\sigma\), write its full score as \(e_i+\ell_\sigma\), where \(e_i\) is its whole-tail score. Expanding before merging types gives

\[
C=6\sum_\sigma\ell_\sigma
\left[\frac{h_\sigma^2-Q_\sigma}{2}
+\sum_{\rho\ne\sigma}A_{\sigma\rho}\right]
+3\sum_\sigma h_\sigma\ell_\sigma^2.
\]

This exact expression is independent of the partition. Consequently every \(C+\sum_U B_U^{\rm new}\) bounds the same full tail energy, and their maximum is a valid lower bound. The refinement dominates the frontier-installed predecessor on every partition, hence also after maximization. No block-average core offset is substituted, and \(C\) is added once.

These arguments were independently rederived by the review agent and a second analytic reader. Both also read the existing partition and external-energy derivations. The complete joint tournament proof was read in full when available; this lift uses its theorem on the induced tournament of each block.

## Exact implementation check

The reviewer constructs actual weighted tournaments and original type assignments without calling the producer's fixture generator or old actual-template fixture suite. It derives block scores directly from individual arcs, independently reconstructs all aggregate data and the core offset, and checks the full variance identity including the omitted within-type term.

For every retained partition it reconstructs the moment branch, external-square bound, mixed correction, and expanded branch. Each lies below the corresponding actual atom-level energy. The producer's partition values agree exactly with this separate construction. A distinct recursive partition generator chooses the complete block containing the first remaining label; its counts through eight types are \(1,1,2,5,15,52,203,877,4140\).

| Independent check | Count |
| --- | ---: |
| Actual tail fixture | 158 |
| Fixture with every partition checked | 157 |
| Fixture with selected eight-type partitions | 1 |
| Partition comparison | 2,427 |
| Exact block variance decomposition | 1,736 |
| Block with positive between-type variance | 1,204 |
| Block with positive within-type variance | 214 |
| External-energy branch check | 7,049 |
| Individual partition strengthened by variance | 238 |
| Tested partition maximum strengthened by variance | 0 |

The small fixtures exhaust all tournament orientations through four tail atoms on the stated deterministic weight and type assignments. Separate cases include zero-weight atoms, empty tails, a five-atom tail with repeated types, and one fixture with each of five, six, and seven distinct positive types. All 52, 203, and 877 partitions are checked in these last three cases.

The eight-type fixture checks all 127 two-block partitions, the one-block partition, and the singleton partition, for 129 partition values. It exercises the producer's block and type APIs on these explicitly aggregated data; it does not claim a complete numerical replay of the producer's eight-type partition API. The large fixtures have singleton original types, so their singleton partition already gives the actual energy. They test aggregation and partition handling, rather than seek a strict improvement of the final maximum.

The reviewer detected that the initial dictionary interfaces could create floating values when given integers. The producer corrected all three interfaces to coerce values to `Fraction`. The final review tests integer dictionaries at all three boundaries, exact Fraction return values, and homogeneous scaling of the full partition result by \((3/2)^3\). The final source and every dependency named in the producer record agree with their recorded hashes.

## Scope and resource

The public partition interface requires positive type masses; zero-mass types are omitted, with their zero moments and incident flows. The empty tail returns zero. For actual positive masses, the second moment is positive and at most the squared mass. The implementation permits zero second moments as formal limiting data, but that does not supply a finite realization. Pair-flow feasibility and simultaneous tournament realizability remain caller responsibilities. `type_bounds` accepts a variance lower bound, not an arbitrary additional penalty.

The independent exact run used **1.884854 CPU seconds** and **28,868,608 bytes** maximum resident memory, within its 15-second and 200 MB allocation. It completed on the first run; no capped attempt, optimization search, native solver, or new dependency was used. Timers cover the computation before final serialization; interpreter startup, source reading, and documentation writes are outside those timers.

The producer's final record has 477 fixtures, 865 partitions, and 1,174 block checks. Its note records both complete producer runs: 0.674198 CPU seconds before the input correction and 0.705204 after it, totaling 1.379402. The correction does not change its fixture counts. The additional variance term improves 348 individual producer partition bounds, but none of their maxima. The review likewise observes no improvement of its tested maxima. These finite observations neither prove redundancy nor establish a useful strict maximum improvement elsewhere.

The reviewed producer source hash is `e65c1a7d0b53a7d42df16dba4aa823f6b1baad5c80a63473ce864b91bb622f2d`. The review record pins the producer result, the joint theorem note and source, and the previously reviewed helpers. No earlier source or proof artifact was changed by the reviewer.

From the repository root, reproduce into a fresh record:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project python research/weighted-template-counterexample/work/tail-variance-review.py --cpu-limit 14 --output <fresh-review-json>
```
