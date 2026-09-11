# Bounded weighted-template search

The recorded experiment found no counterexample. Every space retained the supplied cyclic three-class incumbent with limiting density exactly \(5/9\), and no evaluated candidate improved it. These are heuristic outcomes, not an exclusion of any template size or rational denominator.

## Method

[search.py](search.py) is a new Python standard-library implementation, separate from the source notebook. A state consists of a bitmask of allowed nonconstant three-label multisets and nonnegative integer weights summing to \(Q=3600\). Every objective comparison uses the exact integer numerator \(K\) from the statement.

The edge constraints comprise the following complete reduction of the four-label condition:

* For each \(\{a,b\}\), forbid simultaneous \(aab\) and \(abb\).
* For each repeated label \(a\) and unordered pair \(\{b,c\}\) disjoint from it, forbid simultaneous \(aab,aac,abc\).
* For each four-element label set, forbid all its four distinct-label triples.

The remaining multiplicity patterns contain an absent \(aaa\). The number of constraints is \(\binom m2+m\binom{m-1}2+\binom m4\), which is 40,020 at \(m=30\).

Each restart chooses one of three initializations in a repeating cycle: a perturbed cyclic three-class template; an empty template with nearly uniform weights; or an empty template with seeded random positive weights. Legal greedy additions complete the initial edge set. An annealing phase proposes adding a missing edge and repairs each new violation by deleting other edges, using a randomized cost-per-covered-constraint rule. This is a heuristic hitting-set repair, not a minimum-repair oracle. After 8000 random edge selections, greedy additions, pair-coordinate weight ascent, and two edge-improvement scans refine the endpoint.

For a weight transfer \(z_i\gets z_i+x, z_j\gets z_j-x\), the objective is a cubic polynomial in \(x\). Its coefficients and all candidate objective values are integers. Floating-point stationary roots only suggest nearby integer transfers; endpoints and the current point are also checked. Floating point also controls proposal priorities and annealing acceptance. It never establishes the threshold comparison or legal status. This local weight procedure does not certify a global Lagrangian maximum.

The canonical incumbent assigns labels cyclically to three groups, gives each group total weight \(1200\), and includes \(ABC\) and the cyclic doubled-class types \(AAB,BBC,CCA\). It is checked before each search. Retaining this known incumbent explains why the reported best is always at least \(5/9\); an endpoint need not attain it.

## Result

The final data in [search-result.json](search-result.json) comprise 612 restarts, 2,655,436 proposed edge additions with repair, 529,954 integer weight proposals, and 312,612 recorded initialized or accepted edge states. These counts include repeats; they are not counts of distinct templates. All 612 terminal states passed the reduced legality checker. The complete recorded run used 67.93 CPU seconds on one worker. A pilot and a deterministic replay brought this subtask's actual aggregate computation to approximately two CPU minutes, within its five-minute initial budget; no individual run exceeded 180 seconds.

| Label count | Minimum integer weight | Seed | Restart count | Edge proposal count | Weight proposal count | Endpoints exactly at \(5/9\) |
| --- | --- | --- | --- | --- | --- | --- |
| 4 | 0 | 20260915 | 120 | 484685 | 20306 | 116 |
| 5 | 0 | 20260916 | 120 | 490227 | 33147 | 120 |
| 6 | 0 | 20260917 | 120 | 487206 | 39494 | 117 |
| 8 | 0 | 20260919 | 120 | 506499 | 104896 | 106 |
| 12 | 0 | 20260923 | 120 | 549848 | 238624 | 95 |
| 30 | 0 | 20260941 | 6 | 65237 | 33342 | 6 |
| 30 | 60 | 20270941 | 6 | 71734 | 60145 | 0 |

For every row, the retained best has

\[
Q=3600,\qquad K=25920000000,\qquad \frac{K}{Q^3}=\frac59,\qquad 9K-5Q^3=0.
\]

The single best artifact [search-candidate.json](search-candidate.json) is a four-label refinement of the supplied cyclic construction, with weights \((600,1200,1200,600)\). It is a baseline certificate, not a counterexample. The independent direct-multiset checker [template.py](template.py) accepts all 35 four-label multisets and independently reproduces its exact score.

## Obstacle

Every unrestricted 30-label endpoint reached \(5/9\) only after its positive-weight support fell to 3, 4, or 6 labels. Thus this particular rational-weight optimizer tends to discard most labels, limiting what the nominal value \(m=30\) means about explored large-support geometry.

The additional six runs impose \(z_i\ge60\), hence \(w_i\ge1/60\), to keep all 30 labels active. Their terminal densities range from \(4046090831/7776000000\) to \(919128089/1728000000\), all below the incumbent. Their positive support is 30, but their search performance is weaker; six failures are not evidence of an upper bound under this constraint. More iterations alone would not resolve whether the repair rule can traverse the relevant regions of the legal-template space. A useful next experiment would replace single-edge repair with coordinated moves or a certified edge optimization step at fixed rational weights, while tracking active support separately from nominal label count.

The sampled denominator, the finite restart count, local repair, the annealing schedule, and coordinate weight search all limit these conclusions. No finite blow-up edge density is used as the asymptotic objective.

## Reproduction

Run from the repository root; the recorded interpreter is CPython 3.14.6. The program has no external dependencies. The default command recreates all seven rows and overwrites the two search data artifacts. CPU timings can vary. All non-timing result fields of the six unrestricted rows were reproduced exactly in a second complete run.

```sh
UV_CACHE_DIR=/private/tmp/turan-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run research/weighted-template-counterexample/work/search.py
```

The following comparison uses seed 739 and the independent direct-multiset checker. It passed 360 arbitrary-state legality comparisons, 1961 repaired-state legality and score comparisons, and 18 weight-ascent score comparisons.

```sh
UV_CACHE_DIR=/private/tmp/turan-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run research/weighted-template-counterexample/work/search.py --self-check
UV_CACHE_DIR=/private/tmp/turan-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run research/weighted-template-counterexample/work/template.py research/weighted-template-counterexample/work/search-candidate.json
```

These checks establish implementation agreement on their stated inputs, not exhaustive correctness of the heuristic over all templates. The independently checked best artifact has exact margin zero and therefore fails the strict counterexample condition.
