# A packing obstruction for internal cycles

**Local research draft · AI-assisted · Not peer reviewed**

Use the Hamiltonian path model, validity and the effective modulus $q_0$ of [Completion, Section 1](Completion.md). Vertex $d=n-1$ is a sink. All other vertices have two outgoing edges and satisfy midpoint relations. We never add outgoing edges at $d$ in this note. In particular no indegree bound is imposed.

## 1. Stabilizing a cycle

**Lemma.** For every simple directed cycle $C$ there exist a set $R_C$ of nonsink vertices reachable from $C$ and an integer $k_C\ge2$ such that

$$
 |C|=|R_C|+k_C,\qquad
 \sum_{v\in C}c_v=\sum_{v\in R_C}c_v+k_C c_d \pmod q .
$$

*Proof.* Place one chip on every vertex of $C$. Fire every vertex of $C$ once simultaneously, taking two chips from each and sending one down each outgoing edge. Although these firings are simultaneous, no final coordinate is negative, since a vertex of $C$ receives at least one chip from the cycle. Thereafter fire a single nonsink vertex whenever it has at least two chips. Each move conserves the number of chips and their total label modulo $q$.

For termination let $b_i$ be the expected time for a walk choosing uniformly between slots to reach $d$ from $i$, with $b_d=0$. It is finite because of the consecutive path. Each individual firing drops the sum of the chip weights $b_i$ by exactly two. The first simultaneous move drops it by $2|C|$. Thus the process terminates and the final state differs from the initial one. If the number of chips at $d$ were at most one, we would have two distinct subsets of the same size with the same label sum. This proves the lemma. $\square$

For the next observation only, suppose that the two targets at each nonsink are distinct. A two-cycle must then send both spare outputs directly to the sink. Indeed its two chips must end at $d$. After the simultaneous firing they must occupy the same vertex or they can never both reach $d$. If this common vertex is not $d$, its next firing splits them into two distinct positions, which is impossible. In a Hamiltonian path graph with distinct targets the two-cycle must therefore occupy positions $d-2,d-1$.

## 2. Comparing two cycles

For two disjoint cycles $C,D$ with $|k_C-k_D|\le1$, at least one of the following intersections is nonempty.

$$
 R_C\cap D,\qquad R_D\cap C .
$$

Indeed compare $C\cup R_D$ and $D\cup R_C$ if both intersections are empty. When the $k$'s differ by one add the sink to the smaller side. The two subsets then have equal size and equal residue sum. They are distinct because equality would require both $C\subseteq R_C$ and $D\subseteq R_D$, whereas each residual set has shrunk.

Pick one shortest cycle $C_i$ in each nontrivial strongly connected component, in topological order. Write $g_i=|C_i|$, $k_i=k_{C_i}$. For $i<j$ the later residual set cannot reach the earlier cycle. Consequently

$$
 g_i\ge k_i+\#\{j>i:|k_j-k_i|\le1\}. \tag{1}
$$

This is an obstruction to concatenating many independent short cycle components, even if they are connected by arbitrary forward edges.

Group the $k_i$ into pairs $\{2m,2m+1\}$ with $m\ge1$. Counting backwards within one group, the cycle with $t$ later group members has $g_i\ge 2m+t$. In particular

$$
 \sum_i 2^{-g_i}\le\sum_{m\ge1}\sum_{t\ge0}2^{-2m-t}=\frac23.
$$

For any real $s>0$ we likewise have $\sum_i 2^{-s g_i}\le [(2^{2s}-1)(1-2^{-s})]^{-1}$. The number of components with $g_i\le G$ for integer $G\ge2$ is at most $\sum_{m=1}^{\lfloor G/2\rfloor}(G-2m+1)=\lfloor G^2/4\rfloor$. These bounds concern the components, not all the cycles within a component.

**Extension to arbitrary disjoint cycles.** In fact for any collection of vertex-disjoint cycles, even inside a single strongly connected component, we have

$$
 \sum_{C} 2^{-|C|}\le 2/3 .
$$

Within each group $k_C\in\{2m,2m+1\}$, orient the pair from $C$ to $D$ if $R_C$ meets $D$, breaking a tie arbitrarily. The intersection statement supplies at least one direction. This gives a tournament. Since the cycles are disjoint, the outdegree $a_C$ is at most $|R_C|$. Retain vertices of this tournament independently with probability $1/2$. At most one retained vertex has no retained outneighbor, so $\sum_C 2^{-1-a_C}\le1$ within the group. Now $|C|\ge 2m+a_C$ and summing over the groups proves the assertion. More generally the same argument with retention probability $1-2^{-s}$ gives the weighted bound above for every $s>0$. The estimate controls the sum over a disjoint family. It need not control the sum over all cycles, which can overlap.

## 3. Consequences for the determinant

Choose one outgoing slot independently and uniformly at every nonsink vertex. Count cycles with edge slots distinguished throughout this section. By the row expansion in [Completion](Completion.md), $q_0/2^{n-1}$ is the probability that there is no directed cycle. The events referring to cycles of different strongly connected components are independent. A component consisting internally of a single directed cycle of length $g_i$ has failure probability $2^{-g_i}$.

