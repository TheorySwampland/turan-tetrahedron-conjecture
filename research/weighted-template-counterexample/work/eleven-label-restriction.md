# Eleven-label restriction cut

Six focused searches with stronger deletion inequalities returned `UNKNOWN`. They cover five of the 24 previously unresolved degree profiles, including all three profiles with $W=246$. No new template or eleven-label exclusion was obtained. The current finite conclusion remains $W_{11}\leq246$, and all 24 profiles remain unresolved; this batch does not establish $W_{11}\leq245$ or $W_{11}\leq244$.

[The result inventory](eleven-label-restriction-result.json) records every remaining profile, links the six censored runs, and separates research CPU from calibration. [The independent review](eleven-label-restriction-review.md) checks the formulas and retained calibration proofs. The frozen predecessor encoders and certificates are unchanged.

## Bound

Use the notation of [the residual branch derivation](next-finite-branch.md): prescribed outdegrees $d_v$, arc count $A$, star count $S=\sum_v\binom{d_v}{2}$, maximum extra deletions $L$, target $T_0=\binom n3-S-L$, and $W_0=A+2T_0$. An arc variable $x_{uv}$ represents $u\to v$; $e_t$ is an additional missing eligible triple, and $z_t$ says that triple $t$ is absent. A triple contains at most one outgoing two-star, so with canonical extra variables the number of absent triples through $v$ is

$$
\binom{d_v}{2}+\sum_{u\ne v}(d_u-1)x_{uv}+\sum_{t\ni v}e_t.
$$

All runs retain the earlier ordinary vertex-deletion cut with $T_{10}\leq75$. They also use the full-template bound $W_{10}\leq184$ established in [the ten-label certificate](ten-label-near-threshold.md). Deleting $v$ removes $a_v=d_v+\sum_u x_{uv}$ arcs and $t_v$ distinct triples. Consequently $W-a_v-2t_v\leq184$ gives the additional necessary inequality

$$
\sum_{u\ne v}(2d_u-3)x_{uv}+2\sum_{t\ni v}e_t
\leq 2\binom{n-1}{2}-W_0+184+d_v-2\binom{d_v}{2}.
$$

These inequalities preserve existence for the predecessor encoding: choose $e_t$ only on eligible missing triples. They also remain valid for its redundant extra variables. If $q$ counts actual extra missing eligible triples and $R$ counts extra variables on already forced absent triples, the budget gives $q+R\leq L$. The actual score exceeds $W_0$ by $2(L-q)$, covering the increase of at most $2R$ in any vertex row. The independent review gives this slack argument in detail.

The optional ordinary pair cut uses $T_9\leq54$. Let $B_{uv}$ count absent triples meeting $\{u,v\}$ and $J=\binom n3-\binom{n-2}3$. The remaining nine labels have $T-J+B_{uv}$ distinct edges. Hence

$$
\sum_{t:\,t\cap\{u,v\}\ne\varnothing}z_t=B_{uv}\leq J-T_0+54.
$$

For this batch, $n=11$, $T_0=102$, $J=81$, and the bound is 33. The formula counts each meeting triple once. The full pair-deletion inequality is documented in the earlier derivation but was not encoded or searched in this batch.

## Encoding

[The new restriction encoder](eleven_label_restriction.py) imports the frozen vertex encoder and appends the full vertex cuts plus an optional set of ordinary pair cuts. Each weighted row uses a balanced totalizer truncated at its forbidden threshold. Negative coefficients are normalized by complementing the corresponding literal and shifting the bound. A coefficient of $c>0$ uses $c$ repeated copies of the same leaf literal, truncated when larger than the forbidden threshold. Forward implications force every attained threshold; assigning the true partial thresholds proves completeness. The final forbidden-threshold unit clause imposes the row bound.

The `all` pair mode adds all 55 inequalities. The `degree-representative` mode chooses the first labeled pair of each unordered degree type. The latter is a weaker necessary condition, not an assertion that its selected inequalities imply all pair inequalities. Every added inequality is true for every genuine template satisfying the stated nine-label bound. Thus selecting a subset cannot discard a template orbit, even when the chosen subset is not invariant under the equal-degree lex symmetry.

