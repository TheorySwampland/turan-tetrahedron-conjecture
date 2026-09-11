# Recursive sink search

This campaign searches legal bases on six through nine positive-weight labels with one, two, or three designated sinks. It optimizes the finite substitution objective from [the sink theorem](sink-template.md), rather than the ordinary base density. The proved augmented exclusion for bases on at most five labels does not cover these search sizes.

The [program](sink-search.py) and [result](sink-search-result.json) preserve each complete marked base, ordinary score, augmented score, exact gap, restart parameters, and resource measurements. A positive augmented gap would immediately give an ordinary finite counterexample after one balanced three-class substitution; infinite recursion is unnecessary.

## Objective and finite expansion

Fix the marked set \(I=\{0,\ldots,k-1\}\). Every repeated edge whose repeated label belongs to \(I\) is forbidden. The marked labels may have incoming arcs and missing pairs, and every pair of marked labels is necessarily missing. All ordinary four-label legality constraints remain in force.

For positive integer weights with \(Q=\sum_i z_i\), optimize

\[
A=9K+5\sum_{i\in I}z_i^3,
\qquad \Gamma=A-5Q^3.
\]

The counterexample test is the exact inequality \(\Gamma>0\). Neither a large ordinary base density nor a rounded augmented score is substituted for this test.

Expand each marked label into three labels of weight \(z_i\), and replace an unmarked label's weight by \(3z_i\). Every compatible external multiset edge is retained according to its parent labels. Inside each marked triple of new labels, insert the cyclic three-label template: three repeated edges in a cycle and the distinct triple. The expanded denominator and numerator satisfy

\[
Q'=3Q,\qquad
K'=27K+15\sum_{i\in I}z_i^3=3A,
\]

\[
9K'-5(Q')^3=27\Gamma.
\]

The first term counts external contributions after scaling. Each inserted three-label construction contributes \(3\cdot3z_i^3+6z_i^3=15z_i^3\). The [substitution lemma](sink-template.md) establishes legality because a marked class has no outgoing repeated edge. The expanded template is also checked directly on every four-label multiset.

The program checks for a positive gap in the initial state, every feasible exchange proposal before annealing acceptance, and every accepted weight step. Any positive point triggers immediate expansion, exact receiver validation, and a complete `sink-search-counterexample.json` file before the campaign stops. The expanded and augmented margins must agree through the identity above.

## Search mechanism

The program imports the reviewed [protected-edge exchange solver](overlap-search.py) without modifying it. Joint proposals protect up to three new repeated or distinct edges and may first remove selected pair orientations. The complete reduced forbidden-clause set is evaluated on their joint union. Minimum-weight deletion gives the best legal subset of that union retaining the protected edges. The exact local hitting-set search is limited to 400 nodes; a capped exchange is rejected, not interpreted as solved.

At fixed weights, the diagonal bonus is constant. Therefore minimizing ordinary deleted edge contribution also maximizes \(A\), and the existing repair costs remain correct. Annealing acceptance uses the augmented objective. There is no restriction to the missing graphs in the prior overlap campaign: the marked-sink condition is the only new restriction on repeated edges.

The sink restriction applies throughout initialization, greedy fill, proposed pair states, and protected additions. Repair only deletes edges, so it preserves that restriction. The inherited unrestricted fill routine is not used. Distinct triples remain available whenever they satisfy the full template constraints.

Every twelfth iteration performs an exact integer weight-coordinate maximization. With \(z_a=t,z_b=s-t\), its affected polynomial is

\[
9K_{\mathrm{affected}}(t)
+5\mathbf1_{a\in I}t^3
+5\mathbf1_{b\in I}(s-t)^3.
\]

The diagonal terms are included before interpolating cubic coefficients; optimizing the ordinary edge cubic first would optimize a different objective. Integer square-root bracketing and exact endpoint comparisons find the global maximum along this one integer coordinate. Alternating coordinates and template exchanges remains a heuristic global search.

## Campaign

The requested campaign uses \(m=6,7,8,9\), \(k=1,2,3\), three seeds for every size and marked count, and two positive-weight regimes, giving 72 restarts. Each restart has 6,000 iterations at denominator 3600. One regime permits every integer weight to fall to one. The other enforces \(z_i\ge\lfloor3600/(12m)\rfloor\), keeping more mass across the positive support.

Initializations are a cyclic base with all forbidden marked-source edges removed, a greedy legal template with seeded random weights, or weights concentrated in one marked sink followed by legal fill. All are filled only with permitted edges. Pair-state mutations, repeated-edge removal plus a released distinct triple, and joint arbitrary-edge additions are mixed with equal probability. Three cooling cycles allow some lower augmented scores during exploration.

The producer has an overall 54-CPU-second and 85-wall-second cutoff, checked between blocks of sixteen iterations, including its startup calibration. Actual completed iterations and any partial restart are recorded. A short prototype used approximately 0.047 CPU seconds before the final campaign and is not counted as additional persistent search evidence.

