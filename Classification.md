# A collision criterion and a Catalan classification for distinct subset sums

**Follow-up research draft** · AI-assisted · Not refereed or formally verified

The starting point is [Boris Alexeev's modular construction](https://github.com/plby/lean-proofs/blob/8822f7ddef30fadbd92e1c6ab4ed897af356af5e/pdf/Erdos1b.pdf). We give a converse to the Boolean implication in a graph model and identify exactly which graphs in a subclass work. We make no claim of priority.

## 1. Ordered graphs and labels

Fix $r\ge2$ and vertices $0,\ldots,r-1$ in chronological order. Let $a=0$ and $d=r-1$. For each $i<d$ include the edge $i\to i+1$ and one extra edge. Its target $h_i$ is either a vertex at least $i+2$ or a return to $a$. At $d$ one edge returns to $a$ and one output is killed. The killed output is not an edge. A return from $a$ to itself is allowed. An input is **forward** if it is not a return. The indegree bound used in Section 3 concerns only forward inputs.

Write $E$ for the edge matrix with sources in rows and $M=2I-E$. Put

$$
q=\det M,\qquad c=\operatorname{adj}(M)e_a.
$$

Start with mass one at $a$, add all forward inputs at each later vertex, and split the available mass equally between its two outputs. Stop a mass as soon as it returns or is killed. Let $\delta$ be the killed mass. Then

$$
q=2^r\delta>0,\qquad q\text{ is odd},\qquad c_a=2^{r-1}.
$$

Indeed, deleting row and column $a$ in $I-E/2$ gives a unit upper triangular matrix. The inverse sums the weights of all forward paths in the deleted graph. The Schur complement is one minus the first-return probability, hence $\delta$. Modulo two, only the unique cycle cover can contribute to the determinant, since every cycle meets $a$ and a full cycle must visit the vertices in order. Deleting row and column $a$ in $M$ gives the stated cofactor.

Call the graph **valid** if the entries of $c$ modulo $q$ have distinct sums on distinct subsets of equal size. Here the subsets are subsets of the vertex set. The homomorphism $p\mapsto pc\bmod q$ on integral rows is onto by the cofactor formula. Its kernel contains the row lattice of $M$ and both have index $q$, so they coincide. Consequently invalidity is equivalent to the existence of a nonzero integral row $z$ such that

$$
z_d=0,\qquad \lvert (zM)_j\rvert\le1\quad(0\le j<r).
\tag{1}
$$

In fact the sum of entries of $zM$ is $z_d$, and any nonzero balanced row with entries in $\{-1,0,1\}$ is the difference of two equal-size subset indicators. Invertibility excludes the zero difference.

## 2. The exact rounding criterion, without an indegree bound

In a second process, start with one integer unit at $a$. At vertex $i$ with incoming sum $s_i$ choose either $\lfloor s_i/2\rfloor$ or $\lceil s_i/2\rceil$ as $z_i$ and write that same number on each output. Use $s_a=1$ and ignore the returns when computing the inputs. Let $R$ be the sum on returning edges, counted with multiplicities. The killed output is $z_d$.

**Theorem 1.** The graph is valid if and only if every rounding process with $z_d=0$ has $R=0$. Moreover, whenever this implication fails, there is a failing process with $z_a=1$ and $1\le R\le2$.

*From a collision to a process.* Take a solution of (1). Every strictly positive coordinate has a strictly positive predecessor, since otherwise its coordinate in $zM$ is at least two. The same holds for the negative sign. Each nonempty sign class therefore contains a cycle through $a$. Changing sign if necessary, we may assume $z\ge0$ and $z_a\ge1$. At each $i>0$, the constraints say exactly that $z_i$ is an allowed rounding of half the incoming sum. At $a$, $|2z_a-R|\le1$ forces a positive return.

To normalize, choose $z'_a=1$ and successively set

$$
z'_i=\min\{z_i,\lceil s'_i/2\rceil\}.
$$

Inductively $s'_i\le s_i$, so $z_i\ge\lfloor s'_i/2\rfloor$. These are allowed choices, and they preserve the positive support. Indeed any positive $z_i$ has a positive forward predecessor for $i>0$, and that predecessor stays positive. Hence $z'_d=0$ and the return sum stays positive.

*From a process to a collision.* Among failing processes choose one with minimum $R>0$, breaking ties by minimizing $\sum_i z_i$. Necessarily $z_a=1$, since rounding zero can only give zero. If every later odd input is rounded down, total mass after the first split can never increase and $R\le2$.

