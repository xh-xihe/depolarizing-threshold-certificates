"""Numerical check by building each spin block independently."""
from pathlib import Path
import json,os,sys
for var in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[var]='1'
import numpy as np
from repetition import spectrum,ctx,check
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'finite_codes'))
from sectors import build

def curvature(J):
    X,Y,Z=J
    # At repetition the only off-diagonal coupling is the two extremes.
    U=np.eye(len(X))
    if X[0,-1]:
        U[0,0]=U[-1,0]=U[0,-1]=1/np.sqrt(2)
        U[-1,-1]=-1/np.sqrt(2)
    X=U.T@X@U;Y=U.T@Y@U;Z=U.T@Z@U
    v=X.diagonal()
    check(v.min()>0 and abs(X-np.diag(v)).max()<1.e-13,'diagonal base')
    X1=v[:,None];X2=v[None,:];L=np.log(v)
    z=X1-X2
    out=2/(X1+X2)
    np.divide(L[:,None]-L[None,:],z,where=abs(z)>1.e-7*np.maximum(X1,X2),out=out)
    return -(Z.diagonal()@(L+1.)+(Y*Y*out).sum())/np.log(2.)
def analytic(n,p):
    ctx.prec=180;K=build(n,p)[0]
    errs=[]
    for k,e,m,E in spectrum(n,str(p)):
        # q0 gives the original isometry, q1 gives the orthogonal columns.
        # Channel of the second derivative uses twice the coefficient of t^2.
        val=0
        for sector in K:
            def matrix(x,y,s,t):
                return np.block([[sector[:,:,x,y],t*sector[:,:,x,n-y]],
                                 [s*sector[:,:,n-x,y],s*t*sector[:,:,n-x,n-y]]])*.5
            J=matrix(0,0,1,1);B=matrix(k,0,e,1)
            triple=[J,B+B.T,2*(matrix(k,k,e,e)-J)]
            h=len(sector)
            val+=curvature([X[:h,:h]+X[h:,h:] for X in triple])-curvature(triple)
        errs.append(abs(float(E)-val/2))
    # An analytic derivative evaluation over every weight and sign.
    check(max(errs)<1e-8,'CG versus combinatorial formula')
    return max(errs)

if __name__=='__main__':
    saved=json.loads((HERE/'differential.json').read_bytes())['spin']
    check(len(saved)==6,'diagnostic count')
    for row in saved:
        n,p=row['n'],row['p']
        error=analytic(n,p)
        print(n,row['case'],p,error)
    print('PASS for direct derivatives at the six recorded parameter pairs.')
