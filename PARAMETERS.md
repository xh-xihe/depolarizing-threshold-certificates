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

From 0.221448488 through 0.221448502 we retained the three-use seed, the spin sector and the grid of 262,144 cells. We first freed the three column values at the estimated minimum of the contour decay. In subsequent searches we constrained only the first-order change of the decay at that location, updating the location after each accepted step. Finally we compared proposals at a common target noise, which exposed parameter sets that performed poorly away from the noise used to generate them.

In the earlier runs at 0.221448498 and 0.221448502 the integer wave and sender profile are identical. The exponents and the lifts were recomputed separately. The [first replay](certificate_221448498/replay.txt) clears the extra buffer and the [second replay](certificate_221448502/replay.txt) clears the strict positivity test. The [intermediate point](certificate_2214485/replay.txt) uses a different wave and profile. Each log records the complete coverage of the height grid including shared endpoints. The five-segment runs use the same interval library. External mathematical review remains open.

At 0.221448503 we used a denser search grid for the wave and the sender profile. We retained the three-use seed and used the full verification grid for both runs. At 0.221448503 the [replay](certificate_221448503/replay.txt) covered 5,899,544 contour intervals including shared endpoints. The calculations use the same underlying interval library.

In the earlier checks at 0.221448504 and 0.221448500 we used the same wave and sender profile. We varied the exponent and recomputed the harmonic bound at each noise level. The 0.221448500 entry uses the larger of the two verified margins at that noise. At 0.221448504 the [replay](certificate_221448504/replay.txt) covered 5,900,447 contour intervals including shared endpoints. The calculations use the same underlying interval library.

The previous checks at 0.221448502, 0.221448505 and 0.221448506 use the same revised wave and sender profile. We kept the three-use seed, varied the wave and profile together, then recomputed the exponent and harmonic lift at each noise level. The table shows the larger verified margin at 0.221448502. At 0.221448506 the [replay](certificate_221448506/replay.txt) covered 5,901,098 contour intervals including shared endpoints. The calculations use the same underlying interval library.

The [earlier replay at 0.221448502](certificate_221448502/replay.txt) used a different input profile and gave a margin of about $4.17892\times10^{-9}$. The table reports the [updated replay](certificate_221448502_buffered/replay.txt). Both archives remain available.

For 0.221448504 and 0.221448508 we continued the joint optimization of the column coefficients and the sender profile. We retained the same three-use seed. The two checks use a common wave and profile, with separate exponents and harmonic lifts. The table shows the larger verified margin at 0.221448504. At 0.221448508 the [replay](certificate_221448508/replay.txt) covered 5,902,350 contour intervals including shared endpoints. The calculations use the same underlying interval library.

The [earlier replay at 0.221448504](certificate_221448504/replay.txt) used a different input profile and gave a margin of about $2.57045\times10^{-9}$. The table reports the [updated replay](certificate_221448504_buffered/replay.txt). Both archives remain available.

We varied the width and spacing of the localized changes to the sender profile and optimized them jointly with the column coefficients. We kept the three-use seed fixed. The checks at 0.221448507 and 0.2214485107 use the same wave and profile, with separate exponents and harmonic lifts. Only the former clears the original extra margin. At 0.2214485107 the [replay](certificate_2214485107/replay.txt) covered 5,903,086 contour intervals including shared endpoints. The calculations use the same underlying interval library.

We resumed from the 0.2214485107 profile and column coefficients. We fitted both together using localized odd perturbations and Fourier modes, then rounded each candidate before screening. We kept the three-use seed fixed. The checks at 0.2214485079 and 0.2214485117 use the same wave and profile, with separate exponents and harmonic lifts. Only the former clears the original extra margin. At 0.2214485117 the [replay](certificate_2214485117/replay.txt) covered 5,903,425 contour intervals including shared endpoints. The calculations use the same underlying interval library.

