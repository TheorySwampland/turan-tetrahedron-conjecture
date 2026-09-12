# Attachment to an all-six row triangle

## Result and scope

Under the retained improving conditions for the fixed one-label RBRB route, suppose the negative-entry graph contains a triangle. All three of its crossings are six. The complete matrix reduction below leaves exactly one formal noncopositive matrix, up to a permutation of its named roles:

\[
C_*=\begin{pmatrix}
1&-1&-1&-1\\
-1&4&-1&1\\
-1&-1&3&0\\
-1&1&0&2
\end{pmatrix}.
\tag{1}
\]

Its role order is `(H,B,O,Q)`, its internal counts are `(4,1,2,3)`, and its crossings are `HB=HO=BO=HQ=6`, `BQ=4`, `OQ=5`. Thus `B=33` and the unit link score is 76. Its proper principal matrices are positive definite, while its full determinant is minus one. It is a valid formal negative target; this note makes no claim that its pair selections coexist legally.

Every triangle graph with two negative attachments to the fourth row is copositive, as is every triangle with a crossing-seven attachment. A single crossing-six attachment can be noncopositive only in (1). This exhausts the triangle-containing branch at the matrix level. A separate literal argument is needed to exclude (1), and no such new argument is assumed here.

The result retains all old edges of the ordered twelve-label RBRB seed, equal cell masses within each old row, one new label, and omission of every `xxi`. It does not concern unequal masses within a row, outgoing repeated-new-label edges, another seed, or a cooperative extension. The ordinary strict-density counterexample objective remains unresolved.

Lacia read the complete [entry](../ENTRY.md), the [current report](../output/row-structural-extension-report.md), and the direct retained face proofs. This note is a hand matrix argument with a separate [full independent review](row-triangle-attachment-review.md). No mathematical execution, source import, compilation, formula generation, solver, proof checker, receiver, or historical replay is used. No older source is modified.

## Retained premise and face minimum

Write `C=5J-A`, with deficits `d_i=5-a_i`. An improving actual link has `d_i` in `{1,2,3,4,5}`, all proper principal matrices positive semidefinite, and strictly positive pair determinants. It has `b_ij≤7`, total crossing sum `B≤33`, and each crossing triangle has sum at most eighteen. A crossing seven has endpoint deficits five and at least three. These are the exact improving restrictions retained in the current report and the [negative-forest proof](row-negative-forest.md); they are not asserted for every legal link without an improvement premise.

The negative graph joins rows with crossing greater than five. A negative triangle must therefore have all crossings six: three crossings at least six already sum to eighteen, and one seven would violate the triangle cover. Its matrix is

\[
R(a,b,c)=\begin{pmatrix}a&-1&-1\\-1&b&-1\\-1&-1&c\end{pmatrix},
\qquad \det R=abc-a-b-c-2.
\tag{2}
\]

The following literal exclusions apply to every physical three-row support:

* The [043 face theorem](row-boundary-face.md) excludes deficit multiset `(1,2,5)` at all three crossings six.
* The [224 face theorem](row-two-two-four-face.md) excludes deficit multiset `(1,3,3)` at all three crossings six.
* The [333 face theorem](row-333-face-extension.md) excludes deficit multiset `(2,2,2)` at all three crossings six.

After sorting its deficits, every actual all-six face therefore dominates one of

\[
(1,3,4),\qquad (2,2,3)
\tag{3}
\]

coordinatewise. Indeed, a smallest deficit one forces the next deficit at least two by pair strictness. If it equals two, (2) and the upper bound five force the third to equal five, the excluded 043 face. If it equals three, the third must be at least three, and equality is the excluded 224 face. Larger second deficits already dominate `(1,3,4)`. With smallest deficit two, only `(2,2,2)` fails to dominate `(2,2,3)`; it is excluded by the 333 theorem. A smallest deficit at least three also dominates `(2,2,3)`.

Both minimum matrices in (3) are positive definite: their determinants are two and three, respectively, and their pair minors are positive. Increasing a diagonal preserves positive definiteness. Consequently every actual all-six face in this route is positive definite. Singular faces have been excluded by their precise literal theorems, rather than silently dropped from the proper-support premise.

Permuting named coordinates for (2)–(3) is only a matrix operation. The cited literal exclusions cover all physical placements independently; no permutation symmetry of the seed is inferred.

## Attachment division

Let the fourth row have deficit d, and write its C-coupling to the all-six face as `(c_1,c_2,c_3)`. Since the face contributes eighteen to B,

\[
c_1+c_2+c_3=33-B\ge0.
\tag{4}
\]

The other three triangle covers give

\[
c_i+c_j\ge-2\qquad(i\ne j).
\tag{5}
\]

All coefficients are integers, with negative values only minus one or minus two. If no coupling is negative, the proper face and fourth diagonal, together with the nonnegative cross terms, prove copositivity. Otherwise (4)–(5) leave precisely these possibilities, after naming the face roles appropriately:

* Two negatives: `(-1,-1,v)` with `v≥2`.
* One negative six: `(-1,u,v)` with `u,v≥0` and `u+v≥1`.
* One negative seven: `(-2,u,v)` with `u,v≥0` and `u+v≥2`.

