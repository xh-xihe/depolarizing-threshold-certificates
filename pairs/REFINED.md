# Direct finite-block checks at 78 and 84 qubits

At total nonidentity Pauli probability $p=0.19786988$, an explicit 84-qubit input gives coherent information in **$[5.865,14.445]\times10^{-12}$ bits per block**. Dividing by 84 gives a capacity lower bound greater than $6.98\times10^{-14}$ qubits per use. This is a finite calculation independent of the analytic transfer discussed at the repository root. The rate is very small.

The two improvements can be separated. The [earlier input](inputs.json) already works at $0.19786822$ after tightening the entropy error bounds. It has negative coherent information at $0.19786824$. Changing the real amplitudes within the same family gives the higher positive point. A negative sign only concerns that particular input.

## Reproduction

Use Python 3.12 from the repository root. The verifier needs NumPy for spectral proposals and python-flint for integer polynomials and matrices. Run the last command to check all seven cases. The default is one worker.

~~~sh
python -m pip install numpy python-flint==0.9.0
python -B pairs/refine.py --case real84
python -B pairs/refine.py --workers 2
~~~

The following intervals are in **units of $10^{-15}$ bits per block**. Each probability is an exact decimal. Integer endpoints are rounded outwards. Floating-point proposals can vary by platform and change the width of an accepted interval. The [verifier](refine.py) recomputes the signs without reading the [saved intervals](refined_intervals.json).

| Case | Qubits | $p$ | Lower | Upper | Sectors |
|---|---:|---:|---:|---:|---:|
| base84 | 84 | 0.19786822 | 14479 | 23041 | 484 |
| base84hi | 84 | 0.19786824 | −18528 | −9995 | 484 |
| real84 | 84 | 0.19786988 | 5865 | 14445 | 484 |
| real84hi | 84 | 0.19786990 | −26889 | −18329 | 484 |
| base78 | 78 | 0.19767287 | −291277 | −283287 | 420 |
| phase78 | 78 | 0.19767287 | 281196 | 289058 | 420 |
| real78 | 78 | 0.19767287 | 4539061 | 4546995 | 420 |

## What changed in the input

Each of $m$ logical bits is repeated twice. For each logical string of weight $k$, the two reference components before normalization are $z_k u_k$ and $z_k u_{m-k}$. The baseline cases use the signed integers in inputs.json and $z_k=1$. The [additional data](comparison.json) provide two new real vectors and a separate set of phase factors.

For phase78, keep the original 39-pair vector and use the Gaussian integers in phase_78 for $z_k$. They all have the same nonzero modulus, absorbed into normalization. This is a diagonal unitary on the physical input. It preserves the input spectrum, reference marginal and computational-basis probabilities. The coherent information changes sign. For real78 and real84, use updated_78 and updated_84 respectively with $z_k=1$. Allowing the real magnitudes to change gives a larger value in the 78-qubit comparison. The comparisons do not establish an advantage of complex over optimized real inputs or an optimal threshold for the family.

## Reconstructing both output states

Here is a polynomial implementation of the [sector decomposition](README.md). Put $a=1-2p/3$, $b=2p/3$, $A=a^2$, $B=b^2$, $T=(a-b)^2$. Mark the row and column input weights by $x,y$ and write $q=xy$. The even output of a pair has generating matrix

$$
 P(x,y)=\begin{pmatrix} A+Bq & T y \\ T x & B+Aq \end{pmatrix}.
$$

Each of the two odd outputs gives $ab(1+q)$. For $f$ odd sites take the factor $\binom mf(2ab)^f$. Of the remaining $r=m-f$ sites, place $2z$ in $z$ singlet pairs and $n=r-2z$ in the symmetric representation. The multiplicity is $\binom rz-\binom r{z-1}$ with the negative index interpreted as zero. Each singlet gives $\det P$. For row and column weights $i,j$ of the unnormalized symmetric basis, the polynomial left to contract is

$$
 (1+q)^f(\det P)^z
 \sum_{t=\max(0,i+j-n)}^{\min(i,j)}
 \binom it\binom{n-i}{j-t} T^{i+j-2t}
 x^{i-t}y^{j-t}(B+Aq)^t(A+Bq)^{n-i-j+t}.
$$

Here $t$ counts shared ones. Replace $x^k y^\ell$ by the row amplitude at weight $k$ times the conjugate column amplitude at weight $\ell$, with the corresponding reference indices. This yields the joint matrix. Summing its diagonal reference blocks gives the receiver matrix. Both have the same trace in each sector. Their sector probabilities, including multiplicities, are equal and sum to one. Thus the flag and multiplicity entropies cancel in the coherent information. The verifier clears common denominators and checks these identities with integers.

## Bounding spectral and entropy errors

For either integer block $M$ let $W$ have entries $\binom ni$ on the diagonal, repeated for the two reference components when present. The normalized Hermitian matrix is $H=W^{1/2}MW^{-1/2}/\mathrm{Tr}(M)$. The physical construction gives $H\succeq0$ and unit trace. The program checks weighted Hermiticity. The proposed eigenvectors have the form $Q=W^{1/2}(X+iY)/2^{98}$ for integer $X,Y$. The proposed diagonal $E$ has entries in $[0,1]$ on a $2^{-58}$ grid.

Using integer sums of squares the program rounds the two Frobenius norms $\|Q^\dagger Q-I\|_F$ and $\|HQ-QE\|_F$ upward on a $2^{-66}$ grid to obtain $g$ and $h$. It requires both below $10^{-6}$. For the unitary polar factor $U$ of $Q$, the singular values give $\|Q-U\|_F\le g$. Since both operator norms are at most one, $\|H-UEU^\dagger\|_F\le h+2g$. By Hoffman–Wielandt and Cauchy–Schwarz the ordered spectra differ in total absolute error by at most

$$
 L=\lceil\sqrt d\rceil(h+2g),\qquad 2^{-66}\le L<1,\quad d=\dim H\le86.
$$

For $s(x)=-x\log_2 x$, concavity bounds the change over distance $e$ in $[0,1]$ by $s(e)+e\log_2(\mathrm e)$, including at zero. Summing and using concavity again gives a total allowance $L(\log_2(d/L)+\log_2(\mathrm e))<75L$.

For the proposed terms, scale each positive argument to $[1,2]$ by a power of two. Compute its natural logarithm using 30 odd powers of $2\,\mathrm{atanh}((x-1)/(x+1))$, with the factor of 2 outside the series. The omitted tail is bounded by $2(9/8)/(61\cdot3^{61})<2^{-80}$. Each of the 30 terms is rounded down on the $2^{-80}$ grid. Adding 31 grid units bounds the logarithm above. The same procedure encloses $\ln 2$. All divisions and final endpoints are rounded outwards. The program subtracts opposite entropy endpoints and sums with exact sector weights before checking strict separation from zero. Independent review of the reduction and implementation is welcome.
