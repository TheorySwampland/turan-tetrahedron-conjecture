# Search inside the matching remainder

## Target

This campaign investigates the necessary conditions left by [the missing-pair reduction](missing-pair.md), using six, eight, and ten positive-weight labels. The missing graph is a perfect matching, and the search optimizes the exact fixed-orientation cover formula. It retains the best eligible state at every objective evaluation, including proposals that are subsequently rejected.

The basic screen requires all of the following:

* Each integer label weight is at least one, with total denominator \(Q=3600\).
* Exactly two matching parts have mass greater than \(1/3\).
* The part second moment \(q=\sum_Ps_P^2\) exceeds \(1/3\).
* The orientation contains a directed four-cycle.
* For heavy parts \(A,B\), their weighted mean outscores satisfy \(\bar d_A<s_B\) and \(\bar d_B<s_A\).

These restrictions avoid the already excluded subclasses identified by the part-moment argument and the Fon-der-Flaass transfer. Passing them does not imply that a template can beat \(5/9\).

## Exact objective and additional screen

Let \(w_i=z_i/Q\), \(s_P=\sum_{i\in P}w_i\), \(d_i=\sum_{i\to j}w_j\), \(r=\sum_Ps_P^3\), and

\[
P_4=6\sum_{\text{directed four-cycle }C}
\min_{v\in C}\prod_{u\in C\setminus\{v\}}w_u.
\]

The exact optimal density at a fixed orientation and weight vector is

\[
F=1-r-3\sum_iw_id_i^2-P_4.
\]

Because the weights are positive, a cheapest deleted triple is obtained by omitting a vertex of maximum weight from the cycle. In integer arithmetic its product is the product of all four weights divided exactly by their maximum. Distinct conflicting cycles share no triple, so these costs add without a covering approximation.

The score mean is \(\mu=\sum_iw_id_i=(1-q)/2\). Jensen therefore gives the further upper bound

\[
U=1-r-\frac34(1-q)^2-P_4.
\]

The code separately retains the best basic-screen state with \(U>5/9\). Half of the restarts also enforce this stronger inequality for accepted moves; the other half enforce only the basic screen. Both incumbent registers inspect every evaluated state regardless of restart type or acceptance.

For interpreting the output, the exact decomposition is

\[
\frac59-F=\left(\frac59-U\right)+3\operatorname{Var}_w(d).
\]

Thus a state with \(U>5/9\) can still fall short because its weighted outscore variance is too large. Each saved incumbent records the saturation density, cycle-deletion penalty, both moment bounds, and exact density.

## Method

[matching_survivor.py](matching_survivor.py) uses only the Python standard library. Initial states assign heavy masses to two parts and orient their cross edges as a directed four-cycle. Proposals flip one, two, or three orientations, transfer integer weight between labels, or combine flips and transfers. An annealing schedule permits temporary losses while preserving the active screen.

Each restart ends with pair-coordinate proposals derived from the cubic polynomial of a legal fixed cover. Endpoints, nearby stationary points, part-mass thresholds, and changing-cover thresholds supply candidate integer weights. Every candidate is rescored using the exact optimal cover and tested against the screen. This is a heuristic proposal generator; it does not optimize all real weights or exhaust all joint moves.

Topology caching is capped at 32,768 orientations. CPU and evaluation limits are checked at every objective evaluation, including initialization retries and coordinate proposals. The run uses one worker, and the three sizes are processed sequentially. The result records the actual evaluation count and CPU time.

## Verification

An independent audit compared 360 states across the three support sizes with the existing exact cover constructor and the full four-label-multiset checker. All scores, screens, and rational Jensen bounds agreed. It also checked that rejected proposals remain eligible to update the saved incumbent. The audit required approximately 0.15 CPU seconds.

Every saved incumbent is reconstructed as a complete edge list and passed through the full multiset checker. Integer scores computed from the graph identity are compared with direct sums over these edge lists. The linked candidate and result files contain exact integer weights; no floating-point threshold decision is used. Floating point is limited to annealing proposals and stationary-point proposals, whose resulting integer candidates are evaluated exactly.

