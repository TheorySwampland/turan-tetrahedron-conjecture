# Covering the exceptional row triangle

## Claim

For every legal old-pair link on the fixed RBRB seed,

\[
b_{02}+b_{03}+b_{23}\le18.
\]

Here \(b_{rs}\) counts selected link pairs between rows \(r,s\). This strengthens the earlier bound 21 for this row triple. It uses only original old-edge legality; there is no unit-score, diagonal, row-mass, or finite ordinary-density premise.

## Nine old edges

Write \(U_i=(0,i)\), \(V_i=(2,i)\), and \(W_i=(3,i)\), with cyclic columns \(i\in\mathbb Z/3\mathbb Z\). The row colors are red, red, blue, in that order. Consider

\[
\{U_i,V_i,W_{i-1}\},\qquad
\{U_i,V_{i-1},W_i\},\qquad
\{U_{i-1},V_i,W_i\}.
\]

All nine triples are present under the retained literal old-edge rule in [the independent certificate checker](row-cone-certificate.py). Each has a repeated column \(i\), a singleton column \(i-1\), and a red upper vertex in its repeated column. Thus it avoids the first two forbidden two-column cases. The cyclic left column is \(i-1\), and the right column is \(i\). For the last two displayed types, the left-column vertex is red, so the final blue-left/red-right exception does not apply. For the first type, the left-column vertex is blue, but the two lowest vertices occupy columns \(i\) and \(i-1\), so they are not in the same column; the final exception again does not apply.

The exact integer labels \(3r+i\) are:

| Column \(i\) | Singleton in row 3 | Singleton in row 2 | Singleton in row 0 |
| ---: | --- | --- | --- |
| 0 | \((0,6,11)\) | \((0,8,9)\) | \((2,6,9)\) |
| 1 | \((1,7,9)\) | \((1,6,10)\) | \((0,7,10)\) |
| 2 | \((2,8,10)\) | \((2,7,11)\) | \((1,8,11)\) |

## Pair partition

Fix any two of the rows. As the singleton position ranges over the three choices and \(i\) ranges over the columns, their column pairs have the three forms

\[
(i,i),\qquad(i,i-1),\qquad(i-1,i).
\]

These are the nine distinct ordered column pairs. Thus the cross-pair sets of the nine old triples partition all 27 pairs between the three rows. Every old triple allows at most two of its three link pairs: selecting all three would violate that old edge's link-legality clause. Summing the nine inequalities counts every selected cross pair exactly once and gives the claimed bound 18.

The argument was found by an independent analytic agent and its child, then checked directly by Lacia before encoding. No mathematical program or enumeration was used in deriving this proof. The new prescribed preflight additionally checks the nine explicit old edges and the 27-pair partition against the frozen predicates; that execution is recorded separately in [the completion note](row-completion.md).
