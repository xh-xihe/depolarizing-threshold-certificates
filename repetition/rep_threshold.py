"""Enclose the coherent-information zero of each repetition projector, then
bound all transverse Hessian eigenvalues throughout its root interval."""
from repetition import *
from fractions import Fraction as Q
def data(n,p):
    a=1-2*p/3;b=2*p/3;t=a-b
    U=[a**(n-i)*b**i for i in range(n+1)]
    B=[(U[i]+U[n-i])/2 for i in range(n+1)]
    A=[(a**n+e*t**n)/2 for e in [1,-1]]
    J=sum(x*x.log() for x in A)+sum(comb(n,i)*U[i]*(U[i]/2).log() for i in range(1,n+1))
    L=sum(comb(n,i)*x*x.log() for i,x in enumerate(B))
    return (J-L)/arb(2).log(),(a,b,t,U,B,A)
def radial(n,p):
    a,b,t,U,B,A=data(n,p)[1]
    def div(x,y,same=False):
        if same:return x
        check(not x.overlaps(y),'coincident')
        return x*y*(x.log()-y.log())/(x-y)
    bz=sum(comb(n,i)*(U[i]-U[n-i])*(U[i]-U[n-i])/(4*B[i]) for i in range(n+1))
    bx=t**(2*n)/(2*B[0])
    jz=2*div(*A)+1-a**n
    jx=2*sum(comb(n,i)*div(U[i]/2,U[n-i]/2,2*i==n) for i in range(1,n))
    jx+=2*sum(div(x,U[n]/2) for x in A)
    return (jz-bz)/arb(2).log(),(jx-bx)/arb(2).log()
def enclose(n,bits=62):
    lo=1<<(bits-3);hi=1<<(bits-2)
    def C(i):return data(n,arb(i)/2**bits)[0]
    check(C(lo)>0 and C(hi)<0,'initial bracket')
    while hi-lo>1:
        mid=(lo+hi)//2
        if C(mid)>0:lo=mid
        elif C(mid)<0:hi=mid
        else:raise ArithmeticError('uncertain')
    P=arb(lo).union(arb(hi))/2**bits
    h=certify(n,P)
    return h|dict(lo=lo,hi=hi,den=2**bits,interval=P.str(20),signs=[C(i).str(15) for i in (lo,hi)],radial=[v.str(15) for v in radial(n,P)])
