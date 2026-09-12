# Construction literature continuation review

## Verdict and method

**PASS after the asymptotic-density clarification.** Lacia read the complete [primary note](construction-literature-continuation.md), checked the cited statements against the four linked primary sources, and independently checked the exceptional-seed completion and binary-palette deduction by hand. A separate child reviewed the complete literal-completion argument and both elementary counting deductions without execution and found no issue.

The final reviewed primary SHA-256 is `366ad6769b969b6d67f1cae43082f842d8376322fb3e74cdcd6c2796c709434d`. The last correction explicitly labels Razborov's density bounds as limiting or asymptotic; the earlier citation-location correction identifies the introduction for the triple rule. Neither changes the hand deduction. The final review link and corrected paragraph were inspected before this pin.

This was a bounded source-attribution and hand-proof review on 2026-09-13. The exploration entry was read in full. Browsing was confined to the cited paper versions and their relevant definitions, statements, and proof passages; it was not a new proof audit of all four papers. No mathematical source was imported or executed, and no compilation, AST processing, enumeration, native invocation, receiver, or historical replay occurred. Only this new review file was written, with no commit.

## Primary-source scope

**Recursive mixing.** Definition 1 gives precisely the recursive construction described in the note. The finite minimal-pattern hypotheses, the individual recursive Lagrangians, Theorem 2's separately constructed forbidden family, and Lemma 15's maximum identity agree with the source. Its proof explicitly uses the displayed node inequality. The conclusion applies to mixing within that definition after the individual recursive values have been bounded; a first-level polynomial bound alone is insufficient. Descendant-dependent cross-cell rules and identification of the forbidden family with the tetrahedron are not supplied by this theorem. [Liu–Pikhurko, Definition 1, Theorem 2, Section 3.1 and Lemma 15, v3](https://arxiv.org/html/2212.08636v3).

**Fon-der-Flaass.** The introduction and Fact 2 confirm the isolated-vertex/out-degree-two rule, the induced directed-four-cycle hypothesis, and the covering convention. Theorems 2.2 and 2.3(a) give the stated asymptotic bounds, with the complete-multipartite premise retained for the stronger one. The corresponding complement bound is a limiting statement. Independent twin replacement preserves the complete-multipartite graph and induced-cycle exclusion, so rational reweighting through that representation does not escape the theorem. This inference does not classify every possible representation of an unrelated template. [Razborov, introduction, Fact 2 and Theorems 2.2–2.3, v1](https://arxiv.org/html/1008.4707v1).

**Exceptional seed.** Construction 2.2 and Section 4 specify the all-red six vertices and the additional vertex with exactly the nine cross-row pairs. The source's empty-cluster argument excludes the stated ordered construction family and its induced subcomplexes. It supplies neither a weighted improvement nor nonrepresentation by every Fon-der-Flaass construction. With the cyclic direction chosen as in the note, the six-distinct-label restriction of the new literal template agrees with this source seed. Its repeated-label completion is the present hand construction, not a source-derived assertion. [Frohmader, Constructions 2.1–2.2 and Section 4, v1](https://arxiv.org/html/0806.4208v1).

**Uniform density.** Theorem 1 of the cited September preprint states uniform density one half. The introduction defines the large-subset condition, and Section 2 gives exactly the two-color rule used in the note. This scope differs from ordinary global density. The review confirms this attribution and distinction, without treating the preprint as a solution to the ordinary problem. [Kielak et al., introduction, Theorem 1 and Section 2, v2](https://arxiv.org/html/2609.08336v2).

## Literal completion

The allowed multiset list is complete. For four old labels, the column-occupancy types `4`, `3+1`, `2+2`, and `2+1+1` each contain a missing face: either three labels in a single column or a doubled column paired against its permitted cyclic direction. This argument includes repeated old labels.

If the outgoing set D contains labels from both rows, `xxT_iB_j` has every face present, so legality fails. Conversely, with D contained in one row, two distinct old labels both in D have no bipartite-link edge; an old label outside D loses its `xxa` face, and equal old labels lose `xaa`. With one x, three distinct old labels cannot form a triangle in the bipartite link, while repeated old labels again lose `xaa`. Three or four copies of x lose `xxx`. These cases prove the stated necessary and sufficient condition, including empty D.

The old numerator depends only on the three column masses and is exactly the cyclic polynomial stated in the note. An independent nonnegative identity verifies its upper bound. Rotate a minimum column mass to `a_2=c`, and write `a_0=c+x`, `a_1=c+y`, with `c,x,y≥0`. Then

$$
5N^3-9K_{\rm old}
=18c(x^2-xy+y^2)
+\frac{x(5x-6y)^2}{5}
+\frac{39}{5}xy^2+5y^3\ge0.
$$

The exact one-x contribution is `6sUV`; outgoing support contained in the chosen row contributes at most `3s²U`. These ordered coefficients account for distinct and repeated labels correctly. No equal-mass assumption on the six old labels is needed.

After subtracting the expanded denominator and normalizing by `N³`, the coefficients are exactly `A=54u(1−u)−15` and `B=27u−15`. The bound `A≤−3/2` and the completed-square identity

$$
B^2+20A=-351\left(u-\frac5{13}\right)^2-\frac{300}{13}<0
$$

are correct. The quadratic has negative leading coefficient and negative discriminant, so its value is strictly negative for every real argument, in particular every positive inserted ratio. Multiplication by the positive ratio proves strict loss for every `N>0,s>0`. The conclusion concerns this exact completed template; changing permissions can change the legality constraints and is not covered by this proof.

## Palette deduction and remaining scope

For the specified binary rule, each edge has a unique smallest vertex. It pairs one red and one blue later neighbor of that vertex, giving exactly `e(H)=Σ_i r_i b_i`. The bound `r_i b_i≤⌊(r_i+b_i)²/4⌋` and summation give `n³/12+O(n²)` edges, hence ordinary limiting density at most one half. Independence of the pair colors is unnecessary for this deterministic counting argument. Other edge rules are not excluded.

The final decision separates source-derived representation obstructions from the new hand completion. It does not eliminate arbitrary correlated substitution, different repeated-edge completions, cooperating new labels, or other seeds. No actual improving certificate was produced, and the ordinary strict-density objective above `5/9` remains open.
