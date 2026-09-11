# Exact solver review

Independent review of [exact_solver.py](exact_solver.py), read against the complete [entry](../ENTRY.md) and [statement](../input/statement.md), on 2026-09-11. The review script is [exact_solver_review.py](exact_solver_review.py); it uses the Python standard library, native CaDiCaL 3.0.1, and native DRAT-trim.

## Conclusion

The encoding correctly expresses the existence of a legal template with the specified integer weights and score at least the specified integer threshold. Its optional symmetry constraint preserves existence. Independent small-instance checks passed. Independent proof replay and the counting reductions below establish the exact uniform optima

\[
K_7^{\max}=186,\qquad K_8^{\max}=279,\qquad K_9^{\max}=405.
\]

The optimization covers all allowed template edges, including both repeated-label orientations as variables and absent pairs. The weights in this conclusion are fixed and equal. A refinement argument consequently excludes all reduced integer denominators through nine. None of these statements excludes arbitrary seven-label weights, larger denominators, or a counterexample to the original conjecture.

## Legality

There is one variable for every allowed sorted triple: \(m(m-1)+\binom m3\) variables. No \(aaa\) position is present. A four-label multiset containing an \(aaa\) face already has a missing face and imposes no further condition. Every other four-label multiset contributes the clause saying that at least one of its distinct faces is absent. Collapsing duplicate faces is logically exact.

Thus the clauses cover \(aabb\), \(aabc\), and \(abcd\), with respective lengths two, three, and four. Their number is

\[
\binom m2+m\binom{m-1}{2}+\binom m4.
\]

In particular, a repeated-label orientation is never fixed in advance. A SAT model is translated to its selected edges and passed to the direct four-multiset checker. Even if a solver omitted some literals, acceptance would still require that the actual reconstructed template is legal and reaches the exact score threshold; no floating-point score is accepted.

## Score

For an edge \(e\), let \(a_e\) be its nonnegative integer contribution to \(K\). The factor is six for a triple with distinct labels and three for a repeated-label triple. The independent test calculates the same coefficients by summing products over ordered triples, rather than calling the encoder's coefficient routine.

Let \(g\) be the greatest common divisor of the nonzero coefficients, with the harmless fallback \(g=1\) when all coefficients vanish. Write \(c_e=a_e/g\), \(C=\sum_e c_e\), and

\[
B=C-\left\lceil\frac{K_{\min}}g\right\rceil.
\]

The score condition is exactly \(\sum_e c_e(1-x_e)\le B\). When \(B<0\), the formula contains an empty clause. When \(B\ge C\), the score condition is automatic. The intervening case uses the truncated unary totalizer.

A leaf repeats the same missing-edge literal \(\neg x_e\) exactly \(\min(c_e,B+1)\) times. These repetitions mean that if the edge is missing, every threshold up to its truncated integer cost is reached; if the edge is present, none is reached. They are not independent Boolean choices. At a merge, a clause forces output threshold \(i+j\) whenever child thresholds \(i\) and \(j\) hold, treating threshold zero as true. Only thresholds through \(B+1\) are needed.

For soundness, induct on the merge tree: every threshold up to the actual truncated missing cost is forced. Missing cost at least \(B+1\) therefore forces the root variable that the final unit clause forbids. For completeness, assign each auxiliary variable its actual threshold truth value. All merge clauses and the root bound then hold whenever the missing cost is at most \(B\). Reverse implications are unnecessary for this upper-bound use.

The default strict counterexample threshold is \(\lfloor5Q^3/9\rfloor+1\). Rounding that threshold upward to a multiple of \(g\) preserves the exact inequality. For seven equal unit weights, the counterexample threshold is 191 and its effective threshold is 192. The stronger optimum certificate instead requests 187, effectively 189; UNSAT implies \(K\le186\) because all scores are multiples of three.

## Symmetry

The optional symmetry constraint compares the complete edge-variable vector lexicographically with its image under each transposition of equal-weight labels. These transpositions preserve legality and every score coefficient. Each orbit under weight-preserving permutations has a lexicographically least member, which satisfies all such comparisons simultaneously. Consequently the restriction preserves at least one representative of every feasible orbit.

