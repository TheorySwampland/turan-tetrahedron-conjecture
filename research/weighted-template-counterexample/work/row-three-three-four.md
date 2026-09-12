# Three-three-four row stratum

## Result

Every actual legal old-pair link on the fixed RBRB seed has a copositive principal matrix \(C=5J-A\) on every three-row support with diagonal-count multiset \((3,3,4)\). This covers all four supports and every position of the count-four row. Such a support cannot supply a strict row-mass improvement.

More precisely, if \(u,v\) are the count-three rows and \(w\) is the count-four row, legality gives the implication

\[
a_u=a_v=3,\quad a_w=4,\quad b_{uw}=b_{vw}=6
\quad\Longrightarrow\quad b_{uv}\le5.
\tag{1}
\]

The pair bounds already give every cross count at most six. The only noncopositive aggregate profile within those bounds has all three cross counts equal to six. The proof below excludes its actual realization; it does not infer realizability from a formal count matrix.

Lacia read the complete exploration entry, the [row geometry](row-count-geometry.md), the [star frontier](row-star-frontier.md), the [first low-diagonal stratum](row-low-diagonal.md), and the literal \(\texttt{present()}\) predicate in [the frozen row-link source](row-link-model.py). The aggregate classification and the count-four type-E case were developed with independent hand-analysis agents. This note uses source reading and hand reasoning only: no mathematical program, enumeration program, model import, native solver, or proof checker was executed. Only this new note is written; no frozen source or campaign is changed.

## Exact aggregate classification

Use masses \(x,y,z\ge0\) on \(u,v,w\), respectively, and put

\[
p=5-b_{uv},\qquad q=5-b_{uw},\qquad t=5-b_{vw}.
\]

The [joint pair inequality](row-count-geometry.md) says that a cross count at least seven requires endpoint diagonal sum at most four. Here the endpoint sums are six or seven, so every cross count is at most six. Consequently \(p,q,t\) are integers at least minus one. The retained triangle bound is \(b_{uv}+b_{uw}+b_{vw}\le18\); the potentially dangerous triple of sixes attains it.

The complementary quadratic form is

\[
F=2x^2+2y^2+z^2+2pxy+2qxz+2tyz.
\tag{2}
\]

If \(p\ge0\), then

\[
F\ge2x^2+2y^2+z^2-2xz-2yz
=(z-x-y)^2+(x-y)^2\ge0.
\tag{3}
\]

If \(q\ge0\), then

\[
F\ge2x^2+2y^2+z^2-2xy-2yz
=(z-y)^2+(x-y)^2+x^2\ge0.
\tag{4}
\]

The case \(t\ge0\) follows by exchanging \(x,y\). Integrality means these three cases cover every profile except \(p=q=t=-1\). At that exceptional profile,

\[
F(1,1,1)=-1,\qquad F(1,1,2)=-2.
\tag{5}
\]

Thus the exact aggregate obstruction is

\[
A_*=
\begin{pmatrix}
3&6&6\\
6&3&6\\
6&6&4
\end{pmatrix}.
\tag{6}
\]

Its uniform formal score is \(46>45\). It satisfies the pair and triangle count bounds, but no actual legal link realizing it is supplied or assumed.

The aggregate equality boundary is also explicit. The only copositive profile in these integer ranges admitting a nonzero nonnegative null vector has \(p=0,q=t=-1\), with null ray \((x,y,z)=(1,1,2)\). Indeed, the baseline in (4) is positive definite, while the null ray of (3) has all three coordinates positive; increasing any one of its three mixed coefficients makes the form positive there. This is an aggregate statement and does not assert existence of an actual equality link.

## Internal type and normalization

Let \(e_i=\{i,i+1\}\), with columns modulo three. A count-three row has type L, three selected loops, or type Q, one selected ordinary pair and one allowed loop. A count-four row has type P, one ordinary pair and two loops, or type E, two ordinary pairs and no loops. These exhaust the possibilities because ordinary pairs contribute two to a diagonal count and loops contribute one.

For a red row containing \(e_i\), allowed loop positions are \(i,i-1\); for a blue row they are \(i+1,i-1\). The pair-zero rules and their reflection symmetry are proved in the preceding notes. In a block whose upper row is normalized red, an upper loop at \(i\) forces zero \(i,i-1\). A lower red loop at \(j\) forces \(j-1,j\), and a lower blue loop forces \(j,j\). Zero cells forced by different loops, including loops in opposite endpoints, are distinct.

