# Three-row deficit review

## Verdict

**PASS.** Lacia independently reviewed the complete frozen [three-row deficit note](row-triple-deficit.md), whose SHA-256 is `d2fc7bd239d260a950377d1d3401f5393d58c2229a25fb71b5268306a9087135`. Its complete aggregate classification, six-permutation equivalence, score threshold, and conditional constructive conclusion are correct under the stated assumptions.

The review was performed by hand. An independent child agent separately checked the large-cross-count subcase with maximum deficit two, the determinant classification and equality boundary, the witness arithmetic, and the final note's count-five and constructive scope. For that final scope check, the child read both the complete frozen main note and the complete retained row-mass mechanism. No mathematical program, model import, formula generation, enumeration program, native solver, proof checker, or old certificate was executed. Source files were read as text; SHA-256 values were obtained with read-only `shasum` calls.

## Frozen source

Lacia read every file in this table completely. The entry was read before the bounded algebra task, and the main note and all six mathematical source files were read completely for this final review.

| File | SHA-256 |
| --- | --- |
| [Main note](row-triple-deficit.md) | `d2fc7bd239d260a950377d1d3401f5393d58c2229a25fb71b5268306a9087135` |
| [Entry](../ENTRY.md) | `12827446f6d9bb6c137a4ce3d6745de11111122b5f2830bd7a99eb9c100aebd1` |
| [Row count geometry](row-count-geometry.md) | `1e89fa32c3a1c9ec2db0c1ff499108f99a3af5e329eb2d74c39dd81e6ee91547` |
| [Star frontier](row-star-frontier.md) | `ebb11ecbe4fa910f973ee1cfe4f44fb1f77e74e7dd988f3dfa7958a5d8e982bb` |
| [First low-diagonal proof](row-low-diagonal.md) | `c631044c62c387be43ee38285ed1248855abaaa0112a9a22d2fbcc633571ef23` |
| [Literal row-link model](row-link-model.py) | `2dd57647be2d0d5909e3b57ceb612ecda25eea78606e3fd2042702eef1762a17` |
| [Exceptional triangle cover](row-triple-cover.md) | `daed7d284cac39e902b0c3da7ef07da61bd64aa62417f6b7a83ec7bad7c743c7` |
| [Row-mass mechanism](row-mass-mechanism.md) | `c986ddf74433d838cd01adde98f73197ab5ab0e48254f085ab535fcd189c1afa` |

The main note was not edited by this reviewer. No later stratum-specific exclusion is needed for, or silently incorporated into, this review.

## Assumption audit

The aggregate theorem has the fixed integer domain \(0\le a_i\le4\), \(0\le b_{ij}\le9\), together with the numbered pair bounds, triangle bound, and implication for \(b_{ij}=7\). Thus \(d_i=5-a_i\) is a positive integer at most five. The pair bound gives

\[
c_{ij}=5-b_{ij}\ge-d_i,
\qquad c_{ij}\ge-d_j.
\]

If \(c_{ij}=-p<0\), then \(d_i,d_j\ge p\), so that principal matrix is positive semidefinite. If its off-diagonal entry is nonnegative, its form is nonnegative on the nonnegative quadrant directly. This verifies every use of the two-row reduction.

The count-five extension is also correct. When \(a_i=5\), the diagonal entry of \(C\) is zero and all incident entries are nonnegative. Deleting that coordinate from a nonnegative vector cannot increase its quadratic value. The remaining principal matrix has at most two rows and is copositive. Consequently no three-row negative direction can involve a count-five row in an essential way.

The final note explicitly identifies numbered conditions (1)–(3) as necessary for every legal restriction and distinguishes them from the nontrivial theorem domain \(a_i\le4\). Together with the separate count-five paragraph, this resolves the scope distinction without claiming that legal count-five rows do not exist.

The source integration is correct. The row-mass mechanism supplies the pair bounds for either endpoint color. The geometry proof supplies the joint implication at cross count seven. Its loop-zero argument uses disjoint cell offsets for the two endpoints, and its ordinary-pair argument with two available zeros precludes ordinary pairs in both endpoints. The six all-column triples and three same-column triples cover the other three RBRB row supports, while the exceptional triangle cover supplies the nine old edges for support 023. Their cross-pair sets partition all 27 cross pairs. These source statements have exactly the support and color scope required by the main note.

## Large cross count

The triangle bound gives \(c_{12}+c_{13}+c_{23}\ge-3\). Since the entries are integers, one entry at most minus two prevents all three from being negative. With two negative entries, relabeling them as \(-p,-q\), where \(p\ge q\ge1\), covers every orientation. The remaining entry \(r\) satisfies \(r\ge p+q-3\).

For \(p\ge3\), the displayed decomposition expands exactly to \(q_C\). Its first part is positive semidefinite because \(pd_3\ge pq\ge q^2\), while its remaining coefficients are nonnegative on nonnegative coordinates because \(r\ge q\) and \(d_1,d_2\ge p\). This argument uses neither joint implication for cross counts eight or nine.

For \(p=2\), the square completion is exact after dropping the nonnegative term containing \(r\). At \(q=1\), the implication for cross count seven gives \(d_1+d_2\ge6\), which ensures \((d_1-1)d_2\ge4\); combining this with \(d_3\ge1\) proves the required reciprocal bound. At \(q=2\), the same implication applies to both negative edges. The stated cases \(d_1=2\), \(d_1=3\), and \(d_1\ge4\) exhaust the integer range and give respective upper bounds \(2,8/3,4\) on \(4/d_2+4/d_3\). Each is at most \(d_1\).

