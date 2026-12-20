"""Checks of the weighted collision criterion and of the energy inequality.
Run beside graphs.py with assertions enabled. Integers only.
"""
from graphs import graphs,dyck_graphs
from math import gcd


def fails(h,b):
    rem=[0]*(len(h)+1)
    def visit(i,spine,ret):
        s=spine+rem[i]
        if i==len(h):
            return ret>0 and s<b
        j=h[i]
        for z in range(s//b,(s+b-1)//b+1):
            if j>=0:
                rem[j]+=(b-1)*z
            lost=visit(i+1,z,ret+((b-1)*z if j<0 else 0))
            if j>=0:
                rem[j]-=(b-1)*z
            if lost:
                return True
        return False
    return visit(0,1,0)


def labels(h,b):
    # Backward equations for all but the source determine c. The source
    # equation then gives the modulus independently of the rounding test.
    c=[0]*(len(h)+1)
    c[0]=b**len(h)
    c[-1]=c[0]*(b-1)//b
    for j in range(len(h)-1,0,-1):
        w=c[h[j]] if h[j]>=0 else c[0]
        c[j],rem=divmod(c[j+1]+(b-1)*w,b)
        assert rem==0
    q=b*c[0]-c[1]-(b-1)*(c[h[0]] if h[0]>=0 else c[0])
    assert q>0 and gcd(q,b)==1
    return q,c


def direct(q,c,b):
    states={(0,0)}
    for a in c:
        old=len(states)
        states={(s+d,(v+d*a)%q) for s,v in states for d in range(b)}
        if len(states)<old*b:
            return False
    return True


def energy(r,q,b):
    # Multiply (A.1) by 12 b(b-1) b**(3r)
    power=b**r
    assert 12*b*(b-1)*r*q**3 >= power*max(0,power-3*b*q)**2


def run(b,n,limit):
    count=direct_count=valid=simple=0
    for r in range(2,n+1):
        expected=dyck_graphs(r)
        for h in graphs(r):
            count+=1
            ok=not fails(h,b)
            q,c=labels(h,b)
            if r<=limit:
                assert direct(q,c,b)==ok,(h,b,q)
                direct_count+=1
            if not ok:
                continue
            valid+=1
            if len({i for i in h if i>=0})==sum(i>=0 for i in h):
                expected.remove(h)
                energy(r,q,b)
                simple+=1
        assert not expected
    print(f'b={b}, r<= {n}: {count} graphs, {valid} valid, {simple} restricted valid, {direct_count} independent checks through r={limit}',flush=True)


def long_sweep(b):
    # A long walk with a genuinely positive right-hand side of (A.1).
    width=8
    passes=24*b
    word=(list(range(width))+list(range(width-2,0,-1)))*passes+[0]
    q=b**len(word)
    waiting=[0]*width
    for i in word:
        q,rem=divmod(q+waiting[i],b)
        assert not rem
        waiting[i]=(b-1)*q
    assert 3*b*q<b**len(word)
    energy(len(word),q,b)
    print(f'Nonzero energy bound checked at b={b}, r={len(word)}',flush=True)


def examples():
    for h,only_binary in [((5,5,5,-1,7,7,-1),False),((4,4,4,-1,6,8,8,-1),True)]:
        for b in range(2,21):
            q,c=labels(h,b)
            ok=(b==2)==only_binary
            assert ok== (not fails(h,b))
            if b<=3:
                assert ok==direct(q,c,b)
                if not ok:
                    u,v,target,expected=('122200000','000012112',1506,5293) if only_binary else ('11110000','00001111',39,91)
                    assert q==expected and sum(map(int,u))==sum(map(int,v))
                    for d in [u,v]:
                        assert sum(int(x)*y for x,y in zip(d,c))%q==target
                    print(f'Example b={b}, modulus={q}: {u} and {v} give residue {target}')
    print('Both radix examples verified for b=2 through 20')

if __name__=='__main__':
    if not __debug__: raise RuntimeError("Enable assertions")
    examples()
    for b,n,k in [(2,9,8),(3,9,7),(4,9,6),(5,9,6),(8,9,5)]:
        run(b,n,k)
        long_sweep(b)
    print('PASS')
