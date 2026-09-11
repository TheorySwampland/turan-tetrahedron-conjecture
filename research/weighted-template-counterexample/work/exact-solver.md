# Exact fixed-weight template optimization

The 2026-09-11 continuation replaces deletion-only edge repair by an exact SAT formulation over every allowed template edge. It certifies the uniform maxima at seven, eight and nine labels, and five selected nonuniform optima. No positive exact margin was found. The finite result excludes every rational template whose primitive integer weights have total denominator at most nine; it does not impose a size or denominator ceiling on the research problem.

A subsequent [finite-bound transfer](finite-bound-transfer.md) excludes denominator ten using the published ordinary ten-vertex extremal number. That external input resolves the denominator-ten question left by this route's recorded timeouts; it does not change their UNKNOWN status or supply a retained ten-label SAT proof.

## Encoding

[exact_solver.py](exact_solver.py) assigns one Boolean variable to every three-label multiset other than `aaa`. For each four-label multiset whose four three-label submultisets are allowed variables, it adds the clause saying at least one of those edges is absent. Repeated occurrences of the same submultiset are deduplicated. Four-multisets containing an `aaa` submultiset already have an absent edge and add no clause. Thus these hard clauses encode the complete legality definition directly, including repeated labels.

For fixed integer weights, each edge has its exact coefficient in \(K\). Divide all coefficients by their greatest common divisor \(g\). The condition \(K\geq k\) becomes

\[
\sum_e c_e(1-x_e)\leq \sum_e c_e-\lceil k/g\rceil,
\]

where \(c_e\) is the divided coefficient and \(x_e\) indicates the edge. A weighted unary totalizer encodes this upper bound. The leaf for an edge of cost \(c\) repeats its missing-edge literal \(c\) times, capped at one above the missing-cost bound. At an internal node, every pair of child thresholds implies the corresponding parent threshold. The parent threshold one above the allowed sum is forbidden.

If the actual missing cost exceeds the bound, forward threshold propagation produces a contradiction. Conversely, for any assignment within the bound, assigning every internal threshold its actual truth value satisfies all clauses. Therefore the one-direction implication encoding is both sound and complete for this upper bound; reverse totalizer clauses are unnecessary. There is no floating-point score or approximate acceptance threshold.

Optional symmetry clauses require the edge-variable vector to be lexicographically no greater than its image under every transposition of equal-weight labels. Every orbit of the complete weight-preserving permutation group has a lexicographically least vector, which satisfies all these conditions simultaneously. Consequently no orbit of feasible templates is lost. The prefix-equality variable is forced true whenever the preceding prefix and the current bits agree; after the first strict inequality it may be false.

Two explicitly scoped auxiliary modes support the finite proof below. `--distinct-only` forces every repeated-label edge absent. `--outdegrees <list>` forces the specified number of outgoing repeated-label edges at each label, using subset clauses for both the upper and lower row-cardinality bound. In the latter mode, symmetry only exchanges labels having both equal weight and equal prescribed outdegree. These auxiliary restrictions are never silently added to an unrestricted fixed-weight search.

## Seven-label optimum

For unit weights, write \(A\) for the number of repeated-label edges, \(T\) for the number of distinct-label edges, and

\[
W=K/3=A+2T.
\]

The [seven-label upper certificate](exact-solver/uniform7-upper-sym.json) encodes \(K\geq187\), whose effective threshold is \(K\geq189\) because \(K\) is divisible by three. CaDiCaL returns UNSAT, and the retained compressed proof independently passes DRAT-trim. The same result file contains a complete cyclic-template witness with class sizes \((3,2,2)\), \(K=186\), and exact margin \(-41\). Consequently

\[
\max_{m=7,\ z_i=1}K=186,
\qquad
\max F=\frac{186}{343}.
\]

A preliminary unrestricted run without symmetry separately proved the weaker strict-target exclusion \(K\geq192\). Its log and exact formula remain recorded. Its large proof was superseded by the smaller, stronger verified certificate. A no-symmetry attempt at \(K\geq189\) stopped at the 120-second wall limit with UNKNOWN. The subsequent symmetry result, rather than that interrupted run, proves the optimum.

## Distinct-edge auxiliary bound

The [distinct-only seven-label certificate](exact-solver/distinct7-upper.json) forbids \(T\geq24\), equivalently \(K\geq144\) when every repeated-label edge is absent. Its saved witness has \(T=23\), so the ordinary seven-vertex extremal number is exactly 23 in this independently certified calculation.

Every ordinary tetrahedron-free hypergraph on eight labels therefore has

\[
5T\leq8\cdot23,
\qquad T\leq36,
\]

