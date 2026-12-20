# A one-coordinate comparison for rounded flows

**Research draft · AI-assisted · Unrefereed · Priority unconfirmed**

This note addresses the unrestricted forward indegree question in Section 4 of [A collision criterion and a Catalan classification](Classification.md). It concerns the graph construction there. The lower bound is **not** asserted for general integer sets with distinct subset sums.

## 1. A deterministic comparison principle

Consider a finite tree of executions, with $r$ steps along every branch. A node carries a nonnegative integer $T$ and a real number $Y$. At each step the node either keeps both quantities unchanged, or has two children

$$
 (T-1,Y-c_t),\qquad (T+1,Y+c_t).
$$

The number $c_t$ is fixed by the step, independently of the history. Different nodes at the same step may have different choices of whether to split. Suppose at every leaf

$$
 Y\ge {\bf1}_{T>0}.
$$

Write $H_j$ for replacing coordinates $j,j+1$ of an infinite list by two copies of their mean, with coordinates starting at 1.

**Lemma 1.** There is a sequence of at most $r$ adjacent averages, started at $(1,0,\ldots)$, whose final decreasing probability list $p$ satisfies

$$
 Y_{\rm root}\ge \sum_{j=1}^{T_{\rm root}}p_j.
$$

*Proof.* Work backwards. A bound at a level is a nondecreasing concave sequence $F(k)$ on the nonnegative integers, with $F(0)=0$ and $F(k)=1$ eventually, such that $Y\ge F(T)$ at all nodes there. At the leaves use $F(k)={\bf1}_{k>0}$. Write $p_i=F(i)-F(i-1)$.

At a parent with $T=k\ge1$ a split implies

$$
 Y\ge\max\{F(k-1)+c_t,\ F(k+1)-c_t\}. \tag{1}
$$

This is at least $F(k)$ unless

$$
 p_{k+1}<c_t<p_k.
$$

There is at most one such index $k$ because the slopes are decreasing. If there is no such index, keep $F$. Otherwise lower just this coordinate to $(F(k-1)+F(k+1))/2$, which is at most the maximum in (1). This also works at a parent that did not split since the bound only decreased. At zero no split is allowed. The slope list has undergone precisely the adjacent average $H_k$, preserving all required properties. Induction to the root proves the claim. $\square$

The fixed value of $c_t$ across histories is crucial. The comparison does not require a prescribed walk of adjacent gate **indices**. It concerns averages of adjacent **coordinates**.

## 2. Application to every valid ordered graph

Use vertices $0,\ldots,r-1$, with source $0$ and last vertex $d=r-1$. Each $i<d$ has one edge to $i+1$ and one extra edge to $h_i\ge i+2$ or back to the source. At $d$ one output returns to the source and one is killed. A return stops that branch. Let $E$ be the adjacency matrix excluding the killed slot, $M=2I-E$, $q=\det M$, $c=\operatorname{adj}(M)e_0$. Validity means that $c$ modulo $q$ distinguishes distinct subsets of the same size. Write $\delta=q/2^r$, the probability of death when output slots are chosen uniformly. This identity follows by taking the Schur complement at the source in $I-E/2$, whose complementary block is unit upper triangular.

**Theorem 2.** With no bound on the number of forward inputs, every valid ordered graph has

$$
 \delta\ge \inf_{m\le r,\;j_1,\ldots,j_m\ge1}
 (H_{j_m}\cdots H_{j_1}e_1)_1,\qquad
 r\delta^3\ge\frac{(1-6\delta)_+^2}{24}. \tag{2}
$$

*Proof.* Start with one integer unit to be processed at the source. At every vertex with total input $s$ write the same integer, either $\lfloor s/2\rfloor$ or $\lceil s/2\rceil$, on both outputs. Include all returns and killed mass in the running total $T$ but never process them again. A processed input is removed from the total. Thus a step changes $T$ by zero for even $s$ and by either $-1$ or $+1$ for odd $s$.