Otherwise take the **last** odd input after $a$ that was rounded up. Round it down instead, losing one unit on each of its outputs. At every later vertex keep the old output if allowed, or use the largest permitted value below it. More precisely, if the old input was $s$ and the incoming loss is $b$, the old value was $\lfloor s/2\rfloor$. The new value is

$$
\min\{\lfloor s/2\rfloor,\lceil(s-b)/2\rceil\}.
$$

The loss on each output is at most $\lfloor b/2\rfloor$. Thus the total loss on returning and killed slots is at most two. The killed output remains zero.

The changed execution strictly decreases $\sum_i z_i$. Therefore $R>2$ is impossible, since after the change the return would still be positive, contradicting one of the two minimality conditions.

Finally a failing process with $1\le R\le2$ has $|2z_a-R|\le1$. All other columns satisfy (1) by construction. This gives a collision. $\square$

The argument applies to an arbitrary number of forward inputs. In particular it proves that testing for collisions only requires considering executions started from one unit, without any a priori upper bound on the size of the lattice witness.

## 3. Classification when all forward indegrees are at most two

**Theorem 2.** Suppose every vertex has at most two forward inputs. The valid graphs on $r$ ordered vertices are in bijection with nonnegative walks of length $r-1$ from zero back to zero, with steps $\pm1$. In particular their number is zero for even $r$ and

$$
\frac{1}{k+1}\binom{2k}{k}\quad\text{for }r=2k+1.
$$

*Proof.* Complete any missing inputs with fresh zero wires, except that the first gate uses a one and a zero. Regard returns and the killed output as separate terminal wires. Each vertex consumes two wires and produces two. Equivalently put all spare zeros at the beginning. By the indegree hypothesis every rounded value stays in $\{0,1\}$ and the rounding rule exactly copies either input bit to both outputs. By Theorem 1, validity means that any nonzero final Boolean output has a one at the killed wire.

**Separation of two outgoing wires.** At any vertex, the two outputs can be followed along disjoint paths to two different kinds of terminal, a return and the killed slot. If the vertex is $d$ this is immediate. Otherwise, if one output is a return, follow the consecutive edges from the other to $d$. In all remaining cases the next two targets are distinct. Advance the path whose next target is earlier. At that vertex at most one of the two available edges leads to the stationary target. Choose the other. This either produces a return or strictly increases the earlier target while keeping the targets distinct. After a return, the other path can reach $d$ by consecutive edges. The paths share no later vertex, since processed vertices are always earlier than both remaining targets.

**An order constraint at a cut.** At a cut take any reachable bit vector $x$. Independently start from one at the killed slot and zeros at the returns, and run the suffix backwards, copying either bit to both wires at each reversed gate. Denote any vector so obtained at the cut by $y$. For a valid graph one cannot have

$$
 x_i=1,\quad x_j=0,\qquad y_i=0,\quad y_j=1.
\tag{2}
$$

Following the reverse choices forwards from $i,j$ gives two paths to a return and the killed slot respectively. They cannot meet at a gate because their reverse labels differ. On these paths the suffix can copy their forward bits, contradicting validity. Conversely the two disjoint paths in the preceding paragraph let us assign **different reverse labels to the two outputs of each gate** by propagating the terminal labels backwards along the paths. Their orientation is immaterial.

**Consecutive ranks.** In the numerical process let $p$ be the list of current wire masses. Under independent fair Boolean choices the expected bits are $p$, by linearity. Suppose some gate consumes $p_i>p_j$ and there is a third wire with $p_i>p_\ell>p_j$. Just before the gate the strict inequalities imply that some Boolean execution has $x_i=1,x_\ell=0$ and some execution has $x_j=0,x_\ell=1$. By choosing the respective input at this gate, either output can therefore have both strict bit orders relative to $\ell$ across the two executions. By (2), just after the gate every reverse labeling must agree on both outputs and $\ell$. This contradicts separation. The numerical inputs can thus be placed at consecutive ranks of the descending mass list.

After the first step the only tie among positive masses is the pair just written. This remains true inductively. The next gate consumes precisely one of that pair via the consecutive edge. Its second input is a different positive mass or a fresh zero. Their strict average coincides with no preexisting value since no mass lies strictly between them. Thus the new pair is again the only positive tie.

