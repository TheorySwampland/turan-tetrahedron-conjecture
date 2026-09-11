# Sink substitution and its five-label base bound

## Scope

A label is a sink here when it has no outgoing repeated-edge arc. It may have incoming arcs and missing pairs. Unlike a general label, its class can contain an internal hypergraph without violating the repeated-label condition. This opens a recursive construction route that can have arbitrarily many final labels even when its base template is small.

**Theorem.** Every legal base with at most five labels and a designated sink set satisfies

\[
F(E,w)+\frac59\sum_{i\in I}w_i^3\le\frac59,
\qquad \sum_iw_i=1.
\]

All 658 marked isomorphism classes have independently checked continuous certificates. The [independent review](sink-template-review.md) also verified the substitution lemma, complete classification, and finite expansions. The calculation is separate from the ordinary five-label theorem, since its objective includes the internal-density bonus. No counterexample was found. In particular, the ordinary density obeys the quantitative gap \(F\le(5/9)(1-\sum_{i\in I}w_i^3)\), which is strict below \(5/9\) whenever a designated sink has positive weight.

## Substitution lemma

Let \(E\) be a legal finite weighted template and \(I\) a set of labels with no outgoing repeated edge. Replace each class \(i\in I\) by an internal \(K_4^{(3)}\)-free construction of limiting density \(d_i\), retaining the base template's external edges. The resulting limiting density is

\[
F(E,w)+\sum_{i\in I}d_iw_i^3.
\]

To verify legality, consider the multiplicities of four vertices among the original base classes. Four in one filled class are safe by the internal construction. For three in one class and one outside, a tetrahedron would require an internal edge and the repeated base edge \(iij\). An unfilled class has no internal edge, while a filled class is a sink and has no such outgoing edge. All other multiplicity patterns use only external edges, and a tetrahedron would contradict the full legality of the base template. This exhausts the possibilities, including four vertices that use repeated labels inside an internal finite template.

In particular, fill every designated sink with the balanced cyclic three-label template of density \(5/9\). Replace \(w_i\) by three weights \(w_i/3\), carry every external edge to its compatible new labels, and insert the internal directed cycle and distinct triple. This is a legal finite template on \(m+2|I|\) labels before zero weights are removed. Its density is exactly the augmented expression above. Rational base weights give rational expanded weights and a direct ordinary blow-up certificate. Thus a strict improvement of the augmented objective would already solve the counterexample task with one finite substitution.

Let \(s=\sum_{i\in I}w_i^3\). Repeating the same base inside all designated sinks gives the density recurrence

\[
d_{n+1}=F+s d_n.
\]

If \(s<1\), its limit is \(F/(1-s)\); exceeding \(5/9\) is equivalent to \(F+(5/9)s>5/9\). Infinite recursion is therefore unnecessary to witness a strict improvement in this route. If \(s=1\), exactly one positive base weight is one and that label is marked; then \(F=0\), the quotient is undefined, and recursion merely retains its terminal density.

The earlier [source audit](source-audit.md) already explains why outgoing repeated edges prevent arbitrary diagonal fillings. This lemma gives the precise permissible substitution and the objective tested here. It does not permit internal edges in a class having an outgoing repeated edge.

## Complete marked classification

For each \(1\le m\le5\) and \(1\le k\le m\), fix the designated sink set \(I=\{0,\ldots,k-1\}\). A pair of marked labels must be missing. A marked/unmarked pair is either missing or points toward the marked label. A pair of unmarked labels has the usual three states. The orientation count is consequently

\[
2^{k(m-k)}3^{\binom{m-k}{2}}.
\]

For each orientation, enumerate all maximal legal subsets of eligible distinct triples using tetrahedron-face deletion. Then discard a candidate if any further permitted repeated edge can be added. An arc sourced at a marked label is forbidden by the class definition and is excluded from this maximality test. Every legal marked base extends to a maximal one within the same marked family, and every addition increases or preserves the augmented objective at nonnegative weights.

Quotient by permutations preserving the marked set, of order \(k!(m-k)!\). The marked set is part of the object: the same edge set with different sink designations can have different augmented objectives and must not be identified arbitrarily.

| Base label count | Marked count | Maximal labeled base | Marked isomorphism class |
| --- | ---: | ---: | ---: |
| 1 through 4, all nonempty marked sets | | 140 | 42 |
| 5 | 1 | 7,741 | 351 |
| 5 | 2 | 2,067 | 192 |
| 5 | 3 | 518 | 59 |
| 5 | 4 | 130 | 12 |
| 5 | 5 | 35 | 2 |
| Total | | 10,631 | 658 |

