"""Interval proof for the experiment with one repetition count per frequency.

Requires python-flint 0.9.0. Only Arb, Acb and integer arithmetic are used.
The shift candidates need not be exact stationary points.
"""
import json
from fractions import Fraction
from pathlib import Path
from flint import acb, arb, ctx

ctx.prec = 128
PI = arb.pi()
base=Path(__file__).resolve().parent
config=json.loads((base/'choice.json').read_text())
def exact(key):
    r=Fraction(config[key])
    return arb(r.numerator)/r.denominator

M=config['M']
D,LOW,HIGH=config['D'],config['lo'],config['hi']
d=arb(D)/M
t=1-4*exact('p_boost')/3
a,b=(1+t)/2,(1-t)/2
rho=b/(a+t)
eta=exact('eta')
s=exact('s')
width=1-s
extra=s/width
omega=(1-d-eta)*b.log()+(d+eta)*(a+t).log()
scale=10**14
R=10**15
B=arb(133)/1000
nu=(1-rho)/(1+rho)
ZERO,ONE=arb(0),arb(1)
nsteps=config['nsteps']
def check(p, message):
    if not p:
        raise ArithmeticError(message)


def data(name, n):
    values = Path(__file__).with_name(name).read_text().split()
    check(len(values) == n, 'data length')
    return [arb(int(v))/scale for v in values]


def dual(x,y,u,v):
    # A choice of tilt. Any finite real number works.
    B = (u-v)*y-(u*u+v*v)*x
    z = ((B*B+4*(u*v)**2*(1-x*x)).sqrt()-B)/(2*u*v*(1-x))
    return z.log()/2


def log_mgf(h,u,v):
    q = h.exp()
    p = 1/q
    g, k = (u*q+v*p).log(), (v*q+u*p).log()
    return (g+k)/2, (g-k)/2


def ceil(x):
    return int(x.upper().ceil().unique_fmpz())


def nodes(j0,scaled,lam):
    """Split an integer polyline at its midpoint. Above each secant
    store the largest vertical deviation, using all knots in the span.
    Coordinates are j/M and the given integers divided by lam.
    """
    def make(i,j):
        x,y=scaled[i],scaled[j]
        h=j-i
        dev=max((scaled[r]-x)*h-(y-x)*(r-i) for r in range(i,j+1))
        branch=None
        if h>1:
            mid=(i+j)//2
            branch=(make(i,mid),make(mid,j))
        return (arb(j0+i)/M,arb(j0+j)/M,arb(x)/lam,arb(y)/lam,
                arb(dev)/(lam*h),branch)
    return make(0,len(scaled)-1)


def receiver(raw):
    """A rigorous upper bound at both ends of every y interval.
    Discard a subtree only when one tilt already bounds it at both ends.
    """
    tree=nodes(LOW,raw,scale)
    up=[None]*(2*M+1)
    warm=ZERO
    for k in range(2*M):
        y=arb(k-M)/M
        y1=arb(k+1-M)/M
        ym=(y+y1)/2
        left=right=None
        favorite=warm
        def visit(block):
            nonlocal left,right,warm
            l,r,F,G,e,children=block
            slope=(G-F)/(r-l)
            h=slope.max(dual(l,ym,a,b)).min(dual(r,ym,a,b))
            v,w=log_mgf(h,a,b)
            v+=(F-h*l).max(G-h*r)+e
            gl,gr=v+w*y,v+w*y1
            if left is not None and gl<=left and gr<=right:
                return
            if not children:
                if left is None or gl>left:
                    warm=(l+r)/2
                left=gl if left is None else left.max(gl)
                right=gr if right is None else right.max(gr)
            else:
                first=int(favorite>(l+r)/2)
                visit(children[first])
                visit(children[1-first])
        visit(tree)
        up[k]=left if k==0 else up[k].max(left)
        up[k+1]=right
    affinity=None
    for k in range(2*M):
        h=(arb(2*(k-M)+1)/(2*M)).atanh()
        v=h.cosh().log()
        for j in [k,k+1]:
            x=(up[j]+up[2*M-j])/2+v-h*(j-M)/M
            affinity=x if affinity is None else affinity.max(x)
    return up,affinity