Number the sorted positions starting at one. Let $j_t$ be the smaller of the two ranks averaged at vertex $t$. Then $j_0=1$. When averaging a tied value with the next higher distinct value use the higher-ranked member of the tie, and when averaging it with the next lower value use the lower-ranked member. These choices are forced by adjacency. In the case of a zero take the first zero. Hence $|j_{t+1}-j_t|=1$. At the end the killed mass is maximal by taking expectations in the Boolean implication, so $j_d=1$. The claimed walk is $j_t-1$.

**Reconstruction and converse.** From any such walk use the adjacent gates at indices $j_t$, with enough spare wires. Link each output to the next gate that uses its position, or to a return when there is no next use, except for the final first position which is killed. Consecutive gates share exactly one position, hence give the required consecutive edges. The other edge cannot go to the consecutive vertex. The Boolean ones stay a prefix, proving validity by Theorem 1.

These constructions are inverse. In the sorted description the two tied wires always come from the same preceding vertex, so interchanging them has no effect on the graph. Unused zero wires have no producing vertex. Every other positive wire has a unique rank and retains its position until used, since an adjacent update replaces just its two positions. Thus the reconstructed edges recover the original graph, including which unused outputs return. Conversely the adjacent schedule stays sorted throughout, so the rank rule recovers its indices. Counting the walks by reflection gives the formula. $\square$

**Corollary 3.** For every valid graph in Theorem 2,

$$
 r(q/2^r)^3 \ge \frac{(1-6q/2^r)_+^2}{24}.
$$

Apply [Lemma 3 of the rounded-flow note](Barrier.md) with $L=2$ to the recovered adjacent schedule. Its maximum mass is the killed mass $q/2^r$. This rules out $q=o(2^r/r^{1/3})$ for this family.

## 4. Boundary of the result

With $r=4$ take $h=(3,3,-1)$ where $-1$ denotes return. The last vertex has three forward inputs. Now $q=7$ by propagation of the mass. Direct substitution into $Mc=7e_0$ gives $c_3=4$, $c_2=6$, $c_1=5$ and $c_0=8$. Thus the residues in order are $(1,5,6,4)$. The six pair sums modulo seven are all distinct, and the singleton and triple checks follow from distinctness and complements. This graph is valid although no walk of length three can end at its starting height. Consequently Theorem 2 cannot directly remove the forward indegree restriction.

Theorem 1 still applies. [The rounded-flow argument](Barrier.md) gives $q\gg 2^r/r^{1/3}$ for all valid graphs of Section 1 without a bound on forward indegrees.

## 5. Finite checks

Run `python graphs.py 11 10` in Python 3.10 or later with assertions enabled. The script compares the exact sets of walk graphs and valid graphs with forward indegree at most two through $r=11$. Through $r=10$ it also checks Theorem 1 by computing the labels and testing subsets independently of the rounding predicate. The parameters are separate because the latter test is more expensive. All arithmetic is integral. The printed witnesses minimize $q$ among the enumerated valid graphs at that size. Empty families print `None`. These checks support reproducibility and are not used in the proofs.

## Appendix A. Weighted graphs

Fix an integer $b\ge2$. In Section 1 give weight one to each consecutive edge and to the killed slot, and weight $b-1$ to every extra edge and the final return. Write $E$ for the weighted adjacency matrix, $M=bI-E$, $q=\det M$ and $c=\operatorname{adj}(M)e_0$. Split mass in proportion to the output weights, stopping on returns and at the killed slot. Denote the killed mass by $\delta$.

Deleting the first row and column of $I-E/b$ leaves a unit upper triangular matrix. Its inverse sums forward path weights, so the Schur complement gives $q=b^r\delta>0$. Only the consecutive path followed by the final return can cover all vertices by cycles. Thus $q$ is coprime to $b$, and the first cofactor $c_0=b^{r-1}$ generates the residues modulo $q$.

Call the graph valid if $x\mapsto xc\bmod q$ is injective on digit vectors in $\{0,\ldots,b-1\}^r$ at every fixed digit sum. The row lattice of $M$ lies in the kernel of the residue map and both have index $q$. Differences of vectors with equal digit sums are precisely the balanced integer rows with entries of absolute value at most $b-1$. Since the row sums of $M$ vanish except at the final row, whose sum is one, invalidity is equivalent to a nonzero integer witness $z$ with $z_{r-1}=0$ and $|(zM)_i|\le b-1$ for all $i$.

**Proposition.** If the number of forward edges into each vertex is at most two, the valid graphs are precisely those from the index walks in Theorem 2. Every such graph satisfies

