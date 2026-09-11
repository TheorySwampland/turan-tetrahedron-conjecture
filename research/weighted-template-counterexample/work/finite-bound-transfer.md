# Finite bound transfer

The reported ordinary ten-vertex bound implies that every full uniform ten-label template has \(K\le555\), hence density at most \(111/200<5/9\). Together with the existing cloning argument, this excludes every rational-weight template whose reduced integer denominator is at most ten. The extension from nine to ten depends on a literature theorem; the locally replayed DRAT certificates and elementary deductions establish the denominator bound through nine independently of that theorem.

This note records the elementary transfer proof and an exact integer relaxation through twenty labels. The latter supplies no additional exclusion for eleven through twenty labels. It does not establish realizability of any count pair that survives the inequalities.

## Source premise

In [Frohmader, *More Constructions for Turán’s (3,4)-Conjecture*, arXiv:0806.4208v1](https://arxiv.org/html/0806.4208v1), Section 1 displays the ordinary finite bound in Conjecture 1.2 and reports, after Theorem 1.3, that it has been verified for \(n\le13\). Evaluating that formula gives the ordinary tetrahedron-free triple-system maxima

\[
b_{10}=75,\qquad b_{11}=102,\qquad b_{12}=136,\qquad b_{13}=174.
\]

These are counts of distinct-vertex triples in ordinary simple hypergraphs. They are not directly the full template score, which also includes repeated-label positions.

The source trail was cross-checked against [Sidorenko’s author-uploaded survey, *What we know and what we do not know about Turán numbers*](https://www.researchgate.net/profile/Alexander-Sidorenko/publication/225927716_What_we_know_and_what_we_do_not_know_about_Turan_numbers/links/5d62bd52299bf1f70b0d7b6a/What-we-know-and-what-we-do-not-know-about-Turan-numbers.pdf), printed page 11, Section 7, equation (26) and the paragraph following Conjecture 2: in complementary covering notation, it attributes the ten-vertex case to Stanton and Bate and the eleven- through thirteen-vertex cases to Radziszowski and Zou, the latter cited as a personal communication. The [Stanton–Bate chapter](https://link.springer.com/chapter/10.1007/BFb0088898) is the original publication trail for the ten-vertex result; its proof was not reproduced in this unit. The transferred bounds below use the reported finite results as explicit inputs, rather than claiming new local verification of those results.

## Template inequality

For a full uniform template on \(n\) labels, let \(A\) count repeated-label edges and \(T\) count distinct-label edges. Write

\[
W=A+2T=K/3.
\]

Regard the repeated edge \(aab\) as an arc \(a\to b\), and write \(d_a^+\) for its outgoing degree. The four-label condition on \(aabb\) excludes reciprocal arcs, so \(0\le A\le\binom n2\). The condition on \(aabc\) says that two arcs \(a\to b\) and \(a\to c\) force the distinct triple \(abc\) to be absent.

A triple supports at most one outgoing two-star: two different centers would require both orientations on their common pair. Consequently

\[
S=\sum_a\binom{d_a^+}{2}\le\binom n3-T,
\qquad \sum_a d_a^+=A.
\]

These facts follow from full repeated-label legality and require no assumption that every pair is oriented.

## Ten-label proof

For every nonnegative integer \(d\),

\[
\binom d2-3d+6=\frac{(d-3)(d-4)}2\ge0.
\]

Thus, for ten labels, \(S\ge3A-60\). As \(\binom{10}{3}=120\), this gives

\[
W=A+2T\le A+2(120-S)\le360-5A.
\]

The literature premise \(T\le75\) independently gives \(W\le A+150\). Add five copies of this inequality to the preceding inequality:

\[
6W\le1110,
\qquad W\le185,
\qquad K\le555,
\qquad \frac K{10^3}\le\frac{111}{200}<\frac59.
\]

This proof uses only the ordinary ten-vertex bound and the two-star inequality; the nine-label full bound is not needed for this particular transfer. It is an upper bound, not an assertion that \(K=555\) is attainable. The cyclic construction with class sizes \((4,3,3)\) supplies a ten-label template with \(K=549\), so this argument leaves a gap of six in the numerator.

## Denominator consequence

Given integer masses \(z_i\ge0\) with total \(Q\), replace label \(i\) by \(z_i\) unit labels and pull back the original edge relation. Zero-mass labels may be discarded. Every refined four-label multiset maps to an original four-label multiset, so legality is preserved. Summing over ordered triples of refined labels preserves the numerator \(K\) exactly, and the new uniform template has \(Q\) labels. The detailed proof is in [the exact solver review](exact-solver-review.md).

The existing uniform exclusions through nine labels, combined with the ten-label proof, therefore exclude all rational templates admitting an integer weight representation with \(Q\le10\). Dividing all masses by their greatest common divisor gives the corresponding statement for reduced denominators. This does not exclude arbitrary rational weights on ten or fewer positive labels: their reduced denominator can exceed ten.

## Integer relaxation

For \(A=nq+r\), with \(0\le r<n\), convexity gives the exact minimum of the star sum over integer degree vectors:

\[
s_n(A)=n\binom q2+rq.
\]

Moving one degree unit from a value \(p\) to a value \(q\le p-2\) decreases the star sum by \(p-q-1\), proving that a minimizing vector has entries differing by at most one. A degree vector need not arise from a legal template; using its unrestricted minimum only weakens the upper bound and is valid for this relaxation.

If \(U_k\) bounds \(W\) for all full uniform \(k\)-label templates, summing over the \(\binom nk\) restrictions of an \(n\)-label template gives

\[
\binom{n-2}{k-2}A+2\binom{n-3}{k-3}T
\le\binom nk U_k.
\]

Likewise, an ordinary bound \(b_k\) implies

\[
T\le\left\lfloor
\frac{\binom nk b_k}{\binom{n-3}{k-3}}
\right\rfloor.
\]

The scan uses every earlier restriction size, the literature inputs through thirteen labels, and the local full bounds

\[
(U_1,\ldots,U_9)=(0,1,5,11,22,40,62,93,135).
\]

For each integer \(0\le A\le\binom n2\), it takes the minimum of the ordinary bound, \(\binom n3-s_n(A)\), and every inherited upper bound on \(T\). It then maximizes \(A+2T\) over those allowed count pairs. After thirteen labels the ordinary bound is obtained entirely by restriction averaging; in this range its value also equals the repeated one-vertex recurrence \(b_n=\lfloor n b_{n-1}/(n-3)\rfloor\).

## Exact result

The result of [finite_bound_transfer.py](finite_bound_transfer.py) is retained in [finite-bound-transfer-result.json](finite-bound-transfer-result.json). The last column is the smallest integer score \(W\) that would satisfy \(27W>5n^3\).

| Label count | Ordinary \(T\) bound | Full \(W\) bound | Full \(K\) bound | First counterexample \(W\) |
| ---: | ---: | ---: | ---: | ---: |
| 10 | 75 | 185 | 555 | 186 |
| 11 | 102 | 247 | 741 | 247 |
| 12 | 136 | 323 | 969 | 321 |
| 13 | 174 | 408 | 1224 | 407 |
| 14 | 221 | 512 | 1536 | 509 |
| 15 | 276 | 632 | 1896 | 626 |
| 16 | 339 | 770 | 2310 | 759 |
| 17 | 411 | 926 | 2778 | 910 |
| 18 | 493 | 1102 | 3306 | 1081 |
| 19 | 585 | 1300 | 3900 | 1271 |
| 20 | 688 | 1520 | 4560 | 1482 |

Only the ten-label row excludes a strict improvement. For all eleven rows, adding the inherited full-template inequalities does not improve the optimum obtained from the ordinary bound and the convex star inequality alone. This is a statement about the displayed relaxation, not a claim that stronger combinatorial deductions from the same finite results are impossible.

## Eleven-label branch

The scan leaves exactly one integer count pair capable of beating \(5/9\) at eleven uniform labels:

\[
A=43,\qquad T=102,\qquad W=247,\qquad K=741.
\]

For that pair,

\[
s_{11}(43)=63=\binom{11}{3}-102.
\]

Equality therefore forces ten outgoing degrees equal to four and one equal to three. There are exactly 63 outgoing two-stars and exactly 63 absent distinct triples. Since different two-stars correspond to different triples, every absent distinct triple must arise from an outgoing two-star. These are necessary conditions for a counterexample branch; the count scan neither constructs such a template nor proves it impossible.

## Reproduction

Run from the repository root:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/weighted-template-review-pycache uv run --no-project research/weighted-template-counterexample/work/finite_bound_transfer.py --max-n 20 --output research/weighted-template-counterexample/work/finite-bound-transfer-result.json
```

The program uses exact Python integers and fractions, with no solver or third-party Python dependency. It independently checks the convex star minimum by dynamic programming over bounded degree vectors for every degree sum used in the scan: 1,221 checks through twenty labels. The JSON records the source premise, local seed bounds, script hash, all resulting upper bounds, maximizing count pairs, and the surviving eleven-label branch. The scan verifies the transfer arithmetic; it does not reprove the external ordinary finite theorem.