because each edge belongs to five of the eight induced seven-label subgraphs. Applying the same averaging once more yields \(T\leq54\) on nine labels. These bounds apply to the distinct-label part of every legal full template.

## Eight-label optimum

Sum the seven-label bound \(W\leq62\) over the eight induced seven-label restrictions of a full eight-label template. Each repeated-label edge occurs six times and each distinct-label edge five times, giving

\[
6A+10T=5W+A\leq8\cdot62=496.
\]

Since \(T\leq36\), we also have \(A=W-2T\geq W-72\). Hence \(6W\leq568\), or \(W\leq94\). This already excludes the strict counterexample threshold \(W\geq95\), despite the direct full eight-label SAT attempt having timed out with UNKNOWN.

It remains to exclude \(W=94\) to obtain the exact optimum. In that case \(22\leq A\leq26\), with \(A\) even, so \((A,T)\) is one of \((22,36),(24,35),(26,34)\).

Let \(d_i^+\) be the outdegree in the partial pair orientation. Every outgoing two-arc star excludes its distinct-label triple. A triple contains at most one such star, because the orientation has no opposite pair. Therefore the number of ineligible triples is exactly

\[
S=\sum_{i=1}^8\binom{d_i^+}{2},
\qquad T\leq56-S.
\]

For a fixed sum of integer degrees, \(S\) is minimized by degrees differing by at most one: transferring one degree unit from \(a\) to \(b\), with \(a\geq b+2\), changes the sum of binomial coefficients by \(-(a-b-1)<0\). For \(A=24\), the minimum is 24, contradicting \(S\leq21\); for \(A=26\), the minimum is 30, contradicting \(S\leq22\).

For \(A=22,T=36\), the minimum and the permitted maximum are both 20. The degrees must therefore be precisely six threes and two twos. Relabeling puts them in the order \((3,3,3,3,3,3,2,2)\), and symmetry is restricted to the two equal-degree groups. The [degree-branch certificate](exact-solver/uniform8-degree-branch.json) includes all full-template legality and objective clauses, the exact prescribed degrees, and \(K\geq282\). It is UNSAT; both the initial and retained trimmed proofs pass DRAT-trim. Thus the sole remaining possibility \(W=94\) is excluded.

The cyclic template with class sizes \((3,3,2)\), saved in that result as the unrestricted baseline, has \(K=279\). Its baseline is an unrestricted lower-bound witness and need not satisfy the auxiliary degree restriction. Therefore

\[
\max_{m=8,\ z_i=1}K=279,
\qquad \max F=\frac{279}{512}.
\]

## Nine-label optimum and denominator consequence

For nine labels, sum the eight-label bound \(W\leq93\) over the nine induced eight-label restrictions. This gives

\[
7A+12T=6W+A\leq9\cdot93=837.
\]

The distinct-edge bound \(T\leq54\) gives \(A\geq W-108\), hence \(7W\leq945\) and \(W\leq135\). A [cyclic template with class sizes \((3,3,3)\)](exact-solver/uniform9-witness.json) attains \(K=405\). Thus the uniform nine-label maximum is exactly \(405/729=5/9\).

The [cloning argument](enumeration.md) replaces integer weight \(z_i\) by \(z_i\) unit-weight clones, preserving full multiset legality and \(K\). Together with the earlier bounds through six labels, the new seven-, eight-, and nine-label results exclude every rational template with primitive integer denominator \(Q\leq9\). These are complete exclusions for those denominators, not for arbitrary support size or unrestricted denominator.

## Fixed nonuniform optimum

The following full-template runs optimize all edges simultaneously. Every upper bound is certified by a checked DRAT proof, and every lower bound is a complete saved template passed by the reception checker. The prefix in the table identifies its `.json`, `.cnf`, `.drat.gz`, and log files in [the certificate directory](exact-solver/).

| Weight vector | \(Q\) | Exact maximum \(K\) | Exact margin \(9K-5Q^3\) | Certificate prefix |
| --- | --- | --- | --- | --- |
| \((1,1,2,2,3)\) | 9 | 405 | 0 | `weight11223-upper` |
| \((1,1,1,1,2,3)\) | 9 | 405 | 0 | `weight111123-upper` |
| \((1,1,1,1,1,1,3)\) | 9 | 405 | 0 | `weight1111113-upper` |
| \((1,1,1,2,2,3)\) | 10 | 549 | -59 | `weight111223-upper` |
| \((1,1,2,3,4)\) | 11 | 732 | -67 | `weight11234-upper` |

Each exclusion uses the first attainable score above its saved baseline. These selected vectors do not enumerate all nonuniform weights at their denominator, and their endpoints are all cyclic-template blow-ups. A better construction was not found in this campaign.

