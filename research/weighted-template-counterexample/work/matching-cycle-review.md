# Directed-cycle matching review

Independent analytic review passed the complete [directed-cycle bound](matching-cycle-bound.md), including the quantitative estimate

\[
F\le\frac59-\min\left\{\frac{\Delta^2}{40},\frac{3\Delta^3}{8}\right\}<\frac59,
\qquad \Delta=ab-(1-a-b)^2>0.
\]

The conclusion applies to arbitrary finite support and nonnegative real weights when the two matching parts of mass greater than \(1/3\) have the directed-four-cycle cross-orientation. No denominator restriction or numerical search enters the argument. A subsequent assembly audit also passed the complete [weighted matching-template theorem](matching-theorem.md), after reading the final [two noncyclic proofs](matching-cross-case.md). The complete theorem excludes every missing matching and includes the equality characterization reviewed below.

## Scalar bound

The substitutions \(s=a+b-2/3\), \(p=(a-1/3)(b-1/3)\), and \(h=s^2-p\) give

\[
0<s\le\frac13,\quad 0<p\le\frac{s^2}{4},\quad
\Delta=s-h,\quad J=3(ps-h^2).
\]

The derivative numerators of \(J/\Delta^2\) and \(J/\Delta^3\) are respectively

\[
3s(s+s^2-3p)>0,
\qquad 3(s^2+s^3-4ps+h^2)\ge3(s^2+h^2)>0.
\]

The maximum in \(p\) therefore occurs at \(p=s^2/4\). Substitution gives exactly the two nonnegative polynomial differences printed in the proof, establishing \(J\le\Delta^2/8\) and \(J\le3\Delta^3/4\). The argument also covers negative \(J\). A separate scalar-only audit reproduced these derivatives and endpoint differences. In particular, the first ratio can attain its bound, so it must not be treated as a strict inequality throughout the domain.

## Variance and case coverage

The optimization weights, including the collapsed tail weight, sum to one, and their prescribed mean is \(\mu\). Thus \(V=E_0-\mu^2\) is precisely their weighted variance. If a coordinate of weight \(q\) lies at least \(\Delta-z\) below the mean, the remaining coordinates carry total weight \(1-q\) and compensate its weighted deviation. Weighted Cauchy therefore gives \(V\ge q(\Delta-z)^2/(1-q)\). This argument does not divide by the tail mass.

The predecessor order \(v\to u\to m\to r\to v\) is consistent with both uses of the upper score interval: endpoint \(u\) has upper score \(c+m\), and endpoint \(v\) has upper score \(c+u\). Opposite endpoints are the missing pairs, so \(m+v>1/3\) and \(u+r>1/3\). These facts justify every weight lower bound used in the proof.

The four cases give the following margins:

| Condition | Lower bound for \(3V+P-J\) |
| --- | --- |
| \(m\ge\Delta/2\) | Strictly greater than \(\Delta^2/8\) |
| \(m<\Delta/2\), \(u\ge1/6\) | Strictly greater than \(\Delta^2/40\) |
| \(m<\Delta/2\), \(u<\Delta/2\) | Strictly greater than \(\Delta^2/32\) |
| \(m<\Delta/2\), \(\Delta/2\le u<1/6\) | At least \(3\Delta^3/8\) |

They exhaust the domain because \(0<\Delta\le1/4\) implies \(\Delta/2<1/6\). In the last case, \(v>5/24\) and \(r>1/6\), so \(m,u\) really are the two smallest endpoints and \(P\ge mu\). The nonnegative square identity supplies the stated cubic margin. The endpoint \(m=0\) causes no problem: the cycle cost may vanish, while the variance still supplies a positive margin. When \(c=0\), the same mean and variance identities hold with the tail coordinate omitted. Both boundaries are covered directly, without relying on continuity to preserve strictness.

The only transcription issue found in the initial written note was a residual endpoint symbol `t` after the predecessor had been renamed `u`. Both occurrences in the last-case cycle-cost formula were corrected before this review was finalized.

## Foundation dependency

The relevant prerequisites in [the matching reduction](missing-pair.md), [the heavy-part bound](matching-bound.md), and [the structural argument](structure.md) are self-contained. The separately stated application of Razborov's theorem in the missing-pair note is not needed for these ingredients.

