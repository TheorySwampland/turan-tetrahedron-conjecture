# Mixed cyclic insertion mechanism

This constructive pilot adds nine protected edges across all three cyclic macroclasses. Its target is a positive exact numerator change at balanced macroclass masses, which would be an actual countercandidate to ordinary density \(5/9\). No finite negative result establishes an arbitrary-weight exclusion.

The baseline has macrotypes \(AAB,BBC,CCA,ABC\). Use groups

\[
(a,p,A_0,b,q,B_0,c,r,C_0)
\]

with weights \((a,p,\alpha,b,q,\beta,c,r,\gamma)\) and balanced totals \(a+p+\alpha=b+q+\beta=c+r+\gamma=s\). Insert the three reverse repeated edges \(aac,bba,ccb\), three internal repeated edges \(ppa,qqb,rrc\), and three distinct edges \(apc,bqa,crb\). The first three force deletion of \(cca,aab,bbc\), simultaneously paying the repeated-position reciprocal obligations of the three distinct insertions.

## Shared repair

For the arm with center \(a\), own-class partner \(p\), predecessor center \(c\), and successor partner \(q\), write

\[
H=3a^2q,\quad J=3p^2q,\quad U=6acq,\quad V=6apq,\quad W=6pcq,
\]

\[
D=6bcq,\qquad J_c=3q^2c,\qquad R=\min(J_c,D),\qquad T=6abc.
\]

The old edges with these weights obey deletion clauses

\[
(H\lor U),\quad(J\lor V),\quad(U\lor V\lor W),\quad(J_c\lor D),\quad(T\lor U\lor D).
\]

Here a disjunction means at least one named old edge is deleted. The first two clauses arise from the reverse and internal repeated insertions; the third and fifth arise from distinct insertions. Thus an old \(ABC\) deletion repairs several retained insertions across classes.

Set

\[
A=U+\min(J,V),\qquad B=H+\min(V,J+W).
\]

The three rotated arms share only the edge \(abc\). Their exact joint repair cost is

\[
C=\min\left(T+\sum_{\rm cyclic}[\min(A,B)+R],\quad\sum_{\rm cyclic}\min(A+R,B+D)\right).
\]

For a residual successor label, remove the final two core clauses. Its repair cost per unit target mass is

\[
F_a=\min\left(6ac+\min(3p^2,6ap),\quad 3a^2+\min(6ap,3p^2+6pc)\right),
\]

with \(F_b,F_c\) obtained by cyclic rotation. The complete change is

\[
\begin{aligned}
\Delta={}&3(a^2c+b^2a+c^2b-c^2a-a^2b-b^2c)\\
&+3(p^2a+q^2b+r^2c)+6(apc+bqa+crb)\\
&-C-\beta F_a-\gamma F_b-\alpha F_c.
\end{aligned}
\]

The baseline numerator is \(15s^3\), so \(9K-5Q^3=9\Delta\). All terms are integer-exact at integer weights.

The internal repeated insertions make each partner a quadratic weight source. The coordinate transfer that closed the earlier six-insertion attempt therefore no longer follows from affine edge weights. The distinct triples share no common pair; insertions occur outside the internal-only family, and there are more than the two distinct insertions covered by the earlier cross-class theorem. These observations identify an untested model, rather than prove that no further reduction exists.

## Discarded preliminary mechanism

The first proposal omitted \(ppa,qqb,rrc\). Its optimal density is separately convex when partner mass is transferred to its own residual group. Three endpoint transfers leave at most six positive groups, where the existing six-label theorem applies. Independent paper review confirmed this closure before execution. That proposal was discarded without a mathematical run.

## Resource plan

The single planned pilot enumerates all 166,375 positive integer weight vectors with class totals \((12,12,12)\), using one worker and standard-library arithmetic. There are \(\binom{11}{2}^3=55^3\) states. It scans the explicit expression above and does no local ascent, solver call, or dependency installation. Three predetermined fixtures are first constructed and checked by the literal receiver; the overall and center-ordering incumbents are then retained as full templates and checked again.

The producer has a seven-second soft and eight-second hard process-CPU limit, plus a five-second search-loop guard. One CPU second is reserved for an independent retained-certificate replay, keeping configured hard limits below the ten-CPU-second route allocation. Memory allowance is 200 MB, assessed through observed peak RSS rather than an enforced memory limit. The output retains exceptions caught after setup, including the soft CPU and search-loop guards. An uncatchable hard kill cannot execute its finalizer; a separate command log retains the invocation outcome and external resource report. There is no automatic retry or grid expansion. Temporary Python and uv caches reside under `/private/tmp`.

The independent [preflight](constructive-mixed-preflight.md) passed before the single producer invocation. It checked all newly complete four-multisets and the source implementation. There are 33 raw new violations; the forced reciprocal deletions resolve nine, leaving exactly the 24 clauses used by the core and residual formulas.

## Pilot result

The [producer](constructive-mixed.py) completed all 166,375 prescribed states on its first invocation. None had positive change. The largest exact change on this positive integer grid was

\[
\Delta=-279
\]

at weights \((1,1,10,1,1,10,1,1,10)\). Its complete retained template has

\[
Q=36,\qquad K=25641,\qquad K/Q^3=2849/5184,
\qquad 9K-5Q^3=-2511.
\]

The [result](constructive-mixed-result.json) retains all raw clauses, three fixed presearch fixtures, the overall best template, six center-ordering incumbents, their deletion sets and exact branch costs, and invocation metadata. The grid result does not cover arbitrary rational weights or denominators. Its best state makes all six active groups small, so this pilot supplies no evidence favoring density improvement inside the model. The formula remains a reproducible constructive parameterization; no further optimization or exclusion proof was attempted.

The producer recorded 0.532720 process CPU seconds before export, including 0.335957 seconds in the weight scan, and 37,388,288 bytes peak RSS. The [external command log](constructive-mixed-command.log) records 0.53 user plus 0.04 system seconds and 37,437,440 bytes maximum RSS for the wrapper interval. These are different timing intervals and are not added together. There was no failed, censored, repeated, or expanded producer run.

The independent [retained-certificate replay](constructive-mixed-replay-result.json) imported only the literal receiver, with no producer import or grid rerun. It passed all ten stored certificate occurrences, covering 4,950 four-label multisets, and matched their exact numerators, deltas, and margins. It used 0.149641 process CPU seconds before export and 35,864,576 bytes peak RSS. The [ledger](constructive-mixed-ledger.json) retains both invocations and source hashes. Their available internal CPU subtotal is 0.682361 seconds before exports and teardown; maximum observed RSS across internal and wrapper records is 37,437,440 bytes. No counterexample was found.

Reproduce without replacing the archive:

```sh
UV_CACHE_DIR=/private/tmp/turan-constructive-mixed-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-constructive-mixed-pycache uv run --no-project python research/weighted-template-counterexample/work/constructive-mixed.py --output /private/tmp/constructive-mixed-recheck.json
```

The unrestricted research target remains unresolved.
