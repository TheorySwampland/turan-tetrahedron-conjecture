# 原题与输入

## 判据

令 $H$ 为有限集合 $V$ 上的简单三均匀超图，$E(H)\subseteq\binom V3$。要求每个 $X\in\binom V4$ 至少有一个三元子集不在 $E(H)$ 中。记 $d(H)=|E(H)|/\binom{|V|}3$。问题是能否有一族 $|V(H_i)|\to\infty$ 且 $\lim_i d(H_i)>5/9$。取子列可等价使用上极限。按随机取定阶诱导子图的期望，极值密度随阶数不增，故该问等价于 $\pi(K_4^{(3)})>5/9$。三等分循环构造已有下界 $5/9$。

也可检验一个有限无四面体简单三图是否有 $54|E(H)|>5|V(H)|^3$。独立集等大替换每个顶点，只保留投影到原边的三元组。新图的四面体必投影到四个互异顶点，故仍无四面体，极限密度为 $6|E(H)|/|V(H)|^3$。反之，严格超界族的大成员满足该判据，因为 $6\binom n3/n^3\to1$。单个有限图满足 $d(H)>5/9$ 不够。

## 依据

* Owner 委派和 [Turan 登记](https://github.com/ACACIA0047/research-task/blob/04c8d54a0360cb69a1a367f75580c1c4d5343076/problem/turan/status.toml) 确定目标。[Math Atlas B010-R1-01](https://github.com/ACACIA0047/mathematics--problem-atlas--chimingchang/blob/ebfd7a6c56e187998f9bf6cad60afcc0a643c7b9/docs/catalogs/target-cards/B010-R1-01-portable-20260908-v1.md) 的有限加权模板为可用构造形式，原题不限标签数和分母。
* [查重登记](https://github.com/ACACIA0047/research-discussion/blob/48635fc7a2c0ff234e3374008383b6339b62786a/zoo/atlas/STATUS.state.md) 与 [离散题筛查](https://github.com/ACACIA0047/research-discussion/blob/48635fc7a2c0ff234e3374008383b6339b62786a/zoo/lean/screen/discrete.md) 在启动时列为可派发。记录有 OpenAI、Anthropic、Google DeepMind、Hexagon 及其他作者的来源版本，所查结果未见覆盖完整原题。查重不保证穷尽。
* 本仓旧单元以 `9deac09d098d5f6f8e3e04cbf735fa018e808876` 为启动快照。[题面](../../weighted-template-counterexample/input/statement.md)、[首报](../../weighted-template-counterexample/output/report.md) 及 [复核](../../weighted-template-counterexample/work/review.md) 说明加权多重标签判据与精确等号证书。最优已存极限密度为 $5/9$。[六标签复核](../../weighted-template-counterexample/work/six-label-complete-review.md) 记录正支撑至多六的排除。[末报](../../weighted-template-counterexample/output/outgoing-and-incoming-extension-report.md) 和 [出边复核](../../weighted-template-counterexample/work/row-outgoing-support-deficit-review.md) 等涉及固定种子的受限扩张。这里引用其报告范围，未重跑旧计算。
* [旧单元总览](../../weighted-template-counterexample/README.md) 区分已复核、依赖有限界的结果和未运行脚本。带权竞赛图需正支撑上每对均有重复标签边，已有 [Razborov 定理 2.3(a)](https://arxiv.org/abs/1008.4707v1) 相关覆盖，见 [对照](https://github.com/ACACIA0047/research-discussion/blob/48635fc7a2c0ff234e3374008383b6339b62786a/zoo/lean/review/partial-discrete.md)。一般三图没有此要求。
