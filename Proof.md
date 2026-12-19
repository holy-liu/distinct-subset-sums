# Adjacent averages and distinct subset sums

**Research draft · 18 December 2026**

AI-assisted work shared for scrutiny. The arguments have not been peer reviewed or formally verified. No claim of priority is intended.

Let $f(n)$ be the least possible maximum of $n$ positive integers for which all $2^n$ subset sums are distinct. This note gives two results.

**Theorem A.** We have

$$
 f(n)\le \left(\frac{4}{3\sqrt[3]{9}}+o(1)\right)\frac{2^n}{n^{1/3}}.
$$

**Theorem B.** Within the class of two-input averaging circuits satisfying the Boolean implication condition of Section 4, the exponent $1/3$ is optimal. In particular, the reflected-layer construction belongs to this class. The restriction is essential to the argument. We obtain no new lower bound for unrestricted $f(n)$.

The starting point is [Boris Alexeev’s reflected-layer note, Theorem 1.1](https://github.com/plby/lean-proofs/blob/8822f7ddef30fadbd92e1c6ab4ed897af356af5e/pdf/Erdos1b.pdf), which gives the coefficient $(9/4)^{1/3}$. We use its lattice argument and binary padding. [Huang, Wang, Wu and Meng, Table 1](https://arxiv.org/pdf/2611.37608#page=11) also report a coefficient below $3/4$ using reflected layers. That inequality alone does not determine how their precise constant compares with Theorem A. Our changes are the variable-width schedule, a comparison with triangular profiles, the reversed second half, and a lower bound by reducing a class of circuits to adjacent gates. The original question of a positive constant times $2^n$ has a [public Lean disproof](https://github.com/tadamcz/erdos1). The general lower bound of [Dubroff, Fox and Xu](https://arxiv.org/abs/2006.12988) has order $2^n/\sqrt n$. The gap in powers of $n$ remains open in this work.

## 1. From a schedule to integers

On $W\ge2$ wires, let $H_i$ replace coordinates $i,i+1$ by two copies of their average. Use $1\le i<W$, column vectors and chronological order. Start at $e_1$. An adjacent schedule preserves nonnegativity, unit sum and nonincreasing order. Suppose the first and last gates are $H_1$ and consecutive indices differ by exactly one. Write $r\ge 2$ for the number of gates and $\delta$ for the final first coordinate.

**Lemma 1.** There is an odd $q=2^r\delta$ and $r$ residues modulo $q$ whose sums on distinct equal-size subsets are different.

*Proof.* Create a vertex for each gate in time order, with first vertex $a$ and last vertex $d$. For each of its two output wires draw an edge to the next gate using that wire. If no such gate exists, return to $a$, with the single exception that the final output on wire 1 is killed. Parallel edges count with multiplicity. Every vertex except $d$ has outdegree two, and $d$ has outdegree one. Deleting $a$ makes the graph acyclic.

Write $E$ for the adjacency matrix with sources in rows and $M=2I-E$. An excursion from $a$ chooses one of the two output slots uniformly at each vertex and stops at a return to $a$ or at the killed output. Its death probability is $\delta$, by propagation of probabilities through the gates. The principal submatrix of $I-E/2$ deleting $a$ is unit upper triangular. Its inverse is a finite geometric series in the strictly upper triangular submatrix of $E/2$. Thus its Schur complement is one minus the first-return probability, including direct returns. Hence $\det M=2^r\delta=q$. Every cycle contains $a$. A cycle cover must be the Hamilton cycle in time order. Consecutive gates share exactly one wire and $d$ has one returning edge, so the cover is unique, including edge multiplicities. In the determinant expansion modulo two, $M$ reduces to $E$, so only this one cover contributes. Therefore $q$ is odd.

Suppose $p=zM$ for an integral row $z$, with entries of $p$ in $\{-1,0,1\}$ and $\sum_jp_j=0$. The row sums give $z_d=0$. Each positive $z_j$ requires a positive predecessor, since otherwise $p_j\ge 2$. The negative case is symmetric. Each nonempty sign class contains a cycle and hence $a$. After a sign change, any nonzero witness thus has $z\ge0$, $z_a>0$.

Mark each gate with $z_j>0$ active. Start the Boolean wires at $e_1$. An active gate writes two ones and an inactive gate writes two zeros. The first gate is active. At every later gate zero active inputs force inactivity, while two active inputs force activity since $p_j\ge-1$. With one active input either output is permitted. The ones always form a prefix. At least one final wire is active, because a positive predecessor of $a$ supplies a return edge. Thus the final first wire is active, contradicting $z_d=0$.

Finally take the column $c=\operatorname{adj}(M)e_a$. Its $a$-entry is $2^{r-1}$, coprime to $q$. The map $p\mapsto pc\bmod q$ is surjective and vanishes on the row lattice of $M$, which has index $q$, so the kernel is exactly this lattice. Differences of equal-size subset indicators give the excluded vectors. This proves the lemma, including distinctness of the residues. $\square$

**Computing the labels.** Let $b_j$ be the probability of death before return when starting at gate $j$, and let $u$ count the returning edges at each vertex. Then $b_a=\delta$ and

$$
 Mb=e_d-\delta u,\qquad M\mathbf 1=e_d,\qquad Me_a=2e_a-u.
$$

Since $Mc=qe_a$ and $M$ is invertible, these identities give

$$
 2^r b=2^r\mathbf 1-2c+qe_a.
$$

Thus the labels computed from death probabilities in the finite checks differ from the adjugate labels by an invertible affine map modulo the odd number $q$. Such maps preserve injectivity on subsets of each fixed size.

**Padding.** Take representatives $0\le c_i<q$, and add $t$ binary weights. Use the integers

$$
 2^j q\quad(0\le j<t),\qquad (2^t+r)q+c_i\quad(1\le i\le r).
$$

In any signed relation with coefficients in $\{-1,0,1\}$ the common shift exceeds the sum of all binary weights and all residues, so the coefficients of the shifted terms sum to zero. Reduction modulo $q$ and then binary uniqueness give the zero relation. Thus

$$
 \frac{f(r+t)}{2^{r+t}}\le (1+(r+1)2^{-t})\delta .
$$

## 2. A schedule for one half

For a nonincreasing probability vector $p$ write $P_i=\sum_{j\le i}p_j$, including $P_0=0$. The operation $H_i$ replaces only $P_i$ by $(P_{i-1}+P_{i+1})/2$. These operations preserve the componentwise order of cumulative sums and decrease the updated coordinate weakly. Inserting extra gates anywhere can only decrease the final cumulative sums.

For a real width $1<w\le W$ use the comparison vector

$$
 F_i(w)=1-(1-i/w)_+^2,\qquad 0\le i\le W.
$$

For integer $w$ its masses $g_j(w)=F_j(w)-F_{j-1}(w)$ equal $(2(w-j)+1)/w^2$ for $1\le j\le w$, and vanish beyond. In particular

$$
 \sum_j g_j(w)^2=\frac{4}{3w}-\frac1{3w^3}.
$$

**Lemma 2.** Fix an integer $J\ge1$ and $0<\epsilon<1/4$. For all sufficiently large real $w$ with $v=\sqrt{w^2+2J}\le W$ there is a random schedule $S_w$ on indices $1\le i<v$ such that

$$
 \mathbb E[S_w F(w)]\le F(v)
$$

coordinatewise in cumulative-sum notation. Its expected length is at most $J[(1/6+\epsilon)w+O_{J,\epsilon}(1)]$. Each realization consists of $J$ alternating traversals of a single interval, possibly empty.

*Proof.* Write $h(x)=x(1-x)$ on $[0,1]$, zero elsewhere. This function is 1-Lipschitz. Draw $U$ uniformly on $[0,1]$. Sweep the indices

$$
 I=\{1\le i<v: U\le h(i/w)+\epsilon\}
$$

from left to right, then from right to left, alternating for a total of $J$ sweeps and counting repeated endpoints. This is an interval, and when $U\le\epsilon$ it includes every eligible index. Summing the inclusion probabilities gives the asserted length since $\int_0^1 h(x)\,dx=1/6$.

Write $D_i=F_i(w)-F_i(v)$. Integration of the derivative in the width and $v-w\le J/w$ give, uniformly for $1\le i<v$,

$$
 D_i=\int_w^v\frac2s h(i/s)\,ds
 \le \frac{2J}{w^2}\big(h(i/w)+O_J(1/w^2)\big).
$$

At an interior index in a long sweep the decrement is close to $2/w^2$ per traversal. To see this rigorously, let $L_i^{(t)}$ denote the cumulative decrement from $F_i(w)$ after $t$ traversals. It is nonnegative. Wherever $1\le i\le\lfloor w\rfloor-1$ and $i$ is updated left to right, the exact rule is

$$
 L_i^{(t)}=w^{-2}+\tfrac12(L_{i-1}^{(t)}+L_{i+1}^{(t-1)}).
$$

For the reverse direction interchange the neighbors. Put $B=I\cap[1,\lfloor w\rfloor-1]$. Fix an integer $m\ge1$. At distance at least $tm$ from the complement of $B$ we have

$$
 w^2 L_i^{(t)}\ge b_t,\quad b_0=0,\qquad
 b_t=(1-2^{-m})(2+b_{t-1}).
$$

Indeed, unroll the rule at $m$ consecutive sites in the current sweep. Each previous-sweep neighbor lies at distance at least $(t-1)m$ from the complement, and the leftover term is nonnegative. This argument also covers repeated updates at a reversal, since the two neighbors are read in the stated order.

Take $m$ so large that $b_J\ge 2J(1-\epsilon/2)$ and set $R=Jm+1$. For $R+1\le i\le\lfloor w\rfloor-1-R$, the entire radius-$R$ neighborhood lies in $B$ with probability at least $h(i/w)+\epsilon-R/w$. Thus for large $w$,

$$
 \mathbb E L_i^{(J)}\ge
 \frac{2J}{w^2}(1-\epsilon/2)(h(i/w)+\epsilon/2)\ge D_i.
$$

The last comparison has positive slack uniform in $0\le h\le1/4$.

For every remaining eligible $i$, $D_i=O_{J,\epsilon}(w^{-3})$. With probability at least $\epsilon$ the first sweep is full. Each index through $\lfloor w\rfloor-1$ then loses at least $1/w^2$. Concavity of $F(w)$ propagates at least half the preceding decrement at every further site. There are at most two further sites because $v-w<1$. Hence the expected decrement there is at least $\epsilon/(4w^2)$, sufficient for large $w$. Indices $i\ge v$ need no decrement. This proves the lemma. $\square$

## 3. Two independent halves and proof of Theorem A

Start at a fixed sufficiently large integer $w_0$ depending only on $J,\epsilon$. A fixed finite opening schedule on these $w_0$ wires brings the cumulative sums of $e_1$ below $F(w_0)$. Indeed, repeated full sweeps converge to uniform. The product of a full sweep is a strict Euclidean contraction on the mean-zero subspace, by compactness and equality in each orthogonal projection. The uniform cumulative sums $i/w_0$ are strictly below $F_i(w_0)$ for $0<i<w_0$.

Take $w_k=\sqrt{w_0^2+2Jk}$ for $0\le k\le M=\lfloor(W^2-w_0^2)/(2J)\rfloor$. After the opening, use independent schedules of Lemma 2 for $k=0,\dots,M-1$. Since the maps on cumulative sums are linear and monotone, conditioning on the preceding stages gives componentwise expectation at most $F(w_M)$. Put $K=\lfloor w_M\rfloor=W+O(1)$. The mean of the final probability vector has all cumulative sums at most $F(K)$.

Prepare two independent copies of this half schedule. Use the first in chronological order followed by the second in reverse order. Each gate is self-adjoint. Thus, before any extra insertions, the final first coordinate $X$ equals the inner product of the two half outputs, and

$$
 \mathbb E X=\|\mathbb E p\|_2^2\le\|g(K)\|_2^2\le\frac{4}{3K}.
$$

The inequality follows by summation by parts against the decreasing vector $g(K)+\mathbb E p$, using the cumulative-sum comparison for $g(K)-\mathbb E p$.

The expected raw length is at most

$$
 2J(1/6+\epsilon)\sum_{k<M} w_k+O_{J,\epsilon}(W^2)
 \le (1/9+2\epsilon/3)W^3+O_{J,\epsilon}(W^2),
$$

since $J\sum w_k\le\int_{w_0}^{w_M}s^2\,ds$. The raw length is a sum of independent terms bounded by $JW$ and a fixed opening cost, so its variance is $O_{J,\epsilon}(W^4)$. Chebyshev's inequality shows that a length at most the displayed upper bound plus $W^{5/2}$ occurs with probability $1-o(1)$. As $X\ge0$, some such realization has $X\le (4/3+o(1))/W$, by bounding its conditional expectation.

Between nonempty intervals insert a shortest path of adjacent gate indices. Only the first and last index of each group matter. Within a group erase consecutive repetitions at reversals, which does not change the product. The opening and the end can be chosen at index 1. At most $(2M+O_{J,\epsilon}(1))W$ extra gates suffice. Any consecutive identical gates may again be collapsed. Insertions only decrease cumulative sums, so Lemma 1 now applies with

$$
 r\le (1/9+2\epsilon/3+1/J+o(1))W^3,\qquad
 \delta\le (4/3+o(1))/W .
$$

For any fixed $\eta>0$, choose $\epsilon$ small and $J$ large with $2\epsilon/3+1/J<\eta/2$. For arbitrary large $n$ take $W=\lfloor(n/(1/9+\eta))^{1/3}\rfloor$. There is linear slack $t=n-r$ for padding. It follows that

$$
 \limsup_{n\to\infty}\frac{n^{1/3} f(n)}{2^n}
 \le \tfrac43(1/9+\eta)^{1/3}.
$$

For each fixed $\eta$ the opening and the choices of $J,\epsilon,w_0$ are fixed independently of $n$. Letting $\eta$ decrease to zero proves Theorem A. This argument is existential. No random numerical trial is used as a premise. $\square$

## 4. The limitation of the two-input Boolean condition

Allow any pair of distinct wires at each averaging gate. Start with unit mass at wire 1. Designate one output wire $d$ as distinguished. In the associated Boolean circuit a gate may choose either input bit and copy that bit to both outputs. Starting from the same $e_1$, impose the following condition for **all** choices of the copies.

> Whenever the final vector has any one, its entry at $d$ is one.

An adjacent schedule with $d=1$ satisfies this condition by the prefix property. The condition captures the final implication in the sign argument of Lemma 1. To construct cyclic labels one must also check the graph and determinant hypotheses. It is not assumed necessary for all constructions of a sum-distinct set.

**Lemma 3 (reduction to adjacent averages).** Under this condition, a circuit with $r$ gates can be replaced for purposes of its distinguished probability by an adjacent schedule with at most $r$ gates, whose largest final mass equals the original mass at $d$.

*Proof.* At any cut, let $x$ be any reachable forward Boolean vector, and let $y$ be any Boolean vector obtained by starting with $e_d$ at the output and running the remaining gates in reverse order, also copying either input to both outputs. The forward and reverse choices are independent. There cannot be wires $i,j$ with

$$
 x_i=1,\quad x_j=0,\qquad y_i=0,\quad y_j=1. \tag{1}
$$

Indeed, following the chosen reverse copies from the cut forward to the final time yields two disjoint wire paths, one reaching an ordinary output and one reaching $d$. They cannot encounter the same gate since their reverse bits differ. The forward copies on those paths can therefore keep the respective forward bits unchanged, violating the condition.

If just after a particular gate every attainable reverse vector agrees on its two output wires, delete that gate. This preserves the distinguished probability because the reverse real vector is the mean of reverse Boolean vectors under independent fair choices. It also preserves the Boolean condition. Otherwise a violating forward execution after deletion would yield two disjoint paths through the suffix by tracing its final ordinary one and its distinguished zero back to the cut. Run reverse copying from $e_d$ along these paths. This gives reverse label zero on the path from the ordinary one and reverse label one on the path from the distinguished zero. All other choices can be arbitrary. Since the reverse bits agree on the two gate wires, reinserting the gate can preserve that witness. If one path uses a gate wire, copy its own bit to both. The two paths cannot use both gate wires. This contradicts (1) in the original circuit.

Repeat until no such gate remains. Consider a remaining gate acting on $i,j$. Let $p$ be the real forward masses immediately before it. Suppose $p_i>p_\ell>p_j$ for some third wire $\ell$. Fair random copying has expectation $p$, so some execution has $x_i=1,x_\ell=0$, and some possibly different execution has $x_j=0,x_\ell=1$. Copying the first or second input appropriately produces both strict bit orders between either output of the gate and $\ell$. By (1) every reverse vector there must agree on both outputs and $\ell$. This contradicts the deletion rule. Hence no mass lies strictly between the two input masses.

Sorting after each step now changes the ordered mass vector by at most one adjacent average. For unequal inputs take the last occurrence of the larger value and the first occurrence of the smaller one. For equal inputs no update is required. The distinguished output is a largest mass by taking expectations in the Boolean condition. This proves the reduction. $\square$

**Lemma 4 (energy bound).** For any adjacent schedule of length $r$ started at $e_1$ with final maximum $\delta$, and integer $m\ge1$ with $m\delta<1$,

$$
 r\ge \frac{m(1-m\delta)^4}{4\delta^2}.
$$

*Proof.* Consider the tail moment $B(p)=\sum_i(i-m)_+ p_i$. It starts at zero and finishes at least $(1-m\delta)^2/(2\delta)$, since $\sum_{i>j}p_i\ge(1-j\delta)_+$ and summing this over $j\ge m$ dominates the integral on $[m,\infty)$. Updating the pair $i,i+1$ moves mass $u=(p_i-p_{i+1})/2$ one place to the right, increasing $B$ by $u$ if $i\ge m$ and by zero otherwise.

Use the convex function $\phi(x)=x^2$ up to $1/m$, continued by its tangent line above that point. The sum of $\phi$ on the masses starts at most $2/m$ and never increases. If $i\ge m$, both inputs are at most $1/m$ by sortedness and unit mass. The energy drop is then exactly $2u^2$. Thus for the tail updates $\sum u^2\le 1/m$. Cauchy–Schwarz gives $B^2\le r/m$, as required. $\square$

Taking $m=\lfloor 1/(5\delta)\rfloor$ as $\delta\to0$ gives

$$
 r\delta^3\ge 64/3125-o(1).
$$

**Lemma 5 (weighted energy).** For every such schedule we have the stronger asymptotic estimate

$$
 r\delta^3\ge (1-6\delta)_+^2/24.
$$

*Proof.* Keep $\delta$ fixed at its final value throughout the argument. Put $w(t)=\min(4t^2,1)$ for $t\ge0$. Define a convex function $\psi$ by $\psi(0)=\psi'(0)=0$ and $\psi''(x)=2w(\delta/x)^2$ for $x>0$, with the limiting value at zero. At an update on pair $i,i+1$ write $a=p_i$ for the larger input and $u$ for the mass moved. Ignore zero moves. Set $\lambda=w(\delta/a)$. Since $\psi''$ is at least $2\lambda^2$ throughout the input interval, convexity of $\psi(x)-\lambda^2 x^2$ there shows that the drop in total energy is at least $2\lambda^2 u^2$. Hence, summing over gates,

$$
 \sum \lambda^2u^2 \le \psi(1)/2
 \le \int_0^\infty w(\delta/x)^2\,dx
 =\delta\int_0^\infty w(t)^2t^{-2}\,dt=8\delta/3.
$$

Let $P_i^-,P_i^+$ be prefix sums before and after this update. For every $y\in[P_i^+,P_i^-]$ we have $y\ge P_{i-1}\ge(i-1)a$. Consequently

$$
 \lambda u \ge \int_{P_i^+}^{P_i^-} w((i-1)\delta/y)\,dy.
$$

Every prefix starts at one, decreases only at its own updates and ends at most $i\delta$. Since $W\delta\ge1$, summation and exchange of a finite sum with the integral yield

$$
 \sum\lambda u\ge
 \int_0^1\sum_{i=1}^{\lfloor y/\delta\rfloor} w((i-1)\delta/y)\,dy .
$$

The endpoint $y=1$ can be ignored. Write $h=\delta/y$ and $N=\lfloor1/h\rfloor$. The right sums on intervals $[(k-1)h,kh]$, $1\le k\le N-1$, use the samples in the inner sum since $w(0)=0$. They bound the integral up to $(N-1)h$ from above. The remaining interval has length less than $2h$ and $w\le1$. Thus, also trivially when $N=0$,

$$
 \sum_{k=0}^{N-1} w(kh)
 \ge h^{-1}\int_0^1 w(t)\,dt-2.
$$

Thus $\sum\lambda u\ge 1/(3\delta)-2$. Cauchy–Schwarz and the energy estimate give the claimed inequality. $\square$

In particular $r\delta^3\ge 1/24-o(1)$ as $\delta\to0$. Together with Lemma 3 and the schedule in Section 3 this proves Theorem B for the distinguished probability. In particular, the infimum of this probability using at most $r$ gates has order $r^{-1/3}$. The integer construction uses the specific normalization and padding of Section 1.

**Relation to the earlier reflected layers.** With $w$ gates per half-open row and the final gate appended, the index sequence is $1,2,\dots,w,w+1,w,\dots,2,1,\dots$ with successive turns at $1$ and $w+1$. The reflected edge from position $j$ goes to position $w-j$ of the next row, the next use of the wire left behind at that gate. The last unused outputs return to the source except the distinguished output. This gives the reflected-layer graph for an even number of rows.

The estimates do not exclude a better exponent for different circuits or for constructions unrelated to graphs. In particular, no conclusion about the optimal order of $f(n)$ follows from Theorem B.