It follows immediately that a low row of type L prevents saturation of the low-low block: the other count-three row has at least one loop, so there are at least four distinct zeros and \(b_{uv}\le5\). To prove (1), it therefore suffices to consider two low rows of type Q.

Simultaneous cyclic rotation of columns preserves the predicate. Column reflection together with color exchange also preserves it, including the final deletion rule. These symmetries do not permute row order. Each actual three-row restriction of RBRB is nonmonochromatic; its ordered colors, after normalizing its highest row red, are RBR, RBB, or RRB.

We write a two-digit cell \(ij\) with its first digit in the first named endpoint, even when that endpoint is lower in the seed. Transposition changes this block orientation only.

## Count-four type P

Normalize P to red with ordinary pair \(e_0\) and loops \(0,2\). The already proved saturated Q/P classification gives the following necessary phases:

| Q color | Q pair and loop | Zero set oriented P to Q | Required order |
| --- | --- | --- | --- |
| Red | \(e_1\), loop \(1\) | \(Z=\{02,01,21\}\) | Either |
| Blue | \(e_0\), loop \(1\) | \(N=\{02,11,21\}\) | P above Q |

Both incident blocks therefore have zero set N or Z. All cells used below are selected under either set.

P cannot be lowest: every differently colored Q neighbor would have to be below it, whereas the three rows are nonmonochromatic. If P is in the middle, its upper neighbor is red and its lower neighbor is blue. These facts leave the following exhaustive cases.

| Ordered rows and colors | Four old triples | Forced low-low zeros |
| --- | --- | --- |
| \(P_R,A_B,B_R\) or \(P_R,A_B,B_B\) | \(P_0A_0B_0,\ P_1A_0B_2,\ P_1A_2B_0,\ P_2A_2B_2\) | \(00,02,20,22\) in AB |
| \(P_R,A_R,B_B\) | \(P_2A_0B_0,\ P_1A_0B_2,\ P_1A_2B_0,\ P_1A_2B_2\) | \(00,02,20,22\) in AB |
| \(A_R,P_R,B_B\) | \(A_0P_2B_0,\ A_0P_1B_2,\ A_2P_1B_0,\ A_2P_1B_2\) | \(00,02,20,22\) in AB |

In the first row, the first and fourth triples have one column and differently colored highest two rows; the other two have three columns. In each other row, the second and third triples have three columns. The remaining triples have a red highest repeated-column vertex and a predecessor singleton. Both occupied-column highest vertices are red, so the predicate's final blue-left/red-right deletion does not apply.

Each displayed old triple has both P-incident pairs selected under N and Z, forcing the remaining low-low pair to be absent. The four distinct corner zeros prove \(b_{uv}\le5\), as required. This proof covers every admissible P position and uses the actual ordered color types rather than a row-permutation assumption.

## Count-four type E

Normalize E to red with ordinary pairs \(e_0,e_1\). The [Q/E pair classification](row-low-diagonal.md) gives three necessary saturated phases, with every zero set oriented Q to E:

| Q phase | Q pair and allowed loop | Zero set |
| --- | --- | --- |
| Red Q, above or below E | \(e_0\), loop \(0\) or \(2\) | \(N=\{02,11,21\}\) |
| Blue Q above E | \(e_1\), loop \(0\) or \(2\) | \(H=\{20,11,01\}\) |
| Blue Q below E | \(e_0\), loop \(1\) | N |

The last row is the inverse-color phase from the preceding proof; it cannot be treated as a Q row with an arbitrary missing P loop.

Two reusable all-column arguments reduce the ordered cases. If leaves X,Y both have phase N, the old triples

\[
X_1Y_2E_0,\qquad X_2Y_1E_0
\]

force leaf zeros \(12,21\). If X has phase N and Y phase H, the old triples

\[
X_0Y_2E_1,\qquad X_1Y_0E_2,\qquad X_2Y_1E_0
\]

force \(02,10,21\) in the X-to-Y orientation. Their E-incident pairs avoid the displayed zero sets. These triples have three columns and are old in every row order.

After E is normalized red, the nine nonmonochromatic ordered cases are exactly those in the following table. A and B name the two leaves in their actual row order.