We recall why validity implies that a nonzero final total forces a positive killed output. Suppose instead the killed output is zero and the return sum $R$ is positive. Lexicographically minimize $(R,\sum_i z_i)$ over such executions, where $z_i$ is the common output at vertex $i$. Necessarily $z_0=1$. If $R>2$ then some odd input after the first vertex was rounded up. Round the last such input down. This loses two units in total. At each later vertex with old input $s$ and incoming loss $u$ use the smaller of the old output $\lfloor s/2\rfloor$ and $\lceil (s-u)/2\rceil$. This is a legal choice and loses at most $\lfloor u/2\rfloor$ per output. The final loss is at most two, so the return stays positive and the killed output stays zero. This contradicts minimality. Thus $1\le R\le2$. But then $zM$ is a nonzero row in $\{-1,0,1\}^r$, including the first entry $2-R$. Its sum is $z_d=0$ and $(zM)c=qz_0$, a forbidden collision.

For each vertex $i$ compute its probability $a_i$ of eventual death before return in the real splitting process, by backward induction. Value every pending unit by the probability at its destination, every return by zero and each killed unit by one. Write $Y$ for their total value. The two destination values at vertex $i$ sum to $2a_i$, including terminal slots. Processing input $s$ gives exactly

$$
 \Delta Y=(2z_i-s)a_i=a_i\Delta T.
$$

In particular the coefficient is independent of the incoming amount and of the execution. Initially $(T,Y)=(1,\delta)$ and finally $Y$ is the integer killed output. We just proved the terminal condition of Lemma 1. Its conclusion gives the first inequality of (2). For the second use Lemma 3 below with the first entry $u\le\delta$ of the comparison list and $m\le r$. Then $r\delta^3\ge m u^3\ge(1-6u)_+^2/24\ge(1-6\delta)_+^2/24$. $\square$

**Consequence.** Along any sequence of valid ordered graphs with $r\to\infty$,

$$
 \liminf r^{1/3}q/2^r\ge24^{-1/3}.
$$

Suppose a padding scheme adds $t$ digits to give $n=r+t$ integers and the largest of them is at least $2^t q$. Dividing by $2^n$ leaves a ratio of at least $q/2^r$. Since $r\le n$, the bound above rules out $o(2^n/n^{1/3})$ for such a scheme. Other representations of the residues remain outside this conclusion.

## 3. Energy estimate and an extension to larger jumps

We give a proof of the energy estimate to make (2) independent of any asymptotic argument. It is convenient to include a block version.

**Lemma 3.** Start with unit mass at the first position of a list. Replace a consecutive block of at most $L$ positions by its mean at each of $m$ steps, where $L\ge2$. Let $u$ be the final maximum. Then

$$
 m u^3 \ge \frac{(1-3Lu)_+^2}{4L(L^2-1)}. \tag{3}
$$

In particular $L=2$ gives the denominator 24 required in (2).

*Proof.* Each list remains decreasing. View it as a step density $p$ on $[0,\infty)$, placing its $j$-th mass uniformly on $[j-1,j]$. Write $P$ for its cumulative mass. For a block of length $l$ write $\mu$ for the integral of the decrease in $P$. This decrease is nonnegative, since the update replaces a concave graph by a chord. Equivalently $\mu$ is the increase in first moment. If the block entries are $x_i$ and their mean is $\bar x$, then

$$
 \mu^2=\left(\sum_{i=1}^l(i-(l+1)/2)(x_i-\bar x)\right)^2
 \le \frac{L(L^2-1)}{12}\sum_i (x_i-\bar x)^2.
$$

