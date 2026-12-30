"""Exact arithmetic replay for an explicit, real, rank-at-most-two state on 2m qubits.
Take amplitude u[k] on each word with k occupied pairs, u[m-k] on the second column.
The whole two-column array has one shared normalization. No orthogonality assumed."""
S=1<<50
U=1<<68
delta=1<<41
def dot(a,b):return sum(x*y for x,y in zip(a,b,strict=True))

def ln02(x):
    # Floor each positive term in 2*atanh(t), 0<=t<=1/3.
    # 28 terms, truncation below one unit at precision 2^-68.
    a=x-S;b=x+S
    assert 0<=a*3<=b
    lo=sum((2*U*pow(a,k))//(k*pow(b,k)) for k in range(1,56,2))
    return lo,lo+29
L,H=ln02(2*S)
def negxlog(x):
    if not x:return 0
    j=50-(x.bit_length()-1)
    lo,hi=ln02(x<<j)
    low=x*(j*U-(hi*U+L-1)//L)//S
    high=(x*(j*U-(lo*U)//H)+S-1)//S
    assert 0<=high-low<=256
    return (low+high)//2
def scaled(y,d):return [y[0]*10**13//d,-((-y[1]*10**13)//d)]

from functools import lru_cache
from math import comb,gcd
import sys,gzip,json
from pathlib import Path
V=1<<80

def kernel(m,p,u):
    assert 1<=m<=42 and len(u)==m+1 and all(type(t)==int for t in u)
    assert type(p)==int and 0<p<25000000
    a=300000000-2*p;b=2*p
    g=gcd(a,b);a//=g;b//=g
    A=a*a;B=b*b;T=(a-b)**2
    val=[u,u[::-1]]
    den=2*sum(comb(m,i)*x*x for i,x in enumerate(u))*(a+b)**(2*m)
    assert den>0
    for f in range(m+1):
        r=m-f
        @lru_cache(None)
        def poly(x,y):
            coeff=[comb(f,j) for j in range(f+1)]
            for k in range(x+y):
                c,d=(B,A) if k<x else (A,B)
                coeff=[c*i+d*j for i,j in zip(coeff+[0],[0]+coeff)]
            return coeff
        @lru_cache(None)
        def entry(c,d,i,j,s):
            dist=i+j-2*s
            assert 0<=dist<=r and 0<=s<=min(i,j) and i+j-s<=r
            q=poly(s,r-dist-s)
            return T**dist*sum(x*val[c][i-s+t]*val[d][j-s+t] for t,x in enumerate(q))
        for z in range(r//2+1):
            N=r-2*z
            mult=comb(m,f)*(2*a*b)**f*(comb(r,z)-(comb(r,z-1) if z else 0))
            weights=[comb(N,j) for j in range(N+1)]
            def row(c,i,d,j):
                return sum((-1)**l*comb(z,l)*comb(i,k)*comb(N-i,j-k)*entry(c,d,i+z,j+z,z-l+k)
                         for l in range(z+1) for k in range(max(0,j+i-N),min(i,j)+1))
            ids=[(c,i) for c in (0,1) for i in range(N+1)]
            M=[[row(c,i,d,j) for d,j in ids] for c,i in ids]
            Y=[[M[i][j]+M[i+N+1][j+N+1] for j in range(N+1)] for i in range(N+1)]
            trace=sum(Y[i][i] for i in range(N+1))
            assert trace>0
            yield f,z,mult,den,trace,weights,Y,M
def enclosure(M,d,w,proof):
    # The integer matrix represents a symmetric operator in the diagonal metric w.
    e,X=proof;n=len(M)
    assert len(X)==len(e)==len(w)==n and all(type(a)==int and 0<=a<=S for a in e)
    assert all(len(x)==n and all(type(t)==int and abs(t)<=V for t in x) for x in X)
    assert sum(M[i][i] for i in range(n))==d and min(w)>0
    assert all(w[i]*M[i][j]==w[j]*M[j][i] for i in range(n) for j in range(i))
    W=[[v*t for v,t in zip(x,w)] for x in X]
    gram=sum((dot(x,y)-V**2*(i==j))**2 for i,x in enumerate(X) for j,y in enumerate(W))
    res=sum(w[i]*(S*dot(row,x)-d*a*x[i])**2 for a,x in zip(e,X) for i,row in enumerate(M))
    assert (gram<<86)<V**4 and (res<<86)<(d*S*V)**2
    h=sum(map(negxlog,e))
    rad=n*44*(U//delta)
    return h-rad,h+rad
def replay(u,p,sign,proof):
    m=len(u)-1
    tot=lo=hi=0
    for (f,z,mul,den,tr,w,Y,M),(y,b) in zip(kernel(m,p,u),proof,strict=True):
        L,H=enclosure(Y,tr,w,y);a,c=enclosure(M,tr,2*w,b)
        tot+=mul*tr
        lo+=mul*tr*(L-c)
        hi+=mul*tr*(H-a)
    assert tot==den
    a,b=scaled([lo,hi],den*U)
    assert a<=b and ((sign==1 and a>0) or (sign==-1 and b<0)),(p,a,b)
    return dict(m=m,qubits=2*m,p_1e8=p,lo_1e13=a,hi_1e13=b,blocks=len(proof))

def propose(u,p):
    """Use a floating-point eigensolver solely to propose integer vectors."""
    import numpy as np
    def spectrum(M,d,w):
        t=np.sqrt(w)
        X=np.array([[x/d for x in row] for row in M])*t[:,None]/t[None,:]
        val,A=np.linalg.eigh(X)
        return [list(map(round,val.clip(0,1)*S)),[[round(float(y)*V) for y in row] for row in A.T/t]]
    return [[spectrum(Y,t,w),spectrum(M,t,2*w)] for f,z,mul,d,t,w,Y,M in kernel(len(u)-1,p,u)]

def main():
    if not __debug__:raise RuntimeError("Assertions must stay enabled.")
    assert 2*U*9<8*57*3**57
    import argparse
    parser=argparse.ArgumentParser()
    parser.add_argument('--rebuild',action='store_true',help='Use NumPy to propose spectra before checking them with integers.')
    parser.add_argument('--pairs',type=int,default=42,choices=range(33,43))
    a=parser.parse_args()
    here=Path(__file__).resolve().parent
    q=json.loads((here/'inputs.json').read_bytes())[str(a.pairs)]
    u=q['u']
    assert len(u)==a.pairs+1 and [x[1] for x in q['tests']]==[1,-1] and q['tests'][0][0]<q['tests'][1][0]
    for p,sign in q['tests']:
        if a.rebuild:
            proof=propose(u,p)
        else:
            if a.pairs<40:parser.error('For shorter codes, pass --rebuild and install NumPy.')
            proof=json.loads(gzip.decompress((here/('pair'+str(a.pairs)+'_'+str(p)+'.gz')).read_bytes()))
        result=replay(u,p,sign,proof)
        print(json.dumps(result),flush=True)

if __name__=='__main__':main()
