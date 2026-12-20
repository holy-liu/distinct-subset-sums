"""Finite checks for the circuit results in Appendix A of Barrier.md.
Run with Python 3.10 or later. Wire indices here are zero-based.
"""
from fractions import Fraction as F
from itertools import combinations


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


if __name__ == "__main__":
    for W in [9,17,25]:
        p = (F(1),)+(F(0),)*(W-1)
        for k in range(1,2*W*W+1):
            p = adjacent(p,range(W-1))
            if k % W == 0:
                energy_bound(k*(W-1),p[0])
        check(p[0]<F(1,6), "weighted bound nontrivial")
    print("Both energy estimates tested on long sweeps at widths 9, 17, 25")
    check_circuits(3,8)
    check_circuits(4,6)
    print("PASS")
