# Direct checks for 90 and 92 physical qubits

For **92 qubits at total nonidentity Pauli error probability 0.19809808**, the coherent information lies in $[6859,16374]\times 10^{-15}$ bits per block. This gives a positive rate exceeding $7.0\times10^{-14}$ qubits per use by dividing the lower endpoint by 92. The argument uses a finite input and is independent of the analytic transfer in the threshold study.

The encoder duplicates each logical bit. The two reference components at logical weight $k$ are the signed real amplitudes $u_k$ and $u_{m-k}$ for $m$ pairs. The [input file](extension.json) stores one integer vector per block length. Normalize the state by dividing by $\sqrt{2\sum_k\binom mk u_k^2}$. At both lengths we padded the [88-qubit vector](CONTINUATION.md) in normalized Dicke coordinates and optimized real amplitudes independently. The optimization is unnecessary for verification.

| Qubits | Total error | Lower | Upper | Sectors |
|---:|---:|---:|---:|---:|
| 90 | 0.19809466 | 15458 | 24615 | 552 |
| 90 | 0.19809482 | −26773 | −17589 | 552 |
| 92 | 0.19809808 | 6859 | 16374 | 576 |
| 92 | 0.19809824 | −15987 | −6465 | 576 |

The two endpoints of each coherent information interval are in units of $10^{-15}$ bits **per block**. The two rows at each length use the same vector. A negative sign only applies to that vector. These results do not bound the capacity from above or establish optimality.

## Reproduction

Run with Python 3.12 at the repository root. Omit the qubit selection to replay all four signs.

~~~sh
python -m pip install numpy python-flint==0.9.0
python -B pairs/extension.py --qubits 92 --workers 2
python -B pairs/extension.py --workers 4
~~~

The [driver](extension.py) reconstructs the matrices from integers using [refine.py](refine.py). It checks the sign without reading the [reference output](extension_intervals.json). The [polynomial derivation and error analysis](REFINED.md) carry over directly. The largest normalized block now has dimension 94, and $100\cdot 2^{66}<2^{73}$ still gives the stated $75L$ entropy allowance. All flag and spin sectors are included. The matrices of both outputs were also compared locally to a separate implementation of the [singlet sum](README.md).

NumPy proposes spectra and bases. The acceptance tests use integer residuals and outward-rounded entropy bounds. Different eigensolvers may give slightly different enclosures. Independent mathematical review is welcome.
