# External review of the common-outgoing closure

## Result

**PASS.** The complete proof in [sink-closure.md](sink-closure.md) excludes every legal adjacent-missing-pair template with positive tail types in \(\{001,111\}\), at arbitrary finite support and arbitrary nonnegative real weights. The comparison at the actual outgoing-group threshold, the constrained atom minimum, and the large-group certificate have no uncovered parameter region or additional cross-orientation hypothesis.

This is an independent assembly review by an analyst separate from the atom-decomposition author. A further analyst independently expanded the atom identity and all 23 coefficients of the large-cone remainder by hand. Neither reviewer executed mathematical code. The review read [ENTRY.md](../ENTRY.md) in full, the complete assembly and all five new sources, their relevant retained results, the shared exact-arithmetic and receiver source, and the proof dependencies used below. Existing independently verified finite and matching certificates are dependencies; they were not rerun or re-enumerated in this review.

The result supplies one further complete two-type exclusion. It supplies no unrestricted template bound or strict counterexample.

## Reduction and coverage

The [inverse split](two-mark-collapse-reduction.md) applies because the two permitted types belong to \(\{000,001,110,111\}\), with no conflicting \(101\) label. Saturating every eligible distinct triple is legal and cannot lower the numerator. With \(s=x+y\), the collapsed incidence is exactly

\[
M\to c,\qquad c\to I\to M,\qquad M,c\to P,
\]

and the original saturated numerator is \(N^3-S+3xz(2p-x)\). Maximizing over \(0\le x\le s\) gives the stated matching endpoint when \(p\ge s\), and \(x=p\) when \(s>p\). Zero core weights reduce to matching, while \(p=0\) or \(z=0\) reduces to the ordinary tournament bound. Thus the remaining target is precisely

\[
H(s)=S-4N^3/9-3zp^2\ge0,
\qquad s>p>0,\quad z>0.
\]

The three incoming-mass ranges are \([0,p/2]\), \([p/2,2s]\), and \([2s,\infty)\). They cover every \(u\ge0\), since \(s>p\). The middle range is further divided at \(u=s\), and the last range at \(z=p\); all equality boundaries are included. The case \(u=0\) is discharged before any denominator \(u\) is used.

## Small incoming group

Fixing the actual weighted tail leaves \(J_I=(u^2-Q_I)/2+A\ge0\) independent of \(s\). The shift from the matching endpoint has the coefficients displayed in the assembly. Differentiating gives

\[
3H'(p+\delta)=c+18J_I+2b\delta+5\delta^2.
\]

The completed expression for \(c\) is strictly positive for \(0\le u\le p/2\). If \(b\ge0\), every term needed for positivity has the correct sign. If \(b<0\), the inequality \(z>(p+5u)/4\) gives \(5c-b^2>0\); completing the \(\delta\)-square then proves positivity for every \(\delta\ge0\). Hence \(H(s)>H(p)\ge0\), without assuming a sign for any individual cross arc.

The optional extension to \(u/p\le(1+\sqrt5)/4\) is also correct. The lower bound \(25p^2+50pu-55u^2\) is concave in \(u\), positive at zero, and at the upper endpoint equals \(45p^2/4+45pu/2>0\). If \(c=0\) at that endpoint, then \(b=9(p+u)/5>0\), so the increment remains strict for \(\delta>0\). This auxiliary endpoint is not needed for coverage.

## Actual outgoing threshold

For a group of mass \(h\), score Jensen uses its actual mean \(b+(h^2-Q)/(2h)\). The displayed moment identity follows by expansion. Its first term is nonnegative because \(h^3-3hQ+2R=6e_3\), and \(0\le h^2-Q\le h^2\). In the case \(b<h/2\), multiplying this upper bound by the negative coefficient \(3(b-h/2)\) yields the lower correction \(3h^2(b-h/2)\), with the claimed inequality direction.

For \(p/2\le u\le2s\), the incoming mean satisfies \(b_I=s+A/u\ge u/2\), so that group's atom comparison always applies. The outgoing threshold is the actual value

\[
A_0=p(u-p/2)\in[0,up].
\]

When \(A>A_0\), the weaker outgoing comparison supplies \(S\ge L(A)\). Direct differentiation gives

\[
L'(A_0)=6s-3p^2/u\ge6(s-p)\ge0,
\qquad L''=6(1/u+1/p)>0.
\]

Therefore \(L(A)\ge L(A_0)=B(A_0)\). Together with \(S\ge B(A)\) when \(A\le A_0\), this covers every actual flow, including failure of the outgoing atom hypothesis. It never replaces arbitrary cross incidence by a physically merged atom.

The square completion for \(B\) gives \(A_*=up(u-s)/(u+p)\). If \(u\le s\), then \(A_*\le0\), and every argument of \(B\) used by the threshold comparison is nonnegative. Its feasible minimum is consequently \(B(0)\), the actual four-label tournament with \(P\to I\). Its legal inverse split has at most five positive labels, so the [five-label theorem](five-label-bound.md) applies. Using the unconstrained negative minimizer here would be invalid; the assembly does not do so.

## Atom identity and large incoming group

