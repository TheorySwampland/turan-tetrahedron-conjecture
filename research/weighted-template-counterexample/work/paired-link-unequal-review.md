# Unequal boundary weight review

## Verdict and dependency

**PASS.** Lacia independently read [the unequal-weight argument](paired-link-unequal.md), the paired frontier, single-label counting argument, and the literal seed and paired-legality source. No mathematical module, template enumeration, native solver, or proof checker was executed. This is an analytic review using the retained balanced-boundary result, whose execution evidence has its [separate review](paired-link-execution-review.md).

The conclusion applies to the fixed red/blue/red/blue twelve-label seed with its old edges and unit old weights retained, both old-link scores exactly 80, arbitrary positive weights on the two new labels, and every legal new-only edge allowed. The argument first deletes the new-only edges, proves a nonpositive quadratic, and then bounds the restored cubic contribution. The accepted ordinary finite bounds and the original single-link proof remain dependencies. It does not settle extensions with lower link scores, changed old relative weights or edges, or the ordinary Turán counterexample goal.

## Independent check

With new weights \(a,b\) and new-only edges omitted, the numerator is

\[
K=960+240(a+b)+3D_xa^2+6Eab+3D_yb^2,
\qquad Q=12+a+b.
\]

Expansion gives precisely the primary note's margin. Its quadratic has negative diagonal coefficients because each outgoing degree is at most five. Thus a positive quadratic direction on the positive quadrant requires both \(c=27E-180>0\) and \(c^2>(180-27D_x)(180-27D_y)\). Equality gives a nonpositive quadratic and the strictly negative cubic still prevents equality of densities at positive weights.

The single-link missing-weight bound and parity give loop counts four or six, with outgoing degrees at most five or three respectively. The ordinary fourteen-label restriction gives \(E\le11\). At \(E=11\), both loop counts are six and the ordinary count is 221 independently of the outgoing degrees. Therefore the frontier's old-vertex deficit contradiction applies without assuming \(B\ge27\). This justifies its use for all boundary templates here.

For \(E\le8\), the cross coefficient cannot exceed the geometric mean of the positive diagonal coefficients. For \(E=9\), the checked balanced exclusion gives \(D_x+D_y\le8\); the smallest relevant diagonal product is at least \(45\cdot99=4455>63^2\). For \(E=10\), two six-loop links give a product at least \(99^2>90^2\). With loop counts four and six, the sum of outgoing degrees is at most six. The products from maximal pairs \((4,2)\) and \((3,3)\) exceed \(90^2\), while \((5,0)\) gives equality. Only \((5,1)\) could give a positive quadratic, and substituting \(a=2b\) gives \(27b^2\) for that profile's quadratic. The balanced certificate alone therefore needs the additional legality argument supplied in the note.

The six-old-vertex lemma follows from the actual `present` rule. Three represented columns immediately contain a transversal edge. A column with four labels contains the edge in rows zero, one, and two. Otherwise a potentially independent six-set must occupy two columns with three labels each; the only independent three-row subset within a column is \(\{0,2,3\}\). Taking rows zero and two in the right column and row zero in the left column avoids all three excluded two-column patterns. This checks the lemma directly, without enumerating six-sets.

For the remaining profile, the six unlooped vertices of the six-loop link contain an old distinct edge. Its link clause forces a missing pair \(uv\). Replacing that link's outgoing set by exactly \(\{u,v\}\) is legal: both loops and their mutual link pair are absent. Inspecting the paired model confirms that these are all conditions involving that outgoing set. Every other four-label multiset involving both new labels and an outgoing edge has an absent \(xxy\) or \(xyy\) face. The replacement preserves both link scores, the other outgoing degree, and all cross edges, but gives \((D_x,D_y,E)=(5,2,10)\) and hence \(B=27\), contradicting the balanced-boundary result.

All possible positive quadratic directions in this deleted-edge class are excluded. Its exact margin is consequently at most \(-5(a+b)^3<0\) for all \(a,b>0\).

## New-only edge

The final corollary is valid. Four copies of one label forbid \(xxx\) and \(yyy\), and the multiset \(xxyy\) forbids selecting both \(xxy\) and \(xyy\). Deleting the possible mixed new-only edge preserves legality and every parameter of the quadratic form. Thus the preceding nonpositivity applies before restoration; no outgoing-set augmentation is performed on a template while its mixed new-only edge is present.

Restoring the sole possible edge adds either \(27a^2b\) or \(27ab^2\) to the margin. The identity

\[
4(a+b)^3-27a^2b=(a-2b)^2(4a+b)
\]

and its exchanged version prove that this addition is at most \(4(a+b)^3\). The full margin is therefore at most \(-(a+b)^3<0\), as claimed, for every legal boundary extension. No scoped analytic gap remains.

## Pin

The primary note was frozen after adding the reviewed new-only-edge corollary and its final scope. These SHA-256 pins identify the reviewed statement and the local dependencies inspected for this deduction; the execution review retains the separate computational provenance.

| File | SHA-256 |
| --- | --- |
| [Unequal boundary argument](paired-link-unequal.md) | `24dcc8c6d9f6b1929e7a99be11dfb88e3f7e0f5befc3b56661504b716c3c7680` |
| [Balanced execution review](paired-link-execution-review.md) | `90367ff54d335823a1eb93c8772986cf1ba9f40a88ffb196b6e32854c9d60a2e` |
| [Paired frontier](paired-link-frontier.md) | `48769fb7888128d9f27a5daa0374ed3878881eb1a3a8f6c3a97c7fdfede888a2` |
| [Single-label count](row-outgoing.md) | `c5332d98efd86a46729b505a2be6e878fe400f8c4fba87d9c3d3643ef0b41fcd` |
| [Paired legality source](paired-link-model.py) | `23a196073166656cb9a578af7dafd2a4577b14f50085b0e0f05865d8c90349ad` |
| [Literal colored-row source](row-link-model.py) | `2dd57647be2d0d5909e3b57ceb612ecda25eea78606e3fd2042702eef1762a17` |