The prefix clauses force the equality flag to propagate whenever all preceding positions are equal and the next pair of bits is equal. While that flag holds, a bit pair \((1,0)\) is forbidden. At the first pair \((0,1)\), subsequent flags may be false. Skipping positions fixed by the transposition is harmless. This is precisely the required lexicographic comparison, even though reverse implications for the prefix flags are omitted.

This argument depends on comparing exactly equal weights. It does not justify imposing all label permutations on arbitrary unequal weights, and the implementation does not do so.

## Independent computation

The helper enumerates every subset of allowed edges through four labels and checks all four-label multisets. The total and legal template counts are:

| Label count | All template | Legal template |
| --- | ---: | ---: |
| 1 | 1 | 1 |
| 2 | 4 | 3 |
| 3 | 128 | 45 |
| 4 | 65,536 | 5,689 |

It independently computes the exact optimum for twelve integer-weight profiles and asks CaDiCaL about thresholds below, at, and above that optimum, the strict counterexample threshold, and bounds outside the full score range. All 86 answers agree with enumeration. The optimum values are:

| Weight vector | Maximum \(K\) |
| --- | ---: |
| \((1)\) | 0 |
| \((1,1)\) | 3 |
| \((1,2)\) | 12 |
| \((0,3)\) | 0 |
| \((1,1,1)\) | 15 |
| \((1,2,3)\) | 111 |
| \((0,1,4)\) | 48 |
| \((1,1,1,1)\) | 33 |
| \((1,1,2,3)\) | 186 |
| \((0,1,2,4)\) | 168 |
| \((0,0,1,2)\) | 12 |
| \((2,3,5,7)\) | 2685 |

Separate fixed-assignment tests compute the least auxiliary extension and compare satisfiability with the exact score inequality. These 7,328 tests exhaust all assignments through three labels and sample four-label assignments, including the empty and full vectors. This tests repeated weighted leaves and threshold rounding directly, rather than only checking the optimum. The full base audit completed in 14.64 seconds on the review run.

With optional symmetry enabled, 78 additional native solver answers for the first eleven profiles match the unrestricted brute-force optimum. In 7,184 fixed-assignment cases, the auxiliary clauses agree exactly with the conjunction of the score threshold and independently evaluated lexicographic comparisons. The test includes equal, unequal, partially tied, and zero weights.

The distinct-edge-only mode adds a negative unit clause for every repeated-label edge variable. This restricts the object to an ordinary simple three-uniform hypergraph. The unit clause set is invariant under label permutations, so the symmetry argument still applies. A further test with both options enabled passed 71 native threshold cases and 6,783 fixed-assignment cases against independent enumeration with repeated-label edges forbidden.

The prescribed-outdegree mode fixes the number of selected positions \(aab\) for each repeated label \(a\). For a row of \(m-1\) variables and prescribed degree \(d\), negative clauses on every \((d+1)\)-subset enforce at most \(d\) selected positions, and positive clauses on every \((m-d)\)-subset enforce at least \(d\). These are exact, including \(d=0\) and \(d=m-1\). In this mode symmetry only exchanges labels with both equal weights and equal prescribed degrees, which preserves the restricted instance. Independent tests passed 62 native cases and 5,488 fixed-assignment cases over eleven degree profiles, with symmetry both disabled and enabled. They include infeasible degree patterns and partially tied weights.

## Retained certificate

The independent certificate command reconstructs the entire DIMACS input from the current encoder and requires byte-for-byte equality with the retained CNF. It checks the recorded SHA-256 of the CNF and of the decompressed retained proof, then invokes DRAT-trim independently on that retained proof. Acceptance requires both exit code zero and the `s VERIFIED` marker. It also directly verifies the baseline template's four-label condition and computes its score by ordered triples.

The following retained certificates passed that procedure:

| Result manifest | Minimum \(K\) | Effective minimum \(K\) | Baseline \(K\) |
| --- | ---: | ---: | ---: |
| [uniform5-upper.json](exact-solver/uniform5-upper.json) | 67 | 69 | 66 |
| [uniform7-upper-sym.json](exact-solver/uniform7-upper-sym.json) | 187 | 189 | 186 |
| [distinct7-upper.json](exact-solver/distinct7-upper.json) | 144 | 144 | 138 |
| [uniform8-degree-branch.json](exact-solver/uniform8-degree-branch.json) | 282 | 282 | 279 |
| [weight11223-upper.json](exact-solver/weight11223-upper.json) | 406 | 408 | 405 |
| [weight111123-upper.json](exact-solver/weight111123-upper.json) | 406 | 408 | 405 |
| [weight1111113-upper.json](exact-solver/weight1111113-upper.json) | 406 | 408 | 405 |
| [weight111223-upper.json](exact-solver/weight111223-upper.json) | 550 | 552 | 549 |
| [weight11234-upper.json](exact-solver/weight11234-upper.json) | 733 | 735 | 732 |

For the eight-label degree branch, the baseline is an unrestricted legal template with \(K=279\); it is not asserted to satisfy the impossible degree branch. The later counting reduction establishes why the restricted UNSAT certificate suffices for an unrestricted optimum. For the distinct-only instance, the baseline contains only distinct-label edges. The other listed fixed-weight certificates are unrestricted apart from valid symmetry removal and directly match their respective baselines.

The seven-label CNF hash is `4f62a7ca82a4831f02dae196cd30994666a7ba45a4363b9730e9bc2a0697b5e3`; its retained, decompressed proof hash is `da2748749acbafe1a8534f1f524fec411713550efac64c57a2b2031289e0ac2d`. This replay checks the compressed artifact that will actually be retained, including the proof trimming step's output, rather than relying solely on the earlier verification of the original solver proof.

The earlier seven-label counterexample-threshold run without symmetry is a separate recorded computation; this review does not repeat that larger proof. The stronger seven-label optimum certificate above suffices for the stated uniform result.

## Eight-label deduction

The distinct-only seven-label certificate proves that an ordinary tetrahedron-free triple system on seven labels has at most 23 edges: 24 edges would have \(K=144\), which is certified impossible. Its 23-edge baseline is checked independently. Therefore an ordinary tetrahedron-free triple system on eight labels has at most 36 edges, by summing its eight restrictions to seven labels:

\[
5T\le8\cdot23=184,
\qquad T\le36.
\]

For a full uniform eight-label template, let \(A\) count repeated-label edges, \(T\) count distinct-label edges, and \(W=A+2T=K/3\). Every restriction to seven labels has \(W\le62\). Each repeated-label edge survives six of the eight restrictions, and each distinct-label edge survives five. Thus

\[
6A+10T=5W+A\le8\cdot62=496.
\]

The distinct-label edges form an ordinary tetrahedron-free triple system, so \(T\le36\) and \(A=W-2T\ge W-72\). Consequently

\[
6W\le568,
\qquad W\le94,
\qquad K\le282,
\qquad d\le\frac{141}{256}<\frac59.
\]

This first bound can be sharpened by considering its only remaining integer case \(W=94\). Since \(T=(94-A)/2\le36\) and \(5W+A\le496\), the repeated-edge count must be one of \(A=22,24,26\).

Orient a pair \(a\to b\) when \(aab\) is selected, and let \(d_a^+\) be its outdegree. Pair legality forbids selecting both orientations. Two arcs \(a\to b\) and \(a\to c\) force \(abc\) to be absent. No label triple supports outstars centered at two different vertices, because that would require both orientations on their shared pair. Therefore

\[
S=\sum_a\binom{d_a^+}{2}\le\binom83-T=56-T.
\]

For a fixed sum \(\sum_a d_a^+=A\), convexity of \(\binom d2\) minimizes \(S\) when the degrees differ by at most one. The three possibilities give:

| \(A\) | \(T\) | Minimum \(S\) | Allowed maximum \(S\) |
| ---: | ---: | ---: | ---: |
| 22 | 36 | 20 | 20 |
| 24 | 35 | 24 | 21 |
| 26 | 34 | 30 | 22 |

