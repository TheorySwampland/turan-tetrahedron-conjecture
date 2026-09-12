# Row mass execution review

## Initial execution status

**PASS for the retained evidence; the mathematical status remains `UNSAT_UNCHECKED`.** Lacia read the actual preflight, pilot, timing, solver, and checker records without importing mathematical modules, enumerating assignments, running a native solver, or replaying the proof. The complete solver trace has not yet passed a successful retained check in the scope of this initial review. No flat-row-gradient theorem or counterexample is claimed.

The formula is the [statically reviewed](row-mass-source-review.md) target on the fixed unit-weight red/blue/red/blue seed: complete old-pair link legality, \(W\ge80\), and at least one row coefficient \(h_r\ge21\). It contains no additional finite frontier cut. The [analytic preflight](row-mass-preflight.md) supplies the conditional interpretation and exact counterexample conversion, while the original checked link maximum supplies \(W\le80\).

## Artifact and preflight

All 19 source-archive, dependency, analytic-premise, result, CNF, and trace references in the two launcher records match their retained files, covering 13 distinct paths. The current model and launcher equal both corresponding preflight and pilot archives byte for byte. The recorded mathematical dependency hashes in the preflight result also match. Archived Python sources parse as AST and JSON records parse; no source was imported. The installed native binary hashes match their recorded values without either binary being executed by this audit.

The preflight is PASS and records four clone matrices equal to \(5J\), 32 clone-selector threshold controls, 24 synthetic guarded-row controls, and one literal receiver object covering 1,820 four-label multisets. The synthetic assignments are guard controls, not legal template fixtures. The actual received weighted clone is valid with \(Q=511\), \(K=74128500\), margin \(-7655\), and `counterexample: false`. The preflight records zero native solver calls.

The retained CNF has 1,581 variables and 10,586 clauses. Its header, clause count, terminating zeros, and literal ranges agree with the records. The original link formula accounts for 901 variables and 8,157 clauses; selectors 902 through 905 precede the added guarded auxiliaries. The primary map has 78 old pairs. These are artifact checks, not formula regeneration.

The native log identifies CaDiCaL 3.0.1, reads the matching CNF header, displays requested seed 6091206 unchanged, reports `s UNSATISFIABLE`, and exits 20. The resulting 13,278,986-byte trace matches its recorded SHA-256 and is marked complete. It is below the retained 20,000,000-byte file-size cap.

The first checker was invoked on that CNF and trace with a six-second CPU limit. Its recorded return is −24, corresponding to `SIGXCPU`. The retained checker log is exactly zero bytes, so it provides no parse, progress, or `VERIFIED` evidence. Its `censor_reason: null` only means that the parent monitor did not record its own censor trigger. This is a censored verification attempt, not a successful check or evidence that the trace is invalid. The original pilot status correctly remains `UNSAT_UNCHECKED`.

## Resource and proposed recovery

The preflight's external user-plus-system time is 0.15 CPU seconds; the pilot, including the censored checker, uses 12.47. Their complete-command total is 12.62 seconds at the recorded precision, within the original sixteen-second allocation. There has been one preflight, one solver call, and one checker call. The pilot's 12.431298-second body interval is included in its external time and is not another charge. The preflight's model and launcher intervals likewise overlap its complete command.

The maximum recorded combined producer/child RSS upper bound is 123,305,984 bytes, consisting of maxima 43,597,824 and 79,708,160 bytes. It is below the 200,000,000-byte allowance and is not an exact simultaneous peak. The external time record's child-dominated RSS value must not replace this combined upper bound.

Before any recovery, the research lead explicitly revised the route allocation from sixteen to twenty-six CPU seconds solely to check the already completed proof. The proposed single recovery has a ten-second checker CPU limit, eleven-second outer wall limit, and 11.5-second body allowance. The existing 12.62-second charge remains included, and complete external recovery timing must determine the eventual total. The original records keep their original sixteen-second allocation. No new solver, model generation, preflight, or automatic additional retry is authorized by that recovery plan. Recovery source review and an actual successful check remain separate requirements; neither is supplied or implied by this initial evidence audit.

## Initial evidence pin

| File | SHA-256 |
| --- | --- |
| [Preflight launcher record](row-mass-preflight-run.json) | `18be511473b54621e889253fd3e73db78adae2b421f4e327e39ff01dceab95a5` |
| [Preflight result](row-mass-preflight-result.json) | `a2678a0af4e3653184317903f4c0213adac19497a48559267b8178fd7eb71cea` |
| [Initial pilot record](row-mass-pilot-run.json) | `60017999e783fcefd4f8982e54ab4c4047c4680c4d5d26b4c018e7b640b8b4a7` |
| [CNF](row-mass-pilot.cnf) | `5b133c8c8fb5a704d851063505efce4da88b9f83cfb85f46aa77bc3facc51118` |
| [Complete unchecked trace](row-mass-pilot.drat) | `e1606121f1dc9e6e3544268de18ca357b159a16e2c3208a40f932af493224d37` |
| [Solver log](row-mass-pilot.log) | `b4055d746e99df310ea66fb09a0f89887b48832098beafac101b999ef5a6d3cd` |
| [Empty censored checker log](row-mass-pilot-check.log) | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| [Preflight external time](row-mass-preflight.time) | `c1b35e74db91317cf5634a65104255c28de0f288da49b287487da075b56888f7` |
| [Pilot external time](row-mass-pilot.time) | `4daf8cde3cfd273cbf8f0fc2ea8512f9dcc80d1bc829f9e7823f3d184f850dfb` |
| [Frozen source review](row-mass-source-review.md) | `0e6886e0ce962be93df52c258d34eb1fb1580fdc5227b31643fca83d0b15e9b9` |

