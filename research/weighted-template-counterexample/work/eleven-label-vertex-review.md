# Eleven-label vertex-cut review

Independent review of [eleven_label_vertex.py](eleven_label_vertex.py), following the complete [entry](../ENTRY.md) and [statement](../input/statement.md). This separate wrapper preserves the reviewed [defect producer](eleven-label-defect-review.md) and [saturated producer](eleven-label-review.md). The reviewed wrapper SHA-256 is `ae4a3b43624132d32543f5f16d60ab89832b95cff033e4634f42fe616cfa633b`.

The vertex cuts and their repeated-literal counter passed the independent audit below. All sixteen retained eleven-label UNSAT branch certificates also passed fresh independent replay. The audit script is [eleven_label_vertex_review.py](eleven_label_vertex_review.py), and its result is [eleven-label-vertex-review-result.json](eleven-label-vertex-review-result.json). These eleven-label branch exclusions depend on the supplied ordinary ten-vertex bound \(B=75\), with its source provenance documented in [finite-bound-transfer.md](finite-bound-transfer.md).

## Necessity

Fix the outgoing degrees \(d_u\), set \(S=\sum_u\binom{d_u}{2}\), and let the extra-deletion allowance be \(L\). The defect formula guarantees at least

\[
T_0=\binom n3-S-L
\]

distinct triples. Let \(H\) denote the actual distinct-triple hypergraph and \(T=|H|\). Assume every ordinary tetrahedron-free hypergraph on \(n-1\) labels has at most \(B\) triples. For every label \(v\),

\[
\deg_H(v)=T-|H-v|\ge T_0-B.
\]

An outgoing star whose triple contains \(v\) is centered either at \(v\), giving \(\binom{d_v}{2}\) choices, or at some \(u\to v\), giving \(d_u-1\) choices. Unique star centers prevent double counting. For canonical deletion variables, true exactly on additional absent eligible triples, the missing incidence is therefore

\[
M_v=\binom{d_v}{2}+\sum_{u\to v}(d_u-1)+\sum_{t\ni v}e_t.
\]

Combining this identity with the link lower bound gives the necessary cut

\[
\binom{d_v}{2}+\sum_{u\to v}(d_u-1)+\sum_{t\ni v}e_t
\le\binom{n-1}{2}-(T_0-B).
\]

Every represented template has a canonical deletion witness: clearing deletion variables on already forced absent triples preserves its edges and decreases every relevant left side. Thus adding these inequalities preserves existence under the stated ordinary premise.

For this particular definition of \(T_0\), the inequalities actually hold even before redundant deletion variables are cleared. If \(k\) eligible triples are additionally absent and \(r\) extra variables are true on already forced triples, then \(k+r\le L\) and \(T-T_0=L-k\ge r\). At most \(r\) redundant extras meet any one vertex, so the excess missing incidence is covered by that same slack in the target. This explains why the exhaustive tests below preserve every feasible small assignment, including redundant deletion choices.

Equal-degree label permutations act on all vertices and deletion variables simultaneously and carry every vertex inequality to another one. Consequently the existing arc-vector symmetry reduction remains sound with the complete family of vertex cuts.

## Encoding

The wrapper calls the frozen defect builder and appends one weighted upper bound for each vertex. It subtracts the constant \(\binom{d_v}{2}\) from the right side, yielding

\[
b_v=\binom{n-1}{2}-T_0+B-\binom{d_v}{2}.
\]

The incoming arc literal \(x_{uv}\) is repeated \(\max(0,d_u-1)\) times; each incident extra-deletion literal occurs once. Repeating a Boolean literal exactly implements its nonnegative integer weight because every copy has the same truth value. If \(d_u=0\), the nominal coefficient is \(-1\), but the retained exact row constraint forces every \(x_{uv}\) false, so replacing that coefficient by zero is harmless. Zero coefficients when \(d_u=1\) can also be omitted.

The sequential counter uses the same forward prefix-threshold implication scheme reviewed for the unweighted deletion bound. Induction counts the true entries of the expanded literal list, including all copies of a repeated literal. Its forbidden final threshold enforces the weighted upper bound, and assigning the actual prefix counts provides a satisfying auxiliary extension whenever the bound holds. A negative bound contributes an empty clause; a bound at least the expanded list length contributes no clause. These cases correctly handle impossible and vacuous inequalities.

New counter variables start after all variables of the defect formula. The underlying pair, row, star, absence, quartet, deletion-budget, and symmetry clauses remain intact. The decoder is the unchanged independently audited defect decoder, which checks the complete edge set and exact score.

## Independent computation

