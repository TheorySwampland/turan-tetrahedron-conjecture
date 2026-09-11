# Sparse missing-pair reduction

The later [weighted matching-template theorem](matching-theorem.md) now excludes every missing matching for arbitrary support and real weights, with a self-contained proof and equality criterion. This note retains the original reductions and the earlier state of the search; its adjacent-pair formula remains relevant beyond that theorem.

## Scope

This note studies a legal weighted template through its repeated-edge orientation \(D\): an arc \(i\to j\) means that \(iij\) is present. A missing pair has neither orientation. The distinct-edge set \(H\) must be contained in the eligible set \(\mathcal B(D)\) defined in [the structural note](structure.md), with one deletion from every eligible tetrahedron.

One missing pair is excluded for arbitrary support and real weights by an application of a published theorem. For a missing matching, or exactly two adjacent missing pairs, the optimal deletion problem has the explicit formula proved below. These latter formulas do not establish an upper bound of \(5/9\); they make two remaining search classes substantially easier to investigate. No novelty claim is made for the structural deductions.

## Saturated density identity

Let \(M\) be the graph of missing pairs, write \(d_i=\sum_{i\to j}w_j\), and assume \(\sum_i w_i=1\). The formal density obtained by keeping all eligible triples is

\[
F_{\mathcal B}=1-\sum_iw_i^3-3\sum_iw_i d_i^2
-3\sum_{ij\in M}w_iw_j(w_i+w_j).
\]

This identity remains algebraically valid when saturation is illegal. The feasible optimum then subtracts the minimum deletion cost.

To derive it, start with all distinct-label mass \(1-3\sum_iw_i^2+2\sum_iw_i^3\). An ineligible triple has a unique source sending two arcs, so its contribution is counted exactly by

\[
3\sum_iw_i\left(d_i^2-\sum_{i\to j}w_j^2\right).
\]

Add the repeated-edge mass \(3\sum_{i\to j}w_i^2w_j\). The combined arc sums run over every unordered pair except \(M\), giving the formula.

## One missing pair

**Proposition.** A legal weighted template with at most one missing pair among its positive-weight labels has density at most \(5/9\), with no bound on the number of labels or denominator.

The no-missing-pair case already has a self-contained proof in [the structural note](structure.md). Suppose the sole missing pair is \(ab\). Every four distinct labels induce at least five arcs. Their outdegrees cannot all be at most one, so every eligible triple can be added legally.

