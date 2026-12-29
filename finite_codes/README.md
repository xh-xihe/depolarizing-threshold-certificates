# Direct finite-code comparisons

At total error $q=0.221449$ we found no positive coherent information among 516 saved states. These are numerical experiments on specific inputs. They do not exclude other states. Multiple snapshots can come from the same optimization trajectory.

## Data and reproduction

The [array file](states.npz) contains only numeric arrays. The [index](scores.json) records its digest, labels, block lengths, initial recorded scores for verification, and nine zero-crossing comparisons. An array named by a record contains the two orthonormal columns for each state. The companion array with suffix _spectrum gives their two probabilities. Use the two columns multiplied by the square roots of their probabilities as the amplitudes of a purification.

From the repository root, with Python 3.12, run

~~~sh
python -m pip install numpy scipy
python -B finite_codes/verify_samples.py
~~~

The CPU program retains all outputs and evaluates $S(B)-S(RB)$ in bits per block. It checks the payload digest, column normalization, saved scores, comparison counts and opposite signs around each recorded zero. The reference run used NumPy 2.5.5 and SciPy 1.18.1. The maximum difference from the 516 stored scores was below $2\times10^{-14}$. Those finite-precision differences are reproducibility checks. They are not interval bounds. The archive supplies the selected inputs rather than the optimizer.

## Search groups

The input spectra were $(0.5,0.5)$, $(0.95,0.05)$ and $(0.999,0.001)$. All pairwise scores below use a tie tolerance of $10^{-7}$ bits.

- **336 graph and amplitude trials** on 6, 7 and 8 qubits. With matched starting states, adding three-body features to two-body features gave 17 wins, 59 losses and 8 ties. Two additional arms used a controlled-controlled-Z restart or unrestricted amplitude features.
- **108 intermediate and final snapshots** from 27 matched starts. One arm penalized access to the logical qubit at any single site before releasing the penalty. Continued free optimization was the control. After release there were 0 wins, 18 losses and 9 ties.
- **72 states on 12, 17 and 22 sites.** We started in the fully symmetric subspace and compared continued symmetric optimization with releasing the last two sites. A third arm started directly in the larger space. There were 12 wins and 12 losses for the paired release. The three arms each used 120 updates.

For the small blocks the CPU replay applies the channel by replacing each site with the maximally mixed state times its partial trace in the appropriate noise proportion. For the large blocks the first $m=n-2$ sites use the normalized Dicke basis in increasing excitation number, followed by the computational basis on the remaining pair. [sectors.py](sectors.py) couples one spin at a time and sums all spin sectors with multiplicities. The last two sites use the 16 Pauli terms. This differs from the original optimization, which extracted coefficients of the symmetric-power channel with determinant factors. For related work on symmetric codes see [Agarwal et al.](https://arxiv.org/abs/2605.09138).

## Fixed-code crossings

At each length and spectrum we selected the best of the three large-block arms by its score at 0.221449. We froze the state before changing the noise. The control uses the two complementary superpositions of the constant words with the same spectrum. The replay checks signs at offsets of $2\times10^{-7}$ from the recorded roots. All nine crossing brackets are below the corresponding control brackets.

| Length | First weight | Selected crossing | Repetition control |
|---:|---:|---:|---:|
| 12 | 0.500 | 0.189345100 | 0.189437775 |
| 12 | 0.950 | 0.184113797 | 0.184154961 |
| 12 | 0.999 | 0.175498348 | 0.175619571 |
| 17 | 0.500 | 0.187729152 | 0.188797990 |
| 17 | 0.950 | 0.183827065 | 0.185128417 |
| 17 | 0.999 | 0.177143299 | 0.179261600 |
| 22 | 0.500 | 0.185213542 | 0.188119527 |
| 22 | 0.950 | 0.182690864 | 0.185213884 |
| 22 | 0.999 | 0.174788296 | 0.180502744 |

The score closest to zero at the target noise was about $-1.8474\times10^{-5}$ for a 17-site input with weights 0.999 and 0.001. The crossing for that state was lower than for the balanced one. A pure input has zero coherent information at any noise. This is why we report the spectrum and crossing together.