The last sum is the drop of the sum of squares. Let $w(t)=\min(4t^2,1)$, $\psi(0)=\psi'(0)=0$ and $\psi''(x)=2w(u/x)^2$ for $x>0$. Ignore unchanged steps. For a block with largest input $X$ put $\lambda=w(u/X)$. Convexity of $\psi(x)-\lambda^2x^2$ on $[0,X]$ implies that the drop of $\int\psi(p)$ is at least $\lambda^2\sum_i(x_i-\bar x)^2$. The initial energy is at most $2\int_0^\infty w(u/x)^2\,dx=16u/3$. Hence

$$
 \sum\lambda^2\mu^2\le \frac49 L(L^2-1)u .
$$

If a block starts at distance $s_0$ from zero and $y$ is between the two cumulative graphs at location $s$ in the block, then $y\ge s_0X$, so $w(u(s-L)_+/y)\le\lambda$ for $y>0$. Integrating over the areas swept out by the decreasing cumulative graphs gives

$$
 \sum\lambda\mu\ge
 \int_0^1\int_0^{y/u}w(u(s-L)_+/y)\,ds\,dy
 \ge\frac1{3u}-L.
$$

Indeed the initial cumulative mass is one for $s\ge L$ and the final cumulative mass is at most $us$. The integrand vanishes for $s\le L$. The shift by $L$ costs at most $L$ because $w\le1$, and $\int_0^1 w(t)\,dt=2/3$. Cauchy–Schwarz gives (3). $\square$

**Larger jumps.** Suppose at each split the changes in $T$ are $-a$ and $b-a$ for some $1\le a<b$, with $\Delta Y=c_t\Delta T$ as before. The remainder $a$ may depend on the history. In this case Lemma 1 holds with one block average of length at most $2b-2$ per step.

In fact, a strict loss at $k$ requires both $F(k-a)+a c_t<F(k)$ and $F(k+b-a)-(b-a)c_t<F(k)$. Thus $p_{k-a+1}>c_t>p_{k+b-a}$. If any strict loss is possible, let $j$ be the last index with $p_j>c_t$. Every affected interval $[k-a,k+b-a]$ then lies in

$$
 [\max(0,j-b+1),\ j+b-1].
$$

On each affected interval, at the point $k$, the maximum of the two bounds is at least the chord of $F$ there, by taking weights $(b-a)/b$ and $a/b$. The chord on the displayed larger interval lies below each of the shorter chords by concavity. Replacing by this one chord preserves the lower bound at all parents. This is precisely the asserted block average. Unchanged levels require no averaging.

