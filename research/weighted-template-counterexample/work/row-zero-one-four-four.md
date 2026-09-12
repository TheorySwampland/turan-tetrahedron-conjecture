# Zero-or-one and two count-four rows

## Result

For every actual legal old-pair link on the fixed RBRB seed, each three-row principal matrix \(C=5J-A\) with diagonal-count multiset \((0,4,4)\) or \((1,4,4)\) is copositive. All four row supports and all positions of the low-count row are covered. The proof uses no internal selected edge of that row. It handles its actual absent loops directly; it does not add a loop or invoke a monotonicity comparison to a higher diagonal count.

Lacia read the complete entry, the [low-diagonal note](row-low-diagonal.md), the [literal pair geometry](row-count-geometry.md), the [star proof](row-star-frontier.md), and the old-edge predicate. An independent hand analyst checked the low–P saturation cases and reviewed the complementary phase argument, with a second hand check of the new inverse-color cases. No mathematical program, enumeration, model import, native solver, or proof checker was run. Only this new note was written.

## Aggregate reduction

Let the low row have count \(k\in\{0,1\}\), and give the three rows nonnegative masses \(x,y,z\). Each count-four row alone requires at least three zeros in every incident cross block, so all three cross counts are at most six. Put

\[
c=5-k,\qquad p=5-b_{LP},\qquad q=5-b_{LE},\qquad t=5-b_{PE}.
\]

The quadratic form is

\[
F=cx^2+y^2+z^2+2pxy+2qxz+2tyz,
\qquad c\ge4,\quad p,q,t\ge-1.
\]

The coefficients \(p,q,t\) are integers. If \(t\ge0\), then

\[
F\ge(y-x)^2+(z-x)^2+(c-2)x^2\ge0.
\]

If \(t=-1\) and \(p+q\ge0\), both mixed coefficients are nonnegative, or one equals \(-1\) and the other is at least one. The latter case is bounded below, after exchanging \(y,z\) if necessary, by

\[
(y-z-x)^2+(c-1)x^2\ge0.
\]

The only remaining aggregate cases have

\[
b_{PE}=6,\qquad
\{b_{LP},b_{LE}\}\in\{\{6,5\},\{6,6\}\}.
\]

A saturated cross block between count-four rows forces opposite types: P has one ordinary pair and two loops, while E has two ordinary pairs and no loops. The proof below excludes these simultaneous saturations by establishing both implications

\[
b_{PE}=b_{PL}=6\Longrightarrow b_{LE}\le4,
\qquad
b_{PE}=b_{EL}=6\Longrightarrow b_{PL}\le4.
\tag{1}
\]

## Phase convention

Reflect columns and exchange colors when needed, then rotate, to normalize P as red with pair \(e_0=\{0,1\}\) and loops 0,2. The [saturated pair proof](row-star-frontier.md) gives E the pairs \(e_0,e_1\), and gives the P-to-E block exactly the zero set

\[
N=\{02,11,21\}.
\]

A cell lists the column of the indicated first endpoint followed by the column of the second. If E is blue, P must be above E. All selected three-row supports are nonmonochromatic. These restrictions are retained whenever row order is used below.

The P-to-L block has forced zeros \(02,21\), and its ordinary-pair condition additionally requires \(01\) or \(11\), unless L is blue above P. In that inverse-color case the forced zeros are \(00,22\), and the ordinary-pair condition additionally requires \(02\) or \(12\). These assertions follow from the upper/lower pair rules, without any internal-edge premise on L. Consequently a saturated PL block has exactly one of

\[
N=\{02,11,21\},\quad Z=\{02,01,21\},
\]

or, in the inverse-color case, exactly one of

\[
X=\{00,22,02\},\qquad Y=\{00,22,12\}.
\tag{2}
\]

## Low–P saturation

Assume \(b_{PE}=b_{PL}=6\).

### Normal order

Suppose the P-to-L zeros are N or Z. For P highest, denote its two lower leaves in order by B,C. If B is blue, the old triples with P-column witnesses \(0,1,1,2\) force BC zeros \(00,02,20,22\), respectively. Explicitly they are

\[
P_0B_0C_0,\quad P_1B_0C_2,\quad
P_1B_2C_0,\quad P_2B_2C_2.
\]

If B is red, C is blue; use P-column witnesses \(2,1,1,1\) for the same four cells. If P is middle, the upper leaf is red and the lower leaf blue, and witnesses \(2,1,1,1\) again give the four corner zeros in the upper-to-lower leaf block. These are the literal four-corner triples checked in the earlier low-diagonal note. Their incident pairs are selected under both N and Z; their repeated-column cases have a red highest repeated-column vertex and its predecessor singleton, or different highest colors in the same column. The final old-edge exception does not remove them.

A normal P cannot be lowest: both higher rows would have to be red, contradicting nonmonochromaticity.

The E row now forces a fifth leaf-block zero, even when L has no loop. If E is the upper leaf and red, its pair \(e_0\) requires \(01\) or \(11\); if it is upper and blue, its pair \(e_1\) requires \(11\) or \(21\). If E is the lower leaf, its two pairs require a zero in every upper-leaf row, including row one. Each requirement is outside the four corners. Thus \(b_{LE}\le4\).

### Inverse order

Now L is blue above P and the P-to-L zeros are X or Y from (2). The table lists five forced zeros in the L-to-E orientation. A subscript is the P column used to form the old triple with that cell.

