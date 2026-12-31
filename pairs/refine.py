"""Rebuild pair-code matrices via homogeneous polynomials and check both entropy signs.

Use Python 3.12 with numpy and python-flint. Floating point proposes spectra only.
Every accepted interval is computed with integers. No input from the optimization is
needed apart from the signed amplitudes and the common phase factors.
"""
from functools import lru_cache
import json
from math import comb, gcd, isqrt
import os
from pathlib import Path
import sys

for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[key] = "1"
from flint import fmpz_mat, fmpz_poly
import numpy as np

HERE = Path(__file__).resolve().parent
S = 1 << 58                    # spectral values
V = 1 << 98                    # coordinate grid
PREC = 66                      # Frobenius norm upper bounds
UNIT = 1 << PREC
U = 1 << 80                    # bits for -x log_2(x)


def require(condition, reason):
    if not condition:
        raise ArithmeticError(reason)


def log_range(x):
    """Enclose U ln(x/S) for integer S <= x <= 2S."""
    a, b = x-S, x+S
    require(0 <= 3*a <= b and 2*U*9 < 8*61*3**61, "series domain")
    lo = sum((2*U*a**k)//(k*b**k) for k in range(1, 61, 2))
    return lo, lo + 31


LN2_LO, LN2_HI = log_range(2*S)


def entropy_term(x):
    if x == 0:
        return 0, 0
    j = 59-x.bit_length()
    lo, hi = log_range(x << j)
    # x/S times [j - ln(2^j x/S)/ln(2)] in units 1/U.
    down = x*(j*U - (hi*U+LN2_LO-1)//LN2_LO)//S
    up = (x*(j*U - lo*U//LN2_HI) + S-1)//S
    require(down <= up, "entropy term")
    return down, up


def sectors(u, phases, p, f):
    """One block of each spin, in the unnormalized Dicke basis.

    Two formal variables encode input weights. With q equal to their product,
    every antisymmetric pair contributes the determinant of the local 2x2
    matrix. The other sites contribute its symmetric power.
    """
    m = len(u)-1
    a, b = 300000000-2*p, 2*p
    h = gcd(a, b)
    a, b = a//h, b//h
    A, B, T = a*a, b*b, (a-b)**2
    r = m-f
    even0 = fmpz_poly([A, B])
    even1 = fmpz_poly([B, A])
    det = fmpz_poly([A*B, A*A+B*B-T*T, A*B])
    flag = fmpz_poly([1, 1])**f
    v = [[(x*l, x*h) for x, (l,h) in zip(col, phases, strict=True)]
         for col in (u, u[::-1])]
    norm = 2*sum(comb(m,i)*(l*l+h*h) for i,(l,h) in enumerate(v[0]))
    den = norm * (a+b)**(2*m)
    require(den > 0, "zero vector")

    @lru_cache(None)
    def products(c, d, gap):
        return [(x*s+y*t, y*s-x*t) for (x,y),(s,t) in
                zip(v[c][:m+1-gap], v[d][gap:], strict=True)]

    powers = [T**i for i in range(r+1)]
    left = [even1**i for i in range(r+1)]
    right = [even0**i for i in range(r+1)]
    for z in range(r//2+1):
        n = r-2*z
        k = n+1
        mu = comb(m,f)*(2*a*b)**f*(comb(r,z)-(comb(r,z-1) if z else 0))
        w = [comb(n,i) for i in range(k)]
        common = flag*det**z
        re = [[0]*(2*k) for _ in range(2*k)]
        im = [[0]*(2*k) for _ in range(2*k)]
        for i in range(k):
            for j in range(i,k):
                poly = fmpz_poly()
                for t in range(max(0,i+j-n), i+1):
                    factor = comb(i,t)*comb(n-i,j-t)*powers[i+j-2*t]
                    poly += (left[t]*right[n-i-j+t]).left_shift(i-t)*factor
                coeff = list(map(int, (poly*common).coeffs()))
                require(len(coeff) == m+1+i-j, "polynomial degree")
                for c in (0,1):
                    for d in (0,1):
                        x = y = 0
                        for a0,(z1,z2) in zip(coeff, products(c,d,j-i), strict=True):
                            x += a0*z1
                            y += a0*z2
                        row, col = c*k+i, d*k+j
                        re[row][col], im[row][col] = x, y
                        if i < j:
                            require(x*w[i] % w[j] == y*w[i] % w[j] == 0, "metric")
                            re[col][row] = x*w[i]//w[j]
                            im[col][row] = -y*w[i]//w[j]
        reduced = tuple([[M[i][j]+M[k+i][k+j] for j in range(k)]
                         for i in range(k)] for M in (re, im))
        trace = sum(reduced[0][i][i] for i in range(k))
        require(trace > 0, "sector trace")
        yield mu, den, trace, w, reduced, (re, im)


def propose(pair, trace, w):
    # Normalize before converting arbitrarily large integers to double.
    real, imag = pair
    t = np.sqrt(np.asarray(w,dtype=np.float64))
    block = np.array([[complex(x/trace,y/trace) for x,y in zip(r,h,strict=True)]
                      for r,h in zip(real,imag,strict=True)])*t[:,None]/t
    values, q = np.linalg.eigh(block)
    q = q@((3*np.eye(len(t))-q.conj().T@q)*.5)
    def quantize(b):
        return [[round(float(x)*V) for x in row] for row in b/t[:,None]]
    return [round(float(x)*S) for x in values.clip(0,1)], quantize(q.real), quantize(q.imag)


def diag(x):
    return fmpz_mat([[a if i == j else 0 for i,a in enumerate(x)] for j in range(len(x))])


def sq(A):
    return int(sum(x*x for x in A.entries()))


def upper(num, den):
    return isqrt((int(num) << (2*PREC))//(den*den))+1


def enclose(pair, tr, w, proposal):
    # No floating-point operations below this line.
    R, I = map(fmpz_mat, pair)
    W = diag(w)
    n = len(w)
    require(n <= 154 and min(w)>0 and W*R == R.transpose()*W
            and W*I == -I.transpose()*W and sum(R[i,i] for i in range(n))==tr, "block")
    e, x, y = proposal
    require(len(e)==n and all(type(a) is int and 0 <= a <= S for a in e), "spectrum")
    X, Y = fmpz_mat(x), fmpz_mat(y)
    require(X.nrows()==X.ncols()==Y.nrows()==Y.ncols()==n, "vectors")
    D = diag(e)
    L, H = X.transpose()*W, Y.transpose()*W
    gram = sq(L*X+H*Y-diag([V*V]*n)) + sq(L*Y-H*X)
    rx, ry = (R*X-I*Y)*S-X*D*tr, (R*Y+I*X)*S-Y*D*tr
    residual = sum(c*sum(a*a+b*b for a,b in zip(A,B,strict=True))
                   for c,A,B in zip(w,rx.tolist(),ry.tolist(),strict=True))
    g = upper(gram, V*V)
    a = upper(residual, tr*S*V)
    require(max(g,a)*10**6 < UNIT, "regenerate eigensystem")
    radius = (1+isqrt(n-1))*(a+2*g)
    require(0 < radius < UNIT and 154*UNIT < 2**74, "error range")
    terms = list(map(entropy_term,e))
    # l1 spectral error <= radius/UNIT. Jensen's inequality gives the
    # entropy allowance below, including eigenvalues at or near zero.
    cost = 76*radius*(U//UNIT)
    return sum(q[0] for q in terms)-cost, sum(q[1] for q in terms)+cost


def one_flag(arg):
    u, phases, p, f = arg
    low = high = mass = count = 0
    for mul, den, tr, w, Y, M in sectors(u, phases, p, f):
        yl, yh = enclose(Y, tr, w, propose(Y, tr, w))
        ml, mh = enclose(M, tr, 2*w, propose(M, tr, 2*w))
        low += mul*tr*(yl-mh)
        high += mul*tr*(yh-ml)
        mass += mul*tr
        count += 1
    return low, high, mass, den, count


def run(u, phases, p, mapper=map):
    m = len(u)-1
    require(1 <= m <= 76 and all(type(z) is int for z in u), "amplitudes")
    require(len(phases)==m+1 and all(type(x) is type(y) is int for x,y in phases), "phase length")
    require(len({x*x+y*y for x,y in phases})==1 and any(phases[0]), "common modulus")
    require(type(p) is int and 0 < p < 25000000, "noise")
    totals = list(mapper(one_flag, [(u,phases,p,f) for f in range(m+1)]))
    den = totals[0][3]
    require(all(z[3]==den for z in totals) and sum(z[2] for z in totals)==den, "probability")
    cnt = sum(z[4] for z in totals)
    require(cnt == (m//2+1)*((m+1)//2+1), "all sectors")
    scale = 10**15
    lo = sum(z[0] for z in totals)*scale//(U*den)
    hi = -((-sum(z[1] for z in totals)*scale)//(U*den))
    require(hi >= lo, "interval")
    return dict(qubits=2*m,p_1e8=p,lo_1e15=lo,hi_1e15=hi,blocks=cnt)


def tests():
    saved = json.loads((HERE/'inputs.json').read_bytes())
    data = json.loads((HERE/'comparison.json').read_bytes())
    u, v = (saved[str(m)]['u'] for m in (39, 42))
    w = data['updated_84']
    phase = data['phase_78']
    unit78, unit84 = [(1,0)]*40, [(1,0)]*43
    require(phase == phase[::-1] and len(data['updated_78'])==40 and len(w)==43, "input")
    # The probability is exact with denominator 10^8.
    return {
        'real84': (w,unit84,19786988,1),
        'real84hi': (w,unit84,19786990,-1),
        'base84': (v,unit84,19786822,1),
        'base84hi': (v,unit84,19786824,-1),
        'base78': (u,unit78,19767287,-1),
        'phase78': (u,phase,19767287,1),
        'real78': (data['updated_78'],unit78,19767287,1),
    }


def main():
    import argparse
    from concurrent.futures import ProcessPoolExecutor
    cases = tests()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--workers', type=int, default=1)
    parser.add_argument('--case', choices=['all', *cases], default='all')
    args = parser.parse_args()
    require(args.workers >= 1, "worker count")
    pool = ProcessPoolExecutor(args.workers) if args.workers > 1 else None
    try:
        for name, (x, phases, p, sign) in cases.items():
            if args.case not in ('all', name):
                continue
            output = run(x, phases, p, pool.map if pool else map)
            print(json.dumps(dict(case=name, **output)), flush=True)
            require(output['lo_1e15']>0 if sign==1 else output['hi_1e15']<0,
                    "unresolved or unexpected sign for "+name)
    finally:
        if pool:
            pool.shutdown()


if __name__ == '__main__':
    main()
