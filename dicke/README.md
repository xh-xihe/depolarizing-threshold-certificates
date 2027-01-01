# Finite mod-three Dicke witnesses

These are finite evaluations of particular inputs. The channel applies each nonidentity Pauli with probability $p/3$. Results are in bits per block. Divide a positive lower endpoint by the number of physical qubits to get an achievable rate in qubits per use.

## Attribution and scope

The mod-three Gaussian construction follows [Henry](https://zenodo.org/records/24990550) and the low-weight adjustments and integer rounding follow [Togawa-Sakico](https://github.com/Togawa-Sakico/depolarizing-threshold/tree/888ee2d434fce3c2a4c0e34b415e488ce409b799). Their repository already reports a positive example at 124 uses and total error 0.200 and one at 240 uses and 0.201. We used the same 124- and original 240-qubit inputs at higher noise. We selected the parameters of the additional rows. The earlier 180-qubit example at 0.200 used 46, 1.76 and 110. We make no claim of priority for the family or optimality at any length. These checks do not use the analytic implication in the separate threshold study.

## Results

| Qubits | Mean parameter | Width parameter | Cutoff | Total error | Enclosure for coherent information, units of $10^{-24}$ bits per block |
|---:|---:|---:|---:|---:|---:|
| 124 | 59 | 170 | 124 | 0.20004 | [2431100600, 2432773884] |
| 124 | 59 | 170 | 124 | 0.200042 | [439484257, 441157543] |
| 124 | 59 | 170 | 124 | 0.200043 | [-556321707, -554648419] |
| 124 | 59 | 170 | 124 | 0.20005 | [-7526922271, -7525248973] |
| 148 | 54 | 172 | 148 | 0.20038 | [47480569120, 47482250421] |
| 148 | 54 | 172 | 148 | 0.200385 | [4212990535, 4214671842] |
| 148 | 54 | 172 | 148 | 0.200386 | [-4440481146, -4438799837] |
| 148 | 54 | 172 | 148 | 0.20039 | [-39054221178, -39052539863] |
| 180 | 49 | 174 | 126 | 0.2005 | [5739088290672, 5739090009667] |
| 180 | 49 | 174 | 126 | 0.2006 | [-1234591171858, -1234589452737] |
| 180 | 51 | 172 | 126 | 0.2006 | [2450613283196, 2450615000679] |
| 180 | 54 | 171 | 126 | 0.2007 | [866119000390, 866120719760] |
| 180 | 51 | 172 | 126 | 0.20085 | [-3588618740178, -3588617022382] |
| 180 | 57 | 170 | 126 | 0.20085 | [159306667817, 159308389294] |
| 180 | 61 | 168 | 144 | 0.201 | [24980552827, 24982275853] |
| 180 | 65 | 168 | 144 | 0.2011 | [5676606549, 5678335754] |
| 180 | 65 | 168 | 144 | 0.20113 | [3647765149, 3649494391] |
| 180 | 65 | 164 | 144 | 0.20119 | [1077528805, 1079249264] |
| 240 | 51 | 172 | 140 | 0.2011 | [1451282529375, 1451284340614] |
| 240 | 51 | 172 | 140 | 0.2012 | [-925788053547, -925786242202] |
| 240 | 53 | 170 | 140 | 0.2012 | [723200923514, 723202732648] |
| 240 | 54 | 167 | 140 | 0.2013 | [275007309943, 275009114522] |
| 240 | 59 | 168 | 140 | 0.20145 | [59380315198, 59382125416] |
| 240 | 61 | 166 | 140 | 0.20155 | [18597916857, 18599725049] |
| 240 | 63 | 164 | 140 | 0.20165 | [5013853084, 5015659280] |
| 240 | 63 | 164 | 140 | 0.20168 | [3611048479, 3612854707] |
| 240 | 64 | 160 | 140 | 0.201735 | [899620269, 901420189] |

With the inputs held fixed, the signs at 124 uses differ between 0.200042 and 0.200043. At 148 uses they differ between 0.200385 and 0.200386. In each pair only the noise changes. These intervals concern the listed inputs and do not upper-bound channel capacity.

At fixed length and fixed total error, the sign changes when we increase the mean parameter by 2 and decrease the width parameter by 0.02. The cutoff stays fixed. This comparison is available at 180 uses and total error 0.2006 and at 240 uses and total error 0.2012. At 180 uses and total error 0.20085, changing the mean parameter from 51 to 57 and the width from 1.72 to 1.70 also changes the sign from negative to positive at the same cutoff. The normalized reference weights may also change. A negative row limits only the specified input. Two checks use different dyadic precisions and different truncation points for the same quadrature. The table contains the wider enclosures. Both checks use FLINT.

## Reproduce

Use Python 3.12 with python-flint 0.9.0. From the repository root, run

~~~sh
python -B dicke/verify.py
~~~

To check the 240-qubit result at 0.201735, run `python -B dicke/verify.py 240_20173500`. The verifier deterministically regenerates the two integer vectors in [inputs.json](inputs.json) and checks both the enclosure and its sign. Assertions must be enabled. Inputs use normalized Dicke vectors $|D_{n,k}\rangle$. For row label $r=0,1$ the amplitude on $|r\rangle |D_{n,k}\rangle$ vanishes unless $k\bmod3=r$ and $k$ is at most the cutoff. Write $\mu$ for the mean parameter and $w$ for the width parameter divided by 100. Round
$$
10^9 u_k\exp[-(k-\mu)^2/(2\mu w^2)]
$$
to the nearest integer, breaking ties upwards. The factors at $k=0,1,3,4$ are $1.170,1.060,1.008,1.002$. All others are one. Normalize the entire purified vector once.

## Derivation of the checks

**Basis conversion.** Divide each integer by $\sqrt{\binom nk}$ to get the amplitude per bit string. Round toward zero on the grid $2^{-L}$ with $L=\lfloor n/2\rfloor+171$. Integer square roots implement this step. The norm error before normalization is at most $2^{(n+1)/2-L}$, and the original norm is at least one. Normalization at most doubles this bound. Contractivity therefore gives trace distance below $2^{-162}$ for both outputs. The entropy continuity bound $2[241\cdot 2^{-162}+h_2(2^{-162})]$ is below $10^{-24}$ for $n\le240$. An extra unit is charged at each end of the final interval.

**Sector matrices.** Put $b=2p/3$, $a=1-b$ and $c=a-b$. The local channel applied to $(1,x)^T(1,y)$ gives
$$
K=\begin{pmatrix}a+bxy&cy\\cx&b+axy\end{pmatrix},
\qquad \det K=ab(1+xy)^2.
$$
Schur decomposition gives the symmetric power of order $s=n-2f$ times $(\det K)^f$, repeated $\binom nf-\binom n{f-1}$ times. Sum over columns of weight $j$ at one row of weight $i\le j$. Remove the factor $y^{j-i}$ and set $z=xy$. Peeling off one occupied row position gives
$$
P_s(i,j)=(b+az)P_{s-1}(i-1,j-1)+czP_{s-1}(i-1,j)
$$
with $P_s(0,j)=\binom sj c^j(a+bz)^{s-j}$. The coefficients are paired with products of input amplitudes at distance $j-i$. Repeated adjacent addition incorporates $(1+z)^{2f}$. All denominators are cleared with integers. To recover symmetric coordinates multiply each row sum by $\sqrt{w_i/w_j}$ with $w_i=\binom si$. The joint output splits by weight minus reference label modulo three. Tracing over the label gives the receiver matrix. Common sector probabilities sum exactly to one, and the classical and multiplicity entropies cancel between the two outputs.

**Entropy.** For each normalized positive semidefinite matrix use
$$
S(\rho)=(\ln 2)^{-1}\int_0^\infty
\log\!\left(\frac{\det(I+\rho/t)}{1+1/t}\right)dt.
$$
This follows by integrating term by term over the eigenvalues. Every real symmetric submatrix is rounded toward zero on the $2^{-128}$ grid and its diagonal is raised by its dimension in grid units. The change is positive semidefinite by diagonal dominance. Across all submatrices of total size $d$ its trace is at most $2d^2/2^{128}$. This trace also bounds the increment of $t\log\det(I+\rho/t)$, by integrating its directional derivative. The verifier subtracts the rounding allowance on the lower side. It evaluates integer characteristic polynomials at rational nodes and encloses logarithms with Arb.

Write $t=e^u$, $h=\ln(3/2)$ and $t_j=e^{jh}$. Use $-145\le j\le125$. Before multiplying the sum by $h/\ln2$, the omitted tails are bounded by
$$
d t_{-145}[2(\ln 2+145h)+6h]+1/t_{125}.
$$
Sum the two geometric bounds $dt\log(1+1/t)$ at the low end and $1/(2t)$ at the high end. For the infinite grid, split into nonnegative eigenvalue contributions $t[\ln(1+\lambda/t)-\lambda\ln(1+1/t)]$. Integration by parts gives the Fourier transform
$$
\pi(\lambda^{1-i\omega}-\lambda)/[(1-i\omega)\sin(\pi(1-i\omega))].
$$
The zero-frequency value is $-\lambda\ln\lambda$. At other frequencies the absolute value is bounded by that value times $\pi|\omega|/\sinh(\pi|\omega|)$ using $|e^{i\theta}-1|\le|\theta|$. At $\lambda=0,1$ the contribution vanishes. Poisson summation bounds the relative grid error by $4zr/[(1-r^2)(1-r)^2]$ with $z=2\pi^2/h$ and $r=e^{-z}$. The verifier subtracts the two entropy intervals and combines sectors with exact rational weights. This is a computer-assisted calculation subject to review.