Two negatives cannot include minus two, because their sum would violate (5). Three negative entries violate (4). We treat these three complete cases below. Lowering positive off-diagonal coefficients provides a comparison only on the nonnegative orthant. A positive semidefinite lower matrix proves copositivity of the actual matrix, not its positive semidefiniteness on all real vectors.

## Two negative attachments

Use face deficits `(a,b,c)` and fourth deficit d, with coupling `(-1,-1,v)`, `v≥2`. Let x,y be the masses at a,b, and z,w those at c,d. The latter two coordinates have identical couplings to x,y. At fixed `t=z+w`, their internal form is

\[
cz^2+2vzw+dw^2.
\tag{6}
\]

If `min(c,d)≤v`, this expression is at least `min(c,d)t²`, attained by putting all t on the smaller-diagonal coordinate. Replacing z,w by that endpoint changes no other term and cannot increase the full form. A negative vector would then give a negative proper-support vector, contrary to the retained premise. Thus this case is copositive.

Otherwise `c,d≥v+1≥3`. Lower v to two for an orthant comparison. If `a,b≥2`, then

\[
cz^2+4zw+dw^2\ge\frac52(z+w)^2,
\tag{7}
\]

because at `c=d=3` the difference is `(z-w)²/2`. The full form dominates the three-coordinate matrix with deficits `(2,2,5/2)` and all off-diagonal coefficients minus one. Its determinant is `3/2`, and all its proper minors are positive, so it is positive definite.

It remains that one of a,b equals one; take a equal to one. The face minima (3), applied to each of the actual all-six triangles `(a,b,c)` and `(a,b,d)`, force `b≥3`. If `b=3`, then `c,d≥4`, and (6) is at least `3t²` after lowering v to two. The remaining form dominates

\[
x^2+3y^2+3t^2-2xy-2xt-2yt
=(x-y-t)^2+2(y-t)^2\ge0.
\tag{8}
\]

If `b≥4`, use `c,d≥3` and (7). The resulting minimum matrix has deficits `(1,4,5/2)` and all off-diagonal coefficients minus one. Its determinant is `1/2`, with positive proper minors, so it is positive definite. This closes every two-negative attachment, retaining the equality case (8) as nonimproving.

## One crossing-six attachment

Now the coupling is `(-1,u,v)` with `u+v≥1`. Interchange the two nonnegative-coupling roles if necessary so `u≥1`, then lower to `(-1,1,0)`. Write `(a,b,c)` for the corresponding face deficits and d for the fourth. Use masses `(x,y,z,t)` in that order.

First suppose `a,b≥2`. Lower d to one. Eliminating the fourth coordinate gives the exact identity

\[
F=(t-x+y)^2+(a-1)x^2+(b-1)y^2+cz^2-2xz-2yz.
\tag{9}
\]

If `c≥2`, the residual star is positive semidefinite because

\[
\frac1{a-1}+\frac1{b-1}\le2\le c.
\tag{10}
\]

If `c=1`, (3) forces `a,b≥3`, with one at least four, so the reciprocal sum is at most `1/2+1/3<1`. This again proves positive semidefiniteness of the lower matrix. Thus all cases with `a,b≥2` are copositive.

If the actual d equals one, strict pair determinants already force `a≥2` from the negative coefficient and `b≥2` from `u≥1`. Hence the preceding case covers every d-one possibility. It remains to take `d≥2` and exactly one of a,b equal to one; both cannot equal one by strictness on the face edge.

Suppose `b=1`, the positively coupled face coordinate. The face minimum gives `a,c≥3`, with one at least four. For the lower coupling `(-1,1,0)`, elimination of y gives

\[
F=(y-x-z+t)^2+(a-1)x^2+(c-1)z^2
+(d-1)t^2-4xz+2zt.
\tag{11}
\]

The x,z block is positive definite because `(a-1)(c-1)≥6>4`; also `d-1≥1` and `2zt≥0` on the orthant. Thus this case is copositive.

Finally suppose `a=1`, the negatively coupled face coordinate. Then `b,c≥3` and one is at least four. Put

\[
P=b-1\ge2,\qquad R=c-1\ge2,\qquad D=d-1\ge1.
\]

For the same lower coupling, complete squares to obtain

\[
\begin{aligned}
F={}&(x-y-z-t)^2
+D\left(t-\frac zD\right)^2
+P\left(y-\frac{2z}P\right)^2\\
&+\left(R-\frac1D-\frac4P\right)z^2.
\end{aligned}
\tag{12}
\]

The last coefficient can be negative only when `R=2`, `D=1`, and `P=3`. Indeed:

* If `R≥3`, it is at least `3-1-2=0`.
* If `R=2`, the face minimum gives `P≥3`. For `D≥2` it is at least `2-1/2-4/3=1/6`.
* For `R=2,D=1`, it equals `1-4/P`, nonnegative for every `P≥4` and negative for `P=3`.

