# Four-missing-pair exclusion and adjacent-pair analysis

## Status

The counterexample objective remains open on 2026-09-11. No fully legal construction has exceeded the limiting density \(5/9\). This continuation excludes every six-label weighted template with at most four missing pairs, develops arbitrary-support inequalities for two adjacent missing pairs, and gives an exact joint-incidence test that rejects a false positive in a score relaxation.

The [entry](../ENTRY.md) and [statement](../input/statement.md) retain the full counterexample and ordinary blow-up requirement. The [previous extension report](extension-report.md) is a historical checkpoint; its unrestricted matching theorem remains valid, and its six-label exclusion is strengthened here.

## Six-label theorem

**Every admissible template on six labels with at most four missing pairs has density at most \(5/9\), for arbitrary nonnegative real weights.** A missing pair has neither of its two possible repeated-label edges. The [new classification and proof](../work/six-label-four-missing.md) covers all nine four-edge missing graphs; earlier results cover smaller missing graphs.

| Missing graph | Maximal labeled template | Isomorphism class |
| --- | ---: | ---: |
| Five-vertex path | 24,734 | 12,367 |
| Four-leaf star | 34,376 | 1,447 |
| Five-vertex fork | 30,006 | 15,003 |
| Four-cycle | 27,112 | 1,698 |
| Triangle with a pendant edge | 35,428 | 9,071 |
| Triangle plus an edge | 26,432 | 2,450 |
| Three-leaf star plus an edge | 22,052 | 1,883 |
| Four-vertex path plus an edge | 21,074 | 5,386 |
| Two three-vertex paths | 19,616 | 2,452 |
| Total | 240,830 | 51,757 |

The classification includes every orientation of the eleven nonmissing pairs and every maximal legal distinct-edge set. An independent enumeration recovers the same complete class list. Every class has an exact convex-merge or ray-subtraction certificate, using the proved five-label theorem on the boundary. Direct expansion of the deficit cubic and a separate exact principal-face copositivity test verify the remainders.

The initial resource cutoff certified 29,288 classes and left 22,469 unexamined. A continuation processed exactly those remaining classes. The [coverage manifest](../work/six-label-four-missing-coverage.json) verifies that the two certificate sets are disjoint and exhaust all 51,757 representatives. [Independent review](../work/six-label-four-missing-review.md) passed all certificates, including 257,598 quadratic remainder occurrences and 226,660 distinct matrix records after deduplication within each proof file. This is a continuous-weight exclusion, independent of a numerical weight grid or published finite extremal bounds.

A small search at the initial cutoff visited 539 path classes and 218 fork classes at denominator 3600. Its best legal density was exactly \(5/9\), with some zero weights. The subsequent complete certificate proof excludes all weights in those families; the finite search remains preserved as a separate historical experiment.

## Adjacent-pair inequality

For arbitrary support, the case of exactly two adjacent missing pairs remains open. Let the missing pairs be \(ab,ac\), orient \(b\to c\), and put \(x=w_a,y=w_b,z=w_c\), \(s=x+y+z>0\). If a core weight is zero, removing that label reduces to the proved matching case. The exact repair cost is

\[
P=6\min\{xyz,\min(xy,xz,yz)T\},
\]

where \(T\) is the tail mass with \(a\to d,c\to d,d\to b\). The [new score analysis](../work/adjacent-score-bound.md) identifies the overlap defect in the matching argument. With local missing-neighborhood masses \(\ell_a=s,\ell_b=x+y,\ell_c=x+z,\ell_d=w_d\), put

\[
q=\sum_iw_i\ell_i,\qquad
r=\sum_iw_i^3+3xy(x+y)+3xz(x+z).
\]

Then \(r+2xyz=\sum_iw_i\ell_i^2\). Conditional variance gives the sharp inequality

\[
r-q^2\ge-\left(1+\frac{x}{s}\right)xyz
+\frac{yz}{s}(y-z)^2.
\]

Combining this with the score variance and exact repair supplies sufficient exclusion conditions. For example, positive core weights are excluded whenever

\[
q\le\frac13,\qquad
T\ge\frac{1+x/s}{6}\max(x,y,z).
\]

A separate component-mass criterion excludes all orientations when at most one of \(s\) and the individual tail weights exceeds \(1/3\), and \(s+x\le2/3\). These statements passed independent analytic review and have exact fixture checks. They do not cover every adjacent-pair template.

