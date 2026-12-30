"""Independent fixed-point angle certificate for the Osman construction.
Python stdlib only. Each moment is a Pauli-conjugation sum over 64 words.
No interpolation, derivative, fitted root, or assumed monotonicity. All probability
arguments are base-ten strings or fractions. See proof/07_seed.md at commit 1f215b5a.
"""
import json,sys,math,hashlib
from fractions import Fraction as Q
from pathlib import Path
from itertools import product
SRC=Path(__file__).resolve().with_name('seed.json')
RECORD=Q('0.221448132226962043')
def require(flag,why):
    if not flag:raise ValueError(why)
def dot(a,b):return sum(x*y for x,y in zip(a,b,strict=True))
def mv(a,x):return [dot(row,x) for row in a]
def tr(a):return list(zip(*a,strict=True))
def moments(p,src=SRC):
    if isinstance(p,float):raise TypeError('no binary noise')
    p=Q(p)
    require(0<p<=Q(1,4),'noise')
    o=json.loads(src.read_text())
    u,m=o['u'],o['matrix']
    require(len(u)==len(m)==8 and all(len(r)==8 for r in m),'shape')
    require(all(type(x) is int for row in [u]+m for x in row),'integers')
    require(dot(u,u)>0 and not any(x for i,x in enumerate(u) if i.bit_count()%2==0),'parity')
    require(not any(x for i,row in enumerate(m) for j,x in enumerate(row) if (i^j).bit_count()%2==0),'reverse parity')
    a,b=p.numerator,p.denominator
    pairs=[]
    # X^f Z^z, omitting a global phase. R^T=(-1)^popcount(f&z) R.
    for f,z in product(range(8),repeat=2):
        w=(f|z).bit_count()
        weight=a**w*(3*(b-a))**(3-w)
        pairs.append((f,[1-2*((i&z).bit_count()%2) for i in range(8)],weight))
    norm=(3*b)**3
    require(sum(w for _,_,w in pairs)==norm,'trace')
    def pair(t):
        loss=0
        amplitude=[0]*8
        for f,sign,w in pairs:
            # R^T u at i has entry sign_i u_{i xor f}.
            y=mv(t,[sg*u[i^f] for i,sg in enumerate(sign)])
            loss+=w*dot(y,y)
            for i in range(8):amplitude[i^f]+=w*sign[i]*y[i]
        require(dot(u,amplitude)==0,'non-centered')
        return loss*norm,dot(amplitude,amplitude)
    alpha,k=pair(m)
    beta,l=pair(tr(m))
    require(alpha>beta>l>0 and alpha>k>l,'ordered costs')
    return alpha,beta,k,l
def atan(v,n=34):
    require(0<=v<1,'atan input')
    h=Q(0)
    for j in reversed(range(2*n//2)):
        h=Q(1,2*j+1)-v*v*h
    lower=v*h
    return lower,lower+v**(2*n+1)/(2*n+1)
def rounded(v,ceil=False,digits=35):
    t=10**digits
    y=-((-v*t)//1) if ceil else (v*t)//1
    return ('-' if y<0 else '')+str(abs(y)//t)+'.'+str(abs(y)%t).zfill(digits)
def interval(p):
    A,B,k,l=moments(p)
    r=Q(A+B-k-l,k-l)
    g=Q(A-B,k-l)
    require(1<g<2 and 1<r<1+g,'transfer domain')
    d=10**52
    lo=math.isqrt(((r*r-1)*d*d)//1)
    z0,z1=Q(lo,d),Q(lo+1,d)
    h=2/(r*r-1+g*(g+2))
    n0,n1=atan(z0*h)[0],atan(z1*h)[1]
    a,b=atan(Q(1,5)); c,e=atan(Q(1,239))
    d0,d1=8*a-2*e-atan(z1)[1],8*b-2*c-atan(z0)[0]
    require(d1>=d0>0 and n1>=n0>0,'angle bounds')
    return n0/d1,n1/d0
def report(p,s,pb):
    require(all(type(x) is str for x in (p,s,pb)),'exact text required')
    require(RECORD<Q(p)<=Q(pb)<=Q(1,4) and 0<Q(s)<1,'domain')
    l,h=interval(p)
    a,b,k,j=moments(p)
    return dict(p=p,s=s,p_boost=pb,moments=[str(x) for x in (a,b,k,j)],
                old_fixed_readout_ratio=float(Q(2*k,a+b)),angle_interval=[rounded(l),rounded(h,True)],
                angle_margin_lower=rounded(Q(s)-h),angle_pass=bool(h<Q(s)),
                delta_from_published=rounded(Q(p)-RECORD),seed_sha256=hashlib.sha256(SRC.read_bytes()).hexdigest())
