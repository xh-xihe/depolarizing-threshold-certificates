# Direct checks for 106 and 108 physical qubits

For **106 qubits at total nonidentity Pauli error probability 0.19834974**, the coherent information lies in $[18062,29048]\times 10^{-15}$ bits per block. This gives a positive rate exceeding $10^{-13}$ qubits per use by dividing the lower endpoint by 106. The argument uses a finite input and is independent of the analytic transfer in the threshold study.

The encoder duplicates each logical bit. The two reference components at logical weight $k$ are the signed real amplitudes $u_k$ and $u_{m-k}$ for $m$ pairs. The [input file](longer.json) stores one integer vector per block length. Normalize the state by dividing by $\sqrt{2\sum_k\binom mk u_k^2}$. We extended the [98-qubit vector](SHIFTED.md) in normalized Dicke coordinates. We inserted one leading zero and padded the other end to the target length. We then optimized the real amplitudes separately at each length. The 106-qubit input gives a slightly higher verified noise point than the 108-qubit input. The optimization is unnecessary for verification.

| Qubits | Total error | Lower | Upper | Sectors |
|---:|---:|---:|---:|---:|
| 106 | 0.19834974 | 18062 | 29048 | 756 |
| 106 | 0.19834998 | −27341 | −16353 | 756 |
| 108 | 0.19834857 | 15280 | 26293 | 784 |
| 108 | 0.19834897 | −26463 | −15407 | 784 |

The two endpoints of each coherent information interval are in units of $10^{-15}$ bits **per block**. The two rows at each length use the same vector. A negative sign only applies to that vector. These results do not bound the capacity from above or establish optimality.

## Reproduction

Run with Python 3.12 at the repository root. Omit the qubit selection to replay all four signs.

~~~sh
python -m pip install numpy python-flint==0.9.0
python -B pairs/longer.py --qubits 106 --workers 2
python -B pairs/longer.py --workers 4
~~~

The [driver](longer.py) reconstructs the matrices from integers using [refine.py](refine.py). It checks the sign without reading the [reference output](longer_intervals.json). The [polynomial derivation and error analysis](REFINED.md) carry over directly. The largest normalized block now has dimension 110, and $120\cdot 2^{66}<2^{73}$ still gives the stated $75L$ entropy allowance. All flag and spin sectors are included. The matrices of both outputs were also compared locally to a separate implementation of the [singlet sum](README.md).

NumPy proposes spectra and bases. The acceptance tests use integer residuals and outward-rounded entropy bounds. Different eigensolvers may give slightly different enclosures. Independent mathematical review is welcome.
