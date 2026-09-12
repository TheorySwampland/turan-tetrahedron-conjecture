# Paired link strengthening review

## Conclusion

**Analytic preflight PASS.** The proposed profile selector, twelve ordinary-deletion bounds, and gated ten-cross-edge clauses preserve at least one representative of every satisfying assignment of the original balanced target, up to exchanging the two new labels. They retain the full original legality and score conditions. No old-label permutation is used.

This reviews the mathematical strengthening specified below, before its implementation. It does not report an executed preflight, a reviewed adapter or launcher, a satisfying assignment, or an infeasibility certificate. Lacia and an independent analyst used source inspection and hand deduction only; no mathematical program, native search, solver, or proof checker was invoked for this review. Only this new review note is written by this reviewer.

The source premise is the frozen [paired model](paired-link-model.py), with retained mathematical review in [paired-link-preflight.md](paired-link-preflight.md), and the derivation in [paired-link-frontier.md](paired-link-frontier.md). The model inspected here is the original 192-primary-variable construction at SHA-256 `23a196073166656cb9a578af7dafd2a4577b14f50085b0e0f05865d8c90349ad`, as identified by its retained source review and archived pilot record. The accepted ordinary bound \(b_{13}\le174\) and the checked one-link maximum remain explicit inputs.

## Original target and mathematical premise

Keep the complete original legality relation and the three score bounds

\[
W_x\ge80,\qquad W_y\ge80,\qquad
B=D_x+D_y+2E\ge27.
\]

Deleting all edges involving the other new label and then deleting the repeated-new-label edges leaves a legal one-link extension. The retained checked link bound therefore gives \(W_x,W_y\le80\), so every legal assignment satisfying the displayed lower bounds has \(W_x=W_y=80\).

For each new label \(a\), the single-label missing-position inequality and the accepted ordinary thirteen-vertex bound give

\[
64\ge D_a^2+12-D_a+7\ell_a,
\qquad \ell_a\ge4.
\]

Parity of \(W_a\) forces \(\ell_a\) even. Thus

\[
\ell_a\in\{4,6\},\qquad
D_a\le5\text{ if }\ell_a=4,
\qquad D_a\le3\text{ if }\ell_a=6.
\]

The ordinary fourteen-vertex graph has

\[
T=216-\frac{\ell_x+\ell_y}{2}+E\le221.
\]

Writing \(s_a=9-\ell_a-D_a\ge0\) and \(t=5+(\ell_x+\ell_y)/2-E\ge0\) gives \(B=28-s_x-s_y-2t\). Hence every target satisfies \(t=0\), \(s_x+s_y\le1\), and \(T=221\). The six-loop/six-loop case is excluded by the common-link and loop-star argument in the frontier note. These premises, rather than the score equality alone, justify the profile restriction.

## Selector and symmetry

Use a fresh Boolean selector \(f\), fix \(\ell_x=4\), and impose exactly the following branch domains:

| Selector | \(\ell_y\) | \(E\) | \(D_x\) | \(D_y\) | Additional condition |
| --- | ---: | ---: | --- | --- | --- |
| \(f=0\) | 4 | 9 | 5 | 4 or 5 | None |
| \(f=1\) | 6 | 10 | 4 or 5 | 2 or 3 | \(D_x+D_y\ge7\) |

The first branch represents \((D_x,D_y)=(5,4),(5,5)\); the second represents \((4,3),(5,2),(5,3)\). These are precisely the five surviving aggregate profiles. The forbidden second-branch combination \((4,2)\) also violates the retained original \(B\ge27\) condition, but making the sum bound explicit is valid.

To see that \(\ell_x=4\) is complete up to symmetry, take any legal original target. If its loop counts differ, exchange the new labels if necessary to put the four-loop label at \(x\). If both have four loops, their degree sum is nine or ten and neither degree exceeds five. At least one therefore has degree five; exchange the new labels if necessary to put that label at \(x\). If both degrees are five, either orientation works. The six-loop/six-loop case has already been excluded analytically.

