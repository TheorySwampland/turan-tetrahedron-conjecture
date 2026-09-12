# Correlated three-block lift

## Outcome

This route produces a legal nine-label construction with internal edges and genuinely color-dependent permissions in both cross directions. Its exact optimization reduces to nine independent choices. It escapes the earlier one-direction averaging obstruction and has a nine-cycle of missing repeated-edge pairs, but it does not produce a counterexample. The internally uniform construction has density \(41/81\). A prescribed finite check of 486 directions from balanced boundary constructions found no positive first derivative; all 90 flat directions have a negative quadratic term.

The unrestricted objective remains the [strict ordinary-density certificate](../input/statement.md). This note neither excludes arbitrary weights in the new model nor settles the original conjecture. No general weight search or continuous exclusion campaign was run.

## Rejected first mechanism

Suppose the three macroclasses have masses \(a,b,c\), all \(ABC\) edges are retained, and cross edges have only the cyclic types \(AAB,BBC,CCA\). A vertex \(b\in B\) chooses a pair graph \(L_b\) inside \(A\), while \(A\) has an internal tetrahedron-free hypergraph \(H_A\). Legality requires each edge of \(H_A\) to contain a nonedge of every \(L_b\).

For fixed \(H_A\) and internal weights, every outside color faces the same feasible set of pair graphs. Since the objective is linear in the outside weights, replacing all \(L_b\) by one maximizing common pair graph cannot decrease the density. This is an averaging obstruction to the proposed correlation, not a theorem excluding unrestricted internal hypergraphs.

Writing \(h_A\) for internal density and \(\delta_A\) for the ordered missing-pair density, the resulting numerator is

\[
6abc+3\sum_{\mathrm{cyc}}a^2b(1-\delta_A)+\sum_Aa^3h_A.
\]

The pair-cover union bound gives \(h_A\le3\delta_A\), and elementary inclusion-exclusion gives \(h_A\le3\delta_A-2\delta_A^2\). In particular the equal-macro-mass version cannot improve \(5/9\). The [independent preflight](correlated-lift-preflight.md) records the precise scope. This mechanism was discarded before execution.

## Actual coupled construction

Use labels \(A_i,B_i,C_i\), with \(i\in\mathbb Z/3\mathbb Z\). Within each block use the cyclic Turán template

\[
001,\quad112,\quad220,\quad012.
\]

For \(s\in\mathbb Z/3\mathbb Z\), let \(L_s\) be the symmetric pair relation containing the loop \(ss\) and every off-diagonal pair except \(\{s,s+1\}\). For distinct blocks \(X,Y\), prescribe a shift \(s_{XY}\), and include

\[
X_iX_jY_k\quad\Longleftrightarrow\quad\{i,j\}\in L_{k+s_{XY}}.
\]

The full \(2X2Y\) condition is equivalent to

\[
s_{XY}+s_{YX}=1\pmod3.
\]

Sum zero produces a repeated/repeated forbidden multiset; sum two produces a distinct/distinct rectangle. Mixed repetition is impossible because a shift is injective. The independent preflight derives these cases directly.

Relabeling colors by cyclic shifts puts the parameters in the form

\[
s_{AB}=s_{BC}=0,\qquad s_{CA}=t,
\qquad s_{YX}=1-s_{XY}.
\]

When \(t=0\), the pairwise identifications extend to a global three-class Turán blow-up. For \(t=1,2\), the missing repeated-edge pairs form a single \(C_9\): following a missing pair successively from \(A\) through \(B,C\) returns to \(A\) with its color shifted by \(-t\). Thus the full positive-support construction is outside the matching and designated-arc models.

## Exact three-block choice

Write an \(ABC\) triple as \((A_i,B_{i+x},C_{i+y})\). Repeated-label legality excludes exactly the three orbit types

\[
(x,y)=(0,t-1),\quad(1,1),\quad(t-1,t).
\]

This leaves 18 actual triples. For each four-set containing a distinct pair in one block and one vertex in each other block, the two possible \(ABC\) triples cannot both be included when the two prescribed cross edges are present. Those conflicts form exactly nine disjoint edges. The following table lists the corresponding orbit-type pairings; each pairing represents three translated edges, with the two unchanged physical labels shared by its endpoints.

| Phase | Doubled block | Paired orbit types |
| --- | --- | --- |
| 1 | \(A\) | \((1,0)\), \((2,1)\) |
| 1 | \(B\) | \((0,2)\), \((1,2)\) |
| 1 | \(C\) | \((2,2)\), \((2,0)\) |
| 2 | \(A\) | \((0,2)\), \((1,0)\) |
| 2 | \(B\) | \((2,0)\), \((0,0)\) |
| 2 | \(C\) | \((2,1)\), \((2,2)\) |

Let \(E_0\) be the fixed edges using at most two macroclasses, \(\mathcal M_t\) this nine-edge matching, and \(p_z(e)=\prod_{v\in e}z_v\). The exact optimal numerator for arbitrary nonnegative weights is

\[
K_t(z)
=6\sum_{e\in E_0,\ |\operatorname{supp}e|=3}p_z(e)
+3\sum_{e\in E_0,\ |\operatorname{supp}e|=2}p_z(e)
+6\sum_{\{e,f\}\in\mathcal M_t}\max\{p_z(e),p_z(f)\}.
\]