Thus the only possible diagonal tuple is `(a,b,c,d)=(1,4,3,2)`. The actual coupling must still equal `(-1,1,0)`. To see this last assertion, retain the square `(x-y-z-t)²` and consider either smallest additional positive correction. If `u≥2`, lower to `(u,v)=(2,0)`; its residual is

\[
3y^2+2z^2+t^2-4yz+2yt-2zt
=(t+y-z)^2+(y-z)^2+y^2\ge0.
\tag{13}
\]

If `v≥1`, lower to `(u,v)=(1,1)`; its residual is

\[
3y^2+2z^2+t^2-4yz
=3\left(y-\frac{2z}3\right)^2+\frac23z^2+t^2\ge0.
\tag{14}
\]

Any further increase is nonnegative on the orthant. Therefore the sole formal remainder in this case is exactly (1).

## One crossing-seven attachment

Let the coupling be `(-2,u,v)`, `u,v≥0`, `u+v≥2`, with the same role convention. The endpoint restriction gives

\[
(a,d)\ge(3,5)\quad\hbox{or}\quad(a,d)\ge(5,3)
\tag{15}
\]

coordinatewise. If both other face deficits b,c are at least two, lower them to two and lower u,v to zero. Their two-by-two block has diagonal two and off-diagonal minus one. Eliminating it leaves the matrix

\[
\begin{pmatrix}a-2&-2\\-2&d\end{pmatrix}.
\tag{16}
\]

Under (15), its determinant is at least five minus four, and its diagonal is positive. This lower matrix is positive definite, proving copositivity of the actual form.

Otherwise exactly one of b,c equals one, since their negative face edge has a strict pair determinant. Name it b. The actual face minimum and seven endpoints imply that `(a,c,d)` dominates one of

\[
(3,4,5),\qquad(4,3,5),\qquad(5,3,3).
\tag{17}
\]

Strictness on the pair joining deficit-one b to d gives `u²<d≤5`; hence u is zero, one, or two. For each value, lower v to `2-u`. Eliminate the b-coordinate. With masses `(x,z,t)` on a,c,d, the residual matrix is

\[
M=\begin{pmatrix}
a-1&-2&u-2\\
-2&c-1&2\\
u-2&2&d-u^2
\end{pmatrix}.
\tag{18}
\]

The discarded square is `(y-x-z+ut)²`. The positive coefficient two in (18) follows from `v+u=2`, retaining the sign of the eliminated coupling.

For `u=0`, eliminate the first coordinate of M at each minimum in (17). The residual two-by-two matrices are respectively

\[
\begin{pmatrix}1&0\\0&3\end{pmatrix},\qquad
\begin{pmatrix}2/3&2/3\\2/3&11/3\end{pmatrix},\qquad
\begin{pmatrix}1&1\\1&2\end{pmatrix}.
\tag{19}
\]

Their determinants are three, two, and one, and all diagonals are positive. Thus each minimum M is positive definite; diagonal increases preserve that property.

For `u=1`, drop the positive z,t coefficient two in (18) for an orthant lower bound. The remaining star has positive leaf diagonals `c-1,d-1`, edge magnitudes two and one, and hub deficit `a-1`. Its Schur residual is

\[
a-1-\frac4{c-1}-\frac1{d-1}.
\tag{20}
\]

At the three minima (17), this is `5/12`, `3/4`, or `3/2`. Increasing any diagonal only improves the inequality. This proves copositivity.

For `u=2`, pair strictness forces `d=5`. Dropping the positive z,t coefficient in (18) leaves the two-by-two block with diagonal `a-1,c-1` and off-diagonal minus two, together with the positive diagonal `d-4=1`. The actual all-six face with b equal to one gives `(a-1)(c-1)≥6>4`; therefore this lower matrix is positive definite. All three u cases close, so no seven attachment remains.

## Formal remainder and next literal question

The attachment division was complete, and every comparison above preserves a lower bound on the nonnegative orthant. The three actual singular face exclusions were applied only to their exact all-six principal faces. No strictness assumption on other proper triples replaced the original semidefinite premise.

For (1), the triple principal determinants in role order `(HBO,HBQ,HOQ,BOQ)` are

\[
2,\quad3,\quad1,\quad19.
\tag{21}
\]

All pair determinants are positive, the full determinant is minus one, and

\[
C_*\begin{pmatrix}8\\2\\3\\3\end{pmatrix}
=\begin{pmatrix}0\\0\\-1\\0\end{pmatrix},
\qquad
(8,2,3,3)C_*(8,2,3,3)^{\mathsf T}=-3.
\tag{22}
\]

Hence aggregate copositivity cannot remove this target. Its three H-incident crossings are six; the separate retained star theorem only forces some leaf crossing at most four, already met by `BQ=4`. Its actual coexistence therefore needs a stronger literal argument, rather than reuse of that theorem outside its conclusion.

There are four distinct deficits in (1), so its formal matrix has no nontrivial role automorphism and has 24 labeled placements. This count is a hand symmetry observation about the matrix, not an assertion that physical row permutations preserve seed legality. No target union, enumerator, or native attempt is prepared by this note. The full ordinary counterexample objective and all extensions outside the specified route retain their original scope.