The isolated counter audit checks 4727 assignments. It exhausts every weight vector of length at most three with entries from zero through three, and adds vectors \((0,1,4,6)\) and \((2,2,3,5)\). Every Boolean assignment is tested at every bound from \(-1\) through one above the sum of weights. Satisfiability of the actual counter clauses agrees with the exact integer weighted sum in every case.

The full-formula audit exhausts every partial orientation and every extra-deletion assignment through four labels, at the budget equal to the number of true deletion variables, with symmetry both off and on. It compares the actual clauses with independent four-multiset legality and independent lexicographic comparisons. All 23,444 fixed-assignment checks passed. For every legal assignment it also checks the vertex inequalities numerically, including redundant extra deletions, giving 92,346 direct incidence checks.

The native test reuses the independently enumerated expected degree-profile answers from the defect audit and compares them with the new wrapper. The ordinary bounds are elementary: zero on at most two labels, one on three labels, and three on four labels. All 440 native answers agree, covering the same budgets and calibration profiles recorded in [eleven-label-defect-review.md](eleven-label-defect-review.md).

A further audit isolates only the appended vertex clauses. On five labels it uses five specified partial orientations, with maximum outgoing degrees zero, two, three, or four, and exhausts all 1024 deletion assignments for each. Budgets at and immediately below the true deletion count are capped at six. With symmetry both off and on, all 18,710 isolated-clause checks agree with the independently computed numerical vertex inequalities; 5712 assignments are rejected. This separate test detects an omitted or incorrect cut even when the full formula has the same feasible templates because the cuts are derived consequences.

The initial audit used 2.180383 Python CPU seconds and 0.947034 native CPU seconds. The isolated-cut extension used 1.746216 Python CPU seconds. Their combined computation is 4.873633 CPU seconds, excluding retained-proof replay.

## Retained certificate

The [final campaign](eleven-label-vertex-result.json) contains forty attempted profiles: sixteen UNSAT and twenty-four UNKNOWN, with no SAT result. Every retained UNSAT certificate passed independent replay. The verified profile identifiers are:

| Count pair | Verified profile suffix |
| --- | --- |
| \(A=42,T=102\) | `p01`, `p02`, `p03`, `p04`, `p06` |
| \(A=43,T=101\) | `p01`, `p02` |
| \(A=41,T=102\) | `p01`, `p02`, `p03`, `p04`, `p05`, `p06`, `p07`, `p08`, `p15` |

Each complete identifier has the form `n11-a<A>-t<T>-p<index>`; its certificate manifest is retained in [eleven-label-vertex/](eleven-label-vertex/). The review checks that the manifest's degree vector, deletion allowance, minimum distinct-edge count, and minimum \(K\) agree with the named campaign profile. It also checks that the recorded ordinary premise is exactly 75.

For each certificate, all three current producer hashes must agree with the manifest: vertex wrapper, defect producer, and original orientation producer. The entire CNF is regenerated and compared byte for byte with the retained file, and its SHA-256 must match the manifest. The actual archived proof is decompressed, its SHA-256 must match the retained-proof hash, and a fresh DRAT-trim invocation must return zero and print `s VERIFIED`. The independent result retains the per-profile hashes, checker output, and resource use. No proof was inferred from an earlier checker log or from a solver status alone.

The final campaign's UNSAT identifier set was compared once more with the successfully replayed set after its last UNKNOWN probe finished; they agree exactly. The twenty-four UNKNOWN cases remain unresolved. These partial exclusions do not establish the exact eleven-label optimum or a new bound below the already established \(K\le738\).

The serial proof replay used 0.333480 Python CPU seconds and 5.636486 native CPU seconds. Total vertex-review computation, including the small-instance and isolated-cut audits, is 10.843599 CPU seconds. The additional native proof replay stayed within its separately authorized 20-second CPU allowance, and no review process remains live.

## Reproduction

Run the first two commands in order from the repository root. The second appends the isolated-cut result after checking the wrapper source hash.

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache \
PYTHONPYCACHEPREFIX=/private/tmp/weighted-template-review-pycache \
uv run --no-project research/weighted-template-counterexample/work/eleven_label_vertex_review.py

UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache \
PYTHONPYCACHEPREFIX=/private/tmp/weighted-template-review-pycache \
uv run --no-project research/weighted-template-counterexample/work/eleven_label_vertex_review.py --cuts-only

UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache \
PYTHONPYCACHEPREFIX=/private/tmp/weighted-template-review-pycache \
uv run --no-project research/weighted-template-counterexample/work/eleven_label_vertex_review.py \
    --certificate-campaign research/weighted-template-counterexample/work/eleven-label-vertex-result.json \
    --certificate-cpu-budget 20
```

The final command independently replays only the UNSAT certificates listed in the campaign snapshot. It does not run a SAT search and does not infer any exclusion from UNKNOWN or unattempted cases. Its native budget is separate from the small-instance audit.
