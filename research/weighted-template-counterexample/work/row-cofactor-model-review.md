# Row cofactor model review

## Analytic requirement

**The complete target and the proposed negative-dummy embedding are mathematically sound. Actual implementation review is pending.** Lacia read [ENTRY.md](../ENTRY.md) in full and used the retained [mechanism theorem](row-mass-mechanism.md), its [independent review](row-mass-mechanism-review.md), and the [checked weighted boundary result](row-mass-execution-review.md). No mathematical program, model import, enumeration, native solver, or proof checker was run for this analysis. This initial section specifies what the forthcoming source must implement; it does not report a source or execution PASS.

The target retains all 78 old-pair variables and all 184 old-edge legality clauses for the fixed four-row red/blue/red/blue seed. Its row matrix is the actual full \(A\), with old-label loops counted once, within-row nonloop pairs twice, and cross-row pairs once in each symmetric block. Put \(C=5J-A\).

The complete remaining target is

\[
W(\mathbf1)=\sum_rA_{rr}+2\sum_{r<s}A_{rs}\le79,
\]

together with at least one of the four three-row supports or the full four-row support satisfying

\[
D=\det C_I\ne0,
\qquad q_i=\bigl(\operatorname{adj}(C_I)\mathbf1\bigr)_i\ne0,
\qquad \operatorname{sgn}(q_i)=-\operatorname{sgn}(D)
\quad(i\in I).
\]

The upper score bound uses the full unit link, including pairs involving a row omitted from the selected principal support. It is justified by the retained unit maximum and the completed score-80 weighted closure. There is no justification for replacing it by score exactly 79, imposing a lower score bound, or reusing the old score-80 loop or gradient restrictions. Supports of one and two rows are excluded by the proved row-pair theorem, not by a search assumption.

If the old totalizer helper is reused, its convention requires care: it bounds missing weight. Here selected weight at most 79 is equivalent to missing weight at least 65, whereas the earlier selected lower bound 80 was missing weight at most 64. A selected upper-bound adapter must use the appropriate complemented literals or a separately correct unsigned comparison.

## Selected matrix

For a selected triple in a fixed recorded order, write \(B=C_I\) and use

\[
P=\begin{pmatrix}B&0\\0&-1\end{pmatrix}.
\]

Then

\[
\det P=-\det B,
\qquad P^{-1}\mathbf1=(B^{-1}\mathbf1,-1),
\]

\[
\operatorname{adj}(P)\mathbf1
=\bigl(-\operatorname{adj}(B)\mathbf1,\det B\bigr).
\]

Thus the four strict opposite-sign conditions for \(P\) are equivalent to the original three conditions for \(B\); the dummy coordinate automatically passes whenever \(B\) is nonsingular. A dummy diagonal of positive one or zero would not have this property. Both determinant signs must be accepted: this padding reverses the triple determinant's sign.

The full-support branch uses the actual full \(C\), with no dummy replacement. Triple branches may instead leave the dummy in the omitted row's original position, provided they apply the same row/column permutation and the decoder uses that mapping. Every dummy cross entry must be the constant zero, and the dummy diagonal must be the signed constant negative one. The full primary link remains intact in every branch.

An OR-of-selected-bit matrix multiplexer requires exactly one active branch. A binary selector must reject its unused branch codes. Guarded equalities can permit more than one active branch only if they force the selected matrix to equal every active branch and the decoder chooses a genuinely active branch. Exactly one of the five branches is the simplest unambiguous contract; no row-permutation symmetry reduction is assumed.

## Linear necessary cut

The following already proved bounds can be imposed on the original link variables in every branch, without an external ordinary finite-count premise:

* Four diagonal bounds \(a_r=A_{rr}\le5\).
* Twelve ordered pair bounds \(a_r+b_{rs}\le10\), where \(b_{rs}=A_{rs}\).
* Three-row cross sums at most 18 on \(012,013,123\), and at most 21 on \(023\).

These are small positive-coefficient upper bounds: a diagonal uses its three loop and three within-row pair variables; an ordered pair bound adds one nine-pair cross block; a three-row sum uses 27 distinct cross-pair variables. Their exact bounds must retain the exceptional row triple \(023\).

There are also safe support-dependent cuts. A valid cofactor witness gives \(C_Iv=-|D|\mathbf1<0\) with \(v>0\). Since each actual diagonal \(C_{rr}\ge0\), every selected row must have some negative off-diagonal \(C_{rs}\), hence \(b_{rs}\ge6\). The row-pair bound then gives \(a_r\le4\) for every selected row. Triple branches may therefore guard their three diagonal bounds at four, and the full branch may require all four. In particular,

\[
\sum_ra_r\le17
\]

is a valid unguarded necessary bound, strengthened to 16 in the full branch. These bounds apply to the actual selected rows; they must not be applied to the artificial negative dummy diagonal.

