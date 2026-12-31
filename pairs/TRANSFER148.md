# Direct checks for 148 physical qubits

For **148 qubits at total nonidentity Pauli error probability 0.19988825**, the coherent information lies in $[36320,54027]\times 10^{-15}$ bits per block. Dividing the lower endpoint by 148 gives a positive rate of at least $(36320/148)\times10^{-15}$ qubits per use. The argument uses a finite input and is independent of the analytic transfer in the threshold study.

The encoder duplicates each logical bit. The two reference components at logical weight $k$ are the signed real amplitudes $u_k$ and $u_{m-k}$ for $m$ pairs. The [input file](transfer148.json) stores the integer vector. Normalize the state by dividing by $\sqrt{2\sum_k\binom mk u_k^2}$. We extended the earlier 68-pair vector by adding 3 zero coordinates on the left and 3 on the right to obtain 74 pairs. In normalized Dicke coordinates we estimated curvature using forward gradient differences on the tangent space of the unit sphere. We then rescaled these directions and refined the amplitudes with L-BFGS at several noise levels. We rounded the final amplitudes to integers. The numerical search divided both matrices of each sector by their shared trace before computing the entropy difference, then restored the sector weight. We used the same integer vector at both error probabilities. Only the final integers are needed for verification.

| Qubits | Total error | Lower | Upper | Sectors |
|---:|---:|---:|---:|---:|
| 148 | 0.19988825 | 36320 | 54027 | 1444 |
| 148 | 0.19989035 | −53944 | −36208 | 1444 |

The two endpoints of each coherent information interval are in units of $10^{-15}$ bits **per block**. The two rows use the same vector. A negative sign only applies to that vector. These results do not bound the capacity from above or establish optimality.

## Reproduction

Run with Python 3.12 at the repository root. Either command checks both signs.

~~~sh
python -m pip install numpy python-flint==0.9.0
python -B pairs/transfer148.py --qubits 148 --workers 2
python -B pairs/transfer148.py --workers 4
~~~

The [driver](transfer148.py) reconstructs the matrices from integers using [refine.py](refine.py). It checks the sign without reading the [reference output](transfer148_intervals.json). The [polynomial derivation and error analysis](REFINED.md) carry over directly. The largest normalized block here has dimension 150. The verifier now accepts up to 76 pairs and dimension 154. The inequality $154\cdot 2^{66}<2^{74}$ and $\log_2 e<2$ give a conservative $76L$ entropy allowance for the same residual bound. All flag and spin sectors are included. The matrices of both outputs were also compared locally to a separate implementation of the [singlet sum](README.md).

NumPy proposes spectra and bases. The acceptance tests use integer residuals and outward-rounded entropy bounds. Different eigensolvers may give slightly different enclosures. Independent mathematical review is welcome.