The exchange maps \(L^x\leftrightarrow L^y\) and \(R^x\leftrightarrow R^y\), fixes every \(C_i\), and leaves all old edges, omitted new-only edges, and original objectives unchanged. Thus the restrictions choose representatives of a genuine symmetry of this model. They do not assume that old seed labels can be arbitrarily permuted.

The equal-loop convention here intentionally puts the larger outgoing degree at \(x\), whereas the frontier table put it at \(y\). This is only a change in the representative chosen under the verified new-label exchange.

## Ordinary-deletion cut

For old vertex \(i\), define its nonloop link degrees

\[
q_a(i)=\sum_{j\ne i}L^a_{\min(i,j),\max(i,j)}.
\]

The old ordinary degree is 34. This is already established in the retained preflight: the seed's incoming and outgoing repeated-edge degrees are both four, and its clone-link score identity is \(80=4+2(4+34)\).

Every original target has ordinary edge count \(T=221\), and its ordinary degree at old vertex \(i\) is \(34+q_x(i)+q_y(i)+C_i\). Deleting that vertex leaves at most 174 edges, so

\[
q_x(i)+q_y(i)+C_i\ge13.
\]

This cut is valid without a selector gate, for all twelve old vertices. Its cardinality input is exactly 23 distinct primary bits: eleven nonloop \(x\)-link bits, eleven nonloop \(y\)-link bits, and \(C_i\), all with unit coefficient. Link loops are excluded from this count, and a selected nonloop link edge is counted once in this vertex degree, not with its coefficient two from \(W_a\).

## Gated ten-cross-edge cut

Let \(C=\{i:C_i=1\}\) and let \(Z\) be its old-label complement. In branch \(f=1\), \(|C|=10\), \(|Z|=2\), and \(\ell_x+\ell_y=10\). The two links together have 75 selected nonloop pairs, with multiplicity across links.

Write \(m_C,m_{CZ},m_Z\) for those selected-pair counts in the three regions, and \(H=45-m_C\ge0\). Existing mixed legality gives the nonnegativity of \(H\). With \(\delta_i=q_x(i)+q_y(i)+C_i-13\ge0\), the exact identity is

\[
\sum_{i\in C}\delta_i
=2m_C+m_{CZ}-120
=m_C-m_Z-45
=-H-m_Z.
\]

Consequently \(H=m_Z=0\). Every old pair within \(C\) is selected in exactly one link, and the pair within \(Z\) is absent from both links. Also every \(\delta_i\) in \(C\) is zero, so each such vertex has precisely three of its four possible cross-link edges to \(Z\) selected.

The proposed clauses have the correct polarity:

| Intended implication, for \(i<j\) | Clause |
| --- | --- |
| If \(f,C_i,C_j\), select at least one link on \(ij\) | \(\neg f\lor\neg C_i\lor\neg C_j\lor L^x_{ij}\lor L^y_{ij}\) |
| If \(f,\neg C_i,\neg C_j\), omit the \(x\)-link on \(ij\) | \(\neg f\lor C_i\lor C_j\lor\neg L^x_{ij}\) |
| If \(f,\neg C_i,\neg C_j\), omit the \(y\)-link on \(ij\) | \(\neg f\lor C_i\lor C_j\lor\neg L^y_{ij}\) |

The original mixed clause already supplies at most one selected link on pairs within \(C\). Therefore the first added clause completes the exact-one restriction. No corresponding exact-one claim is made for pairs crossing \(C,Z\). The three displayed families apply only to distinct old vertices; applying the two \(Z\)-pair clauses to loops would add an unproved restriction.

For every old vertex \(i\), the proposed common-loop clause is

\[
\neg f\lor\neg L^x_{ii}\lor\neg L^y_{ii}.
\]