* The saturated density identity follows by counting repeated edges and distinct triples with a unique outgoing two-star. For a missing matching, the missing-pair terms combine into the cubes of part masses.
* Every eligible tetrahedron is a directed four-cycle on two missing pairs. Distinct such tetrahedra share no candidate deleted triple, so their minimum repair costs add exactly. Any other legal choice of distinct edges can only decrease density.
* Writing \(q=\sum_Ps_P^2\) and \(r=\sum_Ps_P^3\), score Jensen and \(r\ge q^2\) exclude \(q\le1/3\). If \(q>1/3\) and at most one part is heavier than \(1/3\), the elementary convex-packing bound \(q-r\le2/9\) makes the exclusion strict.
* If both heavy parts have all their cross arcs in one direction, the outgoing part has weighted mean score at least the other part's mass. Conditional Jensen, the tail identity \((3/2)c\delta-\varepsilon=3e_3\ge0\), and the displayed quartic identity give a strict bound. The denominator \(1-a=b+c>1/3\) never vanishes.
* The heavy-part tail reduction retains the original cycle cost and uses a fixed feasible score polytope. Its convex variance argument proves an inequality; it does not assume that physically merging tail labels preserves the template or its repair cost.

A separate foundation audit independently checked both part-moment exclusions, their arbitrary-tail extension, and the quartic identity. Zero-weight labels and parts may be removed. All the identities and inequalities above allow zero tail mass.

## Assembled theorem and equality

The two final noncyclic proofs were checked analytically during the assembly audit. Their upper score bounds agree with their representative cross matrices. For a source row, the sink and the opposite part give the stated variance lower bound and its exact square completion. For one exceptional arc, the three distinct constrained endpoints give additive variance contributions, and the three cases partition the full endpoint domain. The positive scalar comparisons are strict for every pair of heavy masses, including zero endpoint weights and zero tail mass.

The four orientation types exhaust the sixteen cross matrices under endpoint permutations and exchange of the two parts. Exchanging parts acts by complemented transpose; the proof never assumes invariance under reversing every arc. The orbit sizes \(2,8,4,2\) account for all sixteen matrices.

Padding a singleton heavy part by a zero-weight endpoint is legitimate. The new endpoint has no arc to its partner, and arbitrary orientations may be chosen on its other pairs. Retain the original distinct triples and omit all triples involving a new endpoint; the resulting full template remains legal. Its density and the positive labels' weighted scores are unchanged, and every new cycle has zero minimum repair cost. Thus padding preserves the quantities used in the bound and introduces no unproved positive-weight case.

The global case split is complete: \(q\le1/3\) is handled first; if \(q>1/3\), there are either at most one heavy part or exactly two. The former case is strictly excluded by the elementary moment argument, and all four cross types strictly exclude the latter. The two-heavy proofs in fact hold independently of the value of \(q\), which is consistent with the overlap in the assembled statement.

The equality criterion therefore follows without an additional extremal theorem: after zero-weight labels are removed, equality requires exactly three positive parts of mass \(1/3\), every positive label's outscore equal to \(1/3\), and legal saturation with every eligible positive-weight triple present. Indeed, the strict cases remove \(q>1/3\) and all two-heavy configurations; equality in \(r\ge q^2\) at \(q=1/3\) forces exactly three equal positive part masses, and equality in score Jensen fixes all positive scores. Any positive-weight deletion would lower the density. Conversely these conditions give density \(5/9\) by the exact saturation identity. Each matching part contains at most two positive labels, so such equality support has at most six labels.

Finally, a graph fails to be a matching precisely when two of its edges share a vertex. Applying the theorem after removal of zero-weight labels therefore proves that every weighted-template counterexample must have two missing pairs sharing a positive-weight label. This conclusion concerns arbitrary finite support and real weights; it is independent of all separate finite-denominator and six-label exclusions.

## Exact checker scope

The source of [matching_cycle_bound.py](matching_cycle_bound.py) and its [recorded result](matching-cycle-bound-result.json) were reviewed. Its polynomial operations use exact rational coefficients, and its five coefficient comparisons correctly encode the two ratio derivative identities, their two endpoint differences, and the last-case square identity. In the fifth comparison the polynomial variable named `s` plays the role of \(\Delta\); the identity is valid for an independent variable.

The checker establishes those polynomial identities only. Positivity on the stated domain, the orientation-dependent score constraints, case exhaustiveness, repair completeness, and the final template implication were checked analytically as recorded above. No native solver or numerical sampling was run for this review.
