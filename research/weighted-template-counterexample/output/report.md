# First exploration report

Date: 2026-09-11. The ordinary tetrahedron-density counterexample task remains unresolved. No saved object has a positive exact margin \(9K-5Q^3\). The best verified limiting density is exactly \(5/9\).

## Established result

The campaign obtained the following restricted bounds and method obstruction, with complete derivations and independently reviewed calculations.

* Every template with at most four positive-weight labels has density at most \(5/9\), for arbitrary nonnegative real weights and without a denominator restriction. The [four-label proof](../work/four-label-bound.md) reduces all 5689 legal labeled templates to 13 maximal types and bounds them by weight merging, exact polynomial certificates, or the tournament theorem. Its [reproducible certificate](../work/four-label-certificate.py) regenerates the classification and verifies the algebraic identities. The support-three proof is self-contained in the [structural note](../work/structure.md).
* Every template with complete pair orientation on its positive-weight labels has density at most \(5/9\), with no bound on support size. Here complete pair orientation means that, for each label pair, exactly one repeated-label edge is present. The [self-contained tournament proof](../work/structure.md) gives equality only for a balanced directed three-cycle on the positive support. This is a restricted-class exclusion, and no novelty relative to the literature is claimed.
* Exact enumeration and separate analytic arguments determine the uniform-weight maximum through six labels. Cloning extends this exclusion to every rational template whose integer weights have total \(Q\le6\). The [enumeration note](../work/enumeration.md) records the complete proof, algorithm, counts, witnesses and scope.
* At the cyclic construction split into 30 equal labels, all 4930 single-edge moves are nonimproving after any deletion-only repair. If a newly inserted edge is retained, the optimal repair strictly loses density. All 870 one-unit directed weight transfers are also nonimproving. The [neighborhood proof](../work/baseline-neighborhood.md) supplies exact optimal costs for every missing-edge type, not just the outcome of one repair policy.

| Uniform label count | Maximum limiting density | Exact numerator \(K\), with \(Q=m\) |
| --- | --- | --- |
| 1 | \(0\) | 0 |
| 2 | \(3/8\) | 3 |
| 3 | \(5/9\) | 15 |
| 4 | \(33/64\) | 33 |
| 5 | \(66/125\) | 66 |
| 6 | \(5/9\) | 120 |

The six-label enumeration represents all \(443{,}759{,}251{,}533\) admissible labeled templates through their pair states and distinct-edge subset tables; it does not loop over that many explicit templates. The optimum has an independent analytic proof. The large total count has code review and independent smaller-instance verification, rather than a second full six-label run.

## Exact acceptance

The [reception checker](../work/template.py) reads a complete edge list and nonnegative integer weights, rejects malformed data, directly checks every four-label multiset, and computes \(K\), \(Q\), and \(9K-5Q^3\) with unbounded integers. Its legality check is independent of the directed-constraint representation used by the searches. The [foundation](../work/foundation.md) proves that ordinary blow-ups have

\[
|E(H_t)|=\frac{Kt^3-3Lt^2}{6},\qquad L=\sum_{aab\in E}z_az_b,
\]

are tetrahedron-free at every scale, and have limiting density \(K/Q^3\). Strict positivity of the exact margin is required for a counterexample.

The [three-class certificate](turan-three-class.json) has \((Q,K)=(3,15)\); the [saved search incumbent](../work/search-candidate.json) has \((Q,K)=(3600,25920000000)\). Both have margin zero. Their purpose is reproducible calibration, not a claimed strict improvement.

Independent verification covers all 65,536 four-label edge sets, including arithmetic at unequal weights and actual ordinary-vertex quadruples. The [review](../work/review.md) distinguishes the mathematical proofs, independent tests, and calculations that were not repeated in full.

## Search outcome

The bounded weighted campaign completed 612 seeded restarts at \(m=4,5,6,8,12,30\), all with \(Q=3600\), including a second 30-label experiment requiring every integer weight to be at least 60. It made 2,655,436 edge proposals and 529,954 integer weight proposals; these counts include repeated states. All comparisons with the target used exact integers. No evaluated candidate improved the incumbent. The [search record](../work/search.md) contains the seeds, exact endpoints, method, limits and reproduction commands.

All six unrestricted 30-label endpoints attained \(5/9\) after reducing to only 3, 4 or 6 positive-weight labels. Keeping all 30 weights positive prevented that reduction but produced lower-density endpoints. The exact baseline-neighborhood theorem explains a separate limitation: improving-only one-edge repair cannot escape the equality center even with an optimal deletion policy. These findings favor changes to the search moves and edge optimizer over more of the same local sweeps.

The recorded weighted suite used approximately 68 CPU seconds; its pilot and deterministic replay brought that subtask to approximately two CPU minutes. The largest uniform enumeration used approximately 68 seconds on one worker. No paid service, GPU, large dependency installation, or external cluster was used. The archived 360-core-hour, six-sweep scenario was treated as reference input and was not executed or represented as completed.

## Source assessment

The [source audit](../work/source-audit.md) establishes that the notebook's deletion repair covers all repeated-label cases, while identifying its all-zero random-bit initialization, float-only scoring, weak printed threshold, raw-versus-repaired feedback, and execution-order issue. The reproducible audit tests all 65,669 raw templates through four labels. The notebook was not run wholesale.

The audit also checks six versioned primary papers. In particular, the September 2026 result on **uniform Turán density** and the result on squared codegrees address different objectives from ordinary edge density. Known Fon-der-Flaass and recursive-pattern results restrict certain tempting construction classes; they do not supply a counterexample here.

## Remaining direction

A counterexample in this template framework must have at least five positive-weight labels, at least one pair with neither repeated-label orientation, and primitive integer denominator at least seven. The exact reformulation in [structure.md](../work/structure.md) identifies the remaining problem: for a partial orientation, retain eligible distinct triples while deleting a minimum-weight set meeting every residual forbidden quartet.

The next useful campaign should optimize that weighted covering problem exactly at fixed rational weights, using a SAT/MaxSAT or integer-programming formulation with all repeated-label constraints. This would separate loss caused by the repair heuristic from a certified optimum for the selected orientation and weights. Coordinated edge changes and paths through lower-density states can then explore across the proved one-edge obstruction. Both directions should record positive support and retain the independent reception checker for every claimed improvement.

The finite searches and restricted bounds do not prove the Turán conjecture. A full counterexample still requires an explicit legal object with strictly positive exact margin and the verified ordinary blow-up connection.

There is no inherent loss of generality in permitting all finite template sizes: any ordinary family with limiting density strictly above \(5/9\) has a sufficiently large member whose unit-weight, distinct-edge-only template passes the exact test. The [foundation](../work/foundation.md) proves this converse. The unresolved restriction is the manageable size and structure of the searches, not the existence of a finite certificate in principle.