We started from the 0.2214485117 coefficients. We optimized the profile and wave together using localized odd functions and Fourier modes, varying the scale of the perturbations and the smoothing in the search. We kept the three-use seed fixed. The checks at 0.2214485085 and 0.2214485123 use the same wave and profile, with separate exponents and harmonic lifts. Only the former clears the original extra margin. At 0.2214485123 the [replay](certificate_2214485123/replay.txt) covered 5,903,624 contour intervals including shared endpoints. The calculations use the same underlying interval library.

We continued the search that gave 0.2214485123 for one more round of joint changes to the profile and the column coefficients. We rounded the coefficients before screening. We kept the three-use seed fixed. The checks at 0.2214485086 and 0.2214485125 use the same wave and profile, with separate exponents and harmonic lifts. Only the former clears the original extra margin. At 0.2214485125 the [replay](certificate_2214485125/replay.txt) covered 5,903,636 contour intervals including shared endpoints. The calculations use the same underlying interval library.

Starting at the previous highest input we varied the profile and the column coefficients together. Each step re-evaluated the active contour constraint. The three-use seed stays fixed. The tests at 0.2214485128 and 0.2214485090 use different rounded inputs from successive steps and separate harmonic lifts. Only the latter clears the original extra margin. At 0.2214485128 the [replay](certificate_2214485128/replay.txt) covered 5,903,759 contour intervals including shared endpoints. The calculations use the same underlying interval library.

We kept the three-use seed fixed and varied the profile and column coefficients together, starting from our previous highest input. We re-evaluated the active contour constraint at every step. The first step supplied the rounded input for 0.2214485092, which clears the original extra margin. The fourth supplied the input for 0.2214485136. We computed a separate harmonic lift for each input. At 0.2214485136 the [replay](certificate_2214485136/replay.txt) covered 5,904,030 contour intervals including shared endpoints. The calculations use the same underlying interval library.

We kept the three-use seed fixed and varied the profile and column coefficients together, starting from our previous highest input. We re-evaluated the active contour constraint at every step. One branch at its first step supplied the rounded input for 0.2214485099, which clears the original extra margin. The fourth step of a separate branch supplied the input for 0.2214485142. We computed a separate harmonic lift for each input. At 0.2214485142 the [replay](certificate_2214485142/replay.txt) covered 5,904,085 contour intervals including shared endpoints. The calculations use the same underlying interval library.

We kept the three-use seed fixed and varied the profile and column coefficients together, starting from our previous highest input. We re-evaluated the active contour constraint at every step. The first step supplied the rounded input for 0.2214485104, which clears the original extra margin. A partial move on the fourth step of that branch supplied the input for 0.2214485146. We computed a separate harmonic lift for each input. At 0.2214485146 the [replay](certificate_2214485146/replay.txt) covered 5,904,308 contour intervals including shared endpoints. The calculations use the same underlying interval library.

We kept the three-use seed fixed and varied the profile and column coefficients together, starting from our previous highest input. We re-evaluated the active contour constraint at every step. A full step on the fourth iteration supplied the rounded input for 0.2214485116, which clears the original extra margin. The fifth iteration of that branch supplied the input for 0.2214485155. We computed a separate harmonic lift for each input. At 0.2214485155 the [replay](certificate_2214485155/replay.txt) covered 5,904,652 contour intervals including shared endpoints. The calculations use the same underlying interval library.

We reused the three-use seed, profile and column coefficients from the 0.2214485155 input and recalculated the exponent and harmonic lift for 0.2214485157. The strict margin still exceeds the required four times the common choice of epsilon. The original extra margin is verified separately at 0.2214485116. At 0.2214485157 the [replay](certificate_2214485157/replay.txt) covered 5,904,651 contour intervals including shared endpoints. The calculations use the same underlying interval library.

At 0.2214485159 we updated the profile and column coefficients using the same three-use seed. We recomputed the exponent and harmonic lift, then verified the point from the raw inputs. This point clears the strict margin for the stated epsilon. The larger optional margin remains verified at 0.2214485116. At 0.2214485159 the [replay](certificate_2214485159/replay.txt) covered 5,904,730 contour intervals including shared endpoints. The calculations use the same underlying interval library.