Only \(A=22\) remains, and equality forces six degrees equal to three and two equal to two. Relabeling any such uniform template puts its degree vector in the prescribed order \((3,3,3,3,3,3,2,2)\). The independently replayed eight-label degree certificate proves that this restricted instance cannot have \(K\ge282\). Thus \(W\le93\), or \(K\le279\), for every uniform eight-label template. The independently checked unrestricted baseline has \(K=279\), proving the exact optimum.

The degree-branch CNF hash is `473f68bbb60bb103eebf0b2a1c39110866b341837d4df6df7b9734085cb3a493`; its retained, decompressed proof hash is `28907724a470fae0c56c85bc99d9acb7d6db28f84bf7d251630b3d0a2dd833df`. This argument does not depend on completion of the direct unrestricted eight-label SAT attempt.

## Nine-label deduction

For the distinct-label edge count of a nine-label template, summing its nine eight-label restrictions gives \(6T\le9\cdot36\), hence \(T\le54\). For the full score \(W=A+2T\), every eight-label restriction now has \(W\le93\). A repeated-label edge survives seven restrictions, while a distinct-label edge survives six, giving

\[
7A+12T=6W+A\le9\cdot93=837.
\]

As \(A=W-2T\ge W-108\), it follows that \(7W\le945\) and \(W\le135\). Consequently \(K\le405\). The cyclic construction with three classes of three unit labels has \(K=405\), so this is exact and the uniform nine-label density optimum is \(405/729=5/9\).

## Denominator deduction

A rational template with integer masses \(z_i\ge0\) and \(Q=\sum_i z_i\) can be refined into a uniform template on \(Q\) labels. Discard zero-mass labels and replace label \(i\) by \(z_i\) unit labels. Include a refined triple precisely when its image under the refinement map is an original template edge. A triple of three identical refined labels maps to \(iii\), which is forbidden, so the refined object still belongs to the allowed class.

If a refined four-label multiset had all four faces present, its image would be an original four-label multiset with all four faces present, contradicting original legality. Finally, summing over ordered triples of refined labels gives exactly the original integer numerator \(K\): an ordered source triple \((i,j,k)\) has \(z_i z_j z_k\) preimages. The density remains \(K/Q^3\).

Combining the existing uniform exclusion through six labels with the seven-label certificate and the eight- and nine-label deductions therefore excludes every rational template admitting integer masses with total \(Q\le9\). After dividing the masses by their common divisor, this applies to every reduced common denominator through nine, independently of the original number of zero-mass labels. The argument does not impose a bound on larger denominators.

## Reproduction

Run from the repository root:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/weighted-template-review-pycache uv run --no-project research/weighted-template-counterexample/work/exact_solver_review.py
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/weighted-template-review-pycache uv run --no-project research/weighted-template-counterexample/work/exact_solver_review.py --symmetry-only
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/weighted-template-review-pycache uv run --no-project research/weighted-template-counterexample/work/exact_solver_review.py --symmetry-only --distinct-only
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/weighted-template-review-pycache uv run --no-project research/weighted-template-counterexample/work/exact_solver_review.py --degree-only
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/weighted-template-review-pycache uv run --no-project research/weighted-template-counterexample/work/exact_solver_review.py --certificate research/weighted-template-counterexample/work/exact-solver/uniform5-upper.json --certificate research/weighted-template-counterexample/work/exact-solver/uniform7-upper-sym.json --certificate research/weighted-template-counterexample/work/exact-solver/distinct7-upper.json --certificate research/weighted-template-counterexample/work/exact-solver/uniform8-degree-branch.json
```

Any of the fixed-weight manifests in the table can be supplied with another `--certificate <manifest>` argument to replay that proof too.

Temporary native-solver files are confined to a dedicated temporary directory and cleaned automatically. No extra Python dependency is installed. A solver timeout or unverified proof supplies no exclusion; the review's claims depend on the successfully replayed certificates listed above.
