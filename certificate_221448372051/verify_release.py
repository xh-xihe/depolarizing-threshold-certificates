"""Replay the selected rational point from raw integers only. No cached bounds.
Run this inside the exported directory, with Python 3.12 and python-flint==0.9.0.
The upstream MIT checker module is used unmodified as a mathematical library.
"""
from pathlib import Path
import sys,math,json,hashlib,contextlib,io,time
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction as Q
BASE=Path(__file__).resolve().parent
def check(x,why):
    if not x:raise ArithmeticError(why)
def digest(f):return hashlib.sha256(f.read_bytes()).hexdigest()
def manifest():
    hashes=json.loads((BASE/'pins.json').read_text())
    check(set(hashes)=={'choice.json','profile.txt','wave.txt','seed.json','lift.txt.gz','booster.py','angle.py','verify_release.py','LICENSE'},'roster')
    for f,h in hashes.items():check(digest(BASE/f)==h,f)
    check(hashes['booster.py']=='3eb46447e357e026164f51fd2848036bc5b57fcc434339fc273075c194bd0246','upstream booster')
    check(hashes['profile.txt']=='7d7f0d64f2aece02b9120fc3f2e3ac93f8391df7309cb36b9168a06898a42594','profile')
    check(hashes['wave.txt']=='6071522d02aac3c70d5a3ab49ff37f495e6d43142897f8a6262146cb122e7ca8','waves')
    check(hashes['seed.json']=='24082b1ebb81044694cd93b568b49e4ba582c0026c78875eafb16e18ed97759c','seed')
    if (BASE/'STOP').exists():raise SystemExit('STOP')
def initialize():
    manifest()
    import booster as b
    from flint import arb
    p,s=map(Q,[b.config['p_boost'],b.config['s']])
    check((p,s)==(Q('.221448372051'),Q('0.0088720808963')),'pinned point')
    check(Q('0.221448132226962043')<p<Q('0.222') and 0<s<Q('.01'),'target')
    check(b.config['p_boost']==b.config['p'],'no postprocessing')
    check((b.M,b.D,b.LOW,b.HIGH,b.nsteps)==(12500,9117,-7500,9117,131072) and
          Q(b.config['eta'])==Q('0.0656885714') and b.config['widths']==[141,111,83],'grid and sector')
    check(0<b.eta<(1-b.d)/2 and 0<b.rho<1,'parameters')
    check(-b.D<=b.LOW<b.HIGH<=b.D and arb('.72')<b.d<arb('.74') and 0<b.s<arb('.01'),'range')
    check(0<b.nu<arb('.83') and 0<b.B<b.d<1,'gradient range')
    check(0<2*b.d/(1-b.nu)<9,'Hessian')
    return b
def segment(task):
    start,end=task
    b=initialize()
    from flint import arb,acb
    raw=list(map(int,(BASE/'profile.txt').read_text().split()))
    check(len(raw)==b.HIGH-b.LOW+1 and all(abs(k)<2*b.scale for k in raw),'profile')
    with contextlib.redirect_stdout(io.StringIO()):
        waves=b.prepare(b.readdata())
        balance,amp=b.center(waves)
    up,aff=b.receiver(raw)
    menus=b.menus([arb(v)/b.scale for v in raw],up)
    # Independent partition, different Newton warmup. No cached contours.
    step=arb(6)/b.nsteps
    T=acb(0)
    for i in range(0,start,77):
        row=b.evaluate(step*i,waves)[2]
        T=b.propose(row[0][0],row[1][0],row[2][0],T)
    left,T,count=b.node(step*start,waves,menus,T,step)
    result=[]
    last=arb(0)
    for i in range(start,end):
        if i%1024==0 and (BASE/'STOP').exists():raise SystemExit('STOP')
        right,T,k=b.node(step*(i+1),waves,menus,T,step)
        count+=k
        w=b.wave_bounds(waves,left[0][2],step)
        curv=b.spin_second(w,step,left,right)*step**2/8
        r,j,l=left[1]
        result.append([b.ceil(x*10**15) for x in (r,j,l+last.max(curv))])
        last=curv
        left=right
    r,j,l=left[1]
    result.append([b.ceil(x*10**15) for x in (r,j,l+last)])
    return start,end,count,result,(balance+2*amp-aff).str(34)
def main(workers):
    t=time.time()
    check(1<=workers<=12 and __debug__,'workers and assertions')
    b=initialize()
    import angle
    from flint import arb
    p,s=b.config['p'],b.config['s']
    a=angle.report(p,s,p)
    print('p',p,'s',s,'S interval',a['angle_interval'],'lower slack',a['angle_margin_lower'],flush=True)
    check(a['angle_pass'],'angle')
    n=b.nsteps
    roster=[(j*n//workers,(j+1)*n//workers) for j in range(workers)]
    bounds=[]
    budget=None
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for (expected,stop),(i,k,count,rows,head) in zip(roster,pool.map(segment,roster),strict=True):
            check((expected,stop)==(i,k) and len(rows)==1+k-i,'segment')
            if i==0:
                bounds=rows
                budget=head
            else:
                check(len(bounds)==i+1 and head==budget,'joining segments')
                bounds[-1]=[max(v,w) for v,w in zip(bounds[-1],rows[0],strict=True)]
                bounds.extend(rows[1:])
            print('cells',i,k,'contour intervals including shared endpoints',count,flush=True)
    check(len(bounds)==n+1,'all cells')
    cost=b.verify(bounds)
    m=arb(budget)-cost
    print('budget',budget,'cost',cost.str(27),'strict margin',m.str(26),flush=True)
    check(m>0,'strict inequality (5)')
    manifest()
    print('PASS: both numerical conditions at p =',p,'elapsed',round(time.time()-t,1),flush=True)
    print('Assumes the analytic implications of Osman. No finite rate, block length or global optimum.')
if __name__=='__main__':main(int(sys.argv[1]) if len(sys.argv)>1 else 1)
