# Direct checks for 108 physical qubits

For **108 qubits at total nonidentity Pauli error probability 0.19839825**, the coherent information lies in $[14636,25757]\times 10^{-15}$ bits per block. This gives a positive rate exceeding $10^{-13}$ qubits per use by dividing the lower endpoint by 108. The argument uses a finite input and is independent of the analytic transfer in the threshold study.

The encoder duplicates each logical bit. The two reference components at logical weight $k$ are the signed real amplitudes $u_k$ and $u_{m-k}$ for $m$ pairs. The [input file](advanced.json) stores the integer vector. Normalize the state by dividing by $\sqrt{2\sum_k\binom mk u_k^2}$. Starting from the original 108-qubit vector, we refined its normalized Dicke coordinates. After two stages we also tested extrapolations along the previous step and relaxed the best proposals at two trial noise levels. We rounded the amplitudes after each stage. Only the final integers are needed for verification.

| Qubits | Total error | Lower | Upper | Sectors |
|---:|---:|---:|---:|---:|
| 108 | 0.19839825 | 14636 | 25757 | 784 |
| 108 | 0.19839867 | −26507 | −15418 | 784 |

The two endpoints of each coherent information interval are in units of $10^{-15}$ bits **per block**. The two rows use the same vector. A negative sign only applies to that vector. These results do not bound the capacity from above or establish optimality.

## Reproduction

Run with Python 3.12 at the repository root. Either command checks both signs.

~~~sh
python -m pip install numpy python-flint==0.9.0
python -B pairs/advanced.py --qubits 108 --workers 2
python -B pairs/advanced.py --workers 4
~~~

The [driver](advanced.py) reconstructs the matrices from integers using [refine.py](refine.py). It checks the sign without reading the [reference output](advanced_intervals.json). The [polynomial derivation and error analysis](REFINED.md) carry over directly. The largest normalized block now has dimension 110, and $120\cdot 2^{66}<2^{73}$ still gives the stated $75L$ entropy allowance. All flag and spin sectors are included. The matrices of both outputs were also compared locally to a separate implementation of the [singlet sum](README.md).

NumPy proposes spectra and bases. The acceptance tests use integer residuals and outward-rounded entropy bounds. Different eigensolvers may give slightly different enclosures. Independent mathematical review is welcome.
