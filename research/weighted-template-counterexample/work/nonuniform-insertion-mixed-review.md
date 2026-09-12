# Independent review of balanced mixed repair

## Conclusion

The coverage reduction, exact optimization, reconstructed edge sets, and stored result of [the mixed-repair producer](nonuniform-insertion-mixed.py) pass independent source and analytic review. Together with the [continuous all-common theorem](nonuniform-insertion.md), they exclude every repeated-only insertion pattern at a cyclic baseline with positive integer macroclass totals \((4,4,4)\), after arbitrary old-edge deletion repair. The exact overall maximum change is zero, attained by the empty modification.

The stronger finite statement is also justified: among the nonempty prescribed spoke profiles, the exact maximum is \(\Delta K=-45\). The computed profiles attain this value, and the analytically skipped profiles cannot exceed it. Thus an optimum requiring a genuinely cheaper spoke branch has \(K\le915\), compared with baseline \(K=960\).

This review read the [primary note](nonuniform-insertion-mixed.md), producer, [result](nonuniform-insertion-mixed-result.json), and continuous theorem. It reconciled stored record lengths, nested counters, score ranges, statuses, and file hashes. It did not execute the producer, an optimizer, or the receiver, and did not independently replay the finite enumeration. The receiver checks described below are checks recorded by the producer, supported here by a separate analytic review of their construction.

## Coverage

At positive integer macroclass total four, a strictly cheaper spoke requires \(2t<x\), with \(1\le x\le4\) and positive integer target mass \(t\). Consequently \(x\in\{3,4\}\) and \(t=1\): the inserted outgoing set is exactly one unit-weight target in the same or predecessor macroclass. There is at most one such heavy center per class. If every successor arc is already forced absent, either branch has the same cost; choosing common preserves coverage. The same applies to \(2t=x\).

The five positive partitions of four are complete. Their ordered triples have

\[
\frac{5^3+2\cdot5}{3}=45
\]

orbits under cyclic class rotation. The producer enumerates these representatives, every nonempty eligible spoke map, and every remaining common designation up to the stated cell symmetry. A shape without an eligible spoke, or the empty spoke map, is covered by the continuous all-common theorem. Removing zero-weight labels reduces to this positive-support statement without changing the score.

For a fixed spoke map, a cell fixes macroclass, weight, and the complete signature of fixed spoke sources targeting the label. Permuting labels within a cell preserves the baseline, every fixed spoke arc, and every protected opposite. Common subsets with the same cell counts are therefore equivalent. Reverse-subset choices correspond bijectively. A fixed order for equal-weight internal orientations preserves their score and reverse feasibility, although it does not enumerate every literal labeled edge set. The producer correctly makes no quotient claim for the raw spoke maps.

## Optimization

The disjoint common designation and spoke set determine the target credits

\[
\alpha_b=w_b^2\quad(b\in C),\qquad
\alpha_b=2w_b\quad(b\in P),\qquad
\alpha_b=0\quad(b\notin C\cup P).
\]

These are precisely the reassigned incoming-discount coefficients. A common source of weight \(x\) independently maximizes

\[
x\left[xz+\sum_{b\in T}\alpha_b-z^2\right]
\]

over every predecessor subset \(T\), including the empty subset. The fixed spoke contribution uses its prescribed singleton or empty reverse subset. No reverse decision can insert the opposite of another new reverse arc, since all reverse macro directions follow the same directed cycle.

The common internal choice is also exact for this designated-set objective. Every permitted common-to-noncommon internal arc has positive independent gain. The producer omits it exactly when the fixed spoke target creates the protected opposite. Between common centers, the heavier-to-lighter orientation maximizes the contribution. Spoke centers keep exactly their one fixed outgoing insertion.

Allowing unused common designations resolves the earlier activity issue. Their entire old forward fan remains deleted and charged; the producer does not impose a costly nonempty reverse subset merely to preserve formal activity. Its constructor explicitly retains these deletions. This detail is exercised by 984 optimized records with unused common designations. The resulting optimization contains every actual mixed optimum, while dropping an unused designation and restoring unforced arcs can only improve a candidate.

## Full legality

The constructor first removes every old opposite of a new arc and every old forward arc at a designated common center. It then deletes each old distinct triple having a surviving outgoing fan. This covers all repeated-label conditions:

* Opposite arcs are excluded by construction and assertions.
* Every distinct triple incompatible with two outgoing arcs is removed, including fans containing two new arcs.
* Constant triples remain absent.

No distinct triple is inserted, so no new four-distinct-label tetrahedron can appear. These cases exhaust the four-label multiplicity partitions. Keeping unused common deletions is compatible with this argument because deletion cannot create a violation.