Therefore the entire large-cross-count exclusion follows from the stated assumptions. The stronger retained rules at cross counts eight and nine are unnecessary.

## Remaining sign pattern

Once every cross count is at most six, each negative entry equals minus one. Zero or one negative entry is covered by the pair reduction.

For two negative entries, a leaf coefficient \(t\ge1\) gives entrywise domination of the positive semidefinite outer product in the main note. At \(t=0\), the exact square completion proves noncopositivity precisely when

\[
d<\frac1e+\frac1f.
\]

If \(d\ge2\), the right side is at most two. If \(d=1\) and both leaves are at least two, the right side is at most one. If \(d=1\) and either leaf equals one, it is strictly greater than one. This proves the asserted necessary and sufficient integer classification, including strictness. In row-count language, the common endpoint is a count-four row, one leaf is another count-four row, their edge has count six, and the two counts to the remaining row are six and five. No placement is omitted.

For three negative entries, weighted Cauchy proves positive semidefiniteness when \(R\le1\). The displayed positive rational vector has value \(R-R^2<0\) when \(R>1\), so this condition is also necessary for copositivity. The determinant identity has sign

\[
\det C=(d+1)(e+1)(f+1)(1-R)=def-d-e-f-2.
\]

For sorted diagonals at least two, \(R\le1\), with equality only at \((2,2,2)\). With \(d=1\), the determinant becomes \((e-1)(f-1)-4\). This gives exactly the negative lists in equation (8). The complete equality list is \((1,2,5),(1,3,3),(2,2,2)\). Positive null vectors are respectively \((3,2,1),(2,1,1),(1,1,1)\); each matrix is positive semidefinite, so none is a strict witness.

## Matrix family

The conversion from deficit diagonals to row counts gives precisely equations (9) and (10), up to simultaneous row permutation. Every listed matrix satisfies the ambient integer domain and the pair bounds. Its triangle cross sum is seventeen or eighteen, and the implication for cross count seven is vacuous. Conversely, every sign pattern found above occurs in one of these two families. Repeated diagonal values can cause duplicate descriptions but do not cause a missing case or require a preferred row order.

The cited star frontier excludes equation (9) at \(k=4\) on every support and center. The first low-diagonal proof excludes it at \(k=3\) on every support and low-row position. The resulting six diagonal types and their exact cross patterns are therefore the correct interface before applying later exclusions. In particular, this interface does not assert that these types remain unresolved after separately developed work, or that a formal matrix has a literal realization.

## Six mass test

For the first family, the substitution \((6,5,2)\) gives

\[
36+25+4(5-k)-60-24=-3-4k
\]

when the last cross count is five. Raising that count to six subtracts another \(20\), giving \(-23-4k\). For the second family it gives

\[
36+50+4(5-\ell)-60-24-20=2-4\ell.
\]

Every value is strictly negative in its stated parameter range. In the two-edge pattern with repeated count-four rows, place mass six at the common endpoint of the negative edges. In the second family with two count-three rows, exchanging their assigned masses five and two leaves the value unchanged. Thus all the required choices are among the six permutations even when diagonal values coincide.

Copositivity implies nonnegativity on those six vectors immediately. In the converse direction, the complete classification supplies one negative permutation for every noncopositive aggregate. This proves equation (11) exactly; no assertion about a sampled continuum is used.

The sum of the masses is thirteen, giving equality score \(5\cdot169=845\). The three witness scores are exactly \(848+4k\), \(868+4k\), and \(843+4\ell\). Their minimum is 847, attained by the formal second-family case \(\ell=1\). This is a sharp minimum among the displayed formal witnesses, without claiming that this formal case is legal.

The six linear inequalities have the correct coefficients: diagonal terms \(36,25,4\), and cross terms \(2\cdot6\cdot5=60\), \(2\cdot6\cdot2=24\), and \(2\cdot5\cdot2=20\). The right side 845 and the non-strict comparison are correct. A violation produces a positive integer excess; the classified witnesses guarantee an excess of at least two.

## Constructive scope

The retained four-row homogeneous identity is polynomial in its row masses. Specializing the omitted row mass to zero, or deleting that row, gives \(Q_0=3S\) and \(K_0=15S^3\) for the selected three-row seed. Restriction preserves its legality. Thus the use of \(S=13\) for a legal three-row link is justified even though the cited row-mass mechanism initially states its identity using four positive row masses.

Conditional on an actual legal link, scaling the old masses by an integer \(M\) and giving the new label mass one, with all \(xxi\) edges omitted, gives

\[
9K'-5(Q')^3=27\delta M^2-45SM-5,
\qquad \delta=W-5S^2>0.
\]

The retained choice \(M=2S\) makes this strictly positive for every positive integer excess. In the present six-mass setting one can use \(M=26\). This is a conditional conversion only: neither the main note nor this review supplies the legal link required to apply it.

Every negative three-row principal direction falls under the aggregate theorem and is detected by a six-mass vector on that support. The theorem does not imply that every negative direction on all four rows has a negative three-row restriction. The explicit exclusion of such an inference is necessary and correctly retained.

The complete frozen note therefore passes as an analytic finite reduction and conditional construction interface. It provides no literal counterexample, finite execution result, or exclusion of the remaining four-row direction.
