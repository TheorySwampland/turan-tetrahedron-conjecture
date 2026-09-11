# Uniform template enumeration

The exact maximum among uniform templates with one through six labels is respectively

\[
0,\quad \frac38,\quad \frac59,\quad \frac{33}{64},\quad \frac{66}{125},\quad \frac59.
\]

This rules out a strict counterexample in this finite range. By the cloning argument below, it also rules out every rational-weight template with an integer weight representation of total denominator \(Q\le6\). It does not bound templates with larger denominator or arbitrary weights on a fixed number of labels. The density maxima have short analytic proofs independent of the enumeration; the enumeration additionally supplies exact template counts and witnesses.

## Exact result

All counts distinguish labels. The empty template is included. Every vertex weight is \(z_i=1\), so \(Q=m\) and the density numerator is \(K=3r+6t\), with \(r\) repeated-label edges and \(t\) distinct-label edges.

| Label count \(m\) | Pair states | Admissible template count | Maximum \(K\) | Maximum density | Maximizer count | \(9K-5m^3\) |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 1 | 1 | 0 | 0 | 1 | -5 |
| 2 | 3 | 3 | 3 | 3/8 | 2 | -13 |
| 3 | 27 | 45 | 15 | 5/9 | 2 | 0 |
| 4 | 729 | 5,689 | 33 | 33/64 | 60 | -23 |
| 5 | 59,049 | 10,250,203 | 66 | 66/125 | 1,050 | -31 |
| 6 | 14,348,907 | 443,759,251,533 | 120 | 5/9 | 270 | 0 |

[uniform-result.json](uniform-result.json) stores an exact edge-list witness for each row, the optimum-score distribution over pair states, the complete count, execution metadata, and the direct audit below. All edge lists use labels starting at zero. Its `results[m-1].independent_direct_edge_subset_audit.inclusion_maximal_isomorphism_representatives` field, for \(m\le4\), contains every inclusion-maximal template up to relabeling with its orbit size. For \(m=4\), there are 224 inclusion-maximal labeled templates and 13 isomorphism classes. These representatives can support a separate arbitrary-weight analysis; their inclusion here makes no assertion about that analysis.

## Complete reduction

Write an edge \(aab\) as an arc \(a\to b\). A pair \(\{a,b\}\) has exactly three possible states: neither arc, \(a\to b\), or \(b\to a\). Both arcs would make the four-label multiset \(aabb\) a tetrahedron.

A distinct-label edge \(abc\) is allowed only if no vertex among \(a,b,c\) has arcs to both other vertices. Indeed, the four triples of \(aabc\) are \(abc,abc,aab,aac\). Thus an outgoing two-star together with its distinct triple is forbidden. Once these restrictions are imposed, the only remaining condition is that no four distinct labels support all four distinct triples. The multisets \(aaaa\) and \(aaab\) already lack an \(aaa\) edge. These cases exhaust all multiplicity patterns of a four-label multiset.

The program enumerates all \(3^{\binom m2}\) pair states. For each state, it computes the allowed mask of distinct triples. A separate table over all \(2^{\binom m3}\) distinct-edge masks determines, for each allowed mask, the number of tetrahedron-free subsets, their maximum cardinality, the number attaining that maximum, and one witness. A subset zeta transform computes these values exactly with integer arithmetic. During each transform stage, the families being combined are disjoint; counts therefore add, while optimal counts add only when the two optima tie. Summing over pair states counts each complete template once.

For \(m\le4\), the program also enumerates every subset of all permitted edge positions directly, including subsets with reciprocal arcs, and tests every four-label multiset literally. The direct calculation agrees on admissible counts, optimum numerators, and maximizer counts. In addition, every pair-state/distinct-subset combination through \(m=4\) is checked against the literal predicate, and every distinct-table optimal count through \(m=5\) is checked by explicit submask enumeration. Every retained witness through \(m=6\) passes the literal full-multiset checker. There is no independent literal enumeration of all \(443{,}759{,}251{,}533\) admissible six-label templates.

An independently delegated audit reproduced the direct counts through four labels and derived the analytic proofs below. It also checked the five-label maximizer count independently: there are 30 seven-edge distinct triple systems, each admitting exactly 35 legal eight-arc systems, giving \(30\cdot35=1050\).

A final independent code audit checked the subset-transform invariants, directly compared all allowed masks and submasks through five labels for total counts, optima, multiplicities, and witnesses, and checked every stored optimum witness and histogram total. It found no discrepancy. The six-label total count has code review and smaller-instance cross-checks; the six-label optimum additionally has the analytic proof below.

## Analytic bound

Let \(d^+(v)\) be the outgoing degree at label \(v\). Each outgoing two-star forces its three-label set to be absent. A three-label set supports at most one outgoing two-star, because two different centers would require reciprocal arcs. Consequently