Reproduce from the repository root:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project research/weighted-template-counterexample/work/sink-search.py
```

The result hashes both the new producer and its read-only dependencies, `overlap-search.py`, `search.py`, and `template.py`. It retains every restart's base certificate and the designated set. Both aggregate winners additionally retain full finite expansions, so their ordinary limiting densities can be checked without rerunning the search.

## Result

All 72 restarts completed 6,000 iterations, giving 432,000 iteration slots, without a CPU or wall-clock cutoff. No positive augmented gap was found. The counts reconcile as follows:

| Operation | Count |
| --- | ---: |
| Exact augmented coordinate maximization | 36,000 |
| Joint exchange proposal | 396,000 |
| Exact repair completed | 394,969 |
| Infeasible protected set | 1,010 |
| Repair rejected at node cap | 21 |
| Accepted exchange | 174,240 |
| Repair search node, including capped calls | 617,335 |

The best concentrating-regime incumbent has six base labels, \(I=\{0\}\), and

\[
z=(1,1,1198,1199,1200,1),\quad
K=25919996400,\quad
A=233279967605,\quad
\Gamma=-32395.
\]

Its ordinary base margin is \(-32400\); filling the marked weight-one sink adds only five to that margin. Its complete eight-label expansion has

\[
Q'=10800,\quad K'=699839902815,\quad
9K'-5(Q')^3=-874665,
\]

\[
\frac{K'}{(Q')^3}
=\frac{46655993521}{83980800000}
=\frac59-\frac{6479}{83980800000}.
\]

The separately retained distributed-regime incumbent has nine base labels, \(I=\{0\}\), and

\[
z=(33,505,33,33,1197,560,1168,38,33),
\quad K=25915931151,
\quad A=233243560044,
\quad\Gamma=-36439956.
\]

Every weight satisfies its floor 33. Its complete eleven-label expansion has \(Q'=10800\), \(K'=699730680132\), exact margin \(-983878812\), and density \(719887531/1296000000\). These expansions pass 330 and 1,001 four-label multisets, respectively. Both winners place the marked sink at its minimum permitted weight; the small positive internal-density bonus does not overcome the ordinary base deficit.

The best augmented gap in each base-size and marked-count family, across its concentrating and distributed runs, is:

| Base label count | One sink | Two sinks | Three sinks |
| --- | ---: | ---: | ---: |
| 6 | -32,395 | -64,790 | -97,185 |
| 7 | -32,395 | -64,844 | -97,239 |
| 8 | -32,530 | -64,952 | -97,374 |
| 9 | -65,389 | -65,168 | -162,066 |

These are saved search incumbents, not upper bounds for the families. Every complete base, designated set, positive weight floor, and exact augmented gap is stored in the result. The campaign did not exhaust orientations, marked templates, or weight vectors.

The final run used 19.457805 CPU seconds, 19.553647 wall seconds, and 31,997,952 bytes of peak resident memory. Including the approximately 0.047-CPU-second prototype and 0.110-CPU-second independent computational audit, total measured computation was approximately 19.62 CPU seconds, below the initial 60-second allowance and 300 MB memory limit. The producer and result were frozen before the final independent hash and legality audit; no further search was run after that freeze.

## Calibration

Startup fixtures use legal marked bases on two through five labels. Their augmented gaps must be nonpositive by the independently proved small-base theorem. Each is expanded explicitly, its full multiset predicate checked, and its numerator compared with \(K'=3A\). Every pair-coordinate operation is compared with complete integer-coordinate enumeration for the small positive weight vectors.

Two explicit arithmetic fixtures test the diagonal term. With no base edges, \(I=\{0\}\), and weights \((2,3,4)\), the coordinate on labels 0 and 1 moves to \((4,1,4)\), gaining \(5(4^3-2^3)=280\). Adding the permitted base edge \(112\) instead gives augmented value 1012 at the original weights and a coordinate maximum 1733 at \((1,4,4)\), a gain of 721. These distinguish the augmented cubic from the ordinary edge cubic and catch a missing or wrongly scaled diagonal contribution.

A negative control fills a nonsink: the base edge \(001\), weights \((2,1)\), and an improperly marked source 0. Its formal augmented value is \(A=148>5Q^3=135\), but the expanded hypergraph contains a tetrahedron and fails the receiver. This verifies that the implementation retains all compatible external edges and does not silently turn an invalid filling into a false certificate. A one-label marked base supplies the exact \(5/9\) equality fixture with no strict gain.

The persistent calibration passes 55 small legal marked bases, 19,065 expanded four-label multisets, 295 exhaustive integer-coordinate comparisons, and the four special fixtures. An independent reviewer checked the augmented objective, coordinate coefficients, marked-source guards, expansion identities, and immediate positive-gap handling. The actual calibration was then replayed.

After source and result freeze, the reviewer independently checked all 72 base certificates against their positive-weight floors and sink conditions, covering 20,898 base four-label multisets. A separate Cartesian lifting implementation expanded every base, covering 96,402 expanded four-label multisets. Every expansion satisfies \(Q'=3Q\), \(K'=3A\), and the exact margin identity. The aggregate winners and both stored expanded certificates match the independent reconstruction. The new producer hash and all three dependency hashes match the files used. These checks validate the saved finite constructions and implementation; they do not establish global augmented optimality.

## Limitation

The marked set and the positive-weight floor are fixed within each restart. Pair-state coverage, weight-vector coverage, and global augmented optimization are not exhaustive. Exact local repair and exact individual coordinate maximization establish only the scope of those operations. A negative best gap does not exclude six-label or larger marked bases, general sink recursion, or ordinary counterexamples outside this construction route.