def menus(f,up):
    def part(start,stop,kind):
        if start>=stop:
            return []
        values=[]
        for j in range(start,stop):
            x=arb(2*j+1)/(2*D)
            h=x.atanh()
            A,C=d*h.cosh().log(),-h
            if kind=='tail':
                alpha=dual(x,x,(1+rho)/2,(1-rho)/2)
                u,v=log_mgf(alpha,(1+rho)/2,(1-rho)/2)
                A+=d*u
                C+=v-alpha
            for k in [j,j+1]:
                base=A+C*k/M
                if kind!='tail':
                    base-=f[k-LOW]
                    if kind=='interior':
                        base+=s*(up[k+M]-omega)
                y=ceil(R*base)
                if j==k and k!=start:
                    values[-1]=max(values[-1],y)
                else:
                    values.append(y)
        check(len(values)==stop-start+1, 'base size')
        return [nodes(start,values,R)]
    return [Envelope(part(LOW,HIGH,'right')),
            Envelope(part(LOW,HIGH,'interior')),
            Envelope(part(-D,LOW,'tail')+part(HIGH,D,'tail'))]


class Envelope:
    """For each bias span, use the two end values plus bounds on
    the base deviation, the bias curvature and the height curvature.
    Minimize these upper bounds by recursive splitting.
    """
    def __init__(self,trees):
        self.trees=trees
        self.warm=ZERO

    def upper(self,level,bounds,step):
        if not self.trees:
            return -arb(20)
        q,h,z=(w[0] for w in level)
        (_,_,q2),(h0,h1,h2),(_,z1,z2)=bounds
        lo=z.real-z1*step
        hi=z.real+z1*step
        favorite=self.warm
        current=None
        def at(x,B0):
            w=x-B
            return B0+q.real*x+w*w*(h/(1-z*w)).real/2
        def visit(block,left,right):
            nonlocal current
            x,y,fx,fy,e,children=block
            dm,dp=(B-x).max(ZERO),(y-B).max(ZERO)
            r=dm.max(dp)
            den=ONE-(hi.max(ZERO)*dp).max((-lo).max(ZERO)*dm)
            check(den>0,'pole')
            xr=r/den
            cv=d*q2+r/2*(h2*xr+2*h1*xr**2*z1+
                         h0*(2*xr**3*z1**2+xr**2*z2))
            val=left.max(right)+e+(h0*(y-x)**2/den**3+step**2*cv)/8
            if current is not None and val<=current:
                return
            if not children:
                if current is None or val>current:
                    self.warm=(x+y)/2
                current=val if current is None else current.max(val)
            else:
                mid=at(children[0][1],children[0][3])
                if favorite>(x+y)/2:
                    visit(children[1],mid,right)
                    visit(children[0],left,mid)
                else:
                    visit(children[0],left,mid)
                    visit(children[1],mid,right)
        for root in self.trees:
            visit(root,at(root[0],root[2]),at(root[1],root[3]))
        return current


def readdata():
    n,l,m=config['widths']
    w=data('wave.txt',n+l+m)
    return [(w[:n],(18,220,5000,250000)), (w[n:n+l],(22,260,5500,250000)),
            (w[n+l:],(20,270,5500,250000))]


def prepare(raw):
    waves=[]
    for w, bounds in raw:
        m = len(w)//2
        moments=[]
        check(len(w)==2*m+1,'wave length')
        for j,limit in enumerate(bounds):
            val = sum(abs(a)*((PI*i*extra/6).exp() if i>0 else 1)*((PI*abs(i)/6)**j if j else 1)
                      for i,a in enumerate(w,-m))
            moments.append(ceil(val))
            check(val < limit,'wave bound')
            print('moment',j,val.str(12),'<',limit)
        center = sum(a*(PI/12*(-abs(i)+i*extra)).exp() for i,a in enumerate(w,-m))
        terms = []
        for i in range(1,m+1):
            e = (-PI*i/6).exp()
            f = w[m+i]
            g = w[m-i]
            x = (PI*i*extra/6).exp()
            terms.append((f*x+g*e/x,f*x-g*e/x,f+g*e,f-g*e,f*e+g,f*e-g))
        waves.append((w[m],terms,center,tuple(moments)))
    return waves


def evaluate(v,waves):
    """Values and height derivatives on the right, interior and left lines."""
    p = PI*v
    r,c0 = (p/6).sin_cos()
    x,y = c0,r
    env=[]
    for j in range(1,1+max(len(w[1]) for w in waves)):
        a = PI*j/6
        env.append([(x,y),(-a*y,a*x),(-a*a*x,-a*a*y)])
        x,y = x*c0-y*r,x*r+y*c0
    result=[[],[],[]]
    for shift,coeffs,center,bounds in waves:
        for k in range(3):
            row = []
            for order in range(3):
                re = shift if order==0 else ZERO
                im = ZERO
                for n,f in enumerate(coeffs):
                    r0,r1 = env[n][order]
                    re += f[2*k]*r0
                    im += f[2*k+1]*r1
                row.append(acb(re,im))
            result[k].append(row)
    return result


