"""Independent checks of all reported finite witnesses; no dependencies."""
from itertools import combinations
from math import gcd,comb
from pathlib import Path
from functools import reduce

cases={
 3:(3,[0,1,2]),
 4:(6,[0,1,2,4]),
 5:(11,[0,1,2,4,7]),
 6:(20,[0,1,2,4,7,13]),
 7:(39,[0,1,2,4,7,21,32]),
 8:(76,[0,1,2,4,7,21,41,69]),
 9:(147,[0,1,2,4,27,52,58,89,103])
}
cyclic=[
 (6,[2,3,1],[3,2,4,0]),
 (20,[2,4,5,1,0],[6,5,7,14,3,0]),
 (76,[2,3,4,6,7,1,0],[26,11,41,57,25,50,13,0])
]

def test(q,a):
    for k in range(len(a)+1):
        assert len({sum(t)%q for t in combinations(a,k)})==comb(len(a),k)

def fixedpoint(q,h,c):
    d=len(h)
    assert all((2*c[i]-c[i+1]-c[j])%q==0 for i,j in enumerate(h))
    assert reduce(gcd,[q,*[x-c[-1] for x in c]])==1
    # Find one generating difference for the test.
    k,l=next((i,j) for i,j in combinations(range(d+1),2) if gcd(q,c[i]-c[j])==1)
    for v in range(q):
        x=[0]*(d+1)
        x[k]=v*pow(c[k]-c[l],-1,q)%q
        x[l]=-x[k]
        # Start above a subsolution constructed by geometric growth.
        import fractions
        F=fractions.Fraction
        series=[F(1)]*d
        w=[F(0)]*d
        # Construct v with (I-P^T)v>0 by finite geometric summation.
        while max(series)>=1:
            w=[a+b for a,b in zip(w,series)]
            out=[F(0)]*(d+1)
            for i,j in enumerate(h):
                out[i+1]+=series[i]/2
                out[j]+=series[i]/2
            series=out[:-1]
        scale=1
        while not all((1-s)*scale>q+d+3 for s in series):
            scale*=2
        z=[int(-u*scale) for u in w]
        while True:
            y=[-a for a in x]
            y[0]+=1
            for i,j in enumerate(h):
                y[i+1]+=(z[i]+1)//2
                y[j]+=z[i]//2
            if z==y[:-1]:break
            assert all(p<=t for p,t in zip(z,y))
            z=y[:-1]
        assert y[-1]==1
        assert sum((1-t%2)*(c[i]-c[i+1]) for i,t in enumerate(z))%q==v

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Please enable assertions')
    for n,(q,a) in cases.items():
        test(q,a)
        print(f'{n} labels modulo {q}: {2**n} subsets checked')
    for q,h,c in cyclic:
        test(q,c)
        fixedpoint(q,h,c)
        print(f'Cyclic example mod {q}: all midpoint equations and {q} fixed-point witnesses verified.')
    for name,n in [('check8.log',8),('check9.log',9),('plain9.log',9)]:
        entries=Path(name).read_text(encoding="utf-8-sig").splitlines()
        q,a=cases[n]
        rows=[list(map(int,z.split('|')[0].split())) for z in entries]
        assert [x[1] for x in rows]==list(range(comb(n,n//2),q+1))
        assert all(x==[n,x[1],0] for x in rows[:-1])
        assert rows[-1][:3]==[n,q,1] and len(rows[-1][3:])==n
        test(q,rows[-1][3:])
        print(name,'covers exactly',comb(n,n//2),'through',q)
    print('PASS')