For \(u\ge s\ge p\), the parameter substitution \(a=p,b=s-p,c=u-s,d=z\) covers the entire domain. The atom identity was independently verified by collecting the original polynomial \(G\) in powers of \(a\). The constant coefficient is \((b+c)\mathcal P(b,b+c,d)\), the fourth-degree coefficient in \(a\) vanishes, and the cubic coefficient is \(54d\). The remaining coefficients are

\[
[a^2]G=36b^2+36bc+9c^2+(63b+99c)d-18d^2,
\]

\[
[a]G=44b^3+48b^2c+15bc^2+c^3
 +(-24b^2+66bc+66c^2)d-(3b+33c)d^2+10d^3.
\]

Expanding the displayed \(k,Q,C\) gives these same coefficients. The cycle term is an ordinary cyclic three-label tournament gap. All other terms are nonnegative on the stated orthant; positivity of \(Q\) uses its six positive coefficients, not a claim of positive definiteness on unrestricted real inputs. The [certificate source](sink-closure-certificate.py) constructs exactly this identity using rational polynomial arithmetic.

For the large incoming group, expansion of \(d_i=s+e_i+a_i\) and nonnegativity of \(\sum w_ie_ia_i\) give the stated first lower bound. Applying [tournament stability](tournament-moment-frontier.md) and completing its moment square gives exactly the loss \(u(5u-9s)^2/45\). The outgoing group has no outgoing core arc, so ordinary internal energy and Jensen give \(4p^3/9+3(up-A)^2/p\); its loss relative to the atom expression is exactly \(5p^3/9\). These are contributions from disjoint groups. Minimizing the resulting quadratic over all real \(A\) weakens a lower bound validly and gives

\[
H(s)\ge\frac{5G-u(u+p)(5u-9s)^2-25p^3(u+p)}{45(u+p)}.
\]

For \(u\ge2s,z\ge p\), the inverse cone substitution is \(a=p,b=s-p,c=u-2s,d=z-p\ge0\). The further analyst manually expanded the three positive forms and checked every one of the 23 retained remainder coefficients against the original numerator. Nine monomials cancel, ten surviving coefficients change as recorded, and thirteen remain unchanged. Every retained coefficient is positive. The [refinement source](sink-closure-refinement.py) and [result](sink-closure-refinement-result.json) use precisely this numerator and this cone.

For the complementary \(z<p\) branch, \(u\ge2s>2(s-p)\) and \(z<p<s<5s/3\) satisfy the [conditioned-endpoint theorem](pair-conditioned.md). Its coefficient-two hypothesis is an existing independently verified theorem. The missing-pair target equals \(H(s)\), so this branch is strictly positive. No use of the later optimal variance coefficient is needed.

## Source, fixture, and resource audit

The [final checker](sink-closure-check.py) constructs six exact identities corresponding to the proof and optional reversal. Its five fixtures use actual complete tournaments, then duplicate the collapsed endpoint's tail incidence and retain only the core arc \(b\to c\). The shared receiver explicitly constructs repeated and eligible distinct triples, checks every four-label multiset, and recomputes the ordered numerator with multiplicities three and six. The retained totals are three seven-label fixtures with 210 multiset checks each and two eight-label fixtures with 330 each, giving 1,290. The two middle fixtures actually fail the outgoing atom condition, including a mixed-cross instance. These are calibration examples; the continuous proof does not infer coverage from them.

The imported [arithmetic and receiver source](quantitative-pair-check.py) uses exact fractions and sparse coefficient comparison; its earlier main routine is guarded and is not called by any new helper. All five source hashes agree with their corresponding retained results, as does the shared dependency hash. The unsuccessful raw coefficient expansions are retained as diagnostics and are not premises of the full theorem. The optional extended cone has a separate 24-positive-coefficient result and is unnecessary to the three-range division.

The five producer measurements sum to 0.121484 process CPU seconds before export, with peak retained RSS 22,298,624 bytes. The prose correctly states that final serialization and teardown are outside those recorded intervals, and that the individual process guards do not themselves enforce the cumulative limit. This review added no mathematical execution, producer replay, search, solver call, or prior-artifact edit. It used document/source reads, JSON inspection, and file hashes only.

The assembly reviewed has SHA256 `ab12a1891e4f005658b0ec941ffc573f295dc257310720464573f5ea4043e776`. Main proof-artifact hashes are:

| Artifact | SHA256 |
| --- | --- |
| `sink-closure-certificate.py` | `6747fe004d8dffbfa4e9b123cc13f561710a8730fa13935613d413f6c9bee63f` |
| `sink-closure-certificate-result.json` | `85f0140992c5c63fde7197843cd742c5db3247b65af96fee2c212b67d0ba0afc` |
| `sink-closure-refinement.py` | `126a6936bbb01452bb3d73cef6a0fa38b14b08d9323bf0c219b458755be3d2db` |
| `sink-closure-refinement-result.json` | `c013e3caf4ee6b3ad09550acb3f45cee863116d36310827c84595e8c768245e5` |
| `sink-closure-check.py` | `02be5c906987957b5d2da94974109d81f39724cf4e7b687b0b9eb14573d2cad6` |
| `sink-closure-check-result.json` | `d84f37949cecb9b9f422013ce8bae912ac07bd63024ea3516c34d65098428045` |
| `quantitative-pair-check.py` | `19be901e7f383737a1be3559fa05c93d5c1e3e5bbc40a3e6e524f3bad8b5b797` |
