"""Run the interval checks from first principles without input tables.
Python 3.12 / python-flint 0.9.0. Run python -B verify_local.py.
A short argument for the Hessian reduction is required; see PROOF.md."""
from rep_threshold import *
def case(n,prec):
    ctx.prec=prec
    b=enclose(n,100)
    p=arb(221449)/1000000
    a=certify(n,p)
    a['radial']=[v.str(16) for v in radial(n,p)]
    check(all(arb(v)<0 for v in b['radial']),'threshold radial')
    check(all(arb(v)>0 for v in a['radial']),'target radial')
    check(arb(b['signs'][0])>0>arb(b['signs'][1]),'root interval')
    return dict(n=n,target=a,root=b)
def agree(a,b):
    check(a['n']==b['n'] and a['root']['lo']==b['root']['lo'] and a['root']['hi']==b['root']['hi'],'root and length')
    for k in ['root','target']:
        A,B=a[k],b[k]
        check(all(arb(x).overlaps(arb(y)) for x,y in zip(A['radial'],B['radial'],strict=True)),'radial overlap')
        check(all(x[:3]==y[:3] and arb(x[-1]).overlaps(arb(y[-1])) for x,y in zip(A['blocks'],B['blocks'],strict=True)),'spectrum')
if __name__=='__main__':
    for n in range(2,65):
        a,b=case(n,176),case(n,256)
        agree(a,b)
        print(n,b['root']['interval'],b['root']['maximum_transverse'],b['target']['maximum_transverse'],flush=True)
    print('PASS all n from 2 to 64, conditional on the analytic Hessian reduction.')
