# Eleven-label orientation review

Independent review of [eleven_label_solver.py](eleven_label_solver.py), against the complete [entry](../ENTRY.md) and [statement](../input/statement.md), on 2026-09-11. The independent audit is [eleven_label_review.py](eleven_label_review.py), with recorded output in [eleven-label-review-result.json](eleven-label-review-result.json).

## Scope

The base formula correctly encodes partial orientations with the specified outdegrees whose saturated eligible-triple template is legal. Equal-degree symmetry restrictions preserve existence. The independently replayed eleven-label certificate proves that no such template exists with degree profile \((4,4,4,4,4,4,4,4,4,4,3)\). Using the reported ordinary eleven-vertex bound \(T\le102\), this excludes all uniform eleven-label counterexamples; together with the earlier bound through ten and refinement, it extends the reduced-denominator exclusion through eleven. The external ordinary bound remains an explicit premise.

The encoding concerns the orientation-only saturated family, not all legal templates at an arbitrary degree profile. The arithmetic below explains why saturation loses no counterexample within the particular eleven-label profile under investigation.

The reviewed initial encoder has SHA-256 `257c2a7636d0b6eb601ea1d26844c627fe93e96f495a9d14cc8b589c652854a8`. The result manifest records the encoder hash used by each replay of the review script.

## Equivalence

Write \(a\to b\) for the repeated-label edge \(aab\). The four-label multiset \(aabb\) forbids reciprocal arcs. The multiset \(aabc\) requires \(abc\) to be absent if both \(a\to b\) and \(a\to c\) occur. Call such a pair of outgoing arcs an out-star. A label triple cannot have two out-star centers: those centers would require opposite orientations of their shared pair.

For a fixed partial orientation, a distinct triple is eligible precisely when it contains no out-star. Consider the saturated template consisting of all repeated-label edges given by the arcs and every eligible distinct triple. Each four-set has a missing triple precisely when it contains an out-star. Consequently, the saturated template is legal if and only if every distinct four-set contains an out-star. The remaining four-label multisets either give the pair and star conditions already described or contain a forbidden \(aaa\) face. This checks the repeated-label conditions required for the ordinary blow-up construction.

Let \(d_a\) denote outdegree. The unique-center observation gives the exact counts

\[
A=\sum_a d_a,\qquad F=\sum_a\binom{d_a}{2},\qquad T=\binom m3-F,\qquad K=3A+6T.
\]

For ten degrees equal to four and one equal to three,

\[
A=43,\qquad F=63,\qquad T=102,\qquad K=741,
\qquad 9K-5\cdot11^3=14.
\]

Thus a feasible orientation would have density \(741/1331=5/9+14/11979\). Conversely, omitting any eligible triple reduces \(K\) by six and the margin by 54, from 14 to at most \(-40\). Therefore a counterexample with this fixed degree profile must be saturated. This does not assert that the profile itself is attainable, or that arbitrary other profiles may safely be saturated.

The simple necessary counts do not contradict this profile: 43 arcs leave twelve unoriented pairs, while its 63 forbidden triples provide \(63(11-3)=504\) covering incidences across 330 four-sets. These incidence totals do not establish the required covering.

## Clause audit

Each ordered pair \((a,b)\), \(a\ne b\), gets an arc variable \(x_{ab}\). Pair clauses are exactly \(\neg x_{ab}\lor\neg x_{ba}\).

For a row of \(m-1\) arc variables with prescribed degree \(d\), every \((d+1)\)-subset receives an all-negative clause, and every \((m-d)\)-subset receives an all-positive clause. These enforce at most \(d\) true variables and at most \(m-1-d\) false variables, hence exactly degree \(d\). The formula also handles degree zero and degree \(m-1\) correctly.

Each potential star \(y_{a;b,c}\) receives three clauses,

\[
(\neg y\lor x_{ab}),\qquad (\neg y\lor x_{ac}),\qquad
(y\lor\neg x_{ab}\lor\neg x_{ac}),
\]

which express \(y\leftrightarrow(x_{ab}\land x_{ac})\) in both directions. Each four-set receives the disjunction of its twelve potential stars, with four choices of center and three pairs of leaves per center. The tuple order used to look up a star agrees with the order used to allocate its variable.

The eleven-label formula without symmetry consequently has 110 arc variables and 495 star variables. Its clause counts are 55 for anti-reciprocity, 3975 for degree, 1485 for star equivalence, and 330 for quartet coverage: 5845 clauses in 605 variables. These agree with the retained unrestricted instance.

## Symmetry audit

The optional symmetry comparison uses the complete ordered arc vector and each transposition of equal-degree labels. Such a transposition preserves the prescribed degrees, anti-reciprocity, stars, and quartet coverage. Every orbit under degree-preserving permutations has a lexicographically least arc vector, which satisfies every selected comparison simultaneously. Comparing transpositions alone need not select a unique representative, but retains at least one representative of every feasible orbit.

At an equal prefix, the comparison clause forbids the next bit pair \((1,0)\). The two propagation clauses force the next prefix flag when the compared bits are equal. At the first pair \((0,1)\), all subsequent flags can be set false. Fixed positions may be skipped because they cannot be the first difference. These one-direction prefix implications are sufficient and exact; no unmentioned vertex ordering is assumed.

