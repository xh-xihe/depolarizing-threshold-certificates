# Direct checks for 118 physical qubits

For **118 qubits at total nonidentity Pauli error probability 0.19924867**, the coherent information lies in $[25215,38449]\times 10^{-15}$ bits per block. This gives a positive rate exceeding $10^{-13}$ qubits per use by dividing the lower endpoint by 118. The argument uses a finite input and is independent of the analytic transfer in the threshold study.

The encoder duplicates each logical bit. The two reference components at logical weight $k$ are the signed real amplitudes $u_k$ and $u_{m-k}$ for $m$ pairs. The [input file](transfer118.json) stores the integer vector. Normalize the state by dividing by $\sqrt{2\sum_k\binom mk u_k^2}$. We extended the earlier 57-pair vector to 59 pairs. In normalized Dicke coordinates we estimated curvature using forward gradient differences on the tangent space of the unit sphere. We then rescaled these directions and refined the amplitudes with L-BFGS at several noise levels. We rounded the final amplitudes to integers. Only the final integers are needed for verification.

| Qubits | Total error | Lower | Upper | Sectors |
|---:|---:|---:|---:|---:|
| 118 | 0.19924867 | 25215 | 38449 | 930 |
| 118 | 0.19925259 | −38839 | −25669 | 930 |

The two endpoints of each coherent information interval are in units of $10^{-15}$ bits **per block**. The two rows use the same vector. A negative sign only applies to that vector. These results do not bound the capacity from above or establish optimality.

## Reproduction

Run with Python 3.12 at the repository root. Either command checks both signs.

~~~sh
python -m pip install numpy python-flint==0.9.0
python -B pairs/transfer118.py --qubits 118 --workers 2
python -B pairs/transfer118.py --workers 4
~~~

The [driver](transfer118.py) reconstructs the matrices from integers using [refine.py](refine.py). It checks the sign without reading the [reference output](transfer118_intervals.json). The [polynomial derivation and error analysis](REFINED.md) carry over directly. The largest normalized block now has dimension 120, and $120\cdot 2^{66}<2^{73}$ still gives the stated $75L$ entropy allowance. All flag and spin sectors are included. The matrices of both outputs were also compared locally to a separate implementation of the [singlet sum](README.md).

NumPy proposes spectra and bases. The acceptance tests use integer residuals and outward-rounded entropy bounds. Different eigensolvers may give slightly different enclosures. Independent mathematical review is welcome.
