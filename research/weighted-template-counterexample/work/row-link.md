# New-vertex links of an ordered colored-row seed

## Constructive purpose

This route changes the starting equality construction, then permits an arbitrary new vertex link. The old seed remains fixed; its extension is not required to preserve its ordered-row representation. The target is an exact positive derivative that immediately yields a finite rational counterexample, not a finite ordinary edge-density improvement.

Frohmader's [Construction 2.1 and 2.3, version 1](https://arxiv.org/html/0806.4208v1), dated 2008-06-25, give ordered red/blue vertices in three cyclic columns. A homogeneous color in each full row attains the conjectured ordinary edge count. This supplies alternatives to the constant-color cyclic construction. The present adaptation retains four rows with colors red, blue, red, blue and one positive weighted label in each cell. The [model](row-link-model.py) implements the four excluded triple patterns directly, on positions that may have the same template label.

For integer row masses \(z_r\), repeat each cell into \(tz_r\) ordinary vertices, interleaving columns into homogeneous subrows. The construction gives

\[
Q=3\sum_rz_r,\qquad
e(tQ)=\frac52\left(t\sum_rz_r\right)^3-\frac32\left(t\sum_rz_r\right)^2.
\]

The template limit is therefore \(5/9\). Relative order among copies in a single cell cannot change a triple's status: they share its color and column. Every four-label multiset is realized by distinct copies at a sufficiently large scale. This transfers ordinary legality to the full repeated-label predicate. The bottom row's color must be retained: its irrelevance in a finite one-vertex-per-cell array does not persist when a cell is blown up.

The selected twelve-label seed has \(Q=12,K=960\). These counts, the adaptation, and the link argument have an [independent review](row-link-review.md).

## Exact link problem

Let a legal fixed seed have weights \(z_i\), mass \(Q\), and numerator \(K\), with \(9K=5Q^3\). For every unordered pair \(i,j\), including \(i=j\), choose a Boolean link variable \(L_{ij}\). Append one new label \(x\), retain all old edges, and add \(ijx\) exactly when \(L_{ij}=1\). No edge \(xxi\) is added.

The entire legality condition is

\[
\neg L_{ab}\lor\neg L_{ac}\lor\neg L_{bc}
\quad\text{for every old edge }abc,
\]

with duplicate literals removed. For an old repeated edge \(aab\), this is \(\neg L_{aa}\lor\neg L_{ab}\). A quadruple with one \(x\) has exactly these four faces; one with at least two \(x\)'s has an absent \(xxi\) or \(xxx\) face. Quadruples without \(x\) were already legal. Thus the clauses are necessary and sufficient, without restrictions on the new missing-pair graph.

Write the integer link numerator as

\[
W=\sum_i z_i^2 L_{ii}+2\sum_{i<j}z_i z_jL_{ij}.
\]

Give the old labels weights \(Mz_i\), and the new label weight one. The complete constructed template has

\[
Q'=MQ+1,\qquad K'=M^3K+3M^2W,
\]

\[
9K'-5(Q')^3=M^2(27W-15Q^2)-15MQ-5.
\]

Consequently any \(W>5Q^2/9\) gives a strict counterexample at some finite positive integer \(M\). The program chooses the first positive integer making the exact margin positive and then calls the unchanged literal receiver. At \(Q=12,W=81\), \(M=7\) already gives \(Q'=85,K'=341187\), and margin 58. This is a conditional conversion, not a claim that such a link exists.

The new graph has 78 link variables. At the chosen unit-weight seed, the target is \(W\ge81\). There is no scan of floating weights and no greedy link repair. The frozen weighted totalizer from [the prior orbit model](constructive-cayley.py) expresses the exact missing-link cost bound; its encoding was independently proved and calibrated previously.

## Control and execution scope

For each old vertex \(i\), its clone link sets \(L_{ab}=1\) exactly when \(iab\) was an old edge. Cyclic column symmetry makes the three partial derivatives in a row equal. Differentiating the equality numerator \(15(\sum_rz_r)^3\) along that row's common mass gives each individual clone-link numerator \(5(\sum_rz_r)^2=5Q^2/9\). This establishes an exact boundary control without assuming arbitrary new links stay in the published construction family.

One fixed preflight checks four prescribed colored-row templates and one actual clone-link extension of each. It checks all 45 old-vertex clone links, an objective-80 positive control, and rejection of that same control by objective 81. It is not a search over row colors or links.

