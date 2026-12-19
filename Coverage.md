# Complete adjacent differences and an obstruction to block products

**Research draft · AI-assisted · Unrefereed · Priority unconfirmed**

Use the ordered binary graphs in [the classification note](https://github.com/holy-liu/distinct-subset-sums/blob/3a8b2c624337c159557b40042f93c0ad8fdee720/Classification.md). The following property holds even for graphs with arbitrarily many forward inputs and **does not require validity**.

## 1. Complete differences

Take $r\ge2$, vertices $0,\ldots,d=r-1$, a consecutive edge $i\to i+1$ for $i<d$, and one extra edge at each such vertex to $h_i\ge i+2$ or back to 0. At $d$ one slot returns to 0 and one is killed. As usual $E$ counts edges, $M=2I-E$, $q=\det M$ and $c=\operatorname{adj}(M)e_0$. In particular $q$ is odd, $c_0=2^{r-1}$, $c_d=2^{r-2}$ and $Mc=qe_0$. Thus $c_0-c_d$ is invertible modulo $q$ for $q>1$.

**Theorem 1.** The $2^{r-1}$ subset sums of

$$
 c_0-c_1,\ c_1-c_2,\ \ldots,\ c_{d-1}-c_d
$$

cover the full cyclic group modulo $q$. More precisely, given any integer row $x$ with sum zero there is an integral row $z$ with $z_d=0$ such that $p=x+zM$ has all its prefix sums in $\{0,1\}$.

*Proof.* Write $A_{-1}=0$ and seek $A_i=\sum_{j=0}^i p_j$ for $0\le i\le d$, with $A_d=0$. Write $C_i=1-A_i$. At first treat the total returning input at vertex zero as an independent integer $R$, possibly negative. In order of increasing $i$ compute the following integers, with the sum over extra forward edges only.

$$
\begin{aligned}
 \xi_0 &= R+1-x_0,\\
 \xi_i &= z_{i-1}+C_{i-1}+
           \sum_{j<i:\,h_j=i}z_j-x_i\qquad(1\le i\le d),\\
 z_i&=\lfloor \xi_i/2\rfloor,\qquad C_i=\xi_i-2z_i,\qquad A_i=1-C_i.
\end{aligned}
$$

Here a returning extra edge has no positive target. With $R$ substituted for the returning sum at vertex zero, the equations give $p_i=A_i-A_{i-1}$ everywhere. We will make the substitution exact.

As $R$ increases by one, $\xi_d$ either stays fixed or increases by one. Indeed, at vertex $i<d$ the two quantities sent onward are

$$
 z_i+C_i=\lceil\xi_i/2\rceil\quad\text{on the consecutive edge},\qquad
 z_i=\lfloor\xi_i/2\rfloor\quad\text{on the extra edge}.
$$

An increment of one changes exactly one of them by one. They go to different destinations. A change reaching a return is stopped, not sent back into the recursion. By induction the unique increment either reaches $d$ or leaves by a return. This argument also holds for negative input integers.

Moreover $\xi_d=\gamma R+O_x(1)$ with $\gamma>0$. Both floor and ceiling equal half the argument up to a bounded error. Propagation along the fixed acyclic forward graph gives nonnegative leading coefficients, with the consecutive path contributing $2^{-d}$. Thus $\xi_d$ takes every integer value. Choose $R$ with $\xi_d=1$. Then $z_d=0$, $C_d=1$ and $A_d=0$.

Let $R'$ be the actual sum of $z_i$ on returning edges, including the last return. The true row $x+zM$ differs from the provisional row only at zero by $R-R'$. Its sum is zero since $\sum_i x_i=z_d=0$ and $M\mathbf1=e_d$. The provisional row also sums to zero, so $R=R'$.

Finally $pc\equiv xc\pmod q$ and summation by parts gives

$$
 pc=\sum_{i=0}^{d-1} A_i(c_i-c_{i+1}).
$$

Every residue is attained by $xc$ with $\sum x_i=0$ by choosing $x=k(e_0-e_d)^{\mathsf T}$ and using $c_0-c_d$. The case $q=1$ is automatic. $\square$

**Corollary 2.** For each $t\in\{-1,0,1\}$ and residue $v$ there is a row $p\in\{-1,0,1\}^r$ with $\sum p_i=t$ and $pc\equiv v\bmod q$.

For $t=0$ use Theorem 1. For $t=1$ use it for $v-c_d$ and add one to the last coordinate. This is permitted since before the addition $p_d=-A_{d-1}\in\{0,-1\}$. Negate for $t=-1$. The same conclusion holds for any translation or invertible scalar multiple of the labels, and under any permutation.

## 2. Failure of a mixed-radix block product

**Theorem 3.** Take two such graphs, with moduli $q_1,q_2$ and labels $c^{(1)},c^{(2)}$. For arbitrary integer lifts $u_i\equiv c^{(1)}_i\bmod q_1$, the list

$$
 (u_i)_i,\qquad (q_1 c^{(2)}_j)_j \pmod {q_1q_2}
$$

always has an equal-size subset collision. This holds even if both factors are individually valid.

*Proof.* Corollary 2 gives a signed row $p$ of sum one with $p u=Kq_1$ for an integer $K$. In the second factor take a signed row $s$ of sum minus one with $s c^{(2)}\equiv-K\bmod q_2$. The concatenated row is nonzero, balanced and has signed label sum zero modulo $q_1q_2$. Its positive and negative supports are the desired distinct subsets. $\square$

The same argument rules out a longer chain containing such a product as its last two blocks, since earlier coefficients may be zero. In a direct product of two groups with each factor supported only in its own coordinate, simply take the two opposite imbalances at residue zero. The argument leaves open embeddings with both blocks mixed across coordinates, unrelated labels, and other integer constructions. No general lower bound for the unrestricted subset-sum problem follows.

## 3. Internal cycles and arbitrary moduli

The coverage result has a stronger form. Let $c_0,\ldots,c_d$ be residues modulo any $q$, whose differences generate the group. Suppose there is an ordering such that for $0\le i<d$,

$$
 2c_i\equiv c_{i+1}+c_{h_i}\pmod q
$$

for some $h_i\in\{0,\ldots,d\}$. Here the extra edges can point backwards and $c_d$ satisfies no equation. Then Theorem 1's coverage conclusion and Corollary 2 still hold. Consequently Theorem 3 still applies to such factors.

*Proof.* For a target residue choose a balanced integral row $x$ giving that residue. We seek integers $\xi_i$ for $i<d$. From a trial vector $\xi$ send $\lceil\xi_i/2\rceil$ to $i+1$ and $\lfloor\xi_i/2\rfloor$ to $h_i$. Ignore deliveries to $d$ for now. Define $T(\xi)_j$ at $j<d$ to be the total received plus $\mathbf1_{j=0}-x_j$. This is a monotone map on integer vectors, even when inputs are negative.

To obtain a fixed point, let $P$ be the transition matrix on vertices before $d$ using equal splitting and deleting deliveries to $d$. There is probability at least $2^{-d}$ of leaving within $d$ steps along consecutive edges from any vertex. Thus $\|P^d\|_\infty\le1-2^{-d}$ and $v=(I-P^{\mathsf T})^{-1}\mathbf1$ exists, has rational entries and satisfies $v\ge\mathbf1$. The difference $T(\xi)-P^{\mathsf T}\xi$ is bounded in every coordinate by a constant independent of $\xi$, because each outgoing rounding error has magnitude at most $1/2$. Choose a sufficiently large positive integer $K$ clearing all denominators of $v$ and exceeding this bound. We have

$$
 T(-Kv)\ge-Kv,\qquad T(Kv)\le Kv.
$$

Iterate from $-Kv$. Monotonicity gives a nondecreasing sequence bounded above by $Kv$, so it stabilizes at an integer fixed point.

Write $z_i=\lfloor\xi_i/2\rfloor$ and $C_i=\xi_i-2z_i$. The total sent by each vertex is exactly $\xi_i$, so the total received at $d$ equals $\sum_{i<d}(\mathbf1_{i=0}-x_i)=1+x_d$. In the row $x$ add $z_i(2e_i-e_{i+1}-e_{h_i})$ for every $i<d$, writing $e_i$ here for the standard row. This preserves the residue by the midpoint equations. At $i<d$ the new entry is $C_{i-1}-C_i$ with $C_{-1}=1$, since the incoming consecutive edge carries an extra $C_{i-1}$ and the extra edges carry no correction. At $d$ it is $C_{d-1}-1$. Thus all prefix sums are zero or one and the total is zero. Summation by parts finishes the proof. $\square$

In particular, internal cycles do not by themselves evade the product obstruction. The comparison inequality in [the rounded-flow note](Barrier.md) is a separate argument and has not been proved here for cyclic systems.
