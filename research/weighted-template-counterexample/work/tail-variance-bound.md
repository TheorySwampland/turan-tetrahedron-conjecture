# Tail partition bound with conditional variance

## Result

The [joint tournament inequality](marked-variance.md) yields an additional valid internal-energy term for every block of the [tail-type partition bound](adjacent-flow-obstacle.md). It uses the score means of the original incidence types inside that block. The original core offset remains outside aggregation. The resulting bound dominates the previous bound with the [optimal moment frontier](tournament-moment-frontier.md) installed.

On the existing 476 actual-template fixtures and the earlier ten-label obstruction, the additional variance term strengthens 348 of 865 individual partition bounds. It does not improve the maximum over all partitions on any of those 477 fixtures. This is a useful limitation of the measured effect: the formula is valid, but these checks do not establish that it strengthens the full partition maximum somewhere, nor that the new term is always redundant.

The [implementation](tail-variance-bound.py), [exact result](tail-variance-bound-result.json), and [independent review](tail-variance-review.md) retain the formulas and checks. No continuous optimization, aggregate-feasibility theorem, or universal adjacent-pair exclusion is asserted here.

## Internal score variance of a block

Retain the positive original tail types \(\sigma\), with masses \(h_\sigma>0\), second moments \(Q_\sigma\), and directed cross flows \(A_{\sigma\rho}\). For a nonempty block \(U\) of types, put

\[
h_U=\sum_{\sigma\in U}h_\sigma,
\qquad Q_U=\sum_{\sigma\in U}Q_\sigma,
\qquad
m_{\sigma\mid U}=\frac{h_\sigma^2-Q_\sigma}{2}
+\sum_{\rho\in U\setminus\{\sigma\}}A_{\sigma\rho}.
\]

For an actual tournament, \(m_{\sigma\mid U}\) is the weighted sum of scores of vertices of type \(\sigma\), counting only their outneighbors inside \(U\). Since \(A_{\sigma\rho}+A_{\rho\sigma}=h_\sigma h_\rho\),

\[
\sum_{\sigma\in U}m_{\sigma\mid U}
=\frac{h_U^2-Q_U}{2}.
\]

Let \(\mu_U=(h_U^2-Q_U)/(2h_U)\). Conditional Jensen gives the nonnegative lower bound

\[
\begin{aligned}
V_U&=\sum_{i\in U}w_i(d_{i\mid U}-\mu_U)^2\\
&\ge V_U^{\rm between}
:=\sum_{\sigma\in U}\frac{m_{\sigma\mid U}^2}{h_\sigma}
-\frac{(h_U^2-Q_U)^2}{4h_U}\\
&=\sum_{\sigma\in U}h_\sigma
\left(\frac{m_{\sigma\mid U}}{h_\sigma}-\mu_U\right)^2\ge0.
\end{aligned}
\]

The omitted difference is the sum of within-type score variances, all calculated inside the same block. No assumption of constant scores or equality attainment is needed.

Apply the joint tournament theorem to the induced tournament on \(U\). Its internal energy satisfies

\[
S_U\ge
\frac49h_U^3+
\frac{3(Q_U-h_U^2/3)^2}{4h_U}
+\frac{15}{8}V_U^{\rm between}.
\]

Thus a valid improved internal bound is

\[
I_U^{\rm new}=
\max\left\{
I_U^{\rm frontier},\;
\frac49h_U^3+
\frac{3(Q_U-h_U^2/3)^2}{4h_U}
+\frac{15}{8}V_U^{\rm between}
\right\}.
\]

Here \(I_U^{\rm frontier}\) is the existing rational bound combining the sharp cubic-moment supports, optimal \(5/4\) stability coefficient, and six rational supporting lines to the high-moment frontier. It is a valid lower bound, not a claim of an attained minimum at every second moment. For a block containing only one original type, \(V_U^{\rm between}=0\), so the extra term cannot strengthen this frontier bound.

## Assembling the partition

Let \(\ell_\sigma\) be the original type's outgoing mass toward the three core labels. First extract the exact core contribution to the tail energy:

\[
C=\sum_\sigma\left[
6\ell_\sigma\left(
\frac{h_\sigma^2-Q_\sigma}{2}
+\sum_{\rho\ne\sigma}A_{\sigma\rho}\right)
+3h_\sigma\ell_\sigma^2\right].
\]

For a partition \(\mathcal P\), aggregate masses, second moments, and external flows over its blocks. Apply the earlier zero-core-offset block bounds to these aggregate data. Keep the cubic-moment/full-score-Jensen branch, the external score-square bound \(\Psi_U\), and the mixed-score correction \(\Gamma_U\). Replace only the internal term in the expanded branch:

\[
B_U^{\rm new}=\max\left\{
M_U+\frac{3L_U^2}{h_U},\;
I_U^{\rm new}+3\Psi_U+\Gamma_U
\right\}.
\]

The full tail energy, including its scores toward the core, is at least

\[
\max_{\mathcal P}\left(C+\sum_{U\in\mathcal P}B_U^{\rm new}\right).
\]

Both branches bound the same block energy independently. The additional variance enters only the internal energy of the expanded branch, so it is not counted again in full-score Jensen or the external correction. Keeping \(C\) at the original type resolution is essential when different original types have different core offsets. Empty tails give zero, and zero-mass types are omitted before division.

The proof applies to any actual finite weighted tail tournament. Formal masses, moments, and flows can be evaluated by the same rational formula, but the formula alone does not prove that such a point has a simultaneous tournament realization.

## Exact check

The producer reconstructs atom-level internal scores for every encountered block and checks both conditional Jensen and its joint-energy consequence. For every partition it compares three levels: the earlier \(3/4\) moment bound, the installed optimal frontier, and the additional variance term. Every bound lies below the actual tail energy.

The run checked 1,174 block variances and 865 partition bounds on 477 actual cases. Its 476 inherited template fixtures also underwent 35,955 direct four-label multiset checks, 784 positive-type checks, and 353 pair-atom checks. The frontier itself improves 392 individual partition bounds over the earlier moment bound; the additional variance improves 348 relative to that frontier. No full partition maximum was improved by the additional variance on this fixture set.

For the earlier ten-label obstruction, the strongest density upper bound changes from

\[
\frac{201244825018301}{367534080000000}
\quad\text{to}\quad
\frac{66620089064041}{122511360000000}
\]

when the optimal frontier is installed. The variance term leaves that maximum unchanged. Both values are already below \(5/9\).

The final producer run used 0.705204 process CPU seconds and 23,281,664 bytes maximum resident memory. An earlier run used 0.674198 seconds and 23,445,504 bytes before the independent reviewer requested explicit `Fraction` coercion at the public dictionary interfaces. Both runs passed identical checks; together they used 1.379402 CPU seconds, within a 20-CPU-second and 250 MB allocation. The program records source hashes. It ran no search and installed no dependency. From this unit directory:

```sh
UV_CACHE_DIR=/private/tmp/turan-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project python work/tail-variance-bound.py
```
