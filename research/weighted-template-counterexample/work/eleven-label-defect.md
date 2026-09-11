# Eleven-label defect search

The continuation below the excluded strict-counterexample branch obtained sixteen further certified degree-profile exclusions. Twenty-four profiles remain unresolved after bounded solver attempts. No new SAT template was found in the eleven-label search, and the proved global upper bound remains \(K\leq738\). The cyclic baseline \(K=732\) is not proved optimal.

This campaign tests the three residual count pairs \((A,T)=(42,102),(43,101),(41,102)\), with scores \(W=A+2T=246,245,245\), respectively. The [independently derived profile inventory](next-finite-branch-result.json) contains 41 degree multisets before its necessary vertex filter; one is excluded by that filter and forty are ready for SAT. Every ready profile received a bounded vertex-cut attempt. The [case manifest](eleven-label-vertex-result.json) retains the complete profile data, exact status, and result path, including all UNKNOWN results.

## Small deletion allowance

For a fixed degree multiset, the number of outgoing two-stars is the exact integer

\[
S=\sum_v\binom{d_v^+}{2}.
\]

Anti-reciprocity makes those stars correspond to different ineligible triples, so the eligible set has \(\binom n3-S\) triples. The [defect encoder](eleven_label_defect.py) permits at most \(L\) additional missing triples, giving the lower target

\[
T_0=\binom n3-S-L,
\qquad K_0=3\sum_v d_v^++6T_0.
\]

It imports the frozen [saturated encoder](eleven_label_solver.py), retains every arc, anti-reciprocity, exact degree, star-equivalence, and symmetry clause, and replaces only its quartet clauses. For each triple \(t\), an extra-deletion variable \(e_t\) and an absence variable \(b_t\) satisfy

\[
b_t\longleftrightarrow
\left(e_t\lor\bigvee_{a\in t}y_{a;t\setminus\{a\}}\right).
\]

Each quartet must have at least one absent face, expressed by the disjunction of its four \(b_t\) variables. A small sequential counter imposes \(\sum_t e_t\leq L\). Its prefix thresholds are forced by carrying a previous threshold or adding the current true literal to the preceding threshold; the final threshold \(L+1\) is forbidden. Forward implications suffice: exceeding the bound forces a contradiction, while actual prefix counts give a satisfying extension whenever the bound holds.

An extra-deletion variable on an already ineligible triple is redundant and may be cleared. Consequently every legal template with the prescribed degrees and at least \(T_0\) distinct edges has a representation: select extra deletions exactly at its absent eligible triples. This proves completeness for the specified branch. Equal-degree arc-vector symmetry remains valid because the same vertex permutation extends to every star, absence, and deletion variable.

Every SAT model is decoded to a complete template with unit weights. Its actual extra missing eligible triples are counted, and the independent reception checker verifies all four-label multisets and the exact score. The decoder does not infer acceptance from solver status alone.

## Ordinary vertex-deletion bound

Two initial uncut probes exhausted ten-second limits. A separate [vertex-cut wrapper](eleven_label_vertex.py) then added a necessary inequality derived from the reported ordinary bound \(\operatorname{ex}_3(10,K_4^{(3)})\leq75\); this dependency is explicit in every result. The two earlier encoder sources remain unchanged.

More generally, let \(B\) bound the ordinary extremal number on \(n-1\) labels. The number of ineligible triples containing a vertex \(v\) is exactly

\[
\binom{d_v^+}{2}+\sum_{u\to v}(d_u^+-1).
\]

The first term counts stars centered at \(v\), and the second counts stars centered elsewhere with \(v\) as a leaf. They cannot overlap because a triple has at most one star center. With canonical extra-deletion indicators, the distinct-edge degree of \(v\) is therefore

\[
t_v=\binom{n-1}{2}-\binom{d_v^+}{2}
-\sum_{u\to v}(d_u^+-1)-\sum_{t\ni v}e_t.
\]

Since \(T-t_v\leq B\) and \(T\geq T_0\), every desired template satisfies