The [classification record](sink-template-class.json) retains every representative mask and marked orbit size, with separate counts for all fifteen families. Masks use the lexicographic nonconstant sorted triples on that family's labels. Every representative passes the literal four-label-multiset check, and every permitted missing-edge addition fails it. The [producer](sink-template.py) retains its source hash in the record.

## Continuous certificate

Use the homogeneous augmented objective and deficit

\[
G(w)=9F(E,w)+5\sum_{i\in I}w_i^3,
\qquad D(w)=5\left(\sum_iw_i\right)^3-G(w).
\]

Proceed by induction on the base label count. Removing a zero-weight label gives a smaller marked family. If no designated sink remains, the ordinary [five-label theorem](five-label-bound.md) supplies the boundary bound; restrictions of a legal template remain legal. For a one-label template with its sole label marked, \(D=0\) identically. Thus the induction starts without assuming the augmented statement at the same dimension.

A convex-transfer certificate chooses labels \(i,j\) such that the directional second derivative of \(G\) along \(e_i-e_j\) has nonnegative coefficients as a linear polynomial in the weights. On every segment with \(w_i+w_j\) fixed, \(G\) is convex and attains a maximum at an endpoint. One label can therefore be removed without decreasing the objective. This test includes the added diagonal cubic terms; applying the ordinary template's merge test unchanged would not justify the augmented bound.

Otherwise choose a nonzero integer direction \(v\ge0\), put \(r=\min_{i:v_i>0}w_i/v_i\), and write \(w=x+rv\). Then \(x\ge0\) and some minimizing label \(j\) has \(x_j=0\). Cubic homogeneity gives

\[
D(x+rv)-D(x)
=\frac r2z^{\mathsf T}M_{v,j}z,
\qquad z=(r,(x_i)_{i\ne j}),
\]

where the matrix uses \(2D(v)\), the gradient at \(v\), and its Hessian. Every possible minimizing label is checked. Exact quadratic copositivity proves the remainder nonnegative. If \(\sum_i x_i>0\), normalize \(x\), apply the smaller-support induction, and use cubic homogeneity to obtain \(D(x)\ge0\). If \(x=0\), this holds directly from \(D(0)=0\).

The [compact bound record](sink-template-bound.json) stores one transfer pair or ray direction per class: 96 convex transfers and 562 rays, comprising 1,898 quadratic remainders. Every stored ray has only zero and one coordinates. Matrices are regenerated from the cubic, rather than duplicated in the record. The primary checker reuses the previously reviewed dimension-independent exact quadratic routine. Every class has a certificate, with no unresolved or unexamined mask. Independent direct expansion and a separate principal-face copositivity criterion passed all 1,579 distinct matrices.

## Recursive consequence

The augmented bound excludes every finite hierarchy assembled from these at-most-five-label bases by substituting only inside designated sink classes, whenever the terminal constructions have density at most \(5/9\). Indeed, induction up the hierarchy bounds each child's density by \(5/9\), then the augmented inequality bounds its parent. Any limiting density of such finite constructions is also at most \(5/9\).

This consequence allows different bases and weights at different nodes and places no bound on the total number of resulting labels. It restricts the permitted internal substitution at each node. It does not exclude general larger bases or the full counterexample problem.

## Resource and reproduction

Classification used 0.575 CPU seconds and about 29 MB of resident memory. All primary certificates used another 0.621 CPU seconds at a similar memory level, well below the local 60-CPU-second producer allowance. The complete independent audit used 1.365 CPU seconds and 42,057,728 bytes of peak memory. There was no numerical weight search, native solver, or incomplete certificate branch.

The independent checker reverses the classification order, expands the augmented cubic directly, and checks each distinct remainder on every nonempty principal face using exact determinant arithmetic. It also constructs 1,316 seeded finite sink substitutions, verifies their exact density numerators, and checks 533,726 four-label multisets. A negative control confirms that filling a nonsink can create a tetrahedron. These finite tests complement the universal substitution and certificate proofs.

Reproduce both phases in a fresh directory from the repository root:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project python research/weighted-template-counterexample/work/sink-template.py --phase classify --cpu-limit 15 --output-directory <fresh-output-directory>
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project python research/weighted-template-counterexample/work/sink-template.py --phase certify --cpu-limit 45 --output-directory <fresh-output-directory>
```

Compare mathematical records while allowing resource fields to differ. A resource cutoff must remain distinct from a failed ray and from a completed exclusion. The persistent primary records include source and classification hashes.