## Joint tail incidence

A simpler score relaxation, even with all three separate partition-square constraints, admits the exact value

\[
\widehat F=\frac{26309}{46875}
=\frac59+\frac{802}{140625}.
\]

This is a false positive: its proposed tail incidences and second moment cannot occur together. The [joint tail-type theorem](../work/adjacent-type-bound.md) gives a general exact test for this issue.

Partition the tail into its eight types of incidences from \(a,b,c\). Their masses \(h_\sigma\) have a fixed total, three fixed marginals, and fixed conflict mass \(h_{101}=T\). If this polytope is nonempty, let \(U=\max\sum_\sigma h_\sigma^2\). Every actual tail has second moment \(Q\le U\). Eliminating the fixed coordinate leaves 35 possible four-column selections, of which 29 are nonsingular; exact vertex enumeration computes \(U\). For positive tail mass, the finite real-weight incidence realizations have exactly the second moments \(0<Q\le U\).

For the false positive, the specified masses force three nonzero types, each of mass \(4/25\). Thus \(U=48/625\), contradicting the requested \(Q=80/625\). The theorem makes no assertion about jointly prescribed tail cubic moments, tail scores, or density. The strongest actual search incumbent passes it. [Independent review](../work/adjacent-type-review.md) checked the proof and matched all vertices and upper bounds in 398 exact cases using a separate determinant calculation.

## Search result

The [adjacent-pair search](../work/adjacent-search.md) ran 72 restarts on seven through twelve positive labels at denominator 3600, with both freely concentrating and more distributed weight regimes. It evaluated 4,223,808 orientation proposals and performed 101,200 exact integer pair-coordinate maximizations. Each coordinate maximization checks four cubic branches exactly; the global search over weights and orientations remains heuristic.

All 72 saved candidates passed independent exact-score and full repeated-label legality checks. No strict improvement was found. The best saved density is

\[
\frac{215928001}{388800000}
=\frac59-\frac{71999}{388800000}.
\]

All twelve support-and-weight-regime winners have empty conflict sets. Six other saved restart incumbents have nonempty conflict sets; none exceeds the threshold. These observations supply no arbitrary-support exclusion or global optimum certificate.

## Resource record

The initial six-label producer used 237.36 CPU seconds; the certificate continuation used 151.94. Independent classification and certificate review used 155.95 CPU seconds in total, within the combined initial and supplemental review allocation. The initial certificate files, cutoff, searches, and supplemental coverage remain separately reproducible.

The continuation reached 888,487,936 bytes of resident memory, exceeding its 600 MB working cap during retained-object serialization and coverage processing. This historical overrun is recorded explicitly. The revised exporter streams JSON, releases certificate objects, and bounds its matrix cache. A fresh reconciliation used 1.83 CPU seconds and 533,184,512 bytes, reproducing a byte-identical coverage manifest without repeating certificate searches. Original proof files and the original producer snapshot are retained. The revised reconciliation check does not retrospectively place the earlier run within the cap.

The adjacent search used 34.84 CPU seconds and about 29 MB of resident memory, plus a short prototype and independent checks. The score-relaxation probes used under seven CPU seconds. The joint-incidence calculation used about 0.11 CPU seconds, and its independent audit plus documented replay used 0.53. No new native SAT solve was run in this continuation.

## Remaining route

A counterexample template needs at least six positive labels and two missing pairs sharing a label. Rational weights require primitive denominator at least twelve. On exactly six positive labels, at least five missing pairs are now necessary. These conditions apply jointly; they do not establish that any surviving template exceeds \(5/9\).

The most concrete analytic gap is the simultaneous relation between joint tail incidences, cubic moments, and score energy. The new second-moment criterion eliminates a demonstrated relaxation artifact but leaves that density problem open. For the continuous six-label route, five or more missing pairs remain unclassified by the present certificate campaign.

The finite bounds remain \(K_{10}\le552\) and \(K_{11}\le738\), with their previously documented ordinary finite-bound premises. Sixteen eleven-label residual profiles have checked exclusions and twenty-four remain unresolved. This continuation adds no finite SAT bound.

The full counterexample objective remains active. Neither the new restricted theorem nor the failed searches prove the unrestricted Turán tetrahedron conjecture.