$$
 r\delta^3\ge \frac{(1-3b\delta)_+^2}{12b(b-1)},\qquad \delta=q/b^r.
 \tag{A.1}
$$

*Classification.* The rounding criterion extends to arbitrary forward indegrees at this radix. At every vertex after the first, let $s$ be the weighted sum of incoming values and allow either rounding of $s/b$. The first vertex chooses zero or one. An invalid graph is equivalent to an execution with a positive weighted return $R$ and killed value zero.

Indeed, in the kernel argument the entries of $zM$ must now have absolute value at most $b-1$. The sign and support arguments are unchanged, and $z'_i=\min(z_i,\lceil s'_i/b\rceil)$ normalizes a nonnegative witness to one at the source. Conversely minimize the positive integer $R$ and then the total of the vertex values among executions with killed value zero. If every later nonintegral quotient is rounded down then $R\le b$ by total mass. Otherwise round down the last nonintegral quotient that was rounded up. This loses $b$ units in weighted outputs. For each later vertex with old input $s$ and weighted loss $u$, replace its old output $\lfloor s/b\rfloor$ by the smaller of that value and $\lceil(s-u)/b\rceil$. The output loss per unit of weight is at most $\lfloor u/b\rfloor$. Hence the weighted loss never grows. If $R>b$ the altered execution still fails with a smaller minimizing pair. We conclude $1\le R\le b$, which gives $|b-R|\le b-1$ at the first column as required.

With at most two forward inputs, their weights, if both present, are one and $b-1$. The permitted choices therefore coincide with binary copying of either input, using zero for a missing input. The validity predicate is independent of $b$, so Theorem 2 applies. In the walk representation the extra edge always goes to the next visit to that index, or returns. Indeed the other position left by a move to the right cannot be touched until the walk comes back to the departed index, and likewise for a move to the left.

*Interval description for the energy estimate.* Write $a=1/(b-1)$ and $D=a(1+a)$. For a walk from Theorem 2 let $W$ be its maximum gate index, numbering gates from one. Put a moving piece of length $a$ before $W$ stationary unit pieces in order on $[0,W+a]$. Initially only the moving piece has mass, uniformly distributed with density $1/a$. At index $i$ average the density on the union of the moving piece and stationary piece $i$, namely $I_i=[i-1,i+a]$. After the average the moving piece may be placed on either side of the stationary piece without changing the density. Place it on the side of the next index, or at the far left after the final visit to index one.

