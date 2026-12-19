# A collision criterion and a Catalan classification for distinct subset sums

**Follow-up research draft** · AI-assisted · Not refereed or formally verified

This note continues [Adjacent averages and distinct subset sums](https://github.com/holy-liu/distinct-subset-sums/blob/27ccd7006b805ca87e60381556658a8849aef75e/Proof.md), here called the first note. The starting point is [Boris Alexeev's modular construction](https://github.com/plby/lean-proofs/blob/8822f7ddef30fadbd92e1c6ab4ed897af356af5e/pdf/Erdos1b.pdf). We give a converse to the Boolean implication in a graph model and identify exactly which graphs in a subclass work. We make no claim of priority.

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

Indeed apply the weighted energy inequality of the first note, Lemma 5, to the recovered adjacent schedule. No additional Boolean hypothesis is imposed here. In particular these graph labels cannot have $q=o(2^r/r^{1/3})$ along any sequence of valid graphs. The exponent is attained in order along a sequence by the first note's construction.

## 4. Boundary of the result

With $r=4$ take $h=(3,3,-1)$ where $-1$ denotes return. The last vertex has three forward inputs. Now $q=7$ by propagation of the mass. Direct substitution into $Mc=7e_0$ gives $c_3=4$, $c_2=6$, $c_1=5$ and $c_0=8$. Thus the residues in order are $(1,5,6,4)$. The six pair sums modulo seven are all distinct, and the singleton and triple checks follow from distinctness and complements. This graph is valid although no walk of length three can end at its starting height. Consequently Theorem 2 cannot directly remove the forward indegree restriction.

Theorem 1 does apply to this example. Whether every valid graph of Section 1 satisfies $q\gg 2^r/r^{1/3}$ is a separate question in this draft. Even an affirmative answer would concern a particular family of labels, not arbitrary positive integers with distinct subset sums.

## 5. Finite checks

Run `python graphs.py 11 10` in Python 3.10 or later with assertions enabled. The script compares the exact sets of walk graphs and valid graphs with forward indegree at most two through $r=11$. Through $r=10$ it also checks Theorem 1 by computing the labels and testing subsets independently of the rounding predicate. The parameters are separate because the latter test is more expensive. All arithmetic is integral. The printed witnesses minimize $q$ among the enumerated valid graphs at that size. Empty families print `None`. These checks support reproducibility and are not used in the proofs.