At 0.2214485160 we updated the profile and column coefficients using the same three-use seed. We recomputed the exponent and harmonic lift, then verified the point from the raw inputs. This point clears the strict margin for the stated epsilon. The larger optional margin remains verified at 0.2214485116. At 0.2214485160 the [replay](certificate_2214485160/replay.txt) covered 5,904,752 contour intervals including shared endpoints. The calculations use the same underlying interval library.

At 0.2214485161 we updated the profile and column coefficients using the same three-use seed. We recomputed the exponent and harmonic lift, then verified the point from the raw inputs. This point clears the strict margin for the stated epsilon. The larger optional margin remains verified at 0.2214485116. At 0.2214485161 the [replay](certificate_2214485161/replay.txt) covered 5,904,764 contour intervals including shared endpoints. The calculations use the same underlying interval library.

At 0.2214485163 we updated the profile and column coefficients using the same three-use seed. We recomputed the exponent and harmonic lift, then verified the point from the raw inputs. This point clears the strict margin for the stated epsilon. The larger optional margin remains verified at 0.2214485116. At 0.2214485163 the [replay](certificate_2214485163/replay.txt) covered 5,905,011 contour intervals including shared endpoints. The calculations use the same underlying interval library.

At 0.2214485166 we updated the profile and column coefficients using the same three-use seed. We recomputed the exponent and harmonic lift, then verified the point from the raw inputs. This point clears the strict margin for the stated epsilon. The larger optional margin remains verified at 0.2214485116. At 0.2214485166 the [replay](certificate_2214485166/replay.txt) covered 5,905,117 contour intervals including shared endpoints. The calculations use the same underlying interval library.

At 0.2214485183 we updated the profile and column coefficients using the same three-use seed. We recomputed the exponent and harmonic lift, then verified the point from the raw inputs. This point clears the strict margin for the stated epsilon. The larger optional margin remains verified at 0.2214485116. At 0.2214485183 the [replay](certificate_2214485183/replay.txt) covered 5,905,902 contour intervals including shared endpoints. The calculations use the same underlying interval library.

At 0.2214485197 we updated the profile and column coefficients using the same three-use seed. We recomputed the exponent and harmonic lift, then verified the point from the raw inputs. This point clears the strict margin for the stated epsilon. The larger optional margin remains verified at 0.2214485116. At 0.2214485197 the [replay](certificate_2214485197/replay.txt) covered 5,906,460 contour intervals including shared endpoints. The calculations use the same underlying interval library.

At 0.2214485202 we updated the profile and column coefficients using the same three-use seed. We recomputed the exponent and harmonic lift, then verified the point from the raw inputs. This point clears the strict margin for the stated epsilon. The larger optional margin remains verified at 0.2214485116. At 0.2214485202 the [replay](certificate_2214485202/replay.txt) covered 5,907,066 contour intervals including shared endpoints. The calculations use the same underlying interval library.

At 0.2214485210 we updated the profile and column coefficients using the same three-use seed. We recomputed the exponent and harmonic lift, then verified the point from the raw inputs. This point clears the strict margin for the stated epsilon. The larger optional margin remains verified at 0.2214485116. At 0.2214485210 the [replay](certificate_2214485210/replay.txt) covered 5,907,011 contour intervals including shared endpoints. The calculations use the same underlying interval library.

At 0.2214485219 we updated the profile and column coefficients using the same three-use seed. We recomputed the exponent and harmonic lift, then verified the point from the raw inputs. This point clears the strict margin for the stated epsilon. The larger optional margin remains verified at 0.2214485116. At 0.2214485219 the [replay](certificate_2214485219/replay.txt) covered 5,907,646 contour intervals including shared endpoints. The calculations use the same underlying interval library.

