"""Exact integer and rational checks for the entropy and Fourier proofs."""
from fractions import Fraction as F
from collections import Counter
from itertools import product
from math import gcd,lcm,prod,factorial,isqrt

if not __debug__: raise RuntimeError("Run without -O")

def A(ms,q):
    return prod(gcd(x,q) for x in ms)

def arithmetic():
    cnt=cnt2=0
    for ms in ((2,4,36),(5,30),(8,8,8),(3,15,105),(6,60,120),(35,), (1,)):
        n=prod(ms)
        k=len(ms)+2
        for q in range(1,81):
            assert A(ms,q)<=q**(k-2)
            assert A(ms,q)==A(ms,gcd(q,lcm(*ms)))
            assert q**k>=A(ms,q)
            for d in range(1,81):
                assert A(ms,q)*A(ms,d)==A(ms,gcd(q,d))*A(ms,lcm(q,d))
                cnt+=1
        # A_q >= n/r^k implies gcd >= B/r^2.
        for r in (1,2,3):
            eligible=[q for q in range(1,81) if q**k<=8**k*n and A(ms,q)*r**k>=n]
            assert len(eligible)<=(8*r*r)**2
            for u,v in product(eligible,repeat=2):
                g=gcd(u,v)
                assert g**k*r**(2*k)>=n and max(u,v)<=8*r*r*g
                cnt2+=1
    print("modular identities",cnt,"order count pairs",cnt2)

def critical():
    # Abstract layer-cake calculation: ordered nonnegative integer weights;
    # every subset with retained weight at most the cap must have a witness.
    count=0
    primes=[2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71]
    Q=prod(primes)
    for weights in ([1]*20,[4]*15+[3,3,2,2,1],[9]*16+[3,3,2,1]):
        cap=max(weights)
        W=sum(weights)
        assert W>=16*cap
        m0=W//(4*cap)
        for mask in range(1<<len(weights)):
            if mask.bit_count()>cap//min(weights): continue
            idx=[i for i in range(len(weights)) if mask>>i & 1]
            if sum(weights[i] for i in idx)>cap:continue
            for m in range(m0,len(weights)+1):
                omitted=[i for i in range(m) if not(mask>>i & 1)]
                if 2*len(omitted)<m:continue
                removed=prod(primes[i] for i in omitted[:(m+1)//2])
                assert removed>=factorial((m+1)//2)
                assert (Q//removed)%prod(primes[i] for i in idx)==0
                count+=1
                break
            else:raise AssertionError
    print("critical family witnesses",count)


def entropy_ge(counts, rhs, scale=1):
    """scale*H(counts/sum) >= log(rhs), by exponentiating exactly."""
    s=sum(counts)
    return F(s**(s*scale),prod(z**(scale*z) for z in counts if z))>=F(rhs)**s

def fold(weights,q):
    out=[0]*q
    for i,w in enumerate(weights):out[i%q]+=w
    return out

def entropy():
    checks=0
    for q in range(2,25):
        long=5*q+3
        for source in ([1,3,7,9],[1,1,1,1,1],[9,0,2,5,1,7]):
            inq=fold(source,q)
            mixed=[sum(inq[(i-j)%q] for j in range(long)) for i in range(q)]
            # 2 H(mixed) >= H(inq)+log q, by counting exponents.
            s=sum(inq)
            den=prod(x**x for x in inq if x)
            assert F((s*long)**(s*long),prod(x**x for x in mixed))**2>=F(q**s*s**s,den)**long
            checks+=1
    # Example in section 7, geometric law of mean 1/3.
    assert F(4,3)**4*3>2**3
    for d in (1,2,4,8):
        for k in (d+1,d+3):
            for x in range(1,11):
                # Enumerate signed laws on [-2,2] at denominator 20.
                # Odd mass x/20, total cost no smaller than Bernoulli.
                # Even moduli other than 2 refine the parity partition.
                for neg in range(x+1):
                    for left in range(21-x):
                        right=(20-x-left)//2
                        p=[left,neg,20-x-left-right,x-neg,right]
                        assert sum(a*abs(i-2) for i,a in enumerate(p))>=x
                        assert fold(p,2)==[20-x,x]
                        for q in (4,6):
                            assert prod(a**a for a in fold(p,q))<=x**x*(20-x)**(20-x)
                if entropy_ge([20-x,x],2**d,k):
                    assert all(entropy_ge(fold([20-x,x],q),2**d,k) for q in (2,4,6))
    print("entropy contraction tests",checks)

def joint():
    b=10000
    for r,sign in [(2938,-1),(2939,1)]:
        assert sign*((r+b)**(r+b)-2**b*b**b*r**r)>0
    assert 5**5<2**12
    checks=0
    for k in range(4,61):
        s=1+isqrt(k-1)
        d=k-s
        ms=(2,)*(d-1)+(2**(2*k-d+1),)
        assert prod(ms)==4**k
        for j in range(2*k+3):
            for m in (1,3,5):
                q=m*2**j
                size=A(ms,q)
                assert size==(1 if j==0 else 2**(d-1+min(j,2*k-d+1)))
                assert (size>2**k)==(j>=s+2)
                checks+=1
    print("joint cost in (1.0876, 1.0878), quotient tests",checks)

def fourier():
    # Compute mean chi-square from endpoint histograms, then by exact character orders.
    for ms in ((2,2),(4,),(2,3),(2,4),(3,3),(3,4)):
        n=prod(ms)
        G=list(product(*(range(m) for m in ms)))
        def order(g):
            return lcm(*(m//gcd(x,m) for x,m in zip(g,ms)))
        ords=Counter(order(g) for g in G)
        weights={v:2+sum(v) for v in product(range(3),repeat=3) if sum(v)<=3}
        mass=sum(weights.values())
        sumsq=0
        for Z in product(G,repeat=3):
            loads=Counter()
            for v,w in weights.items():
                target=tuple(sum(x*y for x,y in zip(row,v))%m for m,row in zip(ms,zip(*Z)))
                loads[target]+=w
            sumsq+=sum(x*x for x in loads.values())
        lhs=F(n*sumsq,n**3*mass**2)-1
        rhs=F(0)
        for q,count in ords.items():
            if q==1:continue
            hits=Counter()
            for v,w in weights.items():hits[tuple(x%q for x in v)]+=w
            rhs+=F(count*sum(c*c for c in hits.values()),mass**2)
        # Second, compute collisions from the index of the image
        # of each difference vector in each cyclic component.
        alt=0
        for v,x in weights.items():
            for w,y in weights.items():
                diffs=[a-b for a,b in zip(v,w)]
                alt+=x*y*prod(gcd(m,*diffs) for m in ms)
        assert lhs==rhs==F(alt,mass**2)-1
        print("orders",ms,"mean chi-square",lhs)
    # Condition uniform product coordinates but retain a dense residue law.
    for q in (2,3,4,5):
        for g in product(range(q),repeat=3):
            if gcd(q,*g)!=1:continue
            for cut in (1,2,3):
                counts=Counter(sum(x*y for x,y in zip(g,v))%q for v in product(range(q),repeat=3) if sum(v)>=cut)
                total=sum(counts.values())
                assert F(q*sum(c*c for c in counts.values()),total**2)-1<=F(q**3-total,total)
    print("critical projections after conditioning OK")

if __name__=="__main__":
    arithmetic()
    critical()
    entropy()
    joint()
    fourier()

