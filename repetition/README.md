# A local test for the repetition input

The [proof note](PROOF.md) studies the equal mixture of two constant words. The [finite-state search](../finite_codes/README.md) motivated the question. The claim concerns a neighborhood of one orbit of inputs, with no estimate of its radius. It is independent of the proposed positive-capacity points.

## Interval calculation

From the repository root, with Python 3.12 and python-flint 0.9.0, run

~~~sh
python -B -u repetition/verify_local.py
~~~

For each length the [output](replay.txt) gives the block length, a rounded enclosure of the repetition zero, the largest plane curvature transverse to local unitaries at the zero, and the analogous curvature at 0.221449. The checker also tests the signs of all three logical Bloch curvatures and compares enclosures at 176 and 256 bits. The script uses exact dyadic brackets internally. The finite decimal displays are rounded outwards.

| Length | Zero for this input | Largest transverse plane curvature there |
|---:|---:|---:|
| 12 | 0.189437774767 | $-6.01858\times10^{-4}$ |
| 17 | 0.188797989861 | $-6.99318\times10^{-5}$ |
| 22 | 0.188119526613 | $-6.66578\times10^{-6}$ |
| 64 | 0.185507622377 | $-9.22328\times10^{-14}$ |

## Checks and a discrepancy

The [diagnostics](differential.json) record two numerical comparisons. For 2 to 7 sites we applied a five-point difference to dense states in 36 directions, changing both the logical state and the plane. The largest absolute discrepancy from the predicted second derivative was about $3.08\times10^{-8}$.

For 12, 17 and 22 sites we computed the plane spectrum in a symmetric block with two unconstrained sites. At the estimated zero and at 0.221449, the 16 eigenvalues closest to zero agreed within $4.5\times10^{-10}$. **The full-spectrum GPU finite-difference test failed the prescribed tolerance of $10^{-4}$ in all six cases.** The largest discrepancy was 5.81. Those differences are not used for the interval test.

An independent CPU spin recurrence and direct evaluation of the matrix-logarithm differential tested each weight and sign. Its largest discrepancy was below $3.6\times10^{-14}$. This comparison uses a different construction of the channel matrices but shares the entropy-derivative identity. To repeat it after installing NumPy and SciPy, run

~~~sh
python -B repetition/check_derivatives.py
~~~

A separate [68-decimal-digit step-size check](step_check.json) perturbed the first column towards a word of weight $n-1$. Near the 22-site zero, steps of $2\times10^{-5}$ and $6\times10^{-6}$ gave about $-9.3354$ and $-10.4073$, reproducing the corresponding GPU diagonal entries to within $4.5\times10^{-6}$. A step of $10^{-14}$ gave $-13.69260949$, within $9\times10^{-13}$ of the predicted limiting value. This example demonstrates a finite-step effect in one direction. It does not account for each individual spectral discrepancy. The two JSON files summarize the diagnostics. The GPU optimizer and raw difference matrices are not included.