An actual optimal template selects the larger endpoint of each matching edge, with a fixed tie rule. Each comparison only compares two weights in one block, since the endpoint triples share their other two labels. No SAT solver or enumeration of subsets is needed.

Legality is complete: four labels in one block use the internal Turán condition; three in one block use the triangle restriction of \(L_s\); two in each of two blocks use the shift-sum condition; the remaining \(2+1+1\) cases are exactly the excluded orbit types and the matching conflicts. Multisets containing an \(aaa\) face are automatically safe.

If each block is internally uniform, with macro masses \(a,b,c\) and total \(N\), the fixed internal and two-block terms give

\[
K_t=\frac59N^3+\frac29(m-15)abc,
\]

where \(m\) is the number of selected \(ABC\) triples. Here \(m\le9\), so the optimum is

\[
K_t=\frac59N^3-\frac43abc.
\]

Equal macro masses therefore give \(41/81\), and no new interior equality seed appears in this uniform-color slice.

## Prescribed boundary diagnostic

Each two-block face is a three-class Turán blow-up. For a chosen ordered face \((X,Y)\), the diagnostic takes all 27 splits

\[
z_{X_i}=u_i\in\{0,1,2\},\qquad
z_{Y_j}=2-u_{j+s_{XY}+1},\qquad z_Z=0.
\]

Every merged class has mass two, so \(Q=6\) and \(K=120\). These boundary templates have three to six positive labels. For both phases, each of the three faces, and each split, separately activate one of the three absent-block colors with weight \(\varepsilon\). There are exactly \(2\cdot3\cdot27\cdot3=486\) prescribed directions.

Along each such ray, the matching choices are constant for \(\varepsilon>0\), and \(K\) is quadratic. Evaluation at \(\varepsilon=0,1,2\) therefore gives its exact coefficients. The strict margin has the form

\[
9K(\varepsilon)-5(6+\varepsilon)^3
=A\varepsilon+B\varepsilon^2-5\varepsilon^3.
\]

The single execution found no \(A>0\). Exactly 90 directions have \(A=0\); all of them satisfy \(B<0\), with maximum \(B=-36\). The complete histogram of \(A\) is:

| \(A\) | Direction count |
| --- | ---: |
| \(-216\) | 18 |
| \(-135\) | 36 |
| \(-108\) | 90 |
| \(-81\) | 36 |
| \(-54\) | 72 |
| \(-27\) | 144 |
| \(0\) | 90 |

The [result](correlated-lift-result.json) retains all 486 weights, activated labels, and exact polynomial coefficients. This is a finite diagnostic of specified coordinate rays. It does not address arbitrary simultaneous perturbations, arbitrary balanced splits, or all positive weights.

## Literal fixture and execution

Both phases retain complete literal edge lists for each of the following fixtures. The uniform \(Q=9\) case is a calibration, not an eligible strict candidate under the earlier denominator bound.

| Weight vector in block order | Positive support | \(Q\) | \(K\) | \(9K-5Q^3\) |
| --- | ---: | ---: | ---: | ---: |
| \((1,1,1;1,1,1;1,1,1)\) | 9 | 9 | 369 | \(-324\) |
| \((4,1,1;1,1,1;1,1,1)\) | 9 | 12 | 837 | \(-1107\) |
| \((2,2,2;2,2,2;1,0,0)\) | 7 | 13 | 1188 | \(-293\) |

Each vector is primitive. The producer's literal receiver checked all 495 four-label multisets for each of the six retained template occurrences, totaling 2,970 checks. Thus these are actual legal templates and their ordinary blow-ups have limiting density \(K/Q^3\); none satisfies the strict target.

The mathematical model is separate from the [fixed launcher](correlated-lift-check.py) in [correlated-lift-model.py](correlated-lift-model.py). Before executing the model, the launcher automatically copied both exact sources into a timestamped archive and recorded SHA-256 hashes. The archive path and hashes are in the result. The sole prescribed invocation was:

```sh
/usr/bin/time -l uv run --no-project python research/weighted-template-counterexample/work/correlated-lift-check.py > research/weighted-template-counterexample/work/correlated-lift-command.log 2>&1
```

The [command log](correlated-lift-command.log) records success, 0.018885 process CPU seconds before result export, 23,445,504 bytes of process peak RSS, and 24,395,776 bytes of external peak RSS. The launcher used one worker and a one-second soft CPU limit. No failed mathematical invocation, SAT call, or weight-grid expansion belongs to this route.

The [independent replay](correlated-lift-replay-result.json) separately consumed all six literal edge lists without importing the producer or model. It passed another 2,970 four-label multiset checks and independently confirmed every exact numerator, with zero discrepancies. Its single invocation used 0.008153 process CPU seconds before export. The two successful mathematical invocations total 0.027038 recorded process CPU seconds before their respective exports; this sum excludes interpreter startup and result-export overhead. Both archived their exact executed sources automatically. The [preflight's final review](correlated-lift-preflight.md) records replay provenance and the scope limitation: the independent replay did not repeat the 486-direction diagnostic.

## Continuation decision

The useful result is an explicit color-coupled substitution model and its exact nine-choice scoring formula. The uniform gap and the finite boundary diagnostic give no evidence for a larger generic search in this model, so the route is parked. A future continuation would need a concrete simultaneous perturbation or a changed link system that avoids the nine matching conflicts while preserving sufficiently dense pairwise joins. Merely enlarging the denominator would not address the identified obstruction.
