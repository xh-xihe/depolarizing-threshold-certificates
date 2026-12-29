"""CPU recurrence for symmetric sites followed by two distinct physical qubits."""
from functools import lru_cache
from math import comb
import math
import numpy as np
from scipy.linalg import eigvalsh
def check(test,message):
    if not test:raise ArithmeticError(message)
pauli=[np.eye(2),np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])]
@lru_cache(2)
def build(n,p):
    # Start from n=0. Append one physical site at a time. Our kernel
    # K[a,b,x,y] maps a pair of Dicke indices x,y to output levels a,b.
    P=[1-p,p/3,p/3,p/3]
    T=sum(r*np.einsum('ai,bj->abij',M,M.conj()) for r,M in zip(P,pauli))
    Q=[np.ones((1,1,1,1))]
    for L in range(1,n+1):
        U=np.sqrt(np.stack([np.arange(L,0,-1),np.arange(1,L+1)])/L)
        R=[np.zeros((d,d,L+1,L+1)) for d in range(L+1,0,-2)]
        for k,M in enumerate(Q):
            h=len(M)
            V=np.sqrt(np.stack([np.arange(h,0,-1),np.arange(1,h+1)])/h)
            for a,b,i,j in zip(*np.nonzero(abs(T)>1.e-16)):
                W=T[a,b,i,j].real*np.einsum('abij,i,j->abij',M,U[i],U[j])
                R[k][a:a+h,b:b+h,i:i+L,j:j+L]+=W*np.outer(V[a],V[b])[:,:,None,None]
                if h>1:
                    u,v=1-a,1-b
                    # At fixed total excitation f, the two high-spin coefficients
                    # are V[0,f] and V[1,f-1]. The orthogonal pair uses their swap.
                    R[k+1][:,:,i:i+L,j:j+L]+=(-1)**int(a+b)*W[u:u+h-1,v:v+h-1]*np.outer(V[u,a:a+h-1],V[v,b:b+h-1])[:,:,None,None]
        Q=R
    check(np.max(abs(sum(np.einsum('aaij->ij',z) for z in Q)-np.eye(n+1)))<1.e-10,'spin trace')
    R=sum(u*v*np.einsum('ai,bj->abij',np.kron(A,B),np.kron(A,B).conj()) for A,u in zip(pauli,P) for B,v in zip(pauli,P))
    return Q,R
def H(x):
    x=(x+x.conj().T)*.5
    a=eigvalsh(x,driver='evd')
    check(a[0]>-1.e-12,'positivity')
    a=a[a>0]
    return -a @ np.log2(a)
def eval_ci(K,V):
    Q,R=K
    W=V.reshape(len(Q[0]),4,2)
    X=np.einsum('ika,jlb,cdkl->ijacbd',W,W.conj(),R,optimize=True)
    S=0;tr=0
    for M in Q:
        d=4*len(M)
        J=np.einsum('xyij,ijacbd->axcbyd',M,X,optimize=True).reshape(2,d,2,d)
        B=J[0,:,0]+J[1,:,1]
        tr+=B.trace().real
        S+=H(B)-H(J.reshape(2*d,2*d))
    check(abs(tr-1)<1.e-10,'normalization')
    return float(S)
def rep_ci(n,p,w):
    # Repetition basis, then logical Hadamard. Analytic two by two blocks.
    a,b,t=1-2*p/3,2*p/3,1-4*p/3
    U=np.array([[1.,-1.],[1.,1.]])*np.sqrt(w)/math.sqrt(2)
    A,B=[np.outer(z,z) for z in U]
    D=a**n*A+b**n*B;E=b**n*A+a**n*B;L=t**n*np.outer(U[0],U[1])
    S=H(np.array([[D.trace(),L.trace()],[L.trace(),E.trace()]]))-H(np.block([[D,L],[L.T,E]]))
    for i in range(1,n):
        T=a**(n-i)*b**i*A+b**(n-i)*a**i*B
        S+=comb(n,i)*(H(np.array([[T.trace()]]))-H(T))
    return float(S)
