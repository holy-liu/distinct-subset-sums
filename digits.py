"""Independent finite checks of DigitSums.md, Python 3.10+, standard library.
Widths for the stage tests include nonintegers. Assertions must be enabled.
"""
from fractions import Fraction as F
from math import isqrt, ceil
from itertools import product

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

def stage(b,w,J):
    a=F(1,b-1)
    eps=F(1,10)
    v2=w*w+J*a*(1+a)
    den=10**12
    v=F(1+isqrt(int(v2*den**2)),den)
    W=ceil(v)
    assert (W-1)**2<v2<=W**2
    x=mesh(b,W)
    idx={t:i for i,t in enumerate(x)}
    P=[1-max(0,1-t/w)**2 for t in x]
    T=[F(0)]*len(x)
    prob=[eps+max(0,i/w*(1-i/w)) for i in range(1,W+1)]
    lo=F(0)
    for hi in sorted(set(prob)|{F(1)}):
        active=[i+1 for i,p in enumerate(prob) if p>=hi]
        seq=[]
        for _ in range(J):
            seq.extend(active)
            active.reverse()
        out=sweep(P,x,idx,a,seq)
        for j,t in enumerate(out):
            T[j]+=(hi-lo)*t
        lo=hi
    assert T[-1]==1
    # A rational overestimate of v gives a stricter test.
    for j,t in enumerate(x):
        assert T[j]<=1-max(0,1-t/v)**2,(b,w,J,t,float(T[j]-1+max(0,1-t/v)**2))
    print(f'Exact stage b={b}, w={w}, J={J}: PASS',flush=True)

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
        if b**r<=7000:
            vals={0}
            for c in [q]+[(b+(b-1)*r)*q+t for t in labels]:
                old=len(vals)
                vals={u+d*c for u in vals for d in range(b)}
                assert len(vals)==b*old
            return 1,1
        return 1,0
    return 0,0

def walks(b):
    count=mod=pad=0
    level=[[1]]
    for r in range(2,14):
        level=[s+[i] for s in level for i in (s[-1]-1,s[-1]+1) if i>=1]
        for s in level:
            if s[-1]==1:
                m,p=check_walk(s,b)
                count+=1
                mod+=m
                pad+=p
    print(f'b={b}: {count} graph/interval comparisons, {mod} modular and {pad} padded exhaustions',flush=True)

def join(b):
    a=F(1,b-1)
    x=mesh(b,4)
    idx={t:i for i,t in enumerate(x)}
    P=[min(1,t/a) for t in x]
    def run(s):
        return sweep(P,x,idx,a,s)
    seq=[(1,)+s for s in product(range(1,5),repeat=2)]
    for u,v in product(seq,repeat=2):
        p,q=run(u),run(v)
        y=run(u+v[::-1])
        assert y[idx[a]]==a*sum((p[i]-p[i-1])*(q[i]-q[i-1])/(x[i]-x[i-1]) for i in range(1,len(x)))
        path=[1]
        for i in u+v[::-1]:
            while path[-1]!=i:
                path.append(path[-1]+(1 if path[-1]<i else -1))
        assert all(z<=t for z,t in zip(run(path),y))
    print(f'b={b}: {len(seq)**2} join and insertion checks',flush=True)

if __name__=='__main__':
    if not __debug__: raise RuntimeError("Enable assertions")
    for b in (2,3,4,5,8):
        walks(b)
        join(b)
    for b,w,J in [(2,F(481,4),1),(3,F(289,2),2),(3,F(641,4),3),
                  (4,F(511,3),2),(5,F(769,4),3),(8,F(2001,7),4)]:
        stage(b,w,J)
    print('PASS')