def tilt(T,z):
    y = T-B
    return y*(1-z*y/2)/(1-z*y)**2


def L(Q):
    return d*(((1+rho)*Q.real.cosh()+(1-rho)*Q.imag.cos())/2).log()


def S(Q):
    return d*acb(Q.real.sinh(),nu*Q.imag.sin())/(Q.real.cosh()+nu*Q.imag.cos())


def propose(q,h,z,T):
    # This procedure is only used to choose a dyadic shift.
    Q=(q+h*tilt(T,z)).mid()
    for _ in range(5):
        si,co = Q.imag.sin_cos()
        A,R0 = Q.real.sinh_cosh()
        J,C = nu*co,nu*si
        v = R0+J
        u = d*acb(A,C)/v
        e = Q-q-h*tilt(u,z)
        r = h*d/(v*v*(1-z*(u-B))**3)
        p = 1-r*acb(1+R0*J,-C*A)
        k = acb(0,1)-r*acb(A*C,nu**2+R0*J)
        det = (p.conjugate()*k).imag
        Q = (Q-acb((e.conjugate()*k).imag,(p.conjugate()*e).imag)/det).mid()
    return S(Q).mid()


KAPPA = arb(1)/100
END = 1024


def contour(Q,g,z):
    """Certify the bound on the whole horizontal line at a height node."""
    v0 = L(Q)
    lin = (S(Q)*g).real
    k = (1+B*z.real)/2-KAPPA
    # For |t| >= END use L(A) <= d |Re A|.
    for rcut in [2,3,4,5,6,8,10,12,16,20,24,32,48,64,96,128,256,512,END]:
        e=arb(rcut)
        if all((k-sgn*d*z.real/2)*e*e >
               (sgn*d*Q.real-v0).max(ZERO)+abs(sgn*d*g.real-lin)*e
               for sgn in (-1,1)):
            break
    else:
        raise ArithmeticError('node tail')
    def value(t):
        return L(Q+(g+z*t/2)*t)-v0-(lin+k*t)*t
    def part(x,y,vx,vy,level):
        # Global second derivative bound, then a local one as needed.
        w = x.union(y)
        j = g+z*w
        err = (y-x)**2/8
        if vx.max(vy)+err*(9*abs(j)**2+2*abs(z)+2*k)<0:
            return 1
        u = Q+(g+z*w/2)*w
        sh,ch = u.real.sinh_cosh()
        sn,cs = u.imag.sin_cos()
        A,H = nu*cs,nu*sn
        p = ch+A
        if p>0:
            xi,yi = j.real,j.imag
            curv = d*((1+ch*A)*xi*xi+2*sh*H*xi*yi-(nu*nu+ch*A)*yi*yi)/p**2
            curv += d*(sh*z.real-H*z.imag)/p-2*k
            if (x==0 or y==0) and curv<0:
                return 1
            if vx.max(vy)+err*abs(curv)<0:
                return 1
        check(level<26,'contour subdivision')
        m=(x+y)/2
        vm=value(m)
        check(vm<0, 'contour midpoint')
        return part(x,m,vx,vm,level+1)+part(m,y,vm,vy,level+1)
    return part(-e,ZERO,value(-e),ZERO,0)+part(ZERO,e,ZERO,value(e),0)


def center(waves):
    q,h,z = [w[2] for w in waves]
    m=q
    for _ in range(16):
        x=d*(1-rho)*m.sinh()/((1-rho)*m.cosh()+1+rho)
        m=(q+h*tilt(x,z)).mid()
    Z = ((1-rho)*m.cosh()+1+rho)/2
    x = d*(1-rho)*m.sinh()/(2*Z)
    amp = d*Z.log()+(q-m)*x+h*(x-B)**2/(2*(1-z*(x-B)))
    check(LOW < M*x and M*x < HIGH,'amplitude saddle')
    print('tilt',m.str(15),'saddle',x.str(15),'amplitude',amp.str(16))
    u = (1-d)/2-eta
    ent = -sum(v*v.log() for v in [d+eta,eta,u,u])
    balance = ent+omega-arb(2).log()
    print('log multiplicity',ent.str(14),'omega',omega.str(14),'balance',balance.str(17))
    return balance,amp


def wave_bounds(waves,side,step):
    """Bound the modulus of each wave and its first two derivatives on
    the interval using values at the left node and absolute third moments.
    """
    out=[]
    for row,w in zip(side,waves):
        v = abs(row[2])+step*w[3][3]
        u = abs(row[1])+step*v
        out.append((abs(row[0])+step*u,u,v))
    z = side[2][0].real
    check(z-step*out[2][1] > -arb(107)/100 and z+step*out[2][1] < arb(161)/100,
          "real part of pole parameter")
    return out


