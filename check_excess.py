"""Check Excess.md with integers only. Python 3.10+, standard library."""
from collections import Counter
from itertools import combinations, combinations_with_replacement, product, permutations
from math import factorial


def order_away_from_cut(G, cut):
    left=set(range(len(G)))-cut
    result=[]
    while left:
        sources=left-{j for i in left for j in G[i]}
        if not sources:return None
        result+=sorted(sources)
        left-=sources
    return result


def determinant(A):
    n=len(A)
    ans=0
    for p in permutations(range(n)):
        t=(-1)**sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))
        for i,x in enumerate(p):
            t*=A[i][x]
        ans+=t
    return ans


def check(G,stats,all_cuts=True):
    d=len(G)
    # Only test graphs with a path to the sink from each vertex.
    reachable={d}
    for _ in G:reachable.update(i for i,x in enumerate(G) if set(x)&reachable)
    if len(reachable)!=d+1:return
    indeg=Counter(x for row in G for x in row)
    b=sum(max(x-2,0) for x in indeg.values())
    B=[[2*(i==j)-row.count(j) for j in range(d)] for i,row in enumerate(G)]
    q=determinant(B)
    assert 0<q<=1<<d
    stats['graphs']+=1
    for k in range(d+1):
        found=False
        for F in combinations(range(d),k):
            topo=order_away_from_cut(G,set(F))
            if topo is None:continue
            found=True
            stats['cuts']+=1
            assert (q<<((b+2)*k))*factorial(k)>=1<<d
            # Each row of P is scaled by 2^d. Interior vertices do not repeat.
            P=[]
            for i in F:
                flow=[0]*(d+1)
                flow[i]=1<<d
                for j in [i]+topo:
                    x,y=G[j]
                    u=flow[j]
                    assert u%2==0
                    flow[j]=0
                    flow[x]+=u//2
                    flow[y]+=u//2
                assert sum(flow)==1<<d
                P.append([flow[j] for j in F])
            M=[[(1<<d)*(i==j)-row[j] for j in range(k)] for i,row in enumerate(P)]
            assert determinant(M)*(1<<d)==q*(1<<(d*k))
            for m in range(1,k+1):
                for S in combinations(range(k),m):
                    escaped=(m<<d)-sum(P[i][j] for i in S for j in S)
                    assert (escaped<<(b+2))>=1<<d
                    stats['subset_cuts']+=1
        if found and not all_cuts:break


if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    for d in range(1,5):
        stats=Counter()
        options=[list(combinations_with_replacement([x for x in range(d+1) if x!=i],2)) for i in range(d)]
        for G in product(*options):check(G,stats)
        print('n',d+1,'loopless, parallel allowed, all cuts',dict(stats))
    print('PASS')
