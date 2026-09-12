# Orbit frontier audit

## Scope

This analytic review concerns uniform twelve-label templates invariant under the diagonal action on four rows of three vertices. It uses the accepted finite restrictions documented in [the preceding group-action note](constructive-cayley.md): every strict template for this action has \(A=51,T=135,K=963\). Those restrictions retain their stated ordinary finite-bound premises. A decoded SAT witness would receive direct complete-multiset verification independently of those premises; an UNSAT exclusion of every strict template in this action uses them.

No mathematical execution or native invocation was used for this analytic review. The [entry](../ENTRY.md), [statement](../input/statement.md), and preceding group-action note were read. An additional analytic reviewer independently checked the argument without tools or computation.

## Exact reconstruction

Write \(d_i\) for the outgoing degree of each vertex in row \(i\). The action makes every vertex of a row have the same degree, so \(A=3\sum_i d_i\). The accepted counts and the outgoing-star inequality force the row-degree multiset \(4,4,4,5\), hence exactly

\[
S=3\left(3\binom42+\binom52\right)=84
\]

distinct triples missing because they contain an outgoing two-star. Antiopposite arcs ensure that a triple has at most one star center: two centers would require opposite directions on their shared pair.

There are \(220-T=85\) missing distinct triples, leaving exactly one further absence. The further-missing set is invariant and has size one, so it is a full row. A full row is always star-free: its internal invariant arcs are empty or form a directed three-cycle. Thus its deletion adds one absence beyond the star-forced triples.

Consequently the complete distinct-edge set is exactly every star-free triple except the selected full row. This reconstruction uses the accepted strict frontier; it does not assert that arbitrary partial orientations may be saturated harmlessly.

Conversely, any antiopposite invariant arc set with these row degrees, whose reconstruction is legal on distinct quartets, has exactly \(A=51,T=135\). Its numerator is

\[
K=3A+6T=963,
\qquad
9K-5\cdot12^3=27>0.
\]

Its repeated-label legality follows from the same arc and star rules. Patterns \(aaaa\) and \(aaab\) have an absent \(aaa\) face; \(aabb\) is handled by antiopposite arcs; \(aabc\) is handled by star exclusion. Therefore a direct valid receiver would supply the complete ordinary blow-up connection in the statement.

## Symmetry

Every permutation of the four rows commutes with the diagonal action. Send the unique degree-five row to row zero. If the additional missing row is different, a permutation of the remaining three rows sends it to row one. Thus the two possibilities “deleted row zero” and “deleted row one” cover every strict template up to allowed relabeling.

A single Boolean selector \(b\), true for deleted row one and false for deleted row zero, covers both cases without assuming either is realizable. No further row order, internal arc direction, missing graph, or equality-template neighborhood is justified by this reduction.

## Formula

Use 44 arc-orbit variables and their 22 antiopposite-pair clauses. For each of the 220 rooted outgoing-fan orbits, retain the center and impose the full equivalence

\[
h_{a;b,c}\longleftrightarrow(r_{ab}\land r_{ac}).
\]

Both implications are needed. A positive fan variable in a quartet clause must certify two actual arcs; an unconstrained auxiliary could otherwise create a false missing face.

For a distinct quartet, a missing face exists exactly when some three vertices form an outgoing fan, or the quartet contains the selected full row. Therefore its clause is the disjunction of its twelve possible rooted fans, after orbit deduplication, with an additional literal \(\neg b\) if it contains full row zero, or \(b\) if it contains full row one. A quartet cannot contain both full rows. Quartets containing neither full row receive no selector literal. There are 165 quartet orbits.

Exact row degrees are five at row zero and four at the other rows. Each row representative has eleven distinct outgoing arc-orbit variables. An exact cardinality encoding must establish both its lower and upper bound.

For reference, direct subset clauses need 792 clauses for degree five and 627 for each degree four. Combined with the pair clauses, three clauses per fan equivalence, and quartet clauses, this alternative has 265 variables and 3,520 clauses before simplification. These counts are analytic; a counter-based implementation can use a different count while expressing the same relation.

The frozen producer removes the four full-row rooted fans, each of which requires a pair of opposite internal arcs. Their conjunction is already false under the opposite-pair clauses. This sound simplification leaves 216 fan auxiliaries, 261 total variables, and 3,508 clauses.

## Equality control

The literal cyclic equality construction remains a receiver control with \(K=960\), but it is not reconstructed by this compact frontier. Its four row degrees are all four. Its 72 outgoing-star absences leave 148 eligible distinct triples, whereas the literal equality construction selects only 136, with twelve additional absences. Applying the frontier reconstruction with one deleted row to those arcs would produce \(T=147,K=1026\), which fails quartet legality. The source must keep the literal equality control separate and reject its arc profile at the degree-five requirement.
