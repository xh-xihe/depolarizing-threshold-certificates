"""Full physical Grassmannian Hessian of coherent information at the equally
weighted repetition plane. Pure Python + python-flint. No saved tables.
See PROOF.md for the proof of the block reduction and formulas."""
from flint import arb,ctx
from math import comb
from fractions import Fraction as Q
from functools import lru_cache
import json
def check(z,m):
    if not z:raise ArithmeticError(m)
def spectrum(n,p):
    if not isinstance(p,arb):
        p=Q(p);p=arb(p.numerator)/p.denominator
    check(n>=2 and 0<p<arb(1)/4,'range')
    b=2*p/3;a=1-b;t=a-b
    # Avoid real powers when the enclosure straddles zero.
    def sq(z):return z*z
    @lru_cache(None)
    def r(m,j):return a**(m-j)*b**j
    def L(x,y,equal):
        if equal:return 1/x
        check(not x.overlaps(y),'divided log requires more precision or equal eigenvalues')
        return (x.log()-y.log())/(x-y)
    U=[r(n,i) for i in range(n+1)]
    B=[(U[i]+U[n-i])/2 for i in range(n+1)]
    A=[(a**n+e*t**n)/2 for e in [1,-1]]
    J=[(A[0].log()+A[1].log())/2]+[(x/2).log() for x in U[1:]]
    LB=[x.log() for x in B]
    j0=sum(x*x.log() for x in A)+sum(comb(n,i)*U[i]*J[i] for i in range(1,n+1))
    out=[]
    for k in range(1,n):
        h=n-k
        tb=arb(0);tj=-j0
        for i in range(k+1):
            for j in range(h+1):
                w=comb(k,i)*comb(h,j);q=i+j;u=k-i+j
                tb+=w*(B[u]-B[q])*LB[q]
                tj+=w*U[u]*J[q]
        internal=4*sum(comb(h,j)*(t**k*r(h,j)/2)**2*L(U[j]/2,U[k+j]/2,False) for j in range(1,h+1))
        d=t**k*a**h/2
        for e in [1,-1]:
            db=2*sum(comb(h,j)*sq(t**k*(r(h,j)+e*r(h,h-j))/2)*
                     L(B[j],B[k+j],2*j==h) for j in range(h+1))
            cross=2*sum(comb(k,i)*sq(t**h*(r(k,k-i)+e*r(k,i))/2)*
                        L(U[i]/2,U[k-i]/2,2*i==k) for i in range(1,k))
            c=t**h*(a**k+e*b**k)/2
            dj=internal+cross+2*sum(sq(d+sign*c)*L(lam,U[k]/2,False) for sign,lam in zip([1,-1],A))
            val=(2*(tj-tb)+dj-db)/(2*arb(2).log())
            out.append((k,e,2*comb(n,k),val))
    check(sum(m for _,_,m,_ in out)==4*((1<<n)-2),'real dimension')
    return out
def certify(n,p):
    E=spectrum(n,p);count=0;upper=None
    for k,e,m,v in E:
        if k==1 and e==-1:
            check(v.contains(0),'rotation symmetry')
        else:
            check(v<0,f'nonnegative transverse n={n}, k={k}, e={e}, {v}')
            count+=m
            upper=v if upper is None else upper.max(v)
    check(count+2*n==4*((1<<n)-2),'rotation count')
    return dict(n=n,strict=count,gauge=2*n,maximum_transverse=upper.str(18),blocks=[[k,e,m,v.str(22)] for k,e,m,v in E])
