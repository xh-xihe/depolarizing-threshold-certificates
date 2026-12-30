# Numerical hypotheses for total Pauli error .2214485079

For a clean replay in Python 3.12 with python-flint 0.9.0 run the following command.

~~~sh
python -B -u verify_release.py 5
~~~

This uses the three-use seed and the original booster.py library of [Luqman Osman](https://github.com/frostlinex/depolarizing-capacity-threshold/tree/1f215b5a357d19c1b82c0fe4049b79fc51e15db3) under the enclosed license. The physical and auxiliary noise parameters agree. We changed the exponent to 0.00888301334897, the profile, the column coefficients, the lift and the height resolution. The replay checks all 262144 cells and the two strictly positive signs needed in sections 3 and 9. Use epsilon smaller than one quarter of the new positive margin. The original experiment checked a larger margin at its own point. The recorded output used an extra low-priority host-load check every 4096 cells with the same verification code.

This supports positive unassisted capacity conditional on the analytic arguments of the linked work. There is no practical rate, constructive finite block length, optimality or priority claim.