def spin_second(bounds,step,left,right):
    """Return a bound on the second derivative of the shifted exponent
    at height v, of the form A + U*t^2 for |t| up to a local cutoff.
    """
    (_,q1,q2),(_,h1,h2),(z,z1,z2) = bounds
    _,_,l,sh,Q,g = left
    _,_,l1,sh1,_,_ = right
    # Choose the same branch of the square root over the cell.
    if abs(l1+l)<abs(l):
        l1,sh1=-l1,-sh1
    check(abs(l1-l)<abs(l),'consistent branch')
    lo = abs(l)**2-step*h1
    check(lo>0,'nonzero square root')
    dl = h1/(2*lo.sqrt())
    ddl = (h2+2*dl**2)/(2*lo.sqrt())
    ma = abs(sh).max(abs(sh1))
    da = abs(sh-sh1)/step
    g1 = dl+z1*ma+z*da
    g2 = ddl+z2*ma+2*z1*da
    mg = abs(g)+step*g1
    Q1 = q1+dl*ma+z1*ma**2/2+mg*da
    Q2 = q2+ddl*ma+2*dl*da+z2*ma**2/2+2*z1*ma*da+z*da**2
    R2 = da**2+B*(Q2+q2)
    # Certify the entire unbounded part of this height interval.
    # L(q) <= d |Re q|, and F(0)>-5 at both endpoints.
    Z=left[0][2][2][0].real
    G=ONE-((d-B)*(Z+step*z1)).max(-(d+B)*(Z-step*z1))
    low=G/2-arb(1)/200
    MQ=abs(Q)+step*Q1
    C=d*MQ+ma**2/2+B*(MQ+bounds[0][0])+5
    D1=(d+B)*mg+ma
    for cap in [6,8,12,16,20,24,32,40,48,64,80,96,128,160,192,256,384,512,768,END]:
        if low*cap**2>C+D1*cap:
            break
    else:
        raise ArithmeticError('continuous tail')
    A = 18*Q1**2+2*Q2+R2+arb(11)/10*g2
    U = 18*(g1+cap*z1/2)**2+arb(11)/10*(g2+z2)
    check(U*step**2/8<arb(4)/1000,'interior Gaussian decay')
    return A


def node(v,waves,menus,T,step):
    edges=evaluate(v,waves)
    H=[menu.upper(level,wave_bounds(waves,level,step),step)
       for menu,level in zip(menus,edges)]
    q,h,z = (w[0] for w in edges[2])
    T = propose(q,h,z,T)
    l = (acb(0,1)*(-h).sqrt() if h.real<0 else h.sqrt())
    sh = l*(T-B)/(1-z*(T-B))
    g = l+z*sh
    Q = q+l*sh+z*sh**2/2
    F = L(Q)-(sh**2/2+B*(Q-q)).real
    check(F>-5 and abs((S(Q)*g-sh-B*g).real)<arb(1)/10**8, 'shift residual')
    count = contour(Q,g,z)
    H[2] = H[2].max(F+ONE/10**13)
    return (edges,H,l,sh,Q,g),T,count


def boundaries(waves,menus,n):
    step=arb(6)/n
    left,T,count=node(ZERO,waves,menus,acb(0),step)
    lines=[list(left[1])]
    for j in range(1,n+1):
        if j%16384==0:
            print('height cell',j,'of',n,flush=True)
        right,T,sub=node(step*j,waves,menus,T,step)
        count+=sub
        bounds=wave_bounds(waves,left[0][2],step)
        curv=spin_second(bounds,step,left,right)
        e=curv*step**2/8
        lines[-1][2]=lines[-1][2].max(left[1][2]+e)
        lines.append([right[1][0],right[1][1],right[1][2]+e])
        left=right
    print('height cells',n,'certified contour intervals',count,flush=True)
    lattice=10**15
    return [[ceil(lattice*x) for x in row] for row in lines]

