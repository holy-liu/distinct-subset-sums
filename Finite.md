# Small cyclic moduli for sums of equally many labels

**Computer-assisted research draft · AI-assisted · Priority unconfirmed**

Let $Q(n)$ be the least positive integer $q$ such that some $n$ residues modulo $q$ have different sums on any two distinct subsets of the same size. No graph structure is imposed. This is distinct from requiring separation between subsets of different sizes. It is also distinct from minimizing the largest integer in an ordinary sum-distinct set.

## Claim and witnesses

The finite searches in this directory give the following values. Each row is a separate witness.

| $n$ | Counting lower bound | $Q(n)$ | Residues |
| --- | ---: | ---: | --- |
| 3 | 3 | 3 | 0, 1, 2 |
| 4 | 6 | 6 | 0, 1, 2, 4 |
| 5 | 10 | 11 | 0, 1, 2, 4, 7 |
| 6 | 20 | 20 | 0, 1, 2, 4, 7, 13 |
| 7 | 35 | 39 | 0, 1, 2, 4, 7, 21, 32 |
| 8 | 70 | 76 | 0, 1, 2, 4, 7, 21, 41, 69 |
| 9 | 126 | 147 | 0, 1, 2, 4, 27, 52, 58, 89, 103 |

The lower bound $\binom n{\lfloor n/2\rfloor}$ follows by counting the middle layer. The script [witnesses.py](witnesses.py) directly enumerates all subsets for each row and compares the number of distinct residues for each cardinality with the corresponding binomial coefficient. For the strict lower bounds beyond counting we use the complete search described next.

## Completeness of the search

Fix $n,q$. Translation and multiplication by units preserve validity. For a candidate set let

$$
 g=\min_{x\ne y}\gcd(x-y,q).
$$

Every circular gap between successive points is at least $g$, so $g\mid q$ and $ng\le q$. Some ordered pair can be sent to $(0,g)$ by a translation and multiplication by a unit. Indeed if $x-y=gd$ and $q=gm$ with $\gcd(d,m)=1$, take a unit equal to $d^{-1}$ modulo $m$, imposing residue one modulo the primes dividing $g$ but not $m$ by the Chinese remainder theorem. No remaining label is strictly between zero and $g$. The search considers each possible $g$ and adds the remaining residues in increasing order. Any pair at difference of gcd less than $g$ is rejected.

At a partial list $A$ store bitsets

$$
 D_j(A)=\{\textstyle\sum_{a\in A}e_a a\bmod q:
                 e_a\in\{-1,0,1\},\ \sum e_a=j\}.
$$

Initially $D_0=\{0\}$ and other sets are empty. A valid list extends by $x$ exactly if $x\notin D_1(A)$. In fact a new balanced relation must use $x$ with coefficient $-1$ after a possible sign change. The updates are

$$
 D_j(A\cup\{x\})=D_j(A)\cup (D_{j-1}(A)+x)\cup(D_{j+1}(A)-x).
$$

In the C version at depth $k$ it suffices to retain $|j|\le\min(k,n-k)$, since an imbalance greater than $n-k$ cannot be brought to zero by the remaining digits. The candidate set only shrinks, so a branch with fewer candidates than missing labels is impossible. These are all reductions used by the C search in mode 0.

**Optional reduction in mode 1.** For each fixed $g$ one may choose, among all normalized copies, one with the smallest third entry $t$. No three entries of that copy can be an affine image by a unit of $(0,g,s)$ with $g<s<t$. Otherwise applying the inverse affine map gives third entry at most $s$. The additional test forbids those triples. The same normalization is used in [all_labels.py](all_labels.py), an integer-bitset implementation in Python. For $n=8,9$, the conclusions were checked with the extra reduction disabled in C.

## Reproduction

The C program uses the C23 unsigned bit-precise type of width 192. All residue masks use at most 160 bits. No bit position in a shift reaches the width. The following commands use a recent Clang version supporting this type. On Windows the supplied run used the Clang bundled with Lean via its compiler driver. No Lean proof is claimed.

~~~sh
clang -std=c23 -O3 search.c -o search
./search 5 10 11 0
./search 7 35 39 0
./search 8 70 76 0
./search 9 126 147 0
./search 9 126 147 1
python all_labels.py 8 70 76
python witnesses.py
~~~

Each line of C output begins with $n$, the modulus, and a flag indicating that a witness was found. The witness follows when present. After the vertical bar are counts of calls at depths 2 through $n-1$. See [small cases](small_c.log), [eight labels](check8.log), [nine labels](plain9.log), [nine with optional pruning](check9.log) and [direct witness checks](witnesses.log). The separate Python outputs are [small cases](small.log) and [eight labels](labels8.log). The two C modes share the bitset implementation. The nine-label exclusions have not been independently reimplemented in another language.

## Cyclic graph examples

The ordered graphs of the [previous classification](https://github.com/holy-liu/distinct-subset-sums/blob/3a8b2c624337c159557b40042f93c0ad8fdee720/graphs.log) have minimum moduli 7, 23, 81 at $n=4,6,8$. Allowing extra edges to point backwards produces the following examples, with zero-based targets and no ordered-graph condition on the direction of the extra edges.

| $n$ | Extra targets $h_0,\ldots,h_{n-2}$ | $q$ | Labels in vertex order |
| --- | --- | ---: | --- |
| 4 | 2, 3, 1 | 6 | 3, 2, 4, 0 |
| 6 | 2, 4, 5, 1, 0 | 20 | 6, 5, 7, 14, 3, 0 |
| 8 | 2, 3, 4, 6, 7, 1, 0 | 76 | 26, 11, 41, 57, 25, 50, 13, 0 |

These examples attain the unrestricted minima for these sizes. They satisfy the midpoint equations of [Coverage, Section 3](Coverage.md). The deletion test in [cyclic.py](cyclic.py) checks whether removing a single vertex can destroy all cycles, including those using the closing edge from the last vertex to zero. None of the three examples admits such a vertex.

The exploratory graph search uses NumPy to propose adjugates, checks the integer matrix identity and recomputes determinants by integer elimination. Its results can be reproduced with `python cyclic.py`. The general minima above do not depend on the graph enumeration. Finitely many moduli give no asymptotic improvement for $Q(n)$ or for the ordinary integer problem.
