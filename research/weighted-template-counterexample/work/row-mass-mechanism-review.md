# Row mass mechanism review

## Verdict and scope

**PASS.** Lacia independently read the full [mechanism note](row-mass-mechanism.md), the literal colored-row predicate, and the [gradient preflight](row-mass-preflight.md). This review checks the row-pair lemma, balanced-gradient closure, five-support criterion, integer witness conversion, and three-row covering cut. It involved no mathematical program, model import, enumeration, native solver, or proof replay.

The mechanism note's initial statement that its later deductions require the lead's review records its submission status. This separate review supplies that check. No claim that a legal improving link has been constructed follows from the finite representation. The gradient target and the lower-unit-score cofactor target remain distinct feasibility questions at this review stage.

## Literal row-pair check

For an upper red row, a pair in columns \(i,i+1\), together with a vertex in the other row, is an old edge when that third column is \(i+1\) or \(i-1\). This holds whether the pair lies in the upper or lower row. The all-column case is immediate; in the repeated-column case the upper red vertex controls the permitted direction, and the remaining excluded ordering pattern does not occur. Thus the two zero conditions in the primary note follow directly from `present()`.

An upper loop in column \(i\) forces the lower cross pair in column \(i-1\) absent. A lower red loop in column \(j\) forces \(M_{j-1,j}=0\). For a lower blue loop the neighboring-column candidate is removed by the ordering exclusion, while the same-column triple has different top colors; its forced zero is \(M_{j,j}\). Reflecting columns and swapping colors covers an upper blue row.

The row-internal cycle forbids all three ordinary link pairs and makes every selected pair forbid a different loop. With one selected pair, its two cross constraints occupy different rows or columns. When both allowed loops are present, one forced zero lies outside those supports. With two pairs, rotate them to \(01,12\): the cross constraints occupy three rows or columns. The only possible remaining loop forces a zero in the shared row or column that belongs to just one of its two constraint supports. The forced positions are respectively \(M_{0,2}\), \(M_{2,0}\), and \(M_{2,2}\) in the upper, lower-red, and lower-blue cases. A fourth zero is required.

These checks prove the full table in the primary note and hence

\[
a_r\le5,\qquad a_r+b_{rs}\le10
\]

for every ordered pair of rows. In particular, the two-row quadratic is dominated by \(5(z_r+z_s)^2\): when \(b_{rs}=5+d>5\), both diagonal deficits are at least \(d\), leaving at least \(d(z_r-z_s)^2\). This excludes supports of one and two rows independently of the finite ordinary bounds.

## Matrix closure

If \(A\mathbf1=20\mathbf1\), then \(C=5J-A\) has zero row sums. Its Laplacian weights are \(w_{rs}=b_{rs}-5\), with diagonal \(d_r=5-a_r=\sum_{s\ne r}w_{rs}\). The row-pair lemma gives \(w_{rs}\le d_r\), so every sum of two incident edge weights is nonnegative.

Consequently negative edges form a matching. A negative edge of magnitude \(u\) forces every edge from its endpoints to either remaining vertex to have weight at least \(u\). If a second negative edge has magnitude \(v\), all four cross edges have weight at least \(\max(u,v)\). The primary note's displayed decomposition into three squares is algebraically exact. It covers one negative edge by taking \(v=0\), with any nonnegative remaining edge included as a surplus. Thus \(C\) is positive semidefinite.

The conclusion is global in row masses: every legal link with row sums all twenty satisfies \(W(z)\le5(\sum z_r)^2\) for all real \(z\). An exclusion of nonconstant gradients at unit score 80 would therefore close all score-80 links for every positive row-mass vector. It would not close links with smaller unit score.

## Cofactor criterion and witness

The five-support criterion is necessary and sufficient for a strict negative value of \(z^TCz\) on the nonnegative orthant. For necessity, choose a negative simplex minimizer with smallest support. The row-pair lemma forces that support to have size three or four. Stationarity gives \(C_Iz=\lambda\mathbf1\), with \(\lambda<0\). A tangent null direction would preserve the value all the way to a smaller face, contradicting the support choice. Hence the tangent quadratic is positive definite. A kernel vector of \(C_I\) would be tangent, since \(\lambda\mathbf1^Ty=z^TC_Iy=0\); it is therefore impossible. This proves the asserted invertibility and negative inverse row-sum vector.

Conversely, \(C_I^{-1}\mathbf1<0\) supplies a positive vector \(z=-C_I^{-1}\mathbf1\) with \(z^TC_Iz=-\sum z_i<0\). No assertion about an eigenvector's signs is needed. The exact integer witness

\[
v=-\operatorname{sgn}(\det C_I)\operatorname{adj}(C_I)\mathbf1
\]

is positive componentwise precisely in the stated case and satisfies \(C_Iv=-|\det C_I|\mathbf1\). The bounds 150 and 3000 follow from the two-term and six-term determinant expansions, respectively, since every matrix entry has absolute value at most five.

For a three-row witness, adding mass one to the fourth row after multiplying the other masses by \(N=20T+10\), where \(T=\sum v_i\), preserves strict negativity: its quadratic is at most \(-N^2+10NT+5<0\). The largest stated mass bound \(9010\cdot150=1351500\) is correct. After integer row masses are obtained, the excess \(\delta\) is a positive integer. Taking the old-mass multiplier \(M=2S\) gives margin at least \(18S^2-5>0\), as recorded in the primary note. These bounds establish exact finite construction from a satisfying link, not feasibility of that link.

## Three-row cut and rejected profile

Among three rows, the six triples with all columns distinct require six missing cross pairs with different endpoint columns. Each such missing pair hits exactly one of those triples. If the two highest rows have different colors, each of the three same-column triples is also an old edge and requires a same-column missing pair; those requirements are disjoint from the first six. The cross-block sums are therefore at most 21 in general and at most 18 in the latter case. The stronger RBRB cases are exactly \(012,013,123\).

The illustrative diagonal-three profile has uniform score 78 and formal excess ten at masses \((2,2,2,1)\), but its \(012\) cross sum is 21. It violates the stronger cut and cannot be a legal link. The note correctly retains this as an analytically rejected aggregate profile and reports no execution for it.

## Pin

| Source | SHA-256 |
| --- | --- |
| [Mechanism note](row-mass-mechanism.md) | `c986ddf74433d838cd01adde98f73197ab5ab0e48254f085ab535fcd189c1afa` |
| [Gradient preflight](row-mass-preflight.md) | `05a049854d16997aa4c617f323132c936c42d82ea716c07d3690d60c151196e4` |
| [Literal seed model](row-link-model.py) | `2dd57647be2d0d5909e3b57ceb612ecda25eea78606e3fd2042702eef1762a17` |

The row-pair, matrix, and cofactor deductions are self-contained after the retained seed definition and equality identity. The separate preflight's saturated-diagonal refinement additionally uses the accepted ordinary thirteen-vertex bound; that refinement is not required for these deductions or for the unstrengthened gradient CNF.
