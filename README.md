# Adjacent averages and distinct subset sums

**Research draft** · Zhipeng Liu ([@holy-liu](https://github.com/holy-liu)) · AI-assisted

## Three research notes

1. [Adjacent averages and distinct subset sums](Proof.md) gives a binary construction and a limitation on two-input averaging circuits.
2. [A collision criterion and a Catalan classification](Classification.md) characterizes modular collisions in a family of ordered graphs. With at most two forward inputs per vertex, the valid graphs correspond exactly to Dyck paths.
3. [Overlapping interval averages for distinct digit sums](DigitSums.md) extends the construction to every fixed radix, proves a matching exponent in the restricted graph model and examines what happens at larger indegrees.

## Binary subset sums

Let $f(n)$ be the smallest possible largest element of a set of $n$ positive integers with distinct subset sums. The draft gives an averaging construction with

$$
\limsup_{n\to\infty} n^{1/3}\,2^{-n} f(n)
\le \frac{4}{3\sqrt[3]{9}} = 0.640999809\ldots
$$

A second result concerns the limits of a class of averaging circuits. Start with a single one and all other wires zero. Each gate averages two wires. In a Boolean version of the circuit it instead copies either input to both outputs. Suppose every sequence of Boolean choices with nonzero final output leaves a one at a designated wire. After $r$ numerical gates, the mass $\delta$ on this wire satisfies

$$
r\delta^3 \ge \frac{\max(1-6\delta,0)^2}{24}.
$$

For this class the exponent $1/3$ is optimal. The restriction on the circuits matters. The optimal order of $f(n)$ remains unsettled by this work.

## Fixed radix

Let $F_b(n)$ be the analogous minimum for distinct sums with coefficients in $\{0,\ldots,b-1\}$. For each fixed integer $b\ge 2$, the third note gives

$$
\limsup_{n\to\infty} n^{1/3} b^{-n} F_b(n)
\le \frac43\left(\frac{2}{9b(b-1)}\right)^{1/3}.
$$

For $b=3$ this yields the coefficient $4/9$ for the problem of avoiding nonconstant three-term arithmetic progressions in the ordinary subset sums. See [Korsky, Proposition 4.1](https://arxiv.org/pdf/2606.24139#page=6) for the equivalence and [Costa, Theorem 1.1](https://arxiv.org/pdf/2609.06303v2#page=2) for the earlier bound with coefficient $0.511$.

## Background and scope

The argument builds on [Boris Alexeev’s reflected layers](https://github.com/plby/lean-proofs/blob/8822f7ddef30fadbd92e1c6ab4ed897af356af5e/pdf/Erdos1b.pdf). His Theorem 1.1 gives the coefficient $(9/4)^{1/3}$. [Huang, Wang, Wu and Meng](https://arxiv.org/pdf/2611.37608#page=11) report a bound below $3/4$ in Table 1. The general [lower bound by Dubroff, Fox and Xu](https://arxiv.org/abs/2006.12988) has order $2^n/\sqrt n$.

The draft varies the region swept by adjacent averaging gates, controls expected prefix sums with a triangular mass profile and joins two independent schedules in opposite time directions. The restriction result uses a reduction to adjacent averages followed by a weighted energy estimate.

## Reproducibility

Run from the repository root with Python 3.10 or later, with assertions enabled. Only the standard library is required.

| Command | Scope | Output |
| --- | --- | --- |
| `python check.py` | Binary labels, integer padding, circuits and stages | [check.log](check.log) |
| `python graphs.py 11 10` | Graph classification through 11 vertices and independent collision tests through 10 | [graphs.log](graphs.log) |
| `python digits.py` | Weighted walks, interval averages, schedule joins and finite digit sums | [digits.log](digits.log) |
| `python weighted.py` | Weighted rounding, energy bounds and counterexamples | [weighted.log](weighted.log) |

The proof development, writing and code used OpenAI Codex. This is a working draft for review. The finite tests do not verify the asymptotic arguments. There has been no independent peer review or formal verification of these results. No priority or best-known bound is claimed.
