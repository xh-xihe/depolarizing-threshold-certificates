"""Finite, rank-two, permutation-symmetric qubit inputs.
Verify the signs for fixed integer Dicke amplitudes using python-flint 0.9.0.
The mod-three family follows Henry and Togawa-Sakico. See README for details.
"""
from pathlib import Path
from fractions import Fraction as Q
import json,sys,math
from math import comb,isqrt,prod
from functools import lru_cache
from flint import arb,ctx,fmpz,fmpz_mat,fmpz_poly as Poly
if not __debug__:raise RuntimeError("Run without -O")
ctx.prec=180
S = 1 << 128
U = 10**24
LOW = -145
HIGH = 125
def check(ok):
    if not ok:
        raise ArithmeticError("grid verification failed")

def characteristic(R,w,tr):
    n=len(w)
    check(tr>0 and min(w)>0 and n==len(R))
    T=[[0]*n for i in w]
    for i in range(n):
        for j in range(i,n):
            x=R[i][j]
            check(x*w[i]==R[j][i]*w[j])
            v=isqrt((x*S)**2*w[i]//(tr*tr*w[j]))
            T[i][j]=T[j][i]=v if x>=0 else -v
        T[i][i]+=n
    coeff=(-fmpz_mat(T)).charpoly()
    check(len(coeff)==n+1 and min(coeff)>=0 and coeff[n]==1)
    return coeff

@lru_cache(None)
def nodes(prec):
    h=(arb(3)/2).log()
    z=2*arb.pi()**2/h
    r=(-z).exp()
    eps=4*z*r/((1-r*r)*(1-r)**2)
    ts=[]
    for j in range(LOW,HIGH+1):
        # t*S = numerator / denominator
        x=fmpz(3)**max(j,0) << (128-j)
        y=fmpz(3)**max(-j,0)
        t=arb(x)/y/S
        ts.append((x,y,t))
    return h,h/arb(2).log(),eps,ts

def homogeneous(P,x,y):
    if y==1:
        return P(x)
    v=1
    power=y
    for i in range(len(P)-2,-1,-1):
        v=v*x+power*P[i]
        power*=y
    return v

def int_bounds(a,b):
    check(a.is_finite() and b.is_finite())
    return int((a*U).lower().floor().unique_fmpz()),int((b*U).upper().ceil().unique_fmpz())


def add(v):
    return [a+b for a,b in zip(v,v[1:])]
def lines(n,words,mod,res):
    # A number divided by sqrt(C(n,j)) is rounded on a common dyadic grid.
    prec=n//2+171
    A=[[int(math.copysign(1,x))*isqrt((x<<prec)**2//comb(n,i)) for i,x in enumerate(z)] for z in words]
    norm=sum(comb(n,i)*x*x for z in A for i,x in enumerate(z))
    assert norm>0
    T=[{} for j in range(n+1)]
    for delta in range(n+1):
        for c in range(2):
            for e in range(2):
                if (delta+res[c]-res[e])%mod:continue
                L=[A[c][i]*A[e][i+delta] for i in range(n-delta+1)]
                if not any(L):continue
                for s in range(n,delta-1,-2):
                    assert len(L)==s+1-delta
                    T[s].setdefault(delta,[]).append((c,e,L))
                    if s>=delta+2:L=add(add(L))
    return norm,T
def matrices(n,p,word,res,mod):
    # A row with i ones and a column summed over all words of weight j.
    # For j>=i, strip off y^(j-i) and keep the polynomial in x*y.
    assert all(len(z)==n+1 and all(type(x)==int and (not x or i%mod==r) for i,x in enumerate(z)) for r,z in zip(res,word,strict=True))
    noise=2*p/3;a=noise.denominator-noise.numerator;b=noise.numerator;c=a-b
    assert a>b>0
    norm,T=lines(n,word,mod,res)
    den=norm*(a+b)**n
    AA=Poly([a,b]);BB=Poly([b,a])
    row=[[Poly([1])]]
    for s in range(n+1):
        if s:
            first=[row[0][j]*AA+(row[0][j-1]*c if j else 0) for j in range(s)]+[row[0][-1]*c]
            # P_s(i,j) = (b+a*t) P_(s-1)(i-1,j-1) + c*t P_(s-1)(i-1,j)
            row=[first]+[[v[j]*BB+(v[j+1].left_shift(1)*c if j+1<len(v) else 0) for j in range(len(v))] for v in row]
        if (n-s)%2:continue
        f=(n-s)//2;M=(comb(n,f)-(comb(n,f-1) if f else 0))*(a*b)**f
        W=[comb(s,i) for i in range(s+1)]
        L=s+1;R=[[0]*(2*L) for _ in range(2*L)]
        for gap,vals in T[s].items():
            for i in range(L-gap):
                j=i+gap
                v=list(map(int,row[i][gap].coeffs()))
                assert len(v)==L-gap
                for r,t,u in vals:
                    x=sum(a1*b1 for a1,b1 in zip(v,u))
                    nr,nt=i+r*L,j+t*L
                    R[nr][nt]=x
                    if i<j:
                        assert (x*W[i])%W[j]==0
                        R[nt][nr]=x*W[i]//W[j]
        B=[[R[i][j]+R[L+i][L+j] for j in range(L)] for i in range(L)]
        tr=sum(B[i][i] for i in range(L))
        assert tr>0
        T[s].clear()
        yield s,M,den,tr,W,B,R
def entropy(M,w,idx,tr):
    # Use the log-determinant quadrature, sector by sector.
    n=len(w)
    assert sum(M[i][i] for i in range(n))==tr
    assert len(idx)==n and not any(M[i][j] for i in range(n) for j in range(n) if idx[i]!=idx[j])
    polys=[]
    for r in sorted(set(idx)):
        ii=[j for j,v in enumerate(idx) if v==r]
        polys.append(characteristic([[M[i][j] for j in ii] for i in ii],[w[i] for i in ii],tr))
    h,factor,eps,ts=nodes(ctx.prec)
    value=arb(0)
    for a,b,t in ts:
        m=a**(n-1)*(a+b*S)
        z=prod(homogeneous(P,a,b) for P in polys)
        assert z>=m
        value+=t*(arb(z)/m).log()
    delta=arb(2*n*n*len(ts))/S
    tails=ts[0][2]*n*(2*(arb(2).log()-LOW*h)+6*h)+1/ts[-1][2]
    return factor*(value-delta)/(1+eps),factor*(value+tails)/(1-eps)

def verify(data):
    n,mu,width,cut=data["n"],data["mu"],data["width"],data["cut"]
    assert 2<=n<=240 and mu>0 and width>0 and cut<=n
    v=[[0]*(n+1) for _ in range(2)]
    for k in range(cut+1):
        if k%3==2:continue
        tweak={0:1170,1:1060,3:1008,4:1002}.get(k,1000)
        # width is given in hundredths.
        q=(arb(-5000*(k-mu)**2)/(mu*width**2)).exp()*tweak*10**6
        v[k%3][k]=int((q+arb(1)/2).floor().unique_fmpz())
    assert v==data["words"]
    p=Q(data['p_1e8'],10**8)
    total=lo=hi=0
    for s,mul,den,tr,w,b,r in matrices(n,p,v,[0,1],3):
        l1,h1=entropy(b,w,[i%3 for i in range(s+1)],tr)
        l2,h2=entropy(r,2*w,[(i-j)%3 for j in (0,1) for i in range(s+1)],tr)
        a,z=int_bounds(l1-h2,h1-l2)
        assert a<=z
        total+=tr*mul
        lo+=tr*mul*a
        hi+=tr*mul*z
        if s%40==0:print("sector",s,flush=True)
    assert total==den
    lo,hi=lo//den-1,-((-hi)//den)+1
    print("n =",n,"p =",str(p),"interval",lo,hi,"times 10^-24 bits per block",flush=True)
    assert data["lo"]<=lo<=hi<=data["hi"]
    assert (data["lo"]>0 or data["hi"]<0)
    return lo,hi

if __name__=='__main__':
    rows=json.loads(Path(__file__).with_name("inputs.json").read_bytes())
    if sys.argv[1:]:
        rows=[z for z in rows if str(z['n'])+'_'+str(z['p_1e8']) in sys.argv[1:]]
    assert rows
    for z in rows:verify(z)
    print("PASS",len(rows))