For fixed radix $b$, the [weighted rounding criterion](Classification.md#appendix-a-weighted-graphs) supplies the same leaf condition for valid graphs. The running total now counts edge weights, so the jumps are as above with $a=s\bmod b$ when this is nonzero. The destination probabilities sum with weights to $b$ times the value at the current vertex. Thus the comparison and (3) apply with $L=2b-2$ and $u\le q/b^r$. This again rules out an improved power for fixed $b$ at any forward indegree. No bound uniform in a growing radix is claimed.

## Appendix A. Two-input averaging circuits

Fix a finite set of wires. Each gate replaces the two masses on any pair of distinct wires by their average. Start with unit mass at wire 1. Designate one output wire $d$ as distinguished. In the associated Boolean circuit a gate may choose either input bit and copy that bit to both outputs. Starting from the same $e_1$, impose the following condition for **all** choices of the copies.

> Whenever the final vector has any one, its entry at $d$ is one.

When all gates act on adjacent wires and $d=1$, the condition holds because the ones always form a prefix. The next argument applies even when the gates connect nonadjacent wires.

**Reduction to adjacent averages.** Under this condition, a circuit with $r$ gates can be replaced for purposes of its distinguished probability by an adjacent schedule with at most $r$ gates, whose largest final mass equals the original mass at $d$.

*Proof.* At any cut, let $x$ be any reachable forward Boolean vector, and let $y$ be any Boolean vector obtained by starting with $e_d$ at the output and running the remaining gates in reverse order, also copying either input to both outputs. The forward and reverse choices are independent. There cannot be wires $i,j$ with

$$
 x_i=1,\quad x_j=0,\qquad y_i=0,\quad y_j=1. \tag{A.1}
$$

Indeed, following the chosen reverse copies from the cut forward to the final time yields two disjoint wire paths, one reaching an ordinary output and one reaching $d$. They cannot encounter the same gate since their reverse bits differ. The forward copies on those paths can therefore keep the respective forward bits unchanged, violating the condition.

If just after a particular gate every attainable reverse vector agrees on its two output wires, delete that gate. This preserves the distinguished probability because the reverse real vector is the mean of reverse Boolean vectors under independent fair choices. It also preserves the Boolean condition. Otherwise a violating forward execution after deletion would yield two disjoint paths through the suffix by tracing its final ordinary one and its distinguished zero back to the cut. Run reverse copying from $e_d$ along these paths. This gives reverse label zero on the path from the ordinary one and reverse label one on the path from the distinguished zero. All other choices can be arbitrary. Since the reverse bits agree on the two gate wires, reinserting the gate can preserve that witness. If one path uses a gate wire, copy its own bit to both. The two paths cannot use both gate wires. This contradicts (A.1) in the original circuit.

Repeat until no such gate remains. Consider a remaining gate acting on $i,j$. Let $p$ be the real forward masses immediately before it. Suppose $p_i>p_\ell>p_j$ for some third wire $\ell$. Fair random copying has expectation $p$, so some execution has $x_i=1,x_\ell=0$, and some possibly different execution has $x_j=0,x_\ell=1$. Copying the first or second input appropriately produces both strict bit orders between either output of the gate and $\ell$. By (A.1) every reverse vector there must agree on both outputs and $\ell$. This contradicts the deletion rule. Hence no mass lies strictly between the two input masses.

Sorting after each step now changes the ordered mass vector by at most one adjacent average. For unequal inputs take the last occurrence of the larger value and the first occurrence of the smaller one. For equal inputs no update is required. The distinguished output is a largest mass by taking expectations in the Boolean condition. This proves the reduction. $\square$

**An elementary energy bound.** For any adjacent schedule of length $r$ started at $e_1$ with final maximum $\delta$, and integer $m\ge1$ with $m\delta<1$,

$$
 r\ge \frac{m(1-m\delta)^4}{4\delta^2}.
$$

*Proof.* Consider the tail moment $B(p)=\sum_i(i-m)_+ p_i$. It starts at zero and finishes at least $(1-m\delta)^2/(2\delta)$, since $\sum_{i>j}p_i\ge(1-j\delta)_+$ and summing this over $j\ge m$ dominates the integral on $[m,\infty)$. Updating the pair $i,i+1$ moves mass $u=(p_i-p_{i+1})/2$ one place to the right, increasing $B$ by $u$ if $i\ge m$ and by zero otherwise.

Use the convex function $\phi(x)=x^2$ up to $1/m$, continued by its tangent line above that point. The sum of $\phi$ on the masses starts at most $2/m$ and never increases. If $i\ge m$, both inputs are at most $1/m$ by sortedness and unit mass. The energy drop is then exactly $2u^2$. Thus for the tail updates $\sum u^2\le 1/m$. Cauchy–Schwarz gives $B^2\le r/m$, as required. $\square$

Taking $m=\lfloor 1/(5\delta)\rfloor$ as $\delta\to0$ gives

$$
 r\delta^3\ge 64/3125-o(1).
$$

**Consequence.** Write $\delta$ for the final mass on the distinguished wire of an $r$-gate circuit satisfying the Boolean condition. The reduction above followed by Lemma 3 of Section 3 with $L=2$ gives the stronger bound

$$
 r\delta^3\ge (1-6\delta)_+^2/24 .
$$

The condition is essential to the reduction. This estimate concerns the designated wire of the specified circuits and imposes no lower bound on arbitrary sets of integers. See [the finite circuit checks](check_circuits.py).
