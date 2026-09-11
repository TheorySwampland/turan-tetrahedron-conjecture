# Eleven-label full-restriction review

Independent review following the complete [entry](../ENTRY.md), the current [finite branch record](next-finite-branch.md), and the new [ten-label bound](ten-label-near-threshold.md). This review concerns the new full-template vertex restriction and optional ordinary pair restriction appended to the previously reviewed ordinary-vertex wrapper. It does not modify the earlier producer source or certificate.

The [restriction producer](eleven_label_restriction.py) passed the clause, signed-counter, small-instance, and retained-artifact review. Its frozen SHA-256 is `8c2b7f975912a1dc11c9a2525f5b6772ae2a770709a2ef4a0f2ada21adaf0d72`. The independent program is [eleven_label_restriction_review.py](eleven_label_restriction_review.py), and the [result](eleven-label-restriction-review-result.json) records its checks. The separate canonical exact-deletion extension is covered by [its independent review](eleven-label-exact-defect-review.md).

## Premise

Write \(W=A+2T=K/3\) for a uniform template. The new full ten-label input is \(U_{10}=184\), equivalently \(K_{10}\le552\). Its proof and independent retained-proof replay are documented in [ten-label-near-threshold.md](ten-label-near-threshold.md); the present audit uses that result rather than rerunning its SAT search. The underlying ordinary ten-label input remains \(b_{10}=75\). Both premises retain the source dependence described in that record.

For general \(n\), the wrapper may use an ordinary bound \(b_{n-1}\) and a full-template bound \(U_{n-1}\). These must bound the corresponding restrictions of every legal template; a numerical parameter alone does not prove such a premise.

## Derivation

Fix the outgoing degrees \(d_u\) and deletion budget \(L\), and put

\[
S=\sum_u\binom{d_u}{2},\qquad
T_0=\binom n3-S-L,\qquad
W_0=\sum_u d_u+2T_0.
\]

For a vertex \(v\), let \(c_v=\sum_u x_{uv}\) be incoming degree and let \(C=\binom{n-1}{2}\). The number of forced absent distinct triples containing \(v\) is

\[
h_v=\binom{d_v}{2}+\sum_{u\to v}(d_u-1),
\]

because each outgoing star has a unique center. If \(q_v\) is the number of additional absent eligible triples containing \(v\), the selected distinct degree is \(t_v=C-h_v-q_v\). Deleting \(v\) removes exactly \(d_v+c_v\) repeated-label edges and \(t_v\) distinct edges. Therefore

\[
W(H-v)=W(H)-(d_v+c_v)-2(C-h_v-q_v)\le U_{n-1}.
\]

Since \(W(H)\ge W_0\), expanding \(h_v\) and \(c_v\) gives

\[
\sum_{u\ne v}(2d_u-3)x_{uv}+2q_v
\le 2C-W_0+U_{n-1}+d_v-2\binom{d_v}{2}.
\]

Canonical deletion variables have \(q_v=\sum_{t\ni v}e_t\), so every desired template has a representation satisfying the proposed cut.

The cut also holds without canonicalizing redundant deletion variables. Let \(q\) count actual additional absent eligible triples, and let \(R\) count extra variables true on already forced absent triples. The deletion budget gives \(q+R\le L\), hence \(s=L-q\ge R\). The actual score is \(W(H)=W_0+2s\). At any vertex the redundant incidence \(r_v\) is at most \(R\), so replacing \(q_v\) by \(q_v+r_v\) adds at most \(2s\) to the left side, already covered by replacing the actual score by the lower target \(W_0\). Thus these cuts are logical consequences of the full premises and the frozen defect formula for all its feasible deletion assignments.

## Signed normalization

The incoming coefficient is \(2d_u-3\). For \(d_u=1\), its contribution is

\[
-x_{uv}=(1-x_{uv})-1.
\]

It must therefore be represented by one copy of the negative literal \(\neg x_{uv}\) with the right-hand bound increased by one. The constant adjustment is required even when an individual model happens to set that arc false.

