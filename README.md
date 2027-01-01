# The qubit depolarizing threshold and local stability of repetition codes

**Preliminary results. Independent mathematical review is pending.**

The largest total Pauli error for which we have verified both numerical conditions of [Luqman Osman's construction](https://github.com/frostlinex/depolarizing-capacity-threshold/tree/1f215b5a357d19c1b82c0fe4049b79fc51e15db3) is **0.2214485220**. The highest point that also clears the original program's extra margin $\Delta>4\times10^{-8}$ is **0.2214485180**. If the analytic implications apply at these parameters, the unassisted quantum capacity is positive at all the listed noise levels.

A [mod-three Dicke input](dicke/README.md) gives positive coherent information at **0.201735 with 240 physical qubits**. Other verified finite points include 0.200042 (124 qubits), 0.200385 (148 qubits), 0.20119 (180 qubits). These finite calculations use the family of [Henry](https://zenodo.org/records/24990550) and [Togawa-Sakico](https://github.com/Togawa-Sakico/depolarizing-threshold/tree/888ee2d434fce3c2a4c0e34b415e488ce409b799). They are independent of the analytic transfer and do not establish an unrestricted record.

An explicit [148-qubit input](pairs/TRANSFER148.md) gives **positive coherent information at 0.19988825** without the analytic transfer. The verified interval is $[36320,54027]\times 10^{-15}$ bits per block. This provides a separate, finite-block lower bound.

Separately, we give a [local stability argument for repetition codes](repetition/PROOF.md). This addresses why a search near a particular code can stall. It does not enter the positive-capacity argument.

## 1. Numerical certificates

Following [Open Quantum Problems C11](https://openquantumproblems.com/p/C11), $q$ denotes the total probability of a nonidentity Pauli error. Each of $X,Y,Z$ occurs with probability $q/3$. The verifiers call this total $p$.

Compared with [our previous revision](https://github.com/xh-xihe/depolarizing-threshold-certificates/tree/ec99cdf87d4d07a87d17ac957f0f1e6fa6018afc), the largest verified noise parameter increases by **0.0000000001**. The difference from [Osman's announced point](https://github.com/jpbruneton/open_quantum_problems/issues/231) is **0.000000389773037957**. These differences measure noise tolerance. They give no communication rate.

| Total error $q$ and replay log | Exponent $s$ | Height cells | Lower bound on $s-S(q)$ | Harmonic margin $\Delta$, rounded |
|---|---:|---:|---:|---:|
| [0.2214485220](certificate_2214485220/replay.txt) | 0.00888414732083 | 262,144 | $6.314\times10^{-15}$ | $9.17246\times10^{-10}$ |
| [0.2214485219](certificate_2214485219/replay.txt) | 0.00888413927896 | 262,144 | $9.768\times10^{-15}$ | $1.31461\times10^{-9}$ |
| [0.2214485210](certificate_2214485210/replay.txt) | 0.00888406690179 | 262,144 | $9.484\times10^{-15}$ | $1.55185\times10^{-9}$ |
| [0.2214485202](certificate_2214485202/replay.txt) | 0.00888400256606 | 262,144 | $7.849\times10^{-15}$ | $1.55342\times10^{-9}$ |
| [0.2214485197](certificate_2214485197/replay.txt) | 0.00888396235600 | 262,144 | $9.898\times10^{-16}$ | $2.08154\times10^{-9}$ |
| [0.2214485183](certificate_2214485183/replay.txt) | 0.00888384976694 | 262,144 | $2.034\times10^{-15}$ | $1.68163\times10^{-9}$ |
| [0.2214485180](certificate_2214485180/replay.txt) | 0.00888382564054 | 262,144 | $4.310\times10^{-15}$ | $4.08560\times10^{-8}$ |
| [0.2214485166](certificate_2214485166/replay.txt) | 0.00888371304985 | 262,144 | $7.858\times10^{-15}$ | $1.44230\times10^{-9}$ |
| [0.2214485163](certificate_2214485163/replay.txt) | 0.00888368892310 | 262,144 | $9.964\times10^{-15}$ | $1.12427\times10^{-9}$ |
| [0.2214485161](certificate_2214485161/replay.txt) | 0.00888367283856 | 262,144 | $5.665\times10^{-15}$ | $5.59749\times10^{-10}$ |
| [0.2214485160](certificate_2214485160/replay.txt) | 0.00888366479628 | 262,144 | $3.806\times10^{-15}$ | $6.08188\times10^{-10}$ |
| [0.2214485159](certificate_2214485159/replay.txt) | 0.00888365675400 | 262,144 | $8.805\times10^{-15}$ | $7.72905\times10^{-10}$ |
| [0.2214485157](certificate_2214485157/replay.txt) | 0.00888364066941 | 262,144 | $9.384\times10^{-15}$ | $4.25402\times10^{-10}$ |
| [0.2214485155](certificate_2214485155/replay.txt) | 0.00888362458479 | 262,144 | $7.402\times10^{-15}$ | $2.45626\times10^{-9}$ |
| [0.2214485146](certificate_2214485146/replay.txt) | 0.00888355220367 | 262,144 | $8.041\times10^{-15}$ | $3.00185\times10^{-9}$ |
| [0.2214485142](certificate_2214485142/replay.txt) | 0.00888352003410 | 262,144 | $3.348\times10^{-15}$ | $1.80921\times10^{-9}$ |
| [0.2214485136](certificate_2214485136/replay.txt) | 0.00888347177955 | 262,144 | $7.109\times10^{-15}$ | $2.18446\times10^{-9}$ |
| [0.2214485128](certificate_2214485128/replay.txt) | 0.00888340743976 | 262,144 | $6.289\times10^{-15}$ | $1.96579\times10^{-9}$ |
| [0.2214485125](certificate_2214485125/replay.txt) | 0.00888338331222 | 262,144 | $4.253\times10^{-16}$ | $1.09165\times10^{-9}$ |
| [0.2214485123](certificate_2214485123/replay.txt) | 0.00888336722717 | 262,144 | $7.484\times10^{-15}$ | $2.05188\times10^{-9}$ |
| [0.2214485117](certificate_2214485117/replay.txt) | 0.00888331897183 | 262,144 | $3.308\times10^{-15}$ | $2.78056\times10^{-9}$ |
| [0.2214485116](certificate_2214485116/replay.txt) | 0.00888331092925 | 262,144 | $3.290\times10^{-15}$ | $4.09877\times10^{-8}$ |
| [0.2214485107](certificate_2214485107/replay.txt) | 0.00888323854572 | 262,144 | $1.853\times10^{-15}$ | $2.74920\times10^{-9}$ |
| [0.2214485104](certificate_2214485104/replay.txt) | 0.00888321441776 | 262,144 | $8.197\times10^{-15}$ | $4.48440\times10^{-8}$ |
| [0.2214485099](certificate_2214485099/replay.txt) | 0.00888317420434 | 262,144 | $2.652\times10^{-15}$ | $4.39070\times10^{-8}$ |
| [0.2214485092](certificate_2214485092/replay.txt) | 0.00888311790527 | 262,144 | $1.041\times10^{-15}$ | $4.24407\times10^{-8}$ |
| [0.2214485090](certificate_2214485090/replay.txt) | 0.00888310181976 | 262,144 | $9.005\times10^{-16}$ | $4.20881\times10^{-8}$ |
| [0.2214485086](certificate_2214485086/replay.txt) | 0.00888306964866 | 262,144 | $2.949\times10^{-15}$ | $4.14001\times10^{-8}$ |
| [0.2214485085](certificate_2214485085/replay.txt) | 0.00888306160587 | 262,144 | $5.614\times10^{-15}$ | $4.13066\times10^{-8}$ |
| [0.221448508](certificate_221448508/replay.txt) | 0.00888302139180 | 262,144 | $1.854\times10^{-15}$ | $5.90864\times10^{-9}$ |
| [0.2214485079](certificate_2214485079/replay.txt) | 0.00888301334897 | 262,144 | $5.685\times10^{-15}$ | $4.20059\times10^{-8}$ |
| [0.221448507](certificate_221448507/replay.txt) | 0.00888294096316 | 262,144 | $8.919\times10^{-15}$ | $4.09657\times10^{-8}$ |
| [0.221448506](certificate_221448506/replay.txt) | 0.00888286053382 | 262,144 | $2.113\times10^{-15}$ | $1.29463\times10^{-9}$ |
| [0.221448505](certificate_221448505/replay.txt) | 0.00888278010380 | 262,144 | $1.456\times10^{-15}$ | $1.16376\times10^{-8}$ |
| [0.221448504](certificate_221448504_buffered/replay.txt) | 0.00888269967310 | 262,144 | $6.964\times10^{-15}$ | $4.72189\times10^{-8}$ |
| [0.221448503](certificate_221448503/replay.txt) | 0.00888261924171 | 262,144 | $8.657\times10^{-15}$ | $1.31025\times10^{-9}$ |
| [0.221448502](certificate_221448502_buffered/replay.txt) | 0.00888253880963 | 262,144 | $6.553\times10^{-15}$ | $4.26698\times10^{-8}$ |
| [0.221448500](certificate_221448500/replay.txt) | 0.00888237794341 | 262,144 | $1.026\times10^{-15}$ | $4.36609\times10^{-8}$ |
| [0.221448498](certificate_221448498/replay.txt) | 0.00888221707445 | 262,144 | $5.296\times10^{-16}$ | $4.53722\times10^{-8}$ |
| [0.221448497](certificate_221448497/replay.txt) | 0.00888213663895 | 262,144 | $9.713\times10^{-15}$ | $3.97242\times10^{-9}$ |
| [0.221448494](certificate_221448494/replay.txt) | 0.00888189532830 | 262,144 | $5.212\times10^{-15}$ | $1.09014\times10^{-8}$ |
| [0.221448489](certificate_221448489/replay.txt) | 0.00888149313016 | 262,144 | $1.968\times10^{-15}$ | $6.13962\times10^{-8}$ |
| [0.221448488](certificate_221448488/replay.txt) | 0.00888141268848 | 262,144 | $8.623\times10^{-15}$ | $9.42510\times10^{-9}$ |
| [0.221448487](certificate_221448487/replay.txt) | 0.00888133224610 | 262,144 | $1.755\times10^{-15}$ | $5.23415\times10^{-10}$ |
| [0.221448481](certificate_221448481/replay.txt) | 0.00888084957745 | 262,144 | $7.589\times10^{-15}$ | $4.18092\times10^{-9}$ |
| [0.221448480](certificate_22144848/replay.txt) | 0.00888076913027 | 262,144 | $6.573\times10^{-15}$ | $4.02328\times10^{-8}$ |
| [0.221448479](certificate_221448479/replay.txt) | 0.00888068868240 | 262,144 | $2.181\times10^{-15}$ | $4.45196\times10^{-9}$ |
| [0.221448477](certificate_221448477/replay.txt) | 0.00888052778461 | 262,144 | $3.340\times10^{-15}$ | $1.09822\times10^{-8}$ |
| [0.221448476](certificate_221448476/replay.txt) | 0.00888044733469 | 262,144 | $8.927\times10^{-15}$ | $2.13398\times10^{-8}$ |
| [0.221448470](certificate_22144847/replay.txt) | 0.00887996462071 | 262,144 | $3.728\times10^{-15}$ | $7.33207\times10^{-8}$ |
| [0.221448465](certificate_221448465/replay.txt) | 0.00887956234018 | 262,144 | $6.41\times10^{-15}$ | $5.53581\times10^{-8}$ |
| [0.221448450](certificate_22144845/replay.txt) | 0.00887835539554 | 262,144 | $8.35\times10^{-15}$ | $4.25824\times10^{-8}$ |
| [0.221448405](certificate_221448405/replay.txt) | 0.00887473363368 | 262,144 | $5.41\times10^{-15}$ | $7.89968\times10^{-9}$ |
| [0.221448400](certificate_2214484/replay.txt) | 0.00887433112973 | 262,144 | $8.78\times10^{-15}$ | $6.09774\times10^{-8}$ |
| [0.2214483881](certificate_2214483881/replay.txt) | 0.00887337310112 | 262,144 | $2.99\times10^{-15}$ | $1.30519\times10^{-8}$ |
| [0.221448372051](certificate_221448372051/replay.txt) | 0.0088720808963 | 131,072 | $7.04\times10^{-14}$ | $4.14293\times10^{-8}$ |

[Equation (5)](https://github.com/frostlinex/depolarizing-capacity-threshold/blob/1f215b5a357d19c1b82c0fe4049b79fc51e15db3/proof/03_frequency.md) uses a strictly positive $\Delta$ followed by $0<4\epsilon<\Delta$. A common choice for the listed points is $\epsilon=10^{-10}$. At 0.2214485180 one may take $\epsilon=10^{-8}$. The margin at 0.2214485220 is specific to the selected inputs.

**What changed.** At 0.2214485220 we updated the profile and column coefficients using the same three-use seed. We recomputed the exponent and harmonic lift, then verified the point from the raw inputs. This point clears the strict margin for the stated epsilon. The larger optional margin remains verified at 0.2214485180. The [full replay](certificate_2214485220/verify_release.py) starts from the saved integer inputs. See [parameters and assumptions](PARAMETERS.md).

**What needs review.** The listed noise levels lie outside the narrow interval in the original argument. The frequency argument, analytic column estimates and transfer to finite blocks require review under the substitutions. The replay reuses the upstream interval library. No practical block length, global optimum or priority claim follows.

## 2. Repetition codes and finite-block searches

The [pair-code study](pairs/README.md) starts at 66 physical uses. A [refined calculation](pairs/REFINED.md) includes a phase-only control at 78 qubits. The [latest verification](pairs/TRANSFER148.md) checks the 148-qubit vector. For this result, use Python 3.12 with NumPy and python-flint.

~~~sh
python -m pip install numpy python-flint==0.9.0
python -B pairs/transfer148.py --qubits 148 --workers 2
~~~

The earlier 84-qubit result at 0.19786459 can still be checked using only the standard library.

~~~sh
python -I -S -B pairs/verify.py
~~~

For each integer $2\le n\le64$, consider the equal mixture of the two constant bit strings. At its **own** coherent-information zero we obtain a strict local maximum up to independent physical qubit rotations. We give a symmetry reduction, a separate argument allowing rank increases, and interval checks for the resulting formulas. No neighborhood radius is claimed. At $q=0.221449$ the same input is a saddle if its logical state is allowed to vary. These are local statements about the specified input.

- [Derivation and scope](repetition/PROOF.md) and [interval results for the 63 lengths](repetition/replay.txt).
- [Numerical checks and a finite-difference discrepancy](repetition/README.md). The GPU full-spectrum difference test failed its tolerance. An independent derivative calculation agrees with the analytical branches.
- [516 finite-code snapshots and CPU replay](finite_codes/README.md). All stored states at $q=0.221449$ had negative coherent information. This finite search gives no global upper bound.

## Reproduction

Use Python 3.12 from the repository root. The first command uses only the standard library. It verifies pinned inputs and recomputes all angle inequalities. The remaining commands evaluate the latest harmonic comparison from raw inputs and run the independent repetition-code study.

~~~sh
python -B check_inputs.py
python -m pip install -r requirements.txt
python -B -u certificate_2214485220/verify_release.py 5
python -B -u repetition/verify_local.py
python -B dicke/verify.py
~~~

For each older point, run verify_release.py in its certificate directory. Use four workers for the 262,144-cell grids or two for the 131,072-cell grid. The finite sample replay has separate [NumPy and SciPy instructions](finite_codes/README.md).

The upstream code retains its MIT notices. See [Osman's archived version](https://doi.org/10.5281/zenodo.25725724). The release includes verification data and scripts. The parameter optimizer and internal research environment are outside its scope. AI assistance was used for derivations, search, implementation, numerical checks and drafting. Corrections and independent replications are welcome.