It is valid globally in the ten-cross-edge branch. Existing mixed-loop legality already excludes a common loop inside \(C\). If a vertex of \(Z\) had both loops, its four old outgoing arcs would force both links absent toward at least three vertices of \(C\). Each such target would have two missing cross-link edges, contradicting the established exactly-one missing cross-link edge per vertex of \(C\). The clause must remain gated: this proof is specific to \(E=10\).

There are 66 nonloop exact-one completion clauses, 132 nonloop \(Z\)-absence clauses, and twelve common-loop clauses, for 210 direct gated clauses before any deduplication with other formula content. Cardinality encoder clauses for the profile and deletion bounds are separate.

## Transfer and implementation boundary

Let \(F\) denote the frozen original target and \(F'\) the strengthened formula with fresh selector and cardinality auxiliaries. The mathematical review establishes both required directions at the primary-variable level:

* Every satisfying assignment of \(F'\) satisfies the retained original legality and score conditions, hence gives an original target assignment.
* Every satisfying assignment of \(F\) has either itself or its new-label exchange satisfying the branch domains and every added mathematical cut. A correct cardinality encoding must allow this primary assignment to extend to the fresh auxiliary variables.

Thus \(F\) and \(F'\) are equisatisfiable under the stated accepted mathematical premises. They need not have identical labeled primary assignments because of the deliberate symmetry restriction.

A checked UNSAT proof for the strengthened CNF certifies that CNF. Transferring the conclusion to the original target additionally uses this mathematical necessity and symmetry argument; the native proof does not itself prove the external ordinary finite theorem. A received SAT assignment still needs the unchanged complete template receiver and exact positive-margin conversion.

The adapter should preserve all original clauses, allocate \(f\) and every new encoder auxiliary above the frozen formula's maximum variable, encode both sides of every exact count or bounded interval, and apply each branch gate to every clause of its guarded cardinality encoding. The 23-bit deletion encoders are ungated. These are implementation conditions for the mathematical specification; the adapter source has not been reviewed in this note.

## Prior pilot and resource scope

The retained [first pilot record](paired-link-pilot-run.json) reports 2056 variables, 17558 clauses, one solver invocation, no proof-checker invocation, solver return code \(-25\), and an incomplete trace of exactly 20,000,000 bytes. This is the reported file-size-limit termination, not a CPU-timeout result or an infeasibility result. Its original source, formula, trace, and record remain separate from any proposed strengthened invocation.

The parent proposes one structurally strengthened pilot within the original twenty-CPU-second route allocation, with six solver CPU seconds and five checker CPU seconds. The reported complete-command expenditure of \(0.15+6.16=6.31\) seconds leaves 13.69 seconds, or 2.69 seconds beyond those two native limits for producer, monitoring, setup, teardown, and any additional prescribed checks. This arithmetic is not an execution measurement or a launcher approval. Actual source guards and complete-route resource reconciliation belong to their separate review.

## Adapter source review

Static source review of [paired-link-strengthened-model.py](paired-link-strengthened-model.py) is **PASS** at SHA-256 `b9c24249b9aee63b83d1e61b4a50a1fbab2efd3017fd44981ae9908462ac1d2a`. This is a source conclusion before the strengthened preflight. Reading and hashing source files were the only machine actions in this source review; no mathematical source, model generation, preflight, solver, or checker was executed by the reviewer.

A source hash comparison confirms that [paired-link-model.py](paired-link-model.py), [paired-link-preflight-model.py](paired-link-preflight-model.py), and [paired-link-pilot-model.py](paired-link-pilot-model.py) all have the unchanged SHA-256 `23a196073166656cb9a578af7dafd2a4577b14f50085b0e0f05865d8c90349ad`. The adapter pins that original source identity and reuses its `base`, `decode_strict`, and `emit_cnf` functions. The old literal receiver and exact counterexample conversion are therefore inherited without edits.

### Original formula retention

`formula()` begins with `original.formula(model)`, records its variable and clause counts, and subsequently appends clauses and merge records. It neither replaces nor removes an original clause. The original objective and legality formula therefore remains the entire prefix of the strengthened formula, with original primary and auxiliary IDs unchanged. The expected original counts, 2056 variables and 17558 clauses, are asserted by the new preflight. The selector is allocated immediately after the original maximum, at 2057.

This source construction regenerates the old formula as part of building the new formula; it does not replay the old clone controls or literal receiver. The existing source and archived run artifacts remain unchanged.

### Signed cardinality encoding

`lower(instance, literals, minimum, guard)` applies the frozen weighted missing-count totalizer with unit weights and bound `len(literals) - minimum`. Interpreting each local primary variable as the truth of its supplied signed literal makes the totalizer constraint exactly “at least `minimum` supplied literals are true.” The remapping preserves the sign of every local occurrence, including negative input literals. Each local auxiliary is mapped above the current global maximum, and the maximum is advanced by precisely the number of newly allocated auxiliaries. The selector and all earlier primary or auxiliary variables remain disjoint from these ranges.

Each encoded clause receives the supplied guard literal as a disjunct. A positive selector guard makes the clause vacuous when the selector is true and activates the constraint when it is false. A negative selector guard has the reverse effect. Every clause of each guarded encoding is treated consistently, including the final bound clause. In an inactive branch, the fresh auxiliaries impose no condition on the primary variables.

`interval()` encodes its lower bound directly and its upper bound by requiring at least \(n-\mathrm{hi}\) of the negated input literals to hold. Since negation changes a count \(s\) into \(n-s\), this is exactly the stated upper bound. Both component encodings receive the same guard and have disjoint fresh auxiliary ranges.

Merge records are remapped in their original construction order. Their output variables remain positive fresh auxiliaries, while signed input nodes retain their meaning. The frozen `canonical_extension()` therefore provides the intended exact threshold values for the prescribed controls, including controls whose guarded bound is inactive.

### Mathematical cut mapping

The source constructs twelve loop variables for each link, twelve outgoing variables for each label, and the twelve cross variables from the original edge-ID map. The unconditional four-loop constraint at \(x\), both selector branch domains, and the true-branch degree sum match the reviewed table exactly.

Each old-deletion input is constructed from the two links' eleven pairs with \(j\ne i\), followed by the one cross variable at \(i\). Its assertion checks that all 23 IDs are distinct; the call uses threshold thirteen and no guard. The direct pair cuts iterate over `combinations(range(12), 2)`, so no loop is accidentally subjected to the nonloop \(Z\)-absence rule. The 198 direct pair clauses and twelve global common-loop clauses have precisely the signs reviewed above. No additional frontier condition is inserted.

### Fixed preflight scope

The new preflight prescribes exactly 96 guarded-cardinality controls:

\[
4\text{ size/threshold pairs}\times2\text{ input signs}
\times2\text{ guard signs}\times2\text{ guard values}
\times3\text{ boundary counts}=96.
\]

The size/threshold pairs are \((12,4),(12,6),(23,13),(24,7)\). Each is checked at threshold minus one, threshold, and threshold plus one. The primary values are chosen so that the supplied signed literals have exactly the specified truth count. The expected result is the disjunction of the guard literal's truth and satisfaction of the lower bound. Both positive and negative guards, and active and inactive bounds, are therefore exercised.

These controls test the generic new signed and guarded remapping near its boundary; they do not enumerate all cardinality assignments or claim that the strengthened target has a satisfying control. The composition used by `interval()` is justified by the source argument above. After those controls, the preflight builds the strengthened formula once, checks the retained original counts and selector ID, and records the new counts and dependency hashes. It makes zero calls to the original receiver, zero replays of the original model controls, and zero native solver calls.

No launch-blocking source issue was found. The adapter's declared controls are ready for the separately reviewed launcher to run within the existing allocation. Their execution status remains unclaimed in this source review.
