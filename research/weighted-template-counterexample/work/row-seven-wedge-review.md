# Count-seven positive endpoint review

## Verdict

**PASS** for the complete [count-seven positive endpoint note](row-seven-wedge.md), frozen at SHA-256 `19b2e1902208e6a91759ee53e76c84aed93a7014a3a920a8d7e6bf13c1cca414`.

For an actual legal old-pair link on the fixed ordered RBRB seed, a count-seven block whose two endpoint internal counts are positive makes every containing triangle's crossing sum at most seventeen. This is a literal legality theorem, with no third internal-count, other crossing-count, mass, score, or matrix premise. The improvement-only consequence is that every count-seven block has an endpoint of internal count zero. Combined with the retained endpoint-at-most-two theorem, the remaining improving endpoint types are `(0,0)`, `(0,1)`, and `(0,2)`, up to endpoint exchange.

Lacia read the complete [entry](../ENTRY.md) and primary note, the literal `present()` definition in the [model source](row-link-model.py) as text, and the relevant frozen pair, cover, center, contraction, and count-three endpoint premises. Lacia independently checked the endpoint exhaustion, all physical ordinary-pair placements, both six-clause tables, every loop chain, and the final scope. A separate bounded hand reviewer independently checked the complete two-loop argument, including all eighteen displayed table rows and the restricted lower-blue row exchange, and returned PASS. No mathematical program, source import, AST processing, formula generation, program enumeration, native solver, proof checker, or historical replay was used. Hashing was file metadata inspection. Only this review was written.

The earlier erroneous lower-coordinate argument and its withdrawn fixtures and third-count refinement are not premises of this review. The corrected lower table was derived afresh from its six physical witnesses. The separate conditional contraction and three-saturated-cover calculation are also unnecessary for the accepted theorem.

## Endpoint exhaustion and normalization

The retained joint pair proof applies to arbitrary legal two-row restrictions, before any weighted or score condition. With exactly two missing crossing cells, two ordinary pairs in one row would require missing cells in all three columns or rows. An ordinary pair in each endpoint row would impose incompatible two-row and two-column requirements. Thus at most one ordinary pair occurs across both endpoints.

Consequently, if both internal counts are positive, either both endpoints have a loop, or one has an ordinary pair and the other has a loop. If an endpoint has no loop, its positive internal count supplies the ordinary pair, leaving the opposite endpoint unable to contain another ordinary pair. These cases are exhaustive; extra selected internal pairs only add restrictions and are not needed by the contradiction.

Cyclic column rotation preserves the literal predicate. Reflection accompanied by color exchange reverses predecessor and successor and exchanges the occupied left and right columns together with their colors, preserving the final deletion condition. These operations do not permute physical rows. They normalize supports `012`, `013`, and `123` to ordered colors RBR or RBB, while the actual support `023` is treated as RRB. After any such normalization, cyclic rotation takes any selected ordinary pair to `01` or a chosen loop to column zero.

The only full row exchange used in the proof swaps the two blue lower roles in RBB. This restricted exchange is valid, including repeated rows and labels. With one highest-red vertex, colors at the occupied columns and equality of the bottom two columns are unchanged. With two highest-red vertices in different columns, both column-highest colors are red, so the deletion exception cannot distinguish the lower blue roles; with a repeated highest-red label, the relevant colors and bottom-column comparison are likewise unchanged. Triples avoiding the highest red row are monochromatic blue. The proof does not use arbitrary physical RBRB row permutations.

## Literal cover and label map

For physical order A red, B blue, C of either color, the old crossing triples are exactly the nine triples of sum zero and the six triples `(i,i,i−1)` and `(i,i−1,i)`. The extra triples have a red highest repeated-column vertex and predecessor singleton, and their bottom two columns differ. The other repeated-column shape has B,C repeating; its otherwise permitted blue successor case is deleted by the final exception. For RRB, the exact relation is the nine triples of sum two plus the six all-column triples. No predecessor triple is deleted there. These are the complete crossing lists used in the primary.