For \(d_u=0\), the nominal coefficient is \(-3\). The unchanged exact outdegree-zero row forces every \(x_{uv}=0\), so that term may be omitted. This simplification relies on retaining those row clauses. All coefficients for \(d_u\ge2\) are positive and may be encoded by literal repetition, as may the coefficient two on each incident deletion variable.

The retained implementation uniformly normalizes all negative coefficients, including \(-3\), instead of using that optional zero-degree simplification. For a coefficient \(c<0\), it complements the literal, changes the coefficient to \(-c\), and increases the bound by \(-c\). This algebra is exact even for duplicated literals, complemented literals supplied by a caller, and terms involving both signs of the same Boolean variable.

The existing equal-degree permutations preserve the complete set of full vertex inequalities and act simultaneously on arcs and deletion variables. The arc-only lexicographic symmetry reduction remains valid.

## Pair restriction

Let \(z_t\) be the exact absence variable for triple \(t\), and assume an ordinary upper bound \(B_2\) on \(n-2\) vertices. For a pair \(u,v\), put

\[
Z_{uv}=\sum_{t\cap\{u,v\}\ne\varnothing}z_t,
\qquad J_n=\binom n3-\binom{n-2}3
=2\binom{n-1}{2}-(n-2).
\]

Deleting the pair leaves exactly \(T(H)-J_n+Z_{uv}\) distinct triples. Consequently

\[
Z_{uv}\le J_n-T(H)+B_2\le J_n-T_0+B_2.
\]

The exact absence variable already absorbs redundant deletion variables, so no additional normalization is needed. For eleven labels, the proposed input is \(B_2=54\), giving \(J_{11}=81\).

One may append every pair inequality, or only a fixed representative from each unordered pair of outgoing-degree values. That fixed selection need not be invariant under an equal-degree label transposition. This does not compromise existence: every legal template satisfies every pair inequality under the universal ordinary premise, so a feasible template relabeled to satisfy the original arc lex clauses still satisfies the chosen subset. The reasoning requires a bound valid for every induced ordinary restriction; a construction's edge count or a bound conditional on distinguished labels would not suffice.

## Calibration

Elementary full bounds for restrictions to one through four labels are \(0,1,5,11\), in the \(W\) convention. For a directed triangle, \(W=5\), deleting any vertex leaves \(W=1\), so every full vertex inequality with \(U_2=1\) is tight. This case exercises the negative incoming coefficients and their bound adjustment.

## Clause audit

The entire predecessor clause list remains a byte-equivalent prefix of the new clause list. Full vertex rows are appended first, followed by the selected ordinary pair rows. Their reported clause counts match those appended blocks, and all new variable identifiers begin after the predecessor's final variable. The original degree, legality, deletion-budget, and symmetry clauses are retained.

Each normalized weighted row uses a balanced totalizer truncated at the first forbidden threshold. A leaf repeats its literal \(\min(c,b+1)\) times for positive weight \(c\) and normalized bound \(b\). Forward merge clauses force threshold \(i+j\) whenever the two child thresholds \(i,j\) hold, with threshold zero treated as true. Induction forces every threshold at or below the actual truncated weighted count. The final negative unit clause on threshold \(b+1\) therefore rejects every excessive count. Conversely, assigning every node its actual threshold truth values satisfies all clauses whenever the count is within the bound. Negative bounds give an empty clause; bounds at least the normalized total weight are automatic. Repeated or complementary leaves do not require independent Boolean choices for this argument.

The full rows use precisely the signed coefficients and bound derived above. The pair rows use the exact absence-variable identifiers of every triple meeting the selected pair, each counted once. Their bound is the actual size of that set minus \(T_0\), plus the supplied ordinary premise. The representative-pair selector covers every unordered outgoing-degree pair type once; it does not assert that its smaller clause family implies all pair inequalities.

## Independent computation

All of the following checks passed:

* 8985 signed-counter assignments, covering negative and positive coefficients, zero coefficients, repeated literals, complementary literals, and bounds below, within, and above the attainable range.
* 2690 checks that the predecessor clauses remain exactly the prefix of the new formula and that the appended clause counts and selected pair types agree with their metadata.
* 23,444 complete fixed assignments, exhausting all partial orientations and all extra-deletion subsets through four labels, with symmetry both off and on, compared with independent four-multiset legality and lexicographic comparisons.
* 12,288 isolated full-vertex clause checks on five-label examples. The additional directed four-cycle with an isolated fifth vertex supplies 158 rejected assignments and explicitly tests the tight negative-coefficient case.
* 4716 isolated pair-clause checks on six-label examples, including absent-variable assignments that do not describe a legal full template. They agree with the direct numerical pair inequalities and reject 2918 assignments. The deterministic sample uses seed `20260911`.
* 1320 native CaDiCaL cases, covering the previously independently enumerated 440 small degree/budget cases with no pair cuts, all pair cuts, and representative pair cuts.

The main audit used 10.574834 Python CPU seconds and 3.126961 native CPU seconds. The targeted negative-row audit used another 0.847222 Python CPU seconds.

## Retained artifact

The restriction calibration proof [calibration-empty4.json](eleven-label-restriction/calibration-empty4.json) passed fresh DRAT-trim replay after complete CNF regeneration, source/dependency hash checks, and decompressed retained-proof hash verification. Acceptance required both return code zero and `s VERIFIED`. The two restriction SAT calibrations were independently checked as complete legal templates with scores \(K=30\) and \(K=33\).

The same regeneration and source checks passed for the three non-exact eleven-label probes. Their status remains UNKNOWN; regenerating a correct formula supplies no feasibility or infeasibility conclusion. The separate exact-wrapper audit likewise verifies its calibration proof, calibration witness, and three UNKNOWN research formulas.

The final inventory audit checks all eleven retained result-record hashes, all five producer hashes, every research profile's degree/deletion/score mapping, the unchanged set of 24 unresolved profiles, and the recorded resource sums. It confirms six UNKNOWN research runs across five profiles, research CPU 47.536233 seconds, calibration CPU 0.077133 seconds, and no new eleven-label exclusion. The audited inventory SHA-256 is `46723b0b0f21abb9465e7bf1f9d1eee55a49700a2b585283fff9674aeb82fa59`.

Across this restriction audit and the separate exact-wrapper audit, completed recorded commands used 20.912111 CPU seconds, including 4.275109 native CPU seconds. A brief replay invocation interrupted by a mistyped result path was corrected and repeated; its small overhead and the final metadata-only inventory check are outside those recorded command totals. The work remained within the 30-CPU-second review allocation. No review process remains live, and this review ran no eleven-label SAT search.

## Reproduction

Run the main and targeted audit commands from the repository root:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache \
PYTHONPYCACHEPREFIX=/private/tmp/weighted-template-review-pycache \
uv run --no-project research/weighted-template-counterexample/work/eleven_label_restriction_review.py

UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache \
PYTHONPYCACHEPREFIX=/private/tmp/weighted-template-review-pycache \
uv run --no-project research/weighted-template-counterexample/work/eleven_label_restriction_review.py --negative-row-only

UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache \
PYTHONPYCACHEPREFIX=/private/tmp/weighted-template-review-pycache \
uv run --no-project research/weighted-template-counterexample/work/eleven_label_restriction_review.py \
    --result research/weighted-template-counterexample/work/eleven-label-restriction/calibration-empty4.json \
    --result research/weighted-template-counterexample/work/eleven-label-restriction/calibration-delete4.json \
    --result research/weighted-template-counterexample/work/eleven-label-restriction/calibration-optimal4.json

UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache \
PYTHONPYCACHEPREFIX=/private/tmp/weighted-template-review-pycache \
uv run --no-project research/weighted-template-counterexample/work/eleven_label_restriction_review.py \
    --inventory research/weighted-template-counterexample/work/eleven-label-restriction-result.json
```

Further retained non-exact result paths can be supplied with additional `--result <manifest>` arguments. The corresponding exact-wrapper command is documented in [its review](eleven-label-exact-defect-review.md). Both helpers distinguish SAT witness verification, UNSAT proof replay, and formula regeneration for UNKNOWN records.
