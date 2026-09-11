# Exact template foundation

## Status

The acceptance criterion below is a sufficient certificate for the requested ordinary Turán-density counterexample. The stored three-class template attains exactly \(5/9\), so it is a calibration object and does not solve the research problem.

## Representation

A certificate is a JSON object with `weights`, a nonempty list of nonnegative integers of positive sum, and `edges`, a list of distinct sorted triples of zero-based labels. An edge can have three distinct labels or exactly two equal labels. A triple with all labels equal is forbidden. Additional metadata, such as `name`, has no mathematical effect.

The checker rejects malformed integers, negative weights, out-of-range labels, duplicate edges and unsorted edges. It checks all four-label multisets even when some weights vanish; consequently its certificate predicate is the full template predicate in the input statement. A candidate can instead discard zero-weight labels before submission, provided the resulting complete object is checked again.

## Legality

For each sorted multiset \(q=(q_0,q_1,q_2,q_3)\), inspect all four triples obtained by deleting one position. All four being present is a violation. Repeated identical subtriples still represent different triples of ordinary vertices in a blow-up, so they cannot be ignored.

There are \(\binom{m+3}{4}\) multisets. The `aaaa` and `aaab` cases are automatically legal because `aaa` is absent. The remaining cases have the following equivalent reduced description, useful for search but not used by the reception checker.

* Write \(a\to b\) for `aab`. The `aabb` condition forbids opposite arcs.
* A distinct triple `abc` cannot coexist with both \(a\to b\) and \(a\to c\), or either analogous pair from \(b\) or \(c\). These are precisely the `aabc` conditions.
* Among each four distinct labels, at least one distinct triple must be absent.

These exhaust the multiplicity partitions of four, which proves the equivalence without an assumption on the weights.

## Density and ordinary blow-up

Set \(Q=\sum_i z_i>0\) and

\[
K=6\sum_{abc\in E\text{ distinct}}z_az_bz_c+3\sum_{aab\in E}z_a^2z_b,
\qquad L=\sum_{aab\in E}z_az_b.
\]

For a positive integer \(t\), create \(tz_i\) ordinary vertices of label \(i\), and include each set of three distinct ordinary vertices exactly when its label multiset belongs to the template. This produces a simple three-uniform hypergraph. A tetrahedron would give a violating four-label multiset, so the full check excludes all tetrahedra for every \(t\).

Direct counting gives

\[
|E(H_t)|=t^3\sum_{abc\in E\text{ distinct}}z_az_bz_c+\sum_{aab\in E}\binom{tz_a}{2}tz_b
=\frac{Kt^3-3Lt^2}{6}.
\]

Hence, for \(tQ\ge3\),

\[
\frac{|E(H_t)|}{\binom{tQ}{3}}=\frac{Kt^3-3Lt^2}{(tQ)(tQ-1)(tQ-2)}\longrightarrow\frac K{Q^3}.
\]

The exact success test is therefore legality together with \(9K-5Q^3>0\). No floating-point evaluation enters it. A family on all sufficiently large orders can also be obtained by taking \(t=\lfloor n/Q\rfloor\) and adding fewer than \(Q\) isolated vertices; this preserves legality and the same limiting density.

## Completeness with unbounded size

Allowing arbitrary finite template size loses no possible strict ordinary-density refutation. Indeed, if a family of ordinary tetrahedron-free hypergraphs has limiting density greater than \(5/9\), then a sufficiently large member \(H\) on \(n\) vertices satisfies

\[
\frac{6|E(H)|}{n^3}=\frac{|E(H)|}{\binom n3}\left(1-\frac1n\right)\left(1-\frac2n\right)>\frac59.
\]

Take one unit-weight template label per vertex and include only the distinct-label edges of \(H\). Every repeated-label quadruple has an absent repeated-label face; every distinct-label quadruple is legal because \(H\) is tetrahedron-free. Thus this is an exact finite certificate with \(Q=n\) and \(K=6|E(H)|\). Together with the blow-up implication, this proves equivalence when all finite sizes are permitted. It gives no upper bound on the needed size or denominator, so each bounded search remains a restricted route. Repeated-label edges offer a compact representation rather than a necessary ingredient for logical completeness.

## Calibration and semantic verification

The cyclic baseline has weights \((1,1,1)\) and edges `001`, `112`, `022`, `012`. Every pair has at most one directed repeated edge, no label has two outgoing arcs, and there are no four distinct labels. It is legal, \(Q=3\), \(K=15\), \(L=3\), and \(K/Q^3=5/9\).

Its finite blow-up has \((5t^3-3t^2)/2\) edges on \(3t\) vertices. At \(t=1\), its finite density is 1 even though its limiting density is only \(5/9\). This checks the crucial distinction between finite edge density and an asymptotic counterexample.

`check_template.py` compares direct four-multiset legality against an independent reduced checker on all 128 edge sets with three labels. It also explicitly expands each to six ordinary vertices, checks every ordinary quadruple, and computes the weighted score independently by ordered label draws. Adversarial fixtures cover `aabb`, all three placements of the repeated label in `aabc`, and `abcd`; additional fixtures reject malformed certificates and exercise arbitrary-precision arithmetic. These checks support the implementation; the counting argument above supplies the mathematical bridge.
