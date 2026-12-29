# Reproducibility note for total Pauli error p = .221448372051

In a clean Python 3.12 environment install python-flint==0.9.0. From this extracted directory run the following command.

~~~sh
python -B -u verify_release.py 2
~~~

This checks only the two numerical hypotheses of [Luqman Osman's construction](https://github.com/frostlinex/depolarizing-capacity-threshold/tree/1f215b5a357d19c1b82c0fe4049b79fc51e15db3). It retains his integer three-use seed and the unmodified booster.py library under the included license. Use the supplied wrapper for the changed experiment. The total nonidentity probability p is split equally between X, Y, Z. The auxiliary signal noise equals the physical p. The reference exponent is s = 0.0088720808963 and V = 1/(1-s). The sender profile, analytic waves and integer lift have all been replaced. All are included. Numerical interpolation and cached bounds are unnecessary.

The checker recomputes the 64 Pauli terms exactly and encloses the two inverse trigonometric functions. The positive lower bound on s minus S(p) is 0.00000000000007045859251564626346740. The remaining calculation covers all 131072 cells, their contours and the continuous harmonic interpolation, including all moment, grid, pole, saddle and tail tests. At shared nodes it takes componentwise maxima. The final strict comparison gives [4.1429321099882618729324960e-8 +/- 4.36e-34]. The requirement is positivity in [equation (5)](https://github.com/frostlinex/depolarizing-capacity-threshold/blob/1f215b5a357d19c1b82c0fe4049b79fc51e15db3/proof/03_frequency.md), with auxiliary epsilon below one quarter of this margin. The published executable additionally checks its own larger margin on its original data.

Conditional on the analytical proof, the second inequality forces the ordered-moment test at this s under zero capacity, and the first yields a violation by cancellation and transfer. The finite-block coding and continuity argument in [section 10](https://github.com/frostlinex/depolarizing-capacity-threshold/blob/1f215b5a357d19c1b82c0fe4049b79fc51e15db3/proof/10_global.md) then yields positive unassisted capacity at this p. There is no explicit useful block length, rate or claim of optimality. The analytic proof has not been independently formalized here.
