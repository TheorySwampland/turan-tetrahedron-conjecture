# Joint tail-type moment bound

## Result and scope

For the template class with exactly two adjacent missing pairs, the second moment of the tail weights is constrained by their joint incidences with the three exceptional labels. Independent marginal constraints do not capture this restriction.

The bound below computes the exact largest tail second moment compatible with specified incidence masses and repair mass. It also characterizes which positive second moments are realizable by some finite real-weight incidence data. It does not determine the tail's cubic moment, its score energy, or the template's optimal density. In particular, it supplies no finite support bound for a counterexample.

The calculation rejects the exact false positive in [adjacent-score-bound.md](adjacent-score-bound.md), while the strongest actual [search incumbent](adjacent-search.md) passes it. Thus it closes a demonstrated gap in that relaxation rather than excluding the entire adjacent-pair class.

## Incidence polytope

Let the missing pairs be \(ab,ac\), and label the leaves so that \(b\to c\). The remaining labels form the tail, of total mass \(t\). Define tail subsets

\[
A=\{d:a\to d\},\qquad
B=\{d:b\to d\},\qquad
C=\{d:c\to d\},
\]

and their weighted masses \(p_a,p_b,p_c\). The exact repair formula uses

\[
T=\operatorname{mass}(A\cap C\setminus B).
\]

Partition the tail into its eight incidence types \(\sigma\in\{0,1\}^3\), with \(h_\sigma\) the total weight of that type. The first, second, and third bits indicate membership in \(A,B,C\), respectively. Then

\[
h_\sigma\ge0,\qquad
\sum_\sigma h_\sigma=t,\qquad
\sum_\sigma\sigma_i h_\sigma=p_i,\qquad
h_{101}=T.
\]

Call this compact polytope \(\mathcal P(t,p_a,p_b,p_c,T)\). If it is empty, the proposed marginal and repair data are impossible. If it is nonempty, define

\[
U(t,p_a,p_b,p_c,T)
=\max_{h\in\mathcal P}\sum_\sigma h_\sigma^2.
\]

Every actual weighted tail satisfies

\[
Q:=\sum_{d\text{ in tail}}w_d^2
\le\sum_\sigma h_\sigma^2\le U.
\]

The first inequality follows within each type by expanding the square of the sum of its nonnegative label weights. The bound retains the joint intersection determining \(T\); separate bounds on the three marginals need not imply it.

## Exact finite calculation

Eliminate the fixed coordinate \(h_{101}=T\). The seven remaining coordinates obey four linear equations, with right side

\[
(t-T,\ p_a-T,\ p_b,\ p_c-T)^{\mathsf T}.
\]

Their columns are \((1,\sigma_a,\sigma_b,\sigma_c)^{\mathsf T}\) for the seven other types. This matrix has rank four. A vertex has at most four positive free coordinates: otherwise their columns have a nonzero linear dependence, allowing a sufficiently small perturbation in both directions while preserving nonnegativity and all four equations. Every independent positive support can be extended to a four-column basis. This also covers degenerate vertices with fewer than four positive free coordinates.

The algorithm therefore examines all \(\binom74=35\) column selections, skips the six singular selections, and solves the other 29 systems exactly. It retains nonnegative solutions, reinstates the fixed coordinate, and deduplicates equal vertices. There may be five positive type masses in total when \(T>0\), since the fixed coordinate is additional.

The squared norm is convex. Expressing any polytope point as a convex combination of vertices shows that its squared norm is at most the largest vertex value. Thus the maximum of the finitely enumerated squared norms is exactly \(U\), including the fixed term \(T^2\). The empty list certifies infeasibility. Rational input produces rational vertices and a rational exact upper bound.

The implementation is [adjacent-type-bound.py](adjacent-type-bound.py). It checks every retained basis inverse and every reconstructed vertex against the original mass equations. The [result](adjacent-type-bound-result.json) preserves all vertices for the stated examples and the actual incumbent.

## Sharpness for real incidence data

If \(t>0\) and the polytope is nonempty, the second moments of finite nonnegative real-weight incidence data are exactly

\[
0<Q\le U.
\]

Necessity follows above; \(Q=0\) is impossible for a finite positive total mass. To prove sufficiency, choose a maximizing type vector \(h\), so \(U>0\), and set \(r=Q/U\in(0,1]\). There is a finite probability vector \(\rho\) with \(\sum_j\rho_j^2=r\): choose an integer \(N\ge1/r\) and use continuity along the segment from the uniform probability vector on \(N\) points to a vector concentrated at one point. Its squared norm varies continuously from \(1/N\) to one.

Split every type atom of weight \(h_\sigma\) into labels of weights \(h_\sigma\rho_j\), all retaining that type. The marginal masses and \(T\) are unchanged, while the second moment becomes

\[
\sum_{\sigma,j}h_\sigma^2\rho_j^2=Ur=Q.
\]

This construction uses finite real weights and at most \(5N\) positive tail labels. It is not a rational-realization theorem and does not preserve separately prescribed tail scores or cubic moments. When \(t=0\), feasible data have \(p_a=p_b=p_c=T=Q=0\).

## Exact obstruction

The score relaxation proposed in the adjacent-score note has

\[
t=\frac{12}{25},\quad
p_a=p_c=\frac8{25},\quad p_b=\frac4{25},\quad
T=0,\quad Q=\frac{80}{625}.
\]

The intersection bound gives \(\operatorname{mass}(A\cap C)\ge4/25\). Since \(T=0\), this intersection is contained in \(B\), whose mass is exactly \(4/25\). Thus \(A\cap C=B\), up to zero mass, and \(A\cup C\) has the full tail mass. The only nonzero type masses are forced to be

\[
h_{111}=h_{100}=h_{001}=\frac4{25}.
\]

Consequently \(U=48/625<80/625\), so the proposed score-relaxation point has no realizing tail. This contradiction uses neither equality in a cubic-moment estimate nor an assumption about the number of tail labels. With the same marginals and \(T=8/25\), the two types \(h_{101}=8/25,h_{010}=4/25\) do attain \(Q=80/625\); imposing the correct repair mass is essential.

For the actual strongest search incumbent, the normalized core order is \((0,2,1)\). In its integer weight scale, the tail has mass 2396, marginals \((1201,1195,1195)\), and \(T=0\). Its second moment is 2,865,652, below the exact bound 2,870,426. Passing this necessary check supplies no density certificate; the incumbent's directly verified density is already below \(5/9\).

## Verification

Independent analytic review passed complete vertex coverage, the fixed-coordinate bookkeeping, the convex maximum argument, the finite real splitting construction, the zero-mass boundary, and the exact obstruction. The [independent implementation review](adjacent-type-review.md) also passed: a separate determinant and Cramer-rule calculation agreed on every vertex and upper bound in 398 exact cases, including 180 infeasible cases. The persistent checker additionally verifies four boundary fixtures and 128 seeded finite incidence examples. These examples exercise the calculation; the universal bound follows from the polytope proof.

The recorded exact calculation used approximately 0.11 CPU seconds, with no external package or native solver. From the repository root:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project python research/weighted-template-counterexample/work/adjacent-type-bound.py --candidate-record research/weighted-template-counterexample/work/adjacent-search-result.json --output research/weighted-template-counterexample/work/adjacent-type-bound-result.json
```
