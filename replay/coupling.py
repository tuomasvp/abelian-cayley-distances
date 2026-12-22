"""Exact finite checks of the coupling and amplification in Section 5."""
from itertools import product
from collections import Counter
from math import gcd
if not __debug__:raise RuntimeError('Run without -O')

def root_law(n,D,base):
    # Explicit conditional root law on a cyclic group, including noninvertible D.
    return [(b,y) for b in product(range(D),repeat=len(base))
            for y in range(n) if (D*y-sum(z*t for z,t in zip(base,b)))%n==0]

def check_law(n,D,base):
    pairs=root_law(n,D,base)
    assert len(pairs)==D**len(base)*gcd(n,D,*base)
    assignments=Counter()
    shifts=0
    for z in range(n):
        target=Counter()
        # The indicator stands for a good-set decision depending also on the reserve.
        good=(z%3!=1)
        if good:
            # Base includes 1 so h(X) is easy to choose with a nontrivial reserved carry.
            assert base[0]==1
            for x in range(n):
                e=D*D*(1+(x%2))
                a=((D*x-e*z)%n)+n*(x%2)
                h=(a,)+(0,)*(len(base)-1)
                perm=Counter()
                for b,y in pairs:
                    w=tuple((u+v)//D for u,v in zip(h,b))
                    bp=tuple((u+v)%D for u,v in zip(h,b))
                    wr=e//D
                    yp=(x+y-z*wr-sum(i*j for i,j in zip(base,w)))%n
                    perm[bp,yp]+=1
                    assert (z+x+y-z-yp-z*wr-sum(i*j for i,j in zip(base,w)))%n==0
                    target[(z+x+y)%n]+=1
                    assignments[z,(z+yp)%n]+=1
                assert perm==Counter(pairs)
            assert all(target[v]==len(pairs) for v in range(n))
            shifts+=1
        else:
            for b,y in pairs: assignments[z,(z+y)%n]+=n
    # Conditional on fixed nonreserved columns, primed tuples are uniform after mixing.
    assert all(sum(assignments[z,a] for z in range(n))==n*len(pairs) for a in range(n))
    print("root law",n,D,base,"root pairs",len(pairs),"good tuples",shifts)

def actual_amplification():
    # k=2, B=8, D=2, rho=1/2, T=1. All first entries in {0,4}.
    n,D=64,2
    for directed in (True,False):
        z,r=8,1
        norm=31 if directed else 16
        A=[(a,b) for a in (0,4) for b in range(0 if directed else -norm,norm+1) if abs(a)+abs(b)<=norm]
        def Z(v):return (z*v[0]+r*v[1])%n
        S=set(map(Z,A))
        assert n//2<len(S)<n
        adds={}
        for a,b in product(A,repeat=2):
            h=(a[0]+b[0],a[1]+b[1])
            y=Z(h)
            if y not in adds or h[0]>adds[y][0]:adds[y]=h
        assert len(adds)==n
        # F uses eta=3/4, so the translate's complement is smaller than |ZF|.
        F0=list(product((0,4),range(7)))
        assert n-len(S)<len(set(map(Z,F0)))
        witnesses={}
        for a,u in product(A,F0):
            witnesses[(Z(a)+Z(u))%n]=(a,u)
        assert len(witnesses)==n
        scenarios=0
        nonzero=0
        for x in range(n):
            h=adds[(D*x)%n]
            for (b,),y in root_law(n,D,(r,)):
                w=(h[0]//D,(h[1]+b)//D)
                bp=(h[1]+b)%D
                yp=(x+y-Z(w))%n
                zp=(z+yp)%n
                assert D*yp%n==bp*r%n
                assert (zp+Z(w))%n==(z+x+y)%n
                assert w[0]%D==0 and 0<=w[0]<=4
                if w[0]:nonzero+=1
                hit=set()
                for j in range(n):
                    a,u=witnesses[(j-z-x-y)%n]
                    i0=a[0]+u[0]+w[0]
                    i1=a[1]+u[1]+w[1]
                    assert i0%D==0
                    corr=(i0//D)*bp
                    assert 0<=corr<=12
                    assert (zp*(1+i0)+r*(i1-corr))%n==j
                    if directed:assert min(1+i0,i1-corr+12)>=0
                    hit.add((zp*(1+i0)+r*(i1-corr+12))%n)
                assert len(hit)==n
                scenarios+=1
        assert nonzero
        print("amplification",("directed" if directed else "undirected"),"before",len(S),"after",n,"cases",scenarios,"nonzero carries",nonzero)

def multi_reserved():
    # The two reserved coordinates use different roots sharing the same nonreserved column.
    n,D=12,2
    checks=0
    for z0,z1 in product(range(n),repeat=2):
        for (b0,y0),(b1,y1) in product(root_law(n,D,(2,)),repeat=2):
            for a,b in product((0,2,4,6),repeat=2):
                correction=(a//D)*b0[0]+(b//D)*b1[0]
                assert ((z0+y0)*a+(z1+y1)*b-2*correction-z0*a-z1*b)%n==0
                checks+=1
    print("two-reserve corrections",checks)

for p in [(4,2,(1,1)),(6,3,(1,4)),(8,4,(1,6)),(9,3,(1,)),(10,3,(1,5)),(12,6,(1,2))]:
    check_law(*p)
actual_amplification()
multi_reserved()


def directed_repair():
    # n=322, k=2, D=4, T=1, rho=9/10, eta=1/2.
    # All constants involving B=sqrt(n) are checked by squaring.
    n,D,z=322,4,10
    assert (16*10)**2<=81*n<(17*10)**2
    assert 16**2<=n<18**2 and (48*10)**2<=27**2*n<(49*10)**2
    def Z(v):return (z*v[0]+v[1])%n
    pairs=root_law(n,D,(1,))
    assert len(pairs)==4
    for radius,directed in ((162,True),(86,False)):
        A=[(a,b) for a in (0,16) for b in range(0 if directed else -radius,radius+1) if abs(b)+a<=radius]
        F0=list(product((0,16),range(9)))
        S=set(map(Z,A))
        assert 0<n-len(S)<len(set(map(Z,F0)))<n//2
        def reps(other):
            r={}
            for (a,b),(c,d) in product(A,other):
                v=(a+c,b+d)
                g=Z(v)
                if g not in r or r[g][1]>v[1]:r[g]=v
            assert len(r)==n
            return r
        witness,adds=reps(F0),reps(A)
        nonzero=total=negative=0
        for x in range(n):
            h=adds[(D*x)%n]
            perm=Counter()
            for (b,),y in pairs:
                w=h[0]//D,(h[1]+b)//D
                bp=(h[1]+b)%D
                yp=(x+y-Z(w))%n
                perm[(bp,),yp]+=1
                zp=(z+yp)%n
                assert (zp+Z(w))%n==(z+x+y)%n
                hit=set()
                for g,(a0,a1) in witness.items():
                    a=a0+w[0]
                    assert a%D==0
                    corr=(a//D)*bp
                    assert 0<=corr<=48
                    nonzero+=int(corr>0)
                    total+=1
                    u1=a1+w[1]-corr
                    if directed:
                        negative+=int(u1<0)
                        assert min(1+a,u1+48)>=0
                    new=((1+a)*zp+u1+48)%n
                    assert new==(g+z+x+y+48)%n
                    hit.add(new)
                assert len(hit)==n
            assert perm==Counter(pairs)
        assert nonzero and (not directed or negative>0)
        print("repair",("directed" if directed else "undirected"),"before",len(S),"after",n,"identities",total,"nonzero corrections",nonzero,"directed repairs",negative)

directed_repair()