The negative-off-diagonal graph on the selected support is necessarily connected. Between its distinct components every entry of \(C\) is nonnegative. Multiplying \(C_Iv=-|D|\mathbf1\) by the positive coordinates on one component shows that the quadratic on that component is strictly negative. The row-pair theorem forbids components of size one or two, while a support of size three or four cannot contain two larger components. This proves connectedness. If threshold bits for \(b_{rs}\ge6\) are already available, branch-guarded connectivity clauses are optional further necessary cuts. These analytic cuts narrow a complete target; they are not feasibility evidence. A separate analytic reviewer independently checked the selected-diagonal and connectivity deductions, including exclusion of the artificial dummy, without execution.

## Arithmetic and strictness

Every actual or padded entry has absolute value at most five. A direct four-by-four determinant has absolute value at most \(24\cdot5^4=15000\), and each adjugate row sum at most \(4\cdot6\cdot5^3=3000\). The corresponding triple bounds are 750 and 150. These fit signed sixteen-bit arithmetic, including direct permutation or Laplace partial sums with their natural term bounds. An implementation using another determinant algorithm must also bound its intermediate expressions; final-value bounds alone do not establish that arbitrary intermediate arithmetic is safe.

Strict negativity needs an explicit nonzero test for the determinant and for every adjugate row sum, as well as opposite signs. A zero row sum has a nonnegative sign bit and would otherwise pass against a negative determinant. Multiplying determinant and row sum to check their product's sign is unsafe in sixteen bits: their product need not fit even though both operands do. The criterion should compare signs and nonzeroness directly.

The adjugate uses transposed cofactors. Its row sum is \(\sum_j(-1)^{i+j}\det(M\text{ with row }j\text{ and column }i\text{ removed})\). Symmetry makes the transpose immaterial on a correctly selected symmetric matrix, but that symmetry and the row mapping must be guaranteed by the source.

## Literal witness

After validating a complete SAT assignment against every CNF clause, the decoder must reconstruct \(A,C\), the selected support, determinant, and adjugate row sums directly from the 78 primary values using unbounded exact integers. It must recheck the strict sign conditions and form

\[
v=-\operatorname{sgn}(D)\operatorname{adj}(C_I)\mathbf1>0.
\]

For a padded triple, the first three coordinates of the padded witness are exactly this \(v\), and its dummy coordinate is \(|\det C_I|\). The dummy is discarded. It is not the omitted old row's physical mass: the actual full matrix has its original cross entries and diagonal there.

For a triple support, put \(T=\sum_iv_i\), take \(N=20T+10\), set the selected old row masses to \(Nv_i\), and the omitted row mass to one. The retained proof gives a strict negative full quadratic. For full support, use \(v\) directly. The decoder should verify the resulting full \(z^TCz<0\) exactly in either case. With \(S=\sum_rz_r\) and integer \(\delta=-z^TCz\ge1\), multiplying old weights by \(M=2S\) and adding a weight-one label gives

\[
9K'-5(Q')^3=27\delta M^2-45SM-5\ge18S^2-5>0.
\]

All twelve old labels and the new label have positive integer weights. Every \(xxi\) edge is omitted. The final full template requires the independent literal receiver's legality, exact numerator, mass, and strict-margin checks. Fixed-width circuit arithmetic must not be reused for these potentially large witness weights or margins.

## Prescribed control

A small deterministic control set can exercise the main failure modes without a native call or search. These are requirements for a future preflight, not executions reported here.

| Synthetic symmetric matrix | Exact result | Required criterion outcome |
| --- | --- | --- |
| \(I_4-J_4\) | \(D=-3\), adjugate row sums \((1,1,1,1)\) | Accept |
| \(\operatorname{diag}(I_3-J_3,-1)\) | \(D=2\), row sums \((-1,-1,-1,-2)\) | Accept |
| \(I_4\) | \(D=1\), row sums \((1,1,1,1)\) | Reject |
| \(\operatorname{diag}(0,1,1,1)\) | \(D=0\) | Reject |
| \(\begin{pmatrix}0&-1\\-1&0\end{pmatrix}\oplus I_2\) | \(D=-1\), row sums \((1,1,-1,-1)\) | Reject |

An explicit strict-zero control is

\[
M=\begin{pmatrix}
1&-1&-1&-1\\
-1&1&-1&0\\
-1&-1&1&0\\
-1&0&0&1
\end{pmatrix},
\qquad D=-4,
\qquad\operatorname{adj}(M)\mathbf1=(4,4,4,0).
\]

It must reject. These synthetic matrices test arithmetic and branch semantics; they are not asserted to arise from a legal link satisfying the unit-score cutoff.

Branch mapping should be checked for all five choices using a matrix whose entries distinguish the original row positions. A legal nonconstant-matrix fixture is the triangle-free link selecting exactly the nine pairs between old rows zero and two. Its only nonzero matrix entries are \(A_{02}=A_{20}=9\); its unit score is 18. With all thirteen label weights one, it has \(Q=13,K=1014\), and margin \(-1859\). It is a valid non-improving fixture, not a candidate, and is useful alongside flat clone controls to expose row-mapping errors.

