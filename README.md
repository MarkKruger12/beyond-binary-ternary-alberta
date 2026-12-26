# Beyond Binary: Ternary Compute for Alberta

[中文版](README.zh-CN.md)

A briefing for Alberta's [Budget 2027 consultation](https://www.alberta.ca/budget-2027-consultation)
on whether balanced-ternary computing (-1, 0, +1) is worth testing against binary for data-centre
energy use. Nothing here was built or measured.

**[Read the briefing (PDF, 3 pages)](beyond-binary-ternary-compute-for-alberta.pdf)**

DOI: [10.5281/zenodo.25666486](https://doi.org/10.5281/zenodo.25666486)

## Short version

| Question | Answer |
|---|---|
| Can ternary compute anything that binary cannot? | No. The difference is cost. |
| What does it offer? | 1.585 bits per digit; a 32-bit range in 21 trits; negation by swapping + and -; truncation rounds to nearest |
| What does it cost? | Half the noise margin at the same voltage; factories and software are built for binary |
| Does it save energy? | Not shown by measurement. In an idealized wire model: 0.42 times binary at equal voltage, 1.68 times at equal noise margin |

## The numbers

`compare.py` (Python 3, standard library only) calculates them; `results.txt` is its output.

```
python compare.py
```

Its last section checks the worked example of an approximate multiplier in a Huawei patent
application.

## Sources

- N. P. Brusentsov, [Threshold realization of ternary logic by electromagnetic means](https://www.computer-museum.ru/books/setun/brusencov_04.pdf) (in Russian)
- [The Era of 1-bit LLMs: All Large Language Models are in 1.58 Bits](https://arxiv.org/abs/2402.17764) (BitNet b1.58)
- Huawei, [CN119652311A](https://patents.google.com/patent/CN119652311A/en), patent application
- [Ternary logic with carbon nanotube source-gating transistors](https://doi.org/10.1126/sciadv.adt1909), Science Advances, 2025

## Authorship

Code and text were written with Claude (Anthropic) at the author's direction.

## Licence

MIT, see `LICENSE`.
