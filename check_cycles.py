"""Finite checks for Completion.md and Packing.md. Python 3.10+, NumPy.
Keep the published cyclic.py next to this program.
"""
from itertools import product,combinations,islice
from math import comb
from collections import Counter
import numpy as np
from cyclic import det,cyclic_generator


def family(n):
    w=n-3
    b=lambda i:(1-(-2)**i)//3
    q=abs(7*b(w)-1)
    h=[i+2 for i in range(n-5)]+[n-2,n-1,1,0]
    c=[b(i)%q for i in range(w)]+[a*b(w)%q for a in (4,1,2)]
    return q,h,c


def valid(q,c):
    S=[0]*(len(c)+1)
    mask=(1<<q)-1
    S[0]=1
    for i,t in enumerate(c):
        for j in range(i+1,0,-1):
            x=S[j-1]
            z=((x<<t)&mask)|(x>>(q-t))
            if z&S[j]:return False
            S[j]|=z
    return True


def family_tests():
    for n in range(6,65):
        q,h,c=family(n)
        assert all((2*c[i]-c[i+1]-c[j])%q==0 for i,j in enumerate(h))
        assert (2*c[-1]-c[0]-c[n-3])%q==0 and c[1]==1
        M=2*np.eye(n-1,dtype=object)
        for i,j in enumerate(h):
            if i<n-2:M[i,i+1]-=1
            if j<n-1:M[i,j]-=1
        assert q==det(M)
        if n<=22:
            assert valid(q,c)==(n%2==0)
        if n in (6,8,10,12,14,16,18,20,22):
            print(f'n={n} q={q} q/2^n={q/2**n:.9f} valid')
    print('Presentation and determinant through 64, actual subset checks through 22: PASS')


def cycles(h):
    d=len(h)
    C=[]
    def walk(path):
        i=path[-1]
        for t in (i+1,h[i]):
            if t==path[0]:C.append(frozenset(path))
            elif path[0]<t<d and t not in path:walk(path+[t])
    for i in range(d):walk([i])
    return C


def stabilize(h,C):
    d=len(h)
    p=[0]*(d+1)
    for i in C:
        p[i]-=1
        p[i+1]+=1
        p[h[i]]+=1
    assert min(p)>=0
    while max(p[:-1])>=2:
        i=next(j for j in range(d) if p[j]>=2)
        p[i]-=2
        p[i+1]+=1
        p[h[i]]+=1
    R={j for j in range(d) if p[j]}
    assert len(C)==len(R)+p[d]
    return R,p[d]


def component_checks(h,q,c,stats):
    d=len(h)
    C=cycles(h)
    A=[stabilize(h,t) for t in C]
    stats['cycles']+=len(C)
    for t,(R,k) in zip(C,A):
        assert k>=2 and (sum(c[i] for i in t)-sum(c[i] for i in R)-k*c[d])%q==0
        if len(t)==2:assert t=={d-2,d-1}
    for i,j in combinations(range(len(C)),2):
        if not C[i]&C[j] and abs(A[i][1]-A[j][1])<=1:
            stats['conflicts']+=1
            assert (C[i]&A[j][0]) or (C[j]&A[i][0])
    high={d}|{x for x,v in Counter(list(range(1,d+1))+list(h)).items() if v>2}
    capacity=sum(1 for x in list(range(1,d+1))+list(h) if x in high)
    def pack(start,used,weight,low_count):
        for i in range(start,len(C)):
            t=C[i]
            if t&used:continue
            v=weight+(1<<(d-len(t)))
            u=low_count+int(not (t&high))
            assert 3*v<=2*(1<<d)
            assert 2*u<=capacity
            if used:stats['packings_of_two_or_more']+=1
            pack(i+1,used|t,v,u)
    pack(0,set(),0,0)
    # SCCs are consecutive intervals because of the spine.
    cuts=[0]+[i for i in range(1,d+1) if all(h[j]>=i for j in range(i,d))]
    blocks=[]
    for l,r in zip(cuts,cuts[1:]):
        ids=[j for j,t in enumerate(C) if l<=min(t)<r]
        if not ids:continue
        blocks.append(ids)
        if set.intersection(*(set(C[i]) for i in ids)):
            m=r-l
            M=2*np.eye(m,dtype=object)
            for i in range(l,r):
                for j in (i+1,h[i]):
                    if l<=j<r:M[i-l,j-l]-=1
            x,y=det(M),2**m
            assert 24*m*x**3>=y*max(y-6*x,0)**2
            stats['common_vertex_blocks']+=1
    short=[min(ids,key=lambda j:len(C[j])) for ids in blocks]
    for m,j in enumerate(short):
        k=A[j][1]
        assert len(C[j])>=k+sum(abs(A[t][1]-k)<=1 for t in short[m+1:])
    if len(blocks)>=2:stats['multiple_SCCs']+=1
    if all(len(ids)==1 for ids in blocks):
        stats['simple_SCCs']+=1
        assert 3*q>=1<<d
        num=1<<d
        for j in short:num=num*(2**len(C[j])-1)//(2**len(C[j]))
        assert q==num
    incoming=Counter(list(range(1,d+1))+list(h))
    if max(incoming.values())<=2:
        stats['balanced']+=1
        assert 3*q>=1<<d
        missing=[i for i in range(d+1) for _ in range(2-incoming[i])]
        assert (2*c[d]-sum(c[j] for j in missing))%q==0
        assert len(missing)==2
        # Every single-edge choice must have exactly one cycle.
        count=[0]*(d+1)
        for choices in product((0,1),repeat=d+1):
            a=[(h[i] if choices[i] else i+1) for i in range(d)]+[missing[choices[d]]]
            membership=set()
            seen=set()
            for j in range(d+1):
                if j in seen:continue
                path=[]
                while j not in path and j not in seen:
                    path.append(j)
                    j=a[j]
                if j in path:
                    assert not membership
                    membership=set(path[path.index(j):])
                seen.update(path)
            for j in membership:count[j]+=1
        assert all(x==2*q for x in count)


def exhaustive(n):
    d=n-1
    stats=Counter()
    choices=[[t for t in range(n) if t not in [i,i+1]] for i in range(d)]
    it=product(*choices)
    masks=np.array([[int(k in t) for k in range(d)] for t in combinations(range(n),n//2)],dtype=np.int64)
    I=np.eye(d,dtype=np.int64)
    while H:=list(islice(it,4096)):
        a=np.zeros((len(H),d,n),dtype=np.int64)
        a[:,np.arange(d),np.arange(d)+1]=1
        a[np.arange(len(H))[:,None],np.arange(d),np.array(H)]=1
        B=2*I-a[:,:,:d]
        Q=np.rint(np.linalg.det(B)).astype(np.int64)
        J=np.rint(np.linalg.inv(B)*Q[:,None,None]).astype(np.int64)
        assert np.max(abs(J))<10**6 and np.all(B@J==Q[:,None,None]*I)
        for i,h in enumerate(H):
            q=int(Q[i])
            stats['graphs']+=1
            assert q==det(B[i]) and q>0
            if q<comb(n,n//2):continue
            T=(masks@J[i])%q
            if len(set(v.tobytes() for v in T))!=len(T):continue
            c=cyclic_generator(J[i],q)
            if c is None:continue
            assert valid(q,c)
            stats['valid']+=1
            component_checks(h,q,c,stats)
    assert stats['graphs']==(n-2)**(n-1)
    print(n,dict(stats),flush=True)


if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    family_tests()
    for n in range(3,9):exhaustive(n)
    print('PASS')