In either nine-triple cover, each crossing pair uniquely determines its third column, so the cover partitions all twenty-seven crossing pairs. Crossing sum eighteen leaves exactly nine missing pairs, giving exactly one missing pair in each cover triple. The same cover proves the universal upper bound eighteen. Excluding equality therefore proves at most seventeen by integrality.

The label notation in the ordinary-pair argument is distinct from a raw matrix indicator. For a highest-endpoint cover indexed by `(a,p)`, a physical triple `(a,p,t)` gives the literal clause

\[
X_{a,p}\ \lor\ Y_{a,-a-t}\ \lor\ Z_{-p-t,p}.
\]

Substitution of the six extras reproduces every entry of the first clause table. This relation is symmetric in the two lower crossing roles; every internal condition used after naming those roles is checked separately.

For the lower-edge cover indexed by `(b,c)`, the correct physical-to-label map is

\[
(a,b,c)\quad\longmapsto\quad
X_{b,c}\ \lor\ Y_{b,-a-b}\ \lor\ Z_{-a-c,c}.
\]

Its six raw witnesses give the following independent check of the corrected table:

| Physical A,B,C columns | Literal missing-pair clause |
| --- | --- |
| `101` | `X01 or Y02 or Z11` |
| `212` | `X12 or Y10 or Z22` |
| `020` | `X20 or Y21 or Z00` |
| `002` | `X02 or Y00 or Z12` |
| `110` | `X10 or Y11 or Z20` |
| `221` | `X21 or Y22 or Z01` |

Each witness has its repeated-column pair meeting the highest red row, its singleton at the predecessor, and different bottom columns. It is therefore old for both bottom colors, including the final deletion check. In particular the Z coordinates are obtained from the missing CA pair, rather than by transposing the X indexing informally.

## Two loop

The displayed loop rules follow directly from repeated-label triples. An upper red or blue loop at i forces missing cell `i,i−1` or `i,i+1`. A same-color lower loop at j forces the transposed cell `j−1,j` for red or `j+1,j` for blue. For an opposite-color lower loop, the same-column triple is old and forces `jj`; the otherwise permitted off-diagonal repeated-label triple is removed by the final exception. These checks justify the rules in every physical placement.

For each displayed seven-block, its two forced zeros are distinct, and hence exhaust its missing cells. Lacia checked every cover implication and every remaining selected endpoint pair. The complete usual-support chains use the following cover triples, in the physical A,B,C order:

| Seven-block and bottom color | Loop phase 0 | Loop phase 1 | Loop phase 2 |
| --- | --- | --- | --- |
| AB, either | Covers `021,201`; unblocked extra `221` | Double zero in `012` | Covers `222,012`; unblocked extra `212` |
| AC, red | Covers `210,012`; unblocked extra `212` | Double zero in `021` | Covers `021,222`; unblocked extra `221` |
| BC, red | Double zero in `000` | Covers `000,021`; unblocked extra `020` | Covers `201,222`; unblocked extra `221` |
| BC, blue | Double zero in `000` | Covers `000,021`; unblocked extra `020` | Covers `201,222`; unblocked extra `221` |

The blue-bottom AC case follows from the separately justified lower-blue exchange. In every final extra, the pair not obtained by the displayed cover deductions lies outside the complete two-zero set of the seven-block.

For exceptional RRB, the crossing relation is symmetric in the named U,V,T roles, but the internal zeros still require their physical verification. For the red/red edge, U is the actual upper red row, so its loop gives `X02`, while the lower red loop at j gives `Y_j,j−1` toward the bottom blue row. For a red/blue edge, the blue endpoint is bottommost. If the edge is physical AC, then `X=AB` and `Y=CB`; if it is physical BC, then `X=BA` and `Y=CA`. In the latter placement, the forced physical cells `AB20` and `ACjj` transpose to `X02` and `Yjj`, exactly as claimed.

