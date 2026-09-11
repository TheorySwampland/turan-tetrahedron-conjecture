# Eleven-label saturated branch

The only eleven-label branch surviving the previous integer relaxation is impossible. An orientation-only SAT encoding with safe degree-preserving symmetry is UNSAT, and its retained proof passes an independent DRAT-trim replay. Combined with the ordinary finite bound \(\operatorname{ex}_3(11,K_4^{(3)})\leq102\) recorded in [the finite-bound transfer](finite-bound-transfer.md), this proves \(K\leq738\) for every full uniform eleven-label template. Cloning extends the prior exclusion to every primitive denominator \(Q\leq11\). No counterexample was found.

The ordinary finite bound is an explicit literature dependency. The native certificate itself establishes the impossibility of the specified saturated degree profile, without a missing-graph restriction or additional indegree constraint. The [independent review](eleven-label-review.md) separates the encoding, proof replay, and transfer argument.

## Complete branch reduction

For eleven unit-weight labels, let \(A\) be the number of repeated-label edges, \(T\) the number of distinct-label edges, and \(W=K/3=A+2T\). The strict counterexample threshold is \(W\geq247\). The literature input \(T\leq102\) gives

\[
W\leq A+204.
\]

Write \(d_i^+\) for the outdegrees of the partial pair orientation. Anti-reciprocity ensures that a distinct triple has at most one vertex sending arcs to both other vertices. Thus the outgoing two-stars count different ineligible triples, and

\[
T\leq165-S,\qquad S=\sum_i\binom{d_i^+}{2}.
\]

For every integer \(d\),

\[
\binom d2-(3d-6)=\frac{(d-3)(d-4)}2\geq0.
\]

Consequently \(S\geq3A-66\), and

\[
W\leq A+2(165-S)\leq462-5A.
\]

If \(W\geq247\), the two bounds force \(A\geq43\) and \(A\leq43\), respectively. Therefore

\[
A=43,\qquad T=102,\qquad W=247,\qquad K=741.
\]

All inequalities are equalities. Every degree is either three or four, and the degree sum forces ten fours and one three. Moreover \(S=63\) and \(T=165-S=102\), so every eligible distinct triple must be present. This is the saturated branch encoded below. Its exact counterexample margin would be \(9\cdot741-5\cdot11^3=14\).

## Orientation-only encoding

[eleven_label_solver.py](eleven_label_solver.py) uses one variable \(x_{ab}\) for every ordered pair of different labels. The clause \(\neg x_{ab}\lor\neg x_{ba}\) forbids opposite arcs. For each row, negative clauses on every \((d_a+1)\)-subset and positive clauses on every \((n-d_a)\)-subset enforce exactly \(d_a\) outgoing arcs.

For each center \(a\) and unordered leaf pair \(\{b,c\}\), a star variable \(y_{a;bc}\) is defined by the three clauses expressing

\[
y_{a;bc}\longleftrightarrow(x_{ab}\land x_{ac}).
\]

For each four-label set, the encoding requires at least one of its twelve outgoing two-stars. This is exactly the condition that at least one of its four triples is ineligible. It therefore excludes every ordinary tetrahedron in the saturated eligible-triple set. Together with anti-reciprocity, it also gives full repeated-label legality by the [directed representation](structure.md).

The unsymmetrized eleven-label formula has 110 arc variables, 495 star variables, and 5,845 clauses. It contains no weighted score totalizer. Optional lexicographic constraints compare the full arc vector with its image under each transposition of equal-degree vertices. Every orbit has a least vector, so these clauses preserve existence. They permute the ten degree-four labels and fix the degree-three label. The certified formula has 2,315 variables and 10,975 clauses.

Any SAT model is decoded by including all repeated-label arcs and all eligible distinct triples. The independent reception checker then checks every four-label multiset and the exact integer score. The SAT model itself cannot substitute for that acceptance check.

## Computation

Four calibration instances preceded the eleven-label runs:

| Degree profile | Symmetry | Result | Received \(K\) |
| --- | --- | --- | --- |
| \((1,1,1)\) | No | SAT | 15 |
| \((2,1,1,1)\) | No | SAT | 33 |
| \((1,1,1,1)\) | No | UNSAT, checked proof | — |
| \((2,2,1,1,2)\) | Yes | SAT | 66 |

The [unsymmetrized eleven-label run](eleven-label/eleven-no-sym.json) was terminated when its raw proof reached the 100 MB cap, after 36.84 CPU seconds. Its status is UNKNOWN, and its incomplete proof is not retained. The exact input and log remain available.

The [symmetrized eleven-label run](eleven-label/eleven-sym.json) returned UNSAT in 2.19 solver CPU seconds. DRAT-trim verified and trimmed the proof in 1.82 CPU seconds. The retained compressed proof is 1,262,708 bytes. An independent reviewer regenerated the exact CNF, checked its SHA-256 and the decompressed proof SHA-256, and reran DRAT-trim on that retained proof successfully.

The preserved producer source SHA-256 is `257c2a7636d0b6eb601ea1d26844c627fe93e96f495a9d14cc8b589c652854a8`, matching every run record. No changes to the previous committed exact solver were needed. The native tools remain CaDiCaL 3.0.1 and DRAT-trim commit `2e3b2dc0ecf938addbd779d42877b6ed69d9a985`; Python uses only the standard library.

## Consequence and limitation

The impossible branch was the only way for a full eleven-label template to have \(W\geq247\). Hence \(K\leq738\), with exact target margin at most \(-13\). This bound is not asserted to be sharp: the [cyclic baseline](eleven-label/baseline.json) has \(K=732\).

Replacing integer masses by unit-weight clones preserves full template legality and \(K\), as proved in [the enumeration note](enumeration.md). Combined with the previous bounds through denominator ten, this excludes every primitive denominator at most eleven. Arbitrary weights with larger denominator remain outside this exclusion.

The separately developed [missing-graph classification](eleven-label-structure.md) is a structural side result. It was not used by this UNSAT formula, and no fixed-shape solver branch was run.

## Reproduction

From the repository root:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv \
PYTHONPYCACHEPREFIX=/private/tmp/weighted-template-pycache \
uv run --no-project python research/weighted-template-counterexample/work/eleven_label_solver.py \
    --degrees 4,4,4,4,4,4,4,4,4,4,3 --symmetry \
    --prefix research/weighted-template-counterexample/work/eleven-label/reproduction \
    --seconds 30 --checker-seconds 20
```

The result file records the exact CNF and proof hashes, commands, complete degree profile, resource use, and status. The [campaign manifest](eleven-label-result.json) inventories all six recorded runs. Independent replay and exhaustive calibration commands are documented in the [review](eleven-label-review.md).