The result also records the final SHA-256 hashes of the search source and its three local dependencies. Direct checks confirm that expired CPU or evaluation limits stop evaluation, including calls made inside initialization and polishing; this addresses the independent review's initial concern about soft limits.

## Result

No evaluated candidate exceeded \(5/9\). The three main runs used seed 602331 and Python 3.14.6, evaluating 11,486,442 states in 138.64 CPU seconds. There were 6,098,121 basic-screen passes and 2,690,132 passes of the stronger post-cover moment screen. Preliminary probes and independent checks kept total CPU use below the authorized three minutes.

| Positive labels | Evaluations | CPU seconds | Best basic-screen density | Best density with \(U>5/9\) |
| --- | ---: | ---: | --- | --- |
| 6 | 5,000,000 | 38.64 | \(959999467/1728000000\) | \(959994661/1728000000\) |
| 8 | 3,819,856 | 50.00 | \(959670067/1728000000\) | \(8626545809/15552000000\) |
| 10 | 2,666,586 | 50.00 | \(63955109/115200000\) | \(8612619859/15552000000\) |

The [complete result](matching_survivor-result.json) includes all six incumbents as complete certificates, their checker outputs, and their exact decompositions. The [separate candidate file](matching_survivor-candidate.json) contains the best state under the requested basic screen.

That basic-screen incumbent has weights \((1200,1,1,1200,771,427)\) and density approximately \(0.5555552471\). Its last two labels have identical oriented neighborhoods. Merging them preserves the weighted template density and reduces support to five, so the [five-label theorem](five-label-bound.md) already excludes this object. Its post-cover Jensen bound is also below \(5/9\). This shows that passing the initial screen does not guarantee a new obstruction.

The strongest incumbent passing the additional moment screen has six labels with no such twin pair:

\[
z=(1197,26,1203,1,1172,1),\qquad
F=\frac{959994661}{1728000000}
=\frac59-\frac{5339}{1728000000}.
\]

The matching parts have masses \(1223/3600,1204/3600,1173/3600\); both heavy-part score tests pass. Its single directed four-cycle is on labels \(2,3,4,5\), and the optimal repair removes the triple \(345\). The exact repair cost is

\[
P_4=\frac{293}{1944000000}\approx1.5072\times10^{-7}.
\]

For this state,

\[
U-\frac59=\frac{98231}{55987200000000}
\approx1.7545\times10^{-9}>0,
\qquad
3\operatorname{Var}_w(d)\approx3.0915\times10^{-6}.
\]

The outscore variance exceeds the small allowance left by the moment relaxation, leaving an actual density gap approximately \(3.0897\times10^{-6}\). Its saturated density is already below \(5/9\), and the cycle repair lowers it further. This candidate identifies a narrow numerical gap in the simple bound; it is not evidence for a supercritical construction.

The higher-support incumbents also keep small positive classes, often at the minimum allowed weight. The data favor approaching the three-part boundary within this search, but do not prove that all optima do so. No global optimization or exhaustive weighted exclusion is claimed.

## Reproduction

The script accepts a support size, seed, denominator, evaluation cap, CPU cap, and two output paths. To replay each recorded trajectory, use the actual evaluation count in the table and a CPU cap of 110 seconds; this preserves the per-run limit while allowing timing variation. For example:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache uv run --no-project research/weighted-template-counterexample/work/matching_survivor.py --m 6 --evaluations 5000000 --cpu-limit 110 --result /private/tmp/matching-survivor6-replay-result.json --candidate /private/tmp/matching-survivor6-replay-candidate.json
```

The denominator and seed default to the recorded values. Select eight or ten labels and the corresponding evaluation count to reproduce those runs. The ordinary full-multiset checker in [template.py](template.py) accepts the separate saved candidate directly. Reproduction verifies the search record and its certificates; it does not make the heuristic a proof over unvisited weights or orientations.
