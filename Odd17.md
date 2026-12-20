# Seventeen positive odd integers contain six with distinct subset sums

**Research draft · 20 December 2026 · AI-assisted · No claim of priority · Not peer reviewed**

For a finite set of real numbers write $d(A)$ for the largest size of a **dissociated** subset. A set is dissociated when all its subset sums are different, equivalently when it has no nonzero relation with coefficients in $\{-1,0,1\}$. Call a set **affinely dissociated** if this holds for relations whose coefficients sum to zero. We write $s(X)=\sum_{x\in X}x$ and $\Sigma_j(X)$ for the set of sums of $j$ distinct elements of $X$.

**Theorem.** Any seventeen distinct positive odd integers contain a dissociated six-set. Consequently any 32 distinct positive reals, or any 64 distinct reals, contain a dissociated six-set. In particular

$$
 d(A)\ge\lfloor\log_2 |A|\rfloor\qquad(1\le |A|\le127).
$$

This is a finite range of [Erdős problem 963](https://google-deepmind.github.io/formal-conjectures/src/FormalConjectures/ErdosProblems/%C2%AB963%C2%BB/). The [open research notes on the problem](https://erdosproblems.ai/wiki/research/erdos_963/proof_sketch) discuss the odd-set question $F(5)\le16$, binary splits, simultaneous representations on all five-sets, the eight-point lemma and related grid arguments. We use those ideas. The proof below changes individual signs first, then uses a second binary split to constrain an entire difference set. It is self-contained and uses no computer enumeration. The general conjecture remains outside the scope of the argument.

## 1. Two elementary facts about affine dissociation

A four-set is affinely dissociated exactly when its six pair sums are distinct. A five-set is affinely dissociated exactly when all its four-subsets are. To see this, cancel overlaps in a balanced relation. The two sides are disjoint and have size at most two.

For any integer set with at least two points we may translate and divide by a power of two so that it meets both parity classes. This preserves affine dissociation. An affinely dissociated set in one class can be extended by any one point from the other class, by parity and the zero coefficient sum.

* Every five distinct integers contain an affinely dissociated four-set. After splitting, take three points in the larger class and one in the other.
* Every eight distinct integers contain an affinely dissociated five-set. If one class has at least five points, extend a four-set as above. In a $4+4$ split, take three points of the class of smaller or equal diameter, omitting one endpoint, and both endpoints of the other. The difference of the two endpoints exceeds every difference in the triple. A pair-sum collision using both classes would have to use two points of each by parity, forcing such differences to agree.

## 2. Common triple sums

For a finite set $E$ of integers of size at least five with no affinely dissociated five-set, define

$$
 L(E)=\bigcap_{X\subset E,\ |X|=4,\ X\ \mathrm{affinely\ dissociated}}\Sigma_3(X).
$$

**Lemma 1.** One has $|E|\le7$. For $|E|=5$ one has $|L(E)|\le3$, and for $|E|=6,7$ one has $L(E)=\varnothing$.

*Proof.* The size bound follows from Section 1. The cardinality of $L(E)$ is unchanged by translation and scaling. Split a normalized $E$ into its even and odd parts $H,J$, with $h=|H|\ge j=|J|$ after a possible translation. Each part has at most four points since an affine four-set in one part could be extended. Thus $h=3$ or $4$. Every triple $U\subset H$ together with any $v\in J$ is affinely dissociated. A common triple sum which is even must equal $s(U)$ for every such $U$. This is possible only if $h=3$. An odd common triple sum $l$ must satisfy

$$
 l-v\in \bigcap_{U\subset H,\ |U|=3}\Sigma_2(U)\qquad(v\in J).
$$

If $h=4$, a pair sum occurring in all four triples needs two disjoint representations. There can be at most one such sum, since only the two extreme points can balance the two middle ones. Hence at most one odd value is possible for $j=1$, and none for $j\ge2$.

If $h=3,j=2$, the odd values lie in the intersection of two distinct translates of the three-element set $\Sigma_2(H)$, giving at most two. Equality requires the three pair sums, and therefore $H$, to form an arithmetic progression. Indeed a fixed nonzero displacement occurs twice in a three-point set only in this case.

If $h=j=3$, an even common sum would have to be $s(H)$ and also belong to $u+\Sigma_2(J)$ for every $u\in H$, by using the triples from the other side. Then $H=J+s(H)-s(J)$ by equal cardinalities. Summing gives $s(H)-s(J)=3(s(H)-s(J))$, impossible since the two sets would coincide. Interchanging the classes rules out odd sums too. $\square$

## 3. The first split and the signed representations

Suppose seventeen distinct positive odd integers have no dissociated six-set. Change signs individually so that all are $1\bmod 4$. This preserves dissociation and keeps the elements distinct. Split them modulo eight into the larger class $A$ and the other class $B$. Write $A\subset r+8\mathbb Z$. Then $|A|\ge9$. On at most six points of $A$, every ternary relation is balanced, since its coefficient sum is divisible by eight. In particular $A$ has no affinely dissociated six-set.

Write $A=r+8g Z$ with $g$ a power of two, choosing $r\in A$ and $g$ so that $Z$ splits into both parities. We may choose the larger part to be even by changing $r$. Denote the even and odd parts by $C,D$ and their sizes by $c,e$. Neither part contains an affinely dissociated five-set, because adding a point of the opposite parity would give six. Consequently

$$
 5\le c\le7,\qquad 2\le e\le c,\qquad c+e\ge9 .
$$

For any affinely dissociated five-set $Y\subset Z$ the corresponding five labels are dissociated. Every $b\in B$ must be a signed sum of these five labels, with coefficients in $\{-1,0,1\}$. Their coefficient sum is $5\bmod8$ because $b\equiv r+4\equiv5r\bmod8$ and $r$ is odd. The only possibilities are $-3$ and $5$. In the former case exactly three coefficients are negative and the others zero, or four are negative and one positive. In the latter all five are positive. Hence, putting

$$
 t=\frac{-b-3r}{8g},\qquad u=\frac{b-5r}{8g},
$$

each such $Y$ must satisfy at least one of

$$
 t\in\Sigma_3(Y),\qquad t=s(Y)-2y\quad(y\in Y),\qquad u=s(Y). \tag{1}
$$

Every $t$ is an integer. Indeed there are two such five-sets with different totals, obtained from a fixed affine four-set of $C$ and two different points of $D$. Thus the last option cannot suffice by itself. If $g>1$ then $u=-t-r/g$ is not integral, and if $g=1$ then $u$ has parity opposite to $t$.

Let $V,W$ be the sets of even and odd $t$ obtained from $B$. Then $|B|=|V|+|W|$. For any affinely dissociated four-set $X\subset C$ use $Y=X\cup\{a\}$ for all $a\in D$. An even $t$ can only be in $\Sigma_3(X)$ or have $u=s(X)+a$, the latter for at most one $a$. Hence $V\subset L(C)$. If $e\ge5$, the same argument using four points from $D$ gives $W\subset L(D)$. Lemma 1 gives $c+|V|\le8$ and $e+|W|\le8$ in that case, a contradiction.

It remains to treat $2\le e\le4$. Now $W$ is nonempty since $c+e+|V|\le 7+4+3$. For each $t\in W$, $a\in D$, and each affine four-set $X\subset C$, the option $u=s(X)+a$ is impossible by parity or nonintegrality. Expanding the first two options of (1) gives

$$
 t-a\in\Sigma_2(X)\ \cup\ \{s(X)-2x:x\in X\}
 \quad\text{or}\quad t+a=s(X). \tag{2}
$$

The last possibility corresponds to choosing $y=a$. Keeping this exception is important.

## 4. The second split bounds the difference set

Choose the original $r$ within the even part so that $C=\lambda E$ with $\lambda\ge2$ a power of two and $E=H\sqcup J$ as in Lemma 1. Explicitly, first divide the differences of $C$ by the greatest common power of two. Pick the new origin within the larger of the two resulting parity classes. This only translates $Z$ by an even integer. Use the definitions of $t,u,V,W$ with this choice throughout.

Let $U$ be any triple in $H$, put $T=s(U)$ and take $v\in J$. Apply (2) with $X=\lambda(U\cup\{v\})$. We claim that all numbers

$$
 z=(t-a)/\lambda,\qquad t\in W,\quad a\in D
$$

are integers. For $\lambda=2$ this is immediate. For $\lambda\ge4$, failure of divisibility would require $t+a=s(X)$ for every such $X$. The totals vary, since either $h=4$ or $j\ge2$. In this latter range $\lambda\ge4$, once divisibility holds the exception is impossible even for a single $X$, since $\lambda$ cannot divide both $t-a$ and $t+a$ for odd $a$.

When $\lambda=2$ the exception $t+a=2(T+v)$ implies $z=T+v-a$ is even. Thus for **odd** $z$, only the first part of (2) is available, giving

$$
 z\in(v+P_U)\cup\{T-v\},\qquad
 P_U=U\cup\{T-2x:x\in U\}. \tag{3}
$$

For **even** $z$, except when $t+a=\lambda(T+v)$, we have $z\in\Sigma_2(U)$. When $j\ge2$ varying $v$ rules out reliance on that exception. When $j=1$ we have $h=4$ and at most one of the four triples can be exceptional because their totals differ. A sum in at least three of the four pair-sum sets still needs two disjoint representations, since any one pair occurs in only two triples. It follows that the set

$$
 K=(W-D)/\lambda
$$

has at most three even elements for $h=3$ and at most one for $h=4$.

For the odd elements fix one triple $U$. If $j\ge2$, the intersection of the sets in (3) for two different $v$ has size at most $|P_U|$. Otherwise both sets would have full size $|P_U|+1$ and be identical, although their element sums are

$$
 (|P_U|-1)v+s(P_U)+T ,
$$

which differ since $|P_U|\ge3$. In particular there are at most six odd elements. If $H$ is a three-term arithmetic progression then $|P_H|\le5$, since the central point equals the total minus twice itself. When $j=1$ a single use of (3) bounds the odd count by seven.

## 5. Closing the count

For two nonempty finite sets of integers, their sumset has size at least the sum of their sizes minus one. If both sizes are at least two, equality forces both sets to be arithmetic progressions of the same step. Indeed in the matrix of sums of increasing lists every monotone path from the first to the last entry gives that many distinct sums. At equality two paths differing only by the order of steps around one square have the same values, forcing the corresponding consecutive differences to agree, for every square.

Applying this to $W$ and $-D$ gives $|K|\ge|W|+e-1$. Thus

$$
 17=c+e+|V|+|W|\le c+|V|+|K|+1. \tag{4}
$$

* If $c=7$, then $h=4,j=3$, $|V|=0$ and $|K|\le1+6=7$.
* If $c=6$, then $j\ge2$, $|V|=0$ and $|K|\le3+6=9$.
* If $c=5$ and $h=4$, then $|V|\le1$ by the proof of Lemma 1 and $|K|\le1+7=8$.

All three cases contradict (4). Finally suppose $c=5,h=3,j=2$. Now $e=4$. If $|V|\le2$, then $|K|\le3+6=9$. If $|V|=3$, equality in the triple-sum estimate of Lemma 1 forces $H$ to be an arithmetic progression, so $|K|\le3+5=8$. In either case (4) can only hold with equality throughout. This gives $|W|\ge5$, and $K$ must be an arithmetic progression of integers with exactly three even terms and either six or five odd terms. An even step gives only one parity and an odd step gives counts differing by at most one. This last contradiction proves the odd-set theorem. $\square$

## 6. From positive odds to arbitrary reals

For $1\le k\le5$, positive odd sets of dissociation dimension at most $k$ have size at most $2^{k-1}$. Here are the lower-dimensional checks.

* For $k=1,2$ any two or three distinct positive odds are dissociated, respectively.
* For $k=3$, orient five odds by signs as above. If all are in one residue class modulo eight, an affine four-set works. Otherwise take a triple in the larger class and a point from the other class. Failure requires that point to be the negative of the triple sum by the same coefficient-sum calculation. With at least two points in the other class vary the point, and with just one vary the triple in the four-point class.
* For $k=4$, orient nine odds. A class with at least eight points supplies an affine five-set. Otherwise the larger class has size five, six or seven. Each outside point must be the negative of a triple sum on **every** affine four-set of the larger class, again by reduction modulo eight. If the class contains an affine five-set we are done. Otherwise Lemma 1 bounds the number of outside points by three for size five and zero for sizes six and seven. This is impossible.
* The case $k=5$ is the theorem just proved.

A positive integer set of dimension at most $k\le5$ has size at most $2^k-1$. Induct from the empty dimension-zero case. For a nonempty set divide by the common power of two to make the odd part nonempty. Its size is bounded as above. Any dissociated subset of the even part extends by one odd point, so the even part has dimension at most $k-1$. Add the two bounds.

For finitely many positive reals, express them in a rational basis of their rational span. Replace the basis values by sufficiently close rationals to preserve positivity and distinctness, and clear denominators. Every original ternary relation persists. A dissociated subset in the new set thus pulls back to one in the old set. Finally the set of nonzero absolute values of a real set $A$ has at least $(|A|-1)/2$ elements, and one may return to the original signs. This yields $|A|\le 2^{k+1}-1$ whenever $d(A)\le k\le5$, giving the claimed range. $\square$

The proof gives a lower bound on extraction and makes no assertion that the thresholds are sharp. The next strong odd-set case would require extracting seven elements from 33 positive odd integers. An internal six-set in one residue class can already have a balanced triple-against-triple collision. The argument for adjoining an arbitrary point from the opposite parity still applies to an affine five-set, but the simultaneous representation counts must be changed.