## Verification and reproduction

The solver driver uses only Python's standard library, with native CaDiCaL 3.0.1 and DRAT-trim source commit `2e3b2dc0ecf938addbd779d42877b6ed69d9a985`. The recorded environment is Python 3.14.6, uv 0.11.24, and macOS 26.5.2 on arm64. No Python dependency was installed. The native command and checker command, CNF hash, proof hash, exact witness, and resource use are saved for every instance. The relevant primary tool sources are [CaDiCaL](https://github.com/arminbiere/cadical) and [DRAT-trim](https://github.com/marijnheule/drat-trim), accessed 2026-09-11. PySAT's [cardinality](https://pysathq.github.io/docs/html/api/card.html) and [RC2](https://pysathq.github.io/docs/html/api/examples/rc2.html) documentation was consulted while selecting the route; no PySAT component is used in the retained implementation.

From the repository root, a representative fresh certificate can be generated with:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv \
PYTHONPYCACHEPREFIX=/private/tmp/weighted-template-pycache \
uv run --no-project python research/weighted-template-counterexample/work/exact_solver.py \
    --weights 1,1,1,1,1,1,1 --minimum-k 187 --symmetry \
    --prefix research/weighted-template-counterexample/work/exact-solver/reproduction7 \
    --seconds 120
```

To regenerate a saved CNF byte for byte, compare its SHA-256, directly check its baseline, decompress the retained proof, compare its SHA-256, and run DRAT-trim on that exact retained proof:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv \
PYTHONPYCACHEPREFIX=/private/tmp/weighted-template-pycache \
uv run --no-project python research/weighted-template-counterexample/work/exact_solver.py \
    --recheck-result research/weighted-template-counterexample/work/exact-solver/uniform8-degree-branch.json \
    --seconds 120
```

Independent review uses separate direct scoring, legality enumeration, and fixed-assignment tests. It covers every raw edge set through four labels, thousands of totalizer assignments, weighted threshold instances, the symmetry reduction, and fresh replay of the retained proofs. The exact details and additional constrained-degree tests belong to the [independent SAT review](exact-solver-review.md).

Every individual native solve had a 120-second wall limit or smaller. UNKNOWN is retained as a censored result with no inferred upper bound. The driver terminates child processes on an outer timeout and caps future raw proof output at 500 MB; incomplete proof bytes are counted but not retained as a certificate. Completed proofs are trimmed and compressed, and the retained compressed files are replayed separately. The [campaign manifest](exact-solver-result.json) distinguishes completed optima, auxiliary exclusions, censored attempts, superseded artifacts, and resource totals.

## Remaining obstacle

The complete search space at fixed weights is now represented exactly, and selected small instances close quickly after sound symmetry reduction. The direct eight-label threshold run nevertheless exhausted its limit; mathematical decomposition was needed to make its remaining case small enough to certify. Larger supports and denominators remain unrestricted in principle and unresolved in practice. A counterexample still requires a complete legal template with positive exact margin; a stronger finite exclusion does not establish the conjecture.

A further [distinct-only ten-label attempt](exact-solver/distinct10-upper.json) asked whether \(T\geq76\) and stopped with UNKNOWN after 120 wall seconds and 115.86 solver CPU seconds. No ten-label upper bound follows from this run. The saved ordinary cyclic witness has \(T=75\). A certified bound \(T\leq75\), if obtained later, would imply the full-template bound \(W\leq185\): for \(A\leq35\), use \(W=A+2T\leq185\); for \(A\geq36\), convexity gives \(S\geq48\) at \(A=36\), and \(A+2(120-S_{\min}(A))\) decreases thereafter because each additional degree unit raises \(S_{\min}\) by at least three. This prospective route is recorded as an unresolved implication, not as a proved denominator-ten exclusion.

A [weaker ten-label attempt](exact-solver/distinct10-weak-upper.json) asked whether \(T\geq77\) and also stopped with UNKNOWN, after 90 wall seconds and 88.54 solver CPU seconds. Its checker had a separate 60-second allowance, but no proof check was applicable. If a later certificate establishes \(T\leq76\), then a full uniform ten-label counterexample would require exactly \(W=186,A=34,T=76\): \(A\leq33\) gives \(W\leq185\), whereas \(A\geq35\) is excluded by the convex star bound, already \(W\leq185\) at \(A=35\) and decreasing thereafter. The remaining degree sum 34 and star count at most 44 admit exactly six sorted degree multisets, recorded in the manifest by exhaustive enumeration of ten integers in \([0,9]\). These are conditional branches; the prerequisite remains unproved in this campaign, and no such branch was run.
