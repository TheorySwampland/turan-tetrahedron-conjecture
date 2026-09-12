# Four-row second-loss review

## Verdict

**PASS** for the corrected [four-row second-loss proof](row-second-loss-four.md), SHA-256 `3b620469d8045567f389d2a1e4e1df5430a668627b1f4961bc78b799609709c6`. Lacia read the complete note, the full [entry](../ENTRY.md), and the final `(2,4,4)` and `(3,3,4)` notes and independent reviews. This review checked the graph cases, coefficient implications, square identities, and scope by hand. No mathematical program, model import, enumeration, solver, or proof checker was executed.

The `(2,4,4,4)` conclusion requires no unit-score premise. The direct `(3,3,4,4)` proof assumes `W(1)≤79`; its extension to all actual legal links uses both the retained unit maximum 80 and the separate weighted score-80 closure. This distinction is necessary and is explicit in the final note.

## Premise and graph check

The accepted [two-four-four theorem](row-two-four-four.md) and [review](row-two-four-four-review.md), and [three-three-four theorem](row-three-three-four.md) and [review](row-three-three-four-review.md), cover actual legal triples without a unit-score assumption. Together with the earlier `(4,4,4)` and `(3,4,4)` results, they exclude all-six cross profiles in every triple occurring here. The pair bounds give every cross count at most six, including the low-low pair in `(3,3,4,4)`. Thus the negative graph has coefficients exactly minus one and is triangle-free.

Nonnegative coefficients connect distinct components; components of at most three vertices are covered by the retained triple and pair results. The remaining connected graphs are exactly the path, three-leaf star, and four-cycle. The stated low-row positions exhaust these graphs, and renaming equal-type variables does not assume a symmetry of physical seed rows.

The positive leaf-coefficient implication is valid for the specified high-centered wedges. It is not valid merely from copositivity of a count-three-centered `(3,4,4)` wedge. Independent review rejected that preliminary inference: the formal cross profile `(6,6,5)` has the copositive form `(x−y)²+(x−z)²`. The final note preserves this correction.

## Identity and repair check

For `(2,4,4,4)`, the signed-vector lower bound covers the low-endpoint path, high-centered star, and cycle. The internal-low path and low-centered star have exactly the displayed square decompositions. All discarded coefficients are nonnegative; no score bound enters.

For `(3,3,4,4)`, diagonal sum fourteen makes the score even, so the assumed cutoff gives `W(1)≤78` and total cross count at most 32. This supplies the missing information in precisely three cases:

* In a cycle with both low rows in one part, the two nonedge deficits sum to at least two. The alternatives `C_zw≥1` and `C_zw=0, C_xy≥2` justify the respective displayed square forms.
* In a low-centered star, the three leaf cross counts sum to at most fourteen. A positive high-high or mixed leaf deficit gives the corresponding square form after a permitted renaming of the high variables.
* In the alternating path, the three nonedge cross counts likewise sum to at most fourteen. Each of the three possible positive deficits has the stated exact lower form; the additional `zw` term in one form is nonnegative on the required domain.

The mixed-part cycle, high-centered star, and other three path positions use only the justified high-centered wedge coefficients. All displayed identities expand correctly. The formal score-80 star evaluates to minus two at `(2,1,2,2)`, correctly showing why the repaired aggregate argument needs its score premise; realizability is not asserted.

The retained [unit maximum](row-link.md) and [weighted score-80 result](../output/row-mass-report.md) cover the remaining actual links. Continuity extends the latter quadratic inequality from positive to nonnegative row masses. No old computational proof was replayed in this review.

## Consequence and pin

Together with the [first-loss theorem](row-first-loss-four.md), the exclusions give selected diagonal sum at most thirteen for a minimal negative four-row support, and at most nine for a minimal negative triple. A count-five row cannot belong to a minimal negative support; an omitted row contributes at most five. Hence the global bound fourteen is a necessary condition for improvement, not a restriction on every legal link or every subset. A global bound thirteen would additionally require the unproved complete three-row exclusion. No clause was encoded, no candidate was obtained, and the ordinary-density counterexample goal remains open.

The final premise files read for this review have the following SHA-256 pins:

| File | SHA-256 |
| --- | --- |
| [Two-four-four proof](row-two-four-four.md) | `cca32a9e894426c95e70448eec8c6def0fc571c981b8c323bddc447c6e734990` |
| [Two-four-four review](row-two-four-four-review.md) | `8d597ff47742b3da3a45f276ce796f59517a64288696d7cbab1c48e95fd7f233` |
| [Three-three-four proof](row-three-three-four.md) | `17b71fe28bd5df3c3e56dd11d4d8fd09ab06cf2d36c7cd72e6a93d69bde5c38a` |
| [Three-three-four review](row-three-three-four-review.md) | `f663a67eb2a34b28b1a9946ee88c194d0fda22640662c9ba8dd289a8aea38321` |
| [First-loss proof](row-first-loss-four.md) | `07877b38c2772e4f29903b47da0691d7a4e458536c7e29265afecc4365316c4b` |
| [First-loss review](row-first-loss-four-review.md) | `d36311801511884ca07a597ad45fa664fd56c8ea27f55726a459b1d1b687d961` |
| [Weighted score-80 report](../output/row-mass-report.md) | `85e5c0245ac665548868f4607729a02af30b538f8944382dba8edf1f1eff89bd` |