The moving fraction is $a/(1+a)=1/b$. The stationary fraction waits for the next use of the same index or returns if there is none. Each average preserves the nonincreasing order of the density. Thus the final mass on $[0,a]$ is exactly $\delta$. This walk representation uses the reflected-layer method of [Alexeev](https://github.com/plby/lean-proofs/blob/8822f7ddef30fadbd92e1c6ab4ed897af356af5e/pdf/Erdos1b.pdf) and [Costa](https://arxiv.org/pdf/2609.06303v2). See also [Vazquez](https://hexagonmath.org/2612.01932v1) for earlier work on varying intervals.

*Energy estimate.* In the interval model let $\rho=\delta/a$ be the final maximum density. This equality follows from monotonicity of the density and the last average on $I_1$. Set $L=1+a$. Immediately before an update the density on its interval consists of two constant blocks of lengths $1$ and $a$ in some order, by the moving-piece description. Write $X\ge Y$ for their densities from left to right. Denote by $\mu$ the increase of the first moment of the density, equivalently the integral of the drop in the cumulative function. Then

$$
 \mu=\frac a2(X-Y),\qquad
 \int (p_{\rm before}^2-p_{\rm after}^2)=\frac{a}{1+a}(X-Y)^2
 =\frac4D\mu^2 .
$$

In fact $a(X-Y)/(1+a)$ units of mass move between the two block centers at distance $(1+a)/2$.

Use $w(t)=\min(4t^2,1)$ for $t\ge0$, and define $\psi$ by $\psi(0)=\psi'(0)=0$, $\psi''(x)=2w(\rho/x)^2$ for $x>0$. Ignore unchanged steps and put $\lambda=w(\rho/X)$ at every other step. The function $\psi(x)-\lambda^2x^2$ is convex on $[Y,X]$. The drop in $\int\psi(p)$ thus dominates $4\lambda^2\mu^2/D$. The initial energy is bounded by

$$
 a\psi(1/a)\le 2\int_0^\infty w(\rho/x)^2\,dx=16\rho/3.
$$

Consequently $\sum\lambda^2\mu^2\le 4D\rho/3$.

For an update on $[l,l+L]$ denote the cumulative functions by $P^-,P^+$. If $s$ belongs to the interval and $P^+(s)\le y\le P^-(s)$ then $y\ge P^-(l)\ge lX$. Hence $w(\rho(s-L)_+/y)\le\lambda$ away from the measure-zero boundary $y=0$. Integrate over the area between the cumulative functions and sum over updates. They decrease pointwise, begin at $\min(s/a,1)$ and end at most $\rho s$. Since $W+a\ge 1/\rho$ and the integrand vanishes for $s\le L$, this gives

$$
\begin{aligned}
 \sum\lambda\mu
 &\ge \int_0^1\int_0^{y/\rho} w(\rho(s-L)_+/y)\,ds\,dy\\
 &\ge \int_0^1\left(\frac y\rho\int_0^1w(t)\,dt-L\right)dy
 =\frac1{3\rho}-L .
\end{aligned}
$$

The shift by $L$ costs at most $L$ because $0\le w\le1$. Thus Cauchy–Schwarz gives $r\rho^3\ge (1-3L\rho)_+^2/(12D)$. Substituting $L/a=b$ and $a^3/D=1/(b(b-1))$ proves (A.1). $\square$

The estimate concerns valid ordered graphs with at most two forward inputs. [The comparison for larger jumps](Barrier.md) gives a related bound without the restriction on forward indegrees.

## Appendix B. Changing the radix at higher indegrees

Without the forward indegree restriction, validity is neither increasing nor decreasing in the radix. In the notation $h$ of Section 1, write $-1$ for a return. The following two examples work for every $b\ge2$.

**Example A.** The graph $(5,5,5,-1,7,7,-1)$ is valid exactly for $b\ge3$.

For $b=2$ the modulus is 91. The two digit vectors $11110000$ and $00001111$ both have digit sum 4 and weighted residue 39. For $b\ge3$ suppose the rounding criterion fails with $z_0=1$ and $z_7=0$. Then

$$
 z_6+(b-1)(z_4+z_5)<b.
$$

If $z_6>0$, then $z_5>0$ as vertex 6 has only its consecutive input. This contradicts the inequality. A positive return therefore requires $z_3>0$. Vertices 1 through 3 have only consecutive inputs, so $z_0=z_1=z_2=z_3=1$. The three extra edges into vertex 5 force $z_5\ge\lfloor3(b-1)/b\rfloor\ge2$, again impossible.

**Example B.** The graph $(4,4,4,-1,6,8,8,-1)$ is valid exactly for $b=2$.

At $b=2$ a failing execution would have $z_7+z_5+z_6<2$. Positive $z_7$ requires positive $z_6$, which is impossible. Hence as in Example A, $z_3>0$ and the first four outputs are one. Then $z_4=2$, $z_5=1$ and $z_6\ge1$, a contradiction. For every $b\ge3$ an explicit failing rounding trajectory is

$$
 (z_0,\ldots,z_8)=(1,1,1,1,2,0,1,0,0).
$$

Indeed $z_4=2$ rounds $3-2/b$ down, $z_5=0$ rounds $2/b$ down and $z_6=1$ rounds $2-2/b$ down. Vertex 3 returns a positive value and the last output is zero. For $b=3$ the modulus is 5293. The digit vectors $122200000$ and $000012112$ both have digit sum 7 and residue 1506.

**Stabilization.** For any fixed graph on $r$ vertices, validity is constant for all integer $b\ge r$.

To see this, in the rounding process count all weighted mass on pending and terminal slots, starting with one unit. Each processed vertex increases it by at most $b-1$. At vertex $i\ge1$ write $p=z_{i-1}$ and $t$ for the sum of values on the extra inputs before inserting their weight $b-1$. Then $p\le i$ since vertex $i-1$ has just sent out $bp$ units and the total mass is at most $1+i(b-1)$. Also $t\le i$ since all extra inputs were already pending after the first $i-1$ vertices, at which point $(b-1)t\le1+(i-1)(b-1)$. Thus for $b\ge r$,

$$
 \frac{p+(b-1)t}{b}=t+\frac{p-t}{b},\qquad |p-t|\le i<b .
$$

The choices are $t$ and, if $p\ne t$, $t+\operatorname{sgn}(p-t)$. This description is independent of $b$. Induction gives the same possible executions. Positivity of a return is also independent of the weights. Apply the rounding criterion. $\square$
