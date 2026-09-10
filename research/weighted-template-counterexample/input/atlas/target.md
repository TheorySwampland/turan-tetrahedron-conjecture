# B010-R1-01 · Turán(3,4)：超過5/9密度的完整加權模板反例

完整30標籤模板及精確權重，透過已知完整重標籤blow-up準則反駁ordinary tetrahedron密度猜想。雙方獨立A1/M4；來源初始化更正與D分歧保留。

Refute the ordinary edge-density conjecture pi(K4^3)=5/9. Representation and complete success predicate: 30 labelled template vertices, allowing zero weights and isolated vertices; an explicit bit for each of 4,930 unordered triples of types abc (three different labels) or aab (a≠b), with aaa prohibited. Integers z₀,…,z₂₉≥0 summing Q=196608=3·2¹⁶ give weights zᵢ/Q. For every multiset of four labels, at least one of its four subtriples is absent from the template (aaa is always absent). This includes aabb, all choices of repeated label in aabc, and abcd. Compute K=6 Σ_{abc∈E} zₐz_bz_c +3 Σ_{aab∈E} zₐ²z_b and require 9K>5Q³, strictly. All input and arithmetic are exact. A score rounded above 0.5555 or unrepaired input is not accepted. Standard bridge: form ordinary simple hypergraphs with part sizes t zᵢ and include exactly those triples of distinct ordinary vertices whose part-label multiset is in E. The full four-label predicate excludes every tetrahedron in every such blow-up. Its normalized edge density tends to K/Q³ as t→∞ by standard weighted blow-up counting. Thus a strictly passing finite pattern refutes π=5/9. This is a fixed general construction/criterion (paper S1 §20), not a new problem-specific proof to be discovered. No expanded blow-up is part of the reception certificate. The bounded 30-label Q-grid route is a sufficient success branch, with no claim every possible counterexample fits it or failure proves the conjecture.

狀態：**conditional**；資格：`formal_target`。尚未啟動研究或跨主機傳送。

兩份原判、分數與成本情境完整保留；不平均分歧、不拼接成本。

- [完整 statement、route、stage 與來源](https://github.com/chimingchang/selective-open-problems-atlas/blob/ebfd7a6c56e187998f9bf6cad60afcc0a643c7b9/research/unsolvedmath-targets/b010-20260908T020826Z/neutral/B010-R1-01/packet-v2.md)
- [整合題卡](https://github.com/chimingchang/selective-open-problems-atlas/blob/ebfd7a6c56e187998f9bf6cad60afcc0a643c7b9/research/unsolvedmath-targets/b010-20260908T020826Z/targets/B010-R1-01/source-card.json)
- [兩通道完整 M/N 與 D](https://github.com/chimingchang/selective-open-problems-atlas/blob/ebfd7a6c56e187998f9bf6cad60afcc0a643c7b9/research/unsolvedmath-targets/b010-20260908T020826Z/targets/B010-R1-01/handoff-assessment.json)
- [選定的一整套成本與具名條件](https://github.com/chimingchang/selective-open-problems-atlas/blob/ebfd7a6c56e187998f9bf6cad60afcc0a643c7b9/research/unsolvedmath-targets/b010-20260908T020826Z/targets/B010-R1-01/selected-cost-and-conditions.json)
- [唯一集中比較](https://github.com/chimingchang/selective-open-problems-atlas/blob/ebfd7a6c56e187998f9bf6cad60afcc0a643c7b9/research/unsolvedmath-targets/b010-20260908T020826Z/comparisons/B010-R1-01/comparison.json)

- [R1 原判](https://github.com/chimingchang/selective-open-problems-atlas/blob/ebfd7a6c56e187998f9bf6cad60afcc0a643c7b9/research/unsolvedmath-targets/b010-20260908T020826Z/scratch/R1/B010-R1-01/assessment.md)
- [V1 原判](https://github.com/chimingchang/selective-open-problems-atlas/blob/ebfd7a6c56e187998f9bf6cad60afcc0a643c7b9/research/unsolvedmath-targets/b010-20260908T020826Z/scratch/V1/B010-R1-01/assessment.md)

接收順序與停止：Receive package andsharedpacketv2/sourceerratum. Inseparatelyauthorized research followV1C1engineering thenC2service/schedule; sixfull5800-slot sweeps, completeindex, exactbridge andallcostrows unchanged. Stopifcompleteworkcannotfit; no search,checker,gain orconditionrun performedhere.

本交付只驗收挑題文件，未執行 solver、數學 checker、witness 搜尋、啟動條件或 gain 實驗。
