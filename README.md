# Adjacent averages and distinct subset sums

**Research draft** · Zhipeng Liu ([@holy-liu](https://github.com/holy-liu)) · AI-assisted

These notes study when modular labels distinguish subsets of equal size and what limits particular graph constructions. The last note treats a separate question about extracting sets with distinct subset sums.

**Prior work.** We have withdrawn the binary and fixed-radix upper-bound drafts because [Maximiliano Vazquez, *Distinct Digit Sums via Averaging on Moving Intervals*, Theorem 1](https://hexagonmath.org/2612.01932v1) reported the same bounds on 14 December 2026. The notes below retain the collision criteria and lower bounds for restricted models.

## Graphs and averaging circuits

1. [A collision criterion and a Catalan classification](Classification.md) characterizes modular collisions in ordered graphs. With at most two forward inputs per vertex, valid graphs correspond to Dyck paths. The appendices cover weighted graphs and the effect of changing the radix.
2. [A one-coordinate comparison for rounded flows](Barrier.md) bounds the normalized determinant from below for valid ordered graphs of arbitrary forward indegree. Its appendix treats averaging circuits subject to a Boolean copying condition.
3. [Complete adjacent differences and an obstruction to block products](Coverage.md) proves a residue covering property and rules out a particular mixed-radix product. The covering property also applies to some graphs with internal cycles.
4. [Small cyclic moduli for sums of equally many labels](Finite.md) gives exact finite searches through nine labels and examples with internal cycles.
5. [Completing the midpoint graph and counting its rooted trees](Completion.md) identifies the effective modulus with a Laplacian determinant and extends the six- and eight-vertex examples to an infinite family.
6. [Bounded total excess indegree precludes any unbounded saving](Excess.md) bounds the normalized determinant away from zero whenever the sum of indegrees in excess of two stays bounded.
7. [A packing obstruction for internal cycles](Packing.md) bounds the contribution of disjoint cycles and proves a restriction for graphs with one component whose cycles all share a vertex and with only simple cycles in the other nontrivial components.

For the ordered graphs in [Classification](Classification.md), let $r$ be the number of vertices, $q$ the determinant and $\delta=q/2^r$. The [comparison argument](Barrier.md) gives

$$
 r\delta^3 \ge \frac{\max(1-6\delta,0)^2}{24}.
$$

This limits the exponent for that method to $1/3$. The later notes treat particular classes of graphs with internal cycles. Whether arbitrary internal cycles can improve the exponent remains open here. None of these restrictions gives a lower bound for unrestricted sets of positive integers.

## Extracting dissociated subsets

[Seventeen positive odd integers contain six with distinct subset sums](Odd17.md) studies [Erdős problem 963](https://google-deepmind.github.io/formal-conjectures/src/FormalConjectures/ErdosProblems/%C2%AB963%C2%BB/). The draft gives an argument that any 64 distinct real numbers contain six whose 64 subset sums are all different. It derives the conjectured lower bound through sets of size 127. The general conjecture remains open in this work.

## Reproducibility

Run from the repository root with Python 3.10 or later, with assertions enabled. The scripts `cyclic.py` and `check_cycles.py` require NumPy. The other Python scripts use the standard library. The exhaustive C search uses a C23 compiler supporting 192-bit unsigned integers. See [Finite.md](Finite.md) for build commands and the scope of each search.

| Command | Scope | Output |
| --- | --- | --- |
| `python check_circuits.py` | Boolean circuit reduction and energy bounds | [circuits.log](circuits.log) |
| `python graphs.py 11 10` | Graph classification through 11 vertices and independent collision tests through 10 | [graphs.log](graphs.log) |
| `python check_walks.py` | Weighted walks, interval averages, energy and equal-sum digit vectors | [walks.log](walks.log) |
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
