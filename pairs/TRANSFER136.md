# Direct checks for 136 physical qubits

For **136 qubits at total nonidentity Pauli error probability 0.19965518**, the coherent information lies in $[34011,50247]\times 10^{-15}$ bits per block. Dividing the lower endpoint by 136 gives a positive rate of at least $(34011/136)\times10^{-15}$ qubits per use. The argument uses a finite input and is independent of the analytic transfer in the threshold study.

The encoder duplicates each logical bit. The two reference components at logical weight $k$ are the signed real amplitudes $u_k$ and $u_{m-k}$ for $m$ pairs. The [input file](transfer136.json) stores the integer vector. Normalize the state by dividing by $\sqrt{2\sum_k\binom mk u_k^2}$. We extended the earlier 64-pair vector by adding 2 zero coordinates on the left and 2 on the right to obtain 68 pairs. In normalized Dicke coordinates we estimated curvature using forward gradient differences on the tangent space of the unit sphere. We then rescaled these directions and refined the amplitudes with L-BFGS at several noise levels. We rounded the final amplitudes to integers. The floating-point search overestimated the crossing. We kept the same integer vector and used the first failed point as the negative control. Only the final integers are needed for verification.

| Qubits | Total error | Lower | Upper | Sectors |
|---:|---:|---:|---:|---:|
| 136 | 0.19965518 | 34011 | 50247 | 1225 |
| 136 | 0.19966056 | −323673 | −307464 | 1225 |

The two endpoints of each coherent information interval are in units of $10^{-15}$ bits **per block**. The two rows use the same vector. A negative sign only applies to that vector. These results do not bound the capacity from above or establish optimality.

## Reproduction

Run with Python 3.12 at the repository root. Either command checks both signs.

~~~sh
python -m pip install numpy python-flint==0.9.0
python -B pairs/transfer136.py --qubits 136 --workers 2
python -B pairs/transfer136.py --workers 4
~~~

The [driver](transfer136.py) reconstructs the matrices from integers using [refine.py](refine.py). It checks the sign without reading the [reference output](transfer136_intervals.json). The [polynomial derivation and error analysis](REFINED.md) carry over directly. The largest normalized block here has dimension 138. The verifier covers up to 68 pairs. The inequality $138\cdot 2^{66}<2^{74}$ and $\log_2 e<2$ give a conservative $76L$ entropy allowance for the same residual bound. All flag and spin sectors are included. The matrices of both outputs were also compared locally to a separate implementation of the [singlet sum](README.md).

NumPy proposes spectra and bases. The acceptance tests use integer residuals and outward-rounded entropy bounds. Different eigensolvers may give slightly different enclosures. Independent mathematical review is welcome.