| Ordered rows | PL phase | Forced L-to-E zeros |
| :--- | :--- | :--- |
| \(L_B,E_R,P_R\) or \(L_B,P_R,E_R/E_B\) | X | \(00_1,02_1,10_2,12_1,20_1\) |
| Same orders | Y | \(00_1,02_1,10_2,12_1,21_0\) |
| \(E_R,L_B,P_R\) | X or Y | \(00_2,02_1,10_2,11_0,12_2\) |

These orders are exhaustive: if E were blue above P, PE could not be saturated. Every indicated incident pair is selected under N and X/Y. In the first two rows, the repeated-column cases have highest vertex L blue and a successor singleton, with different bottom two columns. In the last row they have highest repeated-column vertex E red and a predecessor singleton; either both relevant highest colors are red or the bottom two columns differ. The remaining triples have all three columns. Thus every displayed triple is old under the full predicate, and five distinct zeros are forced. This proves the first implication in (1).

## Low–E saturation

Assume \(b_{PE}=b_{EL}=6\). E's two ordinary pairs alone classify its three cross-block zeros. In the E-to-L orientation, they are

\[
\mathcal F=\{12,u,v\},\quad
u\in\{01,11\},\quad v\in\{10,20\},
\tag{3}
\]

when the higher of E,L is red. When that higher row is blue, the possibilities are their reflections under \(0\leftrightarrow2\):

\[
\mathcal F'=\{10,u,v\},\quad
u\in\{21,11\},\quad v\in\{12,02\}.
\tag{4}
\]

For example, if E is upper red, its pairs require one zero in every column: \(12\), then \(01\) or \(11\), then \(10\) or \(20\). If E is lower with upper L red, the lower-pair rules give the transpose of these patterns in the L-to-E orientation. Reflection handles the blue upper color. No loop or pair of L is used.

In all phases, an all-column old triple forces a P-to-L zero whenever its two incident pairs to E are selected. The following useful witnesses are independent of row order:

\[
PL_{12}\text{ through }E_0,\quad
PL_{10}\text{ through }E_2,\quad
PL_{21}\text{ through }E_0,\quad
PL_{02}\text{ through }E_1.
\tag{5}
\]

Each assertion is used only when its E-to-L incident pair is selected by (3) or (4).

### Normal P-to-L loop zeros

First suppose P-to-L has its usual forced zeros \(02,21\), together with the requirement \(01\) or \(11\).

For phase (3) with \(v=10\), witnesses (5) force \(12,10\). These, the two loop zeros, and the ordinary-pair requirement give five distinct zeros.

For phase (3) with \(v=20\), witness (5) forces \(12\). Both E-to-L diagonal pairs \(00,22\) are selected. If the highest two rows have different colors, the two same-column old triples force P-to-L zeros \(00,22\), already giving at least five zeros. If the highest two colors agree, the ordered colors must be RRB. The alternative BBR would put blue E above red P, contradicting saturated PE. In every RRB placement, the old triple

\[
P_2E_0L_0
\]

forces P-to-L zero \(20\). Its highest repeated-column vertex is red, its singleton is the predecessor, and both column-highest colors are red. The two loop zeros, \(12,20\), and the ordinary-pair requirement give five.

For phase (4) with \(v=12\), witnesses (5) again force \(12,10\), finishing as above. With \(v=02\), they force \(10\). The highest two colors must differ: in every allowable RRB order the higher of E,L is red and phase (3), not (4), applies. The selected E-to-L diagonal pairs therefore force P-to-L zeros \(00,22\). Together with \(02,21,10\), these give five.

### Inverse P-to-L loop zeros

Suppose L is blue above red P, so P-to-L has forced zeros \(00,22\).

If the higher of E,L is blue, phase (4) applies. Witnesses (5) force \(10,21\), and also \(12\) if \(v=12\) or \(02\) if \(v=02\). These three zeros and \(00,22\) are distinct.

The only remaining order is \(E_R,L_B,P_R\), with phase (3). Witnesses (5) force \(12\), and the old triple \(E_0L_0P_2\) forces \(20\). Together with \(00,22\), four zeros are present. A fifth is forced in every remaining phase:

* If \(v=10\), the all-column witness through \(E_2\) forces \(10\).
* If \(v=20,u=01\), the old triple \(E_1L_1P_0\) forces \(01\).
* If \(v=20,u=11\), the all-column witness through \(E_0\) forces \(21\).

The two repeated-column witnesses have highest repeated-column vertex E red and a predecessor singleton P red; their final color exception is absent. Every required incident pair is selected in its stated phase. This exhausts all inverse orders and proves the second implication in (1).

## Scope

The two literal implications (1) exclude every dangerous aggregate pattern, proving copositivity of the requested \((0,4,4)\) and \((1,4,4)\) strata at arbitrary nonnegative row masses. In fact, their local proof does not require any selected internal edge of L; no new edge is introduced to obtain the conclusion. The result concerns actual legal links on the ordered RBRB seed, not arbitrary matrices satisfying only the older count inequalities. It supplies no strict counterexample and does not close all other three-row or four-row profiles.

The stated pair phases, order coverage, selected incident pairs, and literal old-triple witnesses received independent hand review. This note is complete and frozen after that review; no execution budget was opened or consumed.
