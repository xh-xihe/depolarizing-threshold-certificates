# The qubit depolarizing threshold and local stability of repetition codes

**Preliminary results. Independent mathematical review is pending.**

The largest total Pauli error for which we have verified both numerical conditions of [Luqman Osman's construction](https://github.com/frostlinex/depolarizing-capacity-threshold/tree/1f215b5a357d19c1b82c0fe4049b79fc51e15db3) is **0.221448465**. At this point the harmonic margin also exceeds the original program's extra threshold of $4\times10^{-8}$. If the analytic implications apply at these parameters, the unassisted quantum capacity is positive at this noise level.

Separately, we give a [local stability argument for repetition codes](repetition/PROOF.md). This addresses why a search near a particular code can stall. It does not enter the positive-capacity argument.

## 1. Numerical certificates

Following [Open Quantum Problems C11](https://openquantumproblems.com/p/C11), $q$ denotes the total probability of a nonidentity Pauli error. Each of $X,Y,Z$ occurs with probability $q/3$. The verifiers call this total $p$.

Compared with [our previous revision](https://github.com/xh-xihe/depolarizing-threshold-certificates/tree/9aafec6432e402f37eb264499560ec1d10b23557), the largest verified noise parameter increases by **0.000000015**. The difference from [Osman's announced point](https://github.com/jpbruneton/open_quantum_problems/issues/231) is **0.000000332773037957**. These differences measure noise tolerance. They give no communication rate.

| Total error $q$ and replay log | Exponent $s$ | Height cells | Lower bound on $s-S(q)$ | Harmonic margin $\Delta$, rounded |
|---|---:|---:|---:|---:|
| [0.221448465](certificate_221448465/replay.txt) | 0.00887956234018 | 262,144 | $6.41\times10^{-15}$ | $5.53581\times10^{-8}$ |
| [0.221448450](certificate_22144845/replay.txt) | 0.00887835539554 | 262,144 | $8.35\times10^{-15}$ | $4.25824\times10^{-8}$ |
| [0.221448405](certificate_221448405/replay.txt) | 0.00887473363368 | 262,144 | $5.41\times10^{-15}$ | $7.89968\times10^{-9}$ |
| [0.221448400](certificate_2214484/replay.txt) | 0.00887433112973 | 262,144 | $8.78\times10^{-15}$ | $6.09774\times10^{-8}$ |
| [0.2214483881](certificate_2214483881/replay.txt) | 0.00887337310112 | 262,144 | $2.99\times10^{-15}$ | $1.30519\times10^{-8}$ |
| [0.221448372051](certificate_221448372051/replay.txt) | 0.0088720808963 | 131,072 | $7.04\times10^{-14}$ | $4.14293\times10^{-8}$ |

[Equation (5)](https://github.com/frostlinex/depolarizing-capacity-threshold/blob/1f215b5a357d19c1b82c0fe4049b79fc51e15db3/proof/03_frequency.md) uses a strictly positive $\Delta$ followed by $0<4\epsilon<\Delta$. All six certificates allow $\epsilon=10^{-9}$. The points at 0.221448465, 0.221448450, 0.221448400 and 0.221448372051 also clear the original program's extra check $\Delta>4\times10^{-8}$. At 0.221448465 one may take $\epsilon=10^{-8}$.

**What changed.** We kept the three-use seed, sender profile and height grid of 0.221448450. We varied the exponent, wave coefficients and lift. In the wave search we varied the step size, frequency weights and the number of lift updates used to estimate the gradient. The [full replay](certificate_221448465/verify_release.py) starts from the saved integer inputs. See [parameters and assumptions](PARAMETERS.md).

**What needs review.** The new point lies outside the original narrow interval. The frequency argument, analytic column estimates and transfer to finite blocks require review under the substitutions. The replay reuses the upstream interval library. No practical block length, global optimum or priority claim follows.

## 2. Repetition codes and finite-block searches

For each integer $2\le n\le64$, consider the equal mixture of the two constant bit strings. At its **own** coherent-information zero we obtain a strict local maximum up to independent physical qubit rotations. We give a symmetry reduction, a separate argument allowing rank increases, and interval checks for the resulting formulas. No neighborhood radius is claimed. At $q=0.221449$ the same input is a saddle if its logical state is allowed to vary. These are local statements about the specified input.

- [Derivation and scope](repetition/PROOF.md) and [interval results for the 63 lengths](repetition/replay.txt).
- [Numerical checks and a finite-difference discrepancy](repetition/README.md). The GPU full-spectrum difference test failed its tolerance. An independent derivative calculation agrees with the analytical branches.
- [516 finite-code snapshots and CPU replay](finite_codes/README.md). All stored states at $q=0.221449$ had negative coherent information. This finite search gives no global upper bound.

## Reproduction

Use Python 3.12 from the repository root. The first command uses only the standard library. It verifies pinned inputs and recomputes all six angle inequalities. The remaining commands evaluate the latest harmonic comparison from raw inputs and run the independent repetition-code study.

~~~sh
python -B check_inputs.py
python -m pip install -r requirements.txt
python -B -u certificate_221448465/verify_release.py 4
python -B -u repetition/verify_local.py
~~~

For each older point, run verify_release.py in its certificate directory. Use four workers for the 262,144-cell grids or two for the 131,072-cell grid. The finite sample replay has separate [NumPy and SciPy instructions](finite_codes/README.md).

The upstream code retains its MIT notices. See [Osman's archived version](https://doi.org/10.5281/zenodo.25725724). The release includes verification data and scripts. The parameter optimizer and internal research environment are outside its scope. AI assistance was used for derivations, search, implementation, numerical checks and drafting. Corrections and independent replications are welcome.
