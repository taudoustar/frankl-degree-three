# Frankl's conjecture for generator degree at most three

[中文证明 PDF](proof.zh.pdf) · [中文原稿](proof.zh.md) · [English proof draft](proof.md) · [Worked example](examples/nested.json)

**Status.** This repository contains an AI-assisted research draft awaiting independent mathematical review. It makes no priority claim. The code certifies individual finite inputs. The argument for arbitrary size is in the proof draft. The unrestricted union-closed sets conjecture is outside the claim.

**研究范围。** 若每个元素至多属于三个生成集，本文给出一个允许生成集互相包含的组合配对论证。生成集的所有不同并按集合计数，包含空并。证明稿由 AI 辅助撰写，尚待独立复核。程序能核验给定实例。一般并封闭集族猜想仍未在此解决。

## Claim in the draft

Take a nonempty finite collection of nonempty finite generators. Assume each point lies in at most three distinct generators. Form all distinct unions, including the empty union. Give each union a positive weight, nondecreasing under inclusion. The claim is that some point occurs with probability at least $1/2$ under the normalized weights. Generators may contain one another.

The construction assigns point weights and moves score down the inclusion order. When two larger generators become full together, the proof reduces an earlier transfer and replaces its missing amount from a different superset. [Section 14](proof.md#14-worked-example) traces this step on six generators.

## Run locally

Python 3.10 or newer is sufficient. All scripts use only the standard library. Both programs enumerate distinct unions, so inputs with many generators may require exponential time and memory.

```sh
python pairing.py examples/nested.json my-certificate.json
python verify.py examples/nested.json my-certificate.json
python -m unittest -v
```

The example has 24 rows. To check the published certificate without running the constructor, use `python verify.py examples/nested.json examples/certificate.json`.

* [pairing.py](pairing.py) implements the construction and checks balances separately for each row and generator.
* [verify.py](verify.py) independently rebuilds the family using sets, reads only the original input and the certificate, and verifies every transfer with exact rational arithmetic. It has no dependency on the constructor.
* [test_pairing.py](test_pairing.py) checks regression examples, duplicate columns, altered certificates, and all upward-closed subfamilies of a small example.
* [stress.py](stress.py) enumerates incidence patterns and samples larger families with a bias toward nesting.

## Data format and why the certificate works

An input is a nonempty JSON array of nonempty arrays of integer point labels. Duplicate points within an edge and duplicate edges are ignored. The constructor rejects generator degree above three.

A `frankl-pairing-v1` certificate lists nonnegative rational point weights as strings, in increasing order of the original labels, with positive sum. Bit `i` in a row mask refers to position `i` in that same sorted order, counting from zero. A transfer is `[upper_mask, lower_mask, "amount"]` with a nonnegative rational amount. Both rows must belong to the family and the destination must be a proper subset.

Given the point weights $\lambda_v$, the checker starts each row at

$$
s(X)=2\sum_{v\in X}\lambda_v-\sum_v\lambda_v .
$$

It subtracts each amount from its source and adds it at its destination. It requires all final balances to be nonnegative. Such transfers can only decrease the weighted total for any nondecreasing row weights $w$. Thus the original total is nonnegative. Writing $p_v$ for normalized point frequency gives $\sum_v\lambda_v(2p_v-1)\ge0$, which implies the claim for this input.

## Reproduce the checks

```sh
python stress.py --exhaustive --random 5000 --seed 271828
python stress.py --random 6500 --seed 314159
```

On Python 3.12 the runs checked 20,755 and 6,500 inputs, respectively, including 15,755 exhaustive cases. The exhaustive portion covers one through four labeled, distinct, nonempty generators, with one point for each chosen incidence pattern of size one through three. Equal incidence columns can always be merged. The random draws are counted with multiplicity. These tests exercise the implementation and do not constitute a proof for unbounded inputs.

For prior work see [Knill on degree two](https://arxiv.org/abs/math/9409215) and [Davis on degree three with extra structure](https://itsdavis.com/solved-conjectures/results/frankl-generator-families/).
