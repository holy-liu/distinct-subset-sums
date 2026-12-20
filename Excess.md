# Bounded total excess indegree precludes any unbounded saving

**Local research draft · 20 December 2026 · AI-assisted · Not peer reviewed**

Let a directed graph have $n=d+1$ vertices, a sink $d$, two outgoing slots at each nonsink, and a directed path from every vertex to $d$. Count edge multiplicities. Define

$$
 b=\sum_v(\deg^-(v)-2)_+ .
$$

Suppose the vertices carry labels in an abelian group, with twice each nonsink label equal to the sum of its two target labels. Assume sums of distinct equal-size subsets differ. Let $B$ be the nonsink block of twice the identity minus the adjacency matrix.

**Theorem.** For every fixed bound on $b$ there is a positive constant $c_b$ such that

$$
 \frac{\det B}{2^{n-1}}\ge c_b .
$$

For the Hamiltonian path model, [Completion, Lemma 1](Completion.md) identifies $\det B$ with the effective modulus, so even a saving by a factor tending arbitrarily slowly to infinity requires $b\to\infty$. This extends the balanced case to any bounded number of extra incoming edges. An unbounded number of extra edges concentrated at just one vertex is outside this conclusion.

The argument first bounds the number of disjoint cycles using validity. It then uses the directed circuit packing theorem of Reed, Robertson, Seymour and Thomas. The remaining estimate, using a truncated mass on the acyclic part, needs no labels or validity.

## 1. From disjoint cycles to a bounded set meeting all cycles

Let $H$ consist of the sink and all nonsinks of indegree greater than two, and let $h=|H|-1\le b$. For any packing of vertex-disjoint directed cycles, at most $h$ meet $H$. For each remaining cycle begin with its vertices in a set $S$. Repeatedly include any vertex outside $H\cup S$ receiving two slots from $S$.

These closures are pairwise disjoint. A vertex on a different starting cycle has an incoming edge from that cycle and indegree at most two, so cannot be captured. For other vertices an addition needs both predecessors in the same set. Formally one can grow all sets in parallel, maintaining that every member has a predecessor in its own set. No new vertex can qualify for two distinct sets, and no member of another set can qualify.

At termination some vertex of $H$ must receive at least two edges from $S$. Otherwise the sum of the midpoint rows $2e_i-e_j-e_k$ over $i\in S$ has entries of absolute value at most one. Entries on $S$ are zero or one, and elsewhere zero or minus one. Its coordinate sum is zero and it annihilates the labels. It is nonzero since there is an edge leaving $S$ on a path to the sink. This would contradict validity.

The input capacity of $H$ is at most $2(h+1)+b$. Disjointness thus bounds the number of cycles in the packing by

$$
 h+\lfloor(2h+2+b)/2\rfloor\le 2b+1+\lfloor b/2\rfloor=:L_b .
$$

By B. Reed, N. Robertson, P. Seymour and R. Thomas, [*Packing directed circuits*](https://thomas.math.gatech.edu/PAP/younger.pdf), Combinatorica 16 (1996), 535–554, there is a set $F$ of $k\le K_b$ nonsinks meeting every cycle, where $K_b$ depends only on $L_b$. Multiplicity can be ignored in invoking this theorem. A self-loop in a valid graph would force equal labels at distinct vertices, since two self-loops preclude a path to the sink. The sink need never be included.

## 2. An escape estimate for every subset of the cut

Start a walk from $i\in F$, choose outgoing slots with equal probabilities, and stop at the first positive-time visit to $F$ or to $d$. Write $P_{ij}$ for the probability of stopping at $j\in F$. The remaining probability goes to the sink. The interior is acyclic.

**Claim.** For every nonempty $S\subseteq F$,

$$
 \sum_{i\in S}\left(1-\sum_{j\in S}P_{ij}\right)\ge 2^{-b-2}=:\eta . \tag{1}
$$

Put mass one on each of the two outgoing slots at each member of $S$, and zero on those at $F\setminus S$. Process nonsinks outside $F$ in topological order. At each vertex replace all incoming masses by two copies of half their sum. Slots reaching $F$ or the sink stay frozen. The mass ending outside $S$ equals twice the left side of (1). It is positive since on a path from $S$ to the sink one can start at the **last** visit to $S$ and stop at the first subsequent cut vertex or the sink.

Put $\alpha=2^{-b-1}$. Call a step with exactly one positive input a split. Before the $(b+1)$st split all positive masses are at least $2^{-b}$, since a step with at least two positive inputs cannot lower their running minimum and a split can at most halve it. If there are at most $b$ splits, the final positive escape is at least $2^{-b}$ and we are done.

Otherwise count the potential $\sum_x\min(x,\alpha)$ over pending and frozen slot masses $x$. It starts at $2|S|\alpha$. Each of the first $b+1$ splits increases it by $\alpha$. Later splits never decrease it. For a step with $p\ge2$ positive inputs and total mass $m$, the output potential is $\min(m,2\alpha)$ and the input potential is at most $\min(m,p\alpha)$. The loss is at most $(p-2)\alpha$. With $b_I$ denoting the excess indegree of the interior, all losses together are at most $b_I\alpha$.

If $b_S$ denotes the excess at vertices of $S$, the frozen return slots at $S$ can hold potential at most $(2|S|+b_S)\alpha$. The remaining potential is at least $(b+1-b_I-b_S)\alpha\ge\alpha$. The escaping mass is at least that much. Dividing by two gives (1).

## 3. The determinant

By eliminating the acyclic interior one gets

$$
 \det B/2^{n-1}=\det(I-P).
$$

Indeed write $Q$ for the nonsink transition matrix, with the cut first and the interior $I_0$ last. Its interior block $Q_{I_0 I_0}$ is strictly upper triangular in the chosen order. The Schur complement in $I-Q$ subtracts from the identity the matrix

$$
 Q_{FF}+Q_{F I_0}(I-Q_{I_0 I_0})^{-1}Q_{I_0 F}=P ,
$$

by the finite path expansion. The eliminated block has determinant one.

Choose an ordering by repeatedly removing from the remaining set $S$ a vertex $i$ whose one-step probability under $P$ of leaving $S$ is at least $\eta/|S|$, using (1). Include the sink as the destination of missing row mass. Select one such transition independently at each cut vertex according to these probabilities. The row expansion of $\det(I-P)$ counts the probability that all selected paths lead to the sink, as in [Completion, Section 2](Completion.md). A sufficient event is that each vertex points to the sink or to an earlier removed vertex. Therefore

$$
 \frac{\det B}{2^{n-1}}\ge \frac{\eta^k}{k!}\ge\frac{2^{-(b+2)K_b}}{K_b!}.
$$

This includes $k=0$ with the empty product convention. It proves the theorem. $\square$

**Quantitative use without the packing theorem.** For any known cut size $k$, with or without valid labels, the proof from Section 2 gives the explicit bound $2^{-(b+2)k}/k!$. In particular a family with normalized determinant $O(n^{-\gamma})$ for fixed $\gamma>0$ must satisfy

$$
 (b+2)k+\log_2(k!)\ge\gamma\log_2 n-O(1)
$$

for every such cut. This condition alone is far from ruling out the target exponent when both parameters grow. No lower bound for unrestricted distinct-subset-sum sets is claimed.