## Independent computation

The review script reconstructs saturated edges without calling the encoder's star routine, tests every four-label multiset directly, and computes \(K\) by enumerating ordered triples. It enumerates every partial orientation through four labels:

| Label count | Partial orientation | Legal saturation | Maximum \(K\) | Feasible sorted degree profile |
| --- | ---: | ---: | ---: | ---: |
| 1 | 1 | 1 | 0 | 1 |
| 2 | 3 | 3 | 3 | 2 |
| 3 | 27 | 27 | 15 | 6 |
| 4 | 729 | 566 | 33 | 14 |

For every one of the 760 partial orientations, fixing its arc variables in the CNF agrees with independent legality and an independently evaluated full-vector lexicographic comparison, with symmetry both off and on: 1520 fixed-assignment checks. Another 1518 checks alter one prescribed degree while leaving the arcs fixed, and all correctly reject the assignment. A further 6810 checks exhaust all assignments through four labels containing a reciprocal pair, again with both symmetry settings, and all reject them. There are 9848 fixed-assignment checks in total. Unit propagation computes the forced auxiliary values, and explicit evaluation verifies that setting all remaining auxiliaries false satisfies every clause whenever the review reports an extension.

All 597 legal saturations are also decoded by the production decoder and compared with the independent edge set and ordered-triple score. Separately, native CaDiCaL checks every sorted degree profile through four labels with symmetry both off and on. All 98 answers match exhaustive enumeration, including unattainable degree profiles. In particular, the three-label directed cycle is SAT with \(K=15\); four-label profile \((1,1,1,2)\) is SAT with \(K=33\); and profile \((1,1,1,1)\) is UNSAT.

The retained [four-label calibration certificate](eleven-label/calibration2.json) and [eleven-label degree certificate](eleven-label/eleven-sym.json) were independently replayed. The review regenerated each entire CNF byte for byte, checked its SHA-256, decompressed the retained proof and checked its SHA-256, then invoked DRAT-trim freshly on those exact bytes. Both checker exit code zero and `s VERIFIED` were required.

The eleven-label CNF contains 2315 variables and 10975 clauses, including 5130 symmetry clauses. Its SHA-256 is `d1eb08b02f5568cd11e382b141ac785d3c54ba0854ad656eaf25b6c21411514b`. The retained decompressed proof has SHA-256 `a8f140a29235df7e17a5a85e7ba456758ff25b40c3ac432c66819313084c8b84`. The archived proof occupies 1,262,708 compressed bytes. The instance has no fixed missing graph, prescribed incoming degrees, or other auxiliary combinatorial restriction. Accordingly, its UNSAT certificate excludes the full degree profile after the justified symmetry reduction.

The recorded combined review uses approximately 0.30 Python CPU seconds and 1.67 native CPU seconds, including both proof replays. It runs no eleven-label search. Earlier development and preliminary replay runs add approximately 3.30 CPU seconds, for approximately 5.27 CPU seconds across all review runs; no process remains live from these runs.

## Denominator deduction

This deduction uses the external ordinary eleven-vertex bound \(T\le102\), documented with its provenance in [finite-bound-transfer.md](finite-bound-transfer.md). The present review checks its consequences and does not reprove the external finite theorem.

For an arbitrary legal uniform eleven-label template, put \(W=K/3=A+2T\). The ordinary bound gives \(W\le A+204\). For every integer \(d\ge0\),

\[
\binom d2-3d+6=\frac{(d-3)(d-4)}2\ge0.
\]

Thus \(S\ge3A-66\), and the star inequality implies

\[
W\le A+2(165-S)\le462-5A.
\]

A strict counterexample must have integer \(W\ge247\). The first bound then forces \(A\ge43\), and the second forces \(A\le43\). Hence \(A=43,T=102,W=247\). Equality in the star inequality forces every degree to be three or four; their sum forces exactly ten fours and one three. All 63 absent distinct triples must be the 63 unique out-star triples, so this template must be saturated. After relabeling it would satisfy the certified impossible degree profile. Therefore every legal uniform eleven-label template has \(W\le246\), or \(K\le738<5\cdot11^3/9\). This is an upper bound, not an assertion that \(K=738\) is attainable.

The refinement argument from the [earlier exact solver review](exact-solver-review.md) replaces each integer mass by that many unit labels while preserving legality and \(K\). Combining the eleven-label exclusion with the earlier exclusions through ten therefore rules out every rational template with reduced common denominator at most eleven. Larger denominators and arbitrary weights on eleven positive labels remain unresolved by this result.

## Reproduction

Run from the repository root:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache \
PYTHONPYCACHEPREFIX=/private/tmp/weighted-template-review-pycache \
uv run --no-project research/weighted-template-counterexample/work/eleven_label_review.py \
    --certificate research/weighted-template-counterexample/work/eleven-label/calibration2.json \
    --certificate research/weighted-template-counterexample/work/eleven-label/eleven-sym.json
```

This uses the Python standard library, native `cadical`, and native `drat-trim`. All temporary native input and decompressed proof files are confined to the temporary directory. The separate no-symmetry eleven-label attempt ended UNKNOWN at its raw proof size cap; it supplies no upper bound and is not needed for the verified exclusion.