For every optimized profile, the producer compares its exact polynomial value with the score of this reconstructed edge set. The three calibration fixtures additionally compare the construction with the earlier exact star repair after explicitly applying all designated common deletions. Their stored values are \((\Delta K,K)=(-75,885),(-120,840),(-129,831)\), consistent with baseline \(K=960\). All three fixture inspections and all 29 retained case-best inspections report validity.

## Record reconciliation

The nested records agree with the aggregate counters:

| Item | Count |
| --- | ---: |
| Cyclic partition shape | 45 |
| Shape with no eligible strict spoke | 16 |
| Completed shape with spoke maps | 29 |
| Nonempty raw spoke map | 160 |
| Raw common subset before symmetry | 12,556 |
| Common cell-count profile | 5,072 |
| Equal-center theorem profile | 194 |
| Exactly optimized profile | 4,878 |
| Evaluated reverse subset | 100,290 |

The 5,072 profile records partition into 194 theorem skips and 4,878 optimized records. Every optimized value is negative; their stored range is \([-237,-45]\). Summing map counters and case counters reproduces the relevant global totals. All 160 map statuses are complete. The 29 completed cases have retained best certificates; seven have best value \(-45\). No incomplete, failed, or censored branch appears in the retained execution.

The 194 skipped profiles are a theorem dependency, not unexamined residual cases. All their designated centers have one common weight, so the continuous target-order theorem applies to the actual active subset; extra common deletions cannot invalidate its upper bound.

## Exact mixed maximum

The skipped profiles also satisfy the sharper bound \(\Delta K\le-45\). Their common center weight is \(h\in\{3,4\}\), because the spoke set is nonempty. Every unit-weight spoke target lies outside both designated sets, so it has zero target credit. Common-center reassigned contributions are nonpositive, including unused common centers. Each spoke center contributes

\[
3h\left[h-8-z^2\right]
\le3h(h-8)\le-45,
\]

where \(z\in\{0,1\}\) according to whether its target is internal or reverse. Thus every skipped nonempty-spoke profile is at most \(-45\), as are all computed profiles.

An attaining stored case has macro map \([0,0,1,1,2,2]\), weights \([3,1,3,1,3,1]\), spoke arc \(4\to3\), and common centers \(\{1,3,5\}\). Its inserted arcs are

\[
1\to0,\quad1\to5,\quad3\to1,\quad3\to2,\quad
4\to3,\quad5\to3,\quad5\to4.
\]

The three common reassigned contributions are zero and the spoke contribution is \(-45\). Therefore \(K=915\), density \(305/576\), and exact counterexample margin \(9K-5Q^3=-405\). This verifies attainment analytically from the stored incidence, independently of the optimization claim.

## Artifact and resource

The following hashes were checked against the current files and the stored dependency metadata:

| File | SHA-256 |
| --- | --- |
| [nonuniform-insertion-mixed.py](nonuniform-insertion-mixed.py) | `e7a349456537024cd143c804c2f712092874f8c7fd2212e577dd8fcf2dba38e6` |
| [nonuniform-insertion-mixed-result.json](nonuniform-insertion-mixed-result.json) | `68e450703f4a3940397efc465a1453b16816d67956e0136c67ca77a611afd938` |
| [multi-center-check.py](multi-center-check.py) | `63c235d7da29d262fca26397b44f8053d8102def05868c7396549f1d39362c7a` |
| [template.py](template.py) | `49c8a5263b4f00841aaa710c3155489fd2cefbecd481e4929114d8b52b1972db` |

The primary-note snapshot containing the quantitative \(-45\) proof and attainer was reviewed before insertion of the backlink to this review. Its SHA-256 was `0ff7c723dbdd3768e824f7261ccfa6a6757edbcbeb4431c8bcabca2106be2dc2`; this is a historical note snapshot, not a requirement that its hash remain unchanged after the backlink is added.

The producer records one successful invocation: 0.348531 scan CPU seconds, 0.384007 total process CPU seconds, and 33,603,584 peak resident bytes. Its cumulative route reading is 0.846589 seconds, including the preceding common-branch invocation. This cumulative field uses a later process-time read than the displayed individual snapshot. The audit added no mathematical execution or receiver run.

The finite conclusion concerns this cyclic-baseline repair family at balanced denominator twelve. It does not exclude arbitrary real-weight mixed repairs, unbalanced macro totals, newly inserted distinct triples, other baseline families, or every possible denominator-twelve counterexample. The unrestricted strict counterexample objective remains open.
