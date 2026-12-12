# 文献核对

启动检索日为 2026-12-12 UTC。以[本机查重](https://github.com/ACACIA0047/research-discussion/blob/48635fc7a2c0ff234e3374008383b6339b62786a/zoo/lean/screen/discrete.md)所列机构、版本和定理为基线。下列版本中未定位到精确解决本题的结果，不能由检索推出不存在其他解答。

## 普通密度

* [Jeong、Park、Im、Lee、Yang，arXiv:2609.27495v2](https://arxiv.org/abs/2609.27495v2)，2026-10-02。普通四面体上界 $14993367693127837/26880000000000000<0.557789$，严格大于 $5/9$。核对了 v2 摘要及[对应仓](https://github.com/taeyool/tetrahedron-turan/blob/28b83b6f215cb886d2abdc89b33fdae3f17a7e3f/README.md)的定理声明，未重建 Lean。适用工具包括七点旗代数与极值顶点度驻定性。检索摘要有时仍给出 v1 旧值。
* [Lidický 与 Volec，arXiv:2610.33850v1](https://arxiv.org/html/2610.33850v1)，2026-10-24。表 2 中 $K_4$ 行本次数值结果为 $0.557522$，另一栏 $0.55733$ 追溯至参考文献 [30] 的私人通信。均不作精确证书使用。
* [Google DeepMind 等，AlphaEvolve，arXiv:2511.02864v3 第 20 节](https://arxiv.org/html/2511.02864v3#S20) 报告尝试 10、15、20、25、30 个标签，找到 $5/9$。未给严格改进，也未排除整个规模。[PaperLib](https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/PaperLib/Combinatorics/Hypergraph/CoveringSystemBounds.lean#L899-L943) 有一般下界和补覆盖形式。
* 本机查重所列 OpenAI、Anthropic 的公开项目及启动时按题名和别名检索未显示完整解答。可回查 [OpenAI 目录](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/CONTENTS.md) 和 [Anthropic 项目](https://github.com/anthropics/formal-math/blob/6bb031d7ecd6f25331359cd20e5d4333f389da9b/README.md)。

## 相关定理的边界

* [Razborov，arXiv:1008.4707](https://arxiv.org/abs/1008.4707) 给出 Fon-der-Flaass 构造在附加条件下的估计。[arXiv:1210.4605](https://arxiv.org/abs/1210.4605) 定理 2.1 以补图的诱导禁形为附加条件，证明中通过多部 Ramsey 抽取重复标签。一般无四面体三图不自动满足附加条件。
* [Hexagon 2612.00285v2](https://hexagonmath.org/pdf/2612.00285v2) 和 [2612.01018v1](https://hexagonmath.org/pdf/2612.01018v1) 的 $2/7$ 适用于 $K_4^-$，即四点三边。普通四面体允许这三边共存。后者用到链接图结构，前者有稳定性论证。
* [arXiv:2609.08336](https://arxiv.org/abs/2609.08336) 与 [arXiv:2609.11802v2](https://arxiv.org/html/2609.11802v2) 给出均匀 Turán 密度 $1/2$，涉及所有线性大小子集的边密度下界。可用来排除均匀的极限。后一篇记录了 ChatGPT 6 Pro 对张量投影恒等式的贡献。
* [Balogh、Clemen、Lidický](https://arxiv.org/abs/2108.10408) 的 $\ell_2$ 结果约束归一化共度平方均值，极限上界 $1/3$。仅用 Jensen 将给普通密度上界 $1/\sqrt 3$，仍大于 $5/9$。