The [separate launcher](row-link-run.py) archives the exact model and launcher bytes before either invocation and retains a JSON record in a finalizer. The preflight is locally limited to one soft CPU second and two hard seconds. A separately scoped native pilot may use six solver CPU seconds and, after UNSAT, two proof-checker CPU seconds if its measured budget permits. The route allocation is twelve aggregate CPU seconds, 200 MB, and one worker; native work is sequential with the other active route. The existing working RSS monitor is reused. External command logs retain complete-command resource reports, while internal samples are explicitly narrower intervals. No dependency installation is required.

The source and control review precede execution. Any model change after a failed preflight must preserve that failed source and record; changes only to resource setup need no mathematical replay if an explicit source comparison establishes the model is unchanged. A solver timeout cannot exclude the link model. A checked UNSAT proof would exclude only this fixed seed's first-order extension and would leave changes of the seed or higher-order moves open.

## Verified result

The fixed preflight passed: four seed templates and their four actual clone-link extensions, 45 clone-link scores, and 10,765 literal four-label multiset checks. The selected seed has 78 link variables and 184 legality clauses; the totalizer brings the full formula to 899 variables and 8,076 clauses. The exact literal seed, controls, and inspections are in [the preflight result](row-link-preflight-result.json).

One CaDiCaL 3.0.1 invocation returned UNSAT and closed a 7,965,360-byte binary DRAT proof. The initial two-CPU-second proof checker terminated with `SIGXCPU`; [the pilot record](row-link-pilot-run.json) correctly remains `UNSAT_UNCHECKED`. That invocation is retained unchanged, including its empty buffered checker log. A separate, source-reviewed [checker-only recovery](row-link-proof-recovery.py) used the remaining original twelve-CPU-second route allocation. It pinned the existing formula, complete trace, archived runner, resource helper, and checker binary before execution, and did not regenerate the formula or rerun the solver. The second checker returned zero and `s VERIFIED`; [its result](row-link-proof-recovery-result.json) establishes `UNSAT_VERIFIED` for the same formula.

Thus the exact maximum is \(W=80\): the checked proof excludes integer scores at least 81, and clone links attain 80. For this fixed old seed, a single new label with all \(xxi\) omitted cannot improve density. This conclusion imposes no restriction on the form of its pair link, but does retain the old seed and its relative weights. It does not exclude adding \(xxi\), changing old weights or edges, or adding several labels together.

The retained identities are:

* Model: `2dd57647be2d0d5909e3b57ceb612ecda25eea78606e3fd2042702eef1762a17`.
* Full CNF: `1887006378e874906ee168d199497b45903b947abb191ec34cef5d7a943a9355`.
* Complete DRAT: `2a6f049a56a003f3b3f76dbe88a34d65d956e3a110a9db4c0a82696c06d50035`.
* Recovery source: `be18bf02a3d14e24e5a6555de70476744d69917e2609d81eec77a822012540fc`.

The [ledger](row-link-ledger.json) pins every route artifact. The [independent review](row-link-review.md) separates the mathematical source review, prelaunch launcher corrections, censored initial proof check, and final successful check. Prelaunch corrections did not trigger a mathematical rerun.

## Resource record

| Invocation | External wall second | External user CPU second | External system CPU second | Internal aggregate CPU second before export |
| --- | ---: | ---: | ---: | ---: |
| One mathematical preflight | 0.10 | 0.07 | 0.01 | 0.038568 |
| One solver and initial censored checker | 5.45 | 5.22 | 0.35 | 5.525410 |
| One checker-only recovery | 3.27 | 3.25 | 0.17 | 3.370465 |

The complete-command CPU sum at displayed precision is 9.07 seconds, including the censored check, within the twelve-second allocation. The internal sum is 8.934443 seconds and omits initial interpreter/import work and final export/teardown; it is not an alternative complete-route timer. The largest monitored producer/native peak-RSS upper bound was 106,938,368 bytes, below 200 MB. Native stages used one worker and ran sequentially. The invocation count is one mathematical preflight, one solver, and two proof checkers, with the first checker censored. There was no second seed or mathematical replay.

The three commands had the common prefix `/usr/bin/time -lp env UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project python`, followed respectively by `research/weighted-template-counterexample/work/row-link-run.py preflight`, `research/weighted-template-counterexample/work/row-link-run.py pilot`, and `research/weighted-template-counterexample/work/row-link-proof-recovery.py`. Their stdout and stderr were retained in the corresponding `-command.log` and `.time` files. The launchers reserve artifact names exclusively; reproduce generation in a fresh copy without existing generated records. The formula and proof can also be checked directly with the exact checker command retained in the recovery JSON, without running the mathematical model.