Both exceptional tables then check directly in U,V,T coordinates. Phase zero has two missing pairs in cover `002`. Phase one uses covers `020,110` and ends at the all-column triple `120`. Phase two uses covers `122,002` and ends at the all-column triple `102`. Each remaining M entry is selected under its exact two-zero set. Thus every exceptional edge, loop phase, and physical endpoint placement is covered.

## Ordinary pair at a highest-row block

For an ordinary pair at the highest red row A, the two necessary zero columns produce exactly the four displayed X sets. The pair toward T translates to `(Y02 or Y11)` and `(Y01 or Y10)` under the checked cover map. The phases containing X01 force Y10, while the `00` extra forces Z10. Phase `{02,11}` forces Y20 from the `22` extra and Z20 from the `10` extra. Phase `{11,12}` first forces Y02, which blocks Z02 in the `22` extra and again forces Y20; the `10` extra forces Z20. Each contradiction is between different labels of the same cover cell. This argument indeed does not require a loop at the other endpoint.

For an ordinary pair at the lower endpoint P, the four lower-pair patterns beneath red are `{10,20}`, `{10,21}`, `{11,20}`, and `{11,21}`. An A loop requires a zero among `02,10,21`; hence `{11,20}` has no A loop, and the other three patterns have exactly the loop availability shown in the primary.

The pair toward T gives raw PT requirements `(00 or 10)` and `(02 or 12)`, whether P is the middle blue row or is the bottom row beneath a blue middle row. In the latter placement these are the transposed physical lower-pair requirements. They become `(Z00 or Z21)` and `(Z10 or Z01)`. In the two X10 phases, the `00` extra forces Y01 and the pair condition forces Z01. In the remaining `{11,21}` phase, the only A loop is at two; its AT21 zero forces Y20, whereas the `10` extra forces Z20. Thus all high-touching endpoint placements are excluded without an unproved internal-rule symmetry.

## Ordinary pair at the lower-row block

If B contains pair `01`, its upper-blue pair rule gives one X zero among `00,10` and another among `02,12`, exactly the four displayed phases. Its pair beneath highest red A gives `(Y02 or Y11)` and `(Y01 or Y10)`. Both X02 phases force Y11 from the pair condition and Z11 from the physical `101` extra. Phase `{00,12}` falsifies the physical `002` extra: X02 is absent, Y00 is blocked by X00, and Z12 is blocked by X12.

In the last phase `{10,12}`, a red C loop would require a diagonal BC zero and is impossible. A blue C loop requires one of `10,21,02`, leaving only the loop at zero. Its AC00 zero forces Z00. The physical `002` extra forces Y00 because X02 is absent and Z12 is blocked by X12. This is the required contradiction; no surviving lower phase or third-count assumption remains.

If C contains pair `01`, the lower-pair rule beneath blue B gives the four X phases in the primary. The pair toward red A gives `(Z20 or Z11)` and `(Z10 or Z01)`. Both X20 phases force Z11 from the pair condition and Y11 from the physical `110` extra. Phase `{00,21}` has no upper-blue B loop, whose possible forced cells are `01,12,20`.

In the remaining `{01,21}` phase, the only possible B loop is at zero. Its AB00 zero forces Y00. The physical `020` extra forces Z00 because X20 is absent and Y21 is blocked by X21. This excludes the final case for either color of C. These are all lower-row phases, and the verified reflection/color exchange supplies physical support `123`.

## Exceptional ordinary pair

Write the raw blocks with the ordinary-pair endpoint P first, as in the primary. For every physical P position in RRB, the pair requirements give one X zero in each of columns 1 and 2, both in rows 0 or 1. An upper red pair has those requirements directly. A lower pair beneath red has them after transposition; this covers the middle red and bottom blue endpoint positions. The identical position check applies to the pair's other block Y.

