# Numerical hypotheses for total Pauli error .2214484

For a clean replay in Python 3.12 with python-flint 0.9.0 run the following command.

~~~sh
python -B -u verify_release.py 4
~~~

This uses the three-use seed and the original booster.py library of [Luqman Osman](https://github.com/frostlinex/depolarizing-capacity-threshold/tree/1f215b5a357d19c1b82c0fe4049b79fc51e15db3) under the enclosed license. The physical and auxiliary noise parameters agree. We changed the exponent to 0.00887433112973, the profile, the column coefficients, the lift and the height resolution. The replay checks all 262144 cells and the two strictly positive signs needed in sections 3 and 9. For this point, epsilon = 1e-9 satisfies 4 epsilon < Delta. This point also clears the additional 4e-8 check used in the original experiment. The reference replay used a low-priority host-load check every 4096 cells. We also ran the supplied public entry point with four workers and obtained the same interval signs.

This supports positive unassisted capacity conditional on the analytic arguments of the linked work. There is no practical rate, constructive finite block length, optimality or priority claim.
