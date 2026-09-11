# Five-label classification and exact grid

This continuation starts from the verified four-label theorem and targets the next possible support size. It classifies every maximal legal edge set on five labels, then searches every positive integer weight vector of total at most 30. The separate [five-label bound](five-label-bound.md) uses the classification for an arbitrary-real-weight proof; the grid calculation supplies additional exact finite-denominator maxima and does not substitute for that proof.

## Complete classification

There are 30 allowed edge positions: 20 repeated-label edges and 10 distinct-label edges. Use the lexicographic order of sorted nonconstant triples and encode an edge set as its bit mask. A pair of labels has three legal repeated-edge states: no arc, either directed arc. Thus there are \(3^{10}=59049\) possible partial orientations \(D\).

For each \(D\), compute the eligible distinct triples \(\mathcal B(D)\) by the outgoing-fan condition in [structure.md](structure.md). The [classifier](maximal_template.py) enumerates every inclusion-maximal tetrahedron-free subset \(H\subseteq\mathcal B(D)\) as follows. If an allowed mask is legal, its only maximal subset is itself. Otherwise choose one complete quartet and recursively delete each of its four edges in turn. Union the results and discard proper subsets of other results.

This recursion is exhaustive: every legal subset must omit a face of the chosen quartet. Every maximal legal subset of the original mask is therefore maximal in at least one child mask, since extending it within that child would also extend it in the original. Pruning a proper subset removes only a nonmaximal result. Induction on the number of allowed edges proves correctness.

A maximal \(H\) for fixed \(D\) need not yet give a maximal full template. For each missing pair \(a,b\), adding \(a\to b\) is illegal precisely when some existing arc \(a\to c\) has \(abc\in H\). Test this condition in both directions. If either direction can be added, reject the candidate. Existing oriented pairs already block their reverse. Because legality is downward closed, the absence of any legal single-edge addition is equivalent to inclusion maximality.

The enumeration visits 375,054 maximal-distinct candidates and retains exactly 27,589 maximal labeled templates. Their 120-permutation orbits give 254 isomorphism classes. The [complete class record](five-label-class.json) stores every representative, full edge list, and orbit size. Every legal template is a subtemplate of one of these maximal templates up to relabeling, so nonnegative-weight upper bounds on all representatives apply to every five-label template.

## Verification

The recursive distinct-edge table is independently compared with direct submask enumeration on its entire domain: 59,049 allowed-mask/submask pairs. Every final representative passes the separate four-label-multiset receiver, and every missing-edge addition fails it. Orbit generation verifies that all relabelings are in the generated maximal family and that orbit sizes sum to the labeled total.

The [independent review](five-label-review.md) additionally reverses the enumeration order. It starts with the 1,024 distinct-edge masks, retains the 768 legal ones, and enumerates maximal compatible repeated-edge sets using an independently constructed graph. This produces 220,073 intermediate arc candidates and exactly the same 27,589 maximal complete templates. It also verifies all 254 permutation orbits. This supplies an independent completeness check beyond testing the stored representatives.

## Positive-weight grid

The [grid program](five_label_grid.py) visits every ordered positive composition \((z_0,\ldots,z_4)\) of each total \(Q=5,\ldots,30\) and evaluates every maximal representative with integer arithmetic. There are

\[
254\sum_{Q=5}^{30}\binom{Q-1}{4}=254\binom{30}{5}=36196524
\]

representative/weight pairs. Using only one representative per orbit loses no case, because all permutations of every weight vector occur in the composition list. The edge objective is monotone, so nonmaximal templates cannot beat the maxima. Every retained maximum also passes direct reception.

The [full grid result](five-label-grid.json) records every denominator's exact maximum, attaining template, weight vector and margin. No strict improvement was found. At every tested denominator, the maximum equals that of balanced cyclic macro weights. Explicitly, for positive integer \(s\),

\[
\begin{aligned}
K_{3s}&=15s^3,\\
K_{3s+1}&=15s^3+15s^2+3s,\\
K_{3s+2}&=15s^3+30s^2+18s+3,
\end{aligned}
\]

within the tested range \(5\le Q\le30\). The corresponding exact margins are \(0\), \(-18s-5\), and \(-18s-13\). The balanced three macro classes can be split into five positive integer labels for every \(Q\ge5\), so the stated values are attained within this positive-support domain.

These formulas are experimentally exhaustive only for the stated grid and five positive labels. No formula for arbitrary \(Q\), or for all uniform templates on \(Q\) labels, is inferred. Templates with zero weights are handled separately by the four-label theorem for the purpose of excluding a strict \(5/9\) improvement; this grid does not claim their exact denominator-specific maxima.

## Reproduction

From the unit directory:

```sh
UV_CACHE_DIR=/private/tmp/turan-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project python work/maximal_template.py --m 5 --output /private/tmp/five-label-class-recheck.json
UV_CACHE_DIR=/private/tmp/turan-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project python work/five_label_grid.py --max-q 30 --output /private/tmp/five-label-grid-recheck.json
```

Both programs use the Python standard library. The recorded interpreter is CPython 3.14.6. Classification and its built-in checks took about 1.22 seconds; the complete positive-weight grid used 16.32 CPU seconds on one worker. Neither run was censored. Compare mathematical data while ignoring timing fields. The independent review includes its separate reproduction program.