| Ordered case | Argument below |
| --- | --- |
| \(A_R,B_B,E_R\) | Normal mixed phase |
| \(A_B,B_R,E_R\) | Normal mixed phase |
| \(A_B,B_B,E_R\) | Two upper blue leaves |
| \(A_R,E_R,B_B\) | Red upper leaf and blue lower leaf |
| \(A_B,E_R,B_R\) | Normal mixed phase |
| \(A_B,E_R,B_B\) | Blue leaves on opposite sides |
| \(E_R,A_R,B_B\) | Red then blue below E |
| \(E_R,A_B,B_R\) | Blue first below E |
| \(E_R,A_B,B_B\) | Blue first below E |

### Normal mixed phase

One leaf is red with phase N; the other is blue above E with phase H. The N-to-H all-column argument forces three zeros \(02,10,21\). The lower of the two leaves has a selected loop at column \(0\) or \(2\). Because the leaf colors differ, this loop forces the same-column cell \(00\) or \(22\) to be zero: the same-column old triple consists of the upper leaf vertex and two copies of the lower loop vertex, whose highest two colors differ. This fourth zero is outside the first three.

This covers both mixed-color cases with E lowest and the middle case \(A_B,E_R,B_R\).

### Two upper blue leaves

For \(A_B,B_B,E_R\), both leaf phases are H. All three cells in column two of each Q-to-E block are selected. The five old triples

\[
A_2B_0E_2,\quad A_1B_1E_2,\quad A_1B_0E_2,\quad
A_0B_2E_2,\quad A_0B_1E_2
\]

force leaf zeros \(20,11,10,02,01\). The third and fifth triples have three columns. Each other triple has a blue highest repeated-column vertex and its permitted successor singleton. In the second triple, the potentially exceptional occupied-column colors are blue-left/red-right, but the lowest two columns differ; in the other two repeated-column triples, both occupied-column highest vertices are blue. All five triples therefore survive the final deletion rule.

### Blue first below E

For \(E_R,A_B,B_R\) or \(E_R,A_B,B_B\), both leaf phases are N. Besides the all-column zeros \(12,21\), the old triples

\[
E_0A_0B_0,\qquad E_2A_2B_2
\]

force \(00,22\). Both are same-column triples with differently colored highest two rows, and the incident E pairs are selected.

### Red then blue below E

For \(E_R,A_R,B_B\), both leaf phases are N. Besides \(12,21\), use

\[
E_0A_0B_2,\qquad E_0A_2B_0
\]

to force \(02,20\). Both have a red highest repeated-column vertex and its predecessor singleton. In the first triple the final exceptional color orientation is present, but the lowest two columns differ; in the second, both occupied-column highest vertices are red. Thus neither is deleted.

### Red upper leaf and blue lower leaf

For \(A_R,E_R,B_B\), both leaf phases are again N. The triples

\[
A_0E_0B_2,\qquad A_2E_0B_0
\]

force \(02,20\), in addition to \(12,21\). The same red repeated-column rule applies. The possible exception in the first triple fails because the lowest two columns differ; in the second, the two highest occupied-column colors are red.

### Blue leaves on opposite sides

For \(A_B,E_R,B_B\), A has phase H and B has phase N. Reversing the N-to-H orientation, the all-column argument gives AB zeros \(20,01,12\). The lower blue leaf is the inverse-color Q phase and has loop \(1\). The old repeated-label triple \(A_2B_1B_1\) forces one more AB zero \(21\): the repeated-column highest vertex is blue, its singleton is the permitted successor, and both occupied-column highest colors are blue. It is distinct from the three all-column zeros.

Every one of the nine ordered cases therefore has at least four low-low zeros. This proves (1) for E as well.

## Consequence and remaining question

The L reduction and the P/E arguments exclude the sole negative aggregate profile (6). Equations (3) and (4) therefore prove copositivity for every actual legal \((3,3,4)\) support. In particular its uniform score is at most \(10+2\cdot17=44\), because the cross counts are at most six and cannot all attain six.

The note neither produces an actual strict improvement nor closes every three-row or four-row profile. The earlier \((3,4,4)\) exclusion and the present \((3,3,4)\) exclusion concern different exact strata; smaller diagonal counts change the internal phases and may remove a loop used above. The four-row pattern \((3,4,4,4)\) also remains outside this argument. No new global encoded cutoff follows here, and the ordinary counterexample objective above \(5/9\) remains open.

