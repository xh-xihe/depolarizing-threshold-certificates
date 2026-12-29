"""Score all stored states on a CPU. These are floating-point checks."""
from pathlib import Path
import hashlib, json, os
for var in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS"):
    os.environ[var] = "1"
import numpy as np
from sectors import H, build, eval_ci, rep_ci, check

HERE = Path(__file__).resolve().parent

def dense_ci(v, n, p):
    """Apply t*rho + (1-t)*I/2 tensor partial_trace at each physical site."""
    t = 1-4*p/3
    dim = 1<<n
    psi = v.T.reshape(-1)
    joint = np.outer(psi, psi.conj())
    for s in range(n):
        a, b = dim >> s, 1<<s
        M = joint.reshape(a,2,b,a,2,b)
        marginal = M[:,0,:,:,0,:]+M[:,1,:,:,1,:]
        out = t*M
        for i in (0,1):
            out[:,i,:,:,i,:] += ((1-t)/2)*marginal
        joint = out.reshape(2*dim,2*dim)
    bob = joint[:dim,:dim]+joint[dim:,dim:]
    return H(bob)-H(joint)

def verify():
    record = json.loads((HERE/'scores.json').read_bytes())
    path = HERE/'states.npz'
    check(hashlib.sha256(path.read_bytes()).hexdigest()==record['payload'],'archive')
    q = record['q']
    check(q==.221449,'q')
    count = 0
    error = 0.
    scores = {}
    with np.load(path,allow_pickle=False) as data:
        for rec in record['records']:
            key,n = rec['name'],rec['n']
            check(key not in scores and n in (6,7,8,12,17,22),'set')
            X,w = data[key],data[key+'_spectrum']
            check(w.shape==(len(X),2) and np.all(w>0) and np.all(w.sum(1)==1),'prior')
            check(np.max(abs(X.conj().transpose(0,2,1)@X-np.eye(2)))<1.e-10,'orthonormality')
            states = X*np.sqrt(w[:,None,:])
            if n<=8:
                v = [dense_ci(y,n,q) for y in states]
            else:
                K = build(n-2,q)
                v = [eval_ci(K,y) for y in states]
            check(len(v)==len(rec['ci']) and max(v)<0 and np.isfinite(v).all(),'sign')
            err = np.max(abs(np.array(v)-rec['ci']))
            check(err<1.e-10,'saved score')
            error = max(error,err)
            scores[key] = np.array(v)
            count += len(v)
        check(count==516 and len(scores)==39,'count')
        print('States:', count, 'maximum score error:', error)
        print('Closest to zero:', max(np.max(v) for v in scores.values()))
        roots = 0
        for group in record['roots']:
            n = group['n']
            key = f'spin{n}'
            w = data[key+'_spectrum']
            for j,item in enumerate(group['roots']):
                i = item['i']
                check(w[i].tolist()==item['w'] and i%3==j,'selected prior')
                check(scores[key][i]>=max(scores[key][j::3])-1.e-10,'selection')
                y = data[key][i]*np.sqrt(w[i])
                q1,q2,h = item['zero'],item['repetition_zero'],item['offset']
                check(0<h==2.e-7 and q1+h<q2-h,'disjoint brackets')
                left,right = [eval_ci(build(n-2,q1+d),y) for d in (-h,h)]
                check(left>0>right and rep_ci(n,q2-h,w[i])>0>rep_ci(n,q2+h,w[i]),'sign change')
                print(f'n={n}  w={w[i,0]:g}  candidate={q1:.9f}  reference={q2:.9f}')
                roots += 1
        check(roots==9,'crossings')
    for label,gains in [
        ('triple vs pair',[scores[f'graph{n}_{s}_triple']-scores[f'graph{n}_{s}_pair']
                           for n in (6,7,8) for s in (0,1)]),
        ('release vs free',[scores[f'erasure{n}_release']-scores[f'erasure{n}_free2']
                            for n in (6,7,8)]),
        ('two free sites vs symmetric',[b-a for a,b,_ in
                              (np.split(scores[f'spin{n}'],3) for n in (12,17,22))])]:
        d=np.concatenate(gains)
        print(label, 'wins / losses / ties:', sum(d>1e-7),sum(d< -1e-7),sum(abs(d)<=1e-7))
    print('PASS for the stored finite samples only.')

if __name__=='__main__':
    verify()
