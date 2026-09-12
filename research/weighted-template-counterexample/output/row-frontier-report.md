# Low-diagonal frontier

## Result

The ordinary tetrahedron-free counterexample objective remains unresolved, with best actual verified limiting density exactly \(5/9\). Three independently reviewed hand arguments close additional weighted-link strata. A strengthened count model then certified 384 new non-improving anchors within its prescribed pilot; the remaining formula is undecided.

## Structural conclusion

For an actual legal old-pair link on the fixed twelve-label RBRB seed, write \(a_r=A_{rr}\) for its diagonal row counts and \(C=5J-A\) for its deficit matrix. A negative value of \(z^{\mathsf T}Cz\) at positive homogeneous row masses is the exact first-order improvement target when outgoing repeated edges \(xxi\) are omitted.

The [first low-diagonal proof](../work/row-low-diagonal.md), with [independent review](../work/row-low-diagonal-review.md), proves that every three-row diagonal multiset `(3,4,4)` is copositive. An exact aggregate classification identifies the only potentially negative cross-count patterns; explicit old triples and repeated-label constraints exclude their legal realization in every row order. Combined with the previous pair and diagonal-four theorems, this gives

\[
\boxed{\sum_{r=0}^3a_r\le15}
\]

for any improving four-row link. A minimal negative three-row support has selected diagonal sum at most ten. These are conditions for improvement, not universal legality bounds or unconditional cuts on every triple.

The separate [four-row first-loss proof](../work/row-first-loss-four.md), with [review](../work/row-first-loss-four-review.md), excludes `(3,4,4,4)` under the retained unit-score cutoff \(W\le79\). Its triangle-free negative graph has seven possible shapes. Explicit square decompositions handle each, including a path with the low row internal. Only the low-centered three-leaf star needs the score cutoff. For every actual link in this stratum, the retained proof-checked unit maximum 80 and odd score imply that cutoff; this finite premise is explicit.

Consequently a minimal negative four-row support has selected diagonal sum at most fourteen. The global bound fifteen remains: at equality, the only possible improving diagonal multisets are `(5,4,4,2)` and `(5,4,3,3)`. Neither is asserted realizable or improving. This later theorem was committed separately and was not added to the frozen program.

## Fifth row

An independent [fifth-row investigation](../work/row-fifth-row.md), with [review](../work/row-fifth-row-review.md), proves repeated-label legality and exact density \(5/9\) for every finite homogeneous ordered red/blue row seed. It also extends the saturated-star implication to monochromatic triples.

For the fifteen-label RBRBR seed, every legal link whose five diagonal counts are all four or five is non-improving. The negative graph argument has one new case: a five-vertex path. Its explicit lower deficit matrix is copositive even though it cannot be decomposed as a positive-semidefinite matrix plus an entrywise nonnegative matrix. Thus that earlier decomposition method was narrower than the actual exclusion. This formal lower matrix is not asserted to be a realizable link.

Every improving link on that RBRBR seed must therefore have global diagonal sum at most 21, and a minimal negative support of size \(k\) has selected sum at most \(4k-1\), for \(3\le k\le5\). The proof supplies a five-row equality calibration and exact strict unit-link threshold 126, but no five-row unit maximum, search, or candidate. Merely adding a fifth diagonal-four row cannot supply the sought mechanism.

## Representation and verification

The [frontier implementation](../work/row-frontier.md) adds 35 threshold clauses for the global diagonal bound fifteen and eleven remaining universal star clauses. All 4,075 previous clauses, 1,188 variables, and 74 threshold meanings remain unchanged. Its new base has 4,121 clauses. Greedy completion uses the same strengthened diagonal guard and checks the complete current target consistently.

The history loader reuses 256 independently verified cone premises by pinned evidence, exact threshold mapping, and prior replay equality. It repeats no old support arithmetic or old formula generation. The initial formula has 4,377 clauses. Fixed old edges, arbitrary positive homogeneous row masses, one old-pair link, omitted outgoing \(xxi\), and the established score cutoff \(W\le79\) retain the complete constructive scope.

The [source review](../work/row-frontier-source-review.md) passed before source commit `7b3f8f8`. One prescribed preflight passed 177 diagonal and 77 star controls, checking 11,684 clause truth values. It also verified three cached final noops, the expected rejection of a legal historical diagonal-16 anchor, and one new raw completion. The new completion raised score 47 to 63 and received an independent exact certificate. No strict candidate occurred.

One pilot then returned 384 new SAT profiles and independently certified every completed anchor as non-improving. The controller rechecked all new certificates, original legality, initial and final current clauses, and monotone provenance. Completion added 1,459 pairs and increased 368 scores. Raw scores ranged from 40 to 73 and final scores from 58 to 77, with total gain 2,699.

The worker stopped normally at the fixed profile cap after adding its 384th cut. The final replay has 4,761 clauses and 640 retained cones. There was no solve after that final cut and hence no terminal SAT or UNSAT answer. No positive support, counterexample candidate, final proof, or proof-checker call was produced. The 640 final matrices and clauses are distinct; this does not establish irredundancy or estimate the remaining frontier. The [execution review](../work/row-frontier-execution-review.md), [ledger](../work/row-frontier-ledger.json), and [report review](../work/row-frontier-report-review.md) retain the checks.

| Complete mathematical command | CPU second |
| --- | ---: |
| Delta preflight | 0.24 |
| Seeded 384-profile pilot and controller audit | 11.40 |
| Total | **11.64** |

The total fits the forty-second allocation. The conservative peak-RSS upper bound for the mathematical controller, worker, and one concurrent RSS monitor was 125,435,904 bytes within 200,000,000 bytes. Independent review corrected the preliminary 86,425,600-byte subtotal, which covered the controller and only one child. The overlapping body measurements were 11.551147 CPU seconds and a one-child memory figure of 86,327,296 bytes; they are not additional cost. The memory bounds sum recorded process peaks rather than measuring simultaneous aggregate usage or every outer launcher process. There was one MiniSat instance, exactly 384 solves, one external worker, and no environment setup or retry. Hand proofs and independent reviews executed no mathematical programs.

There were 385 new producer support-record calls and 769 independent certificate checks: one preflight check plus worker and controller checks for each pilot anchor. Each certificate covers all five supports. The 256 cached cones add zero new support arithmetic. Three outer history-loader calls each included one inherited loader call, for six provenance invocations altogether.

The changed structural bound, cached starting clauses, and larger fixed profile cap distinguish this campaign from its predecessor. Its cost and cone count do not isolate a propagation benefit or show how long a complete decision would take.

## Remaining question

The analytic results locate the next concrete obstruction: three-row diagonal patterns `(2,4,4)` and `(3,3,4)` at selected sum ten. A useful next hand analysis would classify their negative aggregate forms and test the required cross blocks against actual repeated-label legality. The full four-row support also remains open below diagonal sum fifteen. The five-row result argues against pursuing its already closed diagonal-four mechanism and leaves lower diagonals unresolved.

These are unproved directions, not permission to replay the unchanged sampler or infer feasibility from the unspent CPU allocation. The retained 640 cones can support a later justified representation change. An actual counterexample still requires complete legal finite data, an exact strict margin, and the ordinary blow-up argument specified in the entry.