\[
\sum_{u\to v}(d_u^+-1)+\sum_{t\ni v}e_t
\leq\binom{n-1}{2}-T_0+B-\binom{d_v^+}{2}.
\]

The wrapper encodes each weighted row by repeating an incoming-arc literal \(d_u^+-1\) times and each incident extra-deletion literal once in a sequential counter. If \(d_u^+=0\), its outgoing arcs are already false, so its nominal coefficient \(-1\) can be replaced by zero without effect. These are conditional derived constraints, not an additional conjecture or a silent change to the uncut model.

The profile \((2,4^{10})\), with \(L=2\), illustrates the effect: its uncut ten-second run was UNKNOWN, whereas the vertex-cut version was UNSAT in 1.08 solver CPU seconds, with its proof checked in 0.55 CPU seconds.

## Outcome

| Count pair \((A,T)\) | Ready profile | Checked UNSAT | UNKNOWN |
| --- | --- | --- | --- |
| \((42,102)\) | 8 | 5 | 3 |
| \((43,101)\) | 2 | 2 | 0 |
| \((41,102)\) | 30 | 9 | 21 |
| Total | 40 | 16 | 24 |

The filtered-out forty-first profile belongs to \((41,102)\) and is recorded separately in the mathematical inventory. Both \((43,101)\) profiles are excluded. The other two count pairs still have unresolved degree profiles, so the computation does not prove the stronger bound \(W\leq244\) or \(K\leq732\).

All forty ready profiles received a vertex-cut attempt. The first probe used a five-second limit, most later probes used three seconds, and the final remaining profile used one second under an explicitly extended cut-specific budget. UNKNOWN means only that the stated run did not finish. Earlier UNKNOWN runs were retained when a different, stronger formula subsequently closed the same profile.

Three small defect calibrations produced the expected results: the four-label degree profile \((1,1,1,1)\) is impossible with \(L=0\) and admits \(K=30\) with \(L=1\); \((2,1,1,1)\) with \(L=0\) admits \(K=33\). The vertex-cut wrapper also received the \(K=30\) calibration template. These small SAT examples calibrate decoding; they are not eleven-label search candidates.

## Verification and resource

The [defect review](eleven-label-defect-review.md) independently checks the quartet replacement, star indexing, counter, symmetry, and decoder, including 49,110 fixed assignments, 440 native cases, and 11,559 decoder checks. The [vertex review](eleven-label-vertex-review.md) checks the derived inequality, repeated-literal weights, and retained proof artifacts. Result files store the three producer hashes, exact CNF hash, proof hashes, native commands, resource use, and explicit ordinary-bound premise.

The vertex-cut campaign used 80.068 solver CPU seconds and 87.787 CPU seconds including its initial proof checks. The two earlier uncut probes used 19.259 solver CPU seconds, giving 99.326 residual solver CPU seconds in total, within the allocated 100 seconds. Independent review and Python overhead are recorded separately. An additional allowance of up to twenty native CPU seconds was authorized for the necessary independent replay of retained proofs, with no further SAT search. The [resource manifest](eleven-label-defect-result.json) records actual totals rather than treating the allowance as consumed work.

All native searches are terminal. Incomplete proofs were counted and removed; completed proofs were checked, trimmed, compressed, and retained. No dependency was installed, and the earlier committed saturation proof source was preserved byte for byte.

## Reproduction

One concrete vertex-cut branch can be reproduced from the repository root with:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv \
PYTHONPYCACHEPREFIX=/private/tmp/weighted-template-pycache \
uv run --no-project python research/weighted-template-counterexample/work/eleven_label_vertex.py \
    --degrees 2,4,4,4,4,4,4,4,4,4,4 --extra-deletions 2 \
    --ordinary-previous-bound 75 --seconds 5 --checker-seconds 3 \
    --prefix research/weighted-template-counterexample/work/eleven-label-vertex/reproduction
```

[eleven_label_vertex_campaign.py](eleven_label_vertex_campaign.py) reads the recorded profile inventory and enforces solver and combined native CPU budgets. It skips existing terminal result files, including UNKNOWN results; use a fresh output directory for a fresh campaign. Independent replay commands are documented in the reviews.
