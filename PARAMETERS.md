# What must be checked when changing the parameters

The experiments are pointwise. Each uses one rational value $q$ and one exponent $s$. We use the unassisted qubit channel

$$
\mathcal D_q(\rho)=(1-q)\rho+\frac q3(X\rho X+Y\rho Y+Z\rho Z).
$$

The analytic reference is [Luqman Osman, commit 1f215b5a](https://github.com/frostlinex/depolarizing-capacity-threshold/tree/1f215b5a357d19c1b82c0fe4049b79fc51e15db3). That work analyzes a fixed exponent in a small interval around its own crossing. Our values are outside that interval. We evaluate the numerical hypotheses directly at the new points. We do not use the old root bracket or extrapolate an angle derivative.

## 1. Base experiment and harmonic comparison

Set the auxiliary noise $p_b=q$. The additional receiver map used to match noise levels in [the original combination step](https://github.com/frostlinex/depolarizing-capacity-threshold/blob/1f215b5a357d19c1b82c0fe4049b79fc51e15db3/proof/10_global.md) can then be the identity. The spin fraction $9117/12500$, multiplicity parameter $0.0656885714$, bias interval $[-0.6,9117/12500]$ and column widths $(141,111,83)$ are unchanged. The replacement profile, wave and lift are fixed integer data in each directory.

For $V=1/(1-s)$, write the required margin using the [enclosure notation](https://github.com/frostlinex/depolarizing-capacity-threshold/blob/1f215b5a357d19c1b82c0fe4049b79fc51e15db3/proof/06_enclosure.md) as

$$
\Delta=\mathcal H+\omega-\log 2+2A-B_* - 2H(V/2,0).
$$

The [spin calculation](https://github.com/frostlinex/depolarizing-capacity-threshold/blob/1f215b5a357d19c1b82c0fe4049b79fc51e15db3/proof/04_spins.md) uses $b_*=\log 2+B_*$. Substituting this identity explains the $\log 2$ term when comparing the displayed expression with Eq. (5).

For the seven points from 0.221448470 through 0.221448487 we kept the three-use seed and height grid. We varied the sender profile together with the wave, exponent and lift. In the later searches we recomputed the active receiver constraints during optimization. The search scores play no role in verification. At 0.221448487 the [replay](certificate_221448487/replay.txt) covered 5,892,274 contour intervals including shared endpoints. The calculations use the same underlying interval library.

At 0.221448488 we removed the constraints fixing all three column values at one contour height during the search. We continued to check the entire contour in the verifier. The three-use seed and height grid are unchanged. At 0.221448488 the [replay](certificate_221448488/replay.txt) covered 5,892,724 contour intervals including shared endpoints. The calculations use the same underlying interval library.

For the new profile and wave we constrained the first-order change of the contour decay at its estimated minimum. The full interval calculation checks the resulting integer inputs over every height cell. At 0.221448489 the [replay](certificate_221448489/replay.txt) covered 5,897,414 contour intervals including shared endpoints. The calculations use the same underlying interval library.

At 0.221448494 we continued the constrained wave and profile optimization for one more round. We evaluated the exponent, receiver costs and lift at the final physical noise using the same seed and grid. At 0.221448494 the [replay](certificate_221448494/replay.txt) covered 5,897,917 contour intervals including shared endpoints. The calculations use the same underlying interval library.

At 0.221448497 we continued the search using a single first-order contour constraint. We kept the same seed and grid and recomputed both numerical comparisons at the target noise. At 0.221448497 the [replay](certificate_221448497/replay.txt) covered 5,898,870 contour intervals including shared endpoints. The calculations use the same underlying interval library.

At 0.221448500 we ranked proposals at a common target noise and reduced the optimization step size. The final interval checks cover the whole grid with the three-use seed unchanged. At 0.221448500 the [replay](certificate_2214485/replay.txt) covered 5,898,969 contour intervals including shared endpoints. The calculations use the same underlying interval library.

At 0.221448465 we varied the search step size, frequency weights and lift iteration depth. We retained the sender profile, three-use seed and height grid of 0.221448450. We used the new exponent at the new total noise in both numerical comparisons.

At 0.221448450 we kept the three-use seed, integer sender profile and height grid of 0.221448405. We estimated the effect of each coefficient on the cost after several steps of the nonnegative lift solver, including the effects on neighboring heights. We constrained the values of the three complex columns at a limiting left-boundary height during each local update. We then rescored candidate waves on a finer grid and rounded the coefficients to integers. The search objective does not enter the verification.

The earlier runs at 0.221448400 and 0.221448405 use the same wave as each other, with distinct exponents and lifts. They share the profile and resolution of the 0.2214483881 run.

The supplied verifier calls the original interval routines with the new inputs. It recomputes moment bounds, receiver costs, poles, the contour estimates and the harmonic extension. Adjacent segments share an endpoint. At a shared node it uses a componentwise maximum of the two upper bounds. The new grid size changes the height step, Fourier weights, curvature corrections and tail checks. The cost includes twice the uniform upward shift, including when that shift is nonzero.

The original experiment recorded $\Delta>4\times10^{-8}$. The [analytic inequality (5)](https://github.com/frostlinex/depolarizing-capacity-threshold/blob/1f215b5a357d19c1b82c0fe4049b79fc51e15db3/proof/03_frequency.md) requires $\Delta>0$ and then a fixed $\epsilon>0$ with $4\epsilon<\Delta$. The common choice $\epsilon=10^{-10}$ satisfies the strict inequality at every listed point. The reference logs give the following interval enclosures.

| $q$ | Enclosed margin |
|---|---|
| 0.221448372051 | $4.1429321099882618729324960\times10^{-8}\ \pm 4.36\times10^{-34}$ |
| 0.2214483881 | $1.3051887066709696432711393\times10^{-8}\ \pm 7.09\times10^{-34}$ |
| 0.221448400 | $6.0977411035113259600384623\times10^{-8}\ \pm 4.80\times10^{-34}$ |
| 0.221448405 | $7.899675985429985345317564\times10^{-9}\ \pm 6.61\times10^{-34}$ |
| 0.221448450 | $4.2582432525944349279216918\times10^{-8}\ \pm 5.00\times10^{-34}$ |
| 0.221448465 | $5.5358082724011800170439549\times10^{-8}\ \pm 7.46\times10^{-34}$ |
| 0.221448470 | $7.3320734800219015206519830\times10^{-8}\ \pm 9.17\times10^{-34}$ |
| 0.221448476 | $2.1339796540445043319793283\times10^{-8}\ \pm 7.95\times10^{-34}$ |
| 0.221448477 | $1.0982183458805624370407357\times10^{-8}\ \pm 5.40\times10^{-34}$ |
| 0.221448479 | $4.451961987717072458561693\times10^{-9}\ \pm 3.92\times10^{-34}$ |
| 0.221448480 | $4.0232817263145468142418836\times10^{-8}\ \pm 5.13\times10^{-34}$ |
| 0.221448481 | $4.180918002098990118533169\times10^{-9}\ \pm 7.68\times10^{-34}$ |
| 0.221448487 | $5.23414770972019819574472\times10^{-10}\ \pm 4.62\times10^{-34}$ |
| 0.221448488 | $9.425097037369644023716462\times10^{-9}\ \pm 9.27\times10^{-34}$ |
| 0.221448489 | $6.1396235149284078615486458\times10^{-8}\ \pm 8.09\times10^{-34}$ |
| 0.221448494 | $1.0901410481831740234296230\times10^{-8}\ \pm 7.60\times10^{-34}$ |
| 0.221448497 | $3.972423978511479629909965\times10^{-9}\ \pm 9.00\times10^{-34}$ |
| 0.221448500 | $1.1634353098317931537881007\times10^{-8}\ \pm 4.65\times10^{-34}$ |

At 0.221448465 both the initial calculation and the [full replay](certificate_221448465/replay.txt) used four segments. The replay covered 5,889,082 contour intervals including shared endpoints. We also recomputed the harmonic comparison using the stored integer tables at 176 bits. The numerical checks share the same underlying interval library.

For 0.221448450 the first calculation used five segments. We also recomputed the harmonic comparison from the integer tables at 176 bits. The [four-segment replay](certificate_22144845/replay.txt) rebuilt the contour bounds from scratch and counted 5,859,430 contour intervals including shared endpoints. The physical and auxiliary probabilities agree. The replay and initial calculation use the same underlying interval library.

## 2. Three-use condition at the same noise

Following the [seed calculation](https://github.com/frostlinex/depolarizing-capacity-threshold/blob/1f215b5a357d19c1b82c0fe4049b79fc51e15db3/proof/07_seed.md), each angle.py evaluates all 64 Pauli words by integer arithmetic. A common scaling of the four moments cancels in

$$
r=\frac{\alpha+\beta-k-l}{k-l},\qquad
g=\frac{\alpha-\beta}{k-l},\qquad z=\sqrt{r^2-1}.
$$

The code checks parity, centering, moment inequalities, $1<g<2$ and $1<r<1+g$. Integer square-root bounds and rational alternating-series enclosures give

$$
S(q)=\frac{\arctan(2z/(z^2+g(g+2)))}{\pi/2-\arctan z}<s.
$$

At $q=0.221448500$, the upper endpoint for $S(q)$ is $0.00888237794340897359056654812735018$. The chosen exponent is $0.00888237794341$. Rounding both to the same short decimal before comparison would lose the sign.

## 3. Conditional inference

Under the zero-capacity hypothesis, the [binary](https://github.com/frostlinex/depolarizing-capacity-threshold/blob/1f215b5a357d19c1b82c0fe4049b79fc51e15db3/proof/01_binary.md), [marking](https://github.com/frostlinex/depolarizing-capacity-threshold/blob/1f215b5a357d19c1b82c0fe4049b79fc51e15db3/proof/02_marks.md) and frequency arguments would force a power inequality on every finite tensor power $F$ of the physical channel,

$$
|\langle v|F^*(X)|u\rangle|^2
\leq \langle u|F^*(X^\dagger X)|u\rangle^{1-s}
\langle u|F^*(XX^\dagger)|u\rangle^s.
$$

Here $u,v$ are unit vectors and $X$ denotes an arbitrary output operator. The strict angle inequality is the input to the cancellation, [Gaussian angle](https://github.com/frostlinex/depolarizing-capacity-threshold/blob/1f215b5a357d19c1b82c0fe4049b79fc51e15db3/proof/09_angles.md) and [ordered-moment transfer](https://github.com/frostlinex/depolarizing-capacity-threshold/blob/1f215b5a357d19c1b82c0fe4049b79fc51e15db3/proof/08_transfer.md) arguments that would give a finite-block violation at the same $s$. Their conjunction yields the conditional positive-capacity claim.

The most useful independent checks would examine the frequency argument, the applicability of the [analytic column estimates](https://github.com/frostlinex/depolarizing-capacity-threshold/blob/1f215b5a357d19c1b82c0fe4049b79fc51e15db3/proof/05_column.md) to the changed inputs and grid, and the limit back to a finite physical block. The code establishes the numerical signs. It cannot settle those analytic questions on its own.
