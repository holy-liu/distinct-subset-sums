"""Independent finite checks only. Python 3.10+, standard library.
The proof in Odd17.md covers unbounded magnitudes without these tests.
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations as choose, product
from math import comb


@lru_cache(None)
def affine(X):
    for k in range(2, len(X)//2+1):
        if len({sum(Y) for Y in choose(X, k)}) != comb(len(X), k):
            return False
    return True


def common_triples():
    for n in (5, 6, 7, 8):
        shapes=Counter()
        for part in choose(range(1, 19), n-1):
            X=(0,)+part
            if any(affine(Y) for Y in choose(X,5)):
                continue
            L=set.intersection(*[{sum(t) for t in choose(Y,3)}
                                 for Y in choose(X,4) if affine(Y)])
            shapes[len(L)]+=1
            assert n<=7 and len(L)<=(3 if n==5 else 0)
        print('size',n,'normalized shapes without affine five, by common triple count',dict(shapes))


# Compute the permitted outside values from scratch, by the ternary span.
# Removing points and adjoining a sixth point both preserve the need
# for the outside value to lie in every such five-point span.
@lru_cache(None)
def candidates(Y):
    if not affine(Y):return None
    possible={sum(x*c for x,c in zip(Y,C)) for C in product((-1,0,1),repeat=5)}
    return {b for b in possible if (b-Y[0])%8==4}


def one_class():
    for r in (1,5):
        for n in range(9,15):
            count=retained=0
            maximum=-1
            for tail in choose(range(-7,8),n-1):
                # Use -8 as the least index. Repeat below with other origins.
                A=tuple(r+8*z for z in (-8,)+tail)
                count+=1
                if any(affine(Y) for Y in choose(A,6)):
                    continue
                retained+=1
                for shift in (0,24,88):
                    pool=None
                    for X in choose(A,5):
                        Y=tuple(x+shift for x in X)
                        S=candidates(Y)
                        if S is not None:
                            pool=S.copy() if pool is None else pool&S
                            if not pool:break
                    assert pool is not None and len(pool)+n<=16
                    maximum=max(maximum,len(pool))
            print('residue',r,'size',n,'tested',count,'without affine six',retained,
                  'max common outside candidates',None if maximum<0 else maximum)
            affine.cache_clear()
            candidates.cache_clear()


def extract(A, k, sums=1):
    if k==0:return ()
    for i,x in enumerate(A[:len(A)-k+1]):
        other=sums<<x
        if sums&other:continue
        sub=extract(A[i+1:],k-1,sums|other)
        if sub is not None:return (x,)+sub
    return None


def odd_sets():
    total=0
    for A in choose(range(1,46,2),17):
        D=extract(A,6)
        assert D is not None and len(D)==6 and set(D)<=set(A)
        assert len({sum(T) for k in range(7) for T in choose(D,k)})==64
        total+=1
    assert total==comb(23,17)
    print('17-subsets of first 23 positive odds, witnesses verified',total)


if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    common_triples()
    affine.cache_clear()
    one_class()
    odd_sets()
    print('PASS')
