# Overlapping interval averages for distinct digit sums

**Follow-up research draft** · AI-assisted · Unrefereed · Priority unconfirmed

For fixed integer $b\ge2$, let $F_b(n)$ be the least possible largest of $n$ positive integer weights for which the $b^n$ sums with coefficients in $\{0,\ldots,b-1\}$ are distinct. We propose the following bound.

**Theorem.** For every fixed $b\ge2$,

$$
 \limsup_{n\to\infty} n^{1/3} b^{-n}F_b(n)
 \le \frac43\left(\frac{2}{9b(b-1)}\right)^{1/3}.
 \tag{1}
$$

For $b=2$ this recovers [our initial draft](https://github.com/holy-liu/distinct-subset-sums/blob/27ccd7006b805ca87e60381556658a8849aef75e/Proof.md). For $b=3$ the right side is $4/9$. In particular the least possible largest element $g_3(n)$ of an $n$-element set whose ordinary subset sums contain no nonconstant three-term arithmetic progression satisfies

$$
 \limsup_{n\to\infty} n^{1/3}3^{-n}g_3(n)\le 4/9.
$$

Indeed an equality $X+Z=2Y$ among subset sums would identify two ternary coefficient vectors. Equality of these vectors forces all three subset indicators to agree. This direction suffices. For the broader equivalence see [Korsky](https://arxiv.org/abs/2606.24139).

The modular argument follows [Alexeev](https://github.com/plby/lean-proofs/blob/8822f7ddef30fadbd92e1c6ab4ed897af356af5e/pdf/Erdos1b.pdf) and its weighted ternary adaptation by [Costa, Sections 3–4](https://arxiv.org/pdf/2609.06303v2). Costa's Theorem 1.1 gives the numerical upper coefficient $0.511$ for $g_3$. The comparison here concerns that displayed bound. The idea used below is that a weighted walk admits a representation by fixed overlapping intervals, even when its successive turns occur at different places.

## 1. From walks to a modulus

Put $a=1/(b-1)$, so $0<a\le1$. Fix $W\ge2$ and work on $[0,W+a]$ with Lebesgue measure. On each interval

$$
 I_i=[i-1,i+a],\qquad 1\le i\le W,
$$

let $H_i$ replace a density by its average there and leave it unchanged elsewhere. Start with $p_0=a^{-1}\mathbf 1_{[0,a]}$. For a walk of indices beginning and ending at 1 with increments $\pm1$ let $r\ge3$ be the number of visits and $\delta$ the final mass in $[0,a]$.

**Claim.** There are $r$ residues modulo $q=b^r\delta$ distinguishing any two different base-$b$ digit vectors of equal digit sum.

For each visit make a vertex. Give the consecutive edge weight one, and send an edge of weight $b-1$ to the next visit to the same index, or to the first vertex $A$ if no such visit exists. At the last vertex $D$ the unit slot is killed and the other slot returns to $A$. A unit of initial mass reaches $A$. At each vertex split the incoming mass in proportions $1/b$ and $(b-1)/b$ along the slots. Do not recycle the returns.

To see the equivalence with the intervals, keep a moving piece of length $a$ among $W$ stationary pieces of length one ordered by index. At index $i$ the moving piece stands just before or just after piece $i$. Their union is $I_i$. After averaging, the moving piece can stand on either side without changing the density. Place it toward the next visit, or at the far left after the last visit. Its mass fraction is $a/(1+a)=1/b$. The remainder stays on piece $i$ until the next visit there. This proves that the killed mass is $\delta$.

Write $E$ for the weighted edge matrix and $M=bI-E$. Deleting row and column $A$ of $I-E/b$ leaves a unit upper triangular matrix. Expanding its inverse as a sum of path weights gives Schur complement one minus the return probability, hence $\delta$. Therefore $\det M=b^r\delta=q$. Modulo $b$, the only cycle cover that can contribute uses every consecutive edge, followed by the last return of weight $b-1$. Thus $\gcd(q,b)=1$. The column $c=\operatorname{adj}(M)e_A$ has entry $b^{r-1}$ at $A$. As the row lattice of $M$ has index $q$, it is exactly the kernel of $x\mapsto xc\bmod q$.

A collision would give a nonzero $x=zM$ with $z$ integral, $\sum x_i=0$ and $|x_i|\le b-1$. The row sums force $z_D=0$. Each nonempty sign class of $z$ contains a cycle through $A$, because a positive entry requires a positive predecessor, and likewise for negative entries. After changing sign we may take $z\ge0$ and $z_A>0$.

Mark positive vertices active. Use Boolean values on the ordered pieces, initially one on the moving piece and zero on all others. At each visit write the vertex's activity bit on both pieces. The first visit is active. At later visits two inactive inputs force inactivity. Two active inputs have combined weight $b$ and force activity because $x_i\ge-(b-1)$. Fresh stationary pieces are inactive. This rule copies one of the two bits and keeps the ones a prefix. There is an active return by the positive predecessor of $A$, so at least one final piece is active. The leftmost piece is then active, contradicting $z_D=0$. This proves the claim.

To pass to integers, take representatives $0\le c_i<q$ and use the $t$ weights $b^j q$ for $0\le j<t$ together with $r$ weights $(b^t+(b-1)r)q+c_i$. In a difference of two digit sums the total contribution from the low weights and the residues has magnitude at most $(b^t-1)q+(b-1)r(q-1)$, less than the common shift. Thus the high digits have equal sums. Reduction modulo $q$ identifies those digits, and base-$b$ uniqueness identifies the others. It follows that

$$
 \frac{F_b(r+t)}{b^{r+t}}\le (1+((b-1)r+1)b^{-t})\delta .
 \tag{2}
$$

## 2. Moving the comparison profile

For a nonincreasing probability density its cumulative function $P$ is concave. An interval average replaces $P$ by its chord on the interval. This preserves concavity, is linear and order preserving on cumulative functions, and can only lower such a function. Thus **inserting any averages** can only lower the final cumulative function. No walk restriction is needed for this comparison.

Use the grid of all integer points $0,\ldots,W$ and all points $i+a$ with $0\le i\le W$, merging duplicates. The initial cumulative function and every real output are linear between consecutive grid points. Comparisons with a concave function therefore need only be made at grid points. Define

$$
 G_w(x)=1-(1-x/w)_+^2,\qquad
 h(u)=\begin{cases}u(1-u)&0\le u\le1,\\0&\text{otherwise},\end{cases}
 \qquad D=a(1+a).
$$

We apply the chord operations directly to $G_w$, which need not be piecewise linear.

**Stage estimate.** Fix $J\ge1$ integral and $0<\varepsilon<1/4$. For $w$ sufficiently large depending only on $a,J,\varepsilon$, let $v=\sqrt{w^2+JD}\le W$. A random sequence $S$ of $J$ alternating sweeps of one interval of indices satisfies

$$
 \mathbb E[S G_w](x)\le G_v(x)
 \quad\text{at all grid points},\qquad
 \mathbb E|S|\le J[(1/6+\varepsilon)w+O(1)] .
 \tag{3}
$$

All constants in this section may depend on the fixed parameters. Draw a uniform $U$ on $[0,1]$ and sweep the set

$$
 \{1\le i\le\lceil v\rceil : U\le h(i/w)+\varepsilon\}
$$

first to the right, then alternately left and right, counting both visits at a repeated endpoint. This is a possibly empty interval. The length estimate follows by summing inclusion probabilities and using $\int_0^1 h=1/6$. Since $h$ is 1-Lipschitz and $v-w=O(1/w)$, the required loss at $0<x<v$ is

$$
 G_w(x)-G_v(x)
 =\int_w^v \frac{2}{s}h(x/s)\,ds
 \le \frac{JD}{w^2}\big(h(x/w)+O(w^{-2})\big).
 \tag{4}
$$

**Interior calculation.** Work in units of $1/w^2$ for the cumulative loss relative to the original $G_w$. Put $\alpha=a/(1+a)$ and $\beta=1/(1+a)$. In a rightward sweep, let $L$ and $R$ be the losses just before averaging $I_i$ at $i-1$ and $i+a$. If $i+a\le w$, the losses immediately afterwards at $i$ and $i-1+a$ respectively are

$$
 a+\alpha L+\beta R,\qquad a+\beta L+\alpha R .
 \tag{5}
$$

Indeed the distance product to the two endpoints is $a$ at both points. For $a=1$ the two points coincide and so do the formulas. The next rightward interval uses the first value as its left boundary. In a leftward sweep use reflection, so the propagated value always has coefficient $\alpha$ on the incoming updated boundary.

Here is a finite version of the interior estimate. Suppose before a rightward sweep the losses at all grid points in a neighborhood are at least $B$. Starting at any run of $m$ covered, quadratic intervals, the entering loss at the left of the run is at least $B$. The untouched right boundaries also have loss at least $B$. Thus the propagated value after $m$ steps is at least

$$
 B+a\sum_{j=0}^{m-1}\alpha^j=B+D(1-\alpha^m).
$$

At the last interval the other value is at least as large as this lower bound, since $\beta\ge\alpha$ and the entering loss has lower bound $B+D(1-\alpha^{m-1})$. Losses never decrease under later updates. This proves the same gain for both interior grid points, in either direction.

More explicitly, set $L_*=J(m+3)+3$. For a grid point $x$ with $L_*+2\le x\le w-L_*-2$, require that every index $i$ with $|i-x|\le L_*$ be swept. After $t$ sweeps every grid point $y$ with $|y-x|\le (J-t)(m+3)$ has loss at least $tD(1-\alpha^m)$. Induct on $t$, starting at zero. Choose an interval containing $y$ as one of its two interior grid points and take that interval and the preceding $m-1$ intervals in sweep order. All their boundary points are within $m+3$ of $y$, so the preceding paragraph applies. This proves the induction.

Choose $m$ with $\alpha^m\le\varepsilon/2$. The required coverage has probability at least $h(x/w)+\varepsilon-L_*/w$, hence at least $h(x/w)+\varepsilon/2$ for large $w$. The expected loss at $x$ is then at least

$$
 \frac{JD}{w^2}(1-\varepsilon/2)(h(x/w)+\varepsilon/2).
$$

This exceeds (4) for large $w$ since $0\le h\le1/4$.

**Ends.** At all remaining grid points with $0<x<v$ expression (4) is $O(w^{-3})$. With probability $\varepsilon$ the first sweep covers every index from 1 to $\lceil v\rceil$. All intervals through $i_0=\lfloor w-a\rfloor$ then give both interior points loss at least $a$ in scaled units. Further intervals have nonnegative intrinsic chord loss by concavity and propagate at least $\alpha$ times the last entering loss to both points. Since $v-w<1$ and $a\le1$, there are at most three further intervals. Every positive grid point below $v$ is one of the two interior points of some available interval. Thus the expected loss at the ends is at least $\varepsilon a\alpha^3/w^2$. At zero or at $x\ge v$ the comparison is automatic. This proves (3).

## 3. Pairing two halves

Choose a fixed sufficiently large integer $w_0$ and apply full sweeps on indices $1,\ldots,w_0$ until the starting cumulative function lies below $G_{w_0}$ on the grid. This is possible because on $[0,w_0+a]$ the sweeps converge to the uniform density. Indeed the grid step functions form a finite-dimensional space, the averages are orthogonal projections, and the common fixed functions on this interval are constant by positive overlap. A full sweep strictly contracts the unit sphere of the mean-zero subspace by compactness. Uniform cumulative mass $x/(w_0+a)$ is strictly below $G_{w_0}(x)$ for $0<x<w_0+a$.

Set $w_k=\sqrt{w_0^2+JDk}$ and $M=\lfloor(W^2-w_0^2)/(JD)\rfloor$. Use independent stages (3) starting at $w_0,\ldots,w_{M-1}$. Since all endpoints of chords are on the grid, order on grid values suffices for iteration. Independence and linearity show that the mean cumulative function ends below $G_{w_M}$ on the grid and hence everywhere by interpolation and concavity.

Let $p$ be the random final density and $\bar p=\mathbb E p$. Take two independent such schedules and append the second in reverse order to the first. By self-adjointness the resulting mass $X$ on $[0,a]$ has mean

$$
 \mathbb E X=a\|\bar p\|_2^2
 \le a\|G'_{w_M}\|_2^2=\frac{4a}{3w_M}.
$$

Indeed the indicator of $[0,a]$ is $a p_0$, and the inner product of the two independent half outputs has expectation $\|\bar p\|_2^2$. For the inequality integrate $G'_{w_M}-\bar p$ against the nonincreasing function $G'_{w_M}+\bar p$. The primitive of the difference is nonnegative with zero boundary values, so integration by parts gives a nonnegative integral.

The expected length of both halves is bounded by

$$
 2J(1/6+\varepsilon)\sum_{k<M} w_k+O(W^2)
 \le \left(\frac{2}{9D}+\frac{4\varepsilon}{3D}\right)W^3+O(W^2),
$$

using $JD\sum_{k<M} w_k\le2\int_{w_0}^{w_M}s^2\,ds$. The variance is $O(W^4)$ because there are $O(W^2)$ independent lengths bounded by $JW$ and a fixed opening cost. By Chebyshev, with probability $1-o(1)$ the length is at most this upper estimate plus $W^{5/2}$. Conditioning on that event increases the upper bound for the mean of nonnegative $X$ by at most a factor $1+o(1)$. Some realization therefore has this length bound and $X\le(4a/3+o(1))/W$.

Between successive nonempty sweep groups insert shortest paths of indices. The first and last indices are 1 by the fixed opening and its reverse. The extra length is at most $(2M+O(1))W$. Delete consecutive duplicates by idempotence. Insertions only lower the final cumulative mass on $[0,a]$. We obtain a walk as in Section 1 with

$$
 r\le\left(\frac{2}{9D}+\frac{4\varepsilon}{3D}+\frac{2}{JD}+o(1)\right)W^3,\qquad
 \delta\le\frac{4a/3+o(1)}{W}.
$$

For any fixed $\eta>0$, choose $\varepsilon$ small and $J$ large enough that the two excess coefficients sum to less than $\eta/2$. Set $W=\lfloor(n/(2/(9D)+\eta))^{1/3}\rfloor$. Then $t=n-r$ is at least a positive constant times $n$. Apply (2) and let $\eta$ decrease to zero. The resulting coefficient is

$$
 \frac{4a}{3}\left(\frac2{9D}\right)^{1/3}
 =\frac43\left(\frac{2}{9b(b-1)}\right)^{1/3}.
$$

This proves (1). All limits above keep $b$ fixed. No uniformity in a growing radix or improvement in the exponent for binary subset sums follows. $\square$

## 4. The exponent in the weighted graph model

Allow any extra-edge targets of the ordered graph in [the classification note](Classification.md), with weight $b-1$ on each extra edge, weight one on each consecutive edge and weight $b-1$ on the last return. Still kill the final unit slot. Validity now means injectivity of the modular labels on digit vectors at each fixed digit sum. The determinant and kernel calculations in Section 1 hold without change.

**Proposition.** If the number of forward edges into each vertex is at most two, the valid graphs are precisely those from the index walks in Section 1. Every such graph satisfies

$$
 r\delta^3\ge \frac{(1-3b\delta)_+^2}{12b(b-1)},\qquad \delta=q/b^r.
 \tag{6}
$$

*Classification.* The rounding criterion extends to arbitrary forward indegrees at this radix. At every vertex after the first, let $s$ be the weighted sum of incoming values and allow either rounding of $s/b$. The first vertex chooses zero or one. An invalid graph is equivalent to an execution with a positive weighted return $R$ and killed value zero.

Indeed, in the kernel argument the entries of $zM$ must now have absolute value at most $b-1$. The sign and support arguments are unchanged, and $z'_i=\min(z_i,\lceil s'_i/b\rceil)$ normalizes a nonnegative witness to one at the source. Conversely minimize the positive integer $R$ and then the total of the vertex values among executions with killed value zero. If every later nonintegral quotient is rounded down then $R\le b$ by total mass. Otherwise round down the last nonintegral quotient that was rounded up. This loses $b$ units in weighted outputs. For each later vertex with old input $s$ and weighted loss $u$, replace its old output $\lfloor s/b\rfloor$ by the smaller of that value and $\lceil(s-u)/b\rceil$. The output loss per unit of weight is at most $\lfloor u/b\rfloor$. Hence the weighted loss never grows. If $R>b$ the altered execution still fails with a smaller minimizing pair. We conclude $1\le R\le b$, which gives $|b-R|\le b-1$ at the first column as required.

With at most two forward inputs, their weights, if both present, are one and $b-1$. The permitted choices therefore coincide with binary copying of either input, using zero for a missing input. The validity predicate is independent of $b$, so Theorem 2 of the classification note applies. In the walk representation the extra edge always goes to the next visit to that index, or returns. Indeed the other position left by a move to the right cannot be touched until the walk comes back to the departed index, and likewise for a move to the left.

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

The shift by $L$ costs at most $L$ because $0\le w\le1$. Thus Cauchy–Schwarz gives $r\rho^3\ge (1-3L\rho)_+^2/(12D)$. Substituting $L/a=b$ and $a^3/D=1/(b(b-1))$ proves (6). $\square$

This lower bound is for the normalized determinant of valid ordered graphs with at most two forward inputs. In particular it is not a lower bound for the unrestricted digit-sum problem. The factor $[b(b-1)]^{-1/3}$ appears in both (1) and the graph obstruction (6).

## 5. Changing the radix at higher indegrees

Without the forward indegree restriction, validity is neither increasing nor decreasing in the radix. In the notation $h$ of [Section 1 of the classification note](Classification.md), write $-1$ for a return. The following two examples work for every $b\ge2$.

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
