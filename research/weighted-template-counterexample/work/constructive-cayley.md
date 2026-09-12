# Constructive group-action pilot

This route chooses every repeated-edge orbit and every distinct-triple orbit jointly under a prescribed finite group action. It fixes no missing-pair graph and imposes no neighborhood of the cyclic equality template. The equality template is a reception and scoring control only. The single native pilot ended UNKNOWN at its six-second wall limit. No strict counterexample was produced; the best retained density remains \(5/9\).

The historical [uniform enumeration](enumeration.md), [exact fixed-weight solver](exact-solver.md), and [multiple-center insertion analysis](multi-center.md) use different search restrictions. A targeted search of their surrounding Markdown and Python sources found no earlier translation-invariant or diagonal-group-action campaign. This is a statement about the retained artifacts, not a novelty claim about the literature.

## Rejected regular action

For the translation action on \(\mathbb Z_{12}\), a repeated edge \(aab\) belongs to the distance variable \(r_{b-a}\). The eleven distance variables are selected jointly with nineteen distinct-triple orbit variables: eighteen orbits have size twelve and one orbit, the translates of \(\{0,4,8\}\), has size four. Thus

\[
K=36\sum_{d=1}^{11}r_d+72\sum_{i=1}^{18}t_i+24s.
\]

The constraint on \(aabb\) gives \(r_d+r_{-d}\le1\), including \(r_6=0\). Every attainable numerator is a multiple of twelve, so a strict improvement over \(K=960\) requires \(K\ge972\). The existing [finite transfer](finite-bound-transfer.md) gives \(K\le969\) for all uniform twelve-label templates under its stated ordinary finite-bound premise. Consequently this model was rejected before any solver invocation. The updated [finite branch](next-finite-branch.md) gives the stronger bound \(K\le966\), but is unnecessary for the rejection.

The known equality control has classes determined by the residue modulo three, repeated distances \(R=\{1,4,7,10\}\), and macrotypes \(AAB,BBC,CCA,ABC\). Its [complete literal template](constructive-cayley-regular-control.json) passes every one of the 1,365 four-label multisets and has exactly \(Q=12,K=960,9K-5Q^3=0\).

## Replacement action

Use labels \((i,x)\in\{0,1,2,3\}\times\mathbb Z_3\), encoded by \(3i+x\), and let the generator send every \((i,x)\) to \((i,x+1)\). This diagonal \(C_3\) action is global and has four vertex orbits. All weights remain one. It has

* 44 repeated-edge orbits, each of size three;
* 72 distinct-triple orbits of size three;
* four fixed distinct triples, one full row each.

For the numbers \(a,t,s\) of selected orbits of these three kinds,

\[
A=3a,\qquad T=3t+s,\qquad K=9a+18t+6s.
\]

The objective has greatest common divisor three. The integer strict target is therefore \(K\ge963\), with density \(107/192\) and exact margin at least 27. This avoids the regular action's impossible score jump.

The existing twelve-label necessary count restrictions leave \((A,T,K)=(51,135,963)\) possible for this action. Row regularity forces row outdegrees \((4,4,4,5)\), up to row order: \(\sum d_i=17\) and \(3\sum_i\binom{d_i}{2}\le85\), whose only row-degree multiset has star count 84. A putative strict witness consequently has exactly one further missing distinct triple. The extra missing set is invariant, so this triple is a fixed full row. Every full-row triple is free of an outgoing two-star, because its internal invariant arcs are empty or a directed three-cycle. Hence the surviving orbit counts are \((a,t,s)=(17,44,3)\). These deductions establish that the action survives the existing count screen; they neither construct a template nor assert realizability.

None of these count restrictions is added to the solver. It receives every choice of the 120 orbit variables subject solely to complete legality and the strict score target. The [literal replacement control](constructive-cayley-four-cycle3-control.json) is the same edge set as the regular control and has \((a,t,s)=(16,44,4)\), \((A,T)=(48,136)\), and \(K=960\).

## Complete legality

There is one Boolean variable for every orbit of an allowed three-label multiset; \(aaa\) is absent by construction. For each pair \(a,b\), impose the clause forbidding simultaneous \(aab\) and \(abb\). For each center \(a\) and distinct other labels \(b,c\), impose the clause forbidding \(aab,aac,abc\) simultaneously. For each four distinct labels, forbid the simultaneous presence of its four triples. Replace each edge by its orbit variable and deduplicate literals and clauses.

This is exactly the original multiset predicate. Multiplicity patterns \(aaaa\) and \(aaab\) contain an absent \(aaa\); \(aabb\), \(aabc\), and \(abcd\) are the three specified clause families. The source enumerates all labels before orbit projection, so stabilizers cannot cause a lost constraint. For the replacement action the result has 22 opposite-pair clauses, 220 centered-star clauses, and 165 four-distinct clauses, totaling 407 legality clauses.

The objective uses an exact weighted unary totalizer on missing orbit variables, dividing all coefficients by three. Since all available orbit edges total \(K=1716\), the strict objective is missing cost at most \(572-321=251\). The complete instance has 3,692 Boolean variables and 115,030 clauses, including the totalizer auxiliaries. Forward threshold propagation is sound because two reached child thresholds force their summed parent threshold. It is complete for an upper bound because the actual missing costs provide a satisfying threshold assignment whenever the sum is within the bound. No floating-point acceptance is used.