At 0.2214485180 the profile and column coefficients are the same as at 0.2214485219. We recomputed the exponent and harmonic lift at the lower noise and checked the larger margin using the full raw-input replay. At 0.2214485180 the [replay](certificate_2214485180/replay.txt) covered 5,907,646 contour intervals including shared endpoints. The calculations use the same underlying interval library.

At 0.2214485220 we updated the profile and column coefficients using the same three-use seed. We recomputed the exponent and harmonic lift, then verified the point from the raw inputs. This point clears the strict margin for the stated epsilon. The larger optional margin remains verified at 0.2214485180. At 0.2214485220 the [replay](certificate_2214485220/replay.txt) covered 5,907,339 contour intervals including shared endpoints. The calculations use the same underlying interval library.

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
| 0.221448498 | $4.5372230019739813063919709\times10^{-8}\ \pm 8.48\times10^{-34}$ |
| 0.221448500 | $4.3660858648640997489042476\times10^{-8}\ \pm 5.37\times10^{-34}$ |
| 0.221448502 | $4.2669795217762340664074308\times10^{-8}\ \pm 5.96\times10^{-34}$ |
| 0.221448503 | $1.310245889894026573608998\times10^{-9}\ \pm 5.58\times10^{-34}$ |
| 0.221448504 | $4.7218858548821027772797425\times10^{-8}\ \pm 8.81\times10^{-34}$ |
| 0.221448505 | $1.1637600337896977100899653\times10^{-8}\ \pm 7.60\times10^{-34}$ |
| 0.221448506 | $1.294630221904395971460060\times10^{-9}\ \pm 9.18\times10^{-34}$ |
| 0.221448507 | $4.0965731864617322517620157\times10^{-8}\ \pm 7.12\times10^{-34}$ |
| 0.2214485079 | $4.2005879019092930795739669\times10^{-8}\ \pm 7.34\times10^{-34}$ |
| 0.221448508 | $5.908640096588823985819355\times10^{-9}\ \pm 5.91\times10^{-34}$ |
| 0.2214485085 | $4.1306584917962978474764900\times10^{-8}\ \pm 6.92\times10^{-34}$ |
| 0.2214485086 | $4.1400064534468709576244367\times10^{-8}\ \pm 4.61\times10^{-34}$ |
| 0.2214485090 | $4.2088138374060101678788204\times10^{-8}\ \pm 9.03\times10^{-34}$ |
| 0.2214485092 | $4.2440735574206367406923733\times10^{-8}\ \pm 4.99\times10^{-34}$ |
| 0.2214485099 | $4.3906959942119542984398165\times10^{-8}\ \pm 8.34\times10^{-34}$ |
| 0.2214485104 | $4.4843996542285926037632722\times10^{-8}\ \pm 7.86\times10^{-34}$ |
| 0.2214485107 | $2.749201769119003489930517\times10^{-9}\ \pm 6.72\times10^{-34}$ |
| 0.2214485116 | $4.0987701590730337287375150\times10^{-8}\ \pm 6.93\times10^{-34}$ |
| 0.2214485117 | $2.780555413620297246502535\times10^{-9}\ \pm 6.61\times10^{-34}$ |
| 0.2214485123 | $2.051876480739627397844073\times10^{-9}\ \pm 7.24\times10^{-34}$ |
| 0.2214485125 | $1.091651671349226202104392\times10^{-9}\ \pm 6.12\times10^{-34}$ |
| 0.2214485128 | $1.965790568669049893387501\times10^{-9}\ \pm 5.60\times10^{-34}$ |
| 0.2214485136 | $2.184462154740639060061298\times10^{-9}\ \pm 4.08\times10^{-34}$ |
| 0.2214485142 | $1.809209536466164533171436\times10^{-9}\ \pm 4.83\times10^{-34}$ |
| 0.2214485146 | $3.001847706157910111080161\times10^{-9}\ \pm 4.87\times10^{-34}$ |
| 0.2214485155 | $2.456256059867968071467263\times10^{-9}\ \pm 9.08\times10^{-34}$ |
| 0.2214485157 | $4.25401999669947597047354\times10^{-10}\ \pm 8.01\times10^{-34}$ |
| 0.2214485159 | $7.72904906365067554291666\times10^{-10}\ \pm 4.15\times10^{-34}$ |
| 0.2214485160 | $6.08187689060239943217503\times10^{-10}\ \pm 6.53\times10^{-34}$ |
| 0.2214485161 | $5.59748501486132168271657\times10^{-10}\ \pm 5.36\times10^{-34}$ |
| 0.2214485163 | $1.124272334969398540526213\times10^{-9}\ \pm 8.87\times10^{-34}$ |
| 0.2214485166 | $1.442302308600597308728464\times10^{-9}\ \pm 4.30\times10^{-34}$ |
| 0.2214485180 | $4.0856042760128960911276411\times10^{-8}\ \pm 8.63\times10^{-34}$ |
| 0.2214485183 | $1.681627494622814268143574\times10^{-9}\ \pm 8.32\times10^{-34}$ |
| 0.2214485197 | $2.081537791186404453842199\times10^{-9}\ \pm 6.84\times10^{-34}$ |
| 0.2214485202 | $1.553420186878205702190876\times10^{-9}\ \pm 8.10\times10^{-34}$ |
| 0.2214485210 | $1.551849013751264101859586\times10^{-9}\ \pm 6.61\times10^{-34}$ |
| 0.2214485219 | $1.314613472367738269373149\times10^{-9}\ \pm 7.59\times10^{-34}$ |
| 0.2214485220 | $9.17245812731862334544105\times10^{-10}\ \pm 4.30\times10^{-34}$ |