**Theorem.** If every nontrivial strongly connected component has only one internal directed cycle, then

$$
 q_0/2^{n-1}=\prod_i(1-2^{-g_i})\ge1-\sum_i2^{-g_i}\ge1/3 .
$$

This leaves no power saving even when the number of these components grows.

**Further consequence.** Suppose for fixed $K\ge1$ and $\epsilon>0$ every component contains at most $K2^{(1-\epsilon)g_i}$ simple directed cycles. Then $q_0/2^{n-1}$ is bounded away from zero by a constant depending only on $K,\epsilon$.

To prove this, let $p_i$ be the probability of at least one cyclic choice in the component, so $p_i\le K2^{-\epsilon g_i}$ by the union bound. Choose $G$ large enough that the right side is at most $1/2$ for $g_i>G$. For such components $\log(1-p_i)\ge-2p_i$ and the sum of $p_i$ is bounded by the weighted geometric sum in Section 2.

There are at most $\lfloor G^2/4\rfloor$ remaining components. Each contains a bounded number $M$ of cycles. For every listed cycle choose one edge in it that is not a consecutive edge. Prescribing the consecutive edge at the source of each chosen edge suppresses all listed cycles simultaneously, with probability at least $2^{-M}$. Thus the product of the remaining success probabilities is also bounded below. $\square$

For example, if each component has at most $b$ vertices with both outgoing edges internal, the number of cycles within that component is bounded in terms of $b$. If there are no such vertices, the component is a simple cycle. Otherwise each cycle visits at least one such vertex by strong connectivity. Fixing an initial branching vertex and a choice at each branching vertex determines at most one cycle through the initial vertex. There are at most $b2^b$ possibilities.

## 4. Reduction of the search

Adding any number of single-cycle components to a graph can cost at most a constant factor in the normalized determinant for the **final valid system**, by applying (1) to this subfamily. This is a statement about the product of the factors, not about preserving validity under deleting components. Any sequence with normalized determinant tending to zero must involve components with unbounded internal branching. A construction improving the power would have to evade both this estimate and the balanced indegree bound in [Completion](Completion.md). Neither result provides a lower bound for unrestricted positive integer sets.

## 5. Allowing one component with a common cycle vertex

The sparse-components argument also permits one exceptional component of arbitrary cycle count, provided all its cycles meet a single vertex $a$. In that case one still has $q_0=\Omega(2^n/n^{1/3})$. This holds, for example, if all the other components are simple cycles. The constants can depend on the fixed sparsity parameters in Section 3.

Here is a local bound for such an exceptional component $H$ of size $m$. Collapse outgoing edges from $H$ to terminal slots without identifying any other vertices. Cut all internal edges into $a$ as returns, and start one unit at $a$. Process $a$ first and the remaining vertices in topological order. Split real mass equally at each gate. Write $\rho$ for the total real mass escaping to terminal slots. The probability that a random outgoing choice on $H$ has no internal cycle equals $\rho$, because any cycle must contain $a$. Following the selected path from $a$ either exits or returns, and it cannot repeat a vertex before that event.

Instead round each half-input either up or down, writing the common rounded value on the two slots. A run with zero escape and positive return is impossible. Indeed, minimize the positive return, then the sum of all vertex values, among such runs. The source must write one on each slot. If the return exceeds two, take the last subsequent odd input rounded upwards. There must be one since otherwise mass never increases after the first step. Round it down. At later vertices with old input $s$ and incoming loss $b$, use the smaller of $\lfloor s/2\rfloor$ and $\lceil(s-b)/2\rceil$. The loss on each output is at most $\lfloor b/2\rfloor$. Thus zero escape is preserved, return stays positive and the minimizing pair decreases. A return of one or two makes the vector of rounded outputs on $H$, extended by zeros off $H$, a row multiplier for the graph relations giving entries in $\{-1,0,1\}$ with sum zero. The source entry is two minus the return. All outside entries vanish as nothing escapes. This row is nonzero since the reduced Laplacian is invertible. It contradicts validity.

Count all units on pending and stopped slots in $T$, and value them in $Y$ by their real escape probabilities. Initially $(T,Y)=(1,\rho)$. At the end $Y\ge\mathbf1_{T>0}$ by the preceding paragraph. At any step either both quantities are unchanged or the two choices give $(\Delta T,\Delta Y)=\pm(1,c)$ with $c$ the current vertex's escape probability, independent of the history. Applying Lemmas 1 and 3 of [the rounded-flow note](https://github.com/holy-liu/distinct-subset-sums/blob/0c510fe9eb0e3e75def70b28b0ece89972c8d722/Barrier.md) yields

$$
 m\rho^3\ge (1-6\rho)_+^2/24.
$$

For instance $\rho\ge m^{-1/3}/12$ follows by considering separately $\rho\ge1/12$ and $\rho<1/12$. When every other nontrivial component is a simple cycle, Section 3 bounds their product below by $1/3$, so

$$
 q_0\ge \frac{2^{n-1}}{36 n^{1/3}}.
$$

The argument does not cover two or more unrestricted dense components with no uniform sparsity control, or a single dense component whose cycles have no common vertex.
