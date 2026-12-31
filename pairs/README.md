# Positive coherent information for 84 physical qubits

**Update.** The [latest input](TRANSFER148.md) reaches **0.19988825** at 148 qubits. The [136-qubit input](TRANSFER136.md) reached 0.19965518. The [128-qubit input](TRANSFER128.md) reached 0.19950386. The [124-qubit input](TRANSFER124.md) reached 0.19939013. The [118-qubit input](TRANSFER118.md) reached 0.19924867. The [earlier 114-qubit result](CONTINUEDMETRIC.md) reached 0.19901082. The [first curvature-based refinement](LOCALMETRIC.md) reached 0.19868891. The [later 108-qubit input](ADVANCED.md) reached 0.19839825. The [preceding 108-qubit input](OPTIMIZED.md) reached 0.19839010. The [earlier 114-qubit input](BLOCK114.md) reached 0.19836183. The [original 106 and 108 qubit inputs](LONGER.md) reached 0.19834974 and 0.19834857. The [preceding study](SHIFTED.md) covers 94, 96 and 98 qubits. The [earlier vectors](EXTENSION.md) cover 90 and 92 qubits. The [first extension](CONTINUATION.md) covers 84, 86 and 88 qubits. The [refined calculation](REFINED.md) covers a 78-qubit phase comparison and two earlier 84-qubit vectors. The original standard-library check follows below.

For the input on 42 pairs, the coherent information of the **entire block** lies in $[4.3649,7.6595]\times10^{-9}$ bits at total Pauli error $p=0.19786459$. This gives more than $5.1963\times10^{-11}$ bits per use. At $p=0.19787187$ the same input gives $[-7.6549,-4.3602]\times10^{-9}$ bits. The negative sign places no restriction on other inputs. Both calculations use all 484 output sectors. This finite result is independent of the frequency argument used elsewhere in this repository.

## Reproduce the result

From the repository root with Python 3.12 and assertions enabled, run

~~~sh
python -I -S -B pairs/verify.py
~~~

The files named pair42_*.gz store proposed eigensystems for the default case. Use the option --pairs 41 or --pairs 40 for the saved 82- and 80-qubit cases. [The verifier](verify.py) reconstructs both output matrices from [the signed input amplitudes](inputs.json) and checks the enclosures using integer arithmetic. It uses only the Python standard library for this check.

To generate fresh proposals, install NumPy and run the following command, setting the pair count to any integer from 33 to 42.

~~~sh
python -B pairs/verify.py --pairs 42 --rebuild
~~~

The floating-point eigensolver only supplies candidates. On a different platform the proposals may differ or fail the residual test. Only a successful integer check supports a sign. In the [full table](intervals.json), multiply p_1e8 by $10^{-8}$ and lo_1e13 and hi_1e13 by $10^{-13}$ to obtain the noise and the interval in bits. For the shorter codes we provide the inputs and rebuilding procedure. The original eigenvector grids used 64 fractional bits through 37 pairs and 80 for 38 to 42 pairs. Rebuilding uses 80 throughout.

| Physical uses | Positive at | Negative at |
|---:|---:|---:|
| 66 | 0.19715496 | 0.19715758 |
| 68 | 0.19724783 | 0.19725269 |
| 70 | 0.19729671 | 0.19730562 |
| 72 | 0.19743809 | 0.19744190 |
| 74 | 0.19754228 | 0.19754901 |
| 76 | 0.19759200 | 0.19760440 |
| 78 | 0.19767024 | 0.19767526 |
| 80 | 0.19777186 | 0.19778130 |
| 82 | 0.19784012 | 0.19785768 |
| 84 | 0.19786459 | 0.19787187 |

## Input and physical channel

For a binary word $x$ of length $m$, let $E(x)$ duplicate each bit, and let $|x|$ count the ones. For the signed integers $u_i$ in the input file, take $Z=2\sum_i\binom mi u_i^2$ and use the purification

$$
|\Psi\rangle= Z^{-1/2}\sum_x (u_{|x|}|0\rangle+u_{m-|x|}|1\rangle)_R |E(x)\rangle.
$$

