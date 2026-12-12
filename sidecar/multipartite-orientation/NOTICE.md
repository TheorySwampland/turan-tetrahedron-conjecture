# Review notice · 审阅与许可

The article, significance statement, drawing, proof calculation and example checks are supplied for private review. No public redistribution licence is granted here for the manuscript or its accompanying code. Publication, attribution and any public licence require a separate decision by the rights holder.

正文、重要性说明、图示、证明所用计算程序及算例检查仅供私下审阅。此处不代为授予稿件或配套代码的公开分发许可。公开、署名与对外许可另行决定。

The drawing is constructed in TikZ from the six arcs given in the article. The Python files use the standard library. The review copy contains no downloaded article, challenge packet, third-party notebook, Lean library, compiled proof cache, external illustration, TeX package or standalone font file. Earlier constructions and theorems are attributed in the bibliography and [the comparison](prior.md).

图示按正文所列六条弧直接绘制。程序仅使用 Python 标准库。审阅材料不附外部论文、题卡、第三方实验笔记、Lean 库或缓存、外部图片、排版宏包或独立字库。已有构造与定理的归属见正文引文和[文献对照](prior.md)。

## Typesetting dependency · 排版依赖

The PDFs embed font subsets. The following notices identify the corresponding external distributions. The TeX source uses a standard `amsthm` fallback when the optional theorem package is unavailable.

* [STIX Two](https://ctan.org/pkg/stix2-otf) and [Libertinus](https://ctan.org/pkg/libertinus-fonts) are distributed under the SIL Open Font License. See the [OFL FAQ on document embedding](https://openfontlicense.org/ofl-faq/), items 1.12–1.13.
* [Fandol](https://ctan.org/pkg/fandol) is distributed under GPL version 3 with the font exception.
* [Latin Modern](https://ctan.org/pkg/lm) uses the GUST Font License.

PDF 采用嵌入字体子集。上列链接给出对应字体的发行信息和许可。TeX 软件及宏包使用本地安装的版本，未将其源码或二进制文件并入审阅目录。
