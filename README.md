# Adjacent averages and distinct subset sums

**Research draft** · Zhipeng Liu ([@holy-liu](https://github.com/holy-liu)) · AI-assisted

[Read the mathematical argument](Proof.md) · [Inspect the finite checks](check.py) · [See the test output](check.log)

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

## Background and scope

The argument builds on [Boris Alexeev’s reflected layers](https://github.com/plby/lean-proofs/blob/8822f7ddef30fadbd92e1c6ab4ed897af356af5e/pdf/Erdos1b.pdf). His Theorem 1.1 gives the coefficient $(9/4)^{1/3}$. [Huang, Wang, Wu and Meng](https://arxiv.org/pdf/2611.37608#page=11) report a bound below $3/4$ in Table 1. The general [lower bound by Dubroff, Fox and Xu](https://arxiv.org/abs/2006.12988) has order $2^n/\sqrt n$.

The draft varies the region swept by adjacent averaging gates, controls expected prefix sums with a triangular mass profile and joins two independent schedules in opposite time directions. The restriction result uses a reduction to adjacent averages followed by a weighted energy estimate.

## Reproducibility

Run `python check.py` with Python 3.10 or later. The script uses only the standard library. It checks modular labels, integer padding, small circuits, the join identity and selected stages using exact rational arithmetic. See [check.log](check.log) for the tested ranges.

The proof development, writing and code used OpenAI Codex. This is a working draft for review. The finite tests do not verify the asymptotic arguments. There has been no independent peer review or formal verification of these results. No priority or best-known bound is claimed.
