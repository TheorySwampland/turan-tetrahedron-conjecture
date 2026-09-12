# Legal completion and row-count geometry

## Result

No counterexample has been found; the best actual verified limiting density remains exactly \(5/9\). This continuation proved stronger row-count constraints and implemented legal upward completion before the exact weighted-link test. One bounded pilot completed 128 profiles, all independently certified non-improving. Its final strengthened formula remains undecided.

Completion had a measurable effect within the pilot: 126 of 128 anchors increased in unit score, with 593 accepted pair additions in total. The larger safe anchor certifies every matrix below the original anchor as well as itself. This establishes an enlargement of the rejection region for those profiles, without establishing a faster complete search.

## Structural result

The [short covering proof](../work/row-triple-cover.md), with [independent review](../work/row-triple-cover-review.md), improves the previously exceptional three-row cross-count bound:

\[
b_{02}+b_{03}+b_{23}\le18.
\]

Nine explicit old edges partition all 27 relevant cross pairs. Every legal link selects at most two pairs from each edge, giving the bound directly. All four row triples now have cross sum at most 18.

The separate [geometry proof](../work/row-count-geometry.md), with [independent review](../work/row-count-geometry-review.md), also establishes stronger row-pair tradeoffs:

\[
b_{rs}=7\Rightarrow a_r+a_s\le4,
\quad b_{rs}=8\Rightarrow a_r+a_s\le1,
\quad b_{rs}=9\Rightarrow a_r=a_s=0.
\]

For the particular ordered RBR rows \(0,1,2\), it proves

\[
a_0=a_1=a_2=4,
\quad b_{01}=b_{02}=6
\quad\Rightarrow\quad b_{12}\le4.
\]

These arguments use mandatory zero cells and compatible internal pair types. Three formal integer matrices show why the previous count relaxations did not force the weighted bound. The new arguments exclude all three; none was a legal-link construction. A general three-row unit-score bound of 45 and a complete copositivity theorem remain unproved. Only the nine-edge triangle bound was added to this pilot; the other new constraints are proved but unencoded.

## Construction pilot

The [new implementation](../work/row-completion.md) retains the same complete constructive scope: fixed twelve-label RBRB old edges, arbitrary positive row masses equal within each row, one arbitrary old-pair link, and omitted outgoing repeated edges \(xxi\). The previously closed unit-score-80 boundary leaves score at most 79. The new valid triangle cut adds 45 clauses to the frozen model, giving 1,188 variables and 4,008 clauses.

For each returned SAT link, a fixed greedy pass adds pairs while preserving original legality and every count upper bound. Initial and final canonical checks validate the full current formula. Every accepted addition increases the row matrix entrywise, preserving all strict weighted directions and earlier cone clauses. A final exact certificate still checks the actual completed link independently; maximality is not a premise for removing its downward cone. The [source review](../work/row-completion-source-review.md) checks that contract and the positive template-conversion path.

All prescribed delta controls passed, including five actual completions and 218 tests of omitted final one-pair additions. Their unit scores increased from \((0,18,18,55,53)\) to \((77,54,66,73,61)\). No native solver call was used in the preflight, and no positive support appeared.

The pilot then returned 128 SAT profiles and certified all completed anchors as non-improving. Their raw scores ranged from 45 to 71 and completed scores from 59 to 77; the total increase was 1,100. The controller rechecked every final certificate, both initial and final clauses, and exact addition provenance. All 128 cuts were added. The last cut followed the last SAT call, so the final 4,136-clause CNF has no terminal feasibility result. There was no candidate, final native proof, or proof-checker invocation.

## Cost and limitation

| Complete command | CPU second |
| --- | ---: |
| Delta preflight | 0.45 |
| 128-profile pilot, including controller audit | 3.67 |
| Total | **4.12** |

The total is within the forty-second allocation. The conservative complete-command peak-RSS upper bound is 77,103,104 bytes, within 200,000,000 bytes; the recorded overlapping invocation-body bound is 76,939,264 bytes. Body CPU time was 4.031774 seconds and is not additional cost. The pinned environment was reused without setup. Exactly one MiniSat instance made 128 calls, with one external worker process, no retry, and no positive template-decoder or literal-receiver execution.

The [preceding raw-anchor pilot](row-cone-report.md) used 1.50 CPU seconds for its 128-profile command, compared with 3.67 here. Completion enlarges individual certified regions but adds work, and these two campaigns follow different clause sequences. Neither their costs nor their score ranges establish a global speedup or a bound on the unresolved family. The [execution audit](../work/row-completion-execution-review.md), [ledger](../work/row-completion-ledger.json), and [report review](../work/row-completion-report-review.md) retain the source, evidence, and scope checks.

## Continuation

The proved pair and saturated-star implications supply a concrete next encoding refinement: expose additional incompatibilities already enforced indirectly by original legality. Their implementation must preserve all strict candidates, and their effect remains unmeasured. This is a different decision from simply raising the profile limit of the present sampler.

The original ordinary tetrahedron-free density counterexample remains the objective. This batch provides new structural information and verified construction machinery, with the full remaining feasibility question still open.
