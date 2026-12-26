# 超越二进制：面向阿尔伯塔省的三进制计算

[English](README.md)

> 本中文版由 Claude（Anthropic）翻译。如与英文原文有出入，以英文版为准。

这是提交给阿尔伯塔省 [2027 年预算咨询](https://www.alberta.ca/budget-2027-consultation)
的一份简报，探讨平衡三进制计算（-1、0、+1）在数据中心能耗方面是否值得与二进制进行对比测试。
这里没有任何实物搭建或实测。

**[阅读简报中文版](briefing.zh-CN.md)**

**[阅读简报（PDF，英文，共 3 页）](beyond-binary-ternary-compute-for-alberta.pdf)**

DOI：[10.5281/zenodo.25666486](https://doi.org/10.5281/zenodo.25666486)

## 简要结论

| 问题 | 回答 |
|---|---|
| 三进制能计算二进制算不了的东西吗？ | 不能。区别在于成本。 |
| 它有什么优势？ | 每位 1.585 比特；21 个三进制位即可覆盖 32 位范围；交换 + 和 - 即可取负；截断即就近舍入 |
| 代价是什么？ | 相同电压下噪声容限减半；现有工厂和软件都是为二进制打造的 |
| 它节能吗？ | 尚无实测证明。在理想化导线模型中：相同电压下为二进制的 0.42 倍，相同噪声容限下为 1.68 倍 |

## 数据

`compare.py`（Python 3，仅用标准库）计算这些数值；`results.txt` 是其输出。

```
python compare.py
```

其最后一节核对了一项华为专利申请中近似乘法器的算例。

## 资料来源

- N. P. 布鲁先佐夫，[用电磁方法实现三值逻辑的阈值方法](https://www.computer-museum.ru/books/setun/brusencov_04.pdf)（俄文）
- [The Era of 1-bit LLMs: All Large Language Models are in 1.58 Bits](https://arxiv.org/abs/2402.17764)（BitNet b1.58）
- 华为，[CN119652311A](https://patents.google.com/patent/CN119652311A/en)，专利申请
- [基于碳纳米管源栅晶体管的三值逻辑](https://doi.org/10.1126/sciadv.adt1909)，《Science Advances》，2025 年

## 作者说明

代码和文字由 Claude（Anthropic）在作者指导下编写。

## 许可证

MIT，见 `LICENSE`。