The [earlier run at 0.221448500](certificate_2214485/replay.txt) used a different wave and gave a margin of about $1.16344\times10^{-8}$. The table above uses the [new run](certificate_221448500/replay.txt). Both archives remain available.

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

At $q=0.2214485220$, the upper endpoint for $S(q)$ is $0.00888414732082368518753938190122381$. The chosen exponent is $0.00888414732083$. Rounding both to the same short decimal before comparison would lose the sign.

## 3. Conditional inference

Under the zero-capacity hypothesis, the [binary](https://github.com/frostlinex/depolarizing-capacity-threshold/blob/1f215b5a357d19c1b82c0fe4049b79fc51e15db3/proof/01_binary.md), [marking](https://github.com/frostlinex/depolarizing-capacity-threshold/blob/1f215b5a357d19c1b82c0fe4049b79fc51e15db3/proof/02_marks.md) and frequency arguments would force a power inequality on every finite tensor power $F$ of the physical channel,

$$
|\langle v|F^*(X)|u\rangle|^2
\leq \langle u|F^*(X^\dagger X)|u\rangle^{1-s}
\langle u|F^*(XX^\dagger)|u\rangle^s.
$$

Here $u,v$ are unit vectors and $X$ denotes an arbitrary output operator. The strict angle inequality is the input to the cancellation, [Gaussian angle](https://github.com/frostlinex/depolarizing-capacity-threshold/blob/1f215b5a357d19c1b82c0fe4049b79fc51e15db3/proof/09_angles.md) and [ordered-moment transfer](https://github.com/frostlinex/depolarizing-capacity-threshold/blob/1f215b5a357d19c1b82c0fe4049b79fc51e15db3/proof/08_transfer.md) arguments that would give a finite-block violation at the same $s$. Their conjunction yields the conditional positive-capacity claim.

The most useful independent checks would examine the frequency argument, the applicability of the [analytic column estimates](https://github.com/frostlinex/depolarizing-capacity-threshold/blob/1f215b5a357d19c1b82c0fe4049b79fc51e15db3/proof/05_column.md) to the changed inputs and grid, and the limit back to a finite physical block. The code establishes the numerical signs. It cannot settle those analytic questions on its own.
