# Independent five-label review

## Outcome

The five-label classification and every associated weight certificate passed independent review. No counterexample or material gap was found. Together with the previously reviewed four-label and weighted tournament theorems, the evidence establishes that every admissible template with at most five positive-weight labels has density at most \(5/9\), for arbitrary nonnegative real weights. A counterexample therefore requires at least six positive-weight labels and an unoriented pair among them.

This is a mathematical argument with exhaustive exact computations and a separately implemented verifier. It is not a machine-checked formal proof and does not resolve the unrestricted Turán conjecture.

The review read [ENTRY.md](../ENTRY.md) in full and examined [the classifier](maximal_template.py), [its classification](five-label-class.json), [the bound generator](five-label-bound.py), [the bound record](five-label-bound-result.json), and [the proof](five-label-bound.md). The independent implementation is [five_label_review.py](five_label_review.py). It imports no code from either primary implementation.

## Classification completeness

The primary classifier's reduction is valid. A pair has three possible states: either directed repeated edge, or neither. For a fixed pair state, the distinct-edge set must avoid every outgoing two-arc fan and every ordinary tetrahedron. The recursive maximal-distinct-set routine covers every legal maximal subset: a violating quadruple forces deletion of at least one of its four triples, and inclusion filtering removes only nonmaximal candidates. Its separate enumeration of every allowed-mask/submask pair checks that recursion over its complete finite domain.

A template whose distinct part is maximal for its pair state is fully maximal exactly when both possible arcs on each missing pair are blocked. Since the opposite arc is absent, adding such an arc creates a violation precisely when an existing arc from the same source and an existing distinct triple form the displayed fan. Thus the primary maximality test omits no additional constraint.

The independent classification proceeds in the opposite order and uses ordinary-vertex clauses instead of the primary maximal-distinct recursion.

1. Put two ordinary vertices in each of five labels. Project all their four-vertex sets to template edge requirements. Discard cases containing a forbidden constant triple. This gives all 45 nontrivial clauses: 10 of type `aabb`, 30 of type `aabc`, and 5 of type `abcd`.
2. Enumerate all \(2^{10}=1024\) distinct-edge sets. Exactly 768 avoid the five distinct-label tetrahedra.
3. For each such distinct-edge set, the active repeated-edge constraints are pairwise incompatibilities on the 20 repeated-edge positions. Enumerate every maximal compatible arc set as a maximal clique in the complementary graph, using the standard pivot recursion with explicit possible and excluded vertex sets.
4. Keep a candidate exactly when every omitted distinct edge creates one of the ordinary-vertex clauses. Maximality of its arc set already blocks every omitted repeated edge. Literal clause checking confirms legality of every retained candidate.
5. Expand all stored representatives under all 120 label permutations, check each canonical mask and orbit size, check that the orbits are disjoint, and compare their union with the independently generated maximal set.

The independent route examines 220,073 maximal compatible-arc candidates and produces exactly 27,589 maximal labeled templates. These are exactly the union of the 254 stored orbits. Its intermediate candidate count differs from the primary route's 375,054 maximal-distinct candidates because the enumeration order is different; the final sets agree, not just their counts.

Every maximal template occurs in this procedure: its distinct set is among the 768 choices, and its arc set must be maximal compatible for that distinct set, since otherwise a repeated edge could be added. The final test is the remaining full maximality condition. Every nonmaximal legal template can be extended to a maximal one, and adding edges cannot decrease its density at fixed nonnegative weights. This supplies the required completeness bridge from the finite classification to all five-label templates.

## Weight certificate

All 254 masks have exactly one certificate, with no missing or extra mask. The independent checker confirms these class and orbit counts:

| Method | Class count | Labeled template count |
| --- | ---: | ---: |
| Convex merge | 45 | 3,085 |
| Full minimum subtraction | 88 | 10,480 |
| Subset minimum subtraction | 109 | 13,000 |
| Complete pair orientation | 12 | 1,024 |
| Total | 254 | 27,589 |

The merge certificates forbid both repeated edges between the chosen pair, so redistribution at fixed total has no cubic term. The independent checker computes its quadratic coefficient by evaluating the density at positive and negative algebraic directions. Every coefficient multiplying another nonnegative weight is nonnegative. Convexity therefore moves the maximum to a boundary covered by the four-label theorem. All 12 tournament certificates have exactly one repeated edge on every pair and satisfy the already reviewed arbitrary-weight tournament theorem.

For subtraction, let \(v\) be the fixed indicator of a nonempty subset and put \(r=\min_{i:v_i=1}w_i\), \(x=w-rv\). Then \(r\ge0\), \(x\ge0\), and at least one selected coordinate \(x_k\) vanishes. Thus the homogeneous deficit \(D(x)\) is nonnegative by the four-label theorem. This remains valid if \(r=0\), if several selected coordinates attain the minimum, or if the residual weights do not sum to one.