The external ingredient is Razborov's Theorem 2.3(a), which bounds the Fon-der-Flaass hypergraph density below by \(4/9\) when its source is induced-directed-four-cycle-free and has a complete multipartite underlying graph. The construction places an edge on a triple when its source has an isolated vertex or a vertex of outdegree two. See [Razborov, *On the Fon-der-Flaass Interpretation of Extremal Examples for Turán's (3,4)-problem*, arXiv:1008.4707, Theorem 2.3(a) and the definition preceding Fact 2](https://arxiv.org/pdf/1008.4707).

Here is the transfer to this template, including repeated labels. For rational weights, form the ordinary oriented blow-up of \(D\), with independent classes of proportional sizes. Its underlying graph is complete multipartite: combine the classes \(a,b\) into one part, and take each other class as a part. It has no induced directed four-cycle. Such a cycle cannot repeat a label because vertices of the same label have identical directed neighborhoods, whereas opposite vertices in a directed four-cycle do not; four distinct labels have at least five underlying edges.

The complement of the Fon-der-Flaass hypergraph is precisely the saturated template blow-up. Three vertices of one label are isolated in the source and give no complement edge. For the pattern \(iij\), an arc \(i\to j\) gives two arcs toward the singleton and therefore a complement edge; the reverse arc gives a source of outdegree two, while a missing pair gives isolated vertices. For three distinct labels, the underlying graph has at least two edges, so there is no isolated vertex, and complement membership is exactly eligibility. The published density bound therefore gives limiting complement density at most \(5/9\). Approximation by rational weights and continuity extend this to all nonnegative real weights.

Adding a missing orientation is not a density-monotone proof of this proposition. For example, writing \(x=w_a,y=w_b\), completing \(a\to b\) changes the saturated density by

\[
F_{a\to b}-F_{\mathcal B}
=3xy\left(x-2\sum_{a\to k}w_k\right).
\]

It gains the repeated edge but loses each formerly eligible triple \(abk\) with \(a\to k\). The sign may be negative in both possible completion directions. Similarly, varying \(w_a+w_b\) at fixed sum gives a negative quadratic coefficient for each directed path \(a\to k\to b\) or \(b\to k\to a\); convex weight merging is not automatic.

## Missing matching

Suppose \(M\) is a matching, allowing unmatched labels. A four-set has an eligible tetrahedron exactly when its arcs all have outdegree at most one. At least two pairs must therefore be missing. For a matching this means that the four labels are the endpoints of two missing pairs. Their underlying graph is a four-cycle, and all outdegrees are one exactly when it is a directed four-cycle.

Let \(\mathcal C\) be these conflicting four-sets. Distinct members of \(\mathcal C\) share at most two labels, because each is the union of two parts of the matching. In particular their four possible deleted triples are disjoint. Every conflict can be repaired independently, so the exact optimum over \(H\), at fixed orientation and weights, is

\[
\boxed{\quad
F_{\max}=F_{\mathcal B}
-6\sum_{Q\in\mathcal C}\min_{v\in Q}\prod_{u\in Q\setminus\{v\}}w_u.
\quad}
\]

If the singleton and pair parts have total weights \(s_P\), the saturated identity also simplifies to

\[
F_{\mathcal B}=1-\sum_Ps_P^3-3\sum_iw_id_i^2.
\]

Indeed, each pair part replaces \(w_a^3+w_b^3+3w_aw_b(w_a+w_b)\) by \((w_a+w_b)^3\). When \(\mathcal C\) is empty, the preceding Fon-der-Flaass transfer applies verbatim and excludes a density improvement. When \(\mathcal C\) is nonempty, its source violates the hypothesis of the published theorem; deleting a cheapest triple per cycle makes the template legal but does not restore that source hypothesis. The formula isolates this unresolved case instead of applying the theorem to it.

### Part-moment exclusion

**Proposition.** A template whose missing graph is a matching has density at most \(5/9\) if at most one singleton or pair part has mass greater than \(1/3\). The same bound holds if two parts have mass greater than \(1/3\) and all arcs between these two parts point in one direction. These assertions do not require the absence of directed four-cycles.

Set

\[
q=\sum_Ps_P^2,\qquad r=\sum_Ps_P^3,\qquad
\mu=\sum_iw_id_i=\frac{1-q}{2},\qquad
U=1-F_{\mathcal B}=r+3\sum_iw_id_i^2.
\]

For \(q\le1/3\), Cauchy–Schwarz and \(r\ge q^2\) give

\[
U\ge q^2+\frac34(1-q)^2\ge\frac49.
\]

If \(q>1/3\) and at most one part mass exceeds \(1/3\), the elementary moment lemma proved in [the weighted tournament argument](structure.md) gives \(q-r\le2/9\). Thus

\[
U-\frac49\ge
\left(r-q+\frac29\right)+\frac34\left(q-\frac13\right)^2>0.
\]

For the remaining stated case, let the two heavy part masses be \(a,b>1/3\), with all arcs directed from the first part to the second. The first part's mean score

\[
\bar d_A=\frac1a\sum_{i\in A}w_id_i
\]

is at least \(b\). Conditional Jensen, applied within \(A\) and its complement, gives

\[
\sum_iw_id_i^2\ge a\bar d_A^2+
\frac{(\mu-a\bar d_A)^2}{1-a}
\ge ab^2+\frac{(\mu-ab)^2}{1-a}.
\]

The middle expression is increasing in \(\bar d_A\ge b>1/3>\mu\), since the case \(q\le1/3\) has already been handled. No assumption that labels inside a part have equal scores is needed.

Put \(c=1-a-b\), \(\delta=c^2-\sum_{P\ne A,B}s_P^2\), and \(\varepsilon=c^3-\sum_{P\ne A,B}s_P^3\). The same moment expansion as in the tournament proof gives \(\varepsilon\le(3/2)c\delta\). Consequently the conditional Jensen lower bound is at least

\[
H=a^3+b^3+c^3+3ab^2+\frac{3c^2(a+b)^2}{1-a}.
\]

The difference before this final simplification is

\[
-\varepsilon+\frac{3c(a+b)\delta}{1-a}
+\frac{3\delta^2}{4(1-a)}\ge0.
\]

Finally, with \(a=1/3+x,b=1/3+y\), the exact identity from the tournament proof is

\[
(1-a)(H-4/9)
=3(x+y)^4+3x^3y+y^2(1+3x+2y)>0.
\]

Thus \(F_{\mathcal B}<5/9\), and deleting triples can only lower it. This completes the extension to part masses. More generally, the same proof works whenever the weighted mean score of one heavy part is at least the other heavy part's mass, even if some cross directions differ.

After zero-weight labels are removed, any possible matching counterexample must therefore have two parts of mass greater than \(1/3\), mixed arc directions between these heavy parts, and at least one induced directed four-cycle somewhere in the orientation. The cycle need not involve the heavy parts. These necessary conditions substantially narrow this class but do not prove it empty.

## Two adjacent missing pairs

Now suppose the missing graph consists exactly of \(ab,ac\), and write \(x=w_a,y=w_b,z=w_c\). Define

\[
S=\{d\notin\{a,b,c\}:a\to d\text{ and }D[\{b,c,d\}]\text{ is a directed three-cycle}\},
\qquad T=\sum_{d\in S}w_d.
\]

Every conflicting four-set must contain both missing pairs, hence is \(abcd\). Its four underlying edges force all four outdegrees to equal one. Since \(a\) has only the neighbor \(d\) inside the set, this is equivalent to \(a\to d\) and a directed cycle on \(b,c,d\). Thus the conflicting four-sets are exactly those indexed by \(S\).

All their deletion clauses share the single triple \(abc\). Apart from this common triple, the clause for \(d\) consists of \(abd,acd,bcd\); these triples occur in no other clause. One can delete \(abc\), at cost \(6xyz\), or retain it and independently pay \(6w_d\min(xy,xz,yz)\) for every \(d\in S\). Consequently,

\[
\boxed{\quad
F_{\max}=F_{\mathcal B}-6\min\bigl(xyz,\;\min(xy,xz,yz)T\bigr).
\quad}
\]

All formulas permit zero weights. When \(xyz>0\), retaining \(abc\) is weakly preferable exactly when \(T\le\max(x,y,z)\). This is a simple threshold between two exact branches; it is not a numerical approximation.

The triple \(abc\) contains the isolated source vertex \(a\). It is therefore the first extra eligible triple introduced by this missing pattern beyond the complement of the Fon-der-Flaass construction. Its possible gain is \(6xyz\), while the conflicts above describe precisely the accompanying tetrahedron repair cost. The underlying graph is not complete multipartite, so the one-pair exclusion does not apply.

## Verification

[missing_pair_search.py](missing_pair_search.py) constructs both classes from pair orientations, selects a minimum-cost deletion set by the proved formula, and uses integer arithmetic for every score and candidate comparison. Its persistent self-check exhausts all 544 orientations for the adjacent-pair and matching patterns on four and five labels. At uniform and seeded nonuniform integer weights, including zero weights, it brute-forces all eligible edge subsets and verifies the optimal cover, the saturated identity, and the emitted template against the independent full-multiset checker. There are 1,088 weight cases and 59,304 enumerated eligible-subgraph masks, counting each weight case separately; see [missing_pair_check.json](missing_pair_check.json).

An independent review reconstructed both conflict classifications, both deletion formulas, and the part-moment proof transfer. A separate temporary implementation checked the full four-label-multiset predicate for all 12,832 orientations in the two classes on four, five, and six labels, with no discrepancy. The committed self-check is the reproducible computation; the broader independent run is supplementary review evidence.

Run the persistent verification from the repository root:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache uv run --no-project research/weighted-template-counterexample/work/missing_pair_search.py --self-check --output research/weighted-template-counterexample/work/missing_pair_check.json
```

The same script alternates exact cover selection with the existing integer pair-coordinate weight ascent. Such ascent is local. Visiting every orientation does not certify every weight vector, and the search output explicitly records this limitation.

## Search result

At denominator 360 and seed 181813, four runs visited all orientations on six labels in the two classes, alternating uniform and seeded random initial weights. The runs also varied whether individual weights could vanish.

| Missing graph | Orientations per run | Minimum integer weight | Best exact density | CPU seconds | Result |
| --- | ---: | ---: | --- | ---: | --- |
| Two adjacent pairs | 8,192 | 0 | \(5/9\) | 13.6 | [Full result](missing_pair_adjacent6.json) |
| Two adjacent pairs | 8,192 | 1 | \(1437601/2592000<5/9\) | 15.3 | [Full result](missing_pair_adjacent6_positive.json) |
| Perfect matching | 4,096 | 0 | \(5/9\) | 7.9 | [Full result](missing_pair_matching6.json) |
| Perfect matching | 4,096 | 1 | \(5/9\) | 7.4 | [Full result](missing_pair_matching6_positive.json) |

The unrestricted adjacent-pair incumbent loses some labels; the positive-weight matching incumbent is the ordinary three-class construction with every class split into two equal labels. No run improved the exact threshold. Only the orientations and fixed-weight cover selection were exhaustive; the weight ascent remained local.

Reproduce the first run with:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache uv run --no-project research/weighted-template-counterexample/work/missing_pair_search.py --kind adjacent --m 6 --samples 8192 --output research/weighted-template-counterexample/work/missing_pair_adjacent6.json
```

For the matching run, select the matching kind and 4,096 samples; adding the minimum-weight argument with value 1 gives the corresponding positive-weight run. All arguments and integer incumbents are stored in the linked result files.

The analytic exclusion covers at most one missing pair and the stated matching subclasses. The other class reductions and local searches leave the full counterexample question open.
