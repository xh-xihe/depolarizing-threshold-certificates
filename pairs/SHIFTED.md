# Direct checks for 94, 96 and 98 physical qubits

For **98 qubits at total nonidentity Pauli error probability 0.19824525**, the coherent information lies in $[48686,58757]\times 10^{-15}$ bits per block. This gives a positive rate exceeding $4.8\times10^{-13}$ qubits per use by dividing the lower endpoint by 98. The argument uses a finite input and is independent of the analytic transfer in the threshold study.

The encoder duplicates each logical bit. The two reference components at logical weight $k$ are the signed real amplitudes $u_k$ and $u_{m-k}$ for $m$ pairs. The [input file](shifted.json) stores one integer vector per block length. Normalize the state by dividing by $\sqrt{2\sum_k\binom mk u_k^2}$. We extended the [92-qubit vector](EXTENSION.md) in normalized Dicke coordinates. We inserted one leading zero at 94 and 96 qubits and two at 98, padded the other end as needed, and optimized all real amplitudes at each length. The optimization is unnecessary for verification.

| Qubits | Total error | Lower | Upper | Sectors |
|---:|---:|---:|---:|---:|
| 94 | 0.19821461 | 34965 | 44725 | 600 |
| 94 | 0.19821485 | −47265 | −37523 | 600 |
| 96 | 0.19822931 | 17209 | 27065 | 625 |
| 96 | 0.19822955 | −28513 | −18691 | 625 |
| 98 | 0.19824525 | 48686 | 58757 | 650 |
| 98 | 0.19824549 | −63207 | −53147 | 650 |

The two endpoints of each coherent information interval are in units of $10^{-15}$ bits **per block**. The two rows at each length use the same vector. A negative sign only applies to that vector. These results do not bound the capacity from above or establish optimality.

## Reproduction

Run with Python 3.12 at the repository root. Omit the qubit selection to replay all six signs.

~~~sh
python -m pip install numpy python-flint==0.9.0
python -B pairs/shifted.py --qubits 98 --workers 2
python -B pairs/shifted.py --workers 4
~~~

The [driver](shifted.py) reconstructs the matrices from integers using [refine.py](refine.py). It checks the sign without reading the [reference output](shifted_intervals.json). The [polynomial derivation and error analysis](REFINED.md) carry over directly. The largest normalized block now has dimension 100, and $100\cdot 2^{66}<2^{73}$ still gives the stated $75L$ entropy allowance. All flag and spin sectors are included. The matrices of both outputs were also compared locally to a separate implementation of the [singlet sum](README.md).

NumPy proposes spectra and bases. The acceptance tests use integer residuals and outward-rounded entropy bounds. Different eigensolvers may give slightly different enclosures. Independent mathematical review is welcome.
