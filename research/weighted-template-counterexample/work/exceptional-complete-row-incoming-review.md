# Complete-row incoming review

## Verdict

**PASS.** The complete [primary note](exceptional-complete-row-incoming.md), SHA-256 `8984e30ce4613212bd3374178737cf2f4329bee929b85c8c831633e43f48be25`, gives the exact attainable old-repeat optimum for its fixed distinct triples, incoming set $I=B$, and outgoing set $O=T$. The two bottom cycles, eighteen top profiles with their local bottom choices, numerator formula, numerical control, and positive inserted-mass criterion are all correct, including nonnegative old weights.

This is an optimization reduction within the stated family. It neither excludes all its weights nor supplies an improving template. In particular, the numerical control improves the cyclic completion at the same weights but remains below $5/9$.

## Review record and premise

Lacia read the complete [entry](../ENTRY.md), the final primary source, the retained seed-cooperation note and its full review, and both direct six-label theorem documents. The identities of those retained documents are:

| Source | SHA-256 |
| --- | --- |
| [Seed cooperation](exceptional-seed-cooperation.md) | `eeda2d244db8ecc33eae49c4b7ef9fbf51172b987777d1c16e338de38eee2eff` |
| [Seed cooperation review](exceptional-seed-cooperation-review.md) | `e208fab575c062593dcf7e625a4630b3749c4114205b4dcc44379e3d51e42bc0` |
| [Six-label theorem](six-label-complete.md) | `54fde4b881bf5bc7dd02e80d2110ef11a4dcba489c9514f524bd5f681294d939` |
| [Six-label review](six-label-complete-review.md) | `6de89fe2455c266c4c8ce157bba54ba61e565f4843946d8fa97c0cef87430046` |

The six-label theorem is retained as an accepted computational premise. Its scope includes arbitrary legal repeated-label permissions and arbitrary nonnegative real weights. Homogeneity gives $K\leq5N^3/9$ at total old mass $N$. Zero-weight labels may be removed. The present audit does not replay the theorem's classification, continuous certificates, or transitive dependencies.

Every new legality assertion, completeness argument, coefficient identity, comparison, and boundary case below was checked by hand. A separate hand reviewer independently checked permission completeness, bottom cycle domination, the eighteen top profiles, and simultaneous attainment, returning PASS. No mathematical program, enumeration program, import, AST processing, compilation, formula generation, solver, proof checker, candidate receiver, or historical replay was used. Filesystem reads and hashes establish document identities. Only this new review is written; no historical or handoff file is changed and no commit is made.

## Full repeated-label legality

For an old label $a\in C_i$, the fixed distinct old link has exactly the complete join between $C_{i+1}$ and $\{a^*\}\cup C_{i-1}$, together with the pair inside $C_{i-1}$. The join edges come from the one-per-column triples and the triples containing the column pair of $a$. The remaining pair comes from the predecessor column pair with $a$ as successor. Consequently the maximal independent sets are precisely $C_{i+1}$ and the two choices $\{a^*,p\}$ with $p\in C_{i-1}$.

This recovers equation (1) directly. The complete multiset classification is:

* An all-old multiset $aabc$, with distinct $a,b,c$, requires the two outgoing targets $b,c$ of $a$ to be independent in this link. The multiset $aabb$ forbids reciprocal arcs. A constant face handles $aaab$ and $aaaa$.
* For $xaab$, the only additional obstruction is that $a$ is incoming, $a\to b$ is present, and $a,b$ are in opposite rows. The imposed same-row target restriction is exactly what prevents it. If $a,b$ are in the same row, $xab$ is already absent.
* For $xxab$ with distinct $a,b$, outgoing support must be contained in one row. The multiset $xxaa$ requires incoming and outgoing support to be disjoint. A constant face handles $xxxa$ and $xxxx$.
* Four distinct labels containing $x$ are safe because its distinct old-pair link is bipartite. Four distinct old labels are safe in the fixed old template: their column multiplicities are either $(2,1,1)$ or $(2,2,0)$, and one of the triples using a full column pair points to the nonsuccessor column and is absent.

These cases exhaust four-label multisets. Thus the conditions are sufficient as well as necessary, independently of whether any weight vanishes.

