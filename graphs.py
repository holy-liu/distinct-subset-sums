"""Enumerate forward Hamiltonian graphs. Python 3.10+, no dependencies.
The extra outgoing slot of i goes to h[i], or -1 for a return.
Each i < r-1 also goes to i+1. The last gate returns one slot, kills one.
"""
from itertools import product
from math import factorial, comb
import sys

def graphs(r):
    return product(*((-1,*range(i+2,r)) for i in range(r-1)))

def numerical(h):
    # Flow propagation in units of 2**(-r)
    r = len(h)+1
    pending = [0]*r
    prev = 1<<r
    for i,t in enumerate(h):
        prev,rem = divmod(prev+pending[i],2)
        assert not rem
        if t>=0:
            pending[t] += prev
    q,rem = divmod(prev+pending[-1],2)
    assert not rem and q%2==1
    return q

def rounding(h):
    # True exactly when some valid execution has a return but no death.
    r = len(h)+1
    pending = [0]*r
    def visit(i,prev,ret):
        s = prev+pending[i]
        if i == r-1:
            return s<2 and ret>0
        t = h[i]
        for z in range(s//2, (s+1)//2+1):
            if t>=0:
                pending[t] += z
            found = visit(i+1,z,ret+(z if t<0 else 0))
            if t>=0:
                pending[t] -= z
            if found:
                return True
        return False
    return visit(0,1,0)

def collide(h,q):
    # Solve for the adjugate column, then enumerate every subset.
    r = len(h)+1
    c = [0]*r
    for i in range(r-1,-1,-1):
        total = (c[i+1] if i+1<r else 0)
        total += (1<<(r-1)) if i==r-1 or h[i]<0 else c[h[i]]
        if i==0:
            total += q
        c[i],rem = divmod(total,2)
        assert not rem
    assert c[0]==1<<(r-1)
    layers = [set() for _ in range(r+1)]
    layers[0].add(0)
    for i,a in enumerate(c):
        for k in range(i+1,0,-1):
            new = {(x+a)%q for x in layers[k-1]}
            if not new.isdisjoint(layers[k]):
                return True
            layers[k].update(new)
    return False

def dyck_graphs(r):
    if r%2 == 0:
        return set()
    result = set()
    def visit(indices):
        if len(indices)==r:
            if indices[-1]!=0:
                return
            last = {}
            h = [-1]*(r-1)
            for t,i in enumerate(indices):
                for j in (i,i+1):
                    if j in last and last[j]+1!=t:
                        assert h[last[j]]==-1
                        h[last[j]]=t
                    last[j]=t
            assert tuple(h) not in result
            result.add(tuple(h))
            return
        for j in (indices[-1]-1,indices[-1]+1):
            if 0<=j<=r-len(indices)-1:
                visit(indices+[j])
    visit([0])
    k=(r-1)//2
    assert len(result)==comb(2*k,k)//(k+1)
    return result

def main(n,limit):
    if not __debug__: raise RuntimeError("Enable assertions")
    for r in range(2,n+1):
        count = passed = simple = 0
        expected = dyck_graphs(r)
        best = best_s = 1<<r
        best_h = None
        for h in graphs(r):
            count+=1
            bad = rounding(h)
            if r<=limit or not bad:
                q = numerical(h)
            if r<=limit:
                assert bad==collide(h,q), (h,q,bad)
            if bad: continue
            passed+=1
            if q<best:
                best,best_h=q,h
            if len({t for t in h if t>=0})==sum(t>=0 for t in h):
                expected.remove(h)
                simple+=1
                best_s=min(best_s,q)
        assert count==factorial(r-1) and not expected
        if not simple: best_s=None
        if not passed: best=None
        print(f'{r=} graphs={count} valid={passed} indegree_at_most_two={simple} min_q={best} restricted_min_q={best_s} witness={best_h}',flush=True)
    print(f'Dyck graph classification through r={n}: PASS')
    print(f'Independent collision comparison through r={min(limit,n)}: PASS')

if __name__=='__main__':
    main(*map(int,sys.argv[1:])) if len(sys.argv)>1 else main(10,9)
