# Direct checks for 84, 86 and 88 physical qubits

For **88 qubits at total nonidentity Pauli error probability 0.19805715**, the coherent information lies in $[9144,18324]\times 10^{-15}$ bits per block. This gives a positive rate exceeding $9.9\times10^{-14}$ qubits per use by dividing the lower endpoint by 88. The argument uses a finite input and is independent of the analytic transfer in the threshold study.

The encoder duplicates each logical bit. The two reference components at logical weight $k$ are the signed real amplitudes $u_k$ and $u_{m-k}$ for $m$ pairs. The [input file](continuation.json) stores one integer vector per block length. Normalize the state by dividing by $\sqrt{2\sum_k\binom mk u_k^2}$. The new 84-qubit vector was obtained by further optimizing real amplitudes. At 86 and 88 qubits we padded the shorter vector in normalized Dicke coordinates and optimized again. The optimization is unnecessary for verification.

| Qubits | Total error | Lower | Upper | Sectors |
|---:|---:|---:|---:|---:|
| 84 | 0.19790737 | 44283 | 52907 | 484 |
| 84 | 0.19790743 | −49841 | −41231 | 484 |
| 86 | 0.19800009 | 19559 | 28395 | 506 |
| 86 | 0.19800015 | −35170 | −26295 | 506 |
| 88 | 0.19805715 | 9144 | 18324 | 529 |
| 88 | 0.19805721 | −20439 | −11326 | 529 |

The two endpoints of each coherent information interval are in units of $10^{-15}$ bits **per block**. The two rows at each length use the same vector. A negative sign only applies to that vector. These results do not bound the capacity from above or establish optimality.

## Reproduction

Run with Python 3.12 at the repository root. Omit the qubit selection to replay all six signs.

~~~sh
python -m pip install numpy python-flint==0.9.0
python -B pairs/continuation.py --qubits 88 --workers 2
python -B pairs/continuation.py --workers 4
~~~

The [driver](continuation.py) reconstructs the matrices from integers using [refine.py](refine.py). It checks the sign without reading the [reference output](continuation_intervals.json). The [polynomial derivation and error analysis](REFINED.md) carry over directly. The largest normalized block now has dimension 90, and $90\cdot 2^{66}<2^{73}$ still gives the stated $75L$ entropy allowance. All flag and spin sectors are included. The matrices of both outputs were also compared locally to a separate implementation of the [singlet sum](README.md).

NumPy proposes spectra and bases. The acceptance tests use integer residuals and outward-rounded entropy bounds. Different eigensolvers may give slightly different enclosures. Independent mathematical review is welcome.