For $I=B$, the mate of a bottom source is disallowed as an old target. Equation (1) then allows only the successor bottom singleton or the predecessor bottom singleton, including their subsets. Hence bottom outdegree is at most one. Top neighborhoods retain all possibilities in (1). Since no bottom source targets a top label, top-to-bottom permissions cannot be reciprocal with a bottom permission. Each source's independent-neighborhood constraint is local, and the only remaining coupling is reciprocity within each row. The claimed factorization is therefore exact.

## Bottom optimizer

A bottom digraph can be extended by legal arcs without reducing its nonnegative-weight score. On three vertices, a maximal digraph with outdegree at most one and no reciprocal pair is either a three-cycle or a two-edge inward star. A two-edge path can be closed to a three-cycle. A graph with fewer edges is not maximal. A three-edge legal graph has outdegree one at every vertex and therefore is a three-cycle; loops and two-cycles are unavailable.

For an inward star with leaf weights $a\geq b\geq0$ and center weight $c$, the proposed replacement cycle has score gain

\[
b c^2+b^2a-b^2c
=b\left[\left(c-\frac b2\right)^2+ab-\frac{b^2}{4}\right].
\]

Since $ab\geq b^2$, the bracket is nonnegative. If all weights are positive, it is strictly positive. When a weight vanishes, the same comparison remains weakly valid, which is all the optimizer needs. The replacement preserves bottom feasibility and cannot affect a top choice. Thus at least one of the two directed cycles attains the bottom maximum, exactly as in equation (2).

This is a value reduction by domination, not an assertion that every legal bottom object is a cycle or that a star must be a subgraph of its dominating cycle.

## Top optimizer and profile count

A top source can have at most one top target. With no top target, its possible bottom targets are subsets of the mate/predecessor-bottom pair or of the successor-bottom singleton. Saturating either set is harmless at nonnegative weights, and the better target mass is exactly $c_i$.

If the top target is the successor top, equation (1) confines the whole neighborhood to the successor column. Adding the successor bottom saturates that column. If the target is the predecessor top, the only permitted additional target is the source's bottom mate. These give the two other values in equation (4). Adding such a bottom target cannot create reciprocity because bottom sources never target the top row. It also preserves the source's independent-neighborhood condition by construction.

The selected top arcs are reciprocal exactly when some cyclic consecutive pair of states is $(+,-)$. There is no other compatibility condition. A hand partition by the number of minus states gives:

| Minus state count | Permitted profile count | Reason |
| ---: | ---: | --- |
| 0 | 8 | Each position is independently zero or plus |
| 1 | 6 | Choose its position; its predecessor is zero and the remaining position is zero or plus |
| 2 | 3 | Choose the remaining position, which must be zero |
| 3 | 1 | The reverse top cycle is permitted |

Thus $|\mathcal S|=18$. Every permissible top neighborhood is weakly dominated by its associated saturated state without changing its top target, and every compatible state profile is attained by actual neighborhoods. This proves both inequalities needed for equality in equation (5).

The successor-bottom singleton in state zero is essential to completeness. A reciprocal top choice elsewhere may forbid adjoining the successor top even when its weight is positive. The primary correctly retains this singleton. It also correctly distinguishes thirty-six combinations of displayed scores from thirty-six fixed templates: each occurrence of $c_i$ still selects a weight-dependent attaining neighborhood. Zero weights and ties merely create more attaining choices; they do not invalidate saturation, compatibility, or attainment.

## Numerator and control

The distinct old numerator is $6A_0A_1A_2$ for one label per column plus $6\sum_i t_i b_i A_{i+1}$ for a full column pair and its successor. Every old repeat has coefficient three, giving $3\Phi_B+3\Phi_T$. The nine distinct new triples contribute $6sUV$, the three incoming repeats contribute $3s\sum_i b_i^2$, and the three outgoing repeats contribute $3s^2U$. Constant triples are absent. These terms are disjoint and account for the complete specified template.

The bottom and top maxima can be chosen independently by the established permission factorization. They are simultaneously legal with fixed $I=B,O=T$. This proves that equation (6) is an attained maximum over all legal old-repeat choices, rather than a sum of incompatible upper bounds. Old-repeat choices affect no term involving $s$, so their pointwise optimum is independent of the inserted mass.