The phase deductions all hold in endpoint coordinates. In U2 and U4, X12 forces Y12 selected by cover `122`. The old all-column triple containing pair P01 and T2 forces Y02 missing, and cover `002` then selects Z02. The all-column triple `102` is unblocked because X10 is outside either X zero set. In U3, covers `020` and `110` select Z20 and Y10, respectively, and the all-column triple `120` is unblocked.

In U1, a blue loop endpoint L is bottommost beneath red and requires a diagonal X zero, which is unavailable. For a red L, the loop rule in PL orientation requires cell `j−1,j` in every remaining physical arrangement: it is either the red/red lower-loop rule or the transpose of the upper-red rule. Thus only loop one is available, through X01. Toward T, this loop forces Z10 whether L is upper red or is middle red beneath the other red row. Cover `020` selects Z20; cover `110`, with X11 selected and Z10 missing, selects Y10. The all-column triple `120` is again unblocked. This verifies the internal rule in each position, rather than transferring it through the symmetric crossing relation.

All four ordinary-pair phases are therefore excluded on the exceptional support. Together with the usual cases and two-loop proof, this completes the universal literal theorem.

## Consequence and remaining scope

The retained large-cross contraction already proves that an improving four-row link has every crossing count at most seven and that each seven-block lies in at least one saturated containing triangle. These are improvement-only statements using the established proper-support result. If both endpoint internal counts were positive, the new literal theorem would exclude every such saturated triangle. Hence their product must be zero in an improving candidate. No additional unit-score, determinant, cofactor, or principal-matrix premise enters this implication.

The retained count-three endpoint theorem separately bounds both endpoints of an improving seven-block by two. The resulting unordered possibilities are exactly `(0,0)`, `(0,1)`, and `(0,2)`. The new result removes positive-positive types `(1,1)` and `(1,2)` from the previously retained improving possibilities; it does not assert these are the only positive-positive types covered by its stronger unconditional statement.

The formal B matrix has endpoint counts one and two at its seven-block and two saturated containing triangles. The universal literal result therefore excludes every physical realization of B, independently of its other diagonal entries and formal weighted arithmetic. This gives a hand explanation of the B part of the earlier exact-placement exclusion; it does not replace, replay, or enlarge that retained execution record.

An endpoint of count zero has no loop or ordinary pair, so neither proof case applies to `(0,2)`, whether its nonzero endpoint contains two loops or one ordinary pair. The note makes no legality claim for the surviving patterns and closes neither every count-seven block nor the entire four-row route. It supplies no actual strict-density construction. The best actual verified density remains `5/9`, and the ordinary counterexample objective remains unresolved.

## Source pin

The final primary digest in the verdict was checked after the complete hand review. The following retained source digests were inspected as file metadata:

| Source | SHA-256 |
| --- | --- |
| [Literal model source](row-link-model.py) | `2dd57647be2d0d5909e3b57ceb612ecda25eea78606e3fd2042702eef1762a17` |
| [Joint pair and cover geometry](row-count-geometry.md) | `1e89fa32c3a1c9ec2db0c1ff499108f99a3af5e329eb2d74c39dd81e6ee91547` |
| [Endpoint phase classification](row-seven-pair.md) | `5fe90d1892773a114a23d8d3b71aef6c91627e0b558d0ed9e3e8a7afe2c58a7a` |
| [Literal center and crossing relation](row-seven-center.md) | `f2e8163d9887fcc1472b03b1218061bee25e5669bdf7d450bb91813a624d15d8` |
| [Large-cross contraction and necessary saturation](row-large-cross-four.md) | `8855b4ce96ba55878943b4738efaa03061d0c64c9ab4de10d72e3843e986c726` |
| [Count-three endpoint theorem](row-seven-triangle.md) | `303b7975aef9f4a509c6f59653f3c65a1e00b48e3da73bdbfe6f2c4cb8e661aa` |
| [Formal B matrix](row-seven-contraction.md) | `1af3e5bcdd2224522e72a51ed6d57e708de2c3fd148764328453bb2256118cc4` |

No correction to the frozen primary was required by this review. The PASS applies to the exact primary digest above.