No source or execution conclusion is asserted until the actual implementation and its prescribed controls are reviewed. The complete ordinary counterexample goal remains open.

## Static implementation review

**PASS for the source pinned below.** The preceding preparatory review remains a historical statement of requirements. Lacia has now read the complete model and circuit source and checked the final score-cut helper and ninth matrix control. This is a static source review: no model was imported, no preflight was executed, and no native solver, proof checker, enumeration, or candidate search was run.

The original 78 pair variables and 184 legality clauses are retained. The row counts include each loop once, each within-row nonloop twice, and each crossing pair once in each symmetric matrix position. The eight-bit unit score includes both crossing positions. The three clauses produced by `score_upper_clauses` permit exactly scores zero through 79; no unjustified lower cutoff or boundary-only restriction is imposed. All five support selectors are exactly one-hot, so the bitwise selector mux selects one actual full matrix or one correctly remapped triple with an artificial diagonal entry minus one and zero cross entries.

The AND and XOR clauses, signed-literal simplifications, little-endian arithmetic, multiplication sign correction, and unsigned constant comparator are sound. The symmetric minor identities and six-term determinant expansion have the required signs. The four cofactor expressions give the adjugate row sums. The acceptance predicate separately requires a nonzero determinant, four nonzero row sums, and opposite signs for each row sum and the determinant; it admits both determinant signs.

The arithmetic width contract is the actual selected domain (C_{rs}\in[-4,5]), including the artificial entry minus one. Seven-bit minors, fourteen-bit products, the fifteen-bit determinant, and thirteen-bit adjugate row sums are sufficient: conservative absolute bounds are 50, 2500, 15000, and 3000 respectively. Signed widening precedes each signed sum. The generic forty-input-bit preflight circuit is evaluated only on the prescribed bounded matrices; this review does not assert that its narrow minor arithmetic is valid on every unrestricted four-bit matrix input.

All added linear cuts are necessary for the actual selected support. The row-pair and three-row bounds apply to the original matrix. The selected-diagonal bound excludes the artificial dummy from its hypotheses. A selected positive vector with (C_Iv<0) forces a negative off-diagonal entry in each selected row, yielding (a_r\le4); the global diagonal sum is therefore at most 17 for a triple and at most 16 for full support. The source uses the valid global upper bound 17 together with the selected-row cuts. The optional connectivity cut described above is not implemented and is not needed for completeness.

The decoder recomputes the actual three- or four-row support using unbounded integer determinants and Cramer numerators. It discards the dummy, uses the proved (20\sum v+10) lift for a triple, verifies the full strict quadratic gap, and applies the exact old-weight multiplier (2\sum z). Original legality and the literal receiver's full legality, numerator, mass, and strict-margin checks precede acceptance. Reading and checking every SAT assignment literal and the final selected branch remains the launcher's separate responsibility; this review does not duplicate the launcher review.

The prescribed preflight now contains 48 primitive gate checks; 256 checks each for multiplication, addition, subtraction, and the score cutoff; 4096 unsigned comparator checks; nine matrix controls; twenty permuted-star selector checks; twenty-five actual or synthetic primary-selector checks; and one literal crossing receiver. The ninth matrix has determinant minus four and adjugate row sums ((4,4,4,0)), so its rejection specifically tests the nonzero cofactor gate. Singular, mixed-sign, both determinant-sign, triple-padding, and full-support rejection cases are also represented. These are reviewed planned controls, not recorded passing executions. The crossing receiver remains a valid non-improving fixture with (Q=13,K=1014) and margin (-1859); the clone is separately checked as the matrix (5J).

| Reviewed source or mathematical premise | SHA-256 |
| --- | --- |
| [Model](row-cofactor-model.py) | `c30bc3327fb9ed40c36bae8c44e0301703415d900e0d3350b7a1e822b5074656` |
| [Circuit](row-cofactor-circuit.py) | `1b10d12a63e9c04e07444a20349887555608d08085f596f0412971512bb7c91a` |
| [Algebraic preflight](row-cofactor-preflight.md) | `abf6f92e8c035e79246fc6db075fbdc9443c0d5f83581da57cc33e62ab579871` |
| [Weighted mechanism](row-mass-mechanism.md) | `c986ddf74433d838cd01adde98f73197ab5ab0e48254f085ab535fcd189c1afa` |
| [Mechanism review](row-mass-mechanism-review.md) | `e4855845ad92210198289427a3d03f4b81136053f61c00fa078fba2c536f8eed` |

No source issue remains in this scope. A successful prescribed preflight and a subsequently checked computational result are still separate evidence requirements. No counterexample or new exclusion is claimed by this source review.
