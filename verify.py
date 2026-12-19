"""Run this script next to graphs.py and weighted.py from the cited commit,
or put that checkout on PYTHONPATH. Integer arithmetic, Python 3.10+.
"""
from graphs import graphs, numerical, rounding, dyck_graphs
from weighted import fails, labels
from math import lcm

def compare(h,b,certify=False):
    r=len(h)+1
    # Real values multiplied by an exact common denominator.
    L=2*b-2
    den=b**r
    unit=den*lcm(*range(1,L+1))**r
    after=[unit]+[0]*(r*L+2)
    a=[0]*r
    a[-1]=unit//b
    for i in reversed(range(r-1)):
        a[i]=(a[i+1]+(b-1)*(0 if h[i]<0 else a[h[i]]))//b
    trace=[after]
    for rate in reversed(a):
        prev=after.copy()
        j=0
        while after[j]>rate:
            j+=1
        if j and (b>2 or after[j]<rate):
            lo=max(0,j-b+1)
            hi=j+b-1
            avg,rem=divmod(sum(after[lo:hi]),hi-lo)
            assert not rem
            prev[lo:hi]=[avg]*(hi-lo)
        assert sum(prev)==unit and all(x>=y for x,y in zip(prev,prev[1:]))
        trace.append(prev)
        after=prev
    assert prev[0]<=a[0],(h,b,'root')
    assert 4*L*(L**2-1)*r*prev[0]**3>=unit*max(0,unit-3*L*prev[0])**2
    q,rem=divmod(den*a[0],unit)
    assert not rem and q==(numerical(h) if b==2 else labels(h,b)[0])
    if certify:
        pending=[0]*r
        pending[0]=1
        def visit(i,T,Y):
            F=trace[r-i]
            assert 0<=T<=len(F) and Y>=sum(F[:T]),(h,b,i,T,Y)
            if i==r: return 1
            s=pending[i]
            n=1
            for z in range(s//b,(s+b-1)//b+1):
                if i+1<r:
                    pending[i+1]+=z
                    if h[i]>=0: pending[h[i]]+=(b-1)*z
                n+=visit(i+1,T+b*z-s,Y+a[i]*(b*z-s))
                if i+1<r:
                    pending[i+1]-=z
                    if h[i]>=0: pending[h[i]]-=(b-1)*z
            return n
        return q,visit(0,1,a[0])
    return q,0

def run(b,limit):
    total=ok=nodes=0
    for r in range(2,limit+1):
        smallest=b**r
        for h in graphs(r):
            total+=1
            if (rounding(h) if b==2 else fails(h,b)):continue
            ok+=1
            q,n=compare(h,b,r<=9)
            nodes+=n
            smallest=min(q,smallest)
        if b==2 and r>2:
            best=min((numerical(h) for h in dyck_graphs(r)),default=None)
            print(f'r={r}, min q={smallest}, Dyck minimum={best}',flush=True)
    print(f'b={b}, r<={limit}: {total} graphs, {ok} valid. Verified {nodes} tree nodes through r={min(9,limit)}',flush=True)

if __name__=='__main__':
    if not __debug__: raise RuntimeError('Enable assertions')
    for b,n in ((2,10),(3,9),(4,8),(5,8),(8,8)):
        run(b,n)
    print('PASS')
