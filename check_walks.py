"""Check the weighted walk model from Appendix A of Classification.md.
Run with Python 3.10 or later and assertions enabled.
"""
from fractions import Fraction as F
from weighted import energy


def mesh(b,W):
    a=F(1,b-1)
    return sorted({x for i in range(W+1) for x in (F(i),i+a)})

def sweep(P,x,idx,a,seq):
    L=P.copy()
    for i in seq:
        j,k=idx[i-1],idx[i+a]
        c=(L[k]-L[j])/(1+a)
        for l in range(j+1,k):
            L[l]=L[j]+c*(x[l]-x[j])
    return L

def check_walk(seq,b):
    r=len(seq)
    W=max(seq)
    a=F(1,b-1)
    x=mesh(b,W)
    idx={t:i for i,t in enumerate(x)}
    P=[min(1,t/a) for t in x]
    q1=sweep(P,x,idx,a,seq)[idx[a]]*b**r
    # Independent weighted graph with edge to the next visit of each index.
    q=b**r
    waiting=[0]*(W+1)
    for i in seq:
        q,rem=divmod(q+waiting[i],b)
        assert not rem
        waiting[i]=(b-1)*q
    assert q==q1 and q%b==1,(seq,b,q,q1)
    energy(r,q,b)
    c0=b**(r-1)
    later=[c0]*(W+1)
    prev=0
    labels=[]
    for j in reversed(range(r)):
        i=seq[j]
        prev,rem=divmod(prev+(b-1)*later[i]+(q if j==0 else 0),b)
        assert not rem
        later[i]=prev
        labels.append(prev%q)
    assert prev==c0
    if b**r<=100000:
        sums={(0,0)}
        for c in labels:
            old=len(sums)
            sums={(s+d,(u+c*d)%q) for s,u in sums for d in range(b)}
            assert len(sums)==b*old
        return 1
    return 0

def walks(b):
    count=mod=0
    level=[[1]]
    for r in range(2,14):
        level=[s+[i] for s in level for i in (s[-1]-1,s[-1]+1) if i>=1]
        for s in level:
            if s[-1]==1:
                mod+=check_walk(s,b)
                count+=1
    print(f'b={b}: {count} graph/interval and energy comparisons, {mod} modular checks',flush=True)

if __name__=='__main__':
    if not __debug__: raise RuntimeError("Enable assertions")
    for b in (2,3,4,5,8):
        walks(b)
    print('PASS')
