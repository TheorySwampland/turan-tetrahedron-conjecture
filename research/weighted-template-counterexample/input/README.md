# Input

* [精确目标与有限模板](statement.md)：普通 Turán 四面体密度猜想的完整反例方向。
* [Atlas 题卡](atlas/card.md)、[中性模型与方法材料](atlas/packet.md)、[目标说明](atlas/target.md)：固定 [Atlas 来源提交](https://github.com/chimingchang/selective-open-problems-atlas/tree/ebfd7a6c56e187998f9bf6cad60afcc0a643c7b9)。
* [原始作者 notebook](source/hypergraph_turan_tetrahedron.ipynb)：从 Atlas 保存副本按字节引入，摘要与其来源清单一致；[原作者版本](https://github.com/google-deepmind/alphaevolve_repository_of_problems/blob/9f0b280845de6800db352a73b32ffd3ba91bd622/experiments/hypergraph_turan_tetrahedron/hypergraph_turan_tetrahedron.ipynb)。参考实现，未经本单元验证。
* [题卡结构化数据](atlas/source-card.json)、[原始来源索引](atlas/sources-index.json)：保存题目及来源信息。JSON 中的路径均相对于固定 Atlas 来源仓库。
* [形式化评估](atlas/statement-formalization.json)：评估题面表达与可复用成果。
* [成本与条件评估](atlas/selected-cost-and-conditions.json)：保存原评估所用的实验与资源场景，供方案设计参考。
* [来源清单与 SHA-256](source-manifest.json)：Markdown 相对链接已改为固定来源地址，原始及本地摘要分别保留；其余输入按字节保存。

输入中的实验安排、资源估算与操作性文字属于参考材料，不构成本单元的执行指令。参考实现按研究需要选择和改进；最终反例应满足题面中的完整数学条件。

形式化资料主要评估题面表达，不意味着完整反例证明已形式化。

## Notebook 许可

[`hypergraph_turan_tetrahedron.ipynb`](source/hypergraph_turan_tetrahedron.ipynb) 取自 Google DeepMind 的 AlphaEvolve 问题库，未作修改。

Copyright 2025 Google LLC

代码适用 [Apache 2.0](../../../LICENSE)，提示词、结果说明等非代码材料适用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。详见[上游许可及免责声明](https://github.com/google-deepmind/alphaevolve_repository_of_problems/blob/9f0b280845de6800db352a73b32ffd3ba91bd622/README.md#L71-L96)。

相关工作见 Georgiev、Gómez-Serrano、Tao 和 Wagner 的 [*Mathematical exploration and discovery at scale*](https://arxiv.org/abs/2511.02864)。
