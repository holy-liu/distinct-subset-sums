"""Cyclic Hamiltonian models with no loops and no parallel edges.
Batch inverses only propose integers. The exact product and determinant
checks certify the relevant matrices. Requires NumPy.
"""
import numpy as np
from itertools import product, combinations, islice
from math import comb,gcd
from functools import reduce

def det(A):
    a=A.tolist()
    s=1
    v=1
    for i in range(len(a)-1):
        if not a[i][i]:
            k=next(j for j in range(i+1,len(a)) if a[j][i])
            a[i],a[k]=a[k],a[i]
            s=-s
        for j in range(i+1,len(a)):
            for k in range(i+1,len(a)):
                a[j][k]=(a[i][i]*a[j][k]-a[i][k]*a[j][i])//v
        v=a[i][i]
    return s*a[-1][-1]

def cyclic_generator(J,q):
    # Combine columns by the Chinese remainder theorem to get a character
    # of exact order q, or establish that the quotient is noncyclic.
    c=np.zeros(len(J),dtype=np.int64)
    s=q
    for p in range(2,q+1):
        if s%p: continue
        d=1
        while s%p==0:
            s//=p
            d*=p
        for col in J.T:
            if np.any(col%p):
                c=(c+col*(q//d))%q
                break
        else:
            return None
    assert reduce(gcd,[q,*map(int,c)])==1
    return [*map(int,c),0]

def simple(A):
    # For the directed graph with adjacency A, does some single deletion
    # make it acyclic? Kahn's algorithm on every one-vertex deletion.
    for i in range(len(A)):
        ids=set(range(len(A)))-{i}
        while ids:
            sinks={j for j in ids if not any(A[j,k] for k in ids)}
            if not sinks: break
            ids-=sinks
        if not ids:return False
    return True

def check(r,limit):
    d=r-1
    total=count=valid=unfolded=0
    best=loop=None
    choices=[[k for k in range(r) if k not in [j,j+1]] for j in range(d)]
    rows=list(combinations(range(r),r//2))
    S=np.array([[int(j in C) for j in range(d)] for C in rows],dtype=np.int64)
    it=product(*choices)
    I=np.eye(d,dtype=np.int64)
    while H:=list(islice(it,8192)):
        n=len(H)
        A=np.zeros((n,r,r),dtype=np.int64)
        A[:,np.arange(r),(np.arange(r)+1)%r]=1
        A[np.arange(n)[:,None],np.arange(d),np.array(H)]=1
        B=2*I-A[:,:d,:d]
        Q=np.rint(np.linalg.det(B)).astype(np.int64)
        J=np.rint(np.linalg.inv(B)*Q[:,None,None]).astype(np.int64)
        assert np.all((B@J)==Q[:,None,None]*I)
        assert np.max(np.abs(J))<10**6
        total+=n
        for k in range(n):
            assert 0<Q[k]==det(B[k])
        good=np.where((Q>=comb(r,r//2))&(Q<=limit))[0]
        count+=len(good)
        # Keep only those graphs without a collision in the row lattice.
        for k in good:
            q=int(Q[k])
            T=(S@J[k])%q
            if len({v.tobytes() for v in T})!=len(T): continue
            c=cyclic_generator(J[k],q)
            if c is None:continue
            assert len(set((S@np.array(c[:-1]))%q))==len(S)
            valid+=1
            if best is None or q<best[0]:best=(q,H[k],c)
            if simple(A[k]):
                unfolded+=1
                if loop is None or q<loop[0]:loop=(q,H[k],c)
    assert total==(r-2)**d
    print(f'r={r} graphs={total} q<={limit} candidates={count} valid={valid} need_multiple_deletions={unfolded}')
    print(f'  best={best} best_multiple={loop}',flush=True)

if __name__=='__main__':
    if not __debug__: raise RuntimeError('Enable assertions')
    for r,q in [(3,3),(4,7),(5,11),(6,23),(7,39),(8,81)]:
        check(r,q)
    print('PASS')
