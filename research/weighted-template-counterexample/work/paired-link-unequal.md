# Unequal boundary weights

## Claim and dependency

For the fixed red/blue/red/blue twelve-label seed, retain its old unit weights and old edges and add two labels with link scores \(W_x=W_y=80\). Every legal such extension has density strictly below \(5/9\) at all positive new weights, including unequal weights and every legal new-only edge. The proof first omits \(xxx,xxy,xyy,yyy\), then restores the possible mixed new-only edge in the final step.

This deduction uses the checked balanced-boundary conclusion \(B=D_x+D_y+2E\le26\) in [the paired-link execution](paired-link.md), together with the [single-link count bounds](row-outgoing.md) and [paired frontier](paired-link-frontier.md). Their recorded ordinary finite count premises remain explicit dependencies. No new mathematical program, native solve, or proof replay was invoked. The [independent analytic review](paired-link-unequal-review.md) checks the complete quadratic case split, the six-vertex seed lemma, the legal outgoing-pair augmentation, and the final new-only-edge bound.

## Positive quadratic direction

Let the two new weights be \(a,b>0\), while every old weight is one. Set

\[
A=180-27D_x,\qquad D=180-27D_y,\qquad c=27E-180.
\]

The exact margin is

\[
9K-5Q^3=-Aa^2+2cab-Db^2-5(a+b)^3.
\]

The one-link inequalities give \(\ell_x,\ell_y\in\{4,6\}\), with outgoing degree at most five for loop count four and at most three for loop count six. In particular \(A,D\ge45>0\). A positive quadratic direction on \(a,b>0\) requires \(c>0\) and \(c^2>AD\). Otherwise the quadratic is nonpositive and the cubic is strictly negative.

The ordinary fourteen-label bound gives \(E\le5+(\ell_x+\ell_y)/2\le11\). The case \(E=11\) forces \(\ell_x=\ell_y=6\), hence ordinary edge count 221. The frontier's eleven-cross-edge contradiction therefore applies without assuming \(B\ge27\). Thus \(E\le10\).

* If \(E\le6\), then \(c<0\). If \(E=7\) or 8, then \(0<c\le36<45\le\sqrt{AD}\). None gives a positive quadratic direction.
* If \(E=9\), the checked bound \(B\le26\) gives \(D_x+D_y\le8\), with each outgoing degree at most five. If one degree is five, the other is at most three, giving \(AD\ge45\cdot99=4455\). If both are at most four, then \(AD\ge72^2=5184\). Both exceed \(c^2=63^2=3969\).
* If \(E=10\), at least one loop count is six. If both are six, then \(AD\ge99^2>90^2=c^2\). Otherwise exchange the new labels so that \((\ell_x,\ell_y)=(4,6)\). Here \(D_x\le5,D_y\le3\), and \(D_x+D_y\le6\). For \(D_x\le4\), the maximal degree pairs under these constraints are \((4,2)\) and \((3,3)\), giving products at least \(72\cdot126=9072\) and \(99^2=9801\). For \(D_x=5\), one has \(D_y\le1\). At \(D_y=0\), the product is \(45\cdot180=8100=c^2\).

Consequently a positive quadratic direction could occur only in the aggregate profile

\[
(\ell_x,\ell_y;D_x,D_y;E)=(4,6;5,1;10).
\]

This is a necessary profile, not an actual template. Its quadratic would be positive at \(a=2b\), which explains why the balanced certificate alone does not directly settle unequal weights.

## Six old vertices contain an edge

Every set of six distinct old labels contains an old distinct triple. This follows directly from the fixed seed's [literal colored-row rule](row-link-model.py).

If all three columns are represented, any triple with one label in each column is an edge. Otherwise at most two columns are represented. Four labels in a single column include rows zero, one, and two; their two highest colors are red and blue, so that triple is an edge. An independent six-set would therefore have exactly three labels in each of two columns.

Within one column, the only independent three-row subset of the four red/blue/red/blue rows is \(\{0,2,3\}\). The other subsets \(\{0,1,2\},\{0,1,3\},\{1,2,3\}\) all have different colors at their two highest positions and hence are edges. Thus both columns of the hypothetical independent six-set would contain rows zero, two, and three.

Call the two columns left and right in cyclic order, so that right is one step after left. Take rows zero and two in the right column and row zero in the left column. The highest repeated-column color is red and the singleton lies one step left, so neither of the first two excluded two-column patterns applies. The highest left-column vertex is red, so the remaining blue-left/red-right exclusion does not apply either. This triple is an edge, a contradiction.

## Outgoing-pair augmentation

Suppose the remaining profile were legal. The \(y\)-link has six looped and six unlooped old vertices. The latter six contain an old distinct triple by the preceding lemma. The old-edge link clause for that triple forces at least one of its three pairs, say \(uv\), to be absent from the \(y\)-link.

Replace the outgoing set \(S_y\) by \(\{u,v\}\), leaving every other selected edge unchanged. This is legal: both endpoint loops and their mutual pair are absent from the \(y\)-link, which are exactly the conditions on \(yyu,yyv\). The complete paired model has no other condition involving \(S_y\), since \(xxy\) and \(xyy\) are omitted. In particular the mixed link clauses involving \(C_i\) remain unchanged.

The modified template has the same two link scores, \(D_x=5,D_y=2,E=10\), and therefore \(B=27\). This contradicts the checked balanced-boundary exclusion. The sole possible positive unequal quadratic profile is thus impossible too.

For every legal boundary template with the new-only edges omitted, the quadratic is nonpositive, and the exact margin is at most \(-5(a+b)^3<0\).

## Mixed new-only edge

Now start with any legal extension having the same two boundary link scores and allowing all possible new-only triples. Legality forbids \(xxx\) and \(yyy\), since four distinct copies of one label would form a tetrahedron. It also forbids selecting both \(xxy\) and \(xyy\), by the four-label multiset \(xxyy\).

Delete any selected new-only edge. The resulting template belongs to the proved class above and has the same link scores, outgoing degrees, and mixed old/new edges. Its quadratic form is therefore nonpositive. Restoring \(xxy\), if present, adds \(27a^2b\) to the margin, while restoring \(xyy\) instead adds \(27ab^2\). The exact identity

\[
4(a+b)^3-27a^2b=(a-2b)^2(4a+b)\ge0
\]

and its exchanged form show that either addition is at most \(4(a+b)^3\). Thus even with every legal new-only edge restored,

\[
9K-5Q^3\le-(a+b)^3<0.
\]

This proves the full boundary claim, conditional on the stated dependencies. Cases where either link score is below 80 or where old relative weights or edges change remain outside this result. The boundary condition is essential to this argument; the earlier complete one-label theorem does not by itself settle two-label directions with a negative linear term.
