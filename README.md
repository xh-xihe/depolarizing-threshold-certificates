# Two numerical tests for the qubit depolarizing threshold

**Preliminary numerical results · Independent review pending**

Two new parameter sets for [Luqman Osman's construction](https://github.com/frostlinex/depolarizing-capacity-threshold/tree/1f215b5a357d19c1b82c0fe4049b79fc51e15db3) pass both numerical inequalities. The larger total Pauli error is **0.2214483881**. If the analytic argument extends to these parameters, the unassisted quantum capacity is positive at this noise level.

The question is how much noise a qubit can tolerate while still allowing reliable quantum communication at a positive rate. In the notation of [Open Quantum Problems C11](https://openquantumproblems.com/p/C11), $q$ is the total probability of a nonidentity Pauli error. Each of $X,Y,Z$ occurs with probability $q/3$. The code calls this total $p$. The larger point exceeds [Osman's announced value](https://github.com/jpbruneton/open_quantum_problems/issues/231) of $0.221448132226962043$ by **0.000000255873037957**. This difference measures noise tolerance. It gives no communication rate.

## What the checks establish

Both runs start from integer inputs. The angle check sums 64 Pauli terms exactly and bounds the inverse trigonometric functions with rational arithmetic. The harmonic check uses interval arithmetic across the full height grid, including interpolation and tail bounds. The links in the first column open the recorded runs.

| Total error $q$ | Exponent $s$ | Height cells | Lower bound on $s-S(q)$ | Harmonic margin, rounded |
|---|---|---:|---:|---:|
| [0.2214483881](certificate_2214483881/replay.txt) | 0.00887337310112 | 262,144 | $2.99\times10^{-15}$ | $1.30519\times10^{-8}$ |
| [0.221448372051](certificate_221448372051/replay.txt) | 0.0088720808963 | 131,072 | $7.04\times10^{-14}$ | $4.14293\times10^{-8}$ |

**The larger point passes the strict positivity test but falls below the original program's extra margin of $4\times10^{-8}$.** The smaller point clears both thresholds. [Equation (5)](https://github.com/frostlinex/depolarizing-capacity-threshold/blob/1f215b5a357d19c1b82c0fe4049b79fc51e15db3/proof/03_frequency.md) requires a positive harmonic margin $\Delta$ and then a choice $0<4\epsilon<\Delta$. Both runs allow $\epsilon=10^{-9}$.

## What remains open

Both points lie outside the small interval treated in the original proof. The three-use seed and the interval routines in `booster.py` are unchanged. The sender profile, analytic column coefficients, exponent, auxiliary noise and integer lift changed. The larger point also doubles the height resolution. Each run sets the auxiliary noise equal to the physical noise.

- **Analytic review.** The [parameter note](PARAMETERS.md) identifies where the frequency argument, column estimates and transfer to a finite block still need checking for these substitutions.
- **Independent replication.** Both checks use the same upstream interval library. The logs document local replays. An independent implementation of the full calculation and a formal proof remain outstanding.
- **Scope.** The exact threshold, a practical block length and an achievable rate are unknown here. No claim of global optimality or priority is made.

## Reproduce

Use Python 3.12 from the repository root. The first command checks the pinned files and recomputes the angle inequalities with the standard library. It does not recompute the contours. The last two commands re-evaluate each certificate from its integer inputs.

~~~sh
python -B check_inputs.py
python -m pip install -r requirements.txt
python -B -u certificate_221448372051/verify_release.py 2
python -B -u certificate_2214483881/verify_release.py 4
~~~

The final argument sets the number of workers. The reference runs used two and four workers, respectively. Each full check should end with a PASS line for its own noise parameter. The supplied logs are for comparison. The verifier reads no saved contour tables. Use verify_release.py for these parameters. Running the unmodified upstream booster.py directly invokes its original experiment.

## Scope and attribution

This preliminary note builds on [Osman's versioned work](https://doi.org/10.5281/zenodo.25725724). Both copies of the upstream code retain the original MIT notice. The files reproduce the two selected certificates. The full search is outside the scope of this release.

AI assistance was used in the parameter search, implementation, numerical checks and drafting. Independent checks and corrections are welcome.