## Verified recovery

**Recovery evidence PASS; the retained proof is now `UNSAT_VERIFIED`.** The initial review above remains the record before recovery. Its pre-append SHA-256 is `50c1b4b4c88b8403d356adad23621281276f77f42df3e42a5fa36f3ba8c13e5e`; the original pilot record still says `UNSAT_UNCHECKED`, and the first checker's empty log and return −24 remain unchanged.

Lacia read the [recovery result](row-mass-proof-recovery-result.json), native log, external time, complete recovery source, and [static recovery review](row-mass-recovery-review.md). All five pinned recovery inputs match their current files, including the original pilot record, CNF, and trace. The recovery source equals its archived snapshot and its recorded source hash. The checker binary and new log hashes match the result. Source parsing and hash inspection involved no mathematical module import or native replay by this audit.

The recovery checker returned zero with `s VERIFIED`. Its log explicitly parsed 1,581 variables and 10,586 clauses and read 13,278,986 proof bytes. These match the unchanged CNF and complete trace pinned in the initial section. The source performs an unchanged-input check after the checker returns, and the final result records `proof_verified: true`. The recovery added one checker-only execution, with no model generation, preflight repetition, or solver rerun.

The complete-command resource record is now:

| Command | Complete CPU seconds |
| --- | ---: |
| Original preflight | 0.15 |
| Original pilot, including first censored checker | 12.47 |
| Checker-only recovery | 6.72 |
| Total | 19.34 |

The total is above the original sixteen-second allowance and within the explicitly revised twenty-six-second allowance. There was one preflight, one solver call, and two checker calls, including the first SIGXCPU termination. The recovery's 6.685554-second body interval is contained in its 6.72-second complete-command time. Its combined RSS upper bound is 118,800,384 bytes; the route maximum remains 123,305,984 bytes from the initial pilot. The allocation revision and the first checker's cost remain part of the record.

## Verified theorem scope

The successful proof excludes the reviewed CNF target. For any legal link with unit-row score \(W(\mathbf1)=80\), its integer row coefficients sum to 80. None can be at least 21, so all four equal 20. This is the verified flat-gradient conclusion.

Lacia also read the complete [mechanism note](row-mass-mechanism.md) and its [independent analytic review](row-mass-mechanism-review.md). The weighted transfer uses the literal row-pair inequalities \(a_r\le5\) and \(a_r+b_{rs}\le10\). At flat gradient, \(C=5J-A\) has zero row sums; these inequalities force its negative Laplacian weights to form a matching. The displayed decomposition into squares proves \(C\succeq0\). Thus every such score-80 link satisfies

\[
W(z)\le5\Bigl(\sum_rz_r\Bigr)^2
\]

for every positive old row-mass vector, with the same mass in all three columns of each row and all old edges retained. Adding one positive-weight label with this link and with every \(xxi\) omitted has, for \(S=\sum_rz_r>0\) and new weight \(t>0\),

\[
9K-5Q^3
=27t\bigl[W(z)-5S^2\bigr]-45St^2-5t^3<0.
\]

The boundary condition here is the link's score 80 at unit row masses. Links with a lower unit-row score, outgoing repeated additions \(xxi\), and changes to the old edge relation are outside this weighted theorem.

No external \(b_{13}\) cut occurs in the gradient CNF or in the literal row-pair and positive-semidefinite transfer. The accepted thirteen-vertex bound appears in the optional saturated-diagonal refinement of the historical analytic preflight; that refinement is unnecessary for this final conclusion. The retained seed definition, equality identity, complete Boolean encoding, checked proof, and analytic matrix argument are the relevant dependencies. The ordinary counterexample goal remains unresolved.

## Recovery pin

| File | SHA-256 |
| --- | --- |
| [Recovery result](row-mass-proof-recovery-result.json) | `dff20898b189fd2d65b680fc926d40a6bca3381b7b3ad2a64137f7828dbbb38d` |
| [Verified recovery log](row-mass-proof-recovery.log) | `7ea828e4c2844dabaa720594ef1078d7e77f1d40ee5c48c38394b40714ff6ac2` |
| [Recovery external time](row-mass-proof-recovery.time) | `b32d61a4cde4e0f7646b9ed736e2faacb1fc53b503975f760498c4f16e77689a` |
| [Recovery source](row-mass-proof-recovery.py) | `a79a2fcf932306a542597220b86b05534050d08c1c2976dce41280761a878768` |
| [Archived recovery source](row-mass-proof-recovery-snapshot.py) | `a79a2fcf932306a542597220b86b05534050d08c1c2976dce41280761a878768` |
| [Static recovery review](row-mass-recovery-review.md) | `faddbc80ac6faee98127b6dfdc164d7d49f5d7a92886cb074cc361f9d0a335c3` |
| [Analytic mechanism](row-mass-mechanism.md) | `c986ddf74433d838cd01adde98f73197ab5ab0e48254f085ab535fcd189c1afa` |
| [Independent mechanism review](row-mass-mechanism-review.md) | `e4855845ad92210198289427a3d03f4b81136053f61c00fa078fba2c536f8eed` |
