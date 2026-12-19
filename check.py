"""Independent finite checks for Proof.md. Run with Python 3.10+.
No external packages, random seeds, or network access. These are tests, not a
proof of the asymptotic statements. Wire indices here are zero-based.
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import isqrt


def check(ok, label):
    if not ok:
        raise ArithmeticError(label)


def apply(p, i, j):
    a = list(p)
    a[i] = a[j] = (a[i]+a[j])/2
    return tuple(a)


def adjacent(p, s):
    for i in s:
        p = apply(p, i, i+1)
    return p


def prefixes(x):
    p = [0]
    for t in x:
        p.append(p[-1]+t)
    return p


def order(x, y):
    return all(a <= b for a, b in zip(prefixes(x), prefixes(y)))


def energy_bound(r, d):
    check(24*r*d**3 >= max(0,1-6*d)**2, ("weighted energy", r, d))
    for m in range(1, int(1/d)+1):
        if m*d < 1:
            check(4*r*d*d >= m*(1-m*d)**4, ("energy", r, m, d))


def check_circuits(W, depth):
    # Enumerate reachable pairs (real masses, all Boolean output patterns).
    # Identical pairs at a fixed depth have identical future behavior.
    a = (F(1),) + (F(0),)*(W-1)
    states = {(a, frozenset([1]))}
    ordered = {a}
    count = ok = 0
    for step in range(1, depth+1):
        new = set()
        for x, masks in states:
            for i, j in combinations(range(W), 2):
                both = (1<<i)|(1<<j)
                bits = set()
                for b in masks:
                    if b & both:
                        bits.add(b | both)
                    if (b & both) != both:
                        bits.add(b & ~both)
                new.add((apply(x, i, j), frozenset(bits)))
        states = new
        ordered |= {apply(x,i,i+1) for x in ordered for i in range(W-1)}
        possible = {x[0] for x in ordered}
        for x, masks in states:
            count += 1
            for d in range(W):
                if all(b == 0 or b & (1 << d) for b in masks):
                    check(x[d] == max(x) and x[d] in possible, ("reduction", x, d))
                    energy_bound(step, x[d])
                    ok += 1
    print(f"W={W}, depth <= {depth}, state/depth pairs {count}, valid distinguished choices {ok}")


def check_graph(s):
    # Directly compute modular labels from future death probabilities, then
    # verify equal-size subset injectivity exhaustively. No lattice routine.
    W = max(s)+2
    r = len(s)
    p = [F(1)]+[F(0)]*(W-1)
    d = adjacent(p, s)[0]
    q = d*2**r
    check(q.denominator == 1 and int(q)%2 == 1, ("determinant",s))
    q = int(q)
    b = [F(1)]+[F(0)]*(W-1)
    labels = []
    for i in reversed(s):
        b[i] = b[i+1] = (b[i]+b[i+1])/2
        t = b[i]*2**r
        check(t.denominator == 1, "dyadic")
        labels.append(int(t)%q)
    check(b[0] == d, "reverse probability")
    labels.reverse()
    # Solve M c = q e_a independently from the last row upwards.
    ca = 2**(r-1)
    future = [0]+[ca]*(W-1)
    adj = [0]*r
    for j in reversed(range(r)):
        i = s[j]
        value = future[i]+future[i+1]+(q if j == 0 else 0)
        check(value % 2 == 0, "integral adjugate")
        adj[j] = future[i] = future[i+1] = value//2
    check(adj[0] == ca, "first cofactor")
    check(labels == [(2**r-2*c)%q for c in adj], "affine label identity")
    # Check the actual integers after padding by three binary elements.
    if r <= 11:
        weights = [q,2*q,4*q]+[(8+r)*q+c%q for c in adj]
        actual = {0}
        for w in weights:
            more = {x+w for x in actual}
            check(actual.isdisjoint(more), ("padded collision",s))
            actual |= more
    sums = {(0,0)}
    for c in labels:
        more = {(l+1,(x+c)%q) for l,x in sums}
        check(sums.isdisjoint(more), ("collision",s,labels))
        sums |= more
    energy_bound(r, d)
    return q


def check_paths():
    level = [(0,)]
    count = 0
    for r in range(2,14):
        level = [s+(i,) for s in level for i in (s[-1]-1,s[-1]+1) if i>=0]
        for s in level:
            if s[-1]==0:
                check_graph(s)
                count += 1
    print(f"Exhaustive modular label checks on {count} paths of lengths 2 through 13")
    print("Affine identity checked on every path, padded integers checked through length 11")


def compare_stage(w,J,eps):
    # Use every possible interval with its exact probability. Compare with
    # F(sqrt(w^2+2J)) using an exact one-sided rational square root bound.
    v2 = w*w + 2*J
    den = 10**10
    v = F(1+isqrt(v2*den**2),den)
    W = (v.numerator+v.denominator-1)//v.denominator
    mass = tuple(F(2*(w-i)-1,w*w) if i<w else F(0) for i in range(W))
    prob = {i:eps+max(F(0),F(i*(w-i),w*w)) for i in range(1,W)}
    mean = [F(0)]*W
    lo = F(0)
    for hi in sorted(set(prob.values())|{F(1)}):
        indices = [i-1 for i,t in prob.items() if t >= hi]
        s = []
        for _ in range(J):
            s.extend(indices)
            indices.reverse()
        out = adjacent(mass,s)
        for i in range(W):
            mean[i] += (hi-lo)*out[i]
        lo = hi
    P = prefixes(mean)
    check(P[-1] == 1, "total mass")
    # F decreases with width, so this is stricter than the exact inequality.
    check(all(P[i] <= 1-max(F(0),1-i/v)**2 for i in range(1,W)), ("stage", w,J))
    print(f"Exact one-stage comparison passed for width {w}, J={J}, epsilon={eps}")


def check_joins():
    # Independently compare inserted gates and the two-half identity.
    e = (F(1),F(0),F(0),F(0))
    halves = [(0,)+x for x in product(range(3),repeat=3)]
    for a,b in product(halves,repeat=2):
        x,y = adjacent(e,a), adjacent(e,b)
        s = a+b[::-1]
        z = adjacent(e,s)
        check(z[0]==sum(i*j for i,j in zip(x,y)), "joining")
        t = [s[0]]
        for i in s[1:]:
            while i!=t[-1]:
                t.append(t[-1]+(1 if i>t[-1] else -1))
        check(order(adjacent(e,t),z), "insertion")
    print(f"Checked {len(halves)**2} pairs of half schedules")


if __name__ == "__main__":
    for W in [9,17,25]:
        p = (F(1),)+(F(0),)*(W-1)
        for k in range(1,2*W*W+1):
            p = adjacent(p,range(W-1))
            if k % W == 0:
                energy_bound(k*(W-1),p[0])
        check(p[0]<F(1,6), "weighted bound nontrivial")
    print("Both energy estimates tested on long sweeps at widths 9, 17, 25")
    check_graph((0,1,0))
    check_paths()
    check_circuits(3,8)
    check_circuits(4,6)
    check_joins()
    for w,J in [(96,1),(128,2),(160,3),(256,4)]:
        compare_stage(w,J,F(1,10))
    print("PASS")