## Preflight and pilot

[constructive-cayley.py](constructive-cayley.py) and [its preflight record](constructive-cayley-preflight.json) retain the model, exact orbit counts, source hashes, direct full-multiset clause projection, canonical totalizer assignment checks, and both complete controls. A separately written source audit must pass for the exact source hash before the program permits the single pilot. The pilot refuses to overwrite an existing result, including a retained interrupted run.

The prescribed pilot uses the installed CaDiCaL 3.0.1, seed 2026091201, one worker, and no new package. The native solver is bounded to six CPU seconds and six wall seconds; an outer seven-second monitor also measures RSS. A completed UNSAT proof can receive one CPU second of independent DRAT-trim checking, provided the measured invocation CPU leaves at least 1.5 seconds. The monitor combines completed child CPU, producer CPU, and live solver CPU and stops at 9.5 seconds with a half-second reserve. Producer overhead plus native usage is checked against the corrected invocation's ten-CPU-second budget. The 200,000,000-byte combined-memory budget is enforced by polling and checked afterward with peak RSS measurements, rather than claimed as a hard allocation guarantee. A twenty-million-byte proof file limit prevents large trace output. UNKNOWN, signals, timeouts, monitor failures, unchecked proofs, exact commands, and resource measurements are retained as such.

The [first launch record](constructive-cayley-pilot.json) reports `LAUNCH_FAILED_BEFORE_EXEC`: this macOS runtime rejected the advisory `RLIMIT_RSS` setting inside Python's child setup, so CaDiCaL never executed. A direct non-solver diagnosis confirmed that the CPU and file-size limits work and the RSS call raises `ValueError: current limit exceeds maximum limit`. The [exact failed source](constructive-cayley-launch-failed.py), [its source audit](constructive-cayley-launch-failed-audit.json), the original CNF, and the empty native log remain preserved. Original native status, model, and solver statistics are explicitly null. The corrected producer drops that unsupported advisory call, keeps the actual RSS monitor, and uses fresh `constructive-cayley-pilot-corrected.*` paths and an exclusive result reservation. This correction permits the first native SAT search and does not rerun any search trajectory.

Before native execution, the research lead explicitly revised this route's accounting allocation from ten to twenty CPU seconds because the historical setup/diagnostic aggregate had not been retained. The corrected invocation retains its own ten-CPU-second guard and unchanged native six-plus-one-second caps. Historical aggregate and total route CPU remain null; no inferred prior charge is added to the known measured subtotal. In particular, this record makes no claim to have measured the historical total within either allocation. There were six producer preflight invocations, one setup failure before native execution, and two dedicated resource-diagnostic subprocesses: the Python limit probe and a `ps` output-format probe. The retained [final preflight source](constructive-cayley-preflight-source.py) resolves its saved source hash, and the final resource-only audit checks that the mathematical functions are unchanged instead of rerunning historical work to estimate its resource use.

Any SAT model must be expanded to a complete literal template and pass the unchanged [template.py receiver](template.py), its exact score, and the strict inequality before being called a candidate. Full multiset legality then implies every ordinary blow-up is tetrahedron-free, and its edge density tends to \(K/12^3\). No proof about the unrestricted conjecture follows from this finite pilot's failure.

From the repository root, regenerate the reversible preflight with:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv PYTHONPYCACHEPREFIX=/private/tmp/weighted-template-pycache uv run --no-project python research/weighted-template-counterexample/work/constructive-cayley.py preflight
```

The independently audited one-time pilot command is the same command with `pilot` in place of `preflight`; the stored result guard intentionally prevents an accidental second search.

## Frozen result

The [corrected result](constructive-cayley-pilot-corrected.json) records UNKNOWN, native return code zero, and 147,796 conflicts at the native six-second wall limit. Its [log](constructive-cayley-pilot-corrected.log) reports 5.99 native process CPU seconds; the parent measures 6.357841 CPU seconds including its own preparation and the native/resource-monitor children. The sum of producer and child peak RSS is 124,190,720 bytes, within the 200 MB monitored boundary. No proof checker ran. The 15,247,111-byte partial binary DRAT trace is retained as interrupted-run provenance and is explicitly not an UNSAT certificate. The original and corrected CNFs are byte-identical.

The [ledger](constructive-cayley-ledger.json) distinguishes six producer preflights, three full independent mathematical audits, two independent resource-only audits, two further delegated mathematical diagnostics, one failed setup, two dedicated resource-diagnostic subprocesses, and exactly one native SAT search. The five main-auditor runs recorded a CPU subtotal of 0.200298 seconds, excluding interpreter startup and the delegated diagnostics; the historical aggregate remains unknown. The [final independent audit](constructive-cayley-audit.json) binds the final producer and receiver hashes and verifies the unchanged mathematical functions against the preserved earlier source.

This pilot supplies a ready, fully audited joint orbit model and a censored construction attempt. It does not exclude the diagonal action, general twelve-label templates, or the unrestricted counterexample objective. Further construction work would require a newly scoped computation or a different mathematical mechanism; no second seed or native extension belongs to this record.