Each certificate includes exactly one remainder for every selected minimizing label. There are 103 three-label subsets and six two-label subsets among the subset certificates. Every possible weight vector therefore falls under an already verified remainder case. Copositivity of that remainder implies \(D(w)\ge D(x)\ge0\).

The primary implementation expands the substituted cubic. The independent verifier instead constructs the remainder through direct arithmetic evaluation of \(D\) and its directional derivative. The coefficient of \(r^2\) is \(D(v)\), the coefficient of \(rx_i\) is \(\partial_iD(v)\), and the remaining quadratic coefficients come from polarizing the function \(x\mapsto\nabla D(x)\cdot v\). This gives an independent construction of the stored twice-symmetric matrix. All 761 stored matrices agree entry for entry, including their coordinate ordering and factor of two.

## Copositivity and singular face

The primary bordered-system criterion is correct. At a negative simplex minimum of least support, stationarity gives \(Ay=\lambda\mathbf1\), \(\mathbf1^{\mathsf T}y=1\), and \(\lambda<0\). A null vector \((h,\mu)\) of its bordered system satisfies \(Ah=\mu\mathbf1\) and \(\mathbf1^{\mathsf T}h=0\). Symmetry gives \(\mu=y^{\mathsf T}Ah=(Ay)^{\mathsf T}h=0\). Hence \(Ah=0\), and moving along \(h\) to the boundary preserves the value while reducing support. This contradicts minimal support. Skipping a singular bordered system therefore loses no possible negative minimum. No generic-position or nonsingularity assumption on the original matrix is required.

The independent checker uses a different complete criterion, involving only principal matrices and determinants:

> A symmetric matrix is not copositive if and only if some nonsingular principal submatrix \(A\) has a strictly positive solution to \(Az=-\mathbf1\).

For the forward implication, take a negative minimum of least support as above. If \(A\) were singular, choose \(0\ne h\in\ker A\). Then \(0=(Ay)^{\mathsf T}h=\lambda\mathbf1^{\mathsf T}h\), so \(\mathbf1^{\mathsf T}h=0\), because \(\lambda<0\). Moving along this null direction again contradicts minimal support. Thus \(A\) is nonsingular and \(z=-y/\lambda>0\) solves \(Az=-\mathbf1\). Conversely, any such solution gives \(z^{\mathsf T}Az=-\sum_i z_i<0\).

The independent verifier checks all nonempty principal subsets and uses integer Bareiss determinants with exact Cramer ratios. It does not call the primary bordered solver, its rational elimination routine, or its copositivity routine. Across the 659 distinct matrices, it checks 20,429 principal faces: 3,020 are singular and 17,409 nonsingular. No strictly positive solution to \(Az=-\mathbf1\) occurs. Thus every stored matrix is independently proved copositive, irrespective of the primary certificate's selected method.

The primary method annotations also check out: 623 remainders have a supplied positive semidefinite part with an entrywise nonnegative difference, 30 are positive semidefinite, 17 are entrywise nonnegative, and 91 use face stationarity. Positive semidefiniteness was independently checked through all principal minors, rather than the primary Schur-complement implementation.

Five adversarial fixtures validate the independent copositivity checker, including a negative example with a singular full matrix whose negative minimum occurs only on a three-coordinate proper face. Seven determinant fixtures compare Bareiss elimination with direct signed permutation expansion, including nonsymmetric matrices, a zero initial pivot, and singular matrices. These fixtures test the implementation; the least-support argument supplies the proof that the finite criterion is complete.

## Reproduction and version

From the repository root:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-review-uv uv run --no-project python research/weighted-template-counterexample/work/five_label_review.py
```

The optional `--part classification` and `--part certificate` arguments run either independent part separately. The implementation uses only the Python standard library and one process. The initial review ran each part with a 120-second process alarm; both completed well within that limit. Output includes exact counts and input hashes. Elapsed time is observational and has no role in the proof.

The reviewed input hashes are:

* `five-label-class.json`: `236f8b2f706332f21e717d1aa01c0bf1b7f34b9b180d85c945ae05e03857b97a`.
* `five-label-bound-result.json`: `35b244e66a069bd65f8552718cbaa87c2fa04a4ff3625fd079ec704b72580e31`.

The four-label theorem and weighted tournament theorem remain explicit analytic dependencies. They were independently reviewed in [the preceding review](review.md). The new result covers arbitrary weights on support of size at most five; it does not bound templates with larger positive support or establish the full conjecture.