[The separate exact-extra wrapper](eleven_label_exact_defect.py) preserves the restriction formula and adds $e_t\Rightarrow\neg s$ for each of the three potential star variables $s$ on $t$. It also imposes $\sum_t(-e_t)\leq-L$, using the same audited weighted totalizer. Together with the predecessor's upper bound, this gives $\sum_t e_t=L$. The variables are now canonical, the chosen distinct-edge count is exactly $T_0$, and a returned witness is checked against exact $K=3W_0$ by the full receiver.

The wrapper's existence-equivalence statement requires $T_0\geq0$. Starting with any legal template having at least $T_0$ distinct edges, delete distinct edges until exactly $T_0$ remain, preserve all arcs, and set $e_t$ precisely on the additional missing eligible triples. Deletion preserves legality; the resulting template still satisfies all full and ordinary restriction bounds. Arc-only lex symmetry remains valid because its equal-degree relabeling orbit has a least arc vector, and all necessary inequalities apply to that representative. This proves that canonical exact extras preserve existence in the intended branches. The frozen source docstring should be read with this nonnegative-target qualification: for example, degrees $(0,1,2)$ on three labels and $L=1$ have $T_0=-1$; the earlier at-most formula may be satisfiable, while the exact-extra formula is necessarily unsatisfiable. No research run in this batch uses a negative target.

## Search

Each research job used one CaDiCaL worker with an eight-second native wall limit, below the allocated ten-CPU-second and thirty-wall-second per-job ceilings. The inherited runner enforces an additional outer termination deadline and a 100 MB working proof cap. Every live handle was followed to terminal status. Incomplete proof streams were discarded after recording their sizes; CNF, solver log, status, source and CNF hashes, and observed CPU remain available.

| Profile | Additional condition | Variable | Clause | Status | Solver CPU second |
| --- | --- | ---: | ---: | --- | ---: |
| A42T102 p05 | Full vertex | 17,445 | 62,335 | UNKNOWN | 7.975145 |
| A42T102 p08 | Full vertex, representative pair | 20,125 | 74,170 | UNKNOWN | 7.972091 |
| A42T102 p07 | Full vertex, all pair | 43,763 | 208,563 | UNKNOWN | 7.905549 |
| A42T102 p05 | Full vertex, representative pair, exact extra | 21,530 | 93,406 | UNKNOWN | 7.856559 |
| A41T102 p22 | Full vertex, representative pair, exact extra | 21,245 | 89,763 | UNKNOWN | 7.934623 |
| A41T102 p10 | Full vertex, representative pair, exact extra | 22,981 | 103,347 | UNKNOWN | 7.892266 |

The six solves consumed 47.536233 native CPU seconds. There was no research proof to check. The remaining allocation was left unused after these mechanism tests supplied no new SAT witness or certified exclusion; a sweep of all 24 profiles was not run. The two A41 probes targeted possible subcritical templates that could subsequently be reweighted, while the three A42 profiles were the priority for a stronger uniform bound.

The small calibration used an impossible four-label target and legal four-label witnesses of $K=30$ and $K=33$. The exact-extra variant was calibrated on the impossible target and the exact $K=30$ case. Both calibration UNSAT proofs were checked and retained in compressed form; they certify only their small formulas. Independent review adds exhaustive fixed-assignment, signed-counter, symmetry, and native SAT checks, with its own resource accounting.

## Replay

Use `uv run --no-project python` with the unit's existing Python source path; no package was added. The native versions remain CaDiCaL 3.0.1 and the previously recorded DRAT-trim commit. Each JSON record contains exact command arguments and source hashes. A representative invocation is:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv PYTHONPYCACHEPREFIX=/private/tmp/weighted-template-pycache uv run --no-project python research/weighted-template-counterexample/work/eleven_label_exact_defect.py --degrees 3,3,3,3,4,4,4,4,4,5,5 --extra-deletions 1 --ordinary-previous-bound 75 --full-previous-bound 184 --ordinary-pair-bound 54 --pair-selection degree-representative --prefix <new-output-prefix> --seconds 8 --checker-seconds 4
```

Use a fresh prefix to avoid overwriting a censored run. The independent review helper regenerates the CNF before replaying any retained proof. The finite profiles in this investigation remain a scoped search family; no support-size or denominator ceiling is imposed on the original counterexample task.