\[
\sum_v\binom{d^+(v)}2\le\binom m3-t,
\qquad
\sum_v d^+(v)=r.
\]

For a fixed sum \(r\), the left side is minimized when the nonnegative degrees differ by at most one. This follows by moving one unit from a degree \(p\) to a degree \(q\) whenever \(p\ge q+2\), decreasing the sum by \(p-q-1>0\).

For one label, no edge is permitted. For two labels, there is at most one repeated edge, giving \(K\le3\). For three labels, \(r\le3\) and \(t\le1\), giving \(K\le15\).

For four labels, \(t\le3\) and \(r\le6\). If \(r\le5\), then \(r+2t\le11\). If \(r=6\), the outgoing-star bound has minimum \(2\), hence \(t\le2\), and \(r+2t\le10\). Thus \(K\le33\).

For five labels, every absent triple lies in exactly two of the five four-label sets. To leave every four-set incomplete requires at least three absent triples, giving \(t\le7\). If \(r\le8\), then \(r+2t\le22\). If \(r\ge9\), the outgoing-star bound has minimum at least four, giving \(t\le6\); since \(r\le10\), again \(r+2t\le22\). Thus \(K\le66\).

For six labels, at least six distinct triples must be absent, so \(t\le14\). To prove this, each absent triple covers exactly three of the 15 four-label sets. Fewer than five absent triples cannot cover them all. Exactly five would have to cover them without overlap. No two of those five triples could share a pair, since their union would then be a four-set counted twice. Their 15 distinct pairs would therefore partition all pairs of six labels. At each label this would require the odd number of incident pairs, five, to equal twice the number of incident absent triples, an impossibility.

If \(r\le12\), this gives \(r+2t\le40\). The only other possibilities are \(r=13,14,15\), for which the minimum outgoing-star counts are \(8,10,12\), respectively. Therefore the corresponding upper bounds on \(r+2t\) are \(37,34,31\). This proves \(K\le120\).

All the stated bounds are attained. Start with the cyclic three-label template

\[
E=\{001,112,022,012\}.
\]

Use group sizes \((1,1,1)\), \((2,1,1)\), \((2,2,1)\), and \((2,2,2)\) for \(m=3,4,5,6\), and pull back the edge relation to the individual unit labels in each group. These give numerators \(15,33,66,120\), respectively. The two-label bound is attained by its single repeated edge.

## Denominator corollary

Given any admissible template with integer weights \(z_i\ge0\) and total \(Q\), discard labels of weight zero and replace label \(i\) by \(z_i\) unit-weight clone labels. A triple of clone labels is an edge exactly when its image under the original-label map is an original edge. The resulting template has \(Q\) uniform labels. Every four-label multiset maps to an original four-label multiset, which has an absent face, so the pulled-back template remains admissible.

For an original distinct edge \(abc\), the cloned contribution is \(6z_az_bz_c\). For an original repeated edge \(aab\), clone edges with three distinct clone labels contribute \(6\binom{z_a}{2}z_b\), and clone edges with a repeated clone label contribute \(3z_az_b\). Their sum is exactly

\[
6\binom{z_a}{2}z_b+3z_az_b=3z_a^2z_b.
\]

Thus the cloning preserves \(K\) and \(Q\). The uniform bound for \(Q\le6\) proves that no rational template with such a representation satisfies \(9K>5Q^3\). The argument does not permit rounding a larger denominator to six, and supplies no bound for \(Q>6\).

## Reproduction

From the repository root, run:

```sh
uv run --no-project --cache-dir /private/tmp/weighted-template-uv-cache research/weighted-template-counterexample/work/enumerate_uniform.py --max-m 6 --output research/weighted-template-counterexample/work/uniform-result.json
```

The program uses only the Python standard library and one CPU worker. The recorded environment was Python 3.14.6, `uv 0.11.24`, and macOS 26.5.2 on arm64. The six-label main enumeration took 68.305860 seconds; the five-label enumeration took 0.140185 seconds. The small direct audits and canonicalization take less than one additional second on this machine. Timing and platform metadata naturally change on reproduction. The original run was limited to one worker and a 120-second budget; no larger enumeration was attempted. After the six-label run, the small direct audit was extended to emit maximal isomorphism representatives and rerun separately without repeating the six-label computation; the core enumeration remained unchanged.

Recorded SHA-256 hashes:

* `enumerate_uniform.py`: `5ef562c64b0d7ee9aa8528820c394ef047af5bce31af232c9ca51e4cbe9d539b`.
* `uniform-result.json`: `b0483e94093229ed0d30decc8484e10325d605dcce3061e1e01d983f0e7c5bf0`.

The exact result is a finite exclusion and an analytic structural bound. The unrestricted counterexample task remains open.
