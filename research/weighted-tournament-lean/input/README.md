# 原文与查重

原文固定至本仓库提交 `4779c93004c60bfbced49acf5917e526d3f1f4a6`。以下文件逐字复制自 `research/weighted-template-counterexample/`，保留原相对路径。本项目只以第一份材料和第二份材料中的竞赛图部分为依据。

| 文件 | SHA-256 |
| --- | --- |
| [input/statement.md](input/statement.md) | `c2d59f4d2d32cca435925e6ccfe3e737ed813a3625a881d6905b4ac2faf6a69e` |
| [work/structure.md](work/structure.md) | `b9a28f346cbcc82e2f46470c27b5b8e00031d1df9652b7c0f484229689417a89` |

## 形式化范围

核对了本机 mathlib 和 2026-12-11 检索到的下列公开 Lean 源码。在所查范围内没有找到同时处理重标签、任意实权和等号分类的现成定理。

* mathlib 的 [SimpleGraph.turanDensity](https://github.com/leanprover-community/mathlib4/blob/31ce06eaadf4a200c0e1407c5f10953cf606b8f8/Mathlib/Combinatorics/SimpleGraph/Extremal/TuranDensity.lean) 对应普通图，分母为二项式系数 \(\binom n2\)。本项目复用 mathlib 的实数、有序环、有限和及证明策略。
* OpenAI [TournamentCounts.lean](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/lean/OAI/Combinatorics/Sensitivity/TournamentCounts.lean) 的 `sum_outdegree_eq` 和 `card_le_three_of_outdegree_le_one` 研究有限竞赛图的无权出度。[TournamentCyclic.lean](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/lean/OAI/Combinatorics/Sensitivity/TournamentCyclic.lean) 构造正则循环竞赛图。
* Google DeepMind [Digraph.IsTournament](https://github.com/google-deepmind/formal-conjectures/blob/9c07ad104a66d835e6318480010d5c17f940adec/FormalConjecturesForMathlib/Combinatorics/Digraph/Tournament.lean) 定义整张图的竞赛图条件。[Erdős 500](https://github.com/google-deepmind/formal-conjectures/blob/9c07ad104a66d835e6318480010d5c17f940adec/FormalConjectures/ErdosProblems/500.lean) 给出普通超图极值数及渐近猜想的陈述，并指向已有上下界的形式化工作。本项目只对正权标签之间的重标签边要求完全定向。

后两项用作核对数学对象的参考，没有引入对应项目的代码或未证断言。