class Extension:
    """Harmonic extension from piecewise affine boundary values.

    The variable used for the heights has period 12. In these coordinates
    the left edge is at 0, the middle line at 1, the right edge at 1/(1-s).
    """
    def __init__(self,n):
        self.n=n
        N=2*n
        self.dx=arb(6)/n
        self.freq=[PI*j/6 for j in range(n)]
        span=1+extra
        self.right=[width]
        self.left=[s]
        self.mid=[ONE/2]
        for j,h in enumerate(self.freq[1:],1):
            p=PI*j/N
            fac=(p.sin()/p)**2/(span*h).sinh()
            self.right.append(fac*h.sinh())
            self.left.append(fac*(extra*h).sinh())
            self.mid.append(fac*(span*h/2).sinh())
        # For |j| >= n each boundary multiplier is at most
        # 2 exp(-pi |j| extra / 6). Each Fourier coefficient is at most 10.
        decay=(-PI*extra/6).exp()
        self.tail=ONE/10**20
        check(extra<1 and 1-(-2*PI*n/6).exp()>ONE/2 and
              80*decay**n/(1-decay)<self.tail,'harmonic tail')

    def spectrum(self,a):
        check(len(a)==self.n+1 and all(abs(x)<10 for x in a),'boundary range')
        # The even extension has real DFT, with both endpoints counted once.
        y=acb.dft(a+a[-2:0:-1])
        return [z.real/(2*self.n) for z in y[:self.n]]

    def grid(self,q):
        # q contains Fourier coefficients at 0,...,n-1, same at -j as j.
        return [z.real for z in acb.dft(q+[ZERO]+q[:0:-1])[:self.n+1]]

    def star(self,left,right):
        return [a*x+b*y for a,b,x,y in zip(self.left,self.right,left,right)]

    def deficit(self,left,right,target):
        q=self.star(left,right)
        vals=self.grid(q)
        # For the truncated polynomial, bound the second derivative
        # throughout each cell by its grid value and a third derivative bound.
        q2=[-x*h*h for x,h in zip(q,self.freq)]
        err=2*self.dx*sum(abs(x)*h for x,h in zip(q2,self.freq))
        curv=self.grid(q2)
        need=[]
        for i,(t,v) in enumerate(zip(target,vals)):
            need.append((t+self.tail-v+(abs(curv[i])+err)*self.dx**2/8).max(ZERO))
        return need

    def cost(self,left,right):
        # Twice the value at the center of the strip.
        q=[(a+b)*w for a,b,w in zip(left,right,self.mid)]
        return 2*(q[0]+2*sum(q[1:])+self.tail)


def verify(lines):
    import gzip
    r,inner,l=[[arb(x)/10**15 for x in arr] for arr in zip(*lines)]
    A=Extension(len(lines)-1)
    with gzip.open(base/'lift.txt.gz','rt') as f:
        lift=[int(x) for x in f]
    check(len(lift)==len(r) and min(lift)>=0, 'nonnegative right lift')
    out=[x+arb(y)/2**48 for x,y in zip(r,lift)]
    left,right=A.spectrum(l),A.spectrum(out)
    need=A.deficit(left,right,inner)
    shift=max(x.upper() for x in need)
    # Add the nonnegative constant to both edges if needed.
    v=A.cost(left,right)
    print('harmonic cost',v.str(17),'uniform shift',shift.str(10))
    return v+2*shift


def main():
    check(Fraction(config['p_boost'])==Fraction(221448135,10**9)
          and Fraction(config['s'])==Fraction(885275,10**8), 'fixed experiment')
    print("booster at",config['p_boost'],"s",config['s'],flush=True)
    check((M,D,LOW,HIGH,nsteps)==(12500,9117,-7500,9117,131072) and
          Fraction(config['eta'])==Fraction(656885714,10**10) and
          config['widths']==[141,111,83], 'grid and sector')
    check(0<eta and eta<(1-d)/2 and 0<rho and rho<1,'parameters')
    check(-D<=LOW<HIGH<=D and arb('.72')<d<arb('.74') and 0<s<arb('.01'),'range')
    check(0<nu and nu < arb('.83') and 0<B<d and d<1, 'gradient range')
    check(0<2*d/(1-nu) and 2*d/(1-nu)<9, 'Hessian')
    raw=[int(v) for v in (base/'profile.txt').read_text().split()]
    check(len(raw)==HIGH-LOW+1 and all(abs(k)<2*scale for k in raw),'profile')
    f=[arb(k)/scale for k in raw]
    waves=prepare(readdata())
    balance,amp=center(waves)
    up,aff=receiver(raw)
    print('affinity adjustment',aff.str(16),flush=True)
    lines=boundaries(waves,menus(f,up),nsteps)
    cost=verify(lines)
    margin=balance+2*amp-aff-cost
    print('balance + 2 amplitude - affinity adjustment - cost',margin.str(15))
    check(margin>arb(4)/10**8,'strict comparison')
    print('PASS three-line comparison')


if __name__=='__main__':
    main()
