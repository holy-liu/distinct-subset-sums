"""Exact search for equal-size subset injectivity in cyclic groups.
Uses only the standard library. Run without -O.
"""
from math import gcd,comb
from itertools import combinations
import sys

def valid(a,q):
    return all(len({sum(S)%q for S in combinations(a,k)})==comb(len(a),k)
               for k in range(1,len(a)//2+1))

def find(n,q):
    # Normalize by a pair with minimal positive gcd of difference and q.
    # Require the third entry to be minimal over every such normalization.
    mask=(1<<q)-1
    units=[k for k in range(1,q) if gcd(k,q)==1]
    mult=[[] for _ in range(q)]
    for d in range(1,q):
        mult[d]=[k for k in units if d*k%q==gcd(d,q)]
        assert mult[d]
    def rot(S,k):
        return ((S<<k)&mask)|(S>>(q-k))
    def add(D,x):
        # D[j] contains all signed sums of imbalance j. The future
        # collision set is D[1]. D[-1] is kept in the same dictionary.
        return {j:D.get(j,0)|rot(D.get(j-1,0),x)|rot(D.get(j+1,0),q-x)
                for j in range(-len(D)//2,(len(D)+1)//2+1)}
    counts=[0]*(n+1)
    def dfs(a,D,cand):
        counts[len(a)]+=1
        need=n-len(a)
        cand &= ~D[1]
        if cand.bit_count()<need:return None
        if need==1:
            ans=a+[(cand&-cand).bit_length()-1]
            assert valid(ans,q)
            return ans
        while cand.bit_count()>=need:
            bit=cand&-cand
            cand^=bit
            x=bit.bit_length()-1
            good=cand
            for y in a:
                good &= compat[y][x]
            good &= rot(keep,x)
            if good.bit_count()+1<need:continue
            ans=dfs(a+[x],add(D,x),good)
            if ans:return ans
    for g in range(1,q//n+1):
        if q%g:continue
        keep=sum(1<<i for i in range(1,q) if gcd(i,q)>=g)
        init=add(add({0:1},0),g)
        triple=rot(keep,g)&keep&~init[1]&~((1<<(g+1))-1)
        # compat[y][x] keeps all z such that the triple y,x,z cannot
        # be normalized to 0,g,k with 0<k<the chosen third entry.
        compat=[[mask]*q for _ in range(q)]
        def ban(t):
            for h in units:
                s=(h*t)%q
                for y in range(q):
                    x=(y+(h*g))%q
                    z=(y+s)%q
                    for u,v,w in ((y,x,z),(y,z,x),(x,z,y)):
                        compat[u][v]&=~(1<<w)
                        compat[v][u]&=~(1<<w)
        # Include inverse images of (0,g,t) under every unit multiplier.
        # For g>1 the orbit can include several differences of gcd g.
        for t in range(g+1,q):
            if triple>>t&1 and compat[0][g]>>t&1:
                cand=triple&~((1<<(t+1))-1)
                cand &= compat[0][g]&compat[0][t]&compat[g][t]
                for y in (0,g,t): cand &= rot(keep,y)
                ans=dfs([0,g,t],add(init,t),cand)
                if ans:return ans,counts
            ban(t)
            if (triple&compat[0][g])>>(t+1)==0:break
    return None,counts

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Please enable assertions')
    n=int(sys.argv[1]) if len(sys.argv)>1 else 8
    low=int(sys.argv[2]) if len(sys.argv)>2 else comb(n,n//2)
    high=int(sys.argv[3]) if len(sys.argv)>3 else 76
    for q in range(low,high+1):
        sol,counts=find(n,q)
        print(n,q,sol,counts,flush=True)
        if sol:break