The reference $R$ stays outside the channel. Each physical qubit experiences an independent depolarizing channel with probabilities $1-p,p/3,p/3,p/3$ for $I,X,Y,Z$, respectively. All output events contribute to $I_c=S(B)-S(RB)$.

Write $a=1-2p/3$ and $b=2p/3$. Each output pair splits into orthogonal sectors. In the even sector the diagonal elements mix with weights $a^2,b^2$ and the off-diagonal elements scale by $(a-b)^2$. Each odd outcome contributes $ab$ times the partial trace over the logical bit. For $f$ odd pairs the multiplicity of the flag is $\binom mf 2^f$.

## Integer matrices

The remaining $r=m-f$ logical sites have permutation symmetry. The sector of spin $r/2-z$, for $0\le z\le\lfloor r/2\rfloor$, has multiplicity $\binom rz-\binom r{z-1}$, with negative indices giving zero. These multiplicities follow by taking differences of adjacent weight space dimensions. Permutation invariance makes the operator scalar on each multiplicity factor. Choose $z$ disjoint singlet pairs and a symmetric state of the remaining $N=r-2z$ sites to compute one copy of each spin block.

Let $u_i^0=u_i$, $u_i^1=u_{m-i}$. For strings of weights $i,j$ with $s$ common ones, put $h=i+j-2s$. Dropping the global normalization and common flag factor, the matrix element at reference indices $c,d$ is

$$
E_{cd}(i,j,s)=(a-b)^{2h}\sum_t [q^t]\,(1+q)^f (b^2+a^2q)^s(a^2+b^2q)^{r-h-s}u^c_{i-s+t}u^d_{j-s+t}.
$$

Here $q$ is a formal variable. The three polynomial factors account for traced sites, shared ones and shared zeros. In the unnormalized symmetric basis the block entries are

$$
M_{ci,dj}=\sum_{\ell=0}^z\sum_k(-1)^\ell \binom z\ell
 \binom ik\binom{N-i}{j-k}E_{cd}(i+z,j+z,z-\ell+k).
$$

The sign counts the $\ell$ singlets with opposite row and column orientations. The two choices per singlet cancel their normalization. For a fixed symmetric row, count columns with $k$ shared ones to obtain the last two binomial coefficients. The matrix obeys $WM=M^\top W$ with diagonal metric $W_{ci,ci}=\binom Ni$. Tracing out $R$ gives the output block $Y$. The code clears denominators, checks the weighted symmetry relations and equal traces, and verifies that block probabilities with all multiplicities sum to one. Both entropies contain the same classical entropy of the blocks, so only the weighted differences of normalized block entropies remain.

## Spectral and entropy errors

Set $H=W^{1/2}MW^{-1/2}/\mathrm{Tr}(M)$ and likewise for $Y$. The channel construction gives positive semidefinite, trace-one matrices. Let $X$ contain the proposed vectors after multiplication by $W^{1/2}$, and $D$ the diagonal of proposed eigenvalues in $[0,1]$ with denominator $2^{50}$. Squared Frobenius norms use only integer weights. We check

$$
\|X^\top X-I\|_F<2^{-43},\qquad \|HX-XD\|_F<2^{-43}.
$$

For the orthogonal polar factor $U$ of $X$, the singular values imply $\|X-U\|_2<2^{-43}$. Since $\|H\|_2,\|D\|_2\le1$, we obtain $\|H-UDU^\top\|_2<3\cdot2^{-43}<2^{-41}$. Thus the ordered eigenvalues differ by at most $\delta=2^{-41}$. Concavity of $-x\log_2x$ bounds its variation over intervals of that length by $41\delta$, including at zero.

For $x$ scaled to $[1,2]$, the code sums the first 28 odd powers in the series for $2\,\mathrm{atanh}((x-1)/(x+1))$. The tail ratio is at most $1/9$. The code bounds rounding and the omitted tail. It uses $44\delta$ per eigenvalue including these errors and rounds the final interval outward to $10^{-13}$ bits. The sign check requires strict separation from zero. This validates the supplied numerical evidence subject to the block reduction and error analysis above. Independent mathematical review is welcome.
