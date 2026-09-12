# Paired extension report review

## Verdict and scope

**PASS.** Lacia read [the complete paired extension report](../output/paired-link-report.md) and the changes to [README.md](../README.md) and [the strategy reassessment](strategy-reassessment.md) against `296da51`. The computational batch is `d12c459`, preceded by analytic frontier commit `d420361`; the full boundary deduction and its independent review are in `296da51`. This assembly review does not reassess unchanged historical documentation or alter the frozen execution and analytic reviews. No mathematical program, model import, enumeration, native solver, or proof replay was invoked.

The final theorem matches the [frozen analytic review](paired-link-unequal-review.md): retain all old edges and equal old weights of the fixed twelve-label red/blue/red/blue seed, require both old-pair link scores to be 80, and allow arbitrary positive new weights and every legal new-only edge. Density is strictly below \(5/9\) throughout that boundary class. Lower link scores, changed old data, and larger joint insertions remain outside its scope. The report correctly distinguishes the balanced, omitted-new-only-edge scope of the native instance from the subsequent analytic extension.

The report explicitly retains the ordinary finite premises \(b_{11}\le102\) and \(b_{13}\le174\), the previously checked single-link maximum, and the role of the analytic cuts in transferring the Boolean certificate. It does not claim a local re-verification of those external finite computations. The conditional rational conversion values are identified as unrealized targets. The counterexample objective remains unresolved and the best actual verified limiting density remains \(5/9\).

## Record consistency

The numerical and status claims agree with the [frozen execution review](paired-link-execution-review.md) and retained records:

* The original pilot remains UNKNOWN after reaching its 20,000,000-byte trace cap. Its incomplete trace is retained; the strengthened proof does not change that historical outcome.
* The complete strengthened instance has 3,918 variables and 23,135 clauses, with a verified 7,582,445-byte proof. The original 2,056-variable, 17,558-clause formula's clauses remain the strengthened clause prefix. The strengthened transfer remains dependent on the reviewed necessary cuts.
* The original preflight counts 2,380 symbolic four-label multisets and three literal receiver fixtures totaling 7,140 multiset checks. The strengthened preflight records 96 guarded-cardinality controls.
* Four complete commands use 0.15, 6.16, 0.11, and 7.26 CPU seconds, totaling 13.68 at the displayed precision, within the twenty-second allowance. They include two solver calls and one proof-checker call. No overlapping internal interval is added again.
* The largest combined producer/child RSS upper bound is 110,051,328 bytes, below the 200,000,000-byte allowance. Both solver logs display effective seed 2000000000 despite the different requested values.

The service-limit account is attributed to the research lead's retained handoff. It does not substitute a missing reviewer response for a completed one or imply another mathematical execution. The proposed change of old row masses is presented as an untested direction requiring new legality and margin analysis, not an improving construction.

No scoped assembly issue remains.

## Approved pin

The lead froze the three assembly files after adding the analytic commit and this review link to the report. Their independently checked SHA-256 values are below, together with the unchanged evidence reviews.

| File | SHA-256 |
| --- | --- |
| [Paired extension report](../output/paired-link-report.md) | `106fd8352e379cc64aca50a2ae6154d43be671b739fe0fb47aa4782796dabc87` |
| [README.md](../README.md) | `22882d5a8b669ef5c5c4d92f7f9773ab6b20c8fad37dfaa82009e9faf1574d7b` |
| [Strategy reassessment](strategy-reassessment.md) | `63a000ca15d7eddeb10992bd3c57f4fba68a5b126de3d4cfe2509c260bb515f7` |
| [Execution review](paired-link-execution-review.md) | `90367ff54d335823a1eb93c8772986cf1ba9f40a88ffb196b6e32854c9d60a2e` |
| [Full boundary analytic review](paired-link-unequal-review.md) | `017ec8984b563522605b93e5efa766d059de646e2272c10446e9ce13e0aa360d` |