For the displayed control, the bottom forward score is $9+2+12=23$, while the reverse score is $18+3+4=25$. The top state target masses are:

| Source | State zero | State plus | State minus |
| --- | ---: | ---: | ---: |
| $T_0$ | 5 | 2 | 4 |
| $T_1$ | 4 | 3 | 2 |
| $T_2$ | 3 | 4 | 3 |

All three squared source weights are one. Profile $(0,0,+)$ attains the sum of the three individual maxima, namely thirteen, and has no reciprocal top pair. Its neighborhoods and the reverse bottom arcs are precisely those stated in the primary. They satisfy all the full multiset conditions above.

Here $U=3$, $V=6$, $N=9$, and $(A_0,A_1,A_2)=(4,2,3)$. The distinct old terms give $144+6(6+3+8)=246$. The six terms in equation (6) are indeed $246,75,39,432,168,144$, summing to $1104$. With $s=4$, the total mass is thirteen and the exact threshold margin is $9936-10985=-1049$.

The comparison completion also checks. The full cyclic old numerator is $144+3(32+12+36)=384$. Requiring all three bottom incoming edges deletes the three opposite-row successor repeats, costing $3(9+1+4)=42$. Its old numerator is therefore $342$, and the same new-label contribution $744$ gives $1086$. The new optimum has old numerator $360$ and gains eighteen at the same total mass. This is a real improvement between legal completions, with no strict-density certificate.

## Exact inserted-mass test and boundary

At each fixed nonnegative old weight vector, an actual legal old restriction attains $K_*$. The retained six-label theorem therefore gives $\Delta=5N^3-9K_*\geq0$ for $N>0$. No cyclic assumption on the attaining repeats is used. Expanding equation (6) yields exactly

\[
f(s)=5(N+s)^3-9K_{\max}
=\Delta+as+bs^2+5s^3,
\]

with the coefficients in the primary. In particular, the incoming linear coefficient is $-27\sum_i b_i^2$ and the outgoing quadratic coefficient is $-27U$; neither loses the repeated-triple factor three.

Its derivative is $15s^2+2bs+a$. If $R=b^2-15a\leq0$, this derivative is nonnegative everywhere; at equality it is a square. Starting from $f(0)=\Delta\geq0$, improvement is impossible.

If $R>0$, the larger derivative root is $r=(-b+\sqrt R)/15$ and is the unique local minimum. A negative value somewhere on $s>0$ would force a negative minimum at a positive interior point, since the starting value is nonnegative and $f(s)$ tends to infinity. Thus it requires $r>0$. Conversely, if $r>0$ and $f(r)<0$, the inserted mass $s=r$ already gives improvement in the attained optimizer. The smaller derivative root is a local maximum and cannot provide a missing improving case.

Using $a=-2br-15r^2$ gives

\[
f(r)=\Delta-br^2-10r^3.
\]

Its strict negativity is exactly the last condition in equation (9). This establishes the full if-and-only-if test. Equality in that final comparison supplies no strict improvement. A root at zero likewise does not suffice. The argument allows $\Delta=0$, vanishing $a$ or $b$, and any zero old coordinates with $N>0$; it divides by no individual weight. If an old coordinate is zero, the entire extension has at most six positive labels, so the retained theorem in fact rules out success, consistently with the test. The all-zero old vector is excluded by the stated $N>0$ assumption; its numerator would be zero anyway.

For rational old weights, every comparison choosing a cycle, profile, and local alternative is exact. If the strict test succeeded, the fixed attaining template's deficit would remain negative for nearby positive rational inserted mass by continuity. This gives the stated route to exact rational data without claiming such weights have been found.

## Accepted scope

The complete-row family contains the canonical cyclic incoming deletion choice but also legal reverse repeats and other old neighborhoods. Its exact reduction does not extend to other incoming sets, different distinct links, or additional new labels. No theorem excluding all remaining unequal old weights is proved here. The ordinary strict-density objective remains unresolved, and this review supplies no new mathematical execution authorization or counterexample claim.
