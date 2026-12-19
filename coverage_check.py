"""Exact tests and constructive witnesses for Coverage.md."""
from graphs import graphs, dyck_graphs, numerical
from weighted import labels
from itertools import product
from math import gcd

def solve(h,q,c,v,t):
    if t==-1:
        return [-x for x in solve(h,q,c,-v,1)]
    r=len(c)
    k=((v-t*c[-1])*pow(c[0]-c[-1],-1,q))%q
    def run(R):
        X=[0]*r
        X[0]=R+1-k
        X[-1]=k
        A=[]
        ret=0
        for j,w in enumerate(h):
            z,carry=divmod(X[j],2)
            A.append(1-carry)
            X[j+1]+=z+carry
            if w==-1:
                ret+=z
            else:
                X[w]+=z
        return X[-1],A,ret
    lo,hi=-1,1
    while run(lo)[0]>=1:
        lo*=2
    while run(hi)[0]<1:
        hi*=2
    while hi-lo>1:
        mid=(hi+lo)//2
        if run(mid)[0]<1:lo=mid
        else:hi=mid
    last,A,ret=run(hi)
    assert last==1 and ret==hi
    p=[b-a for a,b in zip([0]+A,A+[t])]
    assert len(p)==r and max(map(abs,p))<=1 and sum(p)==t
    assert sum(x*y for x,y in zip(p,c))%q==v%q
    return p

def coverage(n,construct):
    count=cert=0
    for r in range(2,n+1):
        for h in graphs(r):
            q,c=labels(h,2)
            assert gcd(q,c[0]-c[-1])==1
            mask=(1<<q)-1
            X=1
            for a,b in zip(c,c[1:]):
                v=(a-b)%q
                X|=((X<<v)&mask) | (X>>(q-v))
            assert X==mask
            count+=1
            if r<=construct:
                for v in range(q):
                    for t in [-1,0,1]:
                        solve(h,q,c,v,t)
                        cert+=1
    print(f'All {count} ordered graphs through r={n}: full coverage.')
    print(f'{cert} signed witnesses constructed, every target and t through r={construct}.')

def blocks():
    H=[min(dyck_graphs(r),key=lambda x:(numerical(x),x)) for r in range(3,16,2)]
    tested=0
    for h,g,j in product(H,H,range(-2,3)):
        m,c=labels(h,2)
        n,d=labels(g,2)
        u=[v%m+m*(j*(i+1)+i**2) for i,v in enumerate(c)]
        p=solve(h,m,c,0,1)
        q,rem=divmod(sum(x*y for x,y in zip(p,u)),m)
        assert rem==0
        s=solve(g,n,d,-q,-1)
        vals=u+[m*x for x in d]
        pos=[i for i,x in enumerate(p+s) if x==1]
        neg=[i for i,x in enumerate(p+s) if x==-1]
        assert len(pos)==len(neg)>0
        assert (sum(vals[i] for i in pos)-sum(vals[i] for i in neg))%(m*n)==0
        tested+=1
    print(f'Explicit collisions verified for {tested} products with different lifts.')
if __name__=='__main__':
    if not __debug__: raise RuntimeError('Enable assertions')
    coverage(10,7)
    blocks()
    print('PASS')
