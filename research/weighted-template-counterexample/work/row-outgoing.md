# Complete single-label extension obstruction

## Result and premise

Keep all twelve old weights proportional to one, and keep every old edge of the red/blue/red/blue row seed. No legal extension by one new positive-weight label improves its density, even when arbitrary edges \(xxi\) are allowed. The density is strictly below \(5/9\) for every positive new weight.

This conclusion uses the checked [link bound](row-link.md) \(W\le80\), the seed's literal repeated-edge structure, and the ordinary finite premise \(b_{13}\le174\) already retained in [finite-bound-transfer.md](finite-bound-transfer.md). Frohmader's [version 1 introduction](https://arxiv.org/html/0806.4208v1) reports verification of the finite conjecture through thirteen vertices; its displayed formula at \(n=13=3\cdot4+1\) gives \(160+16-2=174\). This finite theorem is an explicit external input, not a new local verification of its original computation.

The earlier [quadratic preflight](row-second-order-review.md) correctly derived a sufficient counterexample target \(W=80,D=7\) and its full legality clauses. The additional counting inequalities below exclude that target and the entire single-label extension. The preflight remains a record of the proposal before these inequalities were applied.

## Seed degree

Regard each old repeated edge \(iij\) as an arc \(i\to j\). Opposite arcs are forbidden by old \(iijj\) legality. Every old label has outgoing degree four. To see this directly from the colored-row rule, count its permitted targets in its own column and in the allowed neighboring column:

| Row from top | Color | Opposite-color target above in same column | Permitted target in neighboring column | Total |
| --- | --- | ---: | ---: | ---: |
| 0 | Red | 0 | 4 | 4 |
| 1 | Blue | 1 | 3 | 4 |
| 2 | Red | 1 | 3 | 4 |
| 3 | Blue | 2 | 2 | 4 |

The neighbor is left for a red doubled label and right for a blue doubled label. Opposite-color vertices above it in that neighbor column are forbidden; all other vertices there are permitted. The other neighboring column contributes none. This also explains the retained repeated-edge count \(A=12\cdot4=48\).

## Missing-link count

Use the complete Boolean model in the preflight: \(L_{ij}\) selects \(ijx\), including loops, and \(R_i\) selects \(xxi\). Write

\[
W=\sum_iL_{ii}+2\sum_{i<j}L_{ij},\qquad
\ell=\sum_iL_{ii},\qquad
S=\{i:R_i=1\},\qquad D=|S|.
\]

The full available link weight is 144. Three disjoint sets of forced missing positions give a lower bound on its missing weight:

* All loops and pairs inside \(S\) are missing, of total ordered weight \(D^2\).
* The nonloop labels outside \(S\) contribute \(12-D-\ell\) additional missing loops. Loop labels cannot belong to \(S\).
* Each of the \(\ell\) present-loop labels \(i\) forces \(L_{ij}=0\) for its four old outgoing arcs, by the old-edge clause for \(iij\). These \(4\ell\) unordered pairs are distinct: a duplicate from different sources would require opposite old arcs. They are disjoint from pairs inside \(S\), since their source is a loop label outside \(S\). Their ordered weight is \(8\ell\).

Consequently

\[
144-W\ge D^2+12-D+7\ell,
\qquad
W\le132-D^2+D-7\ell.
\]

Independently, take one ordinary physical vertex for each of the thirteen labels. There are 136 old distinct triples and \((W-\ell)/2\) new distinct triples. Repeated edges do not occur in this one-copy hypergraph. Its ordinary tetrahedron-freeness and the finite premise give

\[
136+\frac{W-\ell}{2}\le174,
\qquad \ell\ge W-76.
\]

Together with \(\ell\ge0\), these imply

\[
W\le132-D^2+D,
\qquad
8W\le664-D^2+D.
\]

The previously checked \(W\le80\) also remains valid: deleting all \(xxi\) from a legal extension leaves a feasible link for precisely that checked model.

In particular, at \(W=80\) the ordinary bound forces \(\ell\ge4\), and the missing-link count then yields \(D(D-1)\le24\), hence \(D\le5\). The proposed boundary target \(D=7\) is impossible.

## Every positive new weight

Scale the old weights to one and give \(x\) weight \(\varepsilon>0\). The exact numerator and margin are

\[
K=960+3W\varepsilon+3D\varepsilon^2,
\qquad Q=12+\varepsilon,
\]

\[
9K-5Q^3
=\varepsilon\bigl[(27W-2160)+(27D-180)\varepsilon-5\varepsilon^2\bigr].
\]

For \(D\le6\), the first bracket term is nonpositive by \(W\le80\), and the remaining terms are strictly negative. For \(D=7\), the integer bound \(8W\le622\) gives \(W\le77\); the bracket is at most \(-81+9\varepsilon-5\varepsilon^2\), whose discriminant is \(-1539\). For \(D=8\), \(W\le76\), giving \(-108+36\varepsilon-5\varepsilon^2\), with discriminant \(-864\). Both quadratics are strictly negative on the real line.

For \(9\le D\le12\), use \(W\le132-D^2+D\). The corresponding upper quadratic has discriminant

\[
189D^2-9180D+60480.
\]

It equals \(-6831\) at \(D=9\) and is strictly decreasing on \([9,12]\), since its derivative is \(378D-9180<0\). Its leading coefficient is \(-5\), so it too is strictly negative. Every possible \(D\) is covered, proving the claimed strict density loss.

## Review and continuation

The [independent review](row-outgoing-review.md) checks the degree count, disjoint missing-position argument, use of the ordinary finite premise, and complete quadratic case split. No model generation, mathematical program, solver, or proof-checker invocation was added for this deduction. The existing row-link proof and its original resource record are unchanged.

This excludes only extensions of this fixed seed with its old edge relation and equal old weights retained. It allows every possible new edge and every positive real new weight. Changing old relative weights or old edges, or adding several labels jointly, remains outside the result. The seven-edge boundary proposal is retired before execution; a further pilot needs a mechanism outside this complete single-label obstruction.
