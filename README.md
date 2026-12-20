# Adjacent averages and distinct subset sums

**Research draft** · Zhipeng Liu ([@holy-liu](https://github.com/holy-liu)) · AI-assisted

## Constructions and their limits

1. [Adjacent averages and distinct subset sums](Proof.md) gives a binary construction and a limitation on two-input averaging circuits.
2. [A collision criterion and a Catalan classification](Classification.md) characterizes modular collisions in a family of ordered graphs. With at most two forward inputs per vertex, the valid graphs correspond exactly to Dyck paths.
3. [Overlapping interval averages for distinct digit sums](DigitSums.md) extends the construction to every fixed radix, proves a matching exponent in the restricted graph model and examines what happens at larger indegrees.
4. [A one-coordinate comparison for rounded flows](Barrier.md) proves a lower bound on the normalized determinant for all valid ordered graphs in the second note, without a bound on forward indegrees.
5. [Complete adjacent differences and an obstruction to block products](Coverage.md) proves a residue covering property and rules out a particular mixed-radix product. The covering property also applies to some graphs with internal cycles.
6. [Small cyclic moduli for sums of equally many labels](Finite.md) gives exact finite searches through nine labels and examples with internal cycles.
7. [Completing the midpoint graph and counting its rooted trees](Completion.md) identifies the effective modulus with a Laplacian determinant and extends the six- and eight-vertex examples to an infinite family.
8. [Bounded total excess indegree precludes any unbounded saving](Excess.md) bounds the normalized determinant away from zero whenever the sum of indegrees in excess of two stays bounded.
9. [A packing obstruction for internal cycles](Packing.md) bounds the contribution of disjoint cycles and proves a restriction for graphs with one component whose cycles all share a vertex and with only simple cycles in the other nontrivial components.

## Scope of the graph results

The fourth note proves that the exponent stays at $1/3$ for the ordered graph construction even with more forward inputs. The next five notes examine modular labels that distinguish subsets of equal size. For example, the even-order family in [Completion](Completion.md) has $q/2^n$ tending to $7/24$. The restrictions proved here for particular classes of graphs leave open whether arbitrary internal cycles can improve the exponent.

## Extracting dissociated subsets

[Seventeen positive odd integers contain six with distinct subset sums](Odd17.md) studies [Erdős problem 963](https://google-deepmind.github.io/formal-conjectures/src/FormalConjectures/ErdosProblems/%C2%AB963%C2%BB/). The draft gives an argument that any 64 distinct real numbers contain six whose 64 subset sums are all different. It derives the conjectured lower bound through sets of size 127. The general conjecture remains open in this work.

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

Run from the repository root with Python 3.10 or later, with assertions enabled. The scripts `cyclic.py` and `check_cycles.py` require NumPy. The other Python scripts use the standard library. The exhaustive C search uses a C23 compiler supporting 192-bit unsigned integers. See [Finite.md](Finite.md) for build commands and the scope of each search.

| Command | Scope | Output |
| --- | --- | --- |
| `python check.py` | Binary labels, integer padding, circuits and stages | [check.log](check.log) |
| `python graphs.py 11 10` | Graph classification through 11 vertices and independent collision tests through 10 | [graphs.log](graphs.log) |
| `python digits.py` | Weighted walks, interval averages, schedule joins and finite digit sums | [digits.log](digits.log) |
| `python weighted.py` | Weighted rounding, energy bounds and counterexamples | [weighted.log](weighted.log) |
| `python verify.py` | Backward comparison and intermediate rounding states | [verify.log](verify.log) |
| `python coverage_check.py` | Residue coverage, signed witnesses and product collisions | [coverage_check.log](coverage_check.log) |
| `python all_labels.py 8 70 76` | Exact Python search for eight labels | [labels8.log](labels8.log) |
| `python witnesses.py` | Finite witnesses, cycle examples and log ranges | [witnesses.log](witnesses.log) |
| `python cyclic.py` | Exploratory enumeration of cyclic graphs through eight vertices | [cyclic.log](cyclic.log) |
| `python check_cycles.py` | Midpoint graphs through eight vertices, family determinants through 64 and direct subset checks through 22 | [cycles.log](cycles.log) |
| `python check_excess.py` | Escape inequalities and determinants for all feedback vertex sets on sink-reachable graphs through five vertices, allowing parallel edges and excluding loops | [excess.log](excess.log) |
| `python check_odd.py` | Common sums and signed representations in small examples, plus all 100,947 choices of 17 among the first 23 positive odd integers | [odd.log](odd.log) |
| [C search](search.c) | Nine labels with and without triple pruning | [pruned](check9.log), [unpruned](plain9.log) |

The proof development, writing and code used OpenAI Codex. This is a working draft for review. The finite tests do not verify the asymptotic arguments. There has been no independent peer review or formal verification of these results. No priority or best-known bound is claimed.
