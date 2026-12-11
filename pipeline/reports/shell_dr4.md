# Gaia DR4 for the 10-20 pc layer

Gaia DR4 tables for the layer retrieved 2026-12-11T07:18:01+00:00. Rules: as for the 10 pc map (`pipeline/dr4.py`, see `dr4_changes.md`), with the layer's own matching inputs; see `pipeline/shell_dr4.py` for the rule on copied (`*`) parallaxes. Membership of the layer is not changed.

## Summary

- Objects and group rows matched to a DR4 source: 2184 (group rows considered: 331)
- DR4 astrometry adopted: 1888
- Matched but Kirkpatrick et al.'s value kept: 296
- No DR4 match: 1162
- Objects with a copied (`*`) parallax: 730; now following their donor's adopted DR4 value: 211

Adopted parallaxes, (DR4 - Kirkpatrick) / combined sigma: median +0.78, 16-84 % -0.91 to +2.28, n = 1799.

## DR4 puts the object on the other side of 20 pc (marked on the edge of 20 pc)

| object | Kirkpatrick plx | DR4 plx | ± | solution | adopted? |
|---|---|---|---|---|---|
| Gaia EDR3 4966072879648455296 | 50.661 | 36.896 | 1.518 | gaiadr4_gaia_source | no |
| Ross 21 | 50.005 | 49.941 | 0.008 | gaiadr4_gaia_source | yes |
| G 76-19 | 50.051 | 49.807 | 0.012 | gaiadr4_gaia_source | yes |
| 2MASS J04210718-6306022 | 50.000 | 41.197 | 1.867 | gaiadr4_gaia_source | no |
| UPM J1051-5052 | 55.100 | 39.719 | 0.271 | gaiadr4_gaia_source | yes |
| LSPM J1403+3007 | 50.046 | 49.972 | 0.056 | gaiadr4_gaia_source | yes |
| 2MASS J15345325+1219495 | 50.083 | 48.869 | 0.749 | gaiadr4_gaia_source | yes |
| 2MASS J17395323+5532417 | 51.498 | 45.561 | 0.045 | gaiadr4_gaia_source | no |

## DR4 puts the object inside 10 pc (review: not in the 10 pc census; it stays in the layer)

| object | Kirkpatrick plx | DR4 plx | ± | solution | adopted? | DR4 source |
|---|---|---|---|---|---|---|

## Matched, not adopted (review the 'needs review' rows)

| object | Kirkpatrick plx | ± | DR4 plx | ± | solution | reason |
|---|---|---|---|---|---|---|
| HD 224953 A | 58.975 | 0.017 | 56.771 | 0.514 | gaiadr4_gaia_source | not adopted: DR4 error 0.514 > census 0.017 mas |
| HD 166 | 72.642 | 0.029 | 72.642 | 0.010 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| DY Psc | 80.344 | 0.188 | 80.342 | 0.075 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| Gaia DR2 4975284381907834752 | 66.890 | 0.136 | 68.608 | 0.019 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| Gaia DR2 4975284381905517824 | 66.249 | 0.112 | 66.294 | 0.013 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| PM J01033-1347 | 63.068 | 0.034 | 63.107 | 0.036 | gaiadr4_gaia_source | not adopted: DR4 error 0.036 > census 0.034 mas |
| G 70-55 A | 65.516 | 0.099 | 65.981 | 0.236 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| LP 768-113 | 68.019 | 0.050 | 68.089 | 0.016 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| G 159-34 | 54.447 | 0.039 | 54.305 | 0.018 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| Gaia EDR3 4966072879648455296 | 50.661 | 0.607 | 36.896 | 1.518 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=true, RUWE=52.007824 |
| tau01 Eri AB | 70.046 | 0.160 | 68.315 | 0.652 | gaiadr4_gaia_source | not adopted: DR4 error 0.652 > census 0.160 mas |
| HD 17230 C | 61.891 | 0.028 | 63.170 | 0.207 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=true, RUWE=3.8628936 |
| NLTT 9223 | 50.494 | 0.395 | 61.302 | 2.200 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=true, RUWE=38.262264 |
| 2MASS J03185403-3421292 | 70.981 | 1.849 | 70.908 | 4.047 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=true, RUWE=1.2425704 |
| LP 593-68 | 68.122 | 0.068 | 68.454 | 0.046 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| LP 31-302 A | 54.625 | 0.093 | 54.310 | 0.026 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| LP 31-302 B | 54.588 | 0.088 | 54.359 | 0.090 | gaiadr4_gaia_source | not adopted: DR4 error 0.090 > census 0.088 mas |
| LP 833-42 A | 54.179 | 0.048 | 54.214 | 0.009 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| LP 889-37 A | 55.326 | 0.023 | 55.281 | 0.044 | gaiadr4_gaia_source | not adopted: DR4 error 0.044 > census 0.023 mas |
| Gaia DR2 3195979005694112768 | 59.990 | 0.241 | 59.266 | 0.142 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| UPM J0415-4602 B | 51.969 | 0.092 | 52.006 | 0.037 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| 2MASS J04210718-6306022 | 50.000 | 3.300 | 41.197 | 1.867 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=true, RUWE=1.2141807 |
| G 39-29 A | 75.666 | 0.077 | 75.610 | 0.016 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| G 39-29 B | 76.307 | 0.163 | 76.814 | 0.239 | gaiadr4_gaia_source | not adopted: DR4 error 0.239 > census 0.163 mas |
| WISE J045746.08-020719.2 | 82.000 | 2.900 | 93.401 | 6.122 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=true, RUWE=1.4454348 |
| BD-21 1074 B | 50.523 | 0.065 | 50.920 | 0.014 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| BD-21 1074 C | 50.581 | 0.104 | 50.752 | 0.140 | gaiadr4_gaia_source | not adopted: DR4 error 0.140 > census 0.104 mas |
| LSR J0515+5911 | 63.359 | 0.239 | 62.596 | 0.037 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| HD 34673 B | 63.644 | 0.022 | 64.283 | 0.024 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| G 98-7 | 68.414 | 0.020 | 68.388 | 0.010 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| alpha Men B | 97.867 | 0.090 | 98.029 | 0.013 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| HD 45088 B | 67.793 | 0.176 | 67.483 | 0.309 | gaiadr4_gaia_source | not adopted: DR4 error 0.309 > census 0.176 mas |
| CD-49 2340 B | 66.539 | 0.025 | 66.399 | 0.042 | gaiadr4_gaia_source | not adopted: DR4 error 0.042 > census 0.025 mas |
| G 250-31 A | 87.031 | 0.050 | 86.856 | 0.013 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| HD 52698 | 67.801 | 0.218 | 69.530 | 0.607 | gaiadr4_gaia_source | not adopted: DR4 error 0.607 > census 0.218 mas |
| DENIS J071807.3-350220 | 57.010 | 0.057 | 57.003 | 0.043 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| VV Lyn Ab | 83.521 | 0.131 | 83.679 | 0.300 | gaiadr4_gaia_source | not adopted: DR4 error 0.300 > census 0.131 mas |
| PM J07498-0317 B | 58.658 | 0.045 | 58.945 | 0.015 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| L 601-78 B | 80.098 | 0.144 | 80.238 | 0.052 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| HD 65907 C | 62.025 | 0.040 | 61.955 | 0.022 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| HD 65277 B | 56.743 | 0.042 | 56.640 | 0.023 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| SDSS J075840.33+324723.4 | 91.930 | 1.740 | 88.660 | 2.338 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=true, RUWE=1.1414332 |
| L 186-66 | 77.434 | 0.026 | 77.524 | 0.014 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| LP 35-347 | 81.373 | 0.388 | 82.267 | 0.482 | gaiadr4_gaia_source | not adopted: DR4 error 0.482 > census 0.388 mas |
| MCC 253 A | 50.820 | 6.270 | 51.087 | 0.018 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| CV Cnc Ba | 60.248 | 0.076 | 60.989 | 0.156 | gaiadr4_gaia_source | not adopted: DR4 error 0.156 > census 0.076 mas |
| CV Cnc Bb | 60.690 | 0.146 | 58.797 | 0.205 | gaiadr4_gaia_source | not adopted: DR4 error 0.205 > census 0.146 mas |
| L 675-81 | 65.877 | 0.041 | 65.875 | 0.018 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| BD+08 2131 A | 56.007 | 0.039 | 56.181 | 0.012 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| BD+08 2131 B | 56.313 | 0.050 | 56.023 | 0.076 | gaiadr4_gaia_source | not adopted: DR4 error 0.076 > census 0.050 mas |
| L 820-19 B | 65.665 | 0.077 | 66.250 | 0.026 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| HD 75632 B | 86.304 | 0.039 | 86.342 | 0.012 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| 2MASSI J0859254-194926 | 71.220 | 3.540 | 71.183 | 1.360 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=true, RUWE=1.1885961 |
| LP 546-37 | 57.200 | 17.300 | 54.046 | 2.262 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=true, RUWE=78.211205 |
| LHS 269 | 56.593 | 0.036 | 56.636 | 0.025 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| psi Vel A | 54.606 | 0.448 | 54.481 | 0.212 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=true, RUWE=1.0627451 |
| L 462-119 A | 50.593 | 0.315 | 50.222 | 0.011 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| G 161-74 A | 50.454 | 0.066 | 50.656 | 0.018 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| SCR J1000-4130 | 54.390 | 0.039 | 54.246 | 0.071 | gaiadr4_gaia_source | not adopted: DR4 error 0.071 > census 0.039 mas |
| 2MASSI J1010148-040649 | 57.700 | 3.600 | 52.325 | 1.033 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=true, RUWE=1.0919071 |
| BD-17 3088 | 55.493 | 0.397 | 50.342 | 0.474 | gaiadr4_gaia_source | not adopted: differs from census by 8σ (-9.3 %): needs review |
| G 54-19 | 55.193 | 0.354 | 52.310 | 0.065 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| TYC 7722-1583-1 | 53.240 | 0.188 | 57.408 | 0.016 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| CD-36 6589 A | 64.336 | 0.051 | 63.793 | 0.097 | gaiadr4_gaia_source | not adopted: DR4 error 0.097 > census 0.051 mas |
| LHS 2397a A | 69.670 | 0.203 | 72.031 | 0.727 | gaiadr4_gaia_source | not adopted: DR4 error 0.727 > census 0.203 mas |
| 2MASS J11220826-3512363 | 75.438 | 1.606 | 76.774 | 1.098 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=true, RUWE=0.9879194 |
| HD 99279 A | 82.525 | 1.512 | 86.289 | 0.920 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=true, RUWE=80.36499 |
| PM J11422-0122 | 54.071 | 0.656 | 51.803 | 0.356 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=true, RUWE=20.956524 |
| LP 793-33 | 52.084 | 0.152 | 51.652 | 0.022 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| beta Leo | 90.910 | 0.520 | 90.488 | 0.251 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=true, RUWE=0.73471004 |
| StM 162 A | 62.554 | 0.368 | 62.657 | 0.026 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| Gaia EDR3 3460907947316392704 | 50.100 | 0.182 | 50.349 | 0.178 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=true, RUWE=2.1510012 |
| alpha Crv B | 66.226 | 0.170 | 66.294 | 0.133 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=true, RUWE=4.271002 |
| SCR J1210-2213 B | 53.539 | 0.309 | 52.573 | 0.027 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| 1RXS J121408.0-234516 B | 94.177 | 1.077 | 93.689 | 0.861 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=true, RUWE=0.9913678 |
| BD+01 2684 A | 57.126 | 0.076 | 56.595 | 0.037 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| BD+01 2684 B | 56.812 | 0.162 | 57.946 | 0.307 | gaiadr4_gaia_source | not adopted: DR4 error 0.307 > census 0.162 mas |
| HD 110315 B | 69.930 | 0.418 | 70.611 | 0.269 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=true, RUWE=12.732871 |
| HD 110833 B | 67.951 | 0.017 | 68.017 | 0.010 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| WISE J124629.65-313934.2 | 86.817 | 1.489 | 86.203 | 1.041 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=true, RUWE=1.1038542 |
| APMPM J1251-2121 | 56.788 | 0.188 | 56.530 | 0.042 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| G 63-36 A | 60.096 | 0.036 | 60.114 | 0.011 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| Ross 1026 | 57.917 | 0.092 | 58.327 | 0.024 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| HD 120780 B | 59.432 | 0.038 | 59.501 | 0.022 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| HD 121271 A | 59.445 | 0.022 | 59.442 | 0.013 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| UPM J1358+2752 | 51.638 | 0.244 | 51.367 | 0.024 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| StM 193 | 54.132 | 0.036 | 54.126 | 0.047 | gaiadr4_gaia_source | not adopted: DR4 error 0.047 > census 0.036 mas |
| theta Cen | 55.450 | 0.200 | 55.024 | 0.277 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=true, RUWE=0.8694439 |
| VVV J141159.32-592045.7 | 69.441 | 0.027 | 69.438 | 0.018 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| PM J14171+0851 | 64.700 | 6.900 | 59.226 | 0.538 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=true, RUWE=51.440426 |
| LP 440-17 | 55.009 | 0.236 | 54.000 | 0.178 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| G 239-25 B | 91.357 | 0.091 | 91.564 | 0.180 | gaiadr4_gaia_source | not adopted: DR4 error 0.180 > census 0.091 mas |
| Ross 52 A | 87.501 | 0.065 | 88.101 | 0.017 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| Ross 52 B | 86.276 | 0.186 | 87.014 | 0.200 | gaiadr4_gaia_source | not adopted: DR4 error 0.200 > census 0.186 mas |
| BD+45 2247 B | 85.427 | 0.066 | 84.613 | 0.137 | gaiadr4_gaia_source | not adopted: DR4 error 0.137 > census 0.066 mas |
| TVLM 868-110639 | 55.811 | 0.502 | 54.402 | 0.113 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| G 152-1 B | 57.241 | 0.052 | 57.008 | 0.095 | gaiadr4_gaia_source | not adopted: DR4 error 0.095 > census 0.052 mas |
| UCAC4 554-051865 | 60.701 | 0.123 | 59.226 | 0.281 | gaiadr4_gaia_source | not adopted: DR4 error 0.281 > census 0.123 mas |
| CD-33 10873 A | 66.085 | 0.234 | 65.659 | 0.020 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| 14 Her | 55.866 | 0.029 | 55.874 | 0.011 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| LP 804-27 | 68.610 | 0.029 | 68.539 | 0.027 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| Gaia EDR3 6025146733201615616 | 59.009 | 0.124 | 59.732 | 0.047 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| LP 805-10 A | 55.661 | 0.260 | 55.468 | 0.038 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| LP 805-10 B | 55.661 | 0.260 | 55.411 | 0.053 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| HD 148653 A | 51.808 | 0.018 | 51.805 | 0.014 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| 2MASS J16334908-6808480 | 66.174 | 0.271 | 60.759 | 0.963 | gaiadr4_gaia_source | not adopted: differs from census by 5σ (-8.2 %): needs review |
| epsilon Sco A | 50.423 | 0.033 | 50.846 | 0.239 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=true, RUWE=0.9545219 |
| LP 331-57 A | 54.272 | 0.338 | 54.863 | 0.054 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| LP 331-57 B | 54.570 | 0.074 | 54.649 | 0.122 | gaiadr4_gaia_source | not adopted: DR4 error 0.122 > census 0.074 mas |
| 2MASS J17072343-0558249 A | 83.582 | 0.191 | 84.262 | 0.111 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| G 139-17 | 54.328 | 0.325 | 53.000 | 0.020 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| BD+19 3268 A | 73.062 | 0.029 | 73.635 | 0.089 | gaiadr4_gaia_source | not adopted: DR4 error 0.089 > census 0.029 mas |
| BD+19 3268 B | 73.383 | 0.090 | 72.841 | 0.206 | gaiadr4_gaia_source | not adopted: DR4 error 0.206 > census 0.090 mas |
| UCAC3 176-152207 A | 50.988 | 0.361 | 51.541 | 0.014 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| UCAC3 176-152207 B | 51.043 | 0.296 | 50.947 | 0.015 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| VVV J172640.2-273803 | 54.471 | 0.317 | 55.083 | 0.239 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| LSPM J1733+1655 | 60.912 | 0.480 | 60.047 | 0.561 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=true, RUWE=62.479908 |
| LP 388-55 A | 64.329 | 0.749 | 65.236 | 0.055 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| UCAC3 76-386789 | 51.438 | 0.026 | 51.273 | 0.019 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| 2MASS J17395323+5532417 | 51.498 | 0.163 | 45.561 | 0.045 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| EGGR 199 | 61.175 | 0.013 | 61.193 | 0.010 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| b Her A | 63.394 | 0.075 | 63.522 | 0.080 | gaiadr4_gaia_source | not adopted: DR4 error 0.080 > census 0.075 mas |
| LSR J1809-0219 | 61.245 | 0.453 | 59.907 | 0.181 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| L 43-72 A | 85.634 | 0.462 | 85.580 | 0.131 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| L 43-72 B | 85.712 | 0.114 | 86.584 | 0.170 | gaiadr4_gaia_source | not adopted: DR4 error 0.170 > census 0.114 mas |
| WT 562 | 57.272 | 0.022 | 57.271 | 0.017 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| UCAC4 431-076686 | 54.284 | 0.130 | 53.944 | 0.019 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| Gaia DR2 4159791176135290752 | 53.482 | 0.398 | 52.520 | 0.527 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=true, RUWE=5.9486046 |
| LP 44-334 A | 52.780 | 0.094 | 53.187 | 0.029 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| CD-33 13497 | 62.059 | 0.081 | 62.283 | 0.016 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| CE 507 | 62.240 | 0.057 | 62.273 | 0.031 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| G 141-46 | 50.236 | 0.284 | 50.399 | 0.019 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| G 205-47 | 51.183 | 0.024 | 51.526 | 0.031 | gaiadr4_gaia_source | not adopted: DR4 error 0.031 > census 0.024 mas |
| HD 176051 A | 67.141 | 0.118 | 67.831 | 0.210 | gaiadr4_gaia_source | not adopted: DR4 error 0.210 > census 0.118 mas |
| HD 175224 B | 81.020 | 0.028 | 81.026 | 0.014 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| Gaia EDR3 4206320171755704320 | 54.644 | 0.481 | 50.918 | 0.089 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| UCAC3 281-150921 | 54.666 | 0.092 | 54.367 | 0.235 | gaiadr4_gaia_source | not adopted: DR4 error 0.235 > census 0.092 mas |
| Ross 165 A | 93.879 | 0.029 | 93.778 | 0.045 | gaiadr4_gaia_source | not adopted: DR4 error 0.045 > census 0.029 mas |
| Ross 165 B | 93.875 | 0.033 | 94.222 | 0.058 | gaiadr4_gaia_source | not adopted: DR4 error 0.058 > census 0.033 mas |
| omicron Aql B | 51.373 | 0.040 | 51.352 | 0.045 | gaiadr4_gaia_source | not adopted: DR4 error 0.045 > census 0.040 mas |
| PM J19515-3510 B | 88.424 | 0.051 | 87.819 | 0.097 | gaiadr4_gaia_source | not adopted: DR4 error 0.097 > census 0.051 mas |
| HD 190067 B | 51.874 | 0.056 | 52.284 | 0.076 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| 2MASS J20025073-0521524 | 56.696 | 1.368 | 57.650 | 1.055 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=true, RUWE=1.0272486 |
| G 261-23 | 58.941 | 0.022 | 58.911 | 0.016 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| 2MASS J20333668-2120096 | 55.780 | 0.104 | 58.830 | 1.071 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=true, RUWE=21.690807 |
| Wolf 1084 B | 60.962 | 0.397 | 60.997 | 0.420 | gaiadr4_gaia_source | not adopted: DR4 error 0.420 > census 0.397 mas |
| Gaia DR2 6576809826100275456 | 55.889 | 0.087 | 55.372 | 0.028 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| Gaia DR2 6576809826101726208 | 55.419 | 0.077 | 54.959 | 0.032 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| alpha Cep | 66.500 | 0.110 | 66.717 | 0.145 | gaiadr4_gaia_source | not adopted: DR4 error 0.145 > census 0.110 mas |
| BD+27 4120 B | 79.225 | 0.602 | 67.306 | 1.092 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=true, RUWE=102.39787 |
| CD-42 15640 A | 65.399 | 0.453 | 63.743 | 0.076 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| PM J22102-7146 | 51.430 | 0.043 | 51.470 | 0.016 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| Wolf 1225 A | 65.647 | 0.071 | 65.573 | 0.036 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| Wolf 1225 B | 65.381 | 0.057 | 66.935 | 0.013 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| UCAC3 64-480761 | 63.111 | 0.104 | 62.893 | 1.334 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=true, RUWE=91.65766 |
| UCAC4 203-192841 | 83.937 | 0.036 | 83.995 | 0.021 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| 2MASS J23254530+4251488 | 69.228 | 1.486 | 67.605 | 1.132 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=true, RUWE=1.0703806 |
| G 29-73 A | 50.148 | 0.032 | 50.186 | 0.049 | gaiadr4_gaia_source | not adopted: DR4 error 0.049 > census 0.032 mas |
| G 29-73 B | 50.809 | 0.116 | 50.538 | 0.135 | gaiadr4_gaia_source | not adopted: DR4 error 0.135 > census 0.116 mas |
| RX J2354.8+3831 | 59.395 | 0.031 | 59.346 | 0.018 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| G 129-47 | 59.554 | 0.838 | 59.004 | 1.169 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=true, RUWE=25.299158 |

## Group rows (unresolved pairs whose parallax their components copy)

| row | Kirkpatrick plx | DR4 plx | ± | solution | outcome |
|---|---|---|---|---|---|
| 85 Peg AB | 81.179 |  |  |  | no Gaia ID and no DR4 source in the cone |
| LP 362-29 BC | 82.347 | 81.334 | 0.301 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| HAT 122-01032 AB | 53.623 | 53.568 | 0.010 | gaiadr4_gaia_source | adopted |
| G 131-26 AB | 55.255 |  |  |  | no Gaia ID and no DR4 source in the cone |
| LP 988-129 AB | 60.889 | 57.297 | 0.649 | gaiadr4_gaia_source | not adopted: DR4 error 0.649 > census 0.350 mas |
| BPS CS 31060-0015 AB | 56.096 | 55.967 | 0.063 | gaiadr4_gaia_source | adopted |
| G 32-6 AB | 65.049 | 65.196 | 0.010 | gaiadr4_gaia_source | adopted |
| LP 349-25 AB | 70.781 | 69.849 | 0.551 | gaiadr4_gaia_source | not adopted: DR4 error 0.551 > census 0.427 mas |
| G 172-1 AB | 74.207 |  |  |  | no Gaia ID and no DR4 source in the cone |
| WISE J003110.04+574936.3 AB | 71.000 |  |  |  | no Gaia ID and no DR4 source in the cone |
| GR* 50 ABC | 52.853 | 53.483 | 0.116 | gaiadr4_gaia_source | not adopted: DR4 error 0.116 > census 0.100 mas |
| HD 4391AB | 66.451 | 66.540 | 0.012 | gaiadr4_gaia_source | adopted |
| HD 4747 AB | 53.053 |  |  |  | no probable DR4 match |
| FT Psc AB | 66.726 | 66.758 | 0.023 | gaiadr4_gaia_source | adopted |
| CD-28 302 AB | 83.297 | 83.368 | 0.023 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| G 69-47 AB | 79.254 | 79.135 | 0.026 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| G 70-43 AB | 64.672 | 64.044 | 0.028 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| G 70-55 AB | 65.516 |  |  |  | no Gaia ID and no DR4 source in the cone |
| LP 991-16 AB | 54.198 | 54.370 | 0.018 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| Wolf 66 | 54.564 | 53.578 | 0.017 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| UCAC4 376-001648 AB | 74.896 | 75.581 | 0.300 | gaiadr4_gaia_source | not adopted: DR4 error 0.300 > census 0.233 mas |
| LAWD 10 AB | 79.243 | 79.250 | 0.011 | gaiadr4_gaia_source | adopted |
| HD 10307 AB | 68.024 | 85.625 | 1.055 | gaiadr4_gaia_source | not adopted: differs from census by 16σ (+25.9 %): needs review |
| WISE J014656.66+423410.0 AB | 51.700 |  |  |  | no Gaia ID and no DR4 source in the cone |
| L 294-92 AB | 64.088 | 62.872 | 0.154 | gaiadr4_gaia_source | adopted |
| alpha Tri AB | 51.500 |  |  |  | no Gaia ID and no DR4 source in the cone |
| L 88-43 AB | 58.829 | 57.254 | 0.605 | gaiadr4_gaia_source | not adopted: DR4 error 0.605 > census 0.302 mas |
| beta Ari AB | 55.600 |  |  |  | no Gaia ID and no DR4 source in the cone |
| chi Eri AB | 56.851 | 56.547 | 0.180 | gaiadr4_gaia_source | not adopted: DR4 error 0.180 > census 0.163 mas |
| G 245-40 AB | 84.394 | 84.302 | 0.014 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| PM J02024+1034 AB | 69.635 | 70.175 | 0.018 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| DENIS-P J0205.4-1159 AB[C] | 53.670 | 50.293 | 0.517 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| G 134-1 AB | 51.471 |  |  |  | no Gaia ID and no DR4 source in the cone |
| PM J02133+3648 AB | 70.018 |  |  |  | no Gaia ID and no DR4 source in the cone |
| delta Tri AB | 91.650 | 91.292 | 0.158 | gaiadr4_gaia_source | adopted |
| L 440-30 AB | 65.585 | 65.493 | 0.014 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| WISEPA J022623.98-021142.8 AB | 51.100 |  |  |  | no Gaia ID and no DR4 source in the cone |
| LP 770-20 AB | 51.874 | 51.532 | 0.018 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| HD 15285 AB | 58.330 |  |  |  | no Gaia ID and no DR4 source in the cone |
| HD 15468 AB | 51.606 | 52.290 | 0.299 | gaiadr4_gaia_source | not adopted: DR4 error 0.299 > census 0.136 mas |
| L 225-57 AB | 50.086 |  |  |  | no Gaia ID and no DR4 source in the cone |
| CC Eri AB | 86.612 | 86.593 | 0.024 | gaiadr4_gaia_source | adopted |
| CD-58 538 AB | 59.370 |  |  |  | no Gaia ID and no DR4 source in the cone |
| HD 16909 AB | 53.558 |  |  |  | no Gaia ID and no DR4 source in the cone |
| LP 993-116 AB | 84.120 |  |  |  | no Gaia ID and no DR4 source in the cone |
| CD-28 1030 AB | 51.009 | 51.055 | 0.011 | gaiadr4_gaia_source | adopted |
| WISEA J030919.70-501614.2 A[B] | 62.200 |  |  |  | no Gaia ID and no DR4 source in the cone |
| MCC 99 AB | 58.123 | 61.818 | 0.490 | gaiadr4_gaia_source | adopted |
| alpha For B | 71.009 | 71.460 | 0.015 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| LP 831-45 AB | 62.901 | 62.949 | 0.010 | gaiadr4_gaia_source | adopted |
| G 78-28 AB | 53.112 | 53.361 | 0.249 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| HD 21531 AB | 80.040 |  |  |  | no Gaia ID and no DR4 source in the cone |
| 2MASSI J0354200-143738 AB | 56.205 | 50.160 | 0.059 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| HD 24916 BC | 65.492 | 65.445 | 0.011 | gaiadr4_gaia_source | adopted |
| HD 281621 AB | 71.822 | 71.822 | 0.010 | gaiadr4_gaia_source | adopted |
| Ross 28 AB | 75.607 |  |  |  | no Gaia ID and no DR4 source in the cone |
| 2MASS J04173459-4834391 AB | 60.188 | 60.243 | 0.015 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| SDSSp J042348.57-041403.5 AB | 70.150 | 64.609 | 0.937 | gaiadr4_gaia_source | not adopted: DR4 error 0.937 > census 0.934 mas |
| 2MASS J04291842-3123568 AB | 58.794 | 58.829 | 0.038 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| L 375-2 AB | 50.340 | 50.302 | 0.006 | gaiadr4_gaia_source | adopted |
| LP 775-31 AB | 95.673 | 95.446 | 0.192 | gaiadr4_gaia_source | not adopted: DR4 error 0.192 > census 0.089 mas |
| HD 283750 A | 57.487 | 57.504 | 0.031 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| CD-28 1745 B | 63.900 | 63.867 | 0.008 | gaiadr4_gaia_source | adopted |
| RX J0448.7+1003 AB | 57.896 | 61.048 | 0.586 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| LP 716-10 AB | 59.113 | 61.860 | 0.299 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| Wolf 230 ABC | 86.099 |  |  |  | no Gaia ID and no DR4 source in the cone |
| G 248-32 AB | 66.200 |  |  |  | no Gaia ID and no DR4 source in the cone |
| alpha Aur | 76.200 |  |  |  | no Gaia ID and no DR4 source in the cone |
| CD-35 2213 AB | 85.452 | 85.029 | 0.205 | gaiadr4_gaia_source | adopted |
| HD 35112 AB | 50.517 | 50.702 | 0.052 | gaiadr4_gaia_source | not adopted: DR4 error 0.052 > census 0.037 mas |
| AB Dor AC | 67.333 | 66.699 | 0.010 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| AB Dor B | 66.992 | 66.612 | 0.225 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| Ross 42 AB | 77.136 | 77.161 | 0.021 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| G 96-45 AB | 65.437 |  |  |  | no Gaia ID and no DR4 source in the cone |
| SCR J0533-4257 AB | 95.932 | 95.296 | 0.190 | gaiadr4_gaia_source | adopted |
| V371 Ori AB | 63.360 | 63.466 | 0.034 | gaiadr4_gaia_source | adopted |
| V2689 Ori | 87.530 | 87.589 | 0.012 | gaiadr4_gaia_source | adopted |
| LSPM J0553+2507 AB | 58.055 | 58.019 | 0.012 | gaiadr4_gaia_source | adopted |
| Ross 59 AB | 52.891 | 52.743 | 0.102 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| G 100-50 AB | 60.706 |  |  |  | no Gaia ID and no DR4 source in the cone |
| HD 40887 AB | 54.027 | 54.418 | 0.014 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| HD 40887 CE | 54.038 | 51.919 | 0.334 | gaiadr4_gaia_source | not adopted: DR4 error 0.334 > census 0.227 mas |
| G 249-36 AB | 61.426 | 61.387 | 0.022 | gaiadr4_gaia_source | adopted |
| BD+10 1032 AB | 91.650 |  |  |  | no Gaia ID and no DR4 source in the cone |
| HD 43162 B | 59.377 | 59.758 | 0.011 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| WISEPA J061407.49+391236.4 AB | 53.700 |  |  |  | no Gaia ID and no DR4 source in the cone |
| HD 43587 A | 51.617 | 52.239 | 0.048 | gaiadr4_gaia_source | adopted |
| HD 43587 E | 52.139 | 52.139 | 0.074 | gaiadr4_gaia_source | adopted |
| HD 45088 A | 68.414 | 68.164 | 0.012 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| DENIS J063001.4-184014 AB(C) | 55.078 | 51.844 | 0.080 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| SCR J0631-8811 AB | 63.310 |  |  |  | no Gaia ID and no DR4 source in the cone |
| 1RXS J063531.2-040314 AB | 79.164 | 80.823 | 0.354 | gaiadr4_gaia_source | not adopted: DR4 error 0.354 > census 0.308 mas |
| CD-39 2700 AB | 52.000 | 52.691 | 0.439 | gaiadr4_gaia_source | not adopted: DR4 error 0.439 > census 0.188 mas |
| NLTT 16977 AB | 51.137 | 51.169 | 0.018 | gaiadr4_gaia_source | not adopted: DR4 error 0.018 > census 0.018 mas |
| WISEA J064750.85-154616.4 AB | 62.700 |  |  |  | no Gaia ID and no DR4 source in the cone |
| PSO J103.0927+41.4601 AB | 57.600 |  |  |  | no Gaia ID and no DR4 source in the cone |
| G 250-29 AB | 91.611 | 92.108 | 0.215 | gaiadr4_gaia_source | adopted |
| 2MASS J07003664+3157266 AB[C] | 89.018 | 88.491 | 0.278 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| SCR J0702-6102 AB | 57.024 | 56.824 | 0.143 | gaiadr4_gaia_source | adopted |
| HD 53680 AB | 57.794 |  |  |  | no Gaia ID and no DR4 source in the cone |
| Ross 54 AB | 63.551 |  |  |  | no Gaia ID and no DR4 source in the cone |
| L 671-20 AB | 56.934 | 57.005 | 0.009 | gaiadr4_gaia_source | adopted |
| UCAC4 165-010151 AB | 58.574 | 58.584 | 0.041 | gaiadr4_gaia_source | not adopted: DR4 error 0.041 > census 0.020 mas |
| LP 206-11 AB | 74.200 |  |  |  | no Gaia ID and no DR4 source in the cone |
| G 109-55 AB | 83.876 | 83.833 | 0.276 | gaiadr4_gaia_source | adopted |
| HD 57095 AB | 68.520 |  |  |  | no Gaia ID and no DR4 source in the cone |
| Ross 987 AB | 71.323 | 71.357 | 0.010 | gaiadr4_gaia_source | adopted |
| BD+33 1505 AB | 54.869 | 55.094 | 0.052 | gaiadr4_gaia_source | not adopted: DR4 error 0.052 > census 0.030 mas |
| delta Gem A | 53.769 | 54.197 | 0.065 | gaiadr4_gaia_source | adopted |
| SCR J0723-8015 AB | 61.392 |  |  |  | no probable DR4 match |
| L 744-10 AB | 73.969 | 71.407 | 0.324 | gaiadr4_gaia_source | adopted |
| CD-29 4446 AB | 64.140 | 64.512 | 0.018 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| rho Gem AB | 56.112 | 55.636 | 0.301 | gaiadr4_gaia_source | adopted |
| alpha Gem AB | 64.120 |  |  |  | no Gaia ID and no DR4 source in the cone |
| YY Gem AB (alpha Gem CD) | 66.311 | 66.332 | 0.012 | gaiadr4_gaia_source | adopted |
| PM J07349+1445 AB | 61.367 | 61.103 | 0.169 | gaiadr4_gaia_source | not adopted: DR4 error 0.169 > census 0.085 mas |
| BD-02 2198 AB | 70.275 | 70.717 | 0.071 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=true, RUWE=4.345313 |
| 171 Pup | 65.454 | 64.542 | 0.453 | gaiadr4_gaia_source | not adopted: DR4 error 0.453 > census 0.214 mas |
| 2MASSI J0746425+200032 AB | 81.900 |  |  |  | no Gaia ID and no DR4 source in the cone |
| 9 Pup AB | 60.590 |  |  |  | no Gaia ID and no DR4 source in the cone |
| L 601-78 A | 80.425 | 80.133 | 0.011 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| CD-33 4354 AB | 51.498 |  |  |  | no Gaia ID and no DR4 source in the cone |
| HD 65486 AB | 54.157 |  |  |  | no Gaia ID and no DR4 source in the cone |
| BD+21 1764 B | 56.234 | 54.802 | 0.180 | gaiadr4_gaia_source | not adopted: DR4 error 0.180 > census 0.113 mas |
| L 186-67 | 77.632 | 77.524 | 0.054 | gaiadr4_gaia_source | not adopted: DR4 error 0.054 > census 0.037 mas |
| L 387-102 AB | 72.885 | 73.022 | 0.038 | gaiadr4_gaia_source | not adopted: DR4 error 0.038 > census 0.020 mas |
| MCC 253 AB | 50.820 |  |  |  | no Gaia ID and no DR4 source in the cone |
| RX J0828.6+6602 AB | 50.500 |  |  |  | no Gaia ID and no DR4 source in the cone |
| CU Cnc (A) | 60.060 | 59.915 | 0.090 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| BD+67 552 AB | 70.620 | 78.578 | 1.170 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=true, RUWE=63.38559 |
| SCR J0838-5855 AB | 89.993 | 92.042 | 0.044 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| UCAC4 307-049067 AB | 73.316 | 73.319 | 0.021 | gaiadr4_gaia_source | adopted |
| HD 73752 AB | 50.966 | 50.819 | 0.159 | gaiadr4_gaia_source | adopted |
| BD+10 1857 A | 64.727 | 64.743 | 0.015 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| CD-44 4756 AB | 53.890 |  |  |  | no Gaia ID and no DR4 source in the cone |
| LP 844-28 AB | 64.077 | 64.996 | 0.024 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| HD 75632 A | 86.354 |  |  |  | no probable DR4 match |
| G 41-8 AB | 85.804 | 85.748 | 0.010 | gaiadr4_gaia_source | adopted |
| BD+12 1944 AB | 61.324 | 61.542 | 0.058 | gaiadr4_gaia_source | adopted |
| iota UMa A | 68.001 | 68.995 | 0.107 | gaiadr4_gaia_source | adopted |
| G 194-47 AB | 55.734 | 55.406 | 0.023 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| 10 UMa AB | 53.362 | 64.513 | 0.984 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=true, RUWE=19.01417 |
| HD 79555 AB | 55.934 | 54.658 | 0.030 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| 2MASS J09153413+0422045 AB | 56.668 | 56.835 | 0.561 | gaiadr4_gaia_source | adopted |
| HD 79969 AB | 57.920 |  |  |  | no Gaia ID and no DR4 source in the cone |
| LP 846-7 AB | 56.550 |  |  |  | no Gaia ID and no DR4 source in the cone |
| tau01 Hya A | 54.919 | 55.614 | 0.324 | gaiadr4_gaia_source | adopted |
| LP 788-1 AB | 70.687 |  |  |  | no probable DR4 match |
| theta UMa AB | 73.828 | 73.979 | 0.087 | gaiadr4_gaia_source | adopted |
| 11 LMi A | 89.070 | 89.198 | 0.036 | gaiadr4_gaia_source | adopted |
| UCAC4 320-060372 AB | 55.352 | 54.023 | 0.246 | gaiadr4_gaia_source | adopted |
| LP 728-70 AB | 51.140 |  |  |  | no Gaia ID and no DR4 source in the cone |
| BD-02 3000 AB | 63.612 | 63.462 | 0.031 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| CD-45 5627 AB | 64.719 | 64.712 | 0.007 | gaiadr4_gaia_source | adopted |
| 20 LMi BC | 66.930 | 66.961 | 0.293 | gaiadr4_gaia_source | adopted |
| G 195-55 AB | 60.100 |  |  |  | no Gaia ID and no DR4 source in the cone |
| MCC 568 AB | 86.649 |  |  |  | no Gaia ID and no DR4 source in the cone |
| TWA 22 AB | 50.521 | 50.296 | 0.291 | gaiadr4_gaia_source | not adopted: DR4 error 0.291 > census 0.199 mas |
| StKM 1-852 AB | 51.786 | 51.784 | 0.010 | gaiadr4_gaia_source | adopted |
| G 236-34 AB | 78.575 | 78.094 | 0.187 | gaiadr4_gaia_source | adopted |
| L 465-84 AB | 71.510 |  |  |  | no Gaia ID and no DR4 source in the cone |
| LP 848-50 AB | 96.149 |  |  |  | no Gaia ID and no DR4 source in the cone |
| WT 1827 AB | 82.001 | 83.883 | 0.035 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| BD+39 2376 AB | 72.120 | 71.776 | 0.011 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| WISEA J105515.71-735611.3 AB | 76.590 | 77.009 | 0.073 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| UCAC4 173-060507 AB | 50.421 | 50.972 | 0.062 | gaiadr4_gaia_source | adopted |
| G 56-11 AB | 67.400 |  |  |  | no Gaia ID and no DR4 source in the cone |
| LP 491-51 AB | 65.844 | 65.375 | 0.061 | gaiadr4_gaia_source | adopted |
| HD 97233 AB | 51.875 | 49.857 | 1.242 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=true, RUWE=72.914635 |
| HD 98712 A | 76.228 | 76.261 | 0.021 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| MV UMa AB | 51.808 | 51.861 | 0.069 | gaiadr4_gaia_source | adopted |
| HD 104304 AB | 78.336 | 77.229 | 0.144 | gaiadr4_gaia_source | not adopted: DR4 error 0.144 > census 0.092 mas |
| G 121-45 AB | 57.123 | 53.764 | 0.175 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| RX J1206.9+7007 A | 57.582 | 57.547 | 0.007 | gaiadr4_gaia_source | adopted |
| L 18-22 AB | 81.749 |  |  |  | no Gaia ID and no DR4 source in the cone |
| G 13-33 AB | 58.900 |  |  |  | no Gaia ID and no DR4 source in the cone |
| G 237-64 AB | 75.616 | 74.313 | 0.013 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| 2MASS J12255432-2739466 AB | 76.000 |  |  |  | no Gaia ID and no DR4 source in the cone |
| Wolf 414 AB | 72.266 | 80.136 | 0.033 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| UCAC4 280-067639 AB | 52.556 | 44.711 | 1.356 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=true, RUWE=115.90076 |
| LP 495-189 AB | 51.342 | 51.050 | 0.041 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| G 123-45 AB | 84.222 | 83.289 | 0.025 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| LP 909-18 AB | 55.722 | 55.685 | 0.026 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| LP 796-1 AB | 51.300 |  |  |  | no Gaia ID and no DR4 source in the cone |
| HD 110833 A | 67.951 |  |  |  | no Gaia ID and no DR4 source in the cone |
| G 237-78 AB | 97.910 |  |  |  | no Gaia ID and no DR4 source in the cone |
| BD+13 2618 AB | 86.901 | 82.908 | 0.504 | gaiadr4_gaia_source | not adopted: DR4 error 0.504 > census 0.117 mas |
| alpha Com AB | 56.100 |  |  |  | no Gaia ID and no DR4 source in the cone |
| WT 392 AB | 84.314 | 91.772 | 0.872 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| LP 497-33 AB | 61.000 |  |  |  | no Gaia ID and no DR4 source in the cone |
| 2MASSI J1315309-264951 AB | 54.563 | 55.379 | 0.524 | gaiadr4_gaia_source | adopted |
| e Vir | 56.858 | 57.146 | 0.041 | gaiadr4_gaia_source | adopted |
| G 62-28 AB | 74.445 |  |  |  | no Gaia ID and no DR4 source in the cone |
| BD+35 2436 | 72.973 | 73.099 | 0.269 | gaiadr4_gaia_source | adopted |
| 2MASSW J1326201-272937 AB | 54.700 |  |  |  | no Gaia ID and no DR4 source in the cone |
| DG CVn AB | 54.688 |  |  |  | no Gaia ID and no DR4 source in the cone |
| i Cen AB | 51.907 | 51.958 | 0.056 | gaiadr4_gaia_source | adopted |
| Wolf 1495 AB | 54.930 |  |  |  | no Gaia ID and no DR4 source in the cone |
| HD 120690 AB | 53.879 |  |  |  | no Gaia ID and no DR4 source in the cone |
| HD 120780 A | 60.828 | 58.000 | 0.217 | gaiadr4_gaia_source | not adopted: DR4 error 0.217 > census 0.136 mas |
| eta Boo | 87.750 |  |  |  | no Gaia ID and no DR4 source in the cone |
| HD 122742 AB | 66.147 | 59.416 | 0.017 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| L 106-15 AB | 61.860 | 63.335 | 0.048 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| G 65-39 AB | 72.004 | 71.848 | 0.258 | gaiadr4_gaia_source | adopted |
| G 165-61 AB | 60.000 |  |  |  | no Gaia ID and no DR4 source in the cone |
| HD 128642 AB | 50.760 |  |  |  | no Gaia ID and no DR4 source in the cone |
| G 200-58 AB | 58.304 | 58.770 | 0.114 | gaiadr4_gaia_source | not adopted: DR4 error 0.114 > census 0.018 mas |
| DE Boo AB | 89.078 | 86.975 | 0.409 | gaiadr4_gaia_source | adopted |
| DENIS-P J1454078-660447 AB | 93.942 | 93.358 | 0.162 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| CD-43 9546 AB | 70.753 | 70.822 | 0.011 | gaiadr4_gaia_source | adopted |
| LP 22-174 AB | 58.200 |  |  |  | no Gaia ID and no DR4 source in the cone |
| G 179-20 AB | 52.586 | 49.886 | 0.013 | gaiadr4_gaia_source | not adopted: differs from census by 6σ (-5.1 %): needs review |
| G 224-57 AB | 57.200 |  |  |  | no Gaia ID and no DR4 source in the cone |
| G 179-33 AB | 53.074 | 53.203 | 0.051 | gaiadr4_gaia_source | adopted |
| L 108-87 AB | 50.482 | 50.547 | 0.192 | gaiadr4_gaia_source | adopted |
| 2MASSI J1534498-295227 AB | 74.500 |  |  |  | no Gaia ID and no DR4 source in the cone |
| LP 443-17 AB | 58.406 | 56.926 | 0.229 | gaiadr4_gaia_source | not adopted: DR4 error 0.229 > census 0.037 mas |
| Ross 1057 AB | 73.257 | 72.810 | 0.064 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| psi Ser AB | 67.601 | 67.525 | 0.024 | gaiadr4_gaia_source | adopted |
| NLTT 41186 AB | 55.694 | 52.989 | 0.586 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=true, RUWE=17.108715 |
| G 152-50 AB | 62.516 |  |  |  | no Gaia ID and no DR4 source in the cone |
| G 179-57 AB | 59.135 | 59.340 | 0.011 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| 2MASSI J1553022+153236 AB | 75.100 |  |  |  | no Gaia ID and no DR4 source in the cone |
| 39 Ser AB | 57.024 | 57.096 | 0.012 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| UCAC4 193-121637 AB | 59.719 |  |  |  | no Gaia ID and no DR4 source in the cone |
| HD 144253 AB | 54.476 | 54.471 | 0.025 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| 1RXS J161700.0-313639 AB | 54.544 |  |  |  | no Gaia ID and no DR4 source in the cone |
| WISEPA J162725.64+325525.5 A[B] | 54.400 |  |  |  | no Gaia ID and no DR4 source in the cone |
| zeta TrA | 82.617 | 82.648 | 0.094 | gaiadr4_gaia_source | not adopted: DR4 error 0.094 > census 0.048 mas |
| CM Dra | 67.288 | 67.386 | 0.008 | gaiadr4_gaia_source | adopted |
| G 240-23 AB | 69.821 | 70.409 | 0.168 | gaiadr4_gaia_source | adopted |
| zeta Her AB | 93.320 |  |  |  | no Gaia ID and no DR4 source in the cone |
| HD 150848 | 67.233 | 67.931 | 0.028 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| h Dra AB | 65.290 | 66.774 | 0.221 | gaiadr4_gaia_source | adopted |
| G 139-3 AB | 70.900 |  |  |  | no Gaia ID and no DR4 source in the cone |
| DENIS-P J170548.38-051645.7 AB | 53.122 | 53.268 | 0.135 | gaiadr4_gaia_source | adopted |
| G 139-12 AB | 82.000 |  |  |  | no Gaia ID and no DR4 source in the cone |
| G 19-15 AB | 84.600 |  |  |  | no Gaia ID and no DR4 source in the cone |
| G 139-29 AB | 79.769 | 79.331 | 0.741 | gaiadr4_gaia_source | not adopted: DR4 error 0.741 > census 0.026 mas |
| LP 864-14 AB | 55.391 |  |  |  | no Gaia ID and no DR4 source in the cone |
| CD-51 10924 AB | 62.606 | 62.601 | 0.012 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| alpha Oph AB | 67.130 |  |  |  | no Gaia ID and no DR4 source in the cone |
| 26 Dra AB | 69.974 | 70.870 | 0.094 | gaiadr4_gaia_source | not adopted: DR4 error 0.094 > census 0.051 mas |
| HD 160346 AB | 90.910 |  |  |  | no Gaia ID and no DR4 source in the cone |
| CD-32 13298 | 70.734 | 70.739 | 0.022 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| Wolf 1473 AB | 76.536 | 76.669 | 0.012 | gaiadr4_gaia_source | adopted |
| LP 44-162 AB | 52.119 | 52.256 | 0.040 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| G 154-43 AB | 75.604 | 72.645 | 0.850 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=true, RUWE=70.957954 |
| iota Pav AB | 56.526 | 56.753 | 0.348 | gaiadr4_gaia_source | not adopted: DR4 error 0.348 > census 0.051 mas |
| G 154-52 AB | 68.472 |  |  |  | no probable DR4 match |
| BY Dra AB | 60.620 | 60.470 | 0.021 | gaiadr4_gaia_source | adopted |
| GJ 4074 AB | 53.207 | 52.835 | 0.180 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=true, RUWE=3.3638296 |
| MCC 188 AB | 89.906 | 89.897 | 0.011 | gaiadr4_gaia_source | adopted |
| L 159-126 AB | 60.426 |  |  |  | no Gaia ID and no DR4 source in the cone |
| WISEA J191239.34-501617.9 AB | 50.795 | 50.881 | 0.026 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| Ross 733 AB | 55.186 | 55.240 | 0.014 | gaiadr4_gaia_source | adopted |
| CD-46 12902 AB | 59.278 |  |  |  | no Gaia ID and no DR4 source in the cone |
| HD 181321 AB | 50.286 |  |  |  | no Gaia ID and no DR4 source in the cone |
| delta Aql | 64.410 |  |  |  | no Gaia ID and no DR4 source in the cone |
| 2MASS J19253089+0938235 | 58.912 | 61.221 | 0.767 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=true, RUWE=20.879175 |
| LP 925-8 AB | 66.218 | 65.859 | 0.027 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| EC 19249-7343 AB | 51.687 | 51.413 | 0.153 | gaiadr4_gaia_source | not adopted: DR4 error 0.153 > census 0.092 mas |
| HD 184467 AB | 55.277 | 58.478 | 0.177 | gaiadr4_gaia_source | not adopted: differs from census by 8σ (+5.8 %): needs review |
| Ross 1063 AB | 57.570 | 57.650 | 0.044 | gaiadr4_gaia_source | not adopted: DR4 error 0.044 > census 0.024 mas |
| RX J1935.4+3746 AB | 69.125 | 69.436 | 0.025 | gaiadr4_gaia_source | adopted |
| LP 869-19 AB | 53.582 | 53.518 | 0.027 | gaiadr4_gaia_source | adopted |
| LP 869-26 AB | 67.388 | 67.730 | 0.018 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| G 125-35 AB | 58.800 |  |  |  | no Gaia ID and no DR4 source in the cone |
| UCAC2 18795384 AB | 76.436 |  |  |  | no Gaia ID and no DR4 source in the cone |
| HD 188088 A | 70.701 | 70.712 | 0.067 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| beta Aql B | 73.389 | 73.446 | 0.009 | gaiadr4_gaia_source | adopted |
| LP 754-5 AB | 56.037 | 55.473 | 0.033 | gaiadr4_gaia_source | adopted |
| Wolf 1130 AB | 60.296 | 60.195 | 0.017 | gaiadr4_gaia_source | adopted |
| HD 190771 AB | 52.533 |  |  |  | no probable DR4 match |
| L 565-62 | 68.085 | 68.076 | 0.013 | gaiadr4_gaia_source | adopted |
| WT 682 AB | 53.596 | 53.918 | 0.161 | gaiadr4_gaia_source | not adopted: DR4 error 0.161 > census 0.021 mas |
| HD 191391 AB | 63.207 | 63.085 | 0.033 | gaiadr4_gaia_source | adopted |
| LP 574-21 | 62.140 | 62.182 | 0.010 | gaiadr4_gaia_source | adopted |
| UCAC4 452-113548 AB | 55.989 | 53.743 | 0.034 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| Ross 188 AB | 64.936 | 64.690 | 0.266 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| LEHPM 2-1265 AB | 55.510 |  |  |  | no Gaia ID and no DR4 source in the cone |
| HD 196795 | 59.800 |  |  |  | no Gaia ID and no DR4 source in the cone |
| Wolf 1084 A | 60.962 |  |  |  | no Gaia ID and no DR4 source in the cone |
| LP 575-35 AB | 64.941 | 63.706 | 0.287 | gaiadr4_gaia_source | not adopted: DR4 error 0.287 > census 0.026 mas |
| HD 352860 AB | 50.804 | 58.008 | 1.529 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=true, RUWE=70.539314 |
| G 187-8 AB | 52.241 | 52.278 | 0.020 | gaiadr4_gaia_source | adopted |
| Ross 193 A | 61.823 | 62.039 | 0.050 | gaiadr4_gaia_source | not adopted: DR4 error 0.050 > census 0.027 mas |
| BD+40 883 AB | 66.553 | 66.592 | 0.021 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| [MFL2000] J210104.18+030705.1 AB | 53.285 | 55.990 | 0.874 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=true, RUWE=21.090582 |
| WT 766 | 74.907 | 76.769 | 0.727 | gaiadr4_gaia_source | not adopted: DR4 error 0.727 > census 0.040 mas |
| UCAC3 27-74415 AB | 52.210 | 52.290 | 0.042 | gaiadr4_gaia_source | adopted |
| delta Equ AB | 54.090 |  |  |  | no Gaia ID and no DR4 source in the cone |
| HD 202940 AB | 54.029 | 54.054 | 0.077 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| 2MASS J21265916+7617440 AB | 61.149 | 61.274 | 0.398 | gaiadr4_gaia_source | adopted |
| nu Oct AB | 51.517 |  |  |  | no Gaia ID and no DR4 source in the cone |
| HD 206804 AB | 53.680 |  |  |  | no Gaia ID and no DR4 source in the cone |
| delta Cap | 85.941 | 84.916 | 0.115 | gaiadr4_gaia_source | adopted |
| CD-72 1700 AB | 60.776 | 60.226 | 0.096 | gaiadr4_gaia_source | not adopted: DR4 error 0.096 > census 0.069 mas |
| LP 518-58 | 55.500 | 55.831 | 0.055 | gaiadr4_gaia_source | adopted |
| 2MASS J21522609+0937575 AB | 51.300 |  |  |  | no Gaia ID and no DR4 source in the cone |
| CD-51 13128 AB | 67.274 | 67.320 | 0.011 | gaiadr4_gaia_source | adopted |
| LP 930-69 | 55.686 | 51.507 | 0.232 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| Ross 265 AB | 61.790 |  |  |  | no Gaia ID and no DR4 source in the cone |
| UCAC4 226-198878 AB | 56.561 | 56.362 | 0.123 | gaiadr4_gaia_source | adopted |
| iota Peg | 84.005 | 86.355 | 0.118 | gaiadr4_gaia_source | adopted |
| Wolf 1561 B | 89.734 | 88.246 | 0.388 | gaiadr4_gaia_source | not adopted: DR4 error 0.388 > census 0.135 mas |
| UCAC3 111-489380 AB | 51.503 | 51.126 | 0.155 | gaiadr4_gaia_source | not adopted: DR4 error 0.155 > census 0.088 mas |
| 2MASSW J2224438-015852 AB | 86.151 | 85.632 | 0.235 | gaiadr4_gaia_source | adopted |
| 53 Aqr AB | 51.508 |  |  |  | no Gaia ID and no DR4 source in the cone |
| LEHPM 4771 AB | 64.358 | 61.453 | 0.929 | gaiadr4_gaia_source | not adopted: DR4 error 0.929 > census 0.389 mas |
| HD 214100 AB | 60.384 | 60.364 | 0.053 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| L 119-21 AB | 76.330 |  |  |  | no Gaia ID and no DR4 source in the cone |
| EGGR 283 AB | 50.186 | 51.009 | 0.144 | gaiadr4_gaia_source | not adopted: DR4 error 0.144 > census 0.038 mas |
| DENIS-P J225210.73-173013.4 AB | 60.579 | 62.206 | 1.222 | gaiadr4_gaia_source | not adopted: DR4 error 1.222 > census 0.594 mas |
| 2MASS J22551861-5713056 AB | 58.520 | 62.054 | 0.577 | gaiadr4_gaia_source | not adopted: DR4 error 0.577 > census 0.533 mas |
| HD 217486 AB | 55.721 |  |  |  | no Gaia ID and no DR4 source in the cone |
| HD 217580 AB | 61.834 | 54.463 | 0.020 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| L 358-24 AB | 67.359 |  |  |  | no Gaia ID and no DR4 source in the cone |
| G 190-17 AB | 58.020 | 58.350 | 0.142 | gaiadr4_gaia_source | adopted |
| G 67-53 AB | 60.771 | 55.271 | 0.021 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| G 190-27 | 66.433 | 65.448 | 0.349 | gaiadr4_gaia_source | adopted |
| G 273-59 AB | 62.868 | 62.782 | 0.047 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| gamma Cep AB | 72.517 | 72.862 | 0.085 | gaiadr4_gaia_source | adopted |
| BD+82 733 AB | 50.513 | 47.079 | 0.625 | gaiadr4_gaia_source | not adopted: differs from census by 5σ (-6.8 %): needs review |
| G 273-130 AB | 79.970 |  |  |  | no Gaia ID and no DR4 source in the cone |
| HD 223778 A | 91.814 | 91.874 | 0.009 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=blank, RUWE=None |
| BD-06 6318 AB | 55.920 | 55.754 | 0.117 | gaiadr4_gaia_source | not adopted: DR4 error 0.117 > census 0.044 mas |
| LP 704-15 | 50.424 | 50.008 | 0.063 | gaiadr4_gaia_source | not adopted: DR4 error 0.063 > census 0.054 mas |
| Wolf 1051 AB | 59.094 | 59.333 | 0.127 | gaiadr4_gaia_source | not adopted: unreliable_astrometry=true, RUWE=9.096049 |
| BD+45 4378 AB | 58.407 |  |  |  | no Gaia ID and no DR4 source in the cone |
| L 433-153 AB | 58.267 |  |  |  | no Gaia ID and no DR4 source in the cone |

## DR4 radial velocities not adopted (review these)

| object | kept RV | ± | DR4 RV | ± | reason |
|---|---|---|---|---|---|
| L 50-73 |  |  | -59.860 | 14.307 | not adopted: DR4 radial-velocity error 14.3 km/s exceeds 10 |
| 2MASS J01462935-5339325 | 28.150 | 1.080 | 26.604 | 20.568 | not adopted: DR4 radial-velocity error 20.6 km/s exceeds 10 |
| G 159-3 | 4.480 | 0.770 | 1.993 | 22.919 | not adopted: DR4 radial-velocity error 22.9 km/s exceeds 10 |
| LP 941-90 | 35.000 | 0.610 | 33.569 | 19.187 | not adopted: DR4 radial-velocity error 19.2 km/s exceeds 10 |
| LP 412-31 |  |  | -21.340 | 11.071 | not adopted: DR4 radial-velocity error 11.1 km/s exceeds 10 |
| UPM J0409-4435 |  |  | 14.269 | 46.107 | not adopted: DR4 radial-velocity error 46.1 km/s exceeds 10 |
| G 82-33 | -9.280 | 1.180 | -17.013 | 0.469 | not adopted: differs from the census value -9.28 km/s by -7.7 km/s (6σ): needs review |
| UCAC4 776-020002 | 2.160 | 0.480 | 1.329 | 18.029 | not adopted: DR4 radial-velocity error 18.0 km/s exceeds 10 |
| UCAC4 211-005570 | 17.330 | 1.030 | 17.913 | 41.147 | not adopted: DR4 radial-velocity error 41.1 km/s exceeds 10 |
| G 96-29 B "Capella L" |  |  | 27.330 | 39.131 | not adopted: DR4 radial-velocity error 39.1 km/s exceeds 10 |
| beta Pic | 16.840 | 0.340 | 20.867 | 0.190 | not adopted: differs from the census value +16.84 km/s by +4.0 km/s (10σ): needs review |
| SCR J0821-6703 |  |  | -612.667 | 10.264 | not adopted: DR4 radial-velocity error 10.3 km/s exceeds 10 |
| SCR J1118-4721 |  |  | -339.284 | 11.219 | not adopted: DR4 radial-velocity error 11.2 km/s exceeds 10 |
| 1RXS J121408.0-234516 A |  |  | -3.449 | 71.553 | not adopted: DR4 radial-velocity error 71.6 km/s exceeds 10 |
| G 177-25 | -11.920 | 0.480 | -13.030 | 23.185 | not adopted: DR4 radial-velocity error 23.2 km/s exceeds 10 |
| Ross 486 B | -39.960 | 0.470 | -39.827 | 40.685 | not adopted: DR4 radial-velocity error 40.7 km/s exceeds 10 |
| LSPM J1341+0500 |  |  | -103.201 | 16.471 | not adopted: DR4 radial-velocity error 16.5 km/s exceeds 10 |
| Wolf 1494 | -0.300 | 0.910 | -1.299 | 30.796 | not adopted: DR4 radial-velocity error 30.8 km/s exceeds 10 |
| FBS 1415+456 | 4.150 | 1.000 | 2.752 | 24.248 | not adopted: DR4 radial-velocity error 24.2 km/s exceeds 10 |
| G 180-60 |  |  | -21.633 | 24.658 | not adopted: DR4 radial-velocity error 24.7 km/s exceeds 10 |
| G 138-38 |  |  | 2.048 | 12.563 | not adopted: DR4 radial-velocity error 12.6 km/s exceeds 10 |
| EGGR 258 |  |  | 168.499 | 10.649 | not adopted: DR4 radial-velocity error 10.6 km/s exceeds 10 |
| Ross 867 | -34.490 | 0.470 | -35.999 | 21.242 | not adopted: DR4 radial-velocity error 21.2 km/s exceeds 10 |
| UCAC3 152-281176 | -23.680 | 1.170 | -22.952 | 51.785 | not adopted: DR4 radial-velocity error 51.8 km/s exceeds 10 |
| G 185-23 | -34.830 | 0.480 | -35.850 | 19.663 | not adopted: DR4 radial-velocity error 19.7 km/s exceeds 10 |
| beta Aql B |  |  | -36.077 | 16.949 | not adopted: DR4 radial-velocity error 16.9 km/s exceeds 10 |
| G 125-55 | -44.020 | 0.400 | -44.727 | 12.695 | not adopted: DR4 radial-velocity error 12.7 km/s exceeds 10 |
| LP 756-3 | -34.270 | 0.810 | -34.912 | 48.023 | not adopted: DR4 radial-velocity error 48.0 km/s exceeds 10 |
| SCR J2230-7513 |  |  | 156.022 | 12.931 | not adopted: DR4 radial-velocity error 12.9 km/s exceeds 10 |
| L 167-14 | 10.910 | 0.310 | 9.960 | 10.436 | not adopted: DR4 radial-velocity error 10.4 km/s exceeds 10 |

## No DR4 solution: 1055

Expected for stars too bright for Gaia's standard processing, close companions Gaia does not resolve, and brown dwarfs too faint for Gaia.

| object | type | Kirkpatrick plx | reason | follows |
|---|---|---|---|---|
| SDSS J000013.54+255418.6 | T5 | 70.800 | no probable DR4 match |  |
| HD 224953 B |  | 58.975 | no probable DR4 match |  |
| 85 Peg A |  | 81.179 | no Gaia ID and no DR4 source in the cone |  |
| 85 Peg Ba |  | 81.179 | no Gaia ID and no DR4 source in the cone |  |
| 85 Peg Bb |  | 81.179 | no Gaia ID and no DR4 source in the cone |  |
| LP 362-29 B | L5 | 82.347 | no Gaia ID and no DR4 source in the cone |  |
| LP 362-29 C | L5 | 82.347 | no Gaia ID and no DR4 source in the cone |  |
| HD 38 A | K6 V | 86.800 | no probable DR4 match |  |
| HD 38 B | M0.5 V | 86.821 | no probable DR4 match |  |
| HAT 122-01032 A | M3.5 | 53.623 | no Gaia ID and no DR4 source in the cone | HAT 122-01032 AB |
| HAT 122-01032 B | M3.5 | 53.623 | no Gaia ID and no DR4 source in the cone | HAT 122-01032 AB |
| G 131-26 A |  | 55.255 | no Gaia ID and no DR4 source in the cone |  |
| G 131-26 B |  | 55.255 | no Gaia ID and no DR4 source in the cone |  |
| LP 988-129 A |  | 60.889 | no Gaia ID and no DR4 source in the cone |  |
| LP 988-129 B |  | 60.889 | no Gaia ID and no DR4 source in the cone |  |
| WISE J001505.87-461517.6 | T8 | 75.200 | no Gaia ID and no DR4 source in the cone |  |
| BPS CS 31060-0015 A |  | 56.096 | no Gaia ID and no DR4 source in the cone | BPS CS 31060-0015 AB |
| BPS CS 31060-0015 B |  | 56.096 | no Gaia ID and no DR4 source in the cone | BPS CS 31060-0015 AB |
| G 32-6 A |  | 65.049 | no Gaia ID and no DR4 source in the cone | G 32-6 AB |
| G 32-6 B |  | 65.049 | no Gaia ID and no DR4 source in the cone | G 32-6 AB |
| CWISE J002727.44-012101.7 | T9 | 54.200 | no Gaia ID and no DR4 source in the cone |  |
| LP 349-25 A |  | 70.781 | no Gaia ID and no DR4 source in the cone |  |
| LP 349-25 B |  | 70.781 | no Gaia ID and no DR4 source in the cone |  |
| G 172-1 A |  | 74.207 | no Gaia ID and no DR4 source in the cone |  |
| G 172-1 B |  | 74.207 | no Gaia ID and no DR4 source in the cone |  |
| LP 12-382 | M6 | 76.400 | no Gaia ID and no DR4 source in the cone |  |
| WISE J003110.04+574936.3 A |  | 71.000 | no Gaia ID and no DR4 source in the cone |  |
| WISE J003110.04+574936.3 B |  | 71.000 | no Gaia ID and no DR4 source in the cone |  |
| WISE J003231.09-494651.4 | T8.5 | 60.800 | no Gaia ID and no DR4 source in the cone |  |
| GR* 50 A |  | 52.853 | no Gaia ID and no DR4 source in the cone |  |
| GR* 50 C |  | 52.853 | no Gaia ID and no DR4 source in the cone |  |
| GR* 50 B |  | 52.853 | no Gaia ID and no DR4 source in the cone |  |
| ULAS J003402.77-005206.7 | T8.5 | 68.700 | no Gaia ID and no DR4 source in the cone |  |
| HD 3443 B | K1 V | 64.930 | DR4 source 2347260998054572032 already matched to HD 3443 A | HD 3443 A |
| WISE J003829.05+275852.1 | T9 | 88.200 | no Gaia ID and no DR4 source in the cone |  |
| 54 Psc B | T8 | 89.789 | no Gaia ID and no DR4 source in the cone |  |
| WISE J004024.88+090054.8 | T7 | 69.800 | no Gaia ID and no DR4 source in the cone |  |
| CWISE J004143.77-401929.9 | T8 pec | 76.700 | no Gaia ID and no DR4 source in the cone |  |
| WISE J004542.56+361139.1 | T5 | 57.000 | no Gaia ID and no DR4 source in the cone |  |
| HD 4391 A |  | 66.451 | no Gaia ID and no DR4 source in the cone | HD 4391AB |
| HD 4391 B |  | 66.451 | no Gaia ID and no DR4 source in the cone | HD 4391AB |
| WISEP J004701.06+680352.1 | L7 (gamma?) | 82.300 | no Gaia ID and no DR4 source in the cone |  |
| HD 4747 A | G9 V | 53.053 | no Gaia ID and no DR4 source in the cone |  |
| HD 4747 B |  | 53.053 | no Gaia ID and no DR4 source in the cone |  |
| WISEPC J004928.48+044100.1 | L9 | 62.600 | no Gaia ID and no DR4 source in the cone |  |
| 2MASS J00501994-3322402 | T7 | 94.600 | no Gaia ID and no DR4 source in the cone |  |
| FT Psc A |  | 66.726 | no Gaia ID and no DR4 source in the cone | FT Psc AB |
| FT Psc B |  | 66.726 | no Gaia ID and no DR4 source in the cone | FT Psc AB |
| CD-28 302 A |  | 83.297 | no Gaia ID and no DR4 source in the cone |  |
| CD-28 302 B |  | 83.297 | no Gaia ID and no DR4 source in the cone |  |
| G 33-35 A | M1.5 | 62.765 | no probable DR4 match |  |
| CWISEP J010527.69-783419.3 |  | 87.200 | no Gaia ID and no DR4 source in the cone |  |
| G 69-47 A |  | 79.254 | no Gaia ID and no DR4 source in the cone |  |
| G 69-47 B |  | 79.254 | no Gaia ID and no DR4 source in the cone |  |
| SDSSp J010752.33+004156.1 | L8 | 64.130 | no Gaia ID and no DR4 source in the cone |  |
| WISE J011154.36-505343.2 | T1.5 | 57.300 | no Gaia ID and no DR4 source in the cone |  |
| G 70-43 A |  | 64.672 | no Gaia ID and no DR4 source in the cone |  |
| G 70-43 B |  | 64.672 | no Gaia ID and no DR4 source in the cone |  |
| G 34-23 A |  | 85.600 | no Gaia ID and no DR4 source in the cone |  |
| G 34-23 B |  | 85.600 | no Gaia ID and no DR4 source in the cone |  |
| G 70-55 B |  | 65.516 | no Gaia ID and no DR4 source in the cone |  |
| LP 991-16 A |  | 54.198 | no Gaia ID and no DR4 source in the cone |  |
| LP 991-16 B |  | 54.198 | no Gaia ID and no DR4 source in the cone |  |
| Wolf 66 A |  | 54.564 | no Gaia ID and no DR4 source in the cone |  |
| Wolf 66 B |  | 54.564 | no Gaia ID and no DR4 source in the cone |  |
| UCAC4 376-001648 A |  | 74.896 | no Gaia ID and no DR4 source in the cone |  |
| UCAC4 376-001648 B |  | 74.896 | no Gaia ID and no DR4 source in the cone |  |
| CD-22 526 | M1.5 V (k) | 53.673 | no probable DR4 match |  |
| CFBDS J013302.27+023128.4 | T8.5 | 53.100 | no Gaia ID and no DR4 source in the cone |  |
| LAWD 10 A |  | 79.243 | no Gaia ID and no DR4 source in the cone | LAWD 10 AB |
| LAWD 10 B |  | 79.243 | no Gaia ID and no DR4 source in the cone | LAWD 10 AB |
| HD 10307 A |  | 68.024 | no Gaia ID and no DR4 source in the cone |  |
| HD 10307 B |  | 68.024 | no Gaia ID and no DR4 source in the cone |  |
| WISE J014656.66+423410.0 A | T9 | 51.700 | no Gaia ID and no DR4 source in the cone |  |
| WISE J014656.66+423410.0 B | Y0 | 51.700 | no Gaia ID and no DR4 source in the cone |  |
| LP 294-92 A |  | 64.088 | no Gaia ID and no DR4 source in the cone | L 294-92 AB |
| LP 294-92 B |  | 64.088 | no Gaia ID and no DR4 source in the cone | L 294-92 AB |
| WISEPC J014807.25-720258.7 | T9.5 | 91.700 | no Gaia ID and no DR4 source in the cone |  |
| alpha Tri A |  | 51.500 | no Gaia ID and no DR4 source in the cone |  |
| alpha Tri B |  | 51.500 | no Gaia ID and no DR4 source in the cone |  |
| L 88-43 A |  | 58.829 | no Gaia ID and no DR4 source in the cone |  |
| L 88-43 B |  | 58.829 | no Gaia ID and no DR4 source in the cone |  |
| beta Ari A |  | 55.600 | no Gaia ID and no DR4 source in the cone |  |
| beta Ari B |  | 55.600 | no Gaia ID and no DR4 source in the cone |  |
| chi Eri A |  | 56.851 | no Gaia ID and no DR4 source in the cone |  |
| chi Eri B |  | 56.851 | no Gaia ID and no DR4 source in the cone |  |
| G 245-40 A |  | 84.394 | no Gaia ID and no DR4 source in the cone |  |
| G 245-40 B |  | 84.394 | no Gaia ID and no DR4 source in the cone |  |
| PM J02024+1034 A |  | 69.635 | no Gaia ID and no DR4 source in the cone |  |
| PM J02024+1034 B |  | 69.635 | no Gaia ID and no DR4 source in the cone |  |
| DENIS-P J0205.4-1159 A |  | 53.670 | no Gaia ID and no DR4 source in the cone |  |
| DENIS-P J0205.4-1159 B |  | 53.670 | no Gaia ID and no DR4 source in the cone |  |
| DENIS-P J0205.4-1159 [C] |  | 53.670 | no Gaia ID and no DR4 source in the cone |  |
| WISEPA J020625.26+264023.6 | L9 pec (red) | 52.100 | no Gaia ID and no DR4 source in the cone |  |
| G 134-1 A |  | 51.471 | no Gaia ID and no DR4 source in the cone |  |
| G 134-1 B |  | 51.471 | no Gaia ID and no DR4 source in the cone |  |
| HD 13445A | K1 V | 92.925 | no probable DR4 match |  |
| HD 13445B | DQ | 92.616 | no probable DR4 match |  |
| LP 649-66 | DA | 59.757 | no probable DR4 match |  |
| PM J02133+3648 A |  | 70.018 | no Gaia ID and no DR4 source in the cone |  |
| PM J02133+3648 B |  | 70.018 | no Gaia ID and no DR4 source in the cone |  |
| 2MASSW J0213198+364837 | T3 | 70.018 | no Gaia ID and no DR4 source in the cone |  |
| LP 649-72 | M5.5 V | 80.055 | no probable DR4 match |  |
| HD 13579 | K2 | 53.841 | no probable DR4 match |  |
| CWISER J021550.96+674017.2 |  | 53.841 | no Gaia ID and no DR4 source in the cone |  |
| delta Tri A |  | 91.650 | no Gaia ID and no DR4 source in the cone | delta Tri AB |
| delta Tri B |  | 91.650 | no Gaia ID and no DR4 source in the cone | delta Tri AB |
| Ross 19 B |  | 57.328 | no Gaia ID and no DR4 source in the cone | Ross 19 A |
| L 440-30 A |  | 65.585 | no Gaia ID and no DR4 source in the cone |  |
| L 440-30 B |  | 65.585 | no Gaia ID and no DR4 source in the cone |  |
| WISEPC J022322.39-293258.1 | T7.5 | 80.700 | no Gaia ID and no DR4 source in the cone |  |
| WISEPA J022623.98-021142.8 A |  | 51.100 | no Gaia ID and no DR4 source in the cone |  |
| WISEPA J022623.98-021142.8 B |  | 51.100 | no Gaia ID and no DR4 source in the cone |  |
| LP 770-20 A |  | 51.874 | no Gaia ID and no DR4 source in the cone |  |
| LP 770-20 B |  | 51.874 | no Gaia ID and no DR4 source in the cone |  |
| HD 15285 A |  | 58.330 | no Gaia ID and no DR4 source in the cone |  |
| HD 15285 B |  | 58.330 | no Gaia ID and no DR4 source in the cone |  |
| HD 15468 A |  | 51.606 | no Gaia ID and no DR4 source in the cone |  |
| HD 15468 B |  | 51.606 | no Gaia ID and no DR4 source in the cone |  |
| L 225-57 A |  | 50.086 | no Gaia ID and no DR4 source in the cone |  |
| L 225-57 B |  | 50.086 | no Gaia ID and no DR4 source in the cone |  |
| CC Eri A |  | 86.612 | no Gaia ID and no DR4 source in the cone | CC Eri AB |
| CC Eri B |  | 86.612 | no Gaia ID and no DR4 source in the cone | CC Eri AB |
| CD-58 538 A |  | 59.370 | no Gaia ID and no DR4 source in the cone |  |
| CD-58 538 B |  | 59.370 | no Gaia ID and no DR4 source in the cone |  |
| WISE J024124.73-365328.0 | T7 | 53.100 | no Gaia ID and no DR4 source in the cone |  |
| 2MASSI J0243137-245329 | T5.5 | 93.620 | no Gaia ID and no DR4 source in the cone |  |
| HD 16909 A |  | 53.558 | no Gaia ID and no DR4 source in the cone |  |
| HD 16909 B |  | 53.558 | no Gaia ID and no DR4 source in the cone |  |
| LP 993-116 A |  | 84.120 | no Gaia ID and no DR4 source in the cone |  |
| LP 993-116 B |  | 84.120 | no Gaia ID and no DR4 source in the cone |  |
| HD 17230 A | K6 V | 61.891 | no Gaia ID and no DR4 source in the cone |  |
| WISE J024714.52+372523.5 | T8 | 64.800 | no Gaia ID and no DR4 source in the cone |  |
| WISEA J030237.53-581740.3 | Y0: | 59.900 | no Gaia ID and no DR4 source in the cone |  |
| WISE J030449.03-270508.3 | Y0 pec | 73.100 | no Gaia ID and no DR4 source in the cone |  |
| CD-28 1030 A |  | 51.009 | no Gaia ID and no DR4 source in the cone | CD-28 1030 AB |
| CD-28 1030 B |  | 51.009 | no Gaia ID and no DR4 source in the cone | CD-28 1030 AB |
| LEHPM 3115 | M4.5e | 57.500 | no Gaia ID and no DR4 source in the cone |  |
| WISEA J030919.70-501614.2 A | T7 | 62.200 | no Gaia ID and no DR4 source in the cone |  |
| WISEA J030919.70-501614.2 [B] |  | 62.200 | no Gaia ID and no DR4 source in the cone |  |
| MCC 99A |  | 58.123 | no Gaia ID and no DR4 source in the cone | MCC 99 AB |
| MCC 99B |  | 58.123 | no Gaia ID and no DR4 source in the cone | MCC 99 AB |
| alpha For Ba |  | 71.009 | no Gaia ID and no DR4 source in the cone |  |
| alpha For Bb |  | 71.009 | no Gaia ID and no DR4 source in the cone |  |
| LP 831-45 A |  | 62.901 | no Gaia ID and no DR4 source in the cone | LP 831-45 AB |
| LP 831-45 B |  | 62.901 | no Gaia ID and no DR4 source in the cone | LP 831-45 AB |
| WISE J031624.35+430709.1 | T8 | 74.700 | no Gaia ID and no DR4 source in the cone |  |
| G 78-28 A |  | 53.112 | no Gaia ID and no DR4 source in the cone |  |
| G 78-28 B |  | 53.112 | no Gaia ID and no DR4 source in the cone |  |
| CWISEP J032109.59+693204.5 |  | 68.500 | no Gaia ID and no DR4 source in the cone |  |
| WISE J032301.86+562558.0 | L7 | 51.900 | no Gaia ID and no DR4 source in the cone |  |
| WISEA J032309.12-590751.0 | T7 | 72.100 | no Gaia ID and no DR4 source in the cone |  |
| HD 21175 A |  | 56.557 | no probable DR4 match |  |
| WISEPC J032337.53-602554.9 | T8.5 | 71.700 | no Gaia ID and no DR4 source in the cone |  |
| WISE J032517.69-385454.1 | T9 | 60.200 | no Gaia ID and no DR4 source in the cone |  |
| WISE J032547.72+083118.2 | T7 | 76.300 | no Gaia ID and no DR4 source in the cone |  |
| HD 21531 A |  | 80.040 | no Gaia ID and no DR4 source in the cone |  |
| HD 21531 B |  | 80.040 | no Gaia ID and no DR4 source in the cone |  |
| PSO J052.7214-03.8409 | L9: | 59.200 | no Gaia ID and no DR4 source in the cone |  |
| WISE J033515.01+431045.1 | T9 | 84.800 | no Gaia ID and no DR4 source in the cone |  |
| G 221-24 A |  | 55.825 | no Gaia ID and no DR4 source in the cone | HD 23189 |
| G 221-24 B |  | 55.825 | no Gaia ID and no DR4 source in the cone | HD 23189 |
| 2MASSI J0354200-143738 A |  | 56.205 | no Gaia ID and no DR4 source in the cone |  |
| 2MASSI J0354200-143738 B |  | 56.205 | no Gaia ID and no DR4 source in the cone |  |
| UGPS J03553200+4743588 |  | 66.400 | no Gaia ID and no DR4 source in the cone |  |
| HD 24916 B |  | 65.492 | no Gaia ID and no DR4 source in the cone | HD 24916 BC |
| HD 24916 C |  | 65.492 | no Gaia ID and no DR4 source in the cone | HD 24916 BC |
| WISE J035934.06-540154.6 | Y0 | 73.600 | no Gaia ID and no DR4 source in the cone |  |
| 2MASS J04070885+1514565 | T5.5 | 57.010 | no Gaia ID and no DR4 source in the cone |  |
| HD 281621 A |  | 71.822 | no Gaia ID and no DR4 source in the cone | HD 281621 AB |
| HD 281621 B |  | 71.822 | no Gaia ID and no DR4 source in the cone | HD 281621 AB |
| Ross 28 A |  | 75.607 | no Gaia ID and no DR4 source in the cone |  |
| Ross 28 B |  | 75.607 | no Gaia ID and no DR4 source in the cone |  |
| WISE J041358.14-475039.3 | T9 | 50.700 | no Gaia ID and no DR4 source in the cone |  |
| 2MASS J04173459-4834391 A |  | 60.188 | no Gaia ID and no DR4 source in the cone |  |
| 2MASS J04173459-4834391 B |  | 60.188 | no Gaia ID and no DR4 source in the cone |  |
| SDSSp J042348.57-041403.5 A | L6.5: | 70.150 | no Gaia ID and no DR4 source in the cone |  |
| SDSSp J042348.57-041403.5 B | T2 | 70.150 | no Gaia ID and no DR4 source in the cone |  |
| 2MASS J04291842-3123568 A |  | 58.794 | no Gaia ID and no DR4 source in the cone |  |
| 2MASS J04291842-3123568 B |  | 58.794 | no Gaia ID and no DR4 source in the cone |  |
| WISE J043052.92+463331.6 | T8 | 96.100 | no Gaia ID and no DR4 source in the cone |  |
| L 375-2 A |  | 50.340 | no Gaia ID and no DR4 source in the cone | L 375-2 AB |
| L 375-2 B |  | 50.340 | no Gaia ID and no DR4 source in the cone | L 375-2 AB |
| LP 775-31 Aa |  | 95.673 | no Gaia ID and no DR4 source in the cone |  |
| LP 775-31 Ab |  | 95.673 | no Gaia ID and no DR4 source in the cone |  |
| LP 775-31 B |  | 95.673 | no Gaia ID and no DR4 source in the cone |  |
| HD 283750 Aa |  | 57.487 | no Gaia ID and no DR4 source in the cone |  |
| HD 283750 Ab |  | 57.487 | no Gaia ID and no DR4 source in the cone |  |
| CD-28 1745 A | M1 | 63.814 | no probable DR4 match |  |
| CD-28 1745 Ba |  | 63.900 | no Gaia ID and no DR4 source in the cone | CD-28 1745 B |
| CD-28 1745 Bb |  | 63.900 | no Gaia ID and no DR4 source in the cone | CD-28 1745 B |
| RX J0448.7+1003 A |  | 57.896 | no Gaia ID and no DR4 source in the cone |  |
| RX J0448.7+1003 B |  | 57.896 | no Gaia ID and no DR4 source in the cone |  |
| WISEPA J044853.29-193548.5 | T5 pec | 57.600 | no Gaia ID and no DR4 source in the cone |  |
| LP 716-10 A |  | 59.113 | no Gaia ID and no DR4 source in the cone |  |
| LP 716-10 B |  | 59.113 | no Gaia ID and no DR4 source in the cone |  |
| CD-56 1032 A | M3 V | 90.168 | no probable DR4 match |  |
| CD-56 1032 B | M4 V | 90.147 | no probable DR4 match |  |
| WISEPA J050003.05-122343.2 | T8 | 84.600 | no Gaia ID and no DR4 source in the cone |  |
| 2MASS J05011802+2237015 | M6 | 69.888 | no probable DR4 match |  |
| BD+52 911 A |  | 72.173 | no probable DR4 match |  |
| BD-21 1074 A | M1.5 Ve | 50.434 | no probable DR4 match |  |
| PSO J076.7092+52.6087 | T4.5 | 61.300 | no Gaia ID and no DR4 source in the cone |  |
| Wolf 230 A |  | 86.099 | no Gaia ID and no DR4 source in the cone |  |
| Wolf 230 C |  | 86.099 | no Gaia ID and no DR4 source in the cone |  |
| Wolf 230 B |  | 86.099 | no Gaia ID and no DR4 source in the cone |  |
| G 248-32 A |  | 66.200 | no Gaia ID and no DR4 source in the cone |  |
| G 248-32 B |  | 66.200 | no Gaia ID and no DR4 source in the cone |  |
| 2MASS J05103524-4208146 | T5 | 51.390 | no Gaia ID and no DR4 source in the cone |  |
| WISEPA J051317.28+060814.7 | T6.5 | 70.800 | no Gaia ID and no DR4 source in the cone |  |
| alpha Aur Aa | G1 III | 76.200 | no Gaia ID and no DR4 source in the cone |  |
| alpha Aur Ab | K0 III | 76.200 | no Gaia ID and no DR4 source in the cone |  |
| G 96-29 A "Capella H" | M1.5 | 74.952 | no probable DR4 match |  |
| CD-35 2213 A |  | 85.452 | no Gaia ID and no DR4 source in the cone | CD-35 2213 AB |
| CD-35 2213 B |  | 85.452 | no Gaia ID and no DR4 source in the cone | CD-35 2213 AB |
| HD 34673 A | K3 V | 63.644 | no probable DR4 match |  |
| HD 35112 A |  | 50.517 | no Gaia ID and no DR4 source in the cone |  |
| HD 35112 B |  | 50.517 | no Gaia ID and no DR4 source in the cone |  |
| CD-42 1943 A |  | 50.341 | no probable DR4 match |  |
| AB Dor A |  | 67.333 | no Gaia ID and no DR4 source in the cone |  |
| AB Dor Ca |  | 67.333 | no Gaia ID and no DR4 source in the cone |  |
| AB Dor Cb |  | 67.333 | no Gaia ID and no DR4 source in the cone |  |
| AB Dor Ba |  | 66.992 | no Gaia ID and no DR4 source in the cone |  |
| AB Dor Bb |  | 66.992 | no Gaia ID and no DR4 source in the cone |  |
| Ross 42 A |  | 77.136 | no Gaia ID and no DR4 source in the cone |  |
| Ross 42 B |  | 77.136 | no Gaia ID and no DR4 source in the cone |  |
| G 96-45 A | M3 V | 65.437 | no Gaia ID and no DR4 source in the cone |  |
| G 96-45 B | M4.5 V | 65.437 | no Gaia ID and no DR4 source in the cone |  |
| SCR J0533-4257 A |  | 95.932 | no Gaia ID and no DR4 source in the cone | SCR J0533-4257 AB |
| SCR J0533-4257 B |  | 95.932 | no Gaia ID and no DR4 source in the cone | SCR J0533-4257 AB |
| V371 Ori A |  | 63.360 | no Gaia ID and no DR4 source in the cone | V371 Ori AB |
| V371 Ori B |  | 63.360 | no Gaia ID and no DR4 source in the cone | V371 Ori AB |
| WISE J053516.80-750024.9 | >=Y1: | 68.700 | no Gaia ID and no DR4 source in the cone |  |
| V2689 Ori Aa |  | 87.530 | no Gaia ID and no DR4 source in the cone | V2689 Ori |
| V2689 Ori Ab |  | 87.530 | no Gaia ID and no DR4 source in the cone | V2689 Ori |
| CWISEP J053644.82-305539.3 |  | 78.100 | no Gaia ID and no DR4 source in the cone |  |
| CWISE J054025.89-180240.3 | T5 | 59.200 | no Gaia ID and no DR4 source in the cone |  |
| WISE J054047.00+483232.4 | T8.5 | 69.400 | no Gaia ID and no DR4 source in the cone |  |
| WISEPA J054231.26-162829.1 | T6.5 | 63.260 | no Gaia ID and no DR4 source in the cone |  |
| BD+62 780 | M0 | 74.119 | no probable DR4 match |  |
| WISE J054601.19-095947.5 | T5 | 50.400 | no Gaia ID and no DR4 source in the cone |  |
| LSPM J0553+2507 A |  | 58.055 | no Gaia ID and no DR4 source in the cone | LSPM J0553+2507 AB |
| LSPM J0553+2507 B |  | 58.055 | no Gaia ID and no DR4 source in the cone | LSPM J0553+2507 AB |
| Ross 59 A |  | 52.891 | no Gaia ID and no DR4 source in the cone |  |
| Ross 59 B |  | 52.891 | no Gaia ID and no DR4 source in the cone |  |
| G 100-50 A |  | 60.706 | no Gaia ID and no DR4 source in the cone |  |
| G 100-50 B |  | 60.706 | no Gaia ID and no DR4 source in the cone |  |
| HD 40887 A |  | 54.027 | no Gaia ID and no DR4 source in the cone |  |
| HD 40887 B |  | 54.027 | no Gaia ID and no DR4 source in the cone |  |
| HD 40887 C |  | 54.038 | no Gaia ID and no DR4 source in the cone |  |
| HD 40887 E |  | 54.038 | no Gaia ID and no DR4 source in the cone |  |
| 2MASS J06020638+4043588 | T4.5 | 76.400 | no Gaia ID and no DR4 source in the cone |  |
| G 249-36 A | M4.5 V | 61.426 | no Gaia ID and no DR4 source in the cone | G 249-36 AB |
| G 249-36 B | wd | 61.426 | no Gaia ID and no DR4 source in the cone | G 249-36 AB |
| BD+10 1032 A | M3 | 91.650 | no Gaia ID and no DR4 source in the cone |  |
| BD+10 1032 B | M4 | 91.650 | no Gaia ID and no DR4 source in the cone |  |
| HD 43162 Ba |  | 59.377 | no Gaia ID and no DR4 source in the cone |  |
| HD 43162 Bb |  | 59.377 | no Gaia ID and no DR4 source in the cone |  |
| WISEPA J061407.49+391236.4 A |  | 53.700 | no Gaia ID and no DR4 source in the cone |  |
| WISEPA J061407.49+391236.4 B |  | 53.700 | no Gaia ID and no DR4 source in the cone |  |
| WISE J061437.73+095135.0 | T7 | 64.900 | no Gaia ID and no DR4 source in the cone |  |
| WISEA J061557.21+152626.1 | T8.5 | 52.800 | no Gaia ID and no DR4 source in the cone |  |
| HD 43587 Aa |  | 51.617 | no Gaia ID and no DR4 source in the cone | HD 43587 A |
| HD 43587 Ab |  | 51.617 | no Gaia ID and no DR4 source in the cone | HD 43587 A |
| HD 43587 Ea |  | 52.139 | no Gaia ID and no DR4 source in the cone | HD 43587 E |
| HD 43587 Eb |  | 52.139 | no Gaia ID and no DR4 source in the cone | HD 43587 E |
| WISEPA J062309.94-045624.6 | T8 | 86.500 | no Gaia ID and no DR4 source in the cone |  |
| HD 45088 Aa |  | 68.414 | no Gaia ID and no DR4 source in the cone |  |
| HD 45088 Ab |  | 68.414 | no Gaia ID and no DR4 source in the cone |  |
| WISEPA J062720.07-111428.8 | T6 | 77.020 | no Gaia ID and no DR4 source in the cone |  |
| DENIS J063001.4-184014 A |  | 55.078 | no Gaia ID and no DR4 source in the cone |  |
| DENIS J063001.4-184014 B |  | 55.078 | no Gaia ID and no DR4 source in the cone |  |
| DENIS J063001.4-184014 (C) |  | 55.078 | no Gaia ID and no DR4 source in the cone |  |
| SCR J0631-8811 A |  | 63.310 | no Gaia ID and no DR4 source in the cone |  |
| SCR J0631-8811 B |  | 63.310 | no Gaia ID and no DR4 source in the cone |  |
| CWISEP J063428.10+504925.9 |  | 62.000 | no Gaia ID and no DR4 source in the cone |  |
| 1RXS J063531.2-040314 A |  | 79.164 | no Gaia ID and no DR4 source in the cone |  |
| 1RXS J063531.2-040314 B |  | 79.164 | no Gaia ID and no DR4 source in the cone |  |
| CD-39 2700 A |  | 52.000 | no Gaia ID and no DR4 source in the cone |  |
| CD-39 2700 B |  | 52.000 | no Gaia ID and no DR4 source in the cone |  |
| CD-49 2340 A |  | 66.494 | no probable DR4 match |  |
| WISE J064205.58+410155.5 | extr. red | 62.600 | no Gaia ID and no DR4 source in the cone |  |
| NLTT 16977 A |  | 51.137 | no Gaia ID and no DR4 source in the cone |  |
| NLTT 16977 B |  | 51.137 | no Gaia ID and no DR4 source in the cone |  |
| WISEA J064503.72+524054.1 |  | 53.500 | no Gaia ID and no DR4 source in the cone |  |
| WISEA J064528.39-030247.9 | T6 | 54.100 | no Gaia ID and no DR4 source in the cone |  |
| 2MASS J06453153-6646120 | sdL8 | 53.800 | no Gaia ID and no DR4 source in the cone |  |
| HD 46588 B | L9: | 54.938 | no Gaia ID and no DR4 source in the cone | HD 46588 A |
| WISEA J064750.85-154616.4 A |  | 62.700 | no Gaia ID and no DR4 source in the cone |  |
| WISEA J064750.85-154616.4 B |  | 62.700 | no Gaia ID and no DR4 source in the cone |  |
| PSO J103.0927+41.4601 A |  | 57.600 | no Gaia ID and no DR4 source in the cone |  |
| PSO J103.0927+41.4601 B |  | 57.600 | no Gaia ID and no DR4 source in the cone |  |
| G 250-29 A | M3 V | 91.611 | no Gaia ID and no DR4 source in the cone | G 250-29 AB |
| G 250-29 B | M4 V | 91.611 | no Gaia ID and no DR4 source in the cone | G 250-29 AB |
| WISEPA J065609.60+420531.0 | T2 | 63.000 | no Gaia ID and no DR4 source in the cone |  |
| 2MASS J07003664+3157266 A | L3 | 89.018 | no Gaia ID and no DR4 source in the cone |  |
| 2MASS J07003664+3157266 B |  | 89.018 | no Gaia ID and no DR4 source in the cone |  |
| 2MASS J07003664+3157266 [C] |  | 89.018 | no Gaia ID and no DR4 source in the cone |  |
| WISE J070159.79+632129.2 | T3 | 52.600 | no Gaia ID and no DR4 source in the cone |  |
| SCR J0702-6102 A |  | 57.024 | no Gaia ID and no DR4 source in the cone | SCR J0702-6102 AB |
| SCR J0702-6102 B |  | 57.024 | no Gaia ID and no DR4 source in the cone | SCR J0702-6102 AB |
| HD 53680 A |  | 57.794 | no Gaia ID and no DR4 source in the cone |  |
| HD 53680 B |  | 57.794 | no Gaia ID and no DR4 source in the cone |  |
| Ross 54 A |  | 63.551 | no Gaia ID and no DR4 source in the cone |  |
| Ross 54 B |  | 63.551 | no Gaia ID and no DR4 source in the cone |  |
| L 671-20 A |  | 56.934 | no Gaia ID and no DR4 source in the cone | L 671-20 AB |
| L 671-20 B |  | 56.934 | no Gaia ID and no DR4 source in the cone | L 671-20 AB |
| UCAC4 165-010151 A |  | 58.574 | no Gaia ID and no DR4 source in the cone |  |
| UCAC4 165-010151 B |  | 58.574 | no Gaia ID and no DR4 source in the cone |  |
| LP 206-11 A |  | 74.200 | no Gaia ID and no DR4 source in the cone |  |
| LP 206-11 B |  | 74.200 | no Gaia ID and no DR4 source in the cone |  |
| WISEA J071301.86-585445.2 | T9 | 82.100 | no Gaia ID and no DR4 source in the cone |  |
| G 109-55 A |  | 83.876 | no Gaia ID and no DR4 source in the cone | G 109-55 AB |
| G 109-55 B |  | 83.876 | no Gaia ID and no DR4 source in the cone | G 109-55 AB |
| HD 57095 A |  | 68.520 | no Gaia ID and no DR4 source in the cone |  |
| HD 57095 B |  | 68.520 | no Gaia ID and no DR4 source in the cone |  |
| Ross 987 A |  | 71.323 | no Gaia ID and no DR4 source in the cone | Ross 987 AB |
| Ross 987 B |  | 71.323 | no Gaia ID and no DR4 source in the cone | Ross 987 AB |
| BD+33 1505 A |  | 54.869 | no Gaia ID and no DR4 source in the cone |  |
| BD+33 1505 B |  | 54.869 | no Gaia ID and no DR4 source in the cone |  |
| delta Gem Aa |  | 53.769 | no Gaia ID and no DR4 source in the cone | delta Gem A |
| delta Gem Ab |  | 53.769 | no Gaia ID and no DR4 source in the cone | delta Gem A |
| WISE J072312.44+340313.5 | T9: | 60.800 | no Gaia ID and no DR4 source in the cone |  |
| SCR J0723-8015 A |  | 61.392 | no Gaia ID and no DR4 source in the cone |  |
| SCR J0723-8015 B |  | 61.392 | no Gaia ID and no DR4 source in the cone |  |
| L 744-10 A |  | 73.969 | no Gaia ID and no DR4 source in the cone | L 744-10 AB |
| L 744-10 B |  | 73.969 | no Gaia ID and no DR4 source in the cone | L 744-10 AB |
| CD-29 4446 A |  | 64.140 | no Gaia ID and no DR4 source in the cone |  |
| CD-29 4446 B |  | 64.140 | no Gaia ID and no DR4 source in the cone |  |
| rho Gem A |  | 56.112 | no Gaia ID and no DR4 source in the cone | rho Gem AB |
| rho Gem B |  | 56.112 | no Gaia ID and no DR4 source in the cone | rho Gem AB |
| EGGR 52 A | DA10.0 | 88.723 | no Gaia ID and no DR4 source in the cone | G 107-69 |
| EGGR 52 B | DA10.1 | 88.723 | no Gaia ID and no DR4 source in the cone | G 107-69 |
| VV Lyn Aa |  | 83.379 | no probable DR4 match |  |
| alpha Gem Aa |  | 64.120 | no Gaia ID and no DR4 source in the cone |  |
| alpha Gem Ab |  | 64.120 | no Gaia ID and no DR4 source in the cone |  |
| alpha Gem Ba |  | 64.120 | no Gaia ID and no DR4 source in the cone |  |
| alpha Gem Bb |  | 64.120 | no Gaia ID and no DR4 source in the cone |  |
| YY Gem A (alpha Gem C) |  | 66.311 | no Gaia ID and no DR4 source in the cone | YY Gem AB (alpha Gem CD) |
| YY Gem B (alpha Gem D) |  | 66.311 | no Gaia ID and no DR4 source in the cone | YY Gem AB (alpha Gem CD) |
| WISE J073444.02-715744.0 | Y0 | 74.500 | no Gaia ID and no DR4 source in the cone |  |
| PM J07349+1445 A |  | 61.367 | no Gaia ID and no DR4 source in the cone |  |
| PM J07349+1445 B |  | 61.367 | no Gaia ID and no DR4 source in the cone |  |
| BD-02 2198 A |  | 70.275 | no Gaia ID and no DR4 source in the cone |  |
| BD-02 2198 B |  | 70.275 | no Gaia ID and no DR4 source in the cone |  |
| SDSS J074149.15+235127.5 | T5.5 | 73.200 | no Gaia ID and no DR4 source in the cone |  |
| SDSS J074201.41+205520.5 | T5 | 63.500 | no Gaia ID and no DR4 source in the cone |  |
| WISEPA J074457.15+562821.8 | T8 | 65.300 | no Gaia ID and no DR4 source in the cone |  |
| beta Gem | K0 III | 96.540 | no Gaia ID and no DR4 source in the cone |  |
| 171 Pup Aa |  | 65.454 | no Gaia ID and no DR4 source in the cone |  |
| 171 Pup Ab |  | 65.454 | no Gaia ID and no DR4 source in the cone |  |
| 2MASSI J0746425+200032 A | L0 | 81.900 | no Gaia ID and no DR4 source in the cone |  |
| 2MASSI J0746425+200032 B | L1.5 | 81.900 | no Gaia ID and no DR4 source in the cone |  |
| PM J07498-0317 A |  | 58.683 | no probable DR4 match |  |
| WISEPA J075003.84+272544.8 | T8.5 | 68.400 | no Gaia ID and no DR4 source in the cone |  |
| 9 Pup A |  | 60.590 | no Gaia ID and no DR4 source in the cone |  |
| 9 Pup B |  | 60.590 | no Gaia ID and no DR4 source in the cone |  |
| WISE J075430.95+790957.8 | extr. red | 51.100 | no Gaia ID and no DR4 source in the cone |  |
| L 601-78 Aa |  | 80.425 | no Gaia ID and no DR4 source in the cone |  |
| L 601-78 Ab |  | 80.425 | no Gaia ID and no DR4 source in the cone |  |
| 2MASSI J0755480+221218 | T6 | 67.400 | no Gaia ID and no DR4 source in the cone |  |
| HD 65907 B |  | 61.869 | no probable DR4 match |  |
| CD-33 4354 A |  | 51.498 | no Gaia ID and no DR4 source in the cone |  |
| CD-33 4354 B |  | 51.498 | no Gaia ID and no DR4 source in the cone |  |
| HD 65277 A | K3+ V | 56.641 | no probable DR4 match |  |
| HD 65486 B | T4.5 | 54.157 | no Gaia ID and no DR4 source in the cone |  |
| WISEPC J075946.98-490454.0 | T8 | 90.700 | no Gaia ID and no DR4 source in the cone |  |
| WISEA J080622.22-082046.5 |  | 82.200 | no Gaia ID and no DR4 source in the cone |  |
| L 97-3 B |  | 51.997 | no Gaia ID and no DR4 source in the cone | L 97-3 A |
| WISE J080700.23+413026.8 | L8 pec | 50.700 | no Gaia ID and no DR4 source in the cone |  |
| BD+21 1764 A | K7 V | 56.008 | no probable DR4 match |  |
| BD+21 1764 Ba |  | 56.234 | no Gaia ID and no DR4 source in the cone |  |
| BD+21 1764 Bb |  | 56.008 | no Gaia ID and no DR4 source in the cone |  |
| WISEPA J081958.05-033529.0 | T4 | 71.360 | no Gaia ID and no DR4 source in the cone |  |
| WISE J082000.48-662211.9 | L9.5 | 56.100 | no Gaia ID and no DR4 source in the cone |  |
| L186-67 Aa |  | 77.632 | no Gaia ID and no DR4 source in the cone |  |
| L186-67 Ab |  | 77.632 | no Gaia ID and no DR4 source in the cone |  |
| WISEA J082640.45-164031.8 | L9 | 67.800 | no Gaia ID and no DR4 source in the cone |  |
| L 387-102 A |  | 72.885 | no Gaia ID and no DR4 source in the cone |  |
| L 387-102 B |  | 72.885 | no Gaia ID and no DR4 source in the cone |  |
| MCC 253 B |  | 50.820 | DR4 source 903444927988618752 already matched to MCC 253 A |  |
| RX J0828.6+6602 A |  | 50.500 | no Gaia ID and no DR4 source in the cone |  |
| RX J0828.6+6602 B |  | 50.500 | no Gaia ID and no DR4 source in the cone |  |
| CU Cnc Aa |  | 60.060 | no Gaia ID and no DR4 source in the cone |  |
| CU Cnc Ac |  | 60.060 | no Gaia ID and no DR4 source in the cone |  |
| CU Cnc Ab |  | 60.060 | no Gaia ID and no DR4 source in the cone |  |
| WISE J083337.83+005214.2 | (sd)T9 | 79.700 | no Gaia ID and no DR4 source in the cone |  |
| BD+67 552 A |  | 70.620 | no Gaia ID and no DR4 source in the cone |  |
| BD+67 552 B |  | 70.620 | no Gaia ID and no DR4 source in the cone |  |
| SCR J0838-5855 A |  | 89.993 | no Gaia ID and no DR4 source in the cone |  |
| SCR J0838-5855 B |  | 89.993 | no Gaia ID and no DR4 source in the cone |  |
| UCAC4 307-049067 A |  | 73.316 | no Gaia ID and no DR4 source in the cone | UCAC4 307-049067 AB |
| UCAC4 307-049067 B |  | 73.316 | no Gaia ID and no DR4 source in the cone | UCAC4 307-049067 AB |
| HD 73752 Aa |  | 50.966 | no Gaia ID and no DR4 source in the cone | HD 73752 AB |
| HD 73752 Ab |  | 50.966 | no Gaia ID and no DR4 source in the cone | HD 73752 AB |
| HD 73752 B |  | 50.966 | no Gaia ID and no DR4 source in the cone | HD 73752 AB |
| BD+10 1857 Aa |  | 64.727 | no Gaia ID and no DR4 source in the cone |  |
| BD+10 1857 Ab |  | 64.727 | no Gaia ID and no DR4 source in the cone |  |
| BD+10 1857 B | M2.5 | 64.636 | no probable DR4 match |  |
| CD-44 4756 A |  | 53.890 | no Gaia ID and no DR4 source in the cone |  |
| CD-44 4756 B |  | 53.890 | no Gaia ID and no DR4 source in the cone |  |
| LP 844-28 A |  | 64.077 | no Gaia ID and no DR4 source in the cone |  |
| LP 844-28 B |  | 64.077 | no Gaia ID and no DR4 source in the cone |  |
| HD 75632 Aa |  | 86.354 | no Gaia ID and no DR4 source in the cone |  |
| HD 75632 Ab |  | 86.354 | no Gaia ID and no DR4 source in the cone |  |
| G 41-8 A |  | 85.804 | no Gaia ID and no DR4 source in the cone | G 41-8 AB |
| G 41-8 B |  | 85.804 | no Gaia ID and no DR4 source in the cone | G 41-8 AB |
| BD+12 1944 A |  | 61.324 | no Gaia ID and no DR4 source in the cone | BD+12 1944 AB |
| BD+12 1944 B |  | 61.324 | no Gaia ID and no DR4 source in the cone | BD+12 1944 AB |
| WISEPA J085716.25+560407.6 | T8 | 85.300 | no Gaia ID and no DR4 source in the cone |  |
| ULAS J085910.69+101017.1 | T7 | 50.300 | no Gaia ID and no DR4 source in the cone |  |
| iota UMa Aa |  | 68.001 | no Gaia ID and no DR4 source in the cone | iota UMa A |
| iota UMa Ab |  | 68.001 | no Gaia ID and no DR4 source in the cone | iota UMa A |
| iota UMa B |  | 68.001 | no Gaia ID and no DR4 source in the cone |  |
| iota UMa C |  | 68.001 | no Gaia ID and no DR4 source in the cone |  |
| G 194-47 A |  | 55.734 | no Gaia ID and no DR4 source in the cone |  |
| G 194-47 B |  | 55.734 | no Gaia ID and no DR4 source in the cone |  |
| 10 UMa A |  | 53.362 | no Gaia ID and no DR4 source in the cone |  |
| 10 UMa B |  | 53.362 | no Gaia ID and no DR4 source in the cone |  |
| ULAS J090116.23-030635.0 | T7.5 | 62.600 | no Gaia ID and no DR4 source in the cone |  |
| HD 77175 A | K5 | 54.146 | no probable DR4 match |  |
| HD 77175 B | K5 | 54.167 | no probable DR4 match |  |
| SDSS J090900.73+652527.2 | T1.5 | 63.900 | no Gaia ID and no DR4 source in the cone |  |
| HD 79555 A |  | 55.934 | no Gaia ID and no DR4 source in the cone |  |
| HD 79555 B |  | 55.934 | no Gaia ID and no DR4 source in the cone |  |
| 2MASS J09153413+0422045 A | L6: | 56.668 | no Gaia ID and no DR4 source in the cone | 2MASS J09153413+0422045 AB |
| 2MASS J09153413+0422045 B | L7:: | 56.668 | no Gaia ID and no DR4 source in the cone | 2MASS J09153413+0422045 AB |
| HD 79969 A |  | 57.920 | no Gaia ID and no DR4 source in the cone |  |
| HD 79969 B |  | 57.920 | no Gaia ID and no DR4 source in the cone |  |
| LP 846-7 A |  | 56.550 | no Gaia ID and no DR4 source in the cone |  |
| LP 846-7 B |  | 56.550 | no Gaia ID and no DR4 source in the cone |  |
| tau01 Hya Aa |  | 54.919 | no Gaia ID and no DR4 source in the cone | tau01 Hya A |
| tau01 Hya Ab |  | 54.919 | no Gaia ID and no DR4 source in the cone | tau01 Hya A |
| tau01 Hya B | K0 | 55.268 | no probable DR4 match |  |
| psi Vel B |  | 54.305 | DR4 source 5426587107145955712 already matched to psi Vel A |  |
| LP 788-1 A |  | 70.687 | no Gaia ID and no DR4 source in the cone |  |
| LP 788-1 B |  | 70.687 | no Gaia ID and no DR4 source in the cone |  |
| theta UMa A |  | 73.828 | no Gaia ID and no DR4 source in the cone | theta UMa AB |
| theta UMa B |  | 73.828 | no Gaia ID and no DR4 source in the cone | theta UMa AB |
| 11 LMi Aa |  | 89.070 | no Gaia ID and no DR4 source in the cone | 11 LMi A |
| 11 LMi Ab |  | 89.070 | no Gaia ID and no DR4 source in the cone | 11 LMi A |
| UCAC4 320-060372 A |  | 55.352 | no Gaia ID and no DR4 source in the cone | UCAC4 320-060372 AB |
| UCAC4 320-060372 B |  | 55.352 | no Gaia ID and no DR4 source in the cone | UCAC4 320-060372 AB |
| CWISEP J093852.89+063440.6 |  | 67.900 | no Gaia ID and no DR4 source in the cone |  |
| CWISEP J094005.50+523359.2 |  | 66.400 | no Gaia ID and no DR4 source in the cone |  |
| Ross 93 | M3.5 | 69.588 | no probable DR4 match |  |
| L 462-119 B |  | 50.593 | DR4 source 5431884378073753984 already matched to L 462-119 A |  |
| LP 728-70 A |  | 51.140 | no Gaia ID and no DR4 source in the cone |  |
| LP 728-70 B |  | 51.140 | no Gaia ID and no DR4 source in the cone |  |
| WISE J095047.32+011733.3 | T8 | 57.900 | no Gaia ID and no DR4 source in the cone |  |
| BD-02 3000 A |  | 63.612 | no Gaia ID and no DR4 source in the cone |  |
| BD-02 3000 B |  | 63.612 | no Gaia ID and no DR4 source in the cone |  |
| PSO J149.0341-14.7857 | L9 | 65.400 | no Gaia ID and no DR4 source in the cone |  |
| BD+63 869 | M0.5 | 95.048 | no probable DR4 match |  |
| CD-45 5627 A |  | 64.719 | no Gaia ID and no DR4 source in the cone | CD-45 5627 AB |
| CD-45 5627 B |  | 64.719 | no Gaia ID and no DR4 source in the cone | CD-45 5627 AB |
| 20 LMi B |  | 66.930 | no Gaia ID and no DR4 source in the cone | 20 LMi BC |
| 20 LMi C |  | 66.930 | no Gaia ID and no DR4 source in the cone | 20 LMi BC |
| WISEU J100241.49+145914.9 |  | 56.006 | no Gaia ID and no DR4 source in the cone | G 43-23 |
| G 195-55 A |  | 60.100 | no Gaia ID and no DR4 source in the cone |  |
| G 195-55 B |  | 60.100 | no Gaia ID and no DR4 source in the cone |  |
| 2MASS J10073369-4555147 | T5.5 | 72.640 | no Gaia ID and no DR4 source in the cone |  |
| HD 87883 | K2.5 V | 54.668 | no probable DR4 match |  |
| MCC 568 A |  | 86.649 | no Gaia ID and no DR4 source in the cone |  |
| MCC 568 B |  | 86.649 | no Gaia ID and no DR4 source in the cone |  |
| ULAS J101243.54+102101.7 | T5.5 | 59.700 | no Gaia ID and no DR4 source in the cone |  |
| TWA 22 A | M5: | 50.521 | no Gaia ID and no DR4 source in the cone |  |
| TWA 22 B | M5.5: | 50.521 | no Gaia ID and no DR4 source in the cone |  |
| WISEPC J101808.05-244557.7 | T8 | 83.000 | no Gaia ID and no DR4 source in the cone |  |
| StKM 1-852 A |  | 51.786 | no Gaia ID and no DR4 source in the cone | StKM 1-852 AB |
| StKM 1-852 B |  | 51.786 | no Gaia ID and no DR4 source in the cone | StKM 1-852 AB |
| WISE J102557.72+030755.7 | T8.5 | 83.600 | no Gaia ID and no DR4 source in the cone |  |
| ULAS J102940.52+093514.6 | T8 | 68.600 | no Gaia ID and no DR4 source in the cone |  |
| BD+46 1635 A |  | 62.520 | no probable DR4 match |  |
| BD+57 1274 Ba |  | 57.010 | no Gaia ID and no DR4 source in the cone | BD+57 1274 A |
| BD+57 1274 Bb |  | 57.010 | no Gaia ID and no DR4 source in the cone | BD+57 1274 A |
| G 236-34 A |  | 78.575 | no Gaia ID and no DR4 source in the cone | G 236-34 AB |
| G 236-34 B |  | 78.575 | no Gaia ID and no DR4 source in the cone | G 236-34 AB |
| L 465-84 A |  | 71.510 | no Gaia ID and no DR4 source in the cone |  |
| L 465-84 B |  | 71.510 | no Gaia ID and no DR4 source in the cone |  |
| CD-36 6589 B |  | 62.624 | no probable DR4 match |  |
| CD-35 6662 | M0 V (k) | 56.310 | no probable DR4 match |  |
| LP 848-50 A |  | 96.149 | no Gaia ID and no DR4 source in the cone |  |
| LP 848-50 B |  | 96.149 | no Gaia ID and no DR4 source in the cone |  |
| WISEPC J104245.23-384238.3 | T8.5 | 65.400 | no Gaia ID and no DR4 source in the cone |  |
| WT 1827 A |  | 82.001 | no Gaia ID and no DR4 source in the cone |  |
| WT 1827 B |  | 82.001 | no Gaia ID and no DR4 source in the cone |  |
| 2MASS J10430758+2225236 | L8 | 52.400 | no Gaia ID and no DR4 source in the cone |  |
| SDSS J104335.08+121314.1 | L9 | 59.900 | no Gaia ID and no DR4 source in the cone |  |
| BD+39 2376 Aa |  | 72.120 | no Gaia ID and no DR4 source in the cone |  |
| BD+39 2376 Ab |  | 72.120 | no Gaia ID and no DR4 source in the cone |  |
| BD+39 2376 B |  | 72.120 | no Gaia ID and no DR4 source in the cone |  |
| BD-18 3019 A | M0.5 V | 53.172 | no probable DR4 match |  |
| BD-18 3019 B | DQ8.1 | 53.190 | no probable DR4 match |  |
| 2MASSI J1047538+212423 | T7 | 94.730 | no Gaia ID and no DR4 source in the cone |  |
| CWISEP J104756.81+545741.6 |  | 75.200 | no Gaia ID and no DR4 source in the cone |  |
| WISE J105130.01-213859.7 | T8.5 | 64.000 | no Gaia ID and no DR4 source in the cone |  |
| WISE J105257.95-194250.2 | T7.5 | 67.800 | no Gaia ID and no DR4 source in the cone |  |
| WISEA J105515.71-735611.3 A |  | 76.590 | no Gaia ID and no DR4 source in the cone |  |
| WISEA J105515.71-735611.3 B |  | 76.590 | no Gaia ID and no DR4 source in the cone |  |
| WISEA J105553.62-165216.5 | T9.5 | 71.700 | no Gaia ID and no DR4 source in the cone |  |
| HD 94765 | K2.5 V | 57.802 | no probable DR4 match |  |
| UCAC4 173-060507 A |  | 50.421 | no Gaia ID and no DR4 source in the cone | UCAC4 173-060507 AB |
| UCAC4 173-060507 B |  | 50.421 | no Gaia ID and no DR4 source in the cone | UCAC4 173-060507 AB |
| G 56-11 A |  | 67.400 | no Gaia ID and no DR4 source in the cone |  |
| G 56-11 B |  | 67.400 | no Gaia ID and no DR4 source in the cone |  |
| LP 491-51 A |  | 65.844 | no Gaia ID and no DR4 source in the cone | LP 491-51 AB |
| LP 491-51 B |  | 65.844 | no Gaia ID and no DR4 source in the cone | LP 491-51 AB |
| SDSSp J111010.01+011613.1 | T5.5 | 52.100 | no Gaia ID and no DR4 source in the cone |  |
| HD 97233 A |  | 51.875 | no Gaia ID and no DR4 source in the cone |  |
| HD 97233 B |  | 51.875 | no Gaia ID and no DR4 source in the cone |  |
| HD 98712 Aa |  | 76.228 | no Gaia ID and no DR4 source in the cone |  |
| HD 98712 Ab |  | 76.228 | no Gaia ID and no DR4 source in the cone |  |
| LHS 2397a B |  | 69.670 | no Gaia ID and no DR4 source in the cone |  |
| WISEPC J112254.73+255021.5 | T6 | 66.300 | no Gaia ID and no DR4 source in the cone |  |
| WISE J112438.12-042149.7 | T7 | 59.400 | no Gaia ID and no DR4 source in the cone |  |
| HD 99279 B | K7- V (k) | 85.613 | no probable DR4 match |  |
| 2MASSI J1124532+132253 | M5.5 V | 52.705 | no probable DR4 match |  |
| SIMP J11322058-3809562 | L8: pec | 59.000 | no Gaia ID and no DR4 source in the cone |  |
| MV UMa A |  | 51.808 | no Gaia ID and no DR4 source in the cone | MV UMa AB |
| MV UMa B |  | 51.808 | no Gaia ID and no DR4 source in the cone | MV UMa AB |
| StM 162 B |  | 62.554 | DR4 source 3895876671408042496 already matched to StM 162 A |  |
| ULAS J115239.94+113407.6 | T8.5 | 56.700 | no Gaia ID and no DR4 source in the cone |  |
| HD 104304 A |  | 78.336 | no Gaia ID and no DR4 source in the cone |  |
| HD 104304 B |  | 78.336 | no Gaia ID and no DR4 source in the cone |  |
| G 121-45 A |  | 57.123 | no Gaia ID and no DR4 source in the cone |  |
| G 121-45 B |  | 57.123 | no Gaia ID and no DR4 source in the cone |  |
| WISE J120604.38+840110.6 | Y0 | 84.700 | no Gaia ID and no DR4 source in the cone |  |
| RX J1206.9+7007 Aa |  | 57.582 | no Gaia ID and no DR4 source in the cone | RX J1206.9+7007 A |
| RX J1206.9+7007 Ab |  | 57.582 | no Gaia ID and no DR4 source in the cone | RX J1206.9+7007 A |
| SDSS J121440.95+631643.4 | T4 | 55.800 | no Gaia ID and no DR4 source in the cone |  |
| 2MASSI J1217110-031113 | T7 | 91.700 | no Gaia ID and no DR4 source in the cone |  |
| SDSS J121951.45+312849.4 | L9.5 | 52.000 | no Gaia ID and no DR4 source in the cone |  |
| L 18-22 A |  | 81.749 | no Gaia ID and no DR4 source in the cone |  |
| L 18-22 B |  | 81.749 | no Gaia ID and no DR4 source in the cone |  |
| WISE J122152.28-313600.8 | T6.5 | 76.800 | no Gaia ID and no DR4 source in the cone |  |
| G 13-33 A |  | 58.900 | no Gaia ID and no DR4 source in the cone |  |
| G 13-33 B |  | 58.900 | no Gaia ID and no DR4 source in the cone |  |
| G 237-64 A |  | 75.616 | no Gaia ID and no DR4 source in the cone |  |
| G 237-64 B |  | 75.616 | no Gaia ID and no DR4 source in the cone |  |
| 2MASS J12255432-2739466 A | T5.5 | 76.000 | no Gaia ID and no DR4 source in the cone |  |
| 2MASS J12255432-2739466 B | T8 | 76.000 | no Gaia ID and no DR4 source in the cone |  |
| Wolf 414 A | M3.5 V | 72.266 | no Gaia ID and no DR4 source in the cone |  |
| Wolf 414 B | M5 V | 72.266 | no Gaia ID and no DR4 source in the cone |  |
| UCAC4 280-067639 A |  | 52.556 | no Gaia ID and no DR4 source in the cone |  |
| UCAC4 280-067639 B |  | 52.556 | no Gaia ID and no DR4 source in the cone |  |
| 2MASS J12314753+0847331 | T6 | 70.200 | no Gaia ID and no DR4 source in the cone |  |
| LP 495-189 A |  | 51.342 | no Gaia ID and no DR4 source in the cone |  |
| LP 495-189 B |  | 51.342 | no Gaia ID and no DR4 source in the cone |  |
| G 123-45 A |  | 84.222 | no Gaia ID and no DR4 source in the cone |  |
| G 123-45 B |  | 84.222 | no Gaia ID and no DR4 source in the cone |  |
| LP 909-18 A |  | 55.722 | no Gaia ID and no DR4 source in the cone |  |
| LP 909-18 B |  | 55.722 | no Gaia ID and no DR4 source in the cone |  |
| HD 110315 A |  | 70.879 | no probable DR4 match |  |
| CWISEP J124138.41-820051.9 |  | 69.100 | no Gaia ID and no DR4 source in the cone |  |
| gamma Vir B |  | 83.194 | no Gaia ID and no DR4 source in the cone | gamma Vir A |
| WISE J124309.61+844547.8 | T9 | 54.500 | no Gaia ID and no DR4 source in the cone |  |
| LP 796-1 A |  | 51.300 | no Gaia ID and no DR4 source in the cone |  |
| LP 796-1 B |  | 51.300 | no Gaia ID and no DR4 source in the cone |  |
| LP 735-29 | M4.5 V | 70.572 | no probable DR4 match |  |
| HD 110833 Aa |  | 67.951 | no Gaia ID and no DR4 source in the cone |  |
| HD 110833 Ab |  | 67.951 | no Gaia ID and no DR4 source in the cone |  |
| G 237-78 Aa |  | 97.910 | no Gaia ID and no DR4 source in the cone |  |
| G 237-78 Ab |  | 97.910 | no Gaia ID and no DR4 source in the cone |  |
| G 237-78 B |  | 97.910 | no Gaia ID and no DR4 source in the cone |  |
| WISE J125015.56+262846.9 | T6.5 | 57.500 | no Gaia ID and no DR4 source in the cone |  |
| SDSSp J125453.90-012247.4 | T2 | 78.340 | no Gaia ID and no DR4 source in the cone |  |
| WISE J125715.90+400854.2 | T7 | 57.000 | no Gaia ID and no DR4 source in the cone |  |
| VHS J125804.89-441232.4 | T6 | 67.000 | no Gaia ID and no DR4 source in the cone |  |
| BD+13 2618 A |  | 86.901 | no Gaia ID and no DR4 source in the cone |  |
| BD+13 2618 B |  | 86.901 | no Gaia ID and no DR4 source in the cone |  |
| ULAS J130041.74+122114.7 | T8 | 86.901 | no Gaia ID and no DR4 source in the cone |  |
| WISE J130141.62-030212.9 | T8.5 | 54.500 | no Gaia ID and no DR4 source in the cone |  |
| ULAS J130217.21+130851.2 | T8 | 65.000 | no Gaia ID and no DR4 source in the cone |  |
| HD 113538 | K9 V (k) | 61.320 | no probable DR4 match |  |
| BD+21 2486 A |  | 50.807 | no probable DR4 match |  |
| alpha Com A |  | 56.100 | no Gaia ID and no DR4 source in the cone |  |
| alpha Com B |  | 56.100 | no Gaia ID and no DR4 source in the cone |  |
| WISEPC J131106.24+012252.4 | T9: | 68.800 | no Gaia ID and no DR4 source in the cone |  |
| WT 392 A |  | 84.314 | no Gaia ID and no DR4 source in the cone |  |
| WT 392 B |  | 84.314 | no Gaia ID and no DR4 source in the cone |  |
| LP 497-33 A |  | 61.000 | no Gaia ID and no DR4 source in the cone |  |
| LP 497-33 B |  | 61.000 | no Gaia ID and no DR4 source in the cone |  |
| ULAS J131508.42+082627.4 | T7.5 | 50.500 | no Gaia ID and no DR4 source in the cone |  |
| 2MASSI J1315309-264951 A | L5.5 | 54.563 | no Gaia ID and no DR4 source in the cone | 2MASSI J1315309-264951 AB |
| 2MASSI J1315309-264951 B | T7 | 54.563 | no Gaia ID and no DR4 source in the cone | 2MASSI J1315309-264951 AB |
| e Vir Aa |  | 56.858 | no Gaia ID and no DR4 source in the cone | e Vir |
| e Vir Ab |  | 56.858 | no Gaia ID and no DR4 source in the cone | e Vir |
| HD 115404 A | K2.5 V (k) | 91.018 | no probable DR4 match |  |
| HD 115404 B | M0.5 V | 90.948 | no probable DR4 match |  |
| G 62-28 A |  | 74.445 | no Gaia ID and no DR4 source in the cone |  |
| G 62-28 B |  | 74.445 | no Gaia ID and no DR4 source in the cone |  |
| WISE J131833.98-175826.5 | T8 | 63.500 | no Gaia ID and no DR4 source in the cone |  |
| BD+35 2436 Aa |  | 72.973 | no Gaia ID and no DR4 source in the cone | BD+35 2436 |
| BD+35 2436 Ab |  | 72.973 | no Gaia ID and no DR4 source in the cone | BD+35 2436 |
| WISEPC J132004.16+603426.2 | T6.5 | 60.600 | no Gaia ID and no DR4 source in the cone |  |
| BD+35 2439 | M1.5 | 60.029 | no probable DR4 match |  |
| WISEPA J132233.66-234017.1 | T8 | 77.500 | no Gaia ID and no DR4 source in the cone |  |
| 2MASSW J1326201-272937 A |  | 54.700 | no Gaia ID and no DR4 source in the cone |  |
| 2MASSW J1326201-272937 B |  | 54.700 | no Gaia ID and no DR4 source in the cone |  |
| DG CVn A |  | 54.688 | no Gaia ID and no DR4 source in the cone |  |
| DG CVn B |  | 54.688 | no Gaia ID and no DR4 source in the cone |  |
| G 63-36 B | M3 V | 59.989 | no probable DR4 match |  |
| WISEA J133300.03-160754.4 | T9 | 52.800 | no Gaia ID and no DR4 source in the cone |  |
| i Cen A |  | 51.907 | no Gaia ID and no DR4 source in the cone | i Cen AB |
| i Cen B |  | 51.907 | no Gaia ID and no DR4 source in the cone | i Cen AB |
| SDSSp J134646.45-003150.4 | T7 | 69.200 | no Gaia ID and no DR4 source in the cone |  |
| tau Boo B | M2 | 64.047 | no Gaia ID and no DR4 source in the cone | tau Boo A |
| HD 120036 A | K6.5 V (k) | 68.605 | no probable DR4 match |  |
| HD 120036 B | K7- V | 68.582 | no probable DR4 match |  |
| LP 738-14 B | T5.5 | 55.028 | no Gaia ID and no DR4 source in the cone | LP 738-14 A |
| Wolf 1495 A |  | 54.930 | no Gaia ID and no DR4 source in the cone |  |
| HD 120476 A | K3.5 V | 74.094 | no probable DR4 match |  |
| HD 120476 B | K4 | 74.120 | no probable DR4 match |  |
| HD 120690 A |  | 53.879 | no Gaia ID and no DR4 source in the cone |  |
| HD 120690 B |  | 53.879 | no Gaia ID and no DR4 source in the cone |  |
| HD 234078 | K7 V | 70.149 | no probable DR4 match |  |
| HD 120780 Aa |  | 60.828 | no Gaia ID and no DR4 source in the cone |  |
| HD 120780 Ab |  | 60.828 | no Gaia ID and no DR4 source in the cone |  |
| eta Boo Aa |  | 87.750 | no Gaia ID and no DR4 source in the cone |  |
| eta Boo Ab |  | 87.750 | no Gaia ID and no DR4 source in the cone |  |
| WISE J140035.40-385013.5 | T4 | 61.700 | no Gaia ID and no DR4 source in the cone |  |
| BD+47 2112 A | M1 | 89.602 | no probable DR4 match |  |
| BD+47 2112 B | M1 | 89.533 | no probable DR4 match |  |
| HD 122742 A |  | 66.147 | no Gaia ID and no DR4 source in the cone |  |
| HD 122742 B |  | 66.147 | no Gaia ID and no DR4 source in the cone |  |
| L 106-15 A |  | 61.860 | no Gaia ID and no DR4 source in the cone |  |
| L 106-15 B |  | 61.860 | no Gaia ID and no DR4 source in the cone |  |
| CWISE J141127.70-481153.4 |  | 58.200 | no Gaia ID and no DR4 source in the cone |  |
| G 65-39 A |  | 72.004 | no Gaia ID and no DR4 source in the cone | G 65-39 AB |
| G 65-39 B |  | 72.004 | no Gaia ID and no DR4 source in the cone | G 65-39 AB |
| alpha Boo | K0 III | 88.830 | no Gaia ID and no DR4 source in the cone |  |
| G 165-61 A |  | 60.000 | no Gaia ID and no DR4 source in the cone |  |
| G 165-61 B |  | 60.000 | no Gaia ID and no DR4 source in the cone |  |
| WISE J142320.84+011638.0 | sdT8 / T8 | 57.271 | no Gaia ID and no DR4 source in the cone | HD 126053 |
| G 124-44 | M4.5 V | 57.033 | no probable DR4 match |  |
| HD 128642 A |  | 50.760 | no Gaia ID and no DR4 source in the cone |  |
| HD 128642 B |  | 50.760 | no Gaia ID and no DR4 source in the cone |  |
| VHS J143311.46-083736.3 | T8 | 56.500 | no Gaia ID and no DR4 source in the cone |  |
| WISEPA J143602.19-181421.8 | T8 pec | 50.900 | no Gaia ID and no DR4 source in the cone |  |
| G 223-74 | M3 | 54.184 | no probable DR4 match |  |
| G 239-25 A | M2 | 91.479 | no probable DR4 match |  |
| alpha Cir B | K5 V | 60.822 | no probable DR4 match |  |
| G 200-58 A |  | 58.304 | no Gaia ID and no DR4 source in the cone |  |
| G 200-58 B |  | 58.304 | no Gaia ID and no DR4 source in the cone |  |
| WISE J144806.48-253420.3 | T8 | 54.800 | no Gaia ID and no DR4 source in the cone |  |
| HD 130948 B | L4 | 54.950 | no Gaia ID and no DR4 source in the cone | HD 130948 A |
| HD 130948 C | L4 | 54.950 | no Gaia ID and no DR4 source in the cone | HD 130948 A |
| DE Boo A |  | 89.078 | no Gaia ID and no DR4 source in the cone | DE Boo AB |
| DE Boo B |  | 89.078 | no Gaia ID and no DR4 source in the cone | DE Boo AB |
| DENIS-P J1454078-660447 A |  | 93.942 | no Gaia ID and no DR4 source in the cone |  |
| DENIS-P J1454078-660447 B |  | 93.942 | no Gaia ID and no DR4 source in the cone |  |
| WISEPC J145715.03+581510.2 | T8 | 55.000 | no Gaia ID and no DR4 source in the cone |  |
| BD+45 2247 A |  | 85.412 | no probable DR4 match |  |
| WISE J150115.92-400418.4 | T6 | 72.800 | no Gaia ID and no DR4 source in the cone |  |
| CD-43 9546 A |  | 70.753 | no Gaia ID and no DR4 source in the cone | CD-43 9546 AB |
| CD-43 9546 B |  | 70.753 | no Gaia ID and no DR4 source in the cone | CD-43 9546 AB |
| LP 22-174 A |  | 58.200 | no Gaia ID and no DR4 source in the cone |  |
| LP 22-174 B |  | 58.200 | no Gaia ID and no DR4 source in the cone |  |
| i Boo A | G0 | 79.950 | no Gaia ID and no DR4 source in the cone |  |
| i Boo Ba |  | 79.950 | no Gaia ID and no DR4 source in the cone |  |
| i Boo Bb |  | 79.950 | no Gaia ID and no DR4 source in the cone |  |
| Ross 1051 | M1.5 | 58.545 | no probable DR4 match |  |
| ULAS J150457.65+053800.8 | T6 pec | 52.505 | no Gaia ID and no DR4 source in the cone | BD+06 2986 |
| G 179-20 A |  | 52.586 | no Gaia ID and no DR4 source in the cone |  |
| G 179-20 B |  | 52.586 | no Gaia ID and no DR4 source in the cone |  |
| HD 135204 | G9 V | 57.920 | no probable DR4 match |  |
| G 224-57 A |  | 57.200 | no Gaia ID and no DR4 source in the cone |  |
| G 224-57 B |  | 57.200 | no Gaia ID and no DR4 source in the cone |  |
| WISEPC J151906.64+700931.5 | T8 | 78.500 | no Gaia ID and no DR4 source in the cone |  |
| SDSS J152039.82+354619.8 | L7.5 | 57.400 | no Gaia ID and no DR4 source in the cone |  |
| WISE J152305.10+312537.6 | T6.5 pec | 65.000 | no Gaia ID and no DR4 source in the cone |  |
| eta CrB B | G2 V | 55.980 | no Gaia ID and no DR4 source in the cone | eta CrB A |
| 2MASSW J1523226+301456 | L8 | 55.980 | no Gaia ID and no DR4 source in the cone | eta CrB A |
| G 179-33 A |  | 53.074 | no Gaia ID and no DR4 source in the cone | G 179-33 AB |
| G 179-33 B |  | 53.074 | no Gaia ID and no DR4 source in the cone | G 179-33 AB |
| L 108-87 A |  | 50.482 | no Gaia ID and no DR4 source in the cone | L 108-87 AB |
| L 108-87 B |  | 50.482 | no Gaia ID and no DR4 source in the cone | L 108-87 AB |
| CWISE J153347.50+175306.7 |  | 51.300 | no Gaia ID and no DR4 source in the cone |  |
| WISEA J153429.75-104303.3 |  | 61.400 | no Gaia ID and no DR4 source in the cone |  |
| 2MASSI J1534498-295227 A | T4.5 | 74.500 | no Gaia ID and no DR4 source in the cone |  |
| 2MASSI J1534498-295227 B | T5 | 74.500 | no Gaia ID and no DR4 source in the cone |  |
| LP 443-17 A |  | 58.406 | no Gaia ID and no DR4 source in the cone |  |
| LP 443-17 B |  | 58.406 | no Gaia ID and no DR4 source in the cone |  |
| Ross 1057 A |  | 73.257 | no Gaia ID and no DR4 source in the cone |  |
| Ross 1057 B |  | 73.257 | no Gaia ID and no DR4 source in the cone |  |
| WISE J154214.00+223005.2 | T9.5 | 84.300 | no Gaia ID and no DR4 source in the cone |  |
| psi Ser A |  | 67.601 | no Gaia ID and no DR4 source in the cone | psi Ser AB |
| psi Ser Ba |  | 67.601 | no Gaia ID and no DR4 source in the cone | psi Ser AB |
| psi Ser Bb |  | 67.601 | no Gaia ID and no DR4 source in the cone | psi Ser AB |
| 2MASS J15461461+4932114 | T3 | 53.000 | no Gaia ID and no DR4 source in the cone |  |
| 2MASSI J1546291-332511 | T5.5 | 88.900 | no Gaia ID and no DR4 source in the cone |  |
| NLTT 41186 A |  | 55.694 | no Gaia ID and no DR4 source in the cone |  |
| NLTT 41186 B |  | 55.694 | no Gaia ID and no DR4 source in the cone |  |
| G 152-50 A |  | 62.516 | no Gaia ID and no DR4 source in the cone |  |
| G 152-50 Ba |  | 62.516 | no Gaia ID and no DR4 source in the cone |  |
| G 152-50 Bb |  | 62.516 | no Gaia ID and no DR4 source in the cone |  |
| G 179-57 A |  | 59.135 | no Gaia ID and no DR4 source in the cone |  |
| G 179-57 B |  | 59.135 | no Gaia ID and no DR4 source in the cone |  |
| 2MASSI J1553022+153236 A | T6.5 | 75.100 | no Gaia ID and no DR4 source in the cone |  |
| 2MASSI J1553022+153236 B | T7.5 | 75.100 | no Gaia ID and no DR4 source in the cone |  |
| 39 Ser A |  | 57.024 | no Gaia ID and no DR4 source in the cone |  |
| 39 Ser B |  | 57.024 | no Gaia ID and no DR4 source in the cone |  |
| UCAC4 193-121637 A |  | 59.719 | no Gaia ID and no DR4 source in the cone |  |
| UCAC4 193-121637 B |  | 59.719 | no Gaia ID and no DR4 source in the cone |  |
| WISEA J160509.49-494757.5 |  | 61.953 | no probable DR4 match |  |
| HD 144253 A |  | 54.476 | no Gaia ID and no DR4 source in the cone |  |
| HD 144253 B |  | 54.476 | no Gaia ID and no DR4 source in the cone |  |
| WISEPA J161215.94-342027.1 | T6.5 | 90.000 | no Gaia ID and no DR4 source in the cone |  |
| 2MASS J16150413+1340079 | T6 | 55.400 | no Gaia ID and no DR4 source in the cone |  |
| EW Dra | M3 | 92.898 | no probable DR4 match |  |
| 1RXS J161700.0-313639 A |  | 54.544 | no Gaia ID and no DR4 source in the cone |  |
| 1RXS J161700.0-313639 B |  | 54.544 | no Gaia ID and no DR4 source in the cone |  |
| WISEPA J161705.75+180714.3 | T8 | 78.000 | no Gaia ID and no DR4 source in the cone |  |
| WISEA J162341.27-740230.4 | L9 (sl. red) | 50.600 | no Gaia ID and no DR4 source in the cone |  |
| SDSSp J162414.37+002915.6 | T6 | 91.800 | no Gaia ID and no DR4 source in the cone |  |
| LP 805-10 C |  | 55.661 | DR4 source 4324728640521573248 already matched to LP 805-10 A |  |
| WISEPA J162725.64+325525.5 A |  | 54.400 | no Gaia ID and no DR4 source in the cone |  |
| WISEPA J162725.64+325525.5 [B] |  | 54.400 | no Gaia ID and no DR4 source in the cone |  |
| zeta TrA Aa |  | 82.617 | no Gaia ID and no DR4 source in the cone |  |
| zeta TrA Ab |  | 82.617 | no Gaia ID and no DR4 source in the cone |  |
| SDSS J162838.77+230821.1 | T7 | 75.100 | no Gaia ID and no DR4 source in the cone |  |
| HD 148653 B |  | 51.791 | no probable DR4 match |  |
| PSO J247.3273+03.5932 | T3 | 81.200 | no Gaia ID and no DR4 source in the cone |  |
| 2MASSW J1632291+190441 | L8 | 66.290 | no Gaia ID and no DR4 source in the cone |  |
| CM Dra Aa |  | 67.288 | no Gaia ID and no DR4 source in the cone | CM Dra |
| CM Dra Ab |  | 67.288 | no Gaia ID and no DR4 source in the cone | CM Dra |
| WISEA J163932.75+184049.4 |  | 61.900 | no Gaia ID and no DR4 source in the cone |  |
| G 240-23 A |  | 69.821 | no Gaia ID and no DR4 source in the cone | G 240-23 AB |
| G 240-23 B |  | 69.821 | no Gaia ID and no DR4 source in the cone | G 240-23 AB |
| zeta Her A |  | 93.320 | no Gaia ID and no DR4 source in the cone |  |
| zeta Her B |  | 93.320 | no Gaia ID and no DR4 source in the cone |  |
| HD 150848 Aa |  | 67.233 | no Gaia ID and no DR4 source in the cone |  |
| HD 150848 Ab |  | 67.233 | no Gaia ID and no DR4 source in the cone |  |
| LP 566-4 |  | 63.500 | no Gaia ID and no DR4 source in the cone |  |
| epsilon Sco B |  | 50.423 | no Gaia ID and no DR4 source in the cone |  |
| WISEPA J165311.05+444423.9 | T8 | 75.700 | no Gaia ID and no DR4 source in the cone |  |
| VVV J165507.19-421755.5 | T5 | 66.000 | no Gaia ID and no DR4 source in the cone |  |
| HD 152606 | K8 V k | 56.538 | no probable DR4 match |  |
| h Dra A |  | 65.290 | no Gaia ID and no DR4 source in the cone | h Dra AB |
| h Dra B |  | 65.290 | no Gaia ID and no DR4 source in the cone | h Dra AB |
| CD-38 11343 A | M3 | 63.582 | no probable DR4 match |  |
| CD-38 11343 B | M4 Ve | 63.523 | no probable DR4 match |  |
| HD 153557 A | K3 V | 55.751 | no probable DR4 match |  |
| HD 153557 B | M1.5 | 55.771 | no probable DR4 match |  |
| G 139-3 A |  | 70.900 | no Gaia ID and no DR4 source in the cone |  |
| G 139-3 B |  | 70.900 | no Gaia ID and no DR4 source in the cone |  |
| DENIS-P J170548.38-051645.7 A |  | 53.122 | no Gaia ID and no DR4 source in the cone | DENIS-P J170548.38-051645.7 AB |
| DENIS-P J170548.38-051645.7 B |  | 53.122 | no Gaia ID and no DR4 source in the cone | DENIS-P J170548.38-051645.7 AB |
| 2MASS J17072343-0558249 B | L3 | 83.582 | no Gaia ID and no DR4 source in the cone |  |
| G 139-12 A |  | 82.000 | no Gaia ID and no DR4 source in the cone |  |
| G 139-12 B |  | 82.000 | no Gaia ID and no DR4 source in the cone |  |
| WISE J170745.85-174452.5 | T5: | 86.000 | no Gaia ID and no DR4 source in the cone |  |
| G 19-15 A |  | 84.600 | no Gaia ID and no DR4 source in the cone |  |
| G 19-15 B |  | 84.600 | no Gaia ID and no DR4 source in the cone |  |
| G 139-29 A |  | 79.769 | no Gaia ID and no DR4 source in the cone |  |
| G 139-29 B |  | 79.769 | no Gaia ID and no DR4 source in the cone |  |
| WISE J172134.46+111739.4 | T6 | 50.400 | no Gaia ID and no DR4 source in the cone |  |
| LP 864-14 A |  | 55.391 | no Gaia ID and no DR4 source in the cone |  |
| LP 864-14 B |  | 55.391 | no Gaia ID and no DR4 source in the cone |  |
| CD-51 10924 A |  | 62.606 | no Gaia ID and no DR4 source in the cone |  |
| CD-51 10924 B |  | 62.606 | no Gaia ID and no DR4 source in the cone |  |
| alpha Oph A |  | 67.130 | no Gaia ID and no DR4 source in the cone |  |
| alpha Oph B |  | 67.130 | no Gaia ID and no DR4 source in the cone |  |
| 26 Dra A |  | 69.974 | no Gaia ID and no DR4 source in the cone |  |
| 26 Dra B |  | 69.974 | no Gaia ID and no DR4 source in the cone |  |
| WISEA J173551.56-820900.3 | T6 | 76.100 | no Gaia ID and no DR4 source in the cone |  |
| HD 160346 A |  | 90.910 | no Gaia ID and no DR4 source in the cone |  |
| HD 160346 B |  | 90.910 | no Gaia ID and no DR4 source in the cone |  |
| 2MASS J17392440-2327071 | M5 | 53.576 | no probable DR4 match |  |
| WISE J174102.78-464225.5 | L6-8 gamma | 50.500 | no Gaia ID and no DR4 source in the cone |  |
| WISE J174303.71+421150.0 | T4.5 | 59.200 | no Gaia ID and no DR4 source in the cone |  |
| CD-32 13298 Aa |  | 70.734 | no Gaia ID and no DR4 source in the cone |  |
| CD-32 13298 Ab |  | 70.734 | no Gaia ID and no DR4 source in the cone |  |
| Wolf 1473 A |  | 76.536 | no Gaia ID and no DR4 source in the cone | Wolf 1473 AB |
| Wolf 1473 B |  | 76.536 | no Gaia ID and no DR4 source in the cone | Wolf 1473 AB |
| WISEA J175328.55-590447.6 |  | 60.200 | no Gaia ID and no DR4 source in the cone |  |
| 2MASS J17545447+1649196 | T5.5 | 74.000 | no Gaia ID and no DR4 source in the cone |  |
| WISE J175510.28+180320.2 | T2 | 53.600 | no Gaia ID and no DR4 source in the cone |  |
| LP 44-162 A |  | 52.119 | no Gaia ID and no DR4 source in the cone |  |
| LP 44-162 B |  | 52.119 | no Gaia ID and no DR4 source in the cone |  |
| G 204-39 B | T6.5 | 71.495 | no Gaia ID and no DR4 source in the cone | G 204-39 A |
| WISE J180001.15-155927.2 | L4.5 | 81.146 | no probable DR4 match |  |
| G 154-43 A |  | 75.604 | no Gaia ID and no DR4 source in the cone |  |
| G 154-43 B |  | 75.604 | no Gaia ID and no DR4 source in the cone |  |
| WISEPA J180435.40+311706.1 | T9.5: | 62.200 | no Gaia ID and no DR4 source in the cone |  |
| b Her B | K4 V | 63.394 | no Gaia ID and no DR4 source in the cone |  |
| WISE J180901.07+383805.4 | T7.5 | 52.400 | no Gaia ID and no DR4 source in the cone |  |
| iota Pav A |  | 56.526 | no Gaia ID and no DR4 source in the cone |  |
| iota Pav B |  | 56.526 | no Gaia ID and no DR4 source in the cone |  |
| CWISE J181125.34+665806.4 |  | 69.700 | no Gaia ID and no DR4 source in the cone |  |
| WISE J181329.40+283533.3 | T8 | 73.600 | no Gaia ID and no DR4 source in the cone |  |
| G 154-52 A |  | 68.472 | no Gaia ID and no DR4 source in the cone |  |
| G 154-52 B |  | 68.472 | no Gaia ID and no DR4 source in the cone |  |
| WISEA J181849.59-470146.9 |  | 94.600 | no Gaia ID and no DR4 source in the cone |  |
| SCR J1826-6542 |  | 66.400 | no Gaia ID and no DR4 source in the cone |  |
| 2MASS J18283572-4849046 | T5.5 | 86.910 | no Gaia ID and no DR4 source in the cone |  |
| CPD-58 7400 | M1 | 69.561 | no probable DR4 match |  |
| CWISE J183207.94-540943.3 | T7 | 57.000 | no Gaia ID and no DR4 source in the cone |  |
| BY Dra A | K4 Ve  | 60.620 | no Gaia ID and no DR4 source in the cone | BY Dra AB |
| BY Dra B | K7.5 Ve | 60.620 | no Gaia ID and no DR4 source in the cone | BY Dra AB |
| BY Dra C |  | 60.590 | no probable DR4 match |  |
| LP 44-334 B |  | 52.780 | DR4 source 2266317803873109504 already matched to LP 44-334 A |  |
| GJ 4074 A |  | 53.207 | no Gaia ID and no DR4 source in the cone |  |
| GJ 4074 B |  | 53.207 | no Gaia ID and no DR4 source in the cone |  |
| CWISE J184803.45-143232.3 |  | 58.599 | no Gaia ID and no DR4 source in the cone | G 155-42 |
| WISEPA J185215.78+353716.3 | T7 | 72.000 | no Gaia ID and no DR4 source in the cone |  |
| HD 230017 A | M0 V | 53.423 | no probable DR4 match |  |
| MCC 188 A |  | 89.906 | no Gaia ID and no DR4 source in the cone | MCC 188 AB |
| MCC 188 B |  | 89.906 | no Gaia ID and no DR4 source in the cone | MCC 188 AB |
| HD 176051 B |  | 67.781 | no Gaia ID and no DR4 source in the cone |  |
| HD 175224 A | M1 | 81.011 | no probable DR4 match |  |
| L 159-126 A |  | 60.426 | no Gaia ID and no DR4 source in the cone |  |
| L 159-126 B |  | 60.426 | no Gaia ID and no DR4 source in the cone |  |
| 2MASS J19010601+4718136 | T5 | 67.300 | no Gaia ID and no DR4 source in the cone |  |
| WISEPA J190624.75+450808.2 | T6 | 64.100 | no Gaia ID and no DR4 source in the cone |  |
| WISEA J191239.34-501617.9 A |  | 50.795 | no Gaia ID and no DR4 source in the cone |  |
| WISEA J191239.34-501617.9 B |  | 50.795 | no Gaia ID and no DR4 source in the cone |  |
| Ross 733 A |  | 55.186 | no Gaia ID and no DR4 source in the cone | Ross 733 AB |
| Ross 733 B |  | 55.186 | no Gaia ID and no DR4 source in the cone | Ross 733 AB |
| CD-46 12902 A |  | 59.278 | no Gaia ID and no DR4 source in the cone |  |
| CD-46 12902 B |  | 59.278 | no Gaia ID and no DR4 source in the cone |  |
| EGGR 375 | DC7.9 | 84.244 | no probable DR4 match |  |
| WISE J191915.54+304558.4 | L6 | 62.500 | no Gaia ID and no DR4 source in the cone |  |
| HD 181321 A |  | 50.286 | no Gaia ID and no DR4 source in the cone |  |
| HD 181321 B |  | 50.286 | no Gaia ID and no DR4 source in the cone |  |
| HD 182488 A | G9+ V | 64.070 | no Gaia ID and no DR4 source in the cone |  |
| HD 182488 B | T7: | 64.070 | no Gaia ID and no DR4 source in the cone |  |
| delta Aql Aa |  | 64.410 | no Gaia ID and no DR4 source in the cone |  |
| delta Aql Ab |  | 64.410 | no Gaia ID and no DR4 source in the cone |  |
| 2MASS J19253089+0938235 A |  | 58.912 | no Gaia ID and no DR4 source in the cone |  |
| 2MASS J19253089+0938235 B |  | 58.912 | no Gaia ID and no DR4 source in the cone |  |
| CWISE J192636.29-342955.7 |  | 51.600 | no Gaia ID and no DR4 source in the cone |  |
| LP 925-8 A |  | 66.218 | no Gaia ID and no DR4 source in the cone |  |
| LP 925-8 B |  | 66.218 | no Gaia ID and no DR4 source in the cone |  |
| EC 19249-7343 A |  | 51.687 | no Gaia ID and no DR4 source in the cone |  |
| EC 19249-7343 B |  | 51.687 | no Gaia ID and no DR4 source in the cone |  |
| HD 184467 A |  | 55.277 | no Gaia ID and no DR4 source in the cone |  |
| HD 184467 B |  | 55.277 | no Gaia ID and no DR4 source in the cone |  |
| Ross 1063 A |  | 57.570 | no Gaia ID and no DR4 source in the cone |  |
| Ross 1063 B |  | 57.570 | no Gaia ID and no DR4 source in the cone |  |
| CWISEP J193518.59-154620.3 |  | 69.300 | no Gaia ID and no DR4 source in the cone |  |
| RX J1935.4+3746 A |  | 69.125 | no Gaia ID and no DR4 source in the cone | RX J1935.4+3746 AB |
| RX J1935.4+3746 B |  | 69.125 | no Gaia ID and no DR4 source in the cone | RX J1935.4+3746 AB |
| LP 869-19 A |  | 53.582 | no Gaia ID and no DR4 source in the cone | LP 869-19 AB |
| LP 869-19 B |  | 53.582 | no Gaia ID and no DR4 source in the cone | LP 869-19 AB |
| LP 869-26 A |  | 67.388 | no Gaia ID and no DR4 source in the cone |  |
| LP 869-26 B |  | 67.388 | no Gaia ID and no DR4 source in the cone |  |
| HD 331161 A | M0.5 V | 71.716 | no probable DR4 match |  |
| G 125-35 A |  | 58.800 | no Gaia ID and no DR4 source in the cone |  |
| G 125-35 B |  | 58.800 | no Gaia ID and no DR4 source in the cone |  |
| UCAC2 18795384 A |  | 76.436 | no Gaia ID and no DR4 source in the cone |  |
| UCAC2 18795384 B |  | 76.436 | no Gaia ID and no DR4 source in the cone |  |
| HD 188088 Aa |  | 70.701 | no Gaia ID and no DR4 source in the cone |  |
| HD 188088 Ab |  | 70.701 | no Gaia ID and no DR4 source in the cone |  |
| beta Aql Ba |  | 73.389 | no Gaia ID and no DR4 source in the cone | beta Aql B |
| beta Aql Bb |  | 73.389 | no Gaia ID and no DR4 source in the cone | beta Aql B |
| LP 754-5 A |  | 56.037 | no Gaia ID and no DR4 source in the cone | LP 754-5 AB |
| LP 754-5 B |  | 56.037 | no Gaia ID and no DR4 source in the cone | LP 754-5 AB |
| WISEPA J195905.66-333833.7 | T8 | 83.900 | no Gaia ID and no DR4 source in the cone |  |
| HD 190067 A |  | 51.917 | no probable DR4 match |  |
| 15 Sge B | L4.5+/-1.5 | 56.269 | no Gaia ID and no DR4 source in the cone | 15 Sge A |
| Wolf 1130 A | M1  | 60.296 | no Gaia ID and no DR4 source in the cone | Wolf 1130 AB |
| Wolf 1130 B | wd | 60.296 | no Gaia ID and no DR4 source in the cone | Wolf 1130 AB |
| WISE J200520.38+542433.9 | sdT8 | 60.296 | no Gaia ID and no DR4 source in the cone |  |
| HD 190771 A |  | 52.533 | no Gaia ID and no DR4 source in the cone |  |
| HD 190771 B |  | 52.533 | no Gaia ID and no DR4 source in the cone |  |
| WISEA J200550.42+191117.9 |  | 50.705 | no Gaia ID and no DR4 source in the cone |  |
| L 565-62 Aa |  | 68.085 | no Gaia ID and no DR4 source in the cone | L 565-62 |
| L 565-62 Ab |  | 68.085 | no Gaia ID and no DR4 source in the cone | L 565-62 |
| WISE J200804.71-083428.5 | T5.5 | 57.800 | no Gaia ID and no DR4 source in the cone |  |
| WT 682 A |  | 53.596 | no Gaia ID and no DR4 source in the cone |  |
| WT 682 B |  | 53.596 | no Gaia ID and no DR4 source in the cone |  |
| HD 191391 A |  | 63.207 | no Gaia ID and no DR4 source in the cone | HD 191391 AB |
| HD 191391 B |  | 63.207 | no Gaia ID and no DR4 source in the cone | HD 191391 AB |
| LP 574-21 Aa |  | 62.140 | no Gaia ID and no DR4 source in the cone | LP 574-21 |
| LP 574-21 Ab |  | 62.140 | no Gaia ID and no DR4 source in the cone | LP 574-21 |
| CWISEP J201146.45-481259.7 |  | 71.000 | no Gaia ID and no DR4 source in the cone |  |
| WISEPA J201824.96-742325.9 | T7 | 83.200 | no Gaia ID and no DR4 source in the cone |  |
| WISE J201920.76-114807.5 | T8: | 79.900 | no Gaia ID and no DR4 source in the cone |  |
| UCAC4 452-113548 A |  | 55.989 | no Gaia ID and no DR4 source in the cone |  |
| UCAC4 452-113548 B |  | 55.989 | no Gaia ID and no DR4 source in the cone |  |
| Ross 188 A |  | 64.936 | no Gaia ID and no DR4 source in the cone |  |
| Ross 188 B |  | 64.936 | no Gaia ID and no DR4 source in the cone |  |
| LEHPM 2-1265 A |  | 55.510 | no Gaia ID and no DR4 source in the cone |  |
| LEHPM 2-1265 B |  | 55.510 | no Gaia ID and no DR4 source in the cone |  |
| HD 196795 Aa |  | 59.800 | no Gaia ID and no DR4 source in the cone |  |
| HD 196795 Ab |  | 59.800 | no Gaia ID and no DR4 source in the cone |  |
| HD 196795 B |  | 59.800 | no Gaia ID and no DR4 source in the cone |  |
| Wolf 1084 Aa |  | 60.962 | no Gaia ID and no DR4 source in the cone |  |
| Wolf 1084 Ab |  | 60.962 | no Gaia ID and no DR4 source in the cone |  |
| LP 575-35 A |  | 64.941 | no Gaia ID and no DR4 source in the cone |  |
| LP 575-35 B |  | 64.941 | no Gaia ID and no DR4 source in the cone |  |
| HD 352860 A |  | 50.804 | no Gaia ID and no DR4 source in the cone |  |
| HD 352860 B |  | 50.804 | no Gaia ID and no DR4 source in the cone |  |
| G 187-8 A |  | 52.241 | no Gaia ID and no DR4 source in the cone | G 187-8 AB |
| G 187-8 B |  | 52.241 | no Gaia ID and no DR4 source in the cone | G 187-8 AB |
| LP 756-19 Aa |  | 80.205 | no Gaia ID and no DR4 source in the cone | LP 756-18 |
| LP 756-19 Ab |  | 80.205 | no Gaia ID and no DR4 source in the cone | LP 756-18 |
| Ross 193 Aa |  | 61.823 | no Gaia ID and no DR4 source in the cone |  |
| Ross 193 Ab |  | 61.823 | no Gaia ID and no DR4 source in the cone |  |
| BD+40 883 Aa |  | 66.553 | no Gaia ID and no DR4 source in the cone |  |
| BD+40 883 Ab |  | 66.553 | no Gaia ID and no DR4 source in the cone |  |
| BD+40 883 B | M0.5 | 66.553 | no Gaia ID and no DR4 source in the cone |  |
| [MFL2000] J210104.18+030705.1 A |  | 53.285 | no Gaia ID and no DR4 source in the cone |  |
| [MFL2000] J210104.18+030705.1 B |  | 53.285 | no Gaia ID and no DR4 source in the cone |  |
| WT 766 Aa |  | 74.907 | no Gaia ID and no DR4 source in the cone |  |
| WT 766 Ab |  | 74.907 | no Gaia ID and no DR4 source in the cone |  |
| WISE J210200.15-442919.5 | T9 | 92.900 | no Gaia ID and no DR4 source in the cone |  |
| HD 200560 A |  | 51.394 | no probable DR4 match |  |
| HD 200968 A | G9.5 V (k) | 57.524 | no probable DR4 match |  |
| HD 200968 B | M0 | 57.597 | no probable DR4 match |  |
| PM J21137+3634 | M3.5 | 50.600 | no Gaia ID and no DR4 source in the cone |  |
| UCAC3 27-74415 A |  | 52.210 | no Gaia ID and no DR4 source in the cone | UCAC3 27-74415 AB |
| UCAC3 27-74415 B |  | 52.210 | no Gaia ID and no DR4 source in the cone | UCAC3 27-74415 AB |
| delta Equ A |  | 54.090 | no Gaia ID and no DR4 source in the cone |  |
| delta Equ B |  | 54.090 | no Gaia ID and no DR4 source in the cone |  |
| WISEA J211456.86-180519.0 |  | 59.000 | no Gaia ID and no DR4 source in the cone |  |
| PSO J319.3102-29.6682 | T0: | 76.100 | no Gaia ID and no DR4 source in the cone |  |
| HD 202940 Aa |  | 54.029 | no Gaia ID and no DR4 source in the cone |  |
| HD 202940 Ab |  | 54.029 | no Gaia ID and no DR4 source in the cone |  |
| HD 202940 B |  | 54.029 | no Gaia ID and no DR4 source in the cone |  |
| WISE J212100.87-623921.6 | T2 | 74.900 | no Gaia ID and no DR4 source in the cone |  |
| LSPM J2122+2255 | M1 | 64.580 | no probable DR4 match |  |
| SDSS J212413.89+010000.3 | T5 | 57.000 | no Gaia ID and no DR4 source in the cone |  |
| 2MASS J21265916+7617440 A |  | 61.149 | no Gaia ID and no DR4 source in the cone | 2MASS J21265916+7617440 AB |
| 2MASS J21265916+7617440 B |  | 61.149 | no Gaia ID and no DR4 source in the cone | 2MASS J21265916+7617440 AB |
| nu Oct A | K1 IIIb-IV | 51.517 | no Gaia ID and no DR4 source in the cone |  |
| nu Oct B | K7-M0 V or wd | 51.517 | no Gaia ID and no DR4 source in the cone |  |
| WISE J214155.85-511853.1 | L6 pec (blue) | 63.665 | no probable DR4 match |  |
| G 126-30 | M4.5 V | 58.605 | no probable DR4 match |  |
| HN Peg B | T3 | 55.148 | no Gaia ID and no DR4 source in the cone | HN Peg A |
| HD 206804 A |  | 53.680 | no Gaia ID and no DR4 source in the cone |  |
| HD 206804 B |  | 53.680 | no Gaia ID and no DR4 source in the cone |  |
| Wolf 940 B | T8.5 | 80.738 | no Gaia ID and no DR4 source in the cone | Wolf 940 A |
| delta Cap Aa |  | 85.941 | no Gaia ID and no DR4 source in the cone | delta Cap |
| delta Cap Ab |  | 85.941 | no Gaia ID and no DR4 source in the cone | delta Cap |
| WISE J214706.78-102924.0 | T7.5 | 51.800 | no Gaia ID and no DR4 source in the cone |  |
| CD-72 1700 A |  | 60.776 | no Gaia ID and no DR4 source in the cone |  |
| CD-72 1700 B |  | 60.776 | no Gaia ID and no DR4 source in the cone |  |
| CD-42 15640 B | M0 | 63.840 | no probable DR4 match |  |
| 2MASS J21513839-4853542 | T4 | 57.460 | no Gaia ID and no DR4 source in the cone |  |
| LP 518-58 Aa |  | 55.500 | no Gaia ID and no DR4 source in the cone | LP 518-58 |
| LP 518-58 Ab |  | 55.500 | no Gaia ID and no DR4 source in the cone | LP 518-58 |
| 2MASS J21522609+0937575 A | L6: | 51.300 | no Gaia ID and no DR4 source in the cone |  |
| 2MASS J21522609+0937575 B | L6: | 51.300 | no Gaia ID and no DR4 source in the cone |  |
| 2MASS J21543318+5942187 | T6 | 71.000 | no Gaia ID and no DR4 source in the cone |  |
| LP 758-62 A |  | 50.612 | no probable DR4 match |  |
| LP 758-62 B |  | 50.391 | no probable DR4 match |  |
| CD-51 13128 A |  | 67.274 | no Gaia ID and no DR4 source in the cone | CD-51 13128 AB |
| CD-51 13128 B |  | 67.274 | no Gaia ID and no DR4 source in the cone | CD-51 13128 AB |
| WISEPC J215751.38+265931.4 | T7 | 61.200 | no Gaia ID and no DR4 source in the cone |  |
| LP 930-69 Aa |  | 55.686 | no Gaia ID and no DR4 source in the cone |  |
| LP 930-69 Ab |  | 55.686 | no Gaia ID and no DR4 source in the cone |  |
| WISEA J215949.54-480855.2 | T9 | 73.900 | no Gaia ID and no DR4 source in the cone |  |
| Ross 265 A |  | 61.790 | no Gaia ID and no DR4 source in the cone |  |
| Ross 265 B |  | 61.790 | no Gaia ID and no DR4 source in the cone |  |
| WISEA J220304.18+461923.4 | T8 | 75.100 | no Gaia ID and no DR4 source in the cone |  |
| UCAC4 226-198878 A |  | 56.561 | no Gaia ID and no DR4 source in the cone | UCAC4 226-198878 AB |
| UCAC4 226-198878 B |  | 56.561 | no Gaia ID and no DR4 source in the cone | UCAC4 226-198878 AB |
| iota Peg Aa |  | 84.005 | no Gaia ID and no DR4 source in the cone | iota Peg |
| iota Peg Ab |  | 84.005 | no Gaia ID and no DR4 source in the cone | iota Peg |
| WISEPC J220922.10-273439.5 | T7 | 75.500 | no Gaia ID and no DR4 source in the cone |  |
| WISEA J221140.53-475826.7 |  | 53.000 | no Gaia ID and no DR4 source in the cone |  |
| WISE J221216.33-693121.6 | T9 | 80.600 | no Gaia ID and no DR4 source in the cone |  |
| WISEPC J221354.69+091139.4 | T7 | 54.500 | no Gaia ID and no DR4 source in the cone |  |
| 2MASS J22153705+2110554 | T1 pec | 57.600 | no Gaia ID and no DR4 source in the cone |  |
| Wolf 1561 A | M4 V | 90.489 | no probable DR4 match |  |
| Wolf 1561 Ba |  | 89.734 | no Gaia ID and no DR4 source in the cone |  |
| Wolf 1561 Bb |  | 89.734 | no Gaia ID and no DR4 source in the cone |  |
| UCAC3 111-489380 A |  | 51.503 | no Gaia ID and no DR4 source in the cone |  |
| UCAC3 111-489380 B |  | 51.503 | no Gaia ID and no DR4 source in the cone |  |
| HD 211415 B |  | 72.961 | DR4 source 6508776375901968640 already matched to HD 211415 A |  |
| UCAC4 295-239071 |  | 52.087 | no probable DR4 match |  |
| WISE J222055.31-362817.4 | Y0 | 95.500 | no Gaia ID and no DR4 source in the cone |  |
| 2MASSW J2224438-015852 A |  | 86.151 | no Gaia ID and no DR4 source in the cone | 2MASSW J2224438-015852 AB |
| 2MASSW J2224438-015852 B |  | 86.151 | no Gaia ID and no DR4 source in the cone | 2MASSW J2224438-015852 AB |
| WISEPC J222623.05+044003.9 | T8 | 54.400 | no Gaia ID and no DR4 source in the cone |  |
| 53 Aqr A |  | 51.508 | no Gaia ID and no DR4 source in the cone |  |
| 53 Aqr Ba |  | 51.508 | no Gaia ID and no DR4 source in the cone |  |
| 53 Aqr Bb |  | 51.508 | no Gaia ID and no DR4 source in the cone |  |
| 2MASS J22282889-4310262 | T6 | 95.600 | no Gaia ID and no DR4 source in the cone |  |
| LEHPM 4771 A |  | 64.358 | no Gaia ID and no DR4 source in the cone |  |
| LEHPM 4771 B |  | 64.358 | no Gaia ID and no DR4 source in the cone |  |
| CWISEP J223022.60+254907.5 |  | 71.300 | no Gaia ID and no DR4 source in the cone |  |
| WISEA J223204.53-573010.4 | T9 | 51.700 | no Gaia ID and no DR4 source in the cone |  |
| HD 214100 A |  | 60.384 | no Gaia ID and no DR4 source in the cone |  |
| HD 214100 B |  | 60.384 | no Gaia ID and no DR4 source in the cone |  |
| WISE J223720.39+722833.8 | T6 | 67.300 | no Gaia ID and no DR4 source in the cone |  |
| L 645-73 | M3.5 V | 84.368 | no probable DR4 match |  |
| L 119-21 A |  | 76.330 | no Gaia ID and no DR4 source in the cone |  |
| L 119-21 B |  | 76.330 | no Gaia ID and no DR4 source in the cone |  |
| 2MASSW J2244316+204343 | L6.5 pec | 58.700 | no Gaia ID and no DR4 source in the cone |  |
| EGGR 283 A |  | 50.186 | no Gaia ID and no DR4 source in the cone |  |
| EGGR 283 B |  | 50.186 | no Gaia ID and no DR4 source in the cone |  |
| DENIS-P J225210.73-173013.4 A |  | 60.579 | no Gaia ID and no DR4 source in the cone |  |
| DENIS-P J225210.73-173013.4 B |  | 60.579 | no Gaia ID and no DR4 source in the cone |  |
| 2MASSI J2254188+312349 | T5 | 72.000 | no Gaia ID and no DR4 source in the cone |  |
| 2MASS J22551861-5713056 A | L6: | 58.520 | no Gaia ID and no DR4 source in the cone |  |
| 2MASS J22551861-5713056 B | L8: | 58.520 | no Gaia ID and no DR4 source in the cone |  |
| WISEPC J225540.74-311841.8 | T8 | 72.800 | no Gaia ID and no DR4 source in the cone |  |
| WISE J230133.32+021635.0 | T6.5 | 54.100 | no Gaia ID and no DR4 source in the cone |  |
| HD 217486 A |  | 55.721 | no Gaia ID and no DR4 source in the cone |  |
| HD 217486 B |  | 55.721 | no Gaia ID and no DR4 source in the cone |  |
| HD 217580 A |  | 61.834 | no Gaia ID and no DR4 source in the cone |  |
| HD 217580 B |  | 61.834 | no Gaia ID and no DR4 source in the cone |  |
| WISEA J230228.66-713441.7 |  | 64.800 | no Gaia ID and no DR4 source in the cone |  |
| L 358-24 A |  | 67.359 | no Gaia ID and no DR4 source in the cone |  |
| L 358-24 B |  | 67.359 | no Gaia ID and no DR4 source in the cone |  |
| WISEPA J231336.40-803700.3 | T8 | 92.600 | no Gaia ID and no DR4 source in the cone |  |
| G 190-17 A |  | 58.020 | no Gaia ID and no DR4 source in the cone | G 190-17 AB |
| G 190-17 B |  | 58.020 | no Gaia ID and no DR4 source in the cone | G 190-17 AB |
| G 67-53 A |  | 60.771 | no Gaia ID and no DR4 source in the cone |  |
| G 67-53 B |  | 60.771 | no Gaia ID and no DR4 source in the cone |  |
| 2MASS J23185497-1301106 | T5 | 66.500 | no Gaia ID and no DR4 source in the cone |  |
| WISEPC J231939.13-184404.3 | T7.5 | 80.900 | no Gaia ID and no DR4 source in the cone |  |
| ULAS J232123.79+135454.9 | T7.5 | 82.800 | no Gaia ID and no DR4 source in the cone |  |
| G 190-27 Aa |  | 66.433 | no Gaia ID and no DR4 source in the cone | G 190-27 |
| G 190-27 Ab |  | 66.433 | no Gaia ID and no DR4 source in the cone | G 190-27 |
| G 273-59 A |  | 62.868 | no Gaia ID and no DR4 source in the cone |  |
| G 273-59 B |  | 62.868 | no Gaia ID and no DR4 source in the cone |  |
| WISE J233226.49-432510.6 | T9: | 61.100 | no Gaia ID and no DR4 source in the cone |  |
| BD-17 6768 A |  | 68.736 | no Gaia ID and no DR4 source in the cone | HD 221503 |
| BD-17 6768 B |  | 68.736 | no Gaia ID and no DR4 source in the cone | HD 221503 |
| 2MASSI J2339101+135230 | T5 | 51.200 | no Gaia ID and no DR4 source in the cone |  |
| gamma Cep A |  | 72.517 | no Gaia ID and no DR4 source in the cone | gamma Cep AB |
| gamma Cep B |  | 72.517 | no Gaia ID and no DR4 source in the cone | gamma Cep AB |
| HD 222237 | K3+ V | 87.372 | no probable DR4 match |  |
| BD+82 733 A |  | 50.513 | no Gaia ID and no DR4 source in the cone |  |
| BD+82 733 B |  | 50.513 | no Gaia ID and no DR4 source in the cone |  |
| WISEPA J234351.20-741847.0 | T6 | 60.900 | no Gaia ID and no DR4 source in the cone |  |
| G 130-6 A |  | 53.762 | no Gaia ID and no DR4 source in the cone | LAWD 93 |
| G 130-6 B |  | 53.762 | no Gaia ID and no DR4 source in the cone | LAWD 93 |
| WISEPC J234446.25+103415.8 | T9 | 68.000 | no Gaia ID and no DR4 source in the cone |  |
| G 273-130 A |  | 79.970 | no Gaia ID and no DR4 source in the cone |  |
| G 273-130 B |  | 79.970 | no Gaia ID and no DR4 source in the cone |  |
| WISEPC J234841.10-102844.4 | T7 | 58.400 | no Gaia ID and no DR4 source in the cone |  |
| HD 223778 Aa |  | 91.814 | no Gaia ID and no DR4 source in the cone |  |
| HD 223778 Ab |  | 91.814 | no Gaia ID and no DR4 source in the cone |  |
| HD 223778 B | M2: | 92.549 | no Gaia ID and no DR4 source in the cone |  |
| BD-06 6318 A |  | 55.920 | no Gaia ID and no DR4 source in the cone |  |
| BD-06 6318 B |  | 55.920 | no Gaia ID and no DR4 source in the cone |  |
| 2MASSI J2356547-155310 | T5.5 | 64.780 | no Gaia ID and no DR4 source in the cone |  |
| WISE J235716.49+122741.8 | T6 | 61.900 | no Gaia ID and no DR4 source in the cone |  |
| LP 704-15 Aa1 |  | 50.424 | no Gaia ID and no DR4 source in the cone |  |
| LP 704-15 Aa2 |  | 50.424 | no Gaia ID and no DR4 source in the cone |  |
| LP 704-15 Ab |  | 50.424 | no Gaia ID and no DR4 source in the cone |  |
| Wolf 1051 A |  | 59.094 | no Gaia ID and no DR4 source in the cone |  |
| Wolf 1051 Ba |  | 59.094 | no Gaia ID and no DR4 source in the cone |  |
| Wolf 1051 Bb |  | 59.094 | no Gaia ID and no DR4 source in the cone |  |
| BD+45 4378 A |  | 58.407 | no Gaia ID and no DR4 source in the cone |  |
| BD+45 4378 B |  | 58.407 | no Gaia ID and no DR4 source in the cone |  |
| WISEPA J235941.07-733504.8 | T5.5 | 86.700 | no Gaia ID and no DR4 source in the cone |  |
| L 433-153 A |  | 58.267 | no Gaia ID and no DR4 source in the cone |  |
| L 433-153 B |  | 58.267 | no Gaia ID and no DR4 source in the cone |  |

## Adopted (all)

| object | Kirkpatrick plx | ± | ref | DR4 plx | ± | solution | match | Δ/σ |
|---|---|---|---|---|---|---|---|---|
| LAWD 1 | 67.529 | 0.029 | k24:Gaia EDR3 | 67.575 | 0.017 | gaiadr4_gaia_source | dr3_neighbourhood | +1.4 |
| L 362-29 A | 81.223 | 0.034 | k24:Gaia EDR3 | 81.254 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +0.9 |
| 2MASS J00044144-2058298 | 66.481 | 0.137 | k24:Gaia EDR3 | 66.801 | 0.057 | gaiadr4_gaia_source | dr3_neighbourhood | +2.2 |
| 2MASS J00045753-1709369 | 58.625 | 0.049 | k24:Gaia EDR3 | 58.717 | 0.019 | gaiadr4_gaia_source | dr3_neighbourhood | +1.7 |
| HD 55 | 61.006 | 0.019 | k24:Gaia EDR3 | 61.016 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +0.5 |
| BD+44 4548 | 86.930 | 0.017 | k24:Gaia EDR3 | 86.967 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +2.0 |
| CQ Tuc | 57.232 | 0.035 | k24:Gaia EDR3 | 57.262 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +0.8 |
| LP 464-57 | 57.277 | 0.059 | k24:Gaia EDR3 | 57.284 | 0.041 | gaiadr4_gaia_source | dr3_neighbourhood | +0.1 |
| G 217-32 A | 65.004 | 0.117 | k24:Gaia EDR3 | 65.003 | 0.072 | gaiadr4_gaia_source | dr3_neighbourhood | -0.0 |
| G 217-32 B | 65.213 | 0.129 | k24:Gaia EDR3 | 65.508 | 0.097 | gaiadr4_gaia_source | dr3_neighbourhood | +1.8 |
| L 217-28 | 78.078 | 0.021 | k24:Gaia EDR3 | 78.094 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +0.7 |
| LP 191-43 | 67.762 | 0.036 | k24:Gaia EDR3 | 67.721 | 0.015 | gaiadr4_gaia_source | dr3_neighbourhood | -1.0 |
| beta Cas | 59.580 | 0.380 | k24:Hipparcos | 60.192 | 0.248 | gaiadr4_gaia_source | cone (0.00" at J2017.5) | +1.3 |
| 6 Cet | 52.949 | 0.096 | k24:Gaia EDR3 | 53.053 | 0.036 | gaiadr4_gaia_source | dr3_neighbourhood | +1.0 |
| EGGR 381 | 91.965 | 0.018 | k24:Gaia EDR3 | 91.997 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | +1.5 |
| G 242-48 | 51.978 | 0.016 | k24:Gaia EDR3 | 52.005 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +1.6 |
| LP 12-304 | 51.983 | 0.060 | k24:Gaia EDR3 | 52.033 | 0.016 | gaiadr4_gaia_source | dr3_neighbourhood | +0.8 |
| L 50-73 | 53.205 | 0.019 | k24:Gaia EDR3 | 53.254 | 0.013 | gaiadr4_gaia_source | dr3_neighbourhood | +2.1 |
| G 158-45 | 53.881 | 0.039 | k24:Gaia EDR3 | 53.918 | 0.026 | gaiadr4_gaia_source | dr3_neighbourhood | +0.8 |
| 2MASS J00145575-4844171 | 50.776 | 0.240 | k24:Gaia EDR3 | 50.536 | 0.144 | gaiadr4_gaia_source | dr3_neighbourhood | -0.9 |
| PM J00156+4735 | 86.993 | 0.036 | k24:Gaia EDR3 | 86.974 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | -0.5 |
| 2MASSW J0015447+351603 | 58.750 | 0.268 | k24:Gaia EDR3 | 58.788 | 0.147 | gaiadr4_gaia_source | dr3_neighbourhood | +0.1 |
| G 32-5 | 82.194 | 0.033 | k24:Gaia EDR3 | 82.226 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | +0.9 |
| L 86-66 | 53.281 | 0.016 | k24:Gaia EDR3 | 53.301 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | +1.2 |
| L 86-67 | 53.287 | 0.025 | k24:Gaia EDR3 | 53.313 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | +1.0 |
| HD 1237 A | 56.964 | 0.019 | k24:Gaia EDR3 | 56.976 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +0.5 |
| HD 1237 B | 56.853 | 0.099 | k24:Gaia EDR3 | 56.782 | 0.088 | gaiadr4_gaia_source | dr3_neighbourhood | -0.5 |
| G 32-7 | 65.108 | 0.041 | k24:Gaia EDR3 | 65.216 | 0.022 | gaiadr4_gaia_source | dr3_neighbourhood | +2.3 |
| G 31-39 | 56.159 | 0.035 | k24:Gaia EDR3 | 56.146 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | -0.3 |
| BD+40 45 | 68.085 | 0.021 | k24:Gaia EDR3 | 68.140 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +2.4 |
| GJ 16 | 59.629 | 0.025 | k24:Gaia EDR3 | 59.697 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +2.5 |
| G 130-63 | 53.062 | 0.029 | k24:Gaia EDR3 | 53.000 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | -2.0 |
| 2MASSI J0019457+521317 | 50.307 | 0.117 | k24:Gaia EDR3 | 50.343 | 0.061 | gaiadr4_gaia_source | dr3_neighbourhood | +0.3 |
| LP 292-67 | 81.572 | 0.036 | k24:Gaia EDR3 | 81.639 | 0.014 | gaiadr4_gaia_source | dr3_neighbourhood | +1.7 |
| CD-46 76 | 56.848 | 0.019 | k24:Gaia EDR3 | 56.856 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +0.4 |
| L 290-28 | 51.569 | 0.045 | k24:Gaia EDR3 | 51.470 | 0.030 | gaiadr4_gaia_source | dr3_neighbourhood | -1.8 |
| EGM 95 | 55.476 | 0.020 | k24:Gaia EDR3 | 55.479 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +0.1 |
| G 130-66 | 60.198 | 0.034 | k24:Gaia EDR3 | 60.091 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | -3.0 |
| G 242-51 | 52.269 | 0.012 | k24:Gaia EDR3 | 52.304 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | +2.6 |
| G 242-52 | 52.290 | 0.019 | k24:Gaia EDR3 | 52.308 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | +0.9 |
| HD 2025 | 55.824 | 0.025 | k24:Gaia EDR3 | 55.820 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | -0.2 |
| G 130-68 | 51.316 | 0.042 | k24:Gaia EDR3 | 51.654 | 0.016 | gaiadr4_gaia_source | dr3_neighbourhood | +7.5 |
| 2MASS J00251602+5422547 | 59.654 | 0.057 | k24:Gaia EDR3 | 59.713 | 0.025 | gaiadr4_gaia_source | dr3_neighbourhood | +0.9 |
| G 131-66 | 61.901 | 0.032 | k24:Gaia EDR3 | 61.758 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | -4.3 |
| GJ 21 | 61.873 | 0.013 | k24:Gaia EDR3 | 61.896 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +1.5 |
| G 31-53 | 74.711 | 0.040 | k24:Gaia EDR3 | 74.722 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | +0.3 |
| L 50-78 | 50.842 | 0.019 | k24:Gaia EDR3 | 50.794 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | -2.4 |
| G 270-1 | 71.024 | 0.032 | k24:Gaia EDR3 | 71.029 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +0.2 |
| L 291-115 | 68.466 | 0.029 | k24:Gaia EDR3 | 68.406 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | -2.0 |
| G 242-60 | 51.796 | 0.016 | k24:Gaia EDR3 | 51.746 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | -2.9 |
| LP 12-440 | 50.510 | 0.041 | k24:Gaia EDR3 | 50.520 | 0.018 | gaiadr4_gaia_source | dr3_neighbourhood | +0.2 |
| LP 645-53 | 55.868 | 0.034 | k24:Gaia EDR3 | 55.917 | 0.015 | gaiadr4_gaia_source | dr3_neighbourhood | +1.3 |
| G 32-35 | 69.469 | 0.029 | k24:Gaia EDR3 | 69.498 | 0.013 | gaiadr4_gaia_source | dr3_neighbourhood | +0.9 |
| HD 3443 A | 64.930 | 1.850 | k24:Hipparcos | 57.829 | 0.648 | gaiadr4_gaia_source | cone (0.96" at J2017.5) | -3.6 |
| G 172-15 | 55.829 | 0.033 | k24:Gaia EDR3 | 55.765 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | -1.9 |
| Wolf 1056 | 78.897 | 0.024 | k24:Gaia EDR3 | 78.888 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | -0.3 |
| G 217-60 | 58.191 | 0.021 | k24:Gaia EDR3 | 58.172 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | -0.9 |
| 54 Psc A | 90.025 | 0.048 | k24:Gaia EDR3 | 90.155 | 0.012 | gaiadr4_gaia_source | cone (0.00" at J2017.5) | +2.6 |
| HD 3765 | 55.841 | 0.024 | k24:Gaia EDR3 | 55.870 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +1.1 |
| CD-34 239 | 50.925 | 0.020 | k24:Gaia EDR3 | 50.930 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +0.2 |
| L 363-38 | 97.661 | 0.032 | k24:Gaia EDR3 | 97.693 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +1.0 |
| G 33-6 | 50.648 | 0.048 | k24:Gaia EDR3 | 50.691 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | +0.9 |
| G 268-38 | 66.829 | 0.048 | k24:Gaia EDR3 | 66.954 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +2.6 |
| 2MASSW J0045214+163445 | 65.406 | 0.175 | k24:Gaia EDR3 | 65.263 | 0.110 | gaiadr4_gaia_source | dr3_neighbourhood | -0.7 |
| UCAC3 85-1637 | 66.573 | 0.027 | k24:Gaia EDR3 | 66.435 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | -5.0 |
| HD 4378 A | 63.594 | 0.023 | k24:Gaia EDR3 | 63.592 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | -0.1 |
| HD 4378 B | 63.575 | 0.022 | k24:Gaia EDR3 | 63.578 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +0.1 |
| 2MASS J00492565+6518038 | 69.880 | 0.015 | k24:Gaia EDR3 | 69.901 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +1.2 |
| L 123-30 | 51.173 | 0.020 | k24:Gaia EDR3 | 51.205 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +1.5 |
| phi02 Cet | 62.802 | 0.095 | k24:Gaia EDR3 | 62.824 | 0.043 | gaiadr4_gaia_source | dr3_neighbourhood | +0.2 |
| Wolf 33 | 52.672 | 0.014 | k24:Gaia EDR3 | 52.708 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +2.3 |
| HD 4967A | 65.090 | 0.025 | k24:Gaia EDR3 | 65.140 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +1.9 |
| HD 4967B | 65.073 | 0.050 | k24:Gaia EDR3 | 65.100 | 0.017 | gaiadr4_gaia_source | dr3_neighbourhood | +0.5 |
| HD 5133 | 71.726 | 0.027 | k24:Gaia EDR3 | 71.756 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +1.1 |
| HD 5015 | 52.902 | 0.104 | k24:Gaia EDR3 | 53.252 | 0.030 | gaiadr4_gaia_source | dr3_neighbourhood | +3.3 |
| G 32-59 | 54.846 | 0.041 | k24:Gaia EDR3 | 54.815 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | -0.7 |
| G 172-30 | 76.110 | 0.025 | k24:Gaia EDR3 | 76.126 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +0.6 |
| L 87-2 | 57.050 | 0.018 | k24:Gaia EDR3 | 57.063 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +0.7 |
| BD+05 127 | 56.148 | 0.023 | k24:Gaia EDR3 | 56.211 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +2.5 |
| UCAC4 647-003515 | 68.389 | 0.036 | k24:Gaia EDR3 | 68.433 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +1.2 |
| WISE J005936.73+523719.0 | 53.778 | 0.023 | k24:Gaia EDR3 | 53.780 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +0.1 |
| G 70-28 | 80.788 | 0.038 | k24:Gaia EDR3 | 80.814 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +0.7 |
| Wolf 44 | 94.970 | 0.017 | k24:Gaia EDR3 | 95.003 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +1.8 |
| G 218-20 | 90.013 | 0.026 | k24:Gaia EDR3 | 90.070 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +2.1 |
| 1RXS J010228.1+633256 | 60.208 | 0.044 | k24:Gaia EDR3 | 60.295 | 0.028 | gaiadr4_gaia_source | dr3_neighbourhood | +1.7 |
| LP 938-71 | 88.291 | 0.056 | k24:Gaia EDR3 | 88.425 | 0.024 | gaiadr4_gaia_source | dr3_neighbourhood | +2.2 |
| G 33-35 B | 62.766 | 0.116 | k24:Gaia EDR3 | 62.914 | 0.046 | gaiadr4_gaia_source | dr3_neighbourhood | +1.2 |
| PM J01033-1348 | 62.980 | 0.032 | k24:Gaia EDR3 | 63.096 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +3.4 |
| L 87-10 | 80.344 | 0.020 | k24:Gaia EDR3 | 80.257 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | -4.2 |
| BD+63 137 | 66.367 | 0.016 | k24:Gaia EDR3 | 66.404 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +2.1 |
| G 1-47 | 51.852 | 0.029 | k24:Gaia EDR3 | 51.898 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | +1.5 |
| G 269-106 | 77.962 | 0.040 | k24:Gaia EDR3 | 77.982 | 0.013 | gaiadr4_gaia_source | dr3_neighbourhood | +0.5 |
| DG Phe | 62.789 | 0.075 | k24:Gaia EDR3 | 62.796 | 0.034 | gaiadr4_gaia_source | dr3_neighbourhood | +0.1 |
| L 51-47 | 51.887 | 0.025 | k24:Gaia EDR3 | 51.933 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +1.7 |
| G 268-131 | 56.128 | 0.021 | k24:Gaia EDR3 | 56.170 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +1.8 |
| 2MASSW J0109216+294925 | 63.008 | 0.174 | k24:Gaia EDR3 | 63.072 | 0.078 | gaiadr4_gaia_source | dr3_neighbourhood | +0.3 |
| LP 647-13 | 94.623 | 0.203 | k24:Gaia EDR3 | 94.717 | 0.044 | gaiadr4_gaia_source | dr3_neighbourhood | +0.5 |
| G 270-164 | 54.350 | 0.060 | k24:Gaia EDR3 | 54.253 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | -1.6 |
| 2MASS J01114752-4908087 | 53.493 | 0.041 | k24:Gaia EDR3 | 53.563 | 0.017 | gaiadr4_gaia_source | dr3_neighbourhood | +1.6 |
| G 70-44 | 64.567 | 0.037 | k24:Gaia EDR3 | 64.534 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | -0.9 |
| 2MASS J01130536-7050378 | 57.236 | 0.024 | k24:Gaia EDR3 | 57.266 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +1.2 |
| UCAC4 178-001194 | 56.553 | 0.021 | k24:Gaia EDR3 | 56.469 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | -3.9 |
| G 269-125 | 52.041 | 0.026 | k24:Gaia EDR3 | 51.973 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | -2.5 |
| CD-54 269 | 60.098 | 0.014 | k24:Gaia EDR3 | 60.136 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | +2.4 |
| nu Phe | 65.527 | 0.070 | k24:Gaia EDR3 | 65.642 | 0.030 | gaiadr4_gaia_source | dr3_neighbourhood | +1.5 |
| CD-36 491 | 57.461 | 0.019 | k24:Gaia EDR3 | 57.428 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | -1.6 |
| Ross 324 | 59.847 | 0.018 | k24:Gaia EDR3 | 59.887 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +2.0 |
| G 2-33 | 55.248 | 0.021 | k24:Gaia EDR3 | 55.270 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +0.9 |
| Wolf 1516 | 59.661 | 0.019 | k24:Gaia EDR3 | 59.711 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +2.2 |
| G 265-8 | 69.212 | 0.017 | k24:Gaia EDR3 | 69.255 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +2.3 |
| CD-42 469 | 59.897 | 0.014 | k24:Gaia EDR3 | 59.909 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +0.7 |
| HD 7924 | 58.812 | 0.017 | k24:Gaia EDR3 | 58.817 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +0.2 |
| GJ 3096 | 51.083 | 0.027 | k24:Gaia EDR3 | 51.048 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | -1.2 |
| G 272-10 | 63.795 | 0.038 | k24:Gaia EDR3 | 63.729 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | -1.7 |
| EGGR 307 | 60.358 | 0.026 | k24:Gaia EDR3 | 60.403 | 0.017 | gaiadr4_gaia_source | dr3_neighbourhood | +1.5 |
| 2MASS J01282664-5545343 | 53.870 | 0.188 | k24:Gaia EDR3 | 54.024 | 0.096 | gaiadr4_gaia_source | dr3_neighbourhood | +0.7 |
| G 272-25 | 50.109 | 0.042 | k24:Gaia EDR3 | 50.156 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +1.1 |
| UCAC4 800-005076 | 51.661 | 0.017 | k24:Gaia EDR3 | 51.597 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | -3.6 |
| HD 9540 | 51.907 | 0.021 | k24:Gaia EDR3 | 51.975 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +2.9 |
| upsilon And A | 74.194 | 0.208 | k24:Gaia EDR3 | 74.275 | 0.052 | gaiadr4_gaia_source | dr3_neighbourhood | +0.4 |
| upsilon And D | 74.181 | 0.036 | k24:Gaia EDR3 | 74.231 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +1.4 |
| Ross 10 | 75.886 | 0.022 | k24:Gaia EDR3 | 75.921 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +1.5 |
| CD-45 543 A | 59.718 | 0.014 | k24:Gaia EDR3 | 59.743 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +1.6 |
| CD-45 543 B | 59.703 | 0.015 | k24:Gaia EDR3 | 59.725 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +1.3 |
| LSPM J0140+2701 | 52.603 | 0.142 | k24:Gaia EDR3 | 52.639 | 0.044 | gaiadr4_gaia_source | dr3_neighbourhood | +0.2 |
| q01 Eri | 57.641 | 0.045 | k24:Gaia EDR3 | 57.591 | 0.015 | gaiadr4_gaia_source | dr3_neighbourhood | -1.0 |
| 2MASS J01462935-5339325 | 57.458 | 0.049 | k24:Gaia EDR3 | 57.367 | 0.020 | gaiadr4_gaia_source | dr3_neighbourhood | -1.7 |
| G 3-14 | 88.306 | 0.023 | k24:Gaia EDR3 | 88.311 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +0.2 |
| HD 10436 | 73.977 | 0.018 | k24:Gaia EDR3 | 74.054 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +3.7 |
| UCAC3 167-4762 | 66.475 | 0.025 | k24:Gaia EDR3 | 66.393 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | -3.0 |
| 2MASS J01443536-0716142 | 78.498 | 0.496 | k24:Gaia EDR3 | 78.331 | 0.269 | gaiadr4_gaia_source | dr3_neighbourhood | -0.3 |
| Wolf 1530 | 61.675 | 0.040 | k24:Gaia EDR3 | 61.693 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +0.4 |
| LP 768-712 | 57.593 | 0.031 | k24:Gaia EDR3 | 57.543 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | -1.5 |
| HD 10780 | 99.590 | 0.044 | k24:Gaia EDR3 | 99.698 | 0.017 | gaiadr4_gaia_source | dr3_neighbourhood | +2.3 |
| Wolf 87 | 53.734 | 0.036 | k24:Gaia EDR3 | 53.871 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +3.6 |
| G 159-3 | 94.711 | 0.049 | k24:Gaia EDR3 | 94.658 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | -1.1 |
| Wolf 90 | 59.115 | 0.040 | k24:Gaia EDR3 | 59.073 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | -1.0 |
| UPM J0151+4652 | 66.100 | 3.800 | k24:Finch2018 | 52.989 | 0.105 | gaiadr4_gaia_source | cone (0.14" at J2017.5) | -3.4 |
| Ross 555 | 58.241 | 0.027 | k24:Gaia EDR3 | 58.238 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | -0.1 |
| G 244-37 | 57.825 | 0.016 | k24:Gaia EDR3 | 57.830 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +0.3 |
| EGGR 268 | 57.799 | 0.016 | k24:Gaia EDR3 | 57.847 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +2.5 |
| GD 279 | 60.564 | 0.031 | k24:Gaia EDR3 | 60.549 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | -0.5 |
| HD 11507 | 90.417 | 0.021 | k24:Gaia EDR3 | 90.445 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +1.1 |
| L 294-112 | 74.710 | 0.028 | k24:Gaia EDR3 | 74.634 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | -2.7 |
| 2MASS J01530103+2937044 | 50.414 | 0.040 | k24:Gaia EDR3 | 50.394 | 0.015 | gaiadr4_gaia_source | dr3_neighbourhood | -0.5 |
| LP 708-589 | 57.173 | 0.036 | k24:Gaia EDR3 | 57.201 | 0.014 | gaiadr4_gaia_source | dr3_neighbourhood | +0.7 |
| G 272-118 | 65.706 | 0.029 | k24:Gaia EDR3 | 65.600 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | -3.4 |
| WISEA J015815.65+180713.7 | 50.748 | 0.070 | k24:Gaia EDR3 | 50.637 | 0.030 | gaiadr4_gaia_source | dr3_neighbourhood | -1.5 |
| Ross 15 | 76.291 | 0.025 | k24:Gaia EDR3 | 76.270 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | -0.8 |
| G 244-47 | 84.055 | 0.032 | k24:Gaia EDR3 | 83.982 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | -2.2 |
| LP 709-18 | 53.526 | 0.022 | k24:Gaia EDR3 | 53.561 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +1.4 |
| G 173-37 | 69.832 | 0.029 | k24:Gaia EDR3 | 69.817 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | -0.5 |
| G 244-49 | 52.266 | 0.020 | k24:Gaia EDR3 | 52.242 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | -1.2 |
| L 89-27 | 81.278 | 0.015 | k24:Gaia EDR3 | 81.305 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | +1.6 |
| G 173-39 | 58.511 | 0.028 | k24:Gaia EDR3 | 58.483 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | -0.9 |
| L 728-1 | 50.507 | 0.026 | k24:Gaia EDR3 | 50.496 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | -0.4 |
| L 125-51 | 67.524 | 0.018 | k24:Gaia EDR3 | 67.554 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +1.6 |
| EGGR 168 | 58.231 | 0.026 | k24:Gaia EDR3 | 58.249 | 0.016 | gaiadr4_gaia_source | dr3_neighbourhood | +0.6 |
| BD+02 348 | 95.161 | 0.025 | k24:Gaia EDR3 | 95.187 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +1.0 |
| LP 649-67 | 59.965 | 0.038 | k24:Gaia EDR3 | 59.982 | 0.019 | gaiadr4_gaia_source | dr3_neighbourhood | +0.4 |
| 2MASS J02124635+1032546 | 52.523 | 0.068 | k24:Gaia EDR3 | 52.475 | 0.023 | gaiadr4_gaia_source | dr3_neighbourhood | -0.7 |
| G 159-46 | 65.493 | 0.031 | k24:Gaia EDR3 | 65.405 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | -2.8 |
| 2MASSI J0213288+444445 | 51.680 | 0.181 | k24:Gaia EDR3 | 51.889 | 0.105 | gaiadr4_gaia_source | dr3_neighbourhood | +1.0 |
| LP 941-19 | 53.333 | 0.065 | k24:Gaia EDR3 | 53.326 | 0.031 | gaiadr4_gaia_source | dr3_neighbourhood | -0.1 |
| CD-32 828 | 78.117 | 0.033 | k24:Gaia EDR3 | 78.158 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +1.2 |
| LP 885-35 | 71.162 | 0.080 | k24:Gaia EDR3 | 71.287 | 0.032 | gaiadr4_gaia_source | dr3_neighbourhood | +1.4 |
| LP 469-205 | 55.019 | 0.039 | k24:Gaia EDR3 | 55.015 | 0.014 | gaiadr4_gaia_source | dr3_neighbourhood | -0.1 |
| LP 829-41 | 51.825 | 0.042 | k24:Gaia EDR3 | 51.831 | 0.020 | gaiadr4_gaia_source | dr3_neighbourhood | +0.1 |
| CD-31 909 | 74.573 | 0.035 | k24:Gaia EDR3 | 74.631 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +1.6 |
| CD-31 908 | 74.638 | 0.040 | k24:Gaia EDR3 | 74.622 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | -0.4 |
| LP 245-10 | 96.736 | 0.048 | k24:Gaia EDR3 | 96.826 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | +1.8 |
| WT 84 | 68.181 | 0.022 | k24:Gaia EDR3 | 68.203 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +0.9 |
| HD 14412 | 77.914 | 0.029 | k24:Gaia EDR3 | 77.954 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +1.3 |
| Ross 19 A | 57.328 | 0.040 | k24:Gaia EDR3 | 57.307 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | -0.5 |
| 2MASS J02195603+5919273 | 55.286 | 0.043 | k24:Gaia EDR3 | 55.331 | 0.019 | gaiadr4_gaia_source | dr3_neighbourhood | +0.9 |
| G 73-45 | 53.352 | 0.024 | k24:Gaia EDR3 | 53.409 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | +2.1 |
| G 134-30 | 59.950 | 0.039 | k24:Gaia EDR3 | 59.981 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +0.8 |
| BD+47 612 | 83.661 | 0.026 | k24:Gaia EDR3 | 83.635 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | -0.9 |
| CD-35 818 | 51.392 | 0.014 | k24:Gaia EDR3 | 51.428 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +2.4 |
| 2MASS J02224767-2732349 | 58.776 | 0.106 | k24:Gaia EDR3 | 58.963 | 0.040 | gaiadr4_gaia_source | dr3_neighbourhood | +1.7 |
| LP 941-90 | 53.211 | 0.024 | k24:Gaia EDR3 | 53.087 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | -4.9 |
| L 657-32 | 50.972 | 0.032 | k24:Gaia EDR3 | 50.913 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | -1.8 |
| LP 410-38 | 50.313 | 0.074 | k24:Gaia EDR3 | 50.150 | 0.026 | gaiadr4_gaia_source | dr3_neighbourhood | -2.1 |
| Ross 21 | 50.005 | 0.024 | k24:Gaia EDR3 | 49.941 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | -2.6 |
| EGGR 471 | 59.985 | 0.037 | k24:Gaia EDR3 | 60.014 | 0.025 | gaiadr4_gaia_source | dr3_neighbourhood | +0.6 |
| LP 830-14 | 54.147 | 0.036 | k24:Gaia EDR3 | 54.126 | 0.025 | gaiadr4_gaia_source | dr3_neighbourhood | -0.5 |
| BD+19 381 | 71.216 | 0.023 | k24:Gaia EDR3 | 71.243 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +1.0 |
| APMPM J0237-5928 | 99.523 | 0.032 | k24:Gaia EDR3 | 99.453 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | -2.1 |
| G 36-26 | 68.340 | 0.027 | k24:Gaia EDR3 | 68.360 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | +0.7 |
| G 74-34A | 51.379 | 0.044 | k24:Gaia EDR3 | 51.382 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | +0.1 |
| G 74-34B | 51.265 | 0.066 | k24:Gaia EDR3 | 51.434 | 0.036 | gaiadr4_gaia_source | dr3_neighbourhood | +2.3 |
| L 174-28 | 71.704 | 0.019 | k24:Gaia EDR3 | 71.667 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | -1.8 |
| G 76-19 | 50.051 | 0.028 | k24:Gaia EDR3 | 49.807 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | -8.0 |
| L 513-23 | 92.003 | 0.018 | k24:Gaia EDR3 | 91.991 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | -0.6 |
| G 75-35 | 81.199 | 0.045 | k24:Gaia EDR3 | 81.056 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | -3.1 |
| iota Hor | 57.588 | 0.039 | k24:Gaia DR3-NSS | 57.637 | 0.018 | gaiadr4_gaia_source | dr3_neighbourhood | +1.1 |
| theta Per A | 89.685 | 0.164 | k24:Gaia EDR3 | 89.331 | 0.043 | gaiadr4_gaia_source | dr3_neighbourhood | -2.1 |
| theta Per B | 89.374 | 0.032 | k24:Gaia EDR3 | 89.356 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | -0.5 |
| LP 993-115 | 90.177 | 0.025 | k24:Gaia EDR3 | 90.134 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | -1.6 |
| UCAC4 098-002679 | 78.394 | 0.016 | k24:Gaia EDR3 | 78.449 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +3.1 |
| LP 651-7 | 59.840 | 0.038 | k24:Gaia EDR3 | 59.930 | 0.016 | gaiadr4_gaia_source | dr3_neighbourhood | +2.2 |
| LP 411-6 | 71.605 | 0.058 | k24:Gaia EDR3 | 71.563 | 0.019 | gaiadr4_gaia_source | dr3_neighbourhood | -0.7 |
| EGGR 473 | 92.036 | 0.030 | k24:Gaia EDR3 | 92.067 | 0.020 | gaiadr4_gaia_source | dr3_neighbourhood | +0.9 |
| CD-53 570 | 75.721 | 0.015 | k24:Gaia EDR3 | 75.718 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | -0.2 |
| 2MASSI J0251148-035245 | 86.293 | 0.189 | k24:Gaia EDR3 | 86.134 | 0.104 | gaiadr4_gaia_source | dr3_neighbourhood | -0.7 |
| BD+33 529 | 67.674 | 0.015 | k24:Gaia EDR3 | 67.712 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +2.2 |
| L 127-97 | 85.117 | 0.028 | k24:Gaia EDR3 | 85.177 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +2.1 |
| HD 17925 | 96.520 | 0.026 | k24:Gaia EDR3 | 96.549 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +1.1 |
| 2MASS J02534448-7959133 | 57.211 | 0.038 | k24:Gaia EDR3 | 57.234 | 0.014 | gaiadr4_gaia_source | dr3_neighbourhood | +0.6 |
| LP 831-1 | 70.040 | 0.026 | k24:Gaia EDR3 | 70.007 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | -1.2 |
| LP 591-156 | 61.868 | 0.033 | k24:Gaia EDR3 | 61.844 | 0.014 | gaiadr4_gaia_source | dr3_neighbourhood | -0.7 |
| G 245-61 | 54.904 | 0.018 | k24:Gaia EDR3 | 54.845 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | -3.1 |
| Ross 791 | 61.061 | 0.034 | k24:Gaia EDR3 | 60.965 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | -2.7 |
| G 174-25 | 58.526 | 0.018 | k24:Gaia EDR3 | 58.460 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | -3.4 |
| L 802-6 | 86.957 | 0.035 | k24:Gaia EDR3 | 86.890 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | -1.8 |
| 2MASS J03000272+6251582 | 50.493 | 0.026 | k24:Gaia EDR3 | 50.522 | 0.013 | gaiadr4_gaia_source | dr3_neighbourhood | +1.0 |
| LP 994-33 | 70.043 | 0.024 | k24:Gaia EDR3 | 70.094 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +2.0 |
| LP 771-72 | 52.644 | 0.034 | k24:Gaia EDR3 | 52.722 | 0.019 | gaiadr4_gaia_source | dr3_neighbourhood | +2.0 |
| LP 771-77 | 58.623 | 0.035 | k24:Gaia EDR3 | 58.439 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | -5.1 |
| SSSPM J0306-3648 | 75.418 | 0.058 | k24:Gaia EDR3 | 75.440 | 0.026 | gaiadr4_gaia_source | dr3_neighbourhood | +0.3 |
| HD 19305 | 67.933 | 0.027 | k24:Gaia EDR3 | 68.021 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | +2.9 |
| L 587-51 | 51.094 | 0.020 | k24:Gaia EDR3 | 51.008 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | -4.0 |
| G 76-62 | 79.453 | 0.028 | k24:Gaia EDR3 | 79.401 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | -1.7 |
| iota Per | 94.541 | 0.145 | k24:Gaia EDR3 | 94.649 | 0.041 | gaiadr4_gaia_source | dr3_neighbourhood | +0.7 |
| NLTT 10087 | 53.084 | 0.043 | k24:Gaia EDR3 | 53.142 | 0.018 | gaiadr4_gaia_source | dr3_neighbourhood | +1.2 |
| EK Cet | 55.241 | 0.033 | k24:Gaia EDR3 | 55.217 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | -0.7 |
| CPD-69 177 | 96.183 | 0.029 | k24:Gaia EDR3 | 96.248 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | +2.2 |
| G 221-5 | 82.661 | 0.019 | k24:Gaia EDR3 | 82.720 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +2.9 |
| [BHR2005] 832-2 | 59.554 | 0.044 | k24:Gaia EDR3 | 59.680 | 0.017 | gaiadr4_gaia_source | dr3_neighbourhood | +2.6 |
| G 77-29 | 65.584 | 0.034 | k24:Gaia EDR3 | 65.547 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | -1.0 |
| alpha For A | 71.434 | 0.132 | k24:Gaia EDR3 | 71.462 | 0.047 | gaiadr4_gaia_source | dr3_neighbourhood | +0.2 |
| CD-38 1058 | 69.388 | 0.028 | k24:Gaia EDR3 | 69.411 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +0.8 |
| 2MASS J03140344+1603056 | 72.630 | 0.190 | k24:Gaia EDR3 | 73.074 | 0.069 | gaiadr4_gaia_source | dr3_neighbourhood | +2.2 |
| LP 299-36 | 67.068 | 0.070 | k24:Gaia EDR3 | 67.043 | 0.020 | gaiadr4_gaia_source | dr3_neighbourhood | -0.3 |
| HD 20280 | 53.554 | 0.018 | k24:Gaia EDR3 | 53.590 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +1.8 |
| Ross 370 A | 73.619 | 0.019 | k24:Gaia EDR3 | 73.657 | 0.013 | gaiadr4_gaia_source | dr3_neighbourhood | +1.7 |
| Ross 370 B | 73.577 | 0.019 | k24:Gaia EDR3 | 73.605 | 0.013 | gaiadr4_gaia_source | dr3_neighbourhood | +1.2 |
| LP 831-68 | 57.157 | 0.019 | k24:Gaia EDR3 | 57.174 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +0.8 |
| HD 275122 | 62.642 | 0.024 | k24:Gaia EDR3 | 62.672 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +1.2 |
| zeta02 Ret | 83.061 | 0.061 | k24:Gaia EDR3 | 83.110 | 0.023 | gaiadr4_gaia_source | dr3_neighbourhood | +0.8 |
| zeta01 Ret | 83.024 | 0.044 | k24:Gaia EDR3 | 83.159 | 0.018 | gaiadr4_gaia_source | dr3_neighbourhood | +2.8 |
| LP 994-96 | 58.573 | 0.019 | k24:Gaia EDR3 | 58.582 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +0.4 |
| UCAC4 131-003036 | 53.810 | 0.021 | k24:Gaia EDR3 | 53.777 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | -1.5 |
| LP 412-31 | 68.269 | 0.078 | k24:Gaia EDR3 | 68.249 | 0.038 | gaiadr4_gaia_source | dr3_neighbourhood | -0.2 |
| G 245-71 | 71.659 | 0.014 | k24:Gaia EDR3 | 71.698 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | +2.6 |
| G 77-46 | 57.993 | 0.022 | k24:Gaia EDR3 | 57.970 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | -1.0 |
| G 77-48 | 61.359 | 0.023 | k24:Gaia EDR3 | 61.341 | 0.013 | gaiadr4_gaia_source | dr3_neighbourhood | -0.7 |
| G 95-30 | 67.882 | 0.029 | k24:Gaia EDR3 | 67.875 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | -0.2 |
| HD 21209 A | 51.816 | 0.014 | k24:Gaia EDR3 | 51.835 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +1.2 |
| HD 21209 B | 51.825 | 0.012 | k24:Gaia EDR3 | 51.833 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | +0.6 |
| G 5-32 | 58.469 | 0.037 | k24:Gaia EDR3 | 58.396 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | -1.9 |
| HD 21175 B | 56.483 | 0.054 | k24:Gaia EDR3 | 56.428 | 0.054 | gaiadr4_gaia_source | dr3_neighbourhood | -0.7 |
| HD 21197 | 65.261 | 0.028 | k24:Gaia EDR3 | 65.299 | 0.013 | gaiadr4_gaia_source | dr3_neighbourhood | +1.2 |
| EGGR 566 | 59.066 | 0.058 | k24:Gaia EDR3 | 59.156 | 0.032 | gaiadr4_gaia_source | dr3_neighbourhood | +1.4 |
| LSPM J0326+3929 E | 52.175 | 0.030 | k24:Gaia EDR3 | 51.945 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | -7.3 |
| LSPM J0326+3929 W | 51.954 | 0.022 | k24:Gaia EDR3 | 51.930 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | -1.0 |
| G 6-7 | 55.314 | 0.029 | k24:Gaia EDR3 | 55.316 | 0.013 | gaiadr4_gaia_source | dr3_neighbourhood | +0.1 |
| HD 21749 | 61.227 | 0.015 | k24:Gaia EDR3 | 61.255 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +1.6 |
| LSPM J0328+1129 | 56.059 | 0.149 | k24:Gaia EDR3 | 55.853 | 0.059 | gaiadr4_gaia_source | dr3_neighbourhood | -1.3 |
| LP 356-106 | 65.132 | 0.033 | k24:Gaia EDR3 | 64.960 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | -5.0 |
| 2MASS J03304890+5413551 | 95.217 | 0.039 | k24:Gaia EDR3 | 95.313 | 0.013 | gaiadr4_gaia_source | dr3_neighbourhood | +2.3 |
| LP 888-18 | 79.947 | 0.056 | k24:Gaia EDR3 | 79.952 | 0.024 | gaiadr4_gaia_source | dr3_neighbourhood | +0.1 |
| CD-45 1184 | 91.148 | 0.015 | k24:Gaia EDR3 | 91.136 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | -0.7 |
| HD 22496 | 73.520 | 0.016 | k24:Gaia EDR3 | 73.522 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +0.1 |
| LP 653-13 | 76.613 | 0.040 | k24:Gaia EDR3 | 76.602 | 0.013 | gaiadr4_gaia_source | dr3_neighbourhood | -0.3 |
| UCAC4 607-009514 | 73.208 | 0.045 | k24:Gaia EDR3 | 73.112 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | -2.1 |
| 10 Tau | 71.837 | 0.150 | k24:Gaia EDR3 | 72.003 | 0.041 | gaiadr4_gaia_source | dr3_neighbourhood | +1.1 |
| Ross 578 | 61.886 | 0.022 | k24:Gaia EDR3 | 61.821 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | -2.8 |
| LTT 1732 | 81.610 | 0.020 | k24:Gaia EDR3 | 81.567 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | -2.1 |
| Wolf 1246 | 62.654 | 0.032 | k24:Gaia EDR3 | 62.515 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | -4.1 |
| BD+16 502 | 58.036 | 0.018 | k24:Gaia EDR3 | 58.096 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +3.0 |
| MCC 428 | 58.028 | 0.029 | k24:Gaia EDR3 | 58.060 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +1.1 |
| HD 23356 | 71.751 | 0.021 | k24:Gaia EDR3 | 71.752 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +0.1 |
| HD 23484 | 61.844 | 0.015 | k24:Gaia EDR3 | 61.847 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +0.1 |
| 2MASS J03442081+0741549 | 64.606 | 0.030 | k24:Gaia EDR3 | 64.634 | 0.014 | gaiadr4_gaia_source | dr3_neighbourhood | +0.8 |
| Wolf 219 | 52.958 | 0.036 | k24:Gaia EDR3 | 53.024 | 0.025 | gaiadr4_gaia_source | dr3_neighbourhood | +1.5 |
| HD 23453 | 69.514 | 0.025 | k24:Gaia EDR3 | 69.500 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | -0.5 |
| tau06 Eri | 56.228 | 0.139 | k24:Gaia EDR3 | 56.571 | 0.042 | gaiadr4_gaia_source | dr3_neighbourhood | +2.4 |
| G 7-4 | 80.055 | 0.034 | k24:Gaia EDR3 | 79.954 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | -2.9 |
| G 80-21 | 59.432 | 0.029 | k24:Gaia EDR3 | 59.442 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +0.3 |
| Ross 588 | 56.987 | 0.024 | k24:Gaia EDR3 | 57.029 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +1.6 |
| HD 23189 | 55.825 | 0.013 | k24:Gaia EDR3 | 55.857 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +2.1 |
| G 221-22 | 62.669 | 0.015 | k24:Gaia EDR3 | 62.708 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +2.4 |
| 2MASS J03521086+0210479 | 51.266 | 0.211 | k24:Gaia EDR3 | 50.850 | 0.093 | gaiadr4_gaia_source | dr3_neighbourhood | -1.8 |
| Ross 567 | 81.202 | 0.040 | k24:Gaia EDR3 | 81.250 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +1.2 |
| BD-07 699 | 63.814 | 0.023 | k24:Gaia EDR3 | 63.868 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +2.1 |
| LP 357-56 | 74.989 | 0.057 | k24:Gaia EDR3 | 74.929 | 0.020 | gaiadr4_gaia_source | dr3_neighbourhood | -1.0 |
| HD 25004 | 56.935 | 0.014 | k24:Gaia EDR3 | 56.962 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +1.7 |
| 2MASS J03571999+4107426 | 70.508 | 0.061 | k24:Gaia EDR3 | 70.395 | 0.020 | gaiadr4_gaia_source | dr3_neighbourhood | -1.8 |
| HD 24916 A | 65.426 | 0.023 | k24:Gaia EDR3 | 65.414 | 0.013 | gaiadr4_gaia_source | dr3_neighbourhood | -0.5 |
| G 7-16 | 53.769 | 0.043 | k24:Gaia EDR3 | 53.855 | 0.028 | gaiadr4_gaia_source | dr3_neighbourhood | +1.7 |
| LP 833-23 | 53.684 | 0.023 | k24:Gaia EDR3 | 53.594 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | -3.7 |
| HD 24451 | 61.653 | 0.017 | k24:Gaia EDR3 | 61.685 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +1.7 |
| WISE J040137.21+284951.7 | 80.380 | 0.210 | k24:Gaia EDR3 | 80.391 | 0.135 | gaiadr4_gaia_source | dr3_neighbourhood | +0.0 |
| HD 25457 | 53.456 | 0.070 | k24:Gaia EDR3 | 53.497 | 0.031 | gaiadr4_gaia_source | dr3_neighbourhood | +0.5 |
| HD 25329 | 54.042 | 0.026 | k24:Gaia EDR3 | 54.054 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | +0.4 |
| WISE J040418.01+412735.6 | 61.694 | 0.353 | k24:Gaia EDR3 | 61.679 | 0.233 | gaiadr4_gaia_source | dr3_neighbourhood | -0.0 |
| 39 Tau | 59.473 | 0.036 | k24:Gaia EDR3 | 59.468 | 0.013 | gaiadr4_gaia_source | dr3_neighbourhood | -0.1 |
| G 221-27 | 54.566 | 0.021 | k24:Gaia EDR3 | 54.503 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | -2.9 |
| CPD-64 303 | 50.669 | 0.018 | k24:Gaia EDR3 | 50.715 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | +2.4 |
| UCAC4 130-003735 | 50.650 | 0.015 | k24:Gaia EDR3 | 50.704 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +3.1 |
| UCAC4 423-005428 | 70.870 | 0.029 | k24:Gaia EDR3 | 70.777 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | -3.1 |
| G 248-12 | 73.990 | 0.019 | k24:Gaia EDR3 | 74.019 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +1.4 |
| LP 833-42 B | 54.324 | 0.059 | k24:Gaia EDR3 | 54.160 | 0.045 | gaiadr4_gaia_source | dr3_neighbourhood | -2.2 |
| G 221-28 | 62.824 | 0.018 | k24:Gaia EDR3 | 62.757 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | -3.5 |
| LP 889-37 B | 55.462 | 0.115 | k24:Gaia EDR3 | 55.727 | 0.102 | gaiadr4_gaia_source | dr3_neighbourhood | +1.7 |
| L 229-91 | 66.070 | 0.017 | k24:Gaia EDR3 | 66.093 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +1.2 |
| UPM J0409-4435 | 68.181 | 0.020 | k24:Gaia EDR3 | 68.071 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | -5.2 |
| HD 25665 | 53.256 | 0.017 | k24:Gaia EDR3 | 53.270 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +0.7 |
| G 247-15 | 82.903 | 0.020 | k24:Gaia EDR3 | 82.802 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | -4.7 |
| Ross 29 A | 50.449 | 0.030 | k24:Gaia EDR3 | 50.327 | 0.019 | gaiadr4_gaia_source | dr3_neighbourhood | -3.4 |
| Ross 29 B | 50.645 | 0.073 | k24:Gaia EDR3 | 50.603 | 0.038 | gaiadr4_gaia_source | dr3_neighbourhood | -0.5 |
| 2MASS J04134574+3709087 | 51.907 | 0.229 | k24:Gaia EDR3 | 51.539 | 0.165 | gaiadr4_gaia_source | dr3_neighbourhood | -1.3 |
| G 222-2 | 61.303 | 0.017 | k24:Gaia EDR3 | 61.323 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +1.1 |
| UPM J0415-4602 A | 52.531 | 0.141 | k24:Gaia EDR3 | 51.870 | 0.126 | gaiadr4_gaia_source | dr3_neighbourhood | -3.5 |
| HD 27274 | 76.664 | 0.015 | k24:Gaia EDR3 | 76.669 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +0.3 |
| epsilon Ret A | 54.229 | 0.102 | k24:Gaia EDR3 | 54.484 | 0.028 | gaiadr4_gaia_source | dr3_neighbourhood | +2.4 |
| epsilon Ret B | 54.575 | 0.032 | k24:Gaia EDR3 | 54.550 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | -0.8 |
| G 7-34 | 68.562 | 0.038 | k24:Gaia EDR3 | 68.489 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | -1.9 |
| 2MASSI J0417374-080000 | 55.205 | 0.118 | k24:Gaia EDR3 | 54.891 | 0.042 | gaiadr4_gaia_source | dr3_neighbourhood | -2.5 |
| 2MASS J04195212+4233304 | 97.449 | 0.095 | k24:Gaia EDR3 | 97.260 | 0.036 | gaiadr4_gaia_source | dr3_neighbourhood | -1.9 |
| SCR J0420-7005 | 60.571 | 0.042 | k24:Gaia EDR3 | 60.704 | 0.014 | gaiadr4_gaia_source | dr3_neighbourhood | +3.0 |
| G 248-19 | 51.414 | 0.018 | k24:Gaia EDR3 | 51.424 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +0.5 |
| L 178-49 | 60.404 | 0.014 | k24:Gaia EDR3 | 60.419 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +1.0 |
| G 8-31 | 57.137 | 0.027 | k24:Gaia EDR3 | 57.036 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | -3.5 |
| GSC 04733-00514 | 51.065 | 0.018 | k24:Gaia EDR3 | 51.052 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | -0.6 |
| 2MASS J04241156-2356365 | 64.870 | 0.025 | k24:Gaia EDR3 | 64.813 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | -2.1 |
| L 374-6 | 70.063 | 0.019 | k24:Gaia EDR3 | 69.954 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | -5.5 |
| EGGR 169 | 62.388 | 0.035 | k24:Gaia EDR3 | 62.431 | 0.023 | gaiadr4_gaia_source | dr3_neighbourhood | +1.0 |
| LP 535-12 | 62.505 | 0.068 | k24:Gaia EDR3 | 62.486 | 0.026 | gaiadr4_gaia_source | dr3_neighbourhood | -0.3 |
| LP 890-27 | 74.863 | 0.023 | k24:Gaia EDR3 | 74.765 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | -4.1 |
| L 130-37 | 54.916 | 0.021 | k24:Gaia EDR3 | 54.879 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | -1.7 |
| HD 28343 | 89.055 | 0.023 | k24:Gaia EDR3 | 89.071 | 0.014 | gaiadr4_gaia_source | dr3_neighbourhood | +0.6 |
| Gaia EDR3 180116295441149824 | 50.554 | 0.193 | k24:Gaia EDR3 | 50.551 | 0.111 | gaiadr4_gaia_source | dr3_neighbourhood | -0.0 |
| Ross 594 | 91.843 | 0.027 | k24:Gaia EDR3 | 91.687 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | -5.5 |
| LP 715-51 | 53.478 | 0.019 | k24:Gaia EDR3 | 53.494 | 0.009 | gaiadr4_gaia_source | cone (0.00" at J2017.5) | +0.7 |
| LP 834-48 | 54.533 | 0.020 | k24:Gaia EDR3 | 54.565 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | +1.4 |
| G 247-22 | 51.735 | 0.024 | k24:Gaia EDR3 | 51.775 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | +1.5 |
| G 247-23 | 51.758 | 0.034 | k24:Gaia EDR3 | 51.872 | 0.019 | gaiadr4_gaia_source | dr3_neighbourhood | +3.0 |
| G 8-41 | 73.515 | 0.031 | k24:Gaia EDR3 | 73.601 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +2.6 |
| LP 415-217 | 58.952 | 0.033 | k24:Gaia EDR3 | 58.986 | 0.014 | gaiadr4_gaia_source | dr3_neighbourhood | +1.0 |
| G 82-33 | 52.824 | 0.096 | k24:Gaia EDR3 | 52.717 | 0.067 | gaiadr4_gaia_source | dr3_neighbourhood | -0.9 |
| LP 834-32 | 59.600 | 0.023 | k24:Gaia EDR3 | 59.585 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | -0.6 |
| HD 283750 B | 57.472 | 0.042 | k24:Gaia EDR3 | 57.517 | 0.030 | gaiadr4_gaia_source | dr3_neighbourhood | +0.9 |
| L 591-70 | 57.826 | 0.019 | k24:Gaia EDR3 | 57.793 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | -1.7 |
| BD-11 916 | 89.190 | 0.020 | k24:Gaia EDR3 | 89.219 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +1.3 |
| 2MASSI J0439010-235308 | 80.727 | 0.358 | k24:Gaia EDR3 | 80.673 | 0.213 | gaiadr4_gaia_source | dr3_neighbourhood | -0.1 |
| LP 415-302 | 83.995 | 0.029 | k24:Gaia EDR3 | 84.013 | 0.013 | gaiadr4_gaia_source | dr3_neighbourhood | +0.6 |
| HD 29697 | 75.687 | 0.024 | k24:Gaia EDR3 | 75.730 | 0.013 | gaiadr4_gaia_source | dr3_neighbourhood | +1.6 |
| UCAC3 223-23449 | 71.904 | 0.024 | k24:Gaia EDR3 | 71.918 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +0.5 |
| HD 283779 | 60.819 | 0.015 | k24:Gaia EDR3 | 60.802 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | -1.0 |
| 2MASSI J0445538-304820 | 61.936 | 0.148 | k24:Gaia EDR3 | 61.908 | 0.088 | gaiadr4_gaia_source | dr3_neighbourhood | -0.2 |
| LP 157-25 | 51.342 | 0.058 | k24:Gaia EDR3 | 51.313 | 0.022 | gaiadr4_gaia_source | dr3_neighbourhood | -0.5 |
| FBS 0444-113 A | 52.772 | 0.032 | k24:Gaia EDR3 | 52.686 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | -2.5 |
| FBS 0444-113 B | 52.849 | 0.039 | k24:Gaia EDR3 | 52.764 | 0.022 | gaiadr4_gaia_source | dr3_neighbourhood | -1.9 |
| 58 Eri | 75.529 | 0.054 | k24:Gaia EDR3 | 75.581 | 0.021 | gaiadr4_gaia_source | dr3_neighbourhood | +0.9 |
| 2MASS J04490464+5138412 | 54.374 | 0.099 | k24:Gaia EDR3 | 54.321 | 0.032 | gaiadr4_gaia_source | dr3_neighbourhood | -0.5 |
| HD 30876 | 56.537 | 0.014 | k24:Gaia EDR3 | 56.543 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +0.3 |
| G 85-19 | 79.039 | 0.025 | k24:Gaia EDR3 | 79.111 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +2.7 |
| 2MASS J04513734-5818519 | 57.362 | 0.043 | k24:Gaia EDR3 | 57.546 | 0.021 | gaiadr4_gaia_source | dr3_neighbourhood | +3.9 |
| Wolf 1539 | 80.562 | 0.024 | k24:Gaia EDR3 | 80.547 | 0.016 | gaiadr4_gaia_source | dr3_neighbourhood | -0.5 |
| LP 776-25 | 63.132 | 0.025 | k24:Gaia EDR3 | 63.144 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +0.5 |
| G 96-6 | 74.070 | 0.049 | k24:Gaia EDR3 | 74.060 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | -0.2 |
| G 247-39 | 54.283 | 0.021 | k24:Gaia EDR3 | 54.250 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | -1.5 |
| L 736-30 | 83.690 | 0.016 | k24:Gaia EDR3 | 83.707 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +1.0 |
| UCAC4 776-020002 | 50.997 | 0.021 | k24:Gaia EDR3 | 50.935 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | -2.7 |
| HD 31560 | 54.920 | 0.017 | k24:Gaia EDR3 | 54.947 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +1.4 |
| G 96-10 | 62.461 | 0.024 | k24:Gaia EDR3 | 62.495 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +1.3 |
| BD+49 1280 | 60.185 | 0.020 | k24:Gaia EDR3 | 60.285 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +4.5 |
| 2MASS J04593230-6153042 | 50.350 | 0.014 | k24:Gaia EDR3 | 50.368 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | +1.2 |
| 2MASS J05002100+0330501 | 75.608 | 0.291 | k24:Gaia EDR3 | 75.319 | 0.178 | gaiadr4_gaia_source | dr3_neighbourhood | -0.8 |
| GJ 3321 | 53.077 | 0.017 | k24:Gaia EDR3 | 53.078 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +0.0 |
| BD+52 911 B | 72.236 | 0.087 | k24:Gaia EDR3 | 72.206 | 0.041 | gaiadr4_gaia_source | dr3_neighbourhood | -0.3 |
| G 97-15 | 98.235 | 0.034 | k24:Gaia EDR3 | 98.203 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | -0.9 |
| UCAC4 672-033085 | 74.139 | 0.030 | k24:Gaia EDR3 | 74.093 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | -1.4 |
| UCAC4 211-005570 | 71.513 | 0.021 | k24:Gaia EDR3 | 71.437 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | -3.4 |
| zeta Dor | 85.523 | 0.075 | k24:Gaia EDR3 | 85.720 | 0.025 | gaiadr4_gaia_source | dr3_neighbourhood | +2.5 |
| CD-57 1079 | 85.530 | 0.015 | k24:Gaia EDR3 | 85.537 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +0.4 |
| 2MASS J05053461+4648017 | 56.844 | 0.598 | k24:Gaia EDR3 | 57.612 | 0.213 | gaiadr4_gaia_source | dr3_neighbourhood | +1.2 |
| LP 777-1 | 51.684 | 0.033 | k24:Gaia EDR3 | 51.738 | 0.024 | gaiadr4_gaia_source | dr3_neighbourhood | +1.3 |
| UCAC4 410-007810 | 52.460 | 0.021 | k24:Gaia EDR3 | 52.393 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | -3.0 |
| m Tau | 62.825 | 0.109 | k24:Gaia EDR3 | 62.689 | 0.043 | gaiadr4_gaia_source | dr3_neighbourhood | -1.2 |
| WISE J050854.88+331920.8 | 53.026 | 0.461 | k24:Gaia EDR3 | 52.864 | 0.254 | gaiadr4_gaia_source | dr3_neighbourhood | -0.3 |
| WISEA J051019.92+271355.3 | 97.319 | 0.071 | k24:Gaia EDR3 | 97.286 | 0.024 | gaiadr4_gaia_source | dr3_neighbourhood | -0.4 |
| G 86-28 | 80.335 | 0.033 | k24:Gaia EDR3 | 80.352 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | +0.5 |
| G 85-52 | 82.310 | 0.020 | k24:Gaia EDR3 | 82.277 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | -1.5 |
| G 96-29 B "Capella L" | 75.184 | 0.053 | k24:Gaia EDR3 | 74.998 | 0.033 | gaiadr4_gaia_source | dr3_neighbourhood | -2.9 |
| NLTT 14748 | 68.933 | 0.053 | k24:Gaia EDR3 | 68.941 | 0.019 | gaiadr4_gaia_source | dr3_neighbourhood | +0.1 |
| L 31-84 | 62.841 | 0.018 | k24:Gaia EDR3 | 62.846 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | +0.3 |
| LEHPM 2-183 | 59.470 | 0.078 | k24:Gaia EDR3 | 59.366 | 0.032 | gaiadr4_gaia_source | dr3_neighbourhood | -1.2 |
| LP 892-32 | 54.866 | 0.022 | k24:Gaia EDR3 | 54.915 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | +2.0 |
| lambda Aur | 79.602 | 0.101 | k24:Gaia EDR3 | 79.896 | 0.039 | gaiadr4_gaia_source | dr3_neighbourhood | +2.7 |
| 2MASS J05214793+1720341 | 60.128 | 0.017 | k24:Gaia EDR3 | 60.132 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +0.2 |
| 2MASSI J0523382-140302 | 78.527 | 0.147 | k24:Gaia EDR3 | 78.489 | 0.092 | gaiadr4_gaia_source | dr3_neighbourhood | -0.2 |
| 111 Tau A | 68.591 | 0.104 | k24:Gaia EDR3 | 68.498 | 0.040 | gaiadr4_gaia_source | dr3_neighbourhood | -0.8 |
| 111 Tau B | 68.766 | 0.025 | k24:Gaia EDR3 | 68.835 | 0.013 | gaiadr4_gaia_source | dr3_neighbourhood | +2.5 |
| HD 35650 | 57.271 | 0.015 | k24:Gaia EDR3 | 57.293 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +1.3 |
| HD 35854 | 55.986 | 0.017 | k24:Gaia EDR3 | 55.988 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +0.1 |
| CD-42 1943 B | 50.353 | 0.016 | k24:Gaia EDR3 | 50.349 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | -0.2 |
| UCAC3 78-13410 | 68.657 | 0.020 | k24:Gaia EDR3 | 68.685 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +1.2 |
| HD 36435 | 51.337 | 0.018 | k24:Gaia EDR3 | 51.334 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | -0.1 |
| Ross 41 | 97.887 | 0.029 | k24:Gaia EDR3 | 97.853 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | -1.1 |
| HD 36003 | 77.350 | 0.020 | k24:Gaia EDR3 | 77.394 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +2.0 |
| LP 417-213 | 58.199 | 0.022 | k24:Gaia EDR3 | 58.257 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +2.4 |
| LP 417-212 | 58.233 | 0.021 | k24:Gaia EDR3 | 58.267 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | +1.4 |
| Wolf 1450 | 57.761 | 0.023 | k24:Gaia EDR3 | 57.758 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | -0.1 |
| VZ Col | 52.196 | 0.012 | k24:Gaia EDR3 | 52.208 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | +0.8 |
| UCAC4 527-013657 | 50.831 | 0.032 | k24:Gaia EDR3 | 50.834 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +0.1 |
| CD-53 1213 | 55.206 | 0.014 | k24:Gaia EDR3 | 55.216 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +0.7 |
| LP 892-51 | 65.330 | 0.018 | k24:Gaia EDR3 | 65.251 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | -4.2 |
| Ross 46 | 83.971 | 0.023 | k24:Gaia EDR3 | 84.052 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +3.3 |
| 2MASS J05345844-1511439 | 50.567 | 0.130 | k24:Gaia EDR3 | 50.620 | 0.077 | gaiadr4_gaia_source | dr3_neighbourhood | +0.3 |
| LP 718-5 | 52.236 | 0.061 | k24:Gaia EDR3 | 52.192 | 0.028 | gaiadr4_gaia_source | dr3_neighbourhood | -0.6 |
| Wolf 1457 | 66.443 | 0.024 | k24:Gaia EDR3 | 66.355 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | -3.4 |
| PM J05366+1117 | 87.345 | 0.034 | k24:Gaia EDR3 | 87.465 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | +3.4 |
| pi Men | 54.682 | 0.035 | k24:Gaia EDR3 | 54.645 | 0.035 | gaiadr4_gaia_source | dr3_neighbourhood | -0.8 |
| WT 178 | 58.417 | 0.015 | k24:Gaia EDR3 | 58.445 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +1.7 |
| LSR J0539+4038 | 87.975 | 0.080 | k24:Gaia EDR3 | 88.223 | 0.028 | gaiadr4_gaia_source | dr3_neighbourhood | +2.9 |
| SDSSp J053951.99-005902.0 | 78.945 | 0.360 | k24:Gaia EDR3 | 78.567 | 0.217 | gaiadr4_gaia_source | dr3_neighbourhood | -0.9 |
| LSPM J0540+6417 | 57.307 | 0.129 | k24:Gaia EDR3 | 57.596 | 0.065 | gaiadr4_gaia_source | dr3_neighbourhood | +2.0 |
| USNO-A2.0 0975-01864840 | 63.732 | 0.026 | k24:Gaia EDR3 | 63.746 | 0.014 | gaiadr4_gaia_source | dr3_neighbourhood | +0.5 |
| HD 37394 | 81.499 | 0.025 | k24:Gaia EDR3 | 81.522 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +0.9 |
| HD 233153 | 81.464 | 0.023 | k24:Gaia EDR3 | 81.491 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +1.1 |
| LP 658-44 | 77.084 | 0.023 | k24:Gaia EDR3 | 77.150 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +2.6 |
| LP 893-17 | 55.995 | 0.018 | k24:Gaia EDR3 | 55.972 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | -1.2 |
| LP 658-33 | 56.927 | 0.018 | k24:Gaia EDR3 | 56.946 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +1.0 |
| beta Pic | 50.931 | 0.148 | k24:Gaia EDR3 | 51.349 | 0.040 | gaiadr4_gaia_source | dr3_neighbourhood | +2.7 |
| CD-36 2458 | 68.971 | 0.014 | k24:Gaia EDR3 | 68.963 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | -0.5 |
| HD 38858 | 65.745 | 0.031 | k24:Gaia EDR3 | 65.799 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +1.7 |
| EGGR 248 | 89.112 | 0.021 | k24:Gaia EDR3 | 89.145 | 0.015 | gaiadr4_gaia_source | dr3_neighbourhood | +1.3 |
| Gaia DR2 265201384281320448 | 50.650 | 0.057 | k24:Gaia EDR3 | 50.712 | 0.029 | gaiadr4_gaia_source | dr3_neighbourhood | +1.0 |
| WOH G 618 | 87.680 | 0.027 | k24:Gaia EDR3 | 87.699 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +0.7 |
| HD 40307 | 77.326 | 0.017 | k24:Gaia EDR3 | 77.308 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | -1.0 |
| UCAC4 398-010797 | 65.410 | 0.023 | k24:Gaia EDR3 | 65.470 | 0.016 | gaiadr4_gaia_source | dr3_neighbourhood | +2.1 |
| LP 837-53 | 71.261 | 0.017 | k24:Gaia EDR3 | 71.261 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +0.0 |
| WISEA J055600.48+154559.3 | 52.759 | 0.033 | k24:Gaia EDR3 | 52.791 | 0.019 | gaiadr4_gaia_source | dr3_neighbourhood | +0.8 |
| eta Lep | 66.857 | 0.176 | k24:Gaia EDR3 | 67.086 | 0.052 | gaiadr4_gaia_source | dr3_neighbourhood | +1.2 |
| UCAC4 399-010233 | 62.840 | 0.023 | k24:Gaia EDR3 | 62.798 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | -1.7 |
| 2MASS J05565722+1144333 | 70.315 | 0.043 | k24:Gaia EDR3 | 70.411 | 0.015 | gaiadr4_gaia_source | dr3_neighbourhood | +2.1 |
| 2MASS J05591914-1404488 | 95.271 | 0.718 | k24:Gaia EDR3 | 95.695 | 0.405 | gaiadr4_gaia_source | dr3_neighbourhood | +0.5 |
| G 192-11 | 74.140 | 0.017 | k24:Gaia EDR3 | 74.149 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +0.5 |
| G 192-12 | 74.205 | 0.025 | k24:Gaia EDR3 | 74.162 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | -1.7 |
| G 249-28 | 50.408 | 0.024 | k24:Gaia EDR3 | 50.359 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | -1.9 |
| G 249-27 | 50.390 | 0.021 | k24:Gaia EDR3 | 50.344 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | -2.0 |
| UCAC4 516-019538 | 53.273 | 0.024 | k24:Gaia EDR3 | 53.256 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | -0.6 |
| LP 779-10 | 66.516 | 0.019 | k24:Gaia EDR3 | 66.449 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | -3.2 |
| G 249-32 | 52.888 | 0.021 | k24:Gaia EDR3 | 52.932 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +1.9 |
| LSR J0602+3910 | 85.757 | 0.126 | k24:Gaia EDR3 | 85.710 | 0.069 | gaiadr4_gaia_source | dr3_neighbourhood | -0.3 |
| LP 719-10 | 65.359 | 0.035 | k24:Gaia EDR3 | 65.460 | 0.016 | gaiadr4_gaia_source | dr3_neighbourhood | +2.6 |
| V1386 Ori | 63.407 | 0.027 | k24:Gaia EDR3 | 63.444 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +1.3 |
| LP 838-16 | 87.702 | 0.019 | k24:Gaia EDR3 | 87.704 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +0.1 |
| L 524-9 | 62.483 | 0.020 | k24:Gaia EDR3 | 62.428 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | -2.6 |
| TYC 8109-1577-1 | 52.624 | 0.011 | k24:Gaia EDR3 | 52.630 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | +0.4 |
| alpha Men A | 97.916 | 0.057 | k24:Gaia EDR3 | 97.948 | 0.019 | gaiadr4_gaia_source | dr3_neighbourhood | +0.5 |
| 2MASS J06104503-3346226 | 58.454 | 0.038 | k24:Gaia EDR3 | 58.551 | 0.017 | gaiadr4_gaia_source | dr3_neighbourhood | +2.4 |
| L 380-8 | 89.371 | 0.021 | k24:Gaia EDR3 | 89.375 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +0.2 |
| GSC 00143-02035 | 54.224 | 0.027 | k24:Gaia EDR3 | 54.132 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | -3.2 |
| HD 42807 | 53.765 | 0.032 | k24:Gaia EDR3 | 53.749 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | -0.5 |
| HD 43162 A | 59.885 | 0.019 | k24:Gaia EDR3 | 59.901 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +0.8 |
| HD 43162 C | 59.990 | 0.022 | k24:Gaia EDR3 | 59.937 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | -2.2 |
| G 192-22 | 67.601 | 0.024 | k24:Gaia EDR3 | 67.630 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +1.1 |
| LP 779-34 | 77.536 | 0.020 | k24:Gaia EDR3 | 77.515 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | -0.9 |
| k Ori | 51.052 | 0.097 | k24:Gaia EDR3 | 51.046 | 0.040 | gaiadr4_gaia_source | dr3_neighbourhood | -0.1 |
| L 524-15 | 72.874 | 0.016 | k24:Gaia EDR3 | 72.859 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | -0.8 |
| Ross 417 | 59.484 | 0.023 | k24:Gaia EDR3 | 59.485 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +0.1 |
| UCAC3 82-18720 | 85.910 | 0.017 | k24:Gaia EDR3 | 85.861 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | -2.8 |
| TYC 6514-1723-1 | 53.027 | 0.015 | k24:Gaia EDR3 | 53.032 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +0.3 |
| 2MASS J06244595-4521548 | 82.025 | 0.358 | k24:Gaia EDR3 | 82.208 | 0.217 | gaiadr4_gaia_source | dr3_neighbourhood | +0.4 |
| G 192-26 | 50.454 | 0.024 | k24:Gaia EDR3 | 50.455 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +0.0 |
| EUVE J0625-60.0 | 74.422 | 0.018 | k24:Gaia EDR3 | 74.454 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +1.6 |
| UCAC4 601-033776 | 54.093 | 0.018 | k24:Gaia EDR3 | 54.110 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +0.8 |
| L 182-44 | 65.722 | 0.013 | k24:Gaia EDR3 | 65.770 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | +3.4 |
| G 103-41 | 52.348 | 0.021 | k24:Gaia EDR3 | 52.282 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | -2.8 |
| G 110-2 | 56.643 | 0.030 | k24:Gaia EDR3 | 56.517 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | -3.9 |
| LP 780-32 A | 63.430 | 0.590 | k24:Riedel2018 | 64.664 | 0.221 | gaiadr4_gaia_source | dr3_neighbourhood | +2.0 |
| LP 780-32 B | 65.308 | 0.325 | k24:Gaia EDR3 | 62.834 | 0.195 | gaiadr4_gaia_source | dr3_neighbourhood | -6.5 |
| CD-55 1514 | 75.949 | 0.010 | k24:Gaia EDR3 | 75.962 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | +1.2 |
| BD-05 1737 | 84.797 | 0.017 | k24:Gaia EDR3 | 84.854 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +3.0 |
| HD 47752 | 57.945 | 0.023 | k24:Gaia EDR3 | 57.982 | 0.013 | gaiadr4_gaia_source | dr3_neighbourhood | +1.4 |
| 2MASS J06411840-4322329 | 51.167 | 0.156 | k24:Gaia EDR3 | 51.184 | 0.087 | gaiadr4_gaia_source | dr3_neighbourhood | +0.1 |
| UPM J0641+1226 | 50.336 | 0.024 | k24:Gaia EDR3 | 50.407 | 0.013 | gaiadr4_gaia_source | dr3_neighbourhood | +2.6 |
| G 108-21 | 65.975 | 0.030 | k24:Gaia EDR3 | 66.025 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | +1.5 |
| G 108-22 | 66.060 | 0.032 | k24:Gaia EDR3 | 66.022 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | -1.1 |
| 2MASS J06422703-6707193 | 74.184 | 0.026 | k24:Gaia EDR3 | 74.263 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +2.8 |
| WISE J064336.71-022315.4 | 71.303 | 1.180 | k24:Gaia EDR3 | 71.010 | 0.752 | gaiadr4_gaia_source | dr3_neighbourhood | -0.2 |
| L 597-18 | 58.141 | 0.017 | k24:Gaia EDR3 | 58.132 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | -0.5 |
| G 192-39 A | 53.029 | 0.026 | k24:Gaia EDR3 | 53.013 | 0.025 | gaiadr4_gaia_source | dr3_neighbourhood | -0.4 |
| G 192-39 B | 52.905 | 0.058 | k24:Gaia EDR3 | 52.943 | 0.058 | gaiadr4_gaia_source | dr3_neighbourhood | +0.5 |
| xi Gem | 54.189 | 0.237 | k24:Gaia EDR3 | 54.733 | 0.077 | gaiadr4_gaia_source | dr3_neighbourhood | +2.2 |
| HD 46588 A | 54.938 | 0.059 | k24:Gaia EDR3 | 55.012 | 0.020 | gaiadr4_gaia_source | cone (0.00" at J2017.5) | +1.2 |
| LP 839-29 | 59.959 | 0.033 | k24:Gaia EDR3 | 59.951 | 0.016 | gaiadr4_gaia_source | dr3_neighbourhood | -0.2 |
| psi05 Aur | 60.202 | 0.086 | k24:Gaia EDR3 | 60.338 | 0.031 | gaiadr4_gaia_source | dr3_neighbourhood | +1.5 |
| EGGR 484 | 55.268 | 0.037 | k24:Gaia EDR3 | 55.296 | 0.025 | gaiadr4_gaia_source | dr3_neighbourhood | +0.6 |
| LAWD 23 | 58.534 | 0.044 | k24:Gaia EDR3 | 58.498 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | -0.8 |
| TYC 5383-675-1 | 58.582 | 0.017 | k24:Gaia EDR3 | 58.627 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +2.4 |
| VB 16 | 69.202 | 0.029 | k24:Gaia EDR3 | 69.082 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | -3.9 |
| HD 48948 | 59.393 | 0.025 | k24:Gaia EDR3 | 59.417 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | +0.8 |
| HD 49601 | 53.632 | 0.018 | k24:Gaia EDR3 | 53.678 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +2.2 |
| CD-26 3506 | 56.627 | 0.015 | k24:Gaia EDR3 | 56.654 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +1.6 |
| DENIS J065219.7-253450 | 62.255 | 0.094 | k24:Gaia EDR3 | 62.260 | 0.055 | gaiadr4_gaia_source | dr3_neighbourhood | +0.0 |
| 37 Gem | 57.456 | 0.091 | k24:Gaia EDR3 | 57.402 | 0.017 | gaiadr4_gaia_source | dr3_neighbourhood | -0.6 |
| HD 266611 | 52.977 | 0.018 | k24:Gaia EDR3 | 53.023 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +2.2 |
| L 454-9 | 60.558 | 0.018 | k24:Gaia EDR3 | 60.580 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | +1.0 |
| G 250-31 B | 87.242 | 0.134 | k24:Gaia EDR3 | 87.596 | 0.109 | gaiadr4_gaia_source | dr3_neighbourhood | +2.1 |
| HD 53143 | 54.525 | 0.015 | k24:Gaia EDR3 | 54.553 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | +1.8 |
| 2MASS J06595620-6145001 | 54.105 | 0.025 | k24:Gaia EDR3 | 54.141 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +1.4 |
| EGGR 485 | 50.970 | 0.053 | k24:Gaia EDR3 | 50.983 | 0.042 | gaiadr4_gaia_source | dr3_neighbourhood | +0.2 |
| HD 52919 | 52.319 | 0.019 | k24:Gaia EDR3 | 52.359 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | +1.7 |
| LP 255-11 | 75.346 | 0.028 | k24:Gaia EDR3 | 75.333 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | -0.4 |
| G 251-19 | 59.309 | 0.023 | k24:Gaia EDR3 | 59.305 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | -0.1 |
| HD 52711 | 52.771 | 0.044 | k24:Gaia EDR3 | 52.800 | 0.014 | gaiadr4_gaia_source | dr3_neighbourhood | +0.6 |
| HD 53705 | 58.619 | 0.048 | k24:Gaia EDR3 | 58.613 | 0.014 | gaiadr4_gaia_source | dr3_neighbourhood | -0.1 |
| HD 53706 | 58.618 | 0.013 | k24:Gaia EDR3 | 58.613 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | -0.3 |
| G 250-33 | 61.143 | 0.020 | k24:Gaia EDR3 | 61.128 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | -0.7 |
| 2MASS J07043449+1657273 | 50.120 | 0.023 | k24:Gaia EDR3 | 50.112 | 0.013 | gaiadr4_gaia_source | dr3_neighbourhood | -0.3 |
| UCAC4 400-021119 | 58.494 | 0.022 | k24:Gaia EDR3 | 58.513 | 0.013 | gaiadr4_gaia_source | dr3_neighbourhood | +0.8 |
| G 108-52 | 51.605 | 0.027 | k24:Gaia EDR3 | 51.594 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | -0.4 |
| G 107-48 | 94.220 | 0.025 | k24:Gaia EDR3 | 94.170 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | -1.9 |
| G 250-34 | 52.720 | 0.103 | k24:Gaia EDR3 | 53.182 | 0.064 | gaiadr4_gaia_source | dr3_neighbourhood | +3.8 |
| LP 840-16 | 59.867 | 0.015 | k24:Gaia EDR3 | 59.906 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +2.3 |
| SCR J0708-6706 | 58.961 | 0.031 | k24:Gaia EDR3 | 58.942 | 0.021 | gaiadr4_gaia_source | dr3_neighbourhood | -0.5 |
| UCAC4 407-024595 | 51.720 | 0.026 | k24:Gaia EDR3 | 51.693 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | -1.0 |
| 2MASS J07110095-3824460 | 62.916 | 0.036 | k24:Gaia EDR3 | 62.932 | 0.015 | gaiadr4_gaia_source | dr3_neighbourhood | +0.4 |
| RX J0711.2-2117 A | 50.351 | 0.015 | k24:Gaia EDR3 | 50.415 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +3.6 |
| RX J0711.2-2117 B | 50.398 | 0.016 | k24:Gaia EDR3 | 50.390 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | -0.4 |
| L 239-39 | 54.176 | 0.016 | k24:Gaia EDR3 | 54.186 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | +0.6 |
| HD 56533 | 51.054 | 0.016 | k24:Gaia EDR3 | 51.035 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | -1.1 |
| RX J0713.1-0511 | 87.007 | 0.025 | k24:Gaia EDR3 | 87.056 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +1.8 |
| LSPM J0714+3702 | 63.414 | 0.139 | k24:Gaia EDR3 | 63.141 | 0.047 | gaiadr4_gaia_source | dr3_neighbourhood | -1.9 |
| HD 55575 | 59.341 | 0.053 | k24:Gaia EDR3 | 59.327 | 0.025 | gaiadr4_gaia_source | dr3_neighbourhood | -0.2 |
| WISEA J071552.38-114532.9 | 55.529 | 0.301 | k24:Gaia EDR3 | 55.500 | 0.206 | gaiadr4_gaia_source | dr3_neighbourhood | -0.1 |
| G 87-32 | 65.476 | 0.029 | k24:Gaia EDR3 | 65.441 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | -1.1 |
| SCR J0717-0501 | 89.820 | 0.029 | k24:Gaia EDR3 | 89.819 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | -0.0 |
| TYC 4618-116-1 | 80.024 | 0.016 | k24:Gaia EDR3 | 80.027 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | +0.2 |
| delta Gem B | 53.951 | 0.045 | k24:Gaia EDR3 | 54.053 | 0.022 | gaiadr4_gaia_source | dr3_neighbourhood | +2.0 |
| L 136-37 | 89.197 | 0.015 | k24:Gaia EDR3 | 89.213 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | +1.0 |
| G 107-65 | 58.903 | 0.022 | k24:Gaia EDR3 | 58.921 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +0.8 |
| L 136-1 | 51.034 | 0.015 | k24:Gaia EDR3 | 51.060 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | +1.6 |
| UPM J0726-3033 | 52.961 | 0.012 | k24:Gaia EDR3 | 53.001 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +2.7 |
| G 112-21 | 85.218 | 0.052 | k24:Gaia EDR3 | 85.174 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | -0.8 |
| CD-29 4446 C | 65.318 | 0.024 | k24:Gaia EDR3 | 65.322 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | +0.2 |
| V376 Gem | 55.186 | 0.023 | k24:Gaia EDR3 | 55.209 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +0.9 |
| UPM J0730-2831 | 55.391 | 0.021 | k24:Gaia EDR3 | 55.431 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +1.7 |
| G 107-69 | 88.723 | 0.030 | k24:Gaia EDR3 | 88.600 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | -4.0 |
| 2MASS J07312949+0249084 | 56.443 | 0.063 | k24:Gaia EDR3 | 56.463 | 0.024 | gaiadr4_gaia_source | dr3_neighbourhood | +0.3 |
| Ross 989 | 83.400 | 0.026 | k24:Gaia EDR3 | 83.430 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +1.1 |
| L 456-27 | 65.267 | 0.015 | k24:Gaia EDR3 | 65.238 | 0.005 | gaiadr4_gaia_source | dr3_neighbourhood | -1.8 |
| EGGR 321 | 50.064 | 0.039 | k24:Gaia EDR3 | 50.063 | 0.026 | gaiadr4_gaia_source | dr3_neighbourhood | -0.0 |
| G 112-27 | 64.004 | 0.027 | k24:Gaia EDR3 | 64.060 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +1.9 |
| G 234-5 | 84.700 | 0.017 | k24:Gaia EDR3 | 84.702 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +0.1 |
| GJ 3452 | 78.163 | 0.021 | k24:Gaia EDR3 | 78.191 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +1.3 |
| L 240-16 | 61.352 | 0.016 | k24:Gaia EDR3 | 61.381 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | +1.7 |
| UCAC4 298-027351 | 72.070 | 0.018 | k24:Gaia EDR3 | 71.970 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | -5.2 |
| L 528-16 | 64.886 | 0.013 | k24:Gaia EDR3 | 64.862 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | -1.7 |
| LSPM J0738+2400 | 51.556 | 0.031 | k24:Gaia EDR3 | 51.555 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | -0.0 |
| LP 783-1 | 95.663 | 0.021 | k24:Gaia EDR3 | 95.731 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +2.9 |
| 2MASS J07385081+1829205 | 54.400 | 0.051 | k24:Gaia EDR3 | 54.447 | 0.019 | gaiadr4_gaia_source | dr3_neighbourhood | +0.9 |
| BD+02 1729 | 66.337 | 0.021 | k24:Gaia EDR3 | 66.409 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +3.1 |
| HD 61606 A | 71.032 | 0.024 | k24:Gaia EDR3 | 71.089 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +2.1 |
| HD 61606 B | 70.992 | 0.025 | k24:Gaia EDR3 | 71.107 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +4.2 |
| LP 423-14 | 53.586 | 0.089 | k24:Gaia EDR3 | 53.657 | 0.036 | gaiadr4_gaia_source | dr3_neighbourhood | +0.7 |
| VB 3 | 64.818 | 0.035 | k24:Gaia EDR3 | 64.916 | 0.025 | gaiadr4_gaia_source | dr3_neighbourhood | +2.3 |
| UCAC3 281-106425 | 70.877 | 0.025 | k24:Gaia EDR3 | 70.861 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | -0.6 |
| Wolf 1421 | 68.033 | 0.022 | k24:Gaia EDR3 | 68.050 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +0.7 |
| UCAC4 434-042012 | 57.827 | 0.152 | k24:Gaia EDR3 | 58.496 | 0.108 | gaiadr4_gaia_source | dr3_neighbourhood | +3.6 |
| EGGR 427 | 55.105 | 0.056 | k24:Gaia EDR3 | 55.081 | 0.040 | gaiadr4_gaia_source | dr3_neighbourhood | -0.3 |
| EGGR 426 | 54.968 | 0.061 | k24:Gaia EDR3 | 55.146 | 0.041 | gaiadr4_gaia_source | dr3_neighbourhood | +2.4 |
| DENIS-P J0751164-253043 | 56.416 | 0.119 | k24:Gaia EDR3 | 56.461 | 0.069 | gaiadr4_gaia_source | dr3_neighbourhood | +0.3 |
| G 50-6 | 67.621 | 0.019 | k24:Gaia EDR3 | 67.630 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | +0.4 |
| 212 Pup A | 54.563 | 0.067 | k24:Gaia EDR3 | 54.567 | 0.024 | gaiadr4_gaia_source | dr3_neighbourhood | +0.1 |
| 212 Pup B | 54.553 | 0.020 | k24:Gaia EDR3 | 54.543 | 0.013 | gaiadr4_gaia_source | dr3_neighbourhood | -0.4 |
| LP 423-31 | 52.963 | 0.052 | k24:Gaia EDR3 | 53.090 | 0.023 | gaiadr4_gaia_source | dr3_neighbourhood | +2.2 |
| TYC 7123-2151-1 | 60.046 | 0.017 | k24:Gaia EDR3 | 60.062 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +0.8 |
| CD-24 6144 | 56.236 | 0.013 | k24:Gaia EDR3 | 56.253 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +1.2 |
| SCR J0753-2524 | 56.123 | 0.036 | k24:Gaia EDR3 | 56.204 | 0.024 | gaiadr4_gaia_source | dr3_neighbourhood | +1.9 |
| 2MASS J07545484-3809381 | 80.257 | 0.024 | k24:Gaia EDR3 | 80.298 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +1.6 |
| G 253-6 | 76.385 | 0.019 | k24:Gaia EDR3 | 76.373 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | -0.6 |
| HD 62613 | 58.292 | 0.020 | k24:Gaia EDR3 | 58.342 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +2.4 |
| L 313-6 | 51.648 | 0.016 | k24:Gaia EDR3 | 51.685 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | +2.1 |
| HD 65907 A | 61.836 | 0.042 | k24:Gaia EDR3 | 61.899 | 0.013 | gaiadr4_gaia_source | dr3_neighbourhood | +1.5 |
| HD 65486 A | 54.157 | 0.018 | k24:Gaia EDR3 | 54.175 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +0.9 |
| G 50-12 | 76.281 | 0.026 | k24:Gaia EDR3 | 76.185 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | -3.5 |
| G 193-81 | 62.467 | 0.030 | k24:Gaia EDR3 | 62.403 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | -2.0 |
| HD 65583 | 58.530 | 0.019 | k24:Gaia EDR3 | 58.570 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +1.9 |
| HD 67199 | 57.866 | 0.017 | k24:Gaia EDR3 | 57.873 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +0.4 |
| UCAC3 48-32626 | 57.852 | 0.017 | k24:Gaia EDR3 | 57.858 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | +0.3 |
| LP 664-13 | 61.259 | 0.027 | k24:Gaia EDR3 | 61.310 | 0.014 | gaiadr4_gaia_source | dr3_neighbourhood | +1.7 |
| 2MASS J08054616-5912504 | 59.784 | 0.013 | k24:Gaia EDR3 | 59.819 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +2.3 |
| BD+26 1715 | 54.572 | 0.021 | k24:Gaia EDR3 | 54.578 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +0.3 |
| G 90-44 | 56.592 | 0.028 | k24:Gaia EDR3 | 56.468 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | -4.1 |
| L 97-3 A | 51.997 | 0.014 | k24:Gaia EDR3 | 52.021 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +1.5 |
| G 111-56 | 50.355 | 0.028 | k24:Gaia EDR3 | 50.355 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +0.0 |
| LP 310-34 | 52.746 | 0.092 | k24:Gaia EDR3 | 52.703 | 0.046 | gaiadr4_gaia_source | dr3_neighbourhood | -0.4 |
| rho Pup | 51.400 | 0.244 | k24:Gaia EDR3 | 50.761 | 0.085 | gaiadr4_gaia_source | dr3_neighbourhood | -2.5 |
| LP 89-101 | 64.434 | 0.030 | k24:Gaia EDR3 | 64.463 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +0.9 |
| L 242-66 | 61.899 | 0.016 | k24:Gaia EDR3 | 61.907 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +0.5 |
| TYC 5430-1154-1 | 50.451 | 0.018 | k24:Gaia EDR3 | 50.492 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +2.1 |
| NLTT 19068 | 51.675 | 0.023 | k24:Gaia EDR3 | 51.710 | 0.014 | gaiadr4_gaia_source | dr3_neighbourhood | +1.3 |
| UPM J0812-3529 | 89.506 | 0.015 | k24:Gaia EDR3 | 89.519 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +0.7 |
| L 34-16 | 63.989 | 0.016 | k24:Gaia EDR3 | 64.079 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | +5.2 |
| G 251-58 | 66.715 | 0.017 | k24:Gaia EDR3 | 66.741 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +1.4 |
| G 111-64 | 58.464 | 0.028 | k24:Gaia EDR3 | 58.511 | 0.018 | gaiadr4_gaia_source | dr3_neighbourhood | +1.4 |
| HD 68834 | 51.974 | 0.025 | k24:Gaia EDR3 | 52.024 | 0.014 | gaiadr4_gaia_source | dr3_neighbourhood | +1.8 |
| L 98-59 | 94.266 | 0.015 | k24:Gaia EDR3 | 94.294 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | +1.7 |
| HD 69830 | 79.495 | 0.040 | k24:Gaia EDR3 | 79.585 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | +2.1 |
| alpha Cha | 51.317 | 0.098 | k24:Gaia EDR3 | 51.534 | 0.030 | gaiadr4_gaia_source | dr3_neighbourhood | +2.1 |
| SCR J0818-3110 | 51.651 | 0.024 | k24:Gaia EDR3 | 51.682 | 0.017 | gaiadr4_gaia_source | dr3_neighbourhood | +1.1 |
| chi Cnc | 54.875 | 0.091 | k24:Gaia EDR3 | 54.940 | 0.035 | gaiadr4_gaia_source | dr3_neighbourhood | +0.7 |
| SCR J0821-6703 | 93.672 | 0.019 | k24:Gaia EDR3 | 93.678 | 0.015 | gaiadr4_gaia_source | dr3_neighbourhood | +0.3 |
| LP 425-176 | 54.749 | 0.033 | k24:Gaia EDR3 | 54.825 | 0.016 | gaiadr4_gaia_source | dr3_neighbourhood | +2.0 |
| 2MASSI J0825196+211552 | 92.601 | 0.822 | k24:Gaia EDR3 | 91.406 | 0.630 | gaiadr4_gaia_source | dr3_neighbourhood | -1.2 |
| UCAC4 323-049945 | 60.581 | 0.023 | k24:Gaia EDR3 | 60.525 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | -2.4 |
| SSSPM J0829-1309 | 85.601 | 0.143 | k24:Gaia EDR3 | 85.900 | 0.072 | gaiadr4_gaia_source | dr3_neighbourhood | +1.9 |
| UCAC4 470-039415 | 54.281 | 0.031 | k24:Gaia EDR3 | 54.336 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +1.7 |
| SDSSp J083008.12+482847.4 | 80.629 | 2.113 | k24:Gaia EDR3 | 79.173 | 0.844 | gaiadr4_gaia_source | dr3_neighbourhood | -0.6 |
| LP 485-17 | 59.806 | 0.075 | k24:Gaia EDR3 | 59.800 | 0.039 | gaiadr4_gaia_source | dr3_neighbourhood | -0.1 |
| LP 725-15 | 58.910 | 0.020 | k24:Gaia EDR3 | 58.983 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +3.2 |
| G 252-13 | 68.214 | 0.024 | k24:Gaia EDR3 | 68.179 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | -1.4 |
| G 253-13 | 51.921 | 0.019 | k24:Gaia EDR3 | 51.915 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | -0.3 |
| HD 72673 | 82.208 | 0.018 | k24:Gaia EDR3 | 82.187 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | -1.1 |
| 2MASS J08334323-5336417 | 50.379 | 0.049 | k24:Gaia EDR3 | 50.541 | 0.026 | gaiadr4_gaia_source | dr3_neighbourhood | +3.0 |
| G 113-46 | 74.414 | 0.028 | k24:Gaia EDR3 | 74.419 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +0.1 |
| UCAC4 280-042698 | 58.934 | 0.042 | k24:Gaia EDR3 | 58.895 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | -0.9 |
| G 234-37 | 76.937 | 0.017 | k24:Gaia EDR3 | 76.893 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | -2.4 |
| G 9-11 | 56.112 | 0.025 | k24:Gaia EDR3 | 56.150 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +1.4 |
| UCAC4 468-040412 | 52.934 | 0.029 | k24:Gaia EDR3 | 52.939 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +0.1 |
| pi01 UMa | 69.258 | 0.049 | k24:Gaia EDR3 | 69.325 | 0.015 | gaiadr4_gaia_source | dr3_neighbourhood | +1.3 |
| LP 321-16 | 51.191 | 0.017 | k24:Gaia EDR3 | 51.245 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +2.7 |
| HD 73667 | 54.251 | 0.022 | k24:Gaia EDR3 | 54.292 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | +1.6 |
| UCAC4 608-044702 | 89.070 | 0.031 | k24:Gaia EDR3 | 89.111 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +1.3 |
| AZ Cnc | 73.857 | 0.067 | k24:Gaia EDR3 | 73.899 | 0.023 | gaiadr4_gaia_source | dr3_neighbourhood | +0.6 |
| UPM J0840-3832 | 62.315 | 0.018 | k24:Gaia EDR3 | 62.354 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +2.0 |
| G 46-2 | 64.705 | 0.021 | k24:Gaia EDR3 | 64.767 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +2.6 |
| LP 726-1 | 67.522 | 0.033 | k24:Gaia EDR3 | 67.573 | 0.024 | gaiadr4_gaia_source | dr3_neighbourhood | +1.3 |
| WISEA J084310.32-465925.1 | 64.273 | 0.014 | k24:Gaia EDR3 | 64.303 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +1.9 |
| HD 74576 | 89.352 | 0.015 | k24:Gaia EDR3 | 89.369 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +1.0 |
| UCAC4 210-027908 | 68.701 | 0.017 | k24:Gaia EDR3 | 68.712 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | +0.6 |
| L 315-66 | 60.671 | 0.020 | k24:Gaia EDR3 | 60.693 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +1.0 |
| 2MASSI J0847287-153237 | 57.511 | 0.205 | k24:Gaia EDR3 | 57.625 | 0.119 | gaiadr4_gaia_source | dr3_neighbourhood | +0.5 |
| G 234-47 | 56.669 | 0.017 | k24:Gaia EDR3 | 56.708 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +1.9 |
| LP 209-59 | 60.832 | 0.033 | k24:Gaia EDR3 | 60.862 | 0.016 | gaiadr4_gaia_source | dr3_neighbourhood | +0.8 |
| UCAC3 124-114097 | 57.658 | 0.019 | k24:Gaia EDR3 | 57.637 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | -1.0 |
| Ross 622 | 59.841 | 0.031 | k24:Gaia EDR3 | 59.825 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | -0.5 |
| BD+66 582 | 60.614 | 0.014 | k24:Gaia EDR3 | 60.629 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +0.9 |
| rho01 Cnc A | 79.448 | 0.043 | k24:Gaia EDR3 | 79.498 | 0.027 | gaiadr4_gaia_source | dr3_neighbourhood | +1.0 |
| rho01 Cnc B | 79.656 | 0.048 | k24:Gaia EDR3 | 79.642 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | -0.3 |
| L 460-126 | 57.911 | 0.020 | k24:Gaia EDR3 | 57.901 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | -0.5 |
| L 820-19 A | 64.936 | 0.150 | k24:Gaia EDR3 | 65.707 | 0.048 | gaiadr4_gaia_source | dr3_neighbourhood | +4.9 |
| LP 666-11 | 51.142 | 0.048 | k24:Gaia EDR3 | 51.334 | 0.021 | gaiadr4_gaia_source | dr3_neighbourhood | +3.6 |
| HD 76151 | 59.359 | 0.041 | k24:Gaia EDR3 | 59.321 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | -0.9 |
| L 63-18 | 56.893 | 0.012 | k24:Gaia EDR3 | 56.938 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +3.1 |
| L 139-24 | 52.116 | 0.016 | k24:Gaia EDR3 | 52.087 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | -1.7 |
| SDSSp J085758.45+570851.4 | 72.720 | 0.730 | k24:Gaia EDR3 | 71.860 | 0.469 | gaiadr4_gaia_source | dr3_neighbourhood | -1.0 |
| L 532-21 | 53.114 | 0.022 | k24:Gaia EDR3 | 53.067 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | -2.1 |
| LP 606-32 | 54.780 | 0.047 | k24:Gaia EDR3 | 54.798 | 0.034 | gaiadr4_gaia_source | dr3_neighbourhood | +0.3 |
| 2MASS J08594029+1145325 | 53.819 | 0.122 | k24:Gaia EDR3 | 53.776 | 0.069 | gaiadr4_gaia_source | dr3_neighbourhood | -0.3 |
| G 252-25 | 69.457 | 0.025 | k24:Gaia EDR3 | 69.393 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | -2.5 |
| UCAC3 331-28458 | 56.164 | 0.017 | k24:Gaia EDR3 | 56.187 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +1.2 |
| G 115-42 | 99.165 | 0.036 | k24:Gaia EDR3 | 99.093 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | -1.9 |
| G 194-50 | 51.084 | 0.032 | k24:Gaia EDR3 | 50.999 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | -2.5 |
| UPM J0901-6526 | 55.762 | 0.015 | k24:Gaia EDR3 | 55.767 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +0.3 |
| G 234-53 | 81.362 | 0.024 | k24:Gaia EDR3 | 81.339 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | -0.9 |
| G 194-52 | 53.659 | 0.028 | k24:Gaia EDR3 | 53.572 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | -2.9 |
| LP 726-37 | 54.754 | 0.023 | k24:Gaia EDR3 | 54.800 | 0.013 | gaiadr4_gaia_source | dr3_neighbourhood | +1.7 |
| BD-08 2582 | 68.976 | 0.018 | k24:Gaia EDR3 | 68.989 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +0.6 |
| UCAC4 406-048498 | 69.007 | 0.037 | k24:Gaia EDR3 | 69.081 | 0.020 | gaiadr4_gaia_source | dr3_neighbourhood | +1.8 |
| LP 845-23 | 65.218 | 0.047 | k24:Gaia EDR3 | 65.210 | 0.019 | gaiadr4_gaia_source | dr3_neighbourhood | -0.2 |
| 2MASSI J0908380+503208 | 95.929 | 0.549 | k24:Gaia EDR3 | 95.152 | 0.333 | gaiadr4_gaia_source | dr3_neighbourhood | -1.2 |
| HD 78366 | 52.771 | 0.031 | k24:Gaia EDR3 | 52.772 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +0.0 |
| UCAC3 129-126893 | 52.920 | 0.021 | k24:Gaia EDR3 | 52.892 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | -1.3 |
| 2MASS J09141746-4134383 | 82.460 | 0.019 | k24:Gaia EDR3 | 82.497 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +1.8 |
| EGGR 250 | 97.345 | 0.022 | k24:Gaia EDR3 | 97.390 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +1.8 |
| UCAC3 184-100907 | 63.891 | 0.028 | k24:Gaia EDR3 | 63.978 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +3.0 |
| L 749-34 | 74.388 | 0.018 | k24:Gaia EDR3 | 74.369 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | -0.9 |
| L 140-119 | 51.919 | 0.021 | k24:Gaia EDR3 | 52.010 | 0.014 | gaiadr4_gaia_source | dr3_neighbourhood | +3.6 |
| L 188-9 | 65.747 | 0.016 | k24:Gaia EDR3 | 65.756 | 0.005 | gaiadr4_gaia_source | dr3_neighbourhood | +0.6 |
| G 195-22 | 64.237 | 0.020 | k24:Gaia EDR3 | 64.228 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | -0.4 |
| G 115-69 | 51.727 | 0.021 | k24:Gaia EDR3 | 51.731 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +0.2 |
| G 115-68 | 51.737 | 0.020 | k24:Gaia EDR3 | 51.720 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | -0.8 |
| LP 313-42 | 53.227 | 0.029 | k24:Gaia EDR3 | 53.297 | 0.015 | gaiadr4_gaia_source | dr3_neighbourhood | +2.1 |
| WISE J092055.40+453856.3 | 81.294 | 1.532 | k24:Gaia EDR3 | 80.755 | 0.747 | gaiadr4_gaia_source | dr3_neighbourhood | -0.3 |
| G 48-6 | 56.725 | 0.024 | k24:Gaia EDR3 | 56.722 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | -0.1 |
| SIPS J0921-2104 | 79.573 | 0.153 | k24:Gaia EDR3 | 79.736 | 0.074 | gaiadr4_gaia_source | dr3_neighbourhood | +1.0 |
| G 252-33 | 66.439 | 0.018 | k24:Gaia EDR3 | 66.509 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +3.6 |
| HD 304636 | 95.698 | 0.015 | k24:Gaia EDR3 | 95.699 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +0.0 |
| UCAC4 439-049099 | 83.678 | 0.023 | k24:Gaia EDR3 | 83.692 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +0.6 |
| UPM J0922+3127 | 53.123 | 0.023 | k24:Gaia EDR3 | 53.190 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +2.6 |
| LP 787-32 | 51.664 | 0.028 | k24:Gaia EDR3 | 51.726 | 0.015 | gaiadr4_gaia_source | dr3_neighbourhood | +2.0 |
| Ross 439 | 57.182 | 0.021 | k24:Gaia EDR3 | 57.197 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +0.7 |
| G 161-34 | 57.177 | 0.018 | k24:Gaia EDR3 | 57.199 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | +1.0 |
| HD 82106 | 78.195 | 0.021 | k24:Gaia EDR3 | 78.190 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | -0.2 |
| HD 82342 | 50.943 | 0.019 | k24:Gaia EDR3 | 50.938 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | -0.2 |
| LP 902-30 | 50.917 | 0.020 | k24:Gaia EDR3 | 50.934 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +0.8 |
| BD+36 1970 | 73.696 | 0.018 | k24:Gaia EDR3 | 73.730 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +1.6 |
| LQ Hya | 54.736 | 0.024 | k24:Gaia EDR3 | 54.737 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | +0.0 |
| HD 82443 A | 55.329 | 0.021 | k24:Gaia EDR3 | 55.385 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +2.4 |
| HD 82443 B | 55.292 | 0.071 | k24:Gaia EDR3 | 55.372 | 0.014 | gaiadr4_gaia_source | dr3_neighbourhood | +1.1 |
| 2MASS J09332625-4353366 | 56.977 | 0.040 | k24:Gaia EDR3 | 57.036 | 0.018 | gaiadr4_gaia_source | dr3_neighbourhood | +1.3 |
| 2MASS J09332510-4353384 | 57.042 | 0.040 | k24:Gaia EDR3 | 57.067 | 0.019 | gaiadr4_gaia_source | dr3_neighbourhood | +0.6 |
| LP 846-15 | 69.812 | 0.026 | k24:Gaia EDR3 | 69.901 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +3.2 |
| GJ 3560 | 50.388 | 0.023 | k24:Gaia EDR3 | 50.430 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +1.7 |
| 11 LMi B | 88.981 | 0.100 | k24:Gaia EDR3 | 89.189 | 0.032 | gaiadr4_gaia_source | dr3_neighbourhood | +2.0 |
| 2MASS J09365082-6513507 | 51.047 | 0.019 | k24:Gaia EDR3 | 51.064 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +0.8 |
| ** WJG 5C | 54.171 | 0.078 | k24:Gaia EDR3 | 54.116 | 0.040 | gaiadr4_gaia_source | dr3_neighbourhood | -0.6 |
| LP 314-44 | 50.785 | 0.113 | k24:Gaia EDR3 | 50.627 | 0.033 | gaiadr4_gaia_source | dr3_neighbourhood | -1.3 |
| NLTT 22280 | 51.490 | 0.025 | k24:Gaia EDR3 | 51.385 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | -4.0 |
| Ross 92 | 81.024 | 0.031 | k24:Gaia EDR3 | 80.934 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | -2.8 |
| Ross 85 | 86.620 | 0.022 | k24:Gaia EDR3 | 86.610 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | -0.4 |
| HD 84117 | 66.883 | 0.112 | k24:Gaia EDR3 | 67.030 | 0.032 | gaiadr4_gaia_source | dr3_neighbourhood | +1.3 |
| G 195-36 | 60.508 | 0.028 | k24:Gaia EDR3 | 60.488 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | -0.7 |
| G 236-1 | 84.328 | 0.017 | k24:Gaia EDR3 | 84.315 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | -0.7 |
| G 236-2 | 84.298 | 0.018 | k24:Gaia EDR3 | 84.332 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +1.7 |
| L 750-79 | 58.630 | 0.021 | k24:Gaia EDR3 | 58.629 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | -0.1 |
| L 140-289 | 95.476 | 0.021 | k24:Gaia EDR3 | 95.452 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | -1.1 |
| HD 84035 | 55.576 | 0.026 | k24:Gaia EDR3 | 55.635 | 0.013 | gaiadr4_gaia_source | dr3_neighbourhood | +2.1 |
| UCAC4 258-045223 | 77.725 | 0.037 | k24:Gaia EDR3 | 77.849 | 0.015 | gaiadr4_gaia_source | dr3_neighbourhood | +3.1 |
| L 750-42 | 74.585 | 0.019 | k24:Gaia EDR3 | 74.621 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +1.8 |
| L 750-52 | 90.993 | 0.027 | k24:Gaia EDR3 | 90.964 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | -1.0 |
| G 161-71 | 76.051 | 0.034 | k24:Gaia EDR3 | 75.977 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | -2.1 |
| WT 2458 | 83.250 | 0.037 | k24:Gaia EDR3 | 83.257 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +0.2 |
| G 161-74 B | 50.329 | 0.082 | k24:Gaia EDR3 | 50.777 | 0.081 | gaiadr4_gaia_source | dr3_neighbourhood | +3.9 |
| BD+76 3952 | 63.325 | 0.015 | k24:Gaia EDR3 | 63.371 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +2.8 |
| G 235-40 | 51.847 | 0.021 | k24:Gaia EDR3 | 51.826 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | -0.9 |
| UCAC4 167-035671 | 52.981 | 0.018 | k24:Gaia EDR3 | 52.988 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | +0.4 |
| 15 LMi | 53.128 | 0.077 | k24:Gaia EDR3 | 53.294 | 0.029 | gaiadr4_gaia_source | dr3_neighbourhood | +2.0 |
| G 43-2 | 58.185 | 0.026 | k24:Gaia EDR3 | 58.198 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +0.5 |
| LP 548-37 | 59.982 | 0.112 | k24:Gaia EDR3 | 59.998 | 0.051 | gaiadr4_gaia_source | dr3_neighbourhood | +0.1 |
| G 48-43 | 51.002 | 0.025 | k24:Gaia EDR3 | 51.053 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +1.9 |
| HD 85512 | 88.674 | 0.017 | k24:Gaia EDR3 | 88.654 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | -1.0 |
| BD-11 2741 | 76.164 | 0.019 | k24:Gaia EDR3 | 76.136 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | -1.3 |
| LP 728-71 | 56.821 | 0.021 | k24:Gaia EDR3 | 56.796 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | -1.1 |
| LP 847-48 | 91.737 | 0.039 | k24:Gaia EDR3 | 91.753 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +0.4 |
| Wolf 330 | 52.116 | 0.033 | k24:Gaia EDR3 | 52.094 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | -0.6 |
| G 49-32 | 54.621 | 0.034 | k24:Gaia EDR3 | 54.703 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +2.3 |
| SCR J0956-4234 | 57.946 | 0.024 | k24:Gaia EDR3 | 57.996 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +1.9 |
| LP 549-6 | 66.486 | 0.023 | k24:Gaia EDR3 | 66.539 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | +2.1 |
| UCAC4 811-019485 | 54.487 | 0.020 | k24:Gaia EDR3 | 54.451 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | -1.7 |
| LP 549-10 | 52.173 | 0.025 | k24:Gaia EDR3 | 52.147 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | -1.0 |
| 20 LMi A | 66.996 | 0.092 | k24:Gaia EDR3 | 67.009 | 0.032 | gaiadr4_gaia_source | dr3_neighbourhood | +0.1 |
| CD-29 8019 | 62.000 | 0.041 | k24:Gaia EDR3 | 61.936 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | -1.5 |
| G 253-34 | 50.414 | 0.017 | k24:Gaia EDR3 | 50.458 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +2.3 |
| EGGR 252 | 51.536 | 0.036 | k24:Gaia EDR3 | 51.609 | 0.023 | gaiadr4_gaia_source | dr3_neighbourhood | +1.7 |
| LP 37-57 | 62.279 | 0.021 | k24:Gaia EDR3 | 62.263 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | -0.7 |
| BD+48 1829 | 66.845 | 0.023 | k24:Gaia EDR3 | 66.855 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +0.4 |
| G 43-23 | 56.006 | 0.113 | k24:Gaia EDR3 | 55.521 | 0.101 | gaiadr4_gaia_source | dr3_neighbourhood | -3.2 |
| LP 609-24 | 50.137 | 0.095 | k24:Gaia EDR3 | 50.304 | 0.048 | gaiadr4_gaia_source | dr3_neighbourhood | +1.6 |
| LP 903-20 | 53.610 | 0.031 | k24:Gaia EDR3 | 53.641 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +1.0 |
| 2MASSW J1004392-333518 | 53.478 | 0.419 | k24:Gaia EDR3 | 53.825 | 0.228 | gaiadr4_gaia_source | dr3_neighbourhood | +0.7 |
| LP 789-23 | 50.185 | 0.071 | k24:Gaia EDR3 | 50.241 | 0.036 | gaiadr4_gaia_source | dr3_neighbourhood | +0.7 |
| G 235-55 | 58.246 | 0.016 | k24:Gaia EDR3 | 58.250 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +0.2 |
| Wolf 346 | 53.898 | 0.027 | k24:Gaia EDR3 | 53.864 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | -1.2 |
| G 195-57 | 76.014 | 0.027 | k24:Gaia EDR3 | 75.978 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | -1.3 |
| LP 315-42 | 67.879 | 0.057 | k24:Gaia EDR3 | 67.886 | 0.038 | gaiadr4_gaia_source | dr3_neighbourhood | +0.1 |
| WT 1759 | 55.290 | 0.036 | k24:Gaia EDR3 | 55.377 | 0.021 | gaiadr4_gaia_source | dr3_neighbourhood | +2.1 |
| G 195-59 | 99.558 | 0.038 | k24:Gaia EDR3 | 99.686 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +3.3 |
| DENIS J1013-7842 | 71.011 | 0.223 | k24:Gaia EDR3 | 71.414 | 0.131 | gaiadr4_gaia_source | dr3_neighbourhood | +1.6 |
| L 320-124 | 79.321 | 0.018 | k24:Gaia EDR3 | 79.295 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | -1.3 |
| UCAC4 538-050967 | 71.545 | 0.028 | k24:Gaia EDR3 | 71.617 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +2.4 |
| MCC 573 | 74.238 | 0.026 | k24:Gaia EDR3 | 74.288 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +1.8 |
| G 118-51 | 53.576 | 0.021 | k24:Gaia EDR3 | 53.563 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | -0.5 |
| 2MASS J10224821+5825453 | 53.966 | 0.158 | k24:Gaia EDR3 | 54.011 | 0.096 | gaiadr4_gaia_source | dr3_neighbourhood | +0.2 |
| EGGR 350 | 62.732 | 0.018 | k24:Gaia EDR3 | 62.759 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | +1.2 |
| LP 212-62 | 54.974 | 0.032 | k24:Gaia EDR3 | 55.033 | 0.013 | gaiadr4_gaia_source | dr3_neighbourhood | +1.7 |
| LSPM J1024+3902 E | 55.864 | 0.026 | k24:Gaia EDR3 | 55.913 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +1.8 |
| LSPM J1024+3902 W | 55.858 | 0.028 | k24:Gaia EDR3 | 55.932 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +2.5 |
| I Car | 61.434 | 0.121 | k24:Gaia EDR3 | 61.470 | 0.040 | gaiadr4_gaia_source | dr3_neighbourhood | +0.3 |
| BD-09 3070 | 78.175 | 0.025 | k24:Gaia EDR3 | 78.169 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | -0.2 |
| G 196-22 | 53.452 | 0.027 | k24:Gaia EDR3 | 53.397 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | -2.0 |
| G 196-23 | 53.430 | 0.027 | k24:Gaia EDR3 | 53.385 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | -1.6 |
| 2MASSI J1029216+162652 | 53.258 | 0.434 | k24:Gaia EDR3 | 53.750 | 0.225 | gaiadr4_gaia_source | dr3_neighbourhood | +1.0 |
| 36 UMa A | 77.249 | 0.081 | k24:Gaia EDR3 | 77.403 | 0.033 | gaiadr4_gaia_source | dr3_neighbourhood | +1.8 |
| 36 UMa B | 77.407 | 0.018 | k24:Gaia EDR3 | 77.428 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +1.0 |
| L 393-22 | 54.458 | 0.024 | k24:Gaia EDR3 | 54.412 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | -1.9 |
| Gaia EDR3 5229173470875537664 | 53.955 | 0.100 | k24:Gaia EDR3 | 54.081 | 0.049 | gaiadr4_gaia_source | dr3_neighbourhood | +1.1 |
| BD+46 1635 B | 62.577 | 0.026 | k24:Gaia EDR3 | 62.538 | 0.024 | gaiadr4_gaia_source | dr3_neighbourhood | -1.1 |
| BD+57 1274 A | 57.010 | 0.014 | k24:Gaia EDR3 | 57.054 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +2.8 |
| NLTT 24622 | 51.450 | 0.028 | k24:Gaia EDR3 | 51.477 | 0.015 | gaiadr4_gaia_source | dr3_neighbourhood | +0.8 |
| G 162-70 | 61.220 | 0.026 | k24:Gaia EDR3 | 61.273 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +1.9 |
| RY Sex | 65.471 | 0.049 | k24:Gaia EDR3 | 65.500 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +0.6 |
| LP 430-46 | 58.060 | 0.061 | k24:Gaia EDR3 | 58.159 | 0.024 | gaiadr4_gaia_source | dr3_neighbourhood | +1.5 |
| 2MASSW J1036530-344138 | 67.961 | 1.595 | k24:Gaia EDR3 | 68.269 | 1.036 | gaiadr4_gaia_source | dr3_neighbourhood | +0.2 |
| LP 37-186 | 56.725 | 0.046 | k24:Gaia EDR3 | 56.756 | 0.030 | gaiadr4_gaia_source | dr3_neighbourhood | +0.5 |
| LP 848-36 | 64.656 | 0.033 | k24:Gaia EDR3 | 64.606 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | -1.5 |
| 2MASS J10381517-4933446 | 69.007 | 0.018 | k24:Gaia EDR3 | 69.048 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +2.0 |
| 2MASS J10384782-8632441 | 70.461 | 0.020 | k24:Gaia EDR3 | 70.550 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | +4.3 |
| EGGR 535 | 70.838 | 0.045 | k24:Gaia EDR3 | 70.935 | 0.028 | gaiadr4_gaia_source | dr3_neighbourhood | +1.8 |
| 2MASS J10393240-3820020 | 59.047 | 0.026 | k24:Gaia EDR3 | 59.111 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | +2.2 |
| G 55-35 | 64.198 | 0.022 | k24:Gaia EDR3 | 64.290 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +3.7 |
| G 146-58 | 99.462 | 0.033 | k24:Gaia EDR3 | 99.417 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | -1.3 |
| LP 904-51 | 54.544 | 0.037 | k24:Gaia EDR3 | 54.608 | 0.017 | gaiadr4_gaia_source | dr3_neighbourhood | +1.6 |
| CPD-35 4332 | 56.314 | 0.017 | k24:Gaia EDR3 | 56.326 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +0.6 |
| LP 791-3 | 77.394 | 0.020 | k24:Gaia EDR3 | 77.444 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | +2.1 |
| LP 905-56 | 65.266 | 0.021 | k24:Gaia EDR3 | 65.272 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +0.3 |
| SDSS J104523.98-014957.7 | 58.804 | 0.185 | k24:Gaia EDR3 | 59.035 | 0.106 | gaiadr4_gaia_source | dr3_neighbourhood | +1.1 |
| LP 849-6 | 61.188 | 0.022 | k24:Gaia EDR3 | 61.255 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | +2.7 |
| L 37-56 | 69.819 | 0.017 | k24:Gaia EDR3 | 69.860 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | +2.3 |
| SDSS J104842.84+011158.5 | 66.589 | 0.161 | k24:Gaia EDR3 | 66.727 | 0.089 | gaiadr4_gaia_source | dr3_neighbourhood | +0.7 |
| G 58-22 | 52.009 | 0.059 | k24:Gaia EDR3 | 52.033 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +0.4 |
| UPM J1051-5052 | 55.100 | 6.200 | k24:Finch2018 | 39.719 | 0.271 | gaiadr4_gaia_source | cone (0.10" at J2017.5) | -2.5 |
| 2MASS J10511900+5613086 | 63.923 | 0.130 | k24:Gaia EDR3 | 63.897 | 0.078 | gaiadr4_gaia_source | dr3_neighbourhood | -0.2 |
| G 44-42 | 75.494 | 0.031 | k24:Gaia EDR3 | 75.424 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | -2.1 |
| G 44-43 | 71.796 | 0.041 | k24:Gaia EDR3 | 71.761 | 0.020 | gaiadr4_gaia_source | dr3_neighbourhood | -0.8 |
| 2MASS J10541102-8505023 | 53.697 | 0.098 | k24:Gaia EDR3 | 53.555 | 0.045 | gaiadr4_gaia_source | dr3_neighbourhood | -1.3 |
| G 163-23 | 52.119 | 0.026 | k24:Gaia EDR3 | 52.096 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | -0.9 |
| LSPM J1055+0808 | 53.872 | 0.101 | k24:Gaia EDR3 | 53.899 | 0.060 | gaiadr4_gaia_source | dr3_neighbourhood | +0.2 |
| UCAC4 371-059841 | 56.511 | 0.022 | k24:Gaia EDR3 | 56.473 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | -1.5 |
| LAWD 34 | 81.508 | 0.024 | k24:Gaia EDR3 | 81.572 | 0.014 | gaiadr4_gaia_source | dr3_neighbourhood | +2.3 |
| LP 731-76 | 68.962 | 0.037 | k24:Gaia EDR3 | 68.990 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +0.7 |
| DENIS-P J1058.7-1548 | 55.099 | 0.321 | k24:Gaia EDR3 | 55.325 | 0.198 | gaiadr4_gaia_source | dr3_neighbourhood | +0.6 |
| 47 UMa | 72.007 | 0.097 | k24:Gaia EDR3 | 72.135 | 0.037 | gaiadr4_gaia_source | dr3_neighbourhood | +1.2 |
| G 45-27 | 67.263 | 0.053 | k24:Gaia EDR3 | 67.274 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +0.2 |
| DS Leo | 83.764 | 0.020 | k24:Gaia EDR3 | 83.842 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +3.4 |
| 2MASSI J1104012+195921 | 55.705 | 0.386 | k24:Gaia EDR3 | 55.551 | 0.268 | gaiadr4_gaia_source | dr3_neighbourhood | -0.3 |
| UPM J1104-6232 | 60.281 | 0.024 | k24:Gaia EDR3 | 60.309 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +1.0 |
| LP 849-51 | 60.026 | 0.033 | k24:Gaia EDR3 | 60.030 | 0.015 | gaiadr4_gaia_source | dr3_neighbourhood | +0.1 |
| G 45-33 | 55.988 | 0.021 | k24:Gaia EDR3 | 56.025 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | +1.5 |
| BD-18 3106 | 53.378 | 0.016 | k24:Gaia EDR3 | 53.350 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | -1.5 |
| 2MASSW J1108307+683017 | 61.807 | 0.132 | k24:Gaia EDR3 | 62.034 | 0.078 | gaiadr4_gaia_source | dr3_neighbourhood | +1.5 |
| LP 214-42 | 56.870 | 0.030 | k24:Gaia EDR3 | 56.836 | 0.014 | gaiadr4_gaia_source | dr3_neighbourhood | -1.0 |
| CD-23 9765 | 92.804 | 0.027 | k24:Gaia EDR3 | 92.827 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +0.8 |
| UCAC4 329-061734 | 57.000 | 0.029 | k24:Gaia EDR3 | 57.042 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | +1.4 |
| HD 97101 A | 84.177 | 0.026 | k24:Gaia EDR3 | 84.221 | 0.014 | gaiadr4_gaia_source | dr3_neighbourhood | +1.5 |
| HD 97101 B | 84.155 | 0.020 | k24:Gaia EDR3 | 84.210 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +2.4 |
| HD 97214 | 50.304 | 0.017 | k24:Gaia EDR3 | 50.338 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +1.9 |
| G 122-2 A | 59.681 | 0.028 | k24:Gaia EDR3 | 59.776 | 0.016 | gaiadr4_gaia_source | dr3_neighbourhood | +3.0 |
| G 122-2 B | 59.595 | 0.028 | k24:Gaia EDR3 | 59.523 | 0.017 | gaiadr4_gaia_source | dr3_neighbourhood | -2.2 |
| CW UMa | 74.884 | 0.031 | k24:Gaia EDR3 | 74.947 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +1.9 |
| GJ 3649 | 59.917 | 0.026 | k24:Gaia EDR3 | 59.901 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | -0.6 |
| HD 97503 | 54.506 | 0.021 | k24:Gaia EDR3 | 54.463 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | -1.8 |
| delta Leo | 55.820 | 0.250 | k24:Hipparcos | 55.697 | 0.172 | gaiadr4_gaia_source | cone (0.02" at J2017.5) | -0.4 |
| HD 97584 A | 69.136 | 0.015 | k24:Gaia EDR3 | 69.154 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +1.0 |
| HD 97584 B | 69.134 | 0.018 | k24:Gaia EDR3 | 69.160 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +1.4 |
| G 56-26 | 53.887 | 0.027 | k24:Gaia EDR3 | 53.836 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | -1.8 |
| 2MASS J11155037-6731332 | 57.532 | 0.069 | k24:Gaia EDR3 | 57.724 | 0.028 | gaiadr4_gaia_source | dr3_neighbourhood | +2.6 |
| HD 304043 | 78.892 | 0.032 | k24:Gaia EDR3 | 78.908 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +0.5 |
| BD-13 3333 | 54.792 | 0.019 | k24:Gaia EDR3 | 54.841 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +2.3 |
| L 611-67 | 71.312 | 0.023 | k24:Gaia EDR3 | 71.240 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | -2.9 |
| LP 732-15 | 50.067 | 0.025 | k24:Gaia EDR3 | 50.015 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | -1.9 |
| CD-27 7978 | 56.686 | 0.014 | k24:Gaia EDR3 | 56.680 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | -0.4 |
| SCR J1118-4721 | 58.699 | 0.026 | k24:Gaia EDR3 | 58.739 | 0.019 | gaiadr4_gaia_source | dr3_neighbourhood | +1.2 |
| LP 169-22 | 95.522 | 0.078 | k24:Gaia EDR3 | 95.517 | 0.013 | gaiadr4_gaia_source | dr3_neighbourhood | -0.1 |
| LP 733-99 | 52.825 | 0.038 | k24:Gaia EDR3 | 52.892 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +1.7 |
| HD 98712 B | 76.192 | 0.026 | k24:Gaia EDR3 | 76.300 | 0.016 | gaiadr4_gaia_source | dr3_neighbourhood | +3.5 |
| G 10-17 | 50.129 | 0.029 | k24:Gaia EDR3 | 50.239 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +3.6 |
| G 120-40 | 52.056 | 0.031 | k24:Gaia EDR3 | 52.192 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +4.2 |
| LP 264-45 | 56.291 | 0.044 | k24:Gaia EDR3 | 56.374 | 0.019 | gaiadr4_gaia_source | dr3_neighbourhood | +1.7 |
| LP 374-39 | 61.652 | 0.064 | k24:Gaia EDR3 | 61.775 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | +1.9 |
| Ross 1002 | 55.585 | 0.046 | k24:Gaia EDR3 | 55.574 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | -0.2 |
| UCAC4 641-047764 | 54.187 | 0.031 | k24:Gaia EDR3 | 54.049 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | -4.2 |
| 2MASS J11240487+3808054 | 54.313 | 0.149 | k24:Gaia EDR3 | 54.128 | 0.074 | gaiadr4_gaia_source | dr3_neighbourhood | -1.1 |
| Ross 627 | 68.042 | 0.029 | k24:Gaia EDR3 | 68.026 | 0.013 | gaiadr4_gaia_source | dr3_neighbourhood | -0.5 |
| 2MASS J11263991-5003550 | 61.833 | 0.250 | k24:Gaia EDR3 | 62.439 | 0.157 | gaiadr4_gaia_source | dr3_neighbourhood | +2.1 |
| 83 Leo A | 55.009 | 0.024 | k24:Gaia EDR3 | 55.063 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +2.1 |
| 83 Leo B | 55.062 | 0.030 | k24:Gaia EDR3 | 55.087 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | +0.8 |
| Wolf 398 | 78.293 | 0.045 | k24:Gaia EDR3 | 78.286 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | -0.1 |
| LP 672-42 | 74.205 | 0.025 | k24:Gaia EDR3 | 74.245 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +1.5 |
| LP 732-35 | 86.900 | 0.048 | k24:Gaia EDR3 | 86.780 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | -2.5 |
| BD+23 2359 | 63.215 | 0.021 | k24:Gaia EDR3 | 63.223 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +0.3 |
| V857 Cen | 92.928 | 0.026 | k24:Gaia EDR3 | 92.954 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +0.9 |
| CD-23 10062 | 54.848 | 0.025 | k24:Gaia EDR3 | 54.826 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | -0.8 |
| L 66-86 | 53.487 | 0.015 | k24:Gaia EDR3 | 53.513 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +1.6 |
| LP 673-13 | 54.826 | 0.020 | k24:Gaia EDR3 | 54.898 | 0.013 | gaiadr4_gaia_source | dr3_neighbourhood | +3.0 |
| 2MASS J11361611+5624017 | 58.711 | 0.016 | k24:Gaia EDR3 | 58.806 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +5.2 |
| GD 140 | 63.733 | 0.039 | k24:Gaia EDR3 | 63.753 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +0.5 |
| L 396-10 | 65.489 | 0.027 | k24:Gaia EDR3 | 65.423 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | -2.3 |
| HD 101581 | 78.227 | 0.018 | k24:Gaia EDR3 | 78.222 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | -0.2 |
| 2MASS J11414406-2232156 | 52.707 | 0.154 | k24:Gaia EDR3 | 52.884 | 0.061 | gaiadr4_gaia_source | dr3_neighbourhood | +1.1 |
| Ross 1003 | 90.690 | 0.026 | k24:Gaia EDR3 | 90.711 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +0.8 |
| PM J11422-0121 | 50.264 | 0.026 | k24:Gaia EDR3 | 50.190 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | -2.6 |
| CD-51 5974 | 90.734 | 0.017 | k24:Gaia EDR3 | 90.795 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +3.3 |
| LP 793-34 | 51.689 | 0.053 | k24:Gaia EDR3 | 51.712 | 0.027 | gaiadr4_gaia_source | dr3_neighbourhood | +0.4 |
| PM J11455-4055 | 63.072 | 0.027 | k24:Gaia EDR3 | 63.070 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | -0.1 |
| LP 733-71 | 51.576 | 0.043 | k24:Gaia EDR3 | 51.642 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +1.5 |
| HD 102438 | 56.363 | 0.017 | k24:Gaia EDR3 | 56.364 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +0.1 |
| SSSPM J1148-7458 | 50.082 | 0.062 | k24:Gaia EDR3 | 50.175 | 0.042 | gaiadr4_gaia_source | dr3_neighbourhood | +1.3 |
| G 10-49 | 53.136 | 0.030 | k24:Gaia EDR3 | 53.119 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | -0.6 |
| LP 613-50 | 53.018 | 0.048 | k24:Gaia EDR3 | 53.112 | 0.022 | gaiadr4_gaia_source | dr3_neighbourhood | +1.8 |
| UCAC4 175-078865 | 53.431 | 0.015 | k24:Gaia EDR3 | 53.500 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | +4.2 |
| beta Vir | 90.894 | 0.193 | k24:Gaia EDR3 | 90.721 | 0.059 | gaiadr4_gaia_source | dr3_neighbourhood | -0.9 |
| SDSS J115052.32+683116.1 | 58.513 | 0.022 | k24:Gaia EDR3 | 58.536 | 0.015 | gaiadr4_gaia_source | dr3_neighbourhood | +0.9 |
| LP 613-62 | 56.977 | 0.032 | k24:Gaia EDR3 | 56.979 | 0.015 | gaiadr4_gaia_source | dr3_neighbourhood | +0.1 |
| G 121-28 | 59.628 | 0.020 | k24:Gaia EDR3 | 59.722 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +4.2 |
| L 541-21 | 65.461 | 0.029 | k24:Gaia EDR3 | 65.266 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | -6.5 |
| L 901-10 | 51.249 | 0.032 | k24:Gaia EDR3 | 51.290 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +1.2 |
| LP 553-59 | 67.139 | 0.100 | k24:Gaia EDR3 | 67.320 | 0.037 | gaiadr4_gaia_source | dr3_neighbourhood | +1.7 |
| Ross 119 | 86.779 | 0.036 | k24:Gaia EDR3 | 86.779 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | -0.0 |
| 2MASSW J1155395-372735 | 84.730 | 0.150 | k24:Gaia EDR3 | 84.802 | 0.074 | gaiadr4_gaia_source | dr3_neighbourhood | +0.4 |
| LP 851-346 | 91.269 | 0.074 | k24:Gaia EDR3 | 91.496 | 0.030 | gaiadr4_gaia_source | dr3_neighbourhood | +2.8 |
| 2MASS J11574552-0149023 | 50.231 | 0.034 | k24:Gaia EDR3 | 50.321 | 0.017 | gaiadr4_gaia_source | dr3_neighbourhood | +2.3 |
| GSC 04160-00286 | 57.020 | 0.021 | k24:Gaia EDR3 | 57.058 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +1.7 |
| HD 103932 | 98.298 | 0.020 | k24:Gaia EDR3 | 98.294 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | -0.2 |
| UCAC4 236-057443 | 50.362 | 0.022 | k24:Gaia EDR3 | 50.370 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +0.4 |
| SDSSp J120358.19+001550.3 | 66.273 | 0.497 | k24:Gaia EDR3 | 66.332 | 0.217 | gaiadr4_gaia_source | dr3_neighbourhood | +0.1 |
| L 541-90 | 52.700 | 0.059 | k24:Gaia EDR3 | 52.545 | 0.027 | gaiadr4_gaia_source | dr3_neighbourhood | -2.4 |
| LP 852-7 | 95.902 | 0.018 | k24:Gaia EDR3 | 95.911 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +0.5 |
| Ross 689 | 64.800 | 0.022 | k24:Gaia EDR3 | 64.834 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | +1.5 |
| LP 94-367 | 50.039 | 0.029 | k24:Gaia EDR3 | 50.069 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | +0.9 |
| L 397-71 | 61.074 | 0.028 | k24:Gaia EDR3 | 61.077 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +0.1 |
| eta Cru | 50.792 | 0.105 | k24:Gaia EDR3 | 51.042 | 0.032 | gaiadr4_gaia_source | dr3_neighbourhood | +2.3 |
| RX J1206.9+7007 B | 57.497 | 0.022 | k24:Gaia EDR3 | 57.535 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +1.6 |
| LP 794-23 | 54.791 | 0.041 | k24:Gaia EDR3 | 54.887 | 0.020 | gaiadr4_gaia_source | dr3_neighbourhood | +2.1 |
| alpha Crv A | 66.770 | 0.180 | k24:Gaia EDR3 | 66.750 | 0.051 | gaiadr4_gaia_source | dr3_neighbourhood | -0.1 |
| LP 734-29 | 56.927 | 0.039 | k24:Gaia EDR3 | 56.948 | 0.019 | gaiadr4_gaia_source | dr3_neighbourhood | +0.5 |
| SCR J1209-3815 | 56.283 | 0.019 | k24:Gaia EDR3 | 56.340 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +2.7 |
| HD 105671 | 50.554 | 0.025 | k24:Gaia EDR3 | 50.567 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | +0.5 |
| L 326-41 | 50.587 | 0.026 | k24:Gaia EDR3 | 50.566 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | -0.8 |
| UPM J1210+1244 | 61.800 | 0.021 | k24:Gaia EDR3 | 61.899 | 0.014 | gaiadr4_gaia_source | dr3_neighbourhood | +3.9 |
| LP 734-32 | 81.570 | 0.035 | k24:Gaia EDR3 | 81.630 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | +1.6 |
| SCR J1210-2213 A | 52.834 | 0.029 | k24:Gaia EDR3 | 52.622 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | -6.9 |
| L 758-108 | 78.481 | 0.024 | k24:Gaia EDR3 | 78.451 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | -1.2 |
| L 758-107 | 78.458 | 0.036 | k24:Gaia EDR3 | 78.421 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | -0.9 |
| G 197-47 | 50.078 | 0.028 | k24:Gaia EDR3 | 50.044 | 0.018 | gaiadr4_gaia_source | dr3_neighbourhood | -1.0 |
| HD 238090 | 65.579 | 0.013 | k24:Gaia EDR3 | 65.579 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | -0.0 |
| G 197-50 | 65.600 | 0.025 | k24:Gaia EDR3 | 65.594 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | -0.3 |
| 2MASSI J1213033-043243 | 59.095 | 0.605 | k24:Gaia EDR3 | 58.285 | 0.318 | gaiadr4_gaia_source | dr3_neighbourhood | -1.2 |
| 1RXS J121408.0-234516 A | 92.889 | 0.031 | k24:Gaia EDR3 | 92.757 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | -4.1 |
| SCR J1214-4603 | 63.824 | 0.028 | k24:Gaia EDR3 | 63.937 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | +3.7 |
| G 13-27 | 51.089 | 0.037 | k24:Gaia EDR3 | 51.105 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | +0.4 |
| G 148-47 | 83.463 | 0.032 | k24:Gaia EDR3 | 83.537 | 0.013 | gaiadr4_gaia_source | dr3_neighbourhood | +2.1 |
| G 148-48 | 83.504 | 0.083 | k24:Gaia EDR3 | 83.452 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | -0.6 |
| 2MASS J12212770+0257198 | 53.812 | 0.186 | k24:Gaia EDR3 | 54.162 | 0.108 | gaiadr4_gaia_source | dr3_neighbourhood | +1.6 |
| G 237-61 | 51.131 | 0.021 | k24:Gaia EDR3 | 51.108 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | -1.0 |
| HD 107596 | 62.739 | 0.018 | k24:Gaia EDR3 | 62.780 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +2.1 |
| Ross 690 | 54.447 | 0.019 | k24:Gaia EDR3 | 54.488 | 0.015 | gaiadr4_gaia_source | dr3_neighbourhood | +1.7 |
| L 326-21 | 63.052 | 0.024 | k24:Gaia EDR3 | 62.995 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | -2.3 |
| LP 675-7 | 52.286 | 0.055 | k24:Gaia EDR3 | 52.369 | 0.028 | gaiadr4_gaia_source | dr3_neighbourhood | +1.3 |
| BR B1222-1221 | 57.971 | 0.123 | k24:Gaia EDR3 | 57.851 | 0.062 | gaiadr4_gaia_source | dr3_neighbourhood | -0.9 |
| LP 795-15 | 77.278 | 0.028 | k24:Gaia EDR3 | 77.406 | 0.013 | gaiadr4_gaia_source | dr3_neighbourhood | +4.2 |
| WG 21 | 64.988 | 0.015 | k24:Gaia EDR3 | 65.023 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +2.0 |
| Ross 948 A | 51.442 | 0.028 | k24:Gaia EDR3 | 51.517 | 0.017 | gaiadr4_gaia_source | dr3_neighbourhood | +2.3 |
| Ross 948 B | 51.505 | 0.050 | k24:Gaia EDR3 | 51.418 | 0.020 | gaiadr4_gaia_source | dr3_neighbourhood | -1.6 |
| L 194-11 | 76.353 | 0.022 | k24:Gaia EDR3 | 76.389 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +1.5 |
| BD+09 2636 | 72.893 | 0.029 | k24:Gaia EDR3 | 72.884 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | -0.3 |
| eta Crv | 54.813 | 0.156 | k24:Gaia EDR3 | 55.058 | 0.050 | gaiadr4_gaia_source | dr3_neighbourhood | +1.5 |
| HD 109200 | 61.774 | 0.015 | k24:Gaia EDR3 | 61.790 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +1.0 |
| Wolf 427 | 54.974 | 0.027 | k24:Gaia EDR3 | 54.975 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | +0.1 |
| UCAC2 3102751 | 55.333 | 0.017 | k24:Gaia EDR3 | 55.347 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | +0.8 |
| G 13-51 | 53.523 | 0.038 | k24:Gaia EDR3 | 53.357 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | -4.3 |
| WG 22 | 67.406 | 0.019 | k24:Gaia EDR3 | 67.480 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +3.5 |
| Wolf 433 | 70.114 | 0.030 | k24:Gaia EDR3 | 70.210 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +3.0 |
| LP 853-12 | 91.113 | 0.031 | k24:Gaia EDR3 | 91.219 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | +3.2 |
| gamma Vir A | 83.194 | 0.507 | k24:Gaia EDR3 | 83.649 | 0.302 | gaiadr4_gaia_source | dr3_neighbourhood | +0.8 |
| L 68-30 | 69.100 | 0.017 | k24:Gaia EDR3 | 69.198 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | +5.3 |
| G 123-55 | 69.840 | 0.030 | k24:Gaia EDR3 | 69.902 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +2.0 |
| 10 CVn | 56.959 | 0.032 | k24:Gaia EDR3 | 57.076 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +3.5 |
| HD 110810 | 50.553 | 0.020 | k24:Gaia EDR3 | 50.542 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | -0.5 |
| 2MASS J12451698-5721348 | 50.444 | 0.044 | k24:Gaia EDR3 | 50.523 | 0.020 | gaiadr4_gaia_source | dr3_neighbourhood | +1.6 |
| UCAC4 175-092532 | 97.809 | 0.023 | k24:Gaia EDR3 | 97.877 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +2.8 |
| 2MASS J12471472-0525130 | 50.454 | 0.023 | k24:Gaia EDR3 | 50.485 | 0.013 | gaiadr4_gaia_source | dr3_neighbourhood | +1.2 |
| HD 111261 A | 53.333 | 0.025 | k24:Gaia EDR3 | 53.348 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +0.5 |
| HD 111261 B | 53.399 | 0.019 | k24:Gaia EDR3 | 53.356 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | -2.0 |
| HD 111395 | 58.486 | 0.029 | k24:Gaia EDR3 | 58.478 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | -0.3 |
| HD 111631 | 93.855 | 0.025 | k24:Gaia EDR3 | 93.905 | 0.014 | gaiadr4_gaia_source | dr3_neighbourhood | +1.8 |
| DENIS-P J1253108-570924 | 60.010 | 0.181 | k24:Gaia EDR3 | 59.938 | 0.093 | gaiadr4_gaia_source | dr3_neighbourhood | -0.4 |
| LP 172-4 | 53.912 | 0.031 | k24:Gaia EDR3 | 53.991 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | +2.4 |
| LP 496-48 | 56.076 | 0.029 | k24:Gaia EDR3 | 56.146 | 0.015 | gaiadr4_gaia_source | dr3_neighbourhood | +2.1 |
| 2MASS J12551214-5928172 | 57.842 | 0.036 | k24:Gaia EDR3 | 57.930 | 0.015 | gaiadr4_gaia_source | dr3_neighbourhood | +2.3 |
| LP 854-3 | 50.610 | 0.039 | k24:Gaia EDR3 | 50.627 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +0.4 |
| LP 556-64 | 55.077 | 0.035 | k24:Gaia EDR3 | 55.057 | 0.016 | gaiadr4_gaia_source | dr3_neighbourhood | -0.5 |
| Ross 972 | 52.622 | 0.057 | k24:Gaia EDR3 | 52.644 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | +0.4 |
| Wolf 457 | 60.592 | 0.039 | k24:Gaia EDR3 | 60.625 | 0.026 | gaiadr4_gaia_source | dr3_neighbourhood | +0.7 |
| 2MASSW J1300425+191235 | 72.140 | 0.156 | k24:Gaia EDR3 | 72.232 | 0.074 | gaiadr4_gaia_source | dr3_neighbourhood | +0.5 |
| L 147-101 | 59.339 | 0.015 | k24:Gaia EDR3 | 59.363 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +1.5 |
| HD 113194 | 56.941 | 0.195 | k24:Gaia EDR3 | 56.837 | 0.154 | gaiadr4_gaia_source | dr3_neighbourhood | -0.4 |
| BD+21 2486 B | 50.755 | 0.057 | k24:Gaia EDR3 | 50.472 | 0.041 | gaiadr4_gaia_source | dr3_neighbourhood | -4.0 |
| 2MASS J13054106+2046394 | 50.237 | 0.744 | k24:Gaia EDR3 | 50.368 | 0.506 | gaiadr4_gaia_source | dr3_neighbourhood | +0.1 |
| LP 322-628 | 70.896 | 0.025 | k24:Gaia EDR3 | 70.925 | 0.013 | gaiadr4_gaia_source | dr3_neighbourhood | +1.0 |
| EGGR 436 | 60.711 | 0.028 | k24:Gaia EDR3 | 60.725 | 0.020 | gaiadr4_gaia_source | dr3_neighbourhood | +0.4 |
| GJ 3765 | 56.130 | 0.016 | k24:Gaia EDR3 | 56.169 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +2.2 |
| L 472-66 | 59.843 | 0.029 | k24:Gaia EDR3 | 59.876 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +1.1 |
| CE 303 | 66.604 | 0.098 | k24:Gaia EDR3 | 66.668 | 0.036 | gaiadr4_gaia_source | dr3_neighbourhood | +0.6 |
| G 164-47 | 77.896 | 0.035 | k24:Gaia EDR3 | 77.816 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | -2.2 |
| G 177-25 | 82.039 | 0.031 | k24:Gaia EDR3 | 82.104 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +2.0 |
| LP 322-936 | 53.550 | 0.024 | k24:Gaia EDR3 | 53.638 | 0.013 | gaiadr4_gaia_source | dr3_neighbourhood | +3.2 |
| ER 8 | 59.583 | 0.079 | k24:Gaia EDR3 | 59.445 | 0.042 | gaiadr4_gaia_source | dr3_neighbourhood | -1.5 |
| G 62-18 | 51.293 | 0.037 | k24:Gaia EDR3 | 51.267 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | -0.7 |
| HD 114837 A | 54.825 | 0.081 | k24:Gaia EDR3 | 54.898 | 0.029 | gaiadr4_gaia_source | dr3_neighbourhood | +0.9 |
| HD 114837 B | 54.861 | 0.029 | k24:Gaia EDR3 | 54.817 | 0.014 | gaiadr4_gaia_source | dr3_neighbourhood | -1.4 |
| LP 65-357 | 55.397 | 0.037 | k24:Gaia EDR3 | 55.356 | 0.015 | gaiadr4_gaia_source | dr3_neighbourhood | -1.0 |
| G 149-70 | 64.801 | 0.031 | k24:Gaia EDR3 | 64.750 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | -1.6 |
| LP 854-50 | 50.611 | 0.073 | k24:Gaia EDR3 | 50.589 | 0.042 | gaiadr4_gaia_source | dr3_neighbourhood | -0.3 |
| LAWD 45 | 51.862 | 0.035 | k24:Gaia EDR3 | 51.908 | 0.022 | gaiadr4_gaia_source | dr3_neighbourhood | +1.1 |
| G 164-65 | 73.923 | 0.033 | k24:Gaia EDR3 | 73.993 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +2.0 |
| Ross 1007 | 59.315 | 0.019 | k24:Gaia EDR3 | 59.341 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +1.3 |
| L 473-1 | 73.275 | 0.031 | k24:Gaia EDR3 | 73.283 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +0.2 |
| iota Cen | 56.057 | 1.115 | k24:Gaia DR2 | 55.339 | 0.193 | gaiadr4_gaia_source | cone (0.01" at J2017.5) | -0.6 |
| LP 737-51 | 51.575 | 0.033 | k24:Gaia EDR3 | 51.449 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | -3.7 |
| L 257-129 | 68.456 | 0.027 | k24:Gaia EDR3 | 68.516 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +2.1 |
| Ross 1020 | 72.727 | 0.037 | k24:Gaia EDR3 | 72.816 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +2.3 |
| HD 116495 A | 55.210 | 0.025 | k24:Gaia EDR3 | 55.238 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | +1.0 |
| HD 116495 B | 55.193 | 0.031 | k24:Gaia EDR3 | 55.196 | 0.018 | gaiadr4_gaia_source | dr3_neighbourhood | +0.1 |
| L 617-35 | 71.119 | 0.039 | k24:Gaia EDR3 | 71.078 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | -1.0 |
| HD 116442 | 60.282 | 0.023 | k24:Gaia EDR3 | 60.328 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +1.8 |
| HD 116443 | 60.316 | 0.025 | k24:Gaia EDR3 | 60.339 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +0.8 |
| CD-27 9225 | 64.989 | 0.024 | k24:Gaia EDR3 | 64.973 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | -0.6 |
| LP 855-14 | 50.636 | 0.026 | k24:Gaia EDR3 | 50.563 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | -2.6 |
| Ross 486 A | 75.878 | 0.057 | k24:Gaia EDR3 | 75.820 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | -1.0 |
| Ross 486 B | 75.595 | 0.440 | k24:Gaia EDR3 | 75.766 | 0.414 | gaiadr4_gaia_source | dr3_neighbourhood | +0.3 |
| 70 Vir | 55.251 | 0.078 | k24:Gaia EDR3 | 55.305 | 0.033 | gaiadr4_gaia_source | dr3_neighbourhood | +0.6 |
| G 63-32 | 52.323 | 0.037 | k24:Gaia EDR3 | 52.359 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +0.9 |
| BD-07 3632 | 62.148 | 0.044 | k24:Gaia EDR3 | 62.175 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +0.6 |
| Ross 476 | 62.281 | 0.042 | k24:Gaia EDR3 | 62.171 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | -2.6 |
| L 257-54 | 56.618 | 0.031 | k24:Gaia EDR3 | 56.645 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +0.8 |
| G 149-94 | 66.831 | 0.037 | k24:Gaia EDR3 | 66.772 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | -1.5 |
| UCAC4 347-066233 | 58.337 | 0.114 | k24:Gaia EDR3 | 59.298 | 0.075 | gaiadr4_gaia_source | dr3_neighbourhood | +7.1 |
| WT 426 | 65.105 | 0.031 | k24:Gaia EDR3 | 65.110 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +0.2 |
| Gaia DR2 5864005027836957952 | 62.781 | 0.092 | k24:Gaia EDR3 | 62.920 | 0.056 | gaiadr4_gaia_source | dr3_neighbourhood | +1.3 |
| G 150-7 | 51.646 | 0.041 | k24:Gaia EDR3 | 51.594 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | -1.2 |
| HD 117936 | 55.124 | 0.027 | k24:Gaia EDR3 | 55.130 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | +0.2 |
| 2MASS J13341148-7121513 | 59.671 | 0.020 | k24:Gaia EDR3 | 59.722 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +2.3 |
| CD-47 8428 | 50.908 | 0.021 | k24:Gaia EDR3 | 50.938 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +1.3 |
| BD+00 3077 | 51.927 | 0.018 | k24:Gaia EDR3 | 51.971 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +2.2 |
| BD+36 2393 | 91.388 | 0.018 | k24:Gaia EDR3 | 91.390 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +0.1 |
| UCAC3 157-131101 | 51.097 | 0.038 | k24:Gaia EDR3 | 51.027 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | -1.8 |
| Ross 488 | 55.394 | 0.032 | k24:Gaia EDR3 | 55.500 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +3.2 |
| BD+46 1889 | 74.799 | 0.015 | k24:Gaia EDR3 | 74.829 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +1.8 |
| HD 118926 | 66.201 | 0.025 | k24:Gaia EDR3 | 66.225 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +0.9 |
| HD 118972 | 63.726 | 0.029 | k24:Gaia EDR3 | 63.744 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +0.6 |
| LSPM J1341+0500 | 68.156 | 0.054 | k24:Gaia EDR3 | 68.187 | 0.036 | gaiadr4_gaia_source | dr3_neighbourhood | +0.5 |
| SCR J1343-4002 | 58.860 | 0.023 | k24:Gaia EDR3 | 58.865 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | +0.2 |
| L 258-146 | 51.136 | 0.024 | k24:Gaia EDR3 | 51.214 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +3.1 |
| BD+18 2776 | 77.441 | 0.017 | k24:Gaia EDR3 | 77.482 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +2.1 |
| L 762-51 | 89.326 | 0.022 | k24:Gaia EDR3 | 89.358 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +1.3 |
| LP 911-56 | 73.442 | 0.059 | k24:Gaia EDR3 | 73.516 | 0.019 | gaiadr4_gaia_source | dr3_neighbourhood | +1.2 |
| tau Boo A | 64.047 | 0.109 | k24:Gaia EDR3 | 64.059 | 0.067 | gaiadr4_gaia_source | cone (0.00" at J2017.5) | +0.1 |
| LP 738-14 A | 55.028 | 0.024 | k24:Gaia EDR3 | 55.072 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +1.6 |
| LP 380-6 | 84.225 | 0.027 | k24:Gaia EDR3 | 84.250 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +0.9 |
| EGGR 438 | 84.311 | 0.029 | k24:Gaia EDR3 | 84.354 | 0.022 | gaiadr4_gaia_source | dr3_neighbourhood | +1.2 |
| Wolf 1494 | 61.477 | 0.042 | k24:Gaia EDR3 | 61.624 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +3.4 |
| Wolf 1495 B | 54.930 | 0.481 | k24:Gaia EDR3* | 56.682 | 0.062 | gaiadr4_gaia_source | dr3_neighbourhood | +3.6 |
| HD 120467 | 71.078 | 0.032 | k24:Gaia EDR3 | 71.018 | 0.014 | gaiadr4_gaia_source | dr3_neighbourhood | -1.7 |
| Ross 1019 | 59.182 | 0.027 | k24:Gaia EDR3 | 59.249 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +2.4 |
| L 258-126 | 59.099 | 0.028 | k24:Gaia EDR3 | 59.113 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +0.5 |
| G 238-55 | 61.472 | 0.021 | k24:Gaia EDR3 | 61.478 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +0.2 |
| PG 1350-090 | 50.738 | 0.024 | k24:Gaia EDR3 | 50.767 | 0.015 | gaiadr4_gaia_source | dr3_neighbourhood | +1.0 |
| NLTT 35712 | 75.480 | 0.022 | k24:Gaia EDR3 | 75.411 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | -3.0 |
| L 763-66 | 60.519 | 0.023 | k24:Gaia EDR3 | 60.489 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | -1.2 |
| HD 121271 B | 59.201 | 0.110 | k24:Gaia EDR3 | 59.152 | 0.073 | gaiadr4_gaia_source | dr3_neighbourhood | -0.4 |
| LP 912-33 | 75.509 | 0.031 | k24:Gaia EDR3 | 75.468 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | -1.2 |
| HD 122064 | 99.332 | 0.019 | k24:Gaia EDR3 | 99.376 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | +2.1 |
| SSSPM J1358-3938 | 86.540 | 0.026 | k24:Gaia EDR3 | 86.604 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +2.4 |
| LP 739-2 | 57.794 | 0.035 | k24:Gaia EDR3 | 57.849 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +1.5 |
| LP 739-3 | 64.009 | 0.041 | k24:Gaia EDR3 | 64.069 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | +1.4 |
| L 763-63 | 92.469 | 0.039 | k24:Gaia EDR3 | 92.655 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +4.6 |
| HD 122303 | 95.957 | 0.025 | k24:Gaia EDR3 | 95.958 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +0.0 |
| L 691-74 | 55.605 | 0.024 | k24:Gaia EDR3 | 55.577 | 0.013 | gaiadr4_gaia_source | dr3_neighbourhood | -1.0 |
| LSPM J1403+3007 | 50.046 | 0.123 | k24:Gaia EDR3 | 49.972 | 0.056 | gaiadr4_gaia_source | dr3_neighbourhood | -0.5 |
| BD+81 465 | 58.148 | 0.018 | k24:Gaia EDR3 | 58.145 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | -0.1 |
| CD-30 11219 | 62.814 | 0.024 | k24:Gaia EDR3 | 62.859 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +1.7 |
| TYC 9009-33-1 | 51.045 | 0.016 | k24:Gaia EDR3 | 51.043 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | -0.1 |
| CD-56 5362 | 85.724 | 0.018 | k24:Gaia EDR3 | 85.749 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +1.3 |
| BD-06 3950 | 54.589 | 0.019 | k24:Gaia EDR3 | 54.626 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +1.7 |
| HD 124642 | 58.059 | 0.023 | k24:Gaia EDR3 | 58.059 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +0.0 |
| LP 66-542 | 52.853 | 0.024 | k24:Gaia EDR3 | 52.865 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +0.4 |
| Ross 992 | 58.947 | 0.017 | k24:Gaia EDR3 | 58.988 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +2.2 |
| LP 739-36 | 64.181 | 0.029 | k24:Gaia EDR3 | 64.178 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | -0.1 |
| G 165-58 | 73.459 | 0.026 | k24:Gaia EDR3 | 73.524 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +2.4 |
| L 404-216 | 65.002 | 0.033 | k24:Gaia EDR3 | 65.053 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +1.5 |
| BD+46 1951 | 51.458 | 0.013 | k24:Gaia EDR3 | 51.458 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +0.0 |
| FBS 1415+456 | 52.656 | 0.120 | k24:Gaia EDR3 | 52.550 | 0.083 | gaiadr4_gaia_source | dr3_neighbourhood | -0.7 |
| L 404-10 | 66.537 | 0.026 | k24:Gaia EDR3 | 66.542 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +0.2 |
| HD 125276 A | 55.590 | 0.053 | k24:Gaia EDR3 | 55.634 | 0.015 | gaiadr4_gaia_source | dr3_neighbourhood | +0.8 |
| HD 125276 B | 55.751 | 0.047 | k24:Gaia EDR3 | 55.656 | 0.029 | gaiadr4_gaia_source | dr3_neighbourhood | -1.7 |
| HD 125072 | 84.603 | 0.022 | k24:Gaia EDR3 | 84.589 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | -0.6 |
| Wolf 534 | 57.044 | 0.026 | k24:Gaia EDR3 | 57.115 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +2.6 |
| UCAC3 244-106602 | 52.747 | 0.024 | k24:Gaia EDR3 | 52.821 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +2.9 |
| 2MASS J14194617+3137094 | 52.662 | 0.047 | k24:Gaia EDR3 | 52.779 | 0.022 | gaiadr4_gaia_source | dr3_neighbourhood | +2.2 |
| Ross 848 | 72.324 | 0.041 | k24:Gaia EDR3 | 72.407 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +2.0 |
| G 124-27 | 74.777 | 0.034 | k24:Gaia EDR3 | 74.800 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +0.7 |
| 2MASSW J1421314+182740 | 52.862 | 0.148 | k24:Gaia EDR3 | 52.766 | 0.094 | gaiadr4_gaia_source | dr3_neighbourhood | -0.5 |
| BD+30 2512 | 68.851 | 0.022 | k24:Gaia EDR3 | 68.855 | 0.013 | gaiadr4_gaia_source | dr3_neighbourhood | +0.2 |
| PM J14223-7023 | 77.770 | 0.022 | k24:Gaia EDR3 | 77.786 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +0.7 |
| NLTT 37185 | 57.802 | 0.059 | k24:Gaia EDR3 | 57.904 | 0.023 | gaiadr4_gaia_source | dr3_neighbourhood | +1.6 |
| HD 126053 | 57.271 | 0.037 | k24:Gaia EDR3 | 57.364 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +2.4 |
| 2MASSI J1424187-351432 | 51.739 | 0.226 | k24:Gaia EDR3 | 52.090 | 0.109 | gaiadr4_gaia_source | dr3_neighbourhood | +1.4 |
| G 65-49 | 76.783 | 0.045 | k24:Gaia EDR3 | 76.982 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +4.3 |
| theta Boo A | 69.069 | 0.158 | k24:Gaia EDR3 | 68.771 | 0.030 | gaiadr4_gaia_source | dr3_neighbourhood | -1.9 |
| theta Boo B | 68.812 | 0.032 | k24:Gaia EDR3 | 68.810 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | -0.1 |
| DENIS-P J142527.97-365023.4 | 84.422 | 0.312 | k24:Gaia EDR3 | 84.413 | 0.184 | gaiadr4_gaia_source | dr3_neighbourhood | -0.0 |
| UPM J1425+2540 | 62.126 | 0.052 | k24:Gaia EDR3 | 62.149 | 0.019 | gaiadr4_gaia_source | dr3_neighbourhood | +0.4 |
| BD+24 2733 A | 61.236 | 0.020 | k24:Gaia EDR3 | 61.254 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +0.8 |
| BD+24 2733 B | 61.200 | 0.019 | k24:Gaia EDR3 | 61.238 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +1.7 |
| UCAC3 121-165882 | 50.786 | 0.029 | k24:Gaia EDR3 | 50.910 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +4.0 |
| UPM J1427+6056 | 60.966 | 0.023 | k24:Gaia EDR3 | 61.015 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +1.9 |
| G 124-43 | 57.007 | 0.032 | k24:Gaia EDR3 | 57.029 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +0.7 |
| LP 500-35 | 75.588 | 0.058 | k24:Gaia EDR3 | 75.692 | 0.020 | gaiadr4_gaia_source | dr3_neighbourhood | +1.7 |
| G 65-54 | 52.729 | 0.033 | k24:Gaia EDR3 | 52.820 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +2.7 |
| G 65-53 | 52.662 | 0.069 | k24:Gaia EDR3 | 52.776 | 0.032 | gaiadr4_gaia_source | dr3_neighbourhood | +1.5 |
| LP 271-25 | 91.163 | 0.099 | k24:Gaia EDR3 | 91.256 | 0.038 | gaiadr4_gaia_source | dr3_neighbourhood | +0.9 |
| BD+16 2658 | 70.325 | 0.021 | k24:Gaia EDR3 | 70.365 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +1.7 |
| HD 127339 | 63.362 | 0.017 | k24:Gaia EDR3 | 63.376 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +0.7 |
| Wolf 1478 | 91.896 | 0.036 | k24:Gaia EDR3 | 91.976 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +2.1 |
| UCAC4 828-015554 | 69.035 | 0.021 | k24:Gaia EDR3 | 68.970 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | -2.9 |
| LP 560-35 | 78.561 | 0.039 | k24:Gaia EDR3 | 78.578 | 0.013 | gaiadr4_gaia_source | dr3_neighbourhood | +0.4 |
| LP 440-38 | 63.385 | 0.028 | k24:Gaia EDR3 | 63.395 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +0.3 |
| G 200-46 | 54.786 | 0.018 | k24:Gaia EDR3 | 54.843 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | +3.0 |
| HD 128165 | 75.569 | 0.015 | k24:Gaia EDR3 | 75.610 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +2.4 |
| sigma Boo | 63.468 | 0.117 | k24:Gaia EDR3 | 63.575 | 0.038 | gaiadr4_gaia_source | dr3_neighbourhood | +0.9 |
| HD 128311 | 61.279 | 0.043 | k24:Gaia EDR3 | 61.161 | 0.021 | gaiadr4_gaia_source | dr3_neighbourhood | -2.5 |
| LSPM J1437+7536 N | 56.081 | 0.015 | k24:Gaia EDR3 | 56.112 | 0.005 | gaiadr4_gaia_source | dr3_neighbourhood | +1.9 |
| LSPM J1437+7536 S | 56.113 | 0.017 | k24:Gaia EDR3 | 56.112 | 0.005 | gaiadr4_gaia_source | dr3_neighbourhood | -0.1 |
| 2MASSI J1438082+640836 | 58.878 | 0.100 | k24:Gaia EDR3 | 59.018 | 0.052 | gaiadr4_gaia_source | dr3_neighbourhood | +1.2 |
| 2MASSW J1439284+192915 | 70.555 | 0.181 | k24:Gaia EDR3 | 70.805 | 0.079 | gaiadr4_gaia_source | dr3_neighbourhood | +1.3 |
| LP 740-44 | 56.501 | 0.032 | k24:Gaia EDR3 | 56.488 | 0.016 | gaiadr4_gaia_source | dr3_neighbourhood | -0.4 |
| alpha Cir A | 60.993 | 0.226 | k24:Gaia EDR3 | 60.702 | 0.062 | gaiadr4_gaia_source | dr3_neighbourhood | -1.2 |
| mu Vir | 52.181 | 0.386 | k24:Gaia EDR3 | 53.344 | 0.101 | gaiadr4_gaia_source | dr3_neighbourhood | +2.9 |
| UCAC3 169-135909 | 53.569 | 0.040 | k24:Gaia EDR3 | 53.658 | 0.016 | gaiadr4_gaia_source | dr3_neighbourhood | +2.1 |
| UCAC4 278-076783 | 65.044 | 0.032 | k24:Gaia EDR3 | 65.117 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +2.2 |
| LP 326-21 | 67.655 | 0.067 | k24:Gaia EDR3 | 67.761 | 0.031 | gaiadr4_gaia_source | dr3_neighbourhood | +1.4 |
| SSSPM J1444-2019 | 58.143 | 0.123 | k24:Gaia EDR3 | 58.232 | 0.045 | gaiadr4_gaia_source | cone (0.00" at J2017.5) | +0.7 |
| G 224-20 | 52.139 | 0.018 | k24:Gaia EDR3 | 52.163 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +1.2 |
| HD 130004 | 53.161 | 0.021 | k24:Gaia EDR3 | 53.199 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +1.6 |
| BD+17 2785 | 56.366 | 0.016 | k24:Gaia EDR3 | 56.425 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +3.2 |
| HD 130307 | 51.764 | 0.026 | k24:Gaia EDR3 | 51.770 | 0.013 | gaiadr4_gaia_source | dr3_neighbourhood | +0.2 |
| LP 801-9 | 75.195 | 0.050 | k24:Gaia EDR3 | 75.215 | 0.036 | gaiadr4_gaia_source | dr3_neighbourhood | +0.3 |
| G 124-72 | 54.811 | 0.025 | k24:Gaia EDR3 | 54.877 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +2.5 |
| 2MASSW J1448256+103159 | 69.635 | 0.532 | k24:Gaia EDR3 | 70.047 | 0.289 | gaiadr4_gaia_source | dr3_neighbourhood | +0.7 |
| HD 130948 A | 54.950 | 0.034 | k24:Gaia EDR3 | 55.032 | 0.012 | gaiadr4_gaia_source | cone (0.00" at J2017.5) | +2.3 |
| G 166-49 | 76.643 | 0.039 | k24:Gaia EDR3 | 76.661 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +0.5 |
| HD 130992 | 59.639 | 0.028 | k24:Gaia EDR3 | 59.687 | 0.013 | gaiadr4_gaia_source | dr3_neighbourhood | +1.6 |
| G 178-53 | 50.504 | 0.014 | k24:Gaia EDR3 | 50.567 | 0.005 | gaiadr4_gaia_source | dr3_neighbourhood | +4.1 |
| G 136-27 | 51.325 | 0.022 | k24:Gaia EDR3 | 51.358 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | +1.3 |
| Ross 1041 | 66.992 | 0.024 | k24:Gaia EDR3 | 67.044 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +2.1 |
| UCAC4 601-052727 | 71.471 | 0.041 | k24:Gaia EDR3 | 71.451 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | -0.5 |
| LP 441-33 | 53.474 | 0.028 | k24:Gaia EDR3 | 53.532 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | +1.9 |
| LP 441-34 | 53.584 | 0.084 | k24:Gaia EDR3 | 53.596 | 0.030 | gaiadr4_gaia_source | dr3_neighbourhood | +0.1 |
| G 201-27 | 87.203 | 0.026 | k24:Gaia EDR3 | 87.216 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +0.4 |
| HD 132683 | 56.068 | 0.026 | k24:Gaia EDR3 | 56.114 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +1.7 |
| TVLM 513-46546 | 93.165 | 0.136 | k24:Gaia EDR3 | 93.585 | 0.042 | gaiadr4_gaia_source | dr3_neighbourhood | +3.0 |
| G 15-2 | 66.543 | 0.031 | k24:Gaia EDR3 | 66.620 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +2.3 |
| L 72-10 | 52.279 | 0.019 | k24:Gaia EDR3 | 52.267 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | -0.6 |
| LP 859-1 | 51.045 | 0.129 | k24:Gaia EDR3 | 51.233 | 0.040 | gaiadr4_gaia_source | dr3_neighbourhood | +1.4 |
| BD+06 2986 | 52.505 | 0.024 | k24:Gaia EDR3 | 52.561 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +2.2 |
| 2MASSW J1506544+132106 | 85.425 | 0.190 | k24:Gaia EDR3 | 85.660 | 0.107 | gaiadr4_gaia_source | dr3_neighbourhood | +1.1 |
| c Boo | 51.188 | 0.088 | k24:Gaia EDR3 | 51.171 | 0.032 | gaiadr4_gaia_source | dr3_neighbourhood | -0.2 |
| BD+25 2874 | 52.542 | 0.015 | k24:Gaia EDR3 | 52.584 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +2.4 |
| Ross 1047 | 68.450 | 0.020 | k24:Gaia EDR3 | 68.480 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +1.3 |
| G 136-72 | 57.574 | 0.034 | k24:Gaia EDR3 | 57.783 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +6.0 |
| UCAC4 192-099504 | 55.187 | 0.020 | k24:Gaia EDR3 | 55.238 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +2.4 |
| G 151-34 | 65.504 | 0.031 | k24:Gaia EDR3 | 65.556 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +1.6 |
| UCAC4 255-076386 | 62.392 | 0.037 | k24:Gaia EDR3 | 62.440 | 0.014 | gaiadr4_gaia_source | dr3_neighbourhood | +1.2 |
| 2MASS J15142970-5753196 | 55.793 | 0.024 | k24:Gaia EDR3 | 55.909 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +4.6 |
| G 152-1 A | 57.144 | 0.123 | k24:Gaia EDR3 | 57.890 | 0.054 | gaiadr4_gaia_source | dr3_neighbourhood | +5.6 |
| HD 135599 | 63.214 | 0.023 | k24:Gaia EDR3 | 63.233 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +0.8 |
| LP 222-65 | 56.682 | 0.039 | k24:Gaia EDR3 | 56.711 | 0.015 | gaiadr4_gaia_source | dr3_neighbourhood | +0.7 |
| UCAC3 123-175263 | 59.295 | 0.034 | k24:Gaia EDR3 | 59.353 | 0.014 | gaiadr4_gaia_source | dr3_neighbourhood | +1.6 |
| UCAC4 474-053145 | 59.733 | 0.029 | k24:Gaia EDR3 | 59.766 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +1.1 |
| 2MASS J15200224-4422419 A | 54.543 | 0.192 | k24:Gaia EDR3 | 54.358 | 0.120 | gaiadr4_gaia_source | dr3_neighbourhood | -0.8 |
| 2MASS J15200224-4422419 B | 54.190 | 0.524 | k24:Gaia EDR3 | 54.938 | 0.353 | gaiadr4_gaia_source | dr3_neighbourhood | +1.2 |
| LP 135-272 | 62.043 | 0.060 | k24:Gaia EDR3 | 62.182 | 0.029 | gaiadr4_gaia_source | dr3_neighbourhood | +2.1 |
| nu02 Lup | 67.847 | 0.060 | k24:Gaia EDR3 | 67.978 | 0.018 | gaiadr4_gaia_source | dr3_neighbourhood | +2.1 |
| OT Ser | 87.325 | 0.021 | k24:Gaia EDR3 | 87.422 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +4.1 |
| BD-04 3873 | 52.210 | 0.017 | k24:Gaia EDR3 | 52.218 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +0.4 |
| L 623-94 | 85.473 | 0.025 | k24:Gaia EDR3 | 85.516 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +1.6 |
| HD 136923 | 50.745 | 0.018 | k24:Gaia EDR3 | 50.764 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +0.9 |
| eta CrB A | 55.980 | 0.780 | k24:Hipparcos | 55.292 | 0.597 | gaiadr4_gaia_source | cone (0.65" at J2017.5) | -0.7 |
| Ross 508 | 89.128 | 0.033 | k24:Gaia EDR3 | 89.261 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +3.9 |
| LSPM J1524+2925 | 76.464 | 0.044 | k24:Gaia EDR3 | 76.531 | 0.021 | gaiadr4_gaia_source | dr3_neighbourhood | +1.4 |
| NLTT 40208 | 51.870 | 0.020 | k24:Gaia EDR3 | 51.896 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +1.2 |
| UCAC3 110-177924 | 55.461 | 0.043 | k24:Gaia EDR3 | 55.604 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +3.2 |
| 1RXS J153250.6-541037 | 65.986 | 0.030 | k24:Gaia EDR3 | 66.088 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +3.2 |
| G 201-54 | 60.838 | 0.021 | k24:Gaia EDR3 | 60.932 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | +4.3 |
| 2MASS J15345325+1219495 | 50.083 | 1.536 | k24:Gaia EDR3 | 48.869 | 0.749 | gaiadr4_gaia_source | dr3_neighbourhood | -0.7 |
| 2MASS J15345704-1418486 | 91.422 | 0.112 | k24:Gaia EDR3 | 91.560 | 0.034 | gaiadr4_gaia_source | dr3_neighbourhood | +1.2 |
| G 137-24 | 51.946 | 0.034 | k24:Gaia EDR3 | 52.009 | 0.022 | gaiadr4_gaia_source | dr3_neighbourhood | +1.5 |
| HD 139477 | 51.222 | 0.017 | k24:Gaia EDR3 | 51.235 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +0.7 |
| LP 99-392 | 51.346 | 0.019 | k24:Gaia EDR3 | 51.302 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | -2.2 |
| Ross 513 A | 66.877 | 0.029 | k24:Gaia EDR3 | 67.004 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +4.1 |
| Ross 513 B | 66.929 | 0.020 | k24:Gaia EDR3 | 66.988 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +2.6 |
| G 167-51 | 54.338 | 0.036 | k24:Gaia EDR3 | 54.478 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +3.7 |
| L 480-69 | 99.185 | 0.043 | k24:Gaia EDR3 | 99.160 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | -0.5 |
| Ross 802 | 71.466 | 0.036 | k24:Gaia EDR3 | 71.477 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | +0.3 |
| DENIS-P J153941.96-052042.4 | 59.266 | 0.327 | k24:Gaia EDR3 | 59.453 | 0.194 | gaiadr4_gaia_source | dr3_neighbourhood | +0.5 |
| VB 24 A | 79.854 | 0.018 | k24:Gaia EDR3 | 79.953 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +5.2 |
| VB 24 B | 79.839 | 0.022 | k24:Gaia EDR3 | 79.948 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +4.7 |
| 2MASS J15402966-2613422 | 67.274 | 0.146 | k24:Gaia EDR3 | 67.370 | 0.037 | gaiadr4_gaia_source | dr3_neighbourhood | +0.6 |
| HD 139763 | 64.183 | 0.024 | k24:Gaia EDR3 | 64.179 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | -0.1 |
| g Lup | 57.476 | 0.131 | k24:Gaia EDR3 | 57.538 | 0.042 | gaiadr4_gaia_source | dr3_neighbourhood | +0.5 |
| lambda Ser | 83.921 | 0.150 | k24:Gaia EDR3 | 84.139 | 0.046 | gaiadr4_gaia_source | dr3_neighbourhood | +1.4 |
| HD 140901 A | 65.589 | 0.034 | k24:Gaia EDR3 | 65.668 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +2.2 |
| HD 140901 B | 65.689 | 0.026 | k24:Gaia EDR3 | 65.681 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | -0.3 |
| Wolf 587 | 59.121 | 0.034 | k24:Gaia EDR3 | 59.187 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | +1.9 |
| G 168-14 | 54.105 | 0.026 | k24:Gaia EDR3 | 54.138 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +1.2 |
| UCAC3 113-186615 | 63.829 | 0.135 | k24:Gaia EDR3 | 63.693 | 0.118 | gaiadr4_gaia_source | dr3_neighbourhood | -0.8 |
| chi Her | 62.903 | 0.081 | k24:Gaia EDR3 | 62.895 | 0.025 | gaiadr4_gaia_source | dr3_neighbourhood | -0.1 |
| LP 860-41 | 94.357 | 0.053 | k24:Gaia EDR3 | 94.466 | 0.018 | gaiadr4_gaia_source | dr3_neighbourhood | +2.0 |
| beta TrA | 80.485 | 0.219 | k24:Gaia EDR3 | 80.329 | 0.100 | gaiadr4_gaia_source | dr3_neighbourhood | -0.6 |
| 2MASSW J1555157-095605 | 73.980 | 0.136 | k24:Gaia EDR3 | 73.886 | 0.065 | gaiadr4_gaia_source | dr3_neighbourhood | -0.6 |
| gamma Ser | 89.565 | 0.183 | k24:Gaia EDR3 | 89.291 | 0.049 | gaiadr4_gaia_source | dr3_neighbourhood | -1.4 |
| L 153-43 | 61.220 | 0.021 | k24:Gaia EDR3 | 61.207 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | -0.6 |
| HD 142709 | 67.843 | 0.025 | k24:Gaia EDR3 | 67.856 | 0.014 | gaiadr4_gaia_source | dr3_neighbourhood | +0.4 |
| UCAC4 496-065147 | 52.277 | 0.031 | k24:Gaia EDR3 | 52.379 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +3.2 |
| G 180-18 | 63.173 | 0.021 | k24:Gaia EDR3 | 63.183 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +0.5 |
| BD-07 4156 | 75.294 | 0.023 | k24:Gaia EDR3 | 75.305 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +0.4 |
| WISE J160018.05-454332.7 | 74.332 | 0.728 | k24:Gaia EDR3 | 75.421 | 0.530 | gaiadr4_gaia_source | dr3_neighbourhood | +1.2 |
| rho CrB | 57.108 | 0.051 | k24:Gaia EDR3 | 57.211 | 0.022 | gaiadr4_gaia_source | dr3_neighbourhood | +1.9 |
| G 168-24 | 51.771 | 0.022 | k24:Gaia EDR3 | 51.857 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +3.6 |
| CD-33 10873 B | 66.552 | 0.273 | k24:Gaia EDR3 | 65.229 | 0.095 | gaiadr4_gaia_source | dr3_neighbourhood | -4.6 |
| LSPM J1602+0131 | 59.971 | 0.043 | k24:Gaia EDR3 | 59.975 | 0.018 | gaiadr4_gaia_source | dr3_neighbourhood | +0.1 |
| G 137-78 | 99.795 | 0.033 | k24:Gaia EDR3 | 99.900 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +3.1 |
| LP 684-17 | 57.000 | 0.032 | k24:Gaia EDR3 | 57.047 | 0.013 | gaiadr4_gaia_source | dr3_neighbourhood | +1.4 |
| HD 144579 A | 69.641 | 0.014 | k24:Gaia EDR3 | 69.651 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +0.7 |
| HD 144579 B | 69.638 | 0.019 | k24:Gaia EDR3 | 69.647 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +0.4 |
| LP 861-22 | 58.498 | 0.025 | k24:Gaia EDR3 | 58.636 | 0.013 | gaiadr4_gaia_source | dr3_neighbourhood | +5.0 |
| LP 224-38 | 63.423 | 0.034 | k24:Gaia EDR3 | 63.445 | 0.015 | gaiadr4_gaia_source | dr3_neighbourhood | +0.6 |
| SIPS J1607-0442 | 65.487 | 0.112 | k24:Gaia EDR3 | 65.620 | 0.047 | gaiadr4_gaia_source | dr3_neighbourhood | +1.1 |
| GJ 3942 | 58.997 | 0.013 | k24:Gaia EDR3 | 59.025 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | +1.9 |
| G 137-84 | 73.718 | 0.025 | k24:Gaia EDR3 | 73.806 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +3.3 |
| HD 144628 | 67.447 | 0.019 | k24:Gaia EDR3 | 67.473 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +1.3 |
| LP 684-33 | 59.781 | 0.055 | k24:Gaia EDR3 | 59.756 | 0.022 | gaiadr4_gaia_source | dr3_neighbourhood | -0.4 |
| L 74-208 | 57.678 | 0.020 | k24:Gaia EDR3 | 57.676 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | -0.1 |
| HD 145417 | 73.548 | 0.018 | k24:Gaia EDR3 | 73.567 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +0.9 |
| L 626-41 | 52.892 | 0.027 | k24:Gaia EDR3 | 52.999 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +3.7 |
| LP 624-54 | 68.949 | 0.084 | k24:Gaia EDR3 | 68.879 | 0.027 | gaiadr4_gaia_source | dr3_neighbourhood | -0.8 |
| LP 444-35 | 58.876 | 0.046 | k24:Gaia EDR3 | 58.927 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +1.1 |
| CLS 100 | 56.830 | 0.015 | k24:Gaia EDR3 | 56.879 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +2.8 |
| 18 Sco | 70.737 | 0.063 | k24:Gaia EDR3 | 70.836 | 0.027 | gaiadr4_gaia_source | dr3_neighbourhood | +1.4 |
| 2MASS J16154245+0546400 | 56.176 | 0.146 | k24:Gaia EDR3 | 56.384 | 0.076 | gaiadr4_gaia_source | dr3_neighbourhood | +1.3 |
| 2MASSW J1615441+355900 | 50.157 | 0.287 | k24:Gaia EDR3 | 50.095 | 0.187 | gaiadr4_gaia_source | dr3_neighbourhood | -0.2 |
| HD 147379 | 92.877 | 0.015 | k24:Gaia EDR3 | 92.912 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +2.1 |
| BD+41 2695 | 63.340 | 0.015 | k24:Gaia EDR3 | 63.358 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +1.1 |
| 2MASS J16230269-6905373 | 54.969 | 0.029 | k24:Gaia EDR3 | 55.011 | 0.014 | gaiadr4_gaia_source | dr3_neighbourhood | +1.3 |
| GJ 620 | 60.404 | 0.023 | k24:Gaia EDR3 | 60.374 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | -1.2 |
| HD 147513 | 77.566 | 0.066 | k24:Gaia EDR3 | 77.551 | 0.028 | gaiadr4_gaia_source | dr3_neighbourhood | -0.2 |
| CD-38 10980 | 77.454 | 0.043 | k24:Gaia EDR3 | 77.490 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +0.8 |
| BD-21 4352 | 53.739 | 0.021 | k24:Gaia EDR3 | 53.794 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +2.4 |
| SCR J1626-3812 | 71.737 | 0.049 | k24:Gaia EDR3 | 71.975 | 0.016 | gaiadr4_gaia_source | dr3_neighbourhood | +4.6 |
| HD 148467 | 57.087 | 0.023 | k24:Gaia EDR3 | 57.138 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +2.0 |
| Ross 640 | 62.911 | 0.014 | k24:Gaia EDR3 | 62.931 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +1.2 |
| SCR J1630-3633 A | 59.474 | 0.036 | k24:Gaia EDR3 | 59.660 | 0.023 | gaiadr4_gaia_source | dr3_neighbourhood | +4.3 |
| SCR J1630-3633 B | 59.660 | 0.117 | k24:Gaia EDR3 | 59.440 | 0.034 | gaiadr4_gaia_source | dr3_neighbourhood | -1.8 |
| G 180-60 | 88.823 | 0.026 | k24:Gaia EDR3 | 88.864 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +1.5 |
| UCAC4 686-058038 | 59.700 | 0.021 | k24:Gaia EDR3 | 59.726 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | +1.2 |
| G 138-37 | 59.461 | 0.039 | k24:Gaia EDR3 | 59.532 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +1.7 |
| G 138-38 | 77.353 | 0.027 | k24:Gaia EDR3 | 77.375 | 0.017 | gaiadr4_gaia_source | dr3_neighbourhood | +0.7 |
| G 138-39 | 54.020 | 0.044 | k24:Gaia EDR3 | 54.075 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +1.2 |
| G 138-40 | 64.900 | 0.037 | k24:Gaia EDR3 | 64.890 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | -0.2 |
| L 266-69 | 74.127 | 0.030 | k24:Gaia EDR3 | 74.160 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +1.0 |
| 2MASS J16334976-6808488 | 65.196 | 0.067 | k24:Gaia EDR3 | 65.096 | 0.034 | gaiadr4_gaia_source | dr3_neighbourhood | -1.3 |
| EGGR 258 | 67.354 | 0.021 | k24:Gaia EDR3 | 67.398 | 0.013 | gaiadr4_gaia_source | dr3_neighbourhood | +1.8 |
| L 266-166 | 59.867 | 0.030 | k24:Gaia EDR3 | 59.894 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +0.8 |
| PG 1633+434 | 68.991 | 0.016 | k24:Gaia EDR3 | 69.027 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | +1.8 |
| LP 862-184 | 50.826 | 0.030 | k24:Gaia EDR3 | 50.918 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +2.9 |
| LP 275-68 | 57.992 | 0.113 | k24:Gaia EDR3 | 58.698 | 0.088 | gaiadr4_gaia_source | dr3_neighbourhood | +4.9 |
| UPM J1635-5202 | 65.335 | 0.029 | k24:Gaia EDR3 | 65.497 | 0.013 | gaiadr4_gaia_source | dr3_neighbourhood | +5.0 |
| L 555-14 | 51.520 | 0.026 | k24:Gaia EDR3 | 51.498 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | -0.8 |
| G 138-43 | 66.155 | 0.029 | k24:Gaia EDR3 | 66.231 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +2.6 |
| LP 275-74 | 56.475 | 0.031 | k24:Gaia EDR3 | 56.504 | 0.014 | gaiadr4_gaia_source | dr3_neighbourhood | +0.9 |
| L 267-78 | 53.228 | 0.021 | k24:Gaia EDR3 | 53.265 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +1.6 |
| UCAC4 349-080638 | 50.825 | 0.027 | k24:Gaia EDR3 | 50.909 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +3.0 |
| UCAC4 216-129068 | 51.852 | 0.026 | k24:Gaia EDR3 | 51.883 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +1.1 |
| UCAC4 173-170060 | 50.097 | 0.025 | k24:Gaia EDR3 | 50.179 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | +3.0 |
| LP 625-34 | 88.693 | 0.029 | k24:Gaia EDR3 | 88.733 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +1.3 |
| L 339-19 | 58.966 | 0.023 | k24:Gaia EDR3 | 58.991 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +1.0 |
| CD-43 11010 | 63.456 | 0.019 | k24:Gaia EDR3 | 63.495 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +1.8 |
| HD 150689 | 70.322 | 0.020 | k24:Gaia EDR3 | 70.333 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +0.5 |
| 2MASSW J1645221-131951 | 88.697 | 0.121 | k24:Gaia EDR3 | 88.792 | 0.069 | gaiadr4_gaia_source | dr3_neighbourhood | +0.7 |
| G 138-64 | 63.366 | 0.021 | k24:Gaia EDR3 | 63.363 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | -0.1 |
| LP 276-22 | 84.008 | 0.031 | k24:Gaia EDR3 | 84.035 | 0.013 | gaiadr4_gaia_source | dr3_neighbourhood | +0.8 |
| L 154-205 | 68.555 | 0.020 | k24:Gaia EDR3 | 68.606 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +2.4 |
| L 74-113 | 63.427 | 0.014 | k24:Gaia EDR3 | 63.433 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +0.4 |
| DN Dra | 91.340 | 0.022 | k24:Gaia EDR3 | 91.389 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | +2.1 |
| BD-15 4394 | 52.654 | 0.020 | k24:Gaia EDR3 | 52.672 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +0.8 |
| G 17-38 | 55.098 | 0.021 | k24:Gaia EDR3 | 55.179 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +3.5 |
| G 169-29 | 95.520 | 0.026 | k24:Gaia EDR3 | 95.660 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +5.3 |
| 2MASS J16523515-2900186 | 51.039 | 0.028 | k24:Gaia EDR3 | 51.042 | 0.014 | gaiadr4_gaia_source | dr3_neighbourhood | +0.1 |
| LSPM J1652+6304 | 65.751 | 0.024 | k24:Gaia EDR3 | 65.815 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | +2.6 |
| HD 152391 | 59.480 | 0.023 | k24:Gaia EDR3 | 59.524 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +1.8 |
| SCR J1656-2046 | 61.283 | 0.047 | k24:Gaia EDR3 | 61.392 | 0.022 | gaiadr4_gaia_source | dr3_neighbourhood | +2.1 |
| HD 152705 | 63.726 | 0.020 | k24:Gaia EDR3 | 63.711 | 0.014 | gaiadr4_gaia_source | dr3_neighbourhood | -0.6 |
| HD 153525 | 55.718 | 0.016 | k24:Gaia EDR3 | 55.721 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +0.2 |
| 2MASSW J1658037+702701 | 54.135 | 0.129 | k24:Gaia EDR3 | 54.429 | 0.074 | gaiadr4_gaia_source | dr3_neighbourhood | +2.0 |
| BD+25 3173 | 96.233 | 0.024 | k24:Gaia EDR3 | 96.243 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +0.4 |
| HD 153026 A | 52.903 | 0.021 | k24:Gaia EDR3 | 52.872 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | -1.3 |
| HD 153026 B | 52.855 | 0.015 | k24:Gaia EDR3 | 52.876 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +1.1 |
| PM J16591+2058 A | 50.773 | 0.073 | k24:Gaia EDR3 | 50.920 | 0.045 | gaiadr4_gaia_source | dr3_neighbourhood | +1.7 |
| PM J16591+2058 B | 50.955 | 0.199 | k24:Gaia EDR3 | 50.295 | 0.082 | gaiadr4_gaia_source | dr3_neighbourhood | -3.1 |
| G 139-5 | 51.057 | 0.021 | k24:Gaia EDR3 | 50.976 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | -3.5 |
| G 258-2 | 63.532 | 0.020 | k24:Gaia EDR3 | 63.497 | 0.005 | gaiadr4_gaia_source | dr3_neighbourhood | -1.7 |
| HD 154345 | 54.736 | 0.018 | k24:Gaia EDR3 | 54.759 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +1.2 |
| BD-05 4394 | 50.551 | 0.020 | k24:Gaia EDR3 | 50.599 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +2.1 |
| G 170-12 | 60.734 | 0.031 | k24:Gaia EDR3 | 60.707 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | -0.8 |
| HD 154088 | 54.726 | 0.024 | k24:Gaia EDR3 | 54.748 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +0.9 |
| HD 154363 A | 95.567 | 0.024 | k24:Gaia EDR3 | 95.547 | 0.013 | gaiadr4_gaia_source | dr3_neighbourhood | -0.7 |
| HD 154363 B | 95.560 | 0.021 | k24:Gaia EDR3 | 95.606 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | +1.9 |
| UCAC4 317-104829 | 76.655 | 0.033 | k24:Gaia EDR3 | 76.740 | 0.024 | gaiadr4_gaia_source | dr3_neighbourhood | +2.1 |
| 2MASS J17065487-1314396 | 50.794 | 0.502 | k24:Gaia EDR3 | 50.707 | 0.341 | gaiadr4_gaia_source | dr3_neighbourhood | -0.1 |
| Ross 863 | 70.968 | 0.022 | k24:Gaia EDR3 | 70.993 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +1.0 |
| LSPM J1707+6439 | 55.321 | 0.089 | k24:Gaia EDR3 | 55.344 | 0.039 | gaiadr4_gaia_source | dr3_neighbourhood | +0.2 |
| EGGR 494 | 56.038 | 0.026 | k24:Gaia EDR3 | 56.050 | 0.020 | gaiadr4_gaia_source | dr3_neighbourhood | +0.4 |
| HD 154577 | 72.854 | 0.022 | k24:Gaia EDR3 | 72.865 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +0.5 |
| UCAC4 377-079713 | 52.672 | 0.019 | k24:Gaia EDR3 | 52.676 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +0.2 |
| CD-52 7989 | 78.262 | 0.019 | k24:Gaia EDR3 | 78.322 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +2.8 |
| Wolf 654 | 83.069 | 0.018 | k24:Gaia EDR3 | 83.095 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +1.4 |
| DENIS J171204.4-032328 | 51.130 | 0.055 | k24:Gaia EDR3 | 51.162 | 0.024 | gaiadr4_gaia_source | dr3_neighbourhood | +0.5 |
| Gaia DR2 5972124644679705728 | 51.561 | 0.178 | k24:Gaia EDR3 | 52.001 | 0.119 | gaiadr4_gaia_source | dr3_neighbourhood | +2.1 |
| G 139-21 | 68.299 | 0.065 | k24:Gaia EDR3 | 68.329 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +0.5 |
| BD+11 3149 | 55.017 | 0.029 | k24:Gaia EDR3 | 55.111 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +3.1 |
| LP 687-17 | 51.088 | 0.038 | k24:Gaia EDR3 | 51.121 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +0.8 |
| G 139-27 | 66.134 | 0.031 | k24:Gaia EDR3 | 66.165 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +1.0 |
| HD 156985 | 53.982 | 0.015 | k24:Gaia EDR3 | 54.021 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +2.2 |
| LP 138-36 | 53.937 | 0.018 | k24:Gaia EDR3 | 53.957 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | +1.0 |
| PM J17189-4131 | 88.614 | 0.071 | k24:Gaia EDR3 | 88.757 | 0.020 | gaiadr4_gaia_source | dr3_neighbourhood | +1.9 |
| G 181-39 | 81.739 | 0.028 | k24:Gaia EDR3 | 81.785 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +1.6 |
| Ross 868 | 92.986 | 0.025 | k24:Gaia EDR3 | 93.014 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +1.1 |
| Ross 867 | 92.958 | 0.030 | k24:Gaia EDR3 | 93.011 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +1.7 |
| w Her | 68.558 | 0.055 | k24:Gaia EDR3 | 68.667 | 0.020 | gaiadr4_gaia_source | dr3_neighbourhood | +1.9 |
| G 203-63 | 55.693 | 0.043 | k24:Gaia EDR3 | 55.814 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +2.8 |
| xi Oph A | 57.082 | 0.185 | k24:Gaia EDR3 | 57.167 | 0.046 | gaiadr4_gaia_source | dr3_neighbourhood | +0.4 |
| xi Oph B | 57.168 | 0.035 | k24:Gaia EDR3 | 57.284 | 0.028 | gaiadr4_gaia_source | dr3_neighbourhood | +2.6 |
| 2MASSI J1721039+334415 | 61.790 | 0.156 | k24:Gaia EDR3 | 62.052 | 0.092 | gaiadr4_gaia_source | dr3_neighbourhood | +1.4 |
| G 170-36 | 62.910 | 0.045 | k24:Gaia EDR3 | 62.918 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +0.2 |
| HD 157347 | 50.969 | 0.025 | k24:Gaia EDR3 | 51.079 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +4.1 |
| HD 158633 | 78.175 | 0.023 | k24:Gaia EDR3 | 78.207 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | +1.4 |
| 1RXS J172615.6-031131 | 53.789 | 0.023 | k24:Gaia EDR3 | 53.852 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | +2.4 |
| L 341-114 | 50.913 | 0.022 | k24:Gaia EDR3 | 50.936 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +0.9 |
| L 630-44 | 50.746 | 0.023 | k24:Gaia EDR3 | 50.787 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +1.7 |
| G 139-39 | 54.099 | 0.018 | k24:Gaia EDR3 | 54.102 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +0.2 |
| L 156-46 | 60.722 | 0.036 | k24:Gaia EDR3 | 60.811 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +2.4 |
| UCAC4 806-024613 | 52.883 | 0.017 | k24:Gaia EDR3 | 52.850 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | -1.8 |
| HD 158233 | 54.367 | 0.022 | k24:Gaia EDR3 | 54.404 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +1.5 |
| L 21-3 | 78.506 | 0.017 | k24:Gaia EDR3 | 78.506 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | -0.0 |
| L 269-24 | 62.578 | 0.022 | k24:Gaia EDR3 | 62.601 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +1.0 |
| G 170-42 | 52.906 | 0.020 | k24:Gaia EDR3 | 52.964 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +2.7 |
| BD+05 3409 | 98.844 | 0.016 | k24:Gaia EDR3 | 98.874 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +1.7 |
| HD 158614 A | 60.713 | 1.206 | k24:Gaia DR2 | 61.634 | 0.281 | gaiadr4_gaia_source | cone (0.02" at J2017.5) | +0.7 |
| HD 158614 B | 58.501 | 0.756 | k24:Gaia DR2 | 60.525 | 0.201 | gaiadr4_gaia_source | cone (0.01" at J2017.5) | +2.6 |
| G 259-15 | 77.735 | 0.022 | k24:Gaia EDR3 | 77.769 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +1.5 |
| 2MASS J17312716-0759488 | 54.210 | 0.102 | k24:Gaia EDR3 | 54.203 | 0.046 | gaiadr4_gaia_source | dr3_neighbourhood | -0.1 |
| 2MASS J17312974+2721233 | 83.654 | 0.085 | k24:Gaia EDR3 | 83.774 | 0.038 | gaiadr4_gaia_source | dr3_neighbourhood | +1.3 |
| UCAC4 212-150702 | 50.944 | 0.023 | k24:Gaia EDR3 | 50.964 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +0.8 |
| LP 920-61 A | 54.678 | 0.023 | k24:Gaia EDR3 | 54.748 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +2.8 |
| LP 920-61 B | 54.615 | 0.029 | k24:Gaia EDR3 | 54.670 | 0.027 | gaiadr4_gaia_source | dr3_neighbourhood | +1.4 |
| DENIS-P J1733423-165449 | 54.935 | 0.215 | k24:Gaia EDR3 | 55.094 | 0.125 | gaiadr4_gaia_source | dr3_neighbourhood | +0.6 |
| LP 688-3 | 61.966 | 0.025 | k24:Gaia EDR3 | 62.008 | 0.015 | gaiadr4_gaia_source | dr3_neighbourhood | +1.4 |
| G 226-66 | 69.892 | 0.015 | k24:Gaia EDR3 | 69.925 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +2.0 |
| LP 388-55 B | 66.700 | 1.400 | k24:Dupuy2012 | 65.903 | 0.321 | gaiadr4_gaia_source | cone (0.47" at J2017.5) | -0.6 |
| HD 160964 | 52.493 | 0.017 | k24:Gaia EDR3 | 52.496 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +0.2 |
| Gaia DR2 4053559111471124608 | 53.030 | 0.061 | k24:Gaia EDR3 | 53.151 | 0.028 | gaiadr4_gaia_source | dr3_neighbourhood | +1.8 |
| L 204-148 | 61.152 | 0.031 | k24:Gaia EDR3 | 61.134 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | -0.6 |
| LP 920-23 | 59.666 | 0.029 | k24:Gaia EDR3 | 59.655 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | -0.4 |
| NLTT 45285 | 54.840 | 0.062 | k24:Gaia EDR3 | 55.014 | 0.031 | gaiadr4_gaia_source | dr3_neighbourhood | +2.5 |
| G 259-17 | 64.264 | 0.028 | k24:Gaia EDR3 | 64.193 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | -2.5 |
| 58 Oph | 58.244 | 0.148 | k24:Gaia EDR3 | 58.188 | 0.048 | gaiadr4_gaia_source | dr3_neighbourhood | -0.4 |
| mu Ara | 64.085 | 0.090 | k24:Gaia EDR3 | 64.180 | 0.037 | gaiadr4_gaia_source | dr3_neighbourhood | +1.0 |
| DENIS-P J1745346-164053 | 50.918 | 0.196 | k24:Gaia EDR3 | 50.745 | 0.131 | gaiadr4_gaia_source | dr3_neighbourhood | -0.7 |
| G 170-62 | 66.605 | 0.023 | k24:Gaia EDR3 | 66.686 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +3.4 |
| HD 318327 | 70.679 | 0.019 | k24:Gaia EDR3 | 70.758 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +3.7 |
| SCR J1746-3214 | 82.980 | 0.036 | k24:Gaia EDR3 | 83.087 | 0.014 | gaiadr4_gaia_source | dr3_neighbourhood | +2.7 |
| PM J17476-5436 | 73.990 | 0.045 | k24:Gaia EDR3 | 73.928 | 0.034 | gaiadr4_gaia_source | dr3_neighbourhood | -1.1 |
| UPM J1748-7427 A | 51.893 | 0.018 | k24:Gaia EDR3 | 51.919 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +1.4 |
| UPM J1748-7427 B | 51.901 | 0.017 | k24:Gaia EDR3 | 51.918 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +0.9 |
| LP 278-42 | 67.611 | 0.026 | k24:Gaia EDR3 | 67.592 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | -0.7 |
| 2MASS J17534518-6559559 | 63.584 | 0.263 | k24:Gaia EDR3 | 63.822 | 0.183 | gaiadr4_gaia_source | dr3_neighbourhood | +0.7 |
| L 559-194 | 52.465 | 0.024 | k24:Gaia EDR3 | 52.399 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | -2.6 |
| G 140-19 | 62.163 | 0.023 | k24:Gaia EDR3 | 62.232 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +2.8 |
| L 415-82 | 56.495 | 0.018 | k24:Gaia EDR3 | 56.501 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +0.3 |
| G 204-39 A | 71.495 | 0.015 | k24:Gaia EDR3 | 71.527 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +1.9 |
| G 140-27 | 55.345 | 0.019 | k24:Gaia EDR3 | 55.389 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +2.1 |
| WISE J175839.20-583931.6 | 52.418 | 0.051 | k24:Gaia EDR3 | 52.554 | 0.021 | gaiadr4_gaia_source | dr3_neighbourhood | +2.5 |
| UCAC4 368-118253 | 53.275 | 0.032 | k24:Gaia EDR3 | 53.382 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | +3.1 |
| G 182-36 | 81.739 | 0.019 | k24:Gaia EDR3 | 81.769 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +1.4 |
| UCAC4 520-070249 | 52.174 | 0.017 | k24:Gaia EDR3 | 52.213 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +2.2 |
| HD 165185 | 58.430 | 0.040 | k24:Gaia EDR3 | 58.437 | 0.013 | gaiadr4_gaia_source | dr3_neighbourhood | +0.2 |
| 2MASS J18062369-3601237 | 58.503 | 0.025 | k24:Gaia EDR3 | 58.443 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | -2.3 |
| LP 449-10 | 66.982 | 0.024 | k24:Gaia EDR3 | 66.973 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | -0.4 |
| Gaia EDR3 4171383636445972096 | 53.444 | 0.273 | k24:Gaia EDR3 | 53.565 | 0.104 | gaiadr4_gaia_source | dr3_neighbourhood | +0.4 |
| 2MASSI J1807159+501531 | 68.466 | 0.098 | k24:Gaia EDR3 | 68.693 | 0.058 | gaiadr4_gaia_source | dr3_neighbourhood | +2.0 |
| UCAC4 440-076127 | 54.374 | 0.024 | k24:Gaia EDR3 | 54.457 | 0.014 | gaiadr4_gaia_source | dr3_neighbourhood | +3.0 |
| HD 166620 | 90.123 | 0.016 | k24:Gaia EDR3 | 90.176 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | +3.2 |
| HD 166348 | 75.712 | 0.021 | k24:Gaia EDR3 | 75.729 | 0.014 | gaiadr4_gaia_source | dr3_neighbourhood | +0.7 |
| LP 390-16 | 56.042 | 0.023 | k24:Gaia EDR3 | 56.119 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +3.2 |
| UCAC4 251-162579 | 53.199 | 0.024 | k24:Gaia EDR3 | 53.209 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +0.4 |
| BD+13 3578 | 54.733 | 0.016 | k24:Gaia EDR3 | 54.772 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +2.2 |
| G 21-7 | 62.908 | 0.025 | k24:Gaia EDR3 | 62.984 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +2.8 |
| BD+45 2688 | 57.342 | 0.011 | k24:Gaia EDR3 | 57.346 | 0.005 | gaiadr4_gaia_source | dr3_neighbourhood | +0.4 |
| G 140-51 | 68.248 | 0.030 | k24:Gaia EDR3 | 68.327 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +2.5 |
| LSR J1817+1328 | 66.110 | 0.043 | k24:Gaia EDR3 | 66.117 | 0.025 | gaiadr4_gaia_source | dr3_neighbourhood | +0.1 |
| G 260-1 | 52.938 | 0.018 | k24:Gaia EDR3 | 52.967 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +1.4 |
| 1SWASP J181725.16+482201.8 | 50.403 | 0.015 | k24:Gaia EDR3 | 50.428 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | +1.6 |
| G 204-58 | 88.011 | 0.017 | k24:Gaia EDR3 | 88.105 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +5.0 |
| G 204-57 | 87.981 | 0.021 | k24:Gaia EDR3 | 88.081 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +4.6 |
| HD 168442 | 52.396 | 0.017 | k24:Gaia EDR3 | 52.437 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +2.1 |
| G 21-10 A | 56.265 | 0.045 | k24:Gaia EDR3 | 56.300 | 0.014 | gaiadr4_gaia_source | dr3_neighbourhood | +0.7 |
| G 21-10 B | 56.218 | 0.049 | k24:Gaia EDR3 | 56.261 | 0.036 | gaiadr4_gaia_source | dr3_neighbourhood | +0.7 |
| eta Ser | 52.441 | 0.204 | k24:Gaia EDR3 | 53.076 | 0.094 | gaiadr4_gaia_source | dr3_neighbourhood | +2.8 |
| G 227-28 | 72.952 | 0.023 | k24:Gaia EDR3 | 72.964 | 0.016 | gaiadr4_gaia_source | dr3_neighbourhood | +0.4 |
| Ross 136 | 67.541 | 0.026 | k24:Gaia EDR3 | 67.616 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | +2.7 |
| Ross 708 A | 67.546 | 0.023 | k24:Gaia EDR3 | 67.644 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | +3.8 |
| Ross 708 B | 67.353 | 0.070 | k24:Gaia EDR3 | 67.445 | 0.058 | gaiadr4_gaia_source | dr3_neighbourhood | +1.0 |
| EGGR 176 | 52.469 | 0.039 | k24:Gaia EDR3 | 52.473 | 0.025 | gaiadr4_gaia_source | dr3_neighbourhood | +0.1 |
| G 21-13 | 57.601 | 0.023 | k24:Gaia EDR3 | 57.667 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +2.7 |
| WISEA J182423.61-053653.6 | 75.671 | 0.045 | k24:Gaia EDR3 | 75.790 | 0.017 | gaiadr4_gaia_source | dr3_neighbourhood | +2.5 |
| UCAC4 508-079937 | 50.921 | 0.048 | k24:Gaia EDR3 | 50.933 | 0.036 | gaiadr4_gaia_source | dr3_neighbourhood | +0.2 |
| LSR J1826+3014 | 90.086 | 0.083 | k24:Gaia EDR3 | 90.248 | 0.025 | gaiadr4_gaia_source | dr3_neighbourhood | +1.9 |
| LP 630-81 | 55.315 | 0.024 | k24:Gaia EDR3 | 55.309 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | -0.2 |
| UCAC4 354-132563 | 50.281 | 0.031 | k24:Gaia EDR3 | 50.328 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +1.5 |
| L 489-3 | 71.759 | 0.019 | k24:Gaia EDR3 | 71.770 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +0.5 |
| HD 170493 | 53.159 | 0.029 | k24:Gaia EDR3 | 53.161 | 0.014 | gaiadr4_gaia_source | dr3_neighbourhood | +0.1 |
| EGGR 374 | 58.701 | 0.025 | k24:Gaia EDR3 | 58.714 | 0.016 | gaiadr4_gaia_source | dr3_neighbourhood | +0.4 |
| LP 570-92 | 59.737 | 0.015 | k24:Gaia EDR3 | 59.744 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +0.4 |
| HD 170657 | 75.848 | 0.035 | k24:Gaia EDR3 | 75.905 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +1.6 |
| UCAC3 310-86581 | 54.013 | 0.016 | k24:Gaia EDR3 | 54.019 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | +0.3 |
| G 205-28 | 73.708 | 0.017 | k24:Gaia EDR3 | 73.778 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +3.8 |
| HD 170573 | 52.290 | 0.022 | k24:Gaia EDR3 | 52.314 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +0.9 |
| UCAC4 378-124295 | 50.703 | 0.075 | k24:Gaia EDR3 | 50.834 | 0.018 | gaiadr4_gaia_source | dr3_neighbourhood | +1.7 |
| LP 229-17 | 91.799 | 0.019 | k24:Gaia EDR3 | 91.841 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +2.1 |
| G 205-29 | 53.782 | 0.023 | k24:Gaia EDR3 | 53.783 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | +0.1 |
| BD+45 2743 A | 64.236 | 0.012 | k24:Gaia EDR3 | 64.256 | 0.005 | gaiadr4_gaia_source | dr3_neighbourhood | +1.6 |
| BD+45 2743 B | 64.210 | 0.018 | k24:Gaia EDR3 | 64.270 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | +3.2 |
| LP 923-18 | 58.049 | 0.034 | k24:Gaia EDR3 | 58.077 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +0.8 |
| LP 923-19 | 58.078 | 0.048 | k24:Gaia EDR3 | 58.083 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +0.1 |
| LP 25-2 | 60.999 | 0.021 | k24:Gaia EDR3 | 60.958 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | -1.9 |
| Gaia DR2 4283084190940885888 | 54.880 | 0.576 | k24:Gaia EDR3 | 55.282 | 0.381 | gaiadr4_gaia_source | dr3_neighbourhood | +0.6 |
| Ross 149 | 83.144 | 0.029 | k24:Gaia EDR3 | 83.148 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +0.1 |
| Gaia DR2 6733860940302404864 | 52.488 | 0.061 | k24:Gaia EDR3 | 52.587 | 0.034 | gaiadr4_gaia_source | dr3_neighbourhood | +1.4 |
| 2MASS J18373180+2030424 | 57.643 | 0.030 | k24:Gaia EDR3 | 57.679 | 0.015 | gaiadr4_gaia_source | dr3_neighbourhood | +1.1 |
| G 155-29 | 74.792 | 0.053 | k24:Gaia EDR3 | 74.915 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +2.3 |
| HD 172051 | 76.740 | 0.049 | k24:Gaia EDR3 | 76.754 | 0.013 | gaiadr4_gaia_source | dr3_neighbourhood | +0.3 |
| LP 335-12 | 82.356 | 0.044 | k24:Gaia EDR3 | 82.434 | 0.019 | gaiadr4_gaia_source | dr3_neighbourhood | +1.6 |
| Wolf 1466 | 56.257 | 0.016 | k24:Gaia EDR3 | 56.304 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +2.6 |
| BD-13 5069 | 58.841 | 0.030 | k24:Gaia EDR3 | 58.865 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +0.8 |
| 2MASS J18410977-4347327 | 79.933 | 0.041 | k24:Gaia EDR3 | 79.948 | 0.016 | gaiadr4_gaia_source | dr3_neighbourhood | +0.3 |
| G 205-35 | 80.104 | 0.017 | k24:Gaia EDR3 | 80.145 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | +2.2 |
| Ross 145 | 92.613 | 0.017 | k24:Gaia EDR3 | 92.620 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +0.4 |
| LP 867-15 | 94.216 | 0.029 | k24:Gaia EDR3 | 94.208 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | -0.2 |
| V816 Her | 91.464 | 0.028 | k24:Gaia EDR3 | 91.430 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | -1.1 |
| L 273-106 | 97.660 | 0.030 | k24:Gaia EDR3 | 97.684 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +0.8 |
| LP 229-30 | 69.635 | 0.042 | k24:Gaia EDR3 | 69.750 | 0.018 | gaiadr4_gaia_source | dr3_neighbourhood | +2.5 |
| UCAC3 152-281176 | 55.200 | 0.042 | k24:Gaia EDR3 | 55.070 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | -3.0 |
| UCAC3 152-281185 | 55.125 | 0.044 | k24:Gaia EDR3 | 55.090 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | -0.8 |
| TYC 460-624-1 | 52.991 | 0.030 | k24:Gaia EDR3 | 52.987 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | -0.1 |
| LP 280-16 | 54.946 | 0.070 | k24:Gaia EDR3 | 55.075 | 0.029 | gaiadr4_gaia_source | dr3_neighbourhood | +1.7 |
| G 184-24 | 71.049 | 0.022 | k24:Gaia EDR3 | 71.077 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +1.2 |
| 110 Her | 51.674 | 0.121 | k24:Gaia EDR3 | 51.721 | 0.041 | gaiadr4_gaia_source | dr3_neighbourhood | +0.4 |
| HD 173818 | 70.133 | 0.026 | k24:Gaia EDR3 | 70.126 | 0.013 | gaiadr4_gaia_source | dr3_neighbourhood | -0.3 |
| G 155-42 | 58.599 | 0.021 | k24:Gaia EDR3 | 58.623 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +1.0 |
| HD 174080 | 59.234 | 0.019 | k24:Gaia EDR3 | 59.287 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +2.3 |
| L 345-91 A | 56.942 | 0.025 | k24:Gaia EDR3 | 56.957 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +0.5 |
| L 345-91 B | 56.898 | 0.026 | k24:Gaia EDR3 | 56.950 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | +1.8 |
| DENIS J184851.0-821441 | 57.031 | 0.044 | k24:Gaia EDR3 | 57.107 | 0.019 | gaiadr4_gaia_source | dr3_neighbourhood | +1.6 |
| HD 229590 | 59.778 | 0.018 | k24:Gaia EDR3 | 59.832 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +2.7 |
| LP 691-15 | 58.358 | 0.031 | k24:Gaia EDR3 | 58.412 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +1.6 |
| L 207-41 | 79.416 | 0.029 | k24:Gaia EDR3 | 79.434 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +0.6 |
| G 184-31 | 83.787 | 0.031 | k24:Gaia EDR3 | 83.729 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | -1.8 |
| CD-27 13268 | 56.660 | 0.018 | k24:Gaia EDR3 | 56.673 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +0.6 |
| Smethells 22 | 59.781 | 0.017 | k24:Gaia EDR3 | 59.771 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | -0.5 |
| G 205-38 | 50.906 | 0.015 | k24:Gaia EDR3 | 50.912 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | +0.4 |
| G 184-36 | 55.146 | 0.017 | k24:Gaia EDR3 | 55.170 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +1.3 |
| HD 229793 | 65.759 | 0.016 | k24:Gaia EDR3 | 65.735 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | -1.3 |
| L 489-43 | 64.741 | 0.053 | k24:Gaia EDR3 | 64.714 | 0.043 | gaiadr4_gaia_source | dr3_neighbourhood | -0.4 |
| L 489-58 | 80.414 | 0.027 | k24:Gaia EDR3 | 80.443 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +1.0 |
| 2MASS J18545092-5704417 | 56.434 | 0.127 | k24:Gaia EDR3 | 56.410 | 0.032 | gaiadr4_gaia_source | dr3_neighbourhood | -0.2 |
| HD 230017 B | 53.644 | 0.043 | k24:Gaia EDR3 | 53.743 | 0.024 | gaiadr4_gaia_source | dr3_neighbourhood | +2.0 |
| UCAC4 505-095429 | 53.838 | 0.025 | k24:Gaia EDR3 | 53.876 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +1.5 |
| UCAC4 665-070620 | 52.041 | 0.019 | k24:Gaia EDR3 | 52.122 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | +4.0 |
| SCR J1855-6914 | 86.141 | 0.042 | k24:Gaia EDR3 | 86.206 | 0.013 | gaiadr4_gaia_source | dr3_neighbourhood | +1.5 |
| UCAC3 42-239515 | 61.190 | 0.027 | k24:Gaia EDR3 | 61.256 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +2.3 |
| HD 176029 | 90.021 | 0.021 | k24:Gaia EDR3 | 90.041 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +0.8 |
| CD-48 12818 | 70.595 | 0.026 | k24:Gaia EDR3 | 70.680 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | +2.9 |
| G 141-53 | 52.950 | 0.025 | k24:Gaia EDR3 | 53.034 | 0.013 | gaiadr4_gaia_source | dr3_neighbourhood | +3.0 |
| LAWD 73 | 77.670 | 0.016 | k24:Gaia EDR3 | 77.721 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +2.9 |
| UPM J1903-0932 | 57.356 | 0.028 | k24:Gaia EDR3 | 57.356 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | +0.0 |
| L 850-62 | 53.838 | 0.017 | k24:Gaia EDR3 | 53.863 | 0.013 | gaiadr4_gaia_source | dr3_neighbourhood | +1.1 |
| gamma CrA A | 58.696 | 0.347 | k24:Gaia DR2 | 58.326 | 0.197 | gaiadr4_gaia_source | cone (0.00" at J2017.5) | -0.9 |
| gamma CrA B | 57.858 | 0.306 | k24:Gaia DR2 | 58.455 | 0.171 | gaiadr4_gaia_source | cone (0.01" at J2017.5) | +1.7 |
| WISEP J190648.47+401106.8 | 59.671 | 0.105 | k24:Gaia EDR3 | 59.814 | 0.062 | gaiadr4_gaia_source | dr3_neighbourhood | +1.2 |
| HD 177565 | 58.986 | 0.038 | k24:Gaia EDR3 | 59.103 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +3.0 |
| NLTT 47423 | 50.656 | 0.059 | k24:Gaia EDR3 | 50.629 | 0.025 | gaiadr4_gaia_source | dr3_neighbourhood | -0.4 |
| G 207-18 | 52.472 | 0.017 | k24:Gaia EDR3 | 52.484 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +0.6 |
| G 207-19 | 80.183 | 0.016 | k24:Gaia EDR3 | 80.202 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +1.0 |
| G 142-11 | 97.242 | 0.045 | k24:Gaia EDR3 | 97.307 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +1.4 |
| G 207-22 | 55.783 | 0.030 | k24:Gaia EDR3 | 55.858 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +2.4 |
| UCAC2 16493854 | 87.084 | 0.072 | k24:Gaia EDR3 | 87.072 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | -0.2 |
| Ross 734 | 55.223 | 0.022 | k24:Gaia EDR3 | 55.255 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +1.3 |
| UCAC4 872-007094 | 70.141 | 0.015 | k24:Gaia EDR3 | 70.163 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +1.3 |
| SCR J1918-4554 | 51.338 | 0.040 | k24:Gaia EDR3 | 51.440 | 0.020 | gaiadr4_gaia_source | dr3_neighbourhood | +2.3 |
| L 160-5 | 58.679 | 0.022 | k24:Gaia EDR3 | 58.661 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | -0.8 |
| LAWD 74 | 95.176 | 0.029 | k24:Gaia EDR3 | 95.272 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +3.1 |
| L 923-22 | 95.178 | 0.031 | k24:Gaia EDR3 | 95.219 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +1.2 |
| L 22-69 | 80.113 | 0.021 | k24:Gaia EDR3 | 80.122 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | +0.4 |
| UCAC4 482-095741 | 55.103 | 0.034 | k24:Gaia EDR3 | 55.157 | 0.025 | gaiadr4_gaia_source | dr3_neighbourhood | +1.3 |
| 2MASS J19212977-2915507 | 66.483 | 0.077 | k24:Gaia EDR3 | 66.710 | 0.031 | gaiadr4_gaia_source | dr3_neighbourhood | +2.7 |
| G 185-18 | 94.399 | 0.043 | k24:Gaia EDR3 | 94.353 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | -1.0 |
| GD 219 | 50.308 | 0.030 | k24:Gaia EDR3 | 50.386 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +2.5 |
| G 22-26 | 94.193 | 0.026 | k24:Gaia EDR3 | 94.233 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +1.4 |
| SCR J1922-3503 | 53.150 | 0.022 | k24:Gaia EDR3 | 53.221 | 0.013 | gaiadr4_gaia_source | dr3_neighbourhood | +2.8 |
| G 261-6 | 94.067 | 0.020 | k24:Gaia EDR3 | 94.095 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +1.3 |
| b Aql | 67.015 | 0.066 | k24:Gaia EDR3 | 67.032 | 0.026 | gaiadr4_gaia_source | dr3_neighbourhood | +0.2 |
| Ross 164 | 59.616 | 0.023 | k24:Gaia EDR3 | 59.675 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +2.3 |
| 2MASS J19251275+0700362 | 88.997 | 0.627 | k24:Gaia EDR3 | 89.547 | 0.372 | gaiadr4_gaia_source | dr3_neighbourhood | +0.8 |
| G 185-23 | 53.825 | 0.021 | k24:Gaia EDR3 | 53.875 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +2.2 |
| G 208-25 | 55.063 | 0.013 | k24:Gaia EDR3 | 55.103 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +2.5 |
| UCAC3 31-98928 | 61.638 | 0.015 | k24:Gaia EDR3 | 61.694 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +3.4 |
| 2MASS J19310458-0306186 | 54.508 | 0.040 | k24:Gaia EDR3 | 54.598 | 0.019 | gaiadr4_gaia_source | dr3_neighbourhood | +2.0 |
| HD 183870 A | 56.566 | 0.023 | k24:Gaia EDR3 | 56.549 | 0.013 | gaiadr4_gaia_source | dr3_neighbourhood | -0.6 |
| HD 183870 B | 56.587 | 0.028 | k24:Gaia EDR3 | 56.551 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | -1.2 |
| L 275-26 | 54.510 | 0.029 | k24:Gaia EDR3 | 54.504 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | -0.2 |
| HD 184489 | 69.257 | 0.015 | k24:Gaia EDR3 | 69.275 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +1.0 |
| Wolf 1108 | 65.745 | 0.014 | k24:Gaia EDR3 | 65.798 | 0.005 | gaiadr4_gaia_source | dr3_neighbourhood | +3.4 |
| theta Cyg | 54.270 | 0.086 | k24:Gaia EDR3 | 54.501 | 0.030 | gaiadr4_gaia_source | dr3_neighbourhood | +2.5 |
| PY Vul | 54.777 | 0.016 | k24:Gaia EDR3 | 54.811 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +2.0 |
| LP 925-27 | 50.478 | 0.021 | k24:Gaia EDR3 | 50.534 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +2.4 |
| G 125-23 | 56.189 | 0.016 | k24:Gaia EDR3 | 56.291 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +5.8 |
| 1RXS J194213.0-204547 | 63.096 | 0.028 | k24:Gaia EDR3 | 63.169 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +2.4 |
| LP 925-37 | 57.827 | 0.021 | k24:Gaia EDR3 | 57.883 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +2.5 |
| G 125-30 | 72.700 | 0.014 | k24:Gaia EDR3 | 72.740 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +2.6 |
| HD 331161 B | 71.684 | 0.036 | k24:Gaia EDR3 | 71.775 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +2.4 |
| WT 2180 | 51.137 | 0.034 | k24:Gaia EDR3 | 51.157 | 0.018 | gaiadr4_gaia_source | dr3_neighbourhood | +0.5 |
| G 125-34 | 74.385 | 0.020 | k24:Gaia EDR3 | 74.496 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +5.4 |
| omicron Aql A | 51.313 | 0.090 | k24:Gaia EDR3 | 51.281 | 0.031 | gaiadr4_gaia_source | dr3_neighbourhood | -0.3 |
| G 208-42 | 83.494 | 0.017 | k24:Gaia EDR3 | 83.549 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | +3.0 |
| PM J19515-3510 A | 88.207 | 0.074 | k24:Gaia EDR3 | 88.831 | 0.071 | gaiadr4_gaia_source | dr3_neighbourhood | +6.1 |
| L 349-68 | 51.062 | 0.037 | k24:Gaia EDR3 | 51.063 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +0.0 |
| HD 188088 B | 70.693 | 0.027 | k24:Gaia EDR3 | 70.754 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | +2.1 |
| beta Aql A | 73.525 | 0.141 | k24:Gaia EDR3 | 73.332 | 0.047 | gaiadr4_gaia_source | dr3_neighbourhood | -1.3 |
| Gaia DR2 2034222547248988032 | 55.067 | 0.960 | k24:Gaia EDR3 | 56.533 | 0.489 | gaiadr4_gaia_source | dr3_neighbourhood | +1.4 |
| LAWD 79 | 86.466 | 0.016 | k24:Gaia EDR3 | 86.513 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +2.4 |
| HD 188474 | 51.157 | 0.025 | k24:Gaia EDR3 | 51.175 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | +0.6 |
| HD 188807 | 55.824 | 0.025 | k24:Gaia EDR3 | 55.864 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +1.5 |
| G 23-19 | 64.147 | 0.025 | k24:Gaia EDR3 | 64.163 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +0.6 |
| G 260-38 | 53.808 | 0.017 | k24:Gaia EDR3 | 53.809 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | +0.1 |
| LSR J2000+3057 | 85.676 | 0.032 | k24:Gaia EDR3 | 85.727 | 0.013 | gaiadr4_gaia_source | dr3_neighbourhood | +1.5 |
| HD 189733 | 50.567 | 0.016 | k24:Gaia EDR3 | 50.635 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +3.6 |
| UCAC3 226-217434 | 50.629 | 0.014 | k24:Gaia EDR3 | 50.626 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | -0.2 |
| NLTT 48567 | 50.263 | 0.019 | k24:Gaia EDR3 | 50.287 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +1.2 |
| UPM J2001+6953 | 53.169 | 0.026 | k24:Gaia EDR3 | 53.217 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | +1.7 |
| USNO-B1.0 0355-00820305 | 55.517 | 0.053 | k24:Gaia EDR3 | 55.506 | 0.028 | gaiadr4_gaia_source | dr3_neighbourhood | -0.2 |
| HD 190007 | 78.647 | 0.020 | k24:Gaia EDR3 | 78.677 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +1.3 |
| HD 190360 | 62.486 | 0.035 | k24:Gaia EDR3 | 62.553 | 0.014 | gaiadr4_gaia_source | dr3_neighbourhood | +1.7 |
| G 125-55 | 62.527 | 0.022 | k24:Gaia EDR3 | 62.619 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +3.9 |
| G 23-24 | 75.255 | 0.024 | k24:Gaia EDR3 | 75.282 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +1.1 |
| HD 190404 | 64.012 | 0.016 | k24:Gaia EDR3 | 64.044 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +1.7 |
| LP 694-16 | 51.822 | 0.024 | k24:Gaia EDR3 | 51.793 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | -1.1 |
| L 115-21 | 77.794 | 0.040 | k24:Gaia EDR3 | 77.825 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +0.8 |
| L 115-22 | 77.865 | 0.040 | k24:Gaia EDR3 | 77.806 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | -1.4 |
| 15 Sge A | 56.269 | 0.043 | k24:Gaia EDR3 | 56.531 | 0.039 | gaiadr4_gaia_source | dr3_neighbourhood | +4.5 |
| LP 870-65 | 54.792 | 0.044 | k24:Gaia EDR3 | 54.974 | 0.014 | gaiadr4_gaia_source | dr3_neighbourhood | +4.0 |
| 2MASS J20045709+0321076 | 58.746 | 0.025 | k24:Gaia EDR3 | 58.737 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | -0.3 |
| HD 189567 | 55.765 | 0.025 | k24:Gaia EDR3 | 55.756 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | -0.4 |
| EGGR 498 | 57.815 | 0.063 | k24:Gaia EDR3 | 57.817 | 0.045 | gaiadr4_gaia_source | dr3_neighbourhood | +0.0 |
| UCAC3 136-432913 | 50.592 | 0.024 | k24:Gaia EDR3 | 50.574 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | -0.7 |
| UCAC4 112-123980 | 51.436 | 0.021 | k24:Gaia EDR3 | 51.429 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | -0.3 |
| CD-32 15723 | 68.116 | 0.033 | k24:Gaia EDR3 | 68.117 | 0.014 | gaiadr4_gaia_source | dr3_neighbourhood | +0.0 |
| UCAC4 240-176851 | 64.894 | 0.033 | k24:Gaia EDR3 | 64.892 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | -0.0 |
| UCAC4 444-118477 | 92.653 | 0.044 | k24:Gaia EDR3 | 92.605 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | -1.0 |
| LTT 7967 | 51.967 | 0.021 | k24:Gaia EDR3 | 52.013 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +1.9 |
| 2MASS J20103539+0634367 | 61.849 | 0.145 | k24:Gaia EDR3 | 62.266 | 0.062 | gaiadr4_gaia_source | dr3_neighbourhood | +2.6 |
| UPM J2010+2812 | 54.962 | 0.023 | k24:Gaia EDR3 | 54.997 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | +1.4 |
| HD 193202 | 59.418 | 0.014 | k24:Gaia EDR3 | 59.459 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +2.6 |
| CD-30 17706 | 61.694 | 0.032 | k24:Gaia EDR3 | 61.751 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +1.7 |
| SCR J2012-5956 | 60.795 | 0.034 | k24:Gaia EDR3 | 60.815 | 0.023 | gaiadr4_gaia_source | dr3_neighbourhood | +0.5 |
| 2MASS J20125255+1246315 | 51.937 | 0.084 | k24:Gaia EDR3 | 51.900 | 0.036 | gaiadr4_gaia_source | dr3_neighbourhood | -0.4 |
| 2MASS J20125995+0112584 | 50.153 | 0.221 | k24:Gaia EDR3 | 50.944 | 0.215 | gaiadr4_gaia_source | dr3_neighbourhood | +2.6 |
| HD 192263 | 50.943 | 0.023 | k24:Gaia EDR3 | 50.965 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | +0.8 |
| SIPS J2016-7531 | 66.232 | 0.021 | k24:Gaia EDR3 | 66.282 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +2.1 |
| HD 193664 | 57.204 | 0.021 | k24:Gaia EDR3 | 57.235 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +1.4 |
| LP 455-12 | 57.179 | 0.019 | k24:Gaia EDR3 | 57.217 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +1.8 |
| HD 192961 | 54.044 | 0.029 | k24:Gaia EDR3 | 54.086 | 0.013 | gaiadr4_gaia_source | dr3_neighbourhood | +1.3 |
| LEHPM 2-783 | 61.160 | 0.054 | k24:Gaia EDR3 | 61.367 | 0.024 | gaiadr4_gaia_source | dr3_neighbourhood | +3.5 |
| EC 20173-3036 | 57.273 | 0.021 | k24:Gaia EDR3 | 57.299 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +1.1 |
| G 186-24 | 53.256 | 0.016 | k24:Gaia EDR3 | 53.307 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +2.9 |
| UCAC4 612-098946 | 51.126 | 0.020 | k24:Gaia EDR3 | 51.151 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +1.1 |
| 2MASS J20232212+0800149 | 50.457 | 0.019 | k24:Gaia EDR3 | 50.470 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +0.6 |
| LTT 8096 | 57.820 | 0.026 | k24:Gaia EDR3 | 57.823 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +0.1 |
| CD-28 16676 | 69.960 | 0.046 | k24:Gaia EDR3 | 69.981 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +0.5 |
| HD 194640 | 51.799 | 0.019 | k24:Gaia EDR3 | 51.815 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +0.7 |
| L 46-96 | 77.696 | 0.021 | k24:Gaia EDR3 | 77.659 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | -1.7 |
| G 210-20 | 56.199 | 0.015 | k24:Gaia EDR3 | 56.230 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +1.9 |
| LP 755-19 | 54.552 | 0.032 | k24:Gaia EDR3 | 54.521 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | -0.9 |
| LP 106-304 | 55.902 | 0.031 | k24:Gaia EDR3 | 55.956 | 0.014 | gaiadr4_gaia_source | dr3_neighbourhood | +1.6 |
| G 230-42 | 62.585 | 0.020 | k24:Gaia EDR3 | 62.583 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | -0.1 |
| HD 340611 | 67.409 | 0.037 | k24:Gaia EDR3 | 67.456 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +1.2 |
| CD-36 14261 | 59.214 | 0.024 | k24:Gaia EDR3 | 59.198 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | -0.6 |
| G 209-38 | 61.132 | 0.017 | k24:Gaia EDR3 | 61.177 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | +2.5 |
| UPM J2037-4643 | 58.032 | 0.017 | k24:Gaia EDR3 | 58.090 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +3.0 |
| LP 927-32 | 55.895 | 0.053 | k24:Gaia EDR3 | 56.018 | 0.025 | gaiadr4_gaia_source | dr3_neighbourhood | +2.1 |
| HD 196761 | 68.156 | 0.030 | k24:Gaia EDR3 | 68.137 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | -0.6 |
| HD 196877 | 81.028 | 0.023 | k24:Gaia EDR3 | 81.029 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | +0.0 |
| LP 695-372 | 59.968 | 0.048 | k24:Gaia EDR3 | 60.015 | 0.023 | gaiadr4_gaia_source | dr3_neighbourhood | +0.9 |
| BD-19 5899 | 52.435 | 0.019 | k24:Gaia EDR3 | 52.524 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +4.1 |
| EGGR 140 | 51.099 | 0.025 | k24:Gaia EDR3 | 51.104 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +0.2 |
| LSPM J2044+1517 | 96.202 | 0.057 | k24:Gaia EDR3 | 96.337 | 0.028 | gaiadr4_gaia_source | dr3_neighbourhood | +2.1 |
| BD+44 3567 | 82.890 | 0.017 | k24:Gaia EDR3 | 82.901 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +0.6 |
| eta Cep | 69.598 | 0.128 | k24:Gaia EDR3 | 69.806 | 0.039 | gaiadr4_gaia_source | dr3_neighbourhood | +1.6 |
| psi Cap | 68.337 | 0.182 | k24:Gaia EDR3 | 68.532 | 0.045 | gaiadr4_gaia_source | dr3_neighbourhood | +1.0 |
| L 23-30 | 93.743 | 0.018 | k24:Gaia EDR3 | 93.778 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +1.8 |
| LP 756-3 | 51.632 | 0.026 | k24:Gaia EDR3 | 51.632 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | -0.0 |
| G 25-4 | 56.646 | 0.023 | k24:Gaia EDR3 | 56.670 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +1.0 |
| EGGR 261 | 56.865 | 0.019 | k24:Gaia EDR3 | 56.899 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +1.7 |
| 2MASS J20492745+3336512 | 59.700 | 0.043 | k24:Gaia EDR3 | 59.746 | 0.019 | gaiadr4_gaia_source | dr3_neighbourhood | +1.0 |
| LP 816-10 | 53.282 | 0.054 | k24:Gaia EDR3 | 53.259 | 0.030 | gaiadr4_gaia_source | dr3_neighbourhood | -0.4 |
| L 46-163 | 58.755 | 0.014 | k24:Gaia EDR3 | 58.782 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | +1.7 |
| UCAC4 325-215293 | 55.611 | 0.043 | k24:Gaia EDR3 | 55.671 | 0.030 | gaiadr4_gaia_source | dr3_neighbourhood | +1.1 |
| G 212-5 | 60.019 | 0.018 | k24:Gaia EDR3 | 60.032 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | +0.7 |
| UCAC3 177-269680 | 58.408 | 0.060 | k24:Gaia EDR3 | 58.403 | 0.013 | gaiadr4_gaia_source | dr3_neighbourhood | -0.1 |
| G 25-8 | 77.941 | 0.029 | k24:Gaia EDR3 | 78.008 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +2.2 |
| LP 756-18 | 80.205 | 0.040 | k24:Gaia EDR3 | 80.236 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | +0.7 |
| LP 872-27 | 52.596 | 0.027 | k24:Gaia EDR3 | 52.626 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +1.0 |
| Wolf 896 | 61.976 | 0.027 | k24:Gaia EDR3 | 62.004 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +1.0 |
| Ross 193 B | 61.760 | 0.052 | k24:Gaia EDR3 | 61.837 | 0.039 | gaiadr4_gaia_source | dr3_neighbourhood | +1.2 |
| Wolf 1373 | 69.298 | 0.025 | k24:Gaia EDR3 | 69.260 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | -1.4 |
| DENIS-P J205754.1-025229 | 64.710 | 0.166 | k24:Gaia EDR3 | 64.970 | 0.107 | gaiadr4_gaia_source | dr3_neighbourhood | +1.3 |
| L 424-30 | 53.354 | 0.026 | k24:Gaia EDR3 | 53.343 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | -0.4 |
| APMPM J2101-4125 | 53.268 | 0.033 | k24:Gaia EDR3 | 53.212 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | -1.6 |
| WT 765 | 74.946 | 0.031 | k24:Gaia EDR3 | 74.991 | 0.022 | gaiadr4_gaia_source | dr3_neighbourhood | +1.2 |
| Wolf 906 | 69.022 | 0.028 | k24:Gaia EDR3 | 69.018 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | -0.1 |
| HD 200560 B | 51.205 | 0.048 | k24:Gaia EDR3 | 51.420 | 0.036 | gaiadr4_gaia_source | dr3_neighbourhood | +3.6 |
| L 211-59 | 80.021 | 0.031 | k24:Gaia EDR3 | 80.070 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +1.5 |
| 2MASSI J2104149-103736 | 58.018 | 0.265 | k24:Gaia EDR3 | 57.968 | 0.162 | gaiadr4_gaia_source | dr3_neighbourhood | -0.2 |
| Ross 769 | 54.618 | 0.017 | k24:Gaia EDR3 | 54.588 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | -1.6 |
| PM J21052-5503 | 62.794 | 0.030 | k24:Gaia EDR3 | 62.805 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +0.3 |
| HD 200779 | 66.463 | 0.022 | k24:Gaia EDR3 | 66.512 | 0.014 | gaiadr4_gaia_source | dr3_neighbourhood | +1.9 |
| Wolf 918 | 84.440 | 0.026 | k24:Gaia EDR3 | 84.485 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +1.6 |
| HD 200525 B | 50.599 | 0.040 | k24:Gaia EDR3 | 50.709 | 0.013 | gaiadr4_gaia_source | dr3_neighbourhood | +2.7 |
| LP 757-92 | 52.814 | 0.040 | k24:Gaia EDR3 | 52.722 | 0.017 | gaiadr4_gaia_source | dr3_neighbourhood | -2.1 |
| CD-44 14334 | 63.389 | 0.024 | k24:Gaia EDR3 | 63.468 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +3.1 |
| LAWD 83 | 61.809 | 0.015 | k24:Gaia EDR3 | 61.876 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +3.9 |
| LSPM J2116+0234 | 56.691 | 0.022 | k24:Gaia EDR3 | 56.694 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +0.1 |
| HD 202575 | 61.838 | 0.023 | k24:Gaia EDR3 | 61.892 | 0.014 | gaiadr4_gaia_source | dr3_neighbourhood | +2.0 |
| EGGR 378 | 57.764 | 0.022 | k24:Gaia EDR3 | 57.830 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | +2.9 |
| HD 203040 | 63.386 | 0.024 | k24:Gaia EDR3 | 63.372 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | -0.5 |
| GAT 1383 | 68.921 | 0.022 | k24:Gaia EDR3 | 68.901 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | -0.8 |
| WISEA J212657.77+253059.7 | 55.264 | 0.089 | k24:Gaia EDR3 | 55.524 | 0.051 | gaiadr4_gaia_source | dr3_neighbourhood | +2.5 |
| Wolf 920 | 59.632 | 0.033 | k24:Gaia EDR3 | 59.654 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +0.6 |
| 2MASS J21272531+5553150 | 57.547 | 0.060 | k24:Gaia EDR3 | 57.614 | 0.027 | gaiadr4_gaia_source | dr3_neighbourhood | +1.0 |
| UCAC2 1243877 | 54.489 | 0.017 | k24:Gaia EDR3 | 54.530 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | +2.3 |
| HD 204587 | 56.426 | 0.024 | k24:Gaia EDR3 | 56.431 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +0.2 |
| L 425-35 | 82.092 | 0.028 | k24:Gaia EDR3 | 82.079 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | -0.5 |
| Wolf 923 | 59.753 | 0.027 | k24:Gaia EDR3 | 59.709 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | -1.5 |
| G 26-14 | 59.201 | 0.032 | k24:Gaia EDR3 | 59.220 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +0.6 |
| LP 638-66 | 59.241 | 0.033 | k24:Gaia EDR3 | 59.199 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | -1.2 |
| WT 792 | 59.020 | 0.033 | k24:Gaia EDR3 | 59.107 | 0.015 | gaiadr4_gaia_source | dr3_neighbourhood | +2.4 |
| Wolf 926 | 56.715 | 0.033 | k24:Gaia EDR3 | 56.766 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +1.5 |
| SCR J2135-5325 | 50.247 | 0.024 | k24:Gaia EDR3 | 50.253 | 0.014 | gaiadr4_gaia_source | dr3_neighbourhood | +0.2 |
| UCAC4 230-189452 | 70.492 | 0.033 | k24:Gaia EDR3 | 70.363 | 0.013 | gaiadr4_gaia_source | dr3_neighbourhood | -3.6 |
| HD 205390 | 67.500 | 0.018 | k24:Gaia EDR3 | 67.500 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | -0.0 |
| UCAC3 160-291784 | 51.898 | 0.021 | k24:Gaia EDR3 | 51.875 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | -1.0 |
| 2MASS J21373742+0808463 | 66.365 | 0.664 | k24:Gaia EDR3 | 66.617 | 0.383 | gaiadr4_gaia_source | dr3_neighbourhood | +0.3 |
| BD+27 4120 A | 76.261 | 0.018 | k24:Gaia EDR3 | 76.376 | 0.017 | gaiadr4_gaia_source | dr3_neighbourhood | +4.6 |
| 2MASS J21381698+5257188 | 55.013 | 0.047 | k24:Gaia EDR3 | 55.034 | 0.021 | gaiadr4_gaia_source | dr3_neighbourhood | +0.4 |
| L 570-29 | 82.677 | 0.045 | k24:Gaia EDR3 | 82.685 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | +0.2 |
| L 714-88 | 51.399 | 0.071 | k24:Gaia EDR3 | 50.959 | 0.064 | gaiadr4_gaia_source | dr3_neighbourhood | -4.6 |
| L 570-26 | 62.070 | 0.022 | k24:Gaia EDR3 | 62.105 | 0.016 | gaiadr4_gaia_source | dr3_neighbourhood | +1.3 |
| EGGR 148 | 90.545 | 0.017 | k24:Gaia EDR3 | 90.568 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +1.2 |
| PHL 1716 | 55.096 | 0.027 | k24:Gaia EDR3 | 55.067 | 0.017 | gaiadr4_gaia_source | dr3_neighbourhood | -0.9 |
| G 126-31 | 58.585 | 0.026 | k24:Gaia EDR3 | 58.664 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +2.8 |
| BD+40 4631 | 50.410 | 0.014 | k24:Gaia EDR3 | 50.466 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | +3.7 |
| HN Peg A | 55.148 | 0.035 | k24:Gaia EDR3 | 55.288 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +3.8 |
| Wolf 937 | 59.837 | 0.040 | k24:Gaia EDR3 | 59.797 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | -1.0 |
| G 264-12 | 62.553 | 0.021 | k24:Gaia EDR3 | 62.522 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | -1.4 |
| Wolf 940 A | 80.738 | 0.052 | k24:Gaia EDR3 | 80.720 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | -0.3 |
| L 2-77 | 64.292 | 0.021 | k24:Gaia EDR3 | 64.338 | 0.005 | gaiadr4_gaia_source | dr3_neighbourhood | +2.1 |
| L 715-38 | 64.223 | 0.037 | k24:Gaia EDR3 | 64.268 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +1.2 |
| Wolf 944 | 58.349 | 0.017 | k24:Gaia EDR3 | 58.381 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | +1.8 |
| UCAC4 427-122653 | 86.873 | 0.040 | k24:Gaia EDR3 | 86.737 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | -3.3 |
| G 188-26 | 59.411 | 0.018 | k24:Gaia EDR3 | 59.404 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | -0.3 |
| HD 207129 | 64.272 | 0.043 | k24:Gaia EDR3 | 64.379 | 0.018 | gaiadr4_gaia_source | dr3_neighbourhood | +2.3 |
| L 165-102 | 59.845 | 0.022 | k24:Gaia EDR3 | 59.880 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +1.4 |
| LP 638-50 | 50.036 | 0.040 | k24:Gaia EDR3 | 50.107 | 0.021 | gaiadr4_gaia_source | dr3_neighbourhood | +1.6 |
| 2MASS J21513137-4017229 | 56.327 | 0.055 | k24:Gaia EDR3 | 56.357 | 0.025 | gaiadr4_gaia_source | dr3_neighbourhood | +0.5 |
| L 355-62 | 64.388 | 0.023 | k24:Gaia EDR3 | 64.423 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +1.5 |
| LP 818-54 | 52.390 | 0.029 | k24:Gaia EDR3 | 52.455 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +2.1 |
| LP 639-1 | 74.220 | 0.037 | k24:Gaia EDR3 | 74.135 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | -2.2 |
| LP 759-6 | 50.890 | 0.024 | k24:Gaia EDR3 | 50.985 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +3.6 |
| WG 39 | 67.302 | 0.020 | k24:Gaia EDR3 | 67.364 | 0.014 | gaiadr4_gaia_source | dr3_neighbourhood | +2.5 |
| GAT 1384 | 53.662 | 0.027 | k24:Gaia EDR3 | 53.694 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | +1.1 |
| LP 930-70 | 51.532 | 0.019 | k24:Gaia EDR3 | 51.587 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +2.5 |
| CD-60 7821 | 86.561 | 0.017 | k24:Gaia EDR3 | 86.570 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +0.4 |
| L 715-89 | 77.440 | 0.066 | k24:Gaia EDR3 | 77.426 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | -0.2 |
| HD 209290 | 94.564 | 0.047 | k24:Gaia EDR3 | 94.641 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | +1.6 |
| CD Oct | 52.554 | 0.021 | k24:Gaia EDR3 | 52.599 | 0.013 | gaiadr4_gaia_source | dr3_neighbourhood | +1.8 |
| LP 759-25 | 51.070 | 0.053 | k24:Gaia EDR3 | 51.156 | 0.024 | gaiadr4_gaia_source | dr3_neighbourhood | +1.5 |
| LP 699-32 | 65.085 | 0.037 | k24:Gaia EDR3 | 65.069 | 0.015 | gaiadr4_gaia_source | dr3_neighbourhood | -0.4 |
| Ross 268 | 56.763 | 0.032 | k24:Gaia EDR3 | 56.822 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +1.8 |
| NLTT 52931 | 50.987 | 0.022 | k24:Gaia EDR3 | 50.984 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | -0.1 |
| Wolf 990 | 56.589 | 0.031 | k24:Gaia EDR3 | 56.564 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | -0.8 |
| tau PsA | 54.177 | 0.094 | k24:Gaia EDR3 | 54.271 | 0.033 | gaiadr4_gaia_source | dr3_neighbourhood | +0.9 |
| UCAC4 655-108663 | 78.876 | 0.023 | k24:Gaia EDR3 | 78.839 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | -1.5 |
| Ross 271 | 85.406 | 0.022 | k24:Gaia EDR3 | 85.445 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +1.6 |
| Wolf 1014 | 62.879 | 0.022 | k24:Gaia EDR3 | 62.856 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | -0.9 |
| L 788-37 | 97.676 | 0.037 | k24:Gaia EDR3 | 97.613 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | -1.6 |
| WT 887 | 72.075 | 0.036 | k24:Gaia EDR3 | 72.111 | 0.013 | gaiadr4_gaia_source | dr3_neighbourhood | +0.9 |
| G 188-49 A | 50.819 | 0.027 | k24:Gaia EDR3 | 50.826 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +0.2 |
| G 188-49 B | 50.775 | 0.101 | k24:Gaia EDR3 | 50.716 | 0.075 | gaiadr4_gaia_source | dr3_neighbourhood | -0.5 |
| WD 2211-392 | 55.076 | 0.046 | k24:Gaia EDR3 | 55.104 | 0.027 | gaiadr4_gaia_source | dr3_neighbourhood | +0.5 |
| G 264-22 | 55.834 | 0.024 | k24:Gaia EDR3 | 55.854 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +0.8 |
| HD 211415 A | 71.094 | 0.055 | k24:Gaia EDR3 | 71.388 | 0.026 | gaiadr4_gaia_source | cone (0.00" at J2017.5) | +4.8 |
| Wolf 1034 | 55.389 | 0.021 | k24:Gaia EDR3 | 55.342 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | -2.1 |
| L 119-33 | 52.184 | 0.019 | k24:Gaia EDR3 | 52.233 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +2.4 |
| HD 211970 | 76.159 | 0.020 | k24:Gaia EDR3 | 76.177 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +0.8 |
| CD-57 8545 | 52.695 | 0.018 | k24:Gaia EDR3 | 52.709 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +0.7 |
| UCAC4 121-169621 | 63.164 | 0.023 | k24:Gaia EDR3 | 63.184 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +0.8 |
| G 232-69 | 63.773 | 0.015 | k24:Gaia EDR3 | 63.772 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | -0.1 |
| Wolf 1231 | 52.054 | 0.043 | k24:Gaia EDR3 | 52.117 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +1.5 |
| L 356-105 | 66.714 | 0.030 | k24:Gaia EDR3 | 66.685 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | -0.9 |
| Gaia DR2 2206265777300448768 | 60.621 | 0.087 | k24:Gaia EDR3 | 60.587 | 0.049 | gaiadr4_gaia_source | dr3_neighbourhood | -0.3 |
| G 18-49 | 72.681 | 0.026 | k24:Gaia EDR3 | 72.640 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | -1.5 |
| G 242-2 | 60.464 | 0.019 | k24:Gaia EDR3 | 60.470 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +0.3 |
| LP 760-3 | 91.838 | 0.054 | k24:Gaia EDR3 | 91.766 | 0.018 | gaiadr4_gaia_source | dr3_neighbourhood | -1.3 |
| HD 213042 | 63.652 | 0.027 | k24:Gaia EDR3 | 63.643 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | -0.3 |
| G 215-50 | 71.111 | 0.040 | k24:Gaia EDR3 | 71.142 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +0.8 |
| SCR J2230-7513 | 66.471 | 0.034 | k24:Gaia EDR3 | 66.491 | 0.025 | gaiadr4_gaia_source | dr3_neighbourhood | +0.5 |
| SCR J2230-7515 | 66.510 | 0.038 | k24:Gaia EDR3 | 66.539 | 0.027 | gaiadr4_gaia_source | dr3_neighbourhood | +0.6 |
| BD+08 4887 | 77.035 | 0.021 | k24:Gaia EDR3 | 77.058 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +1.0 |
| CD-25 15988 | 62.079 | 0.042 | k24:Gaia EDR3 | 62.035 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | -1.0 |
| 2MASS J22341394+2359559 | 54.064 | 0.149 | k24:Gaia EDR3 | 54.327 | 0.081 | gaiadr4_gaia_source | dr3_neighbourhood | +1.5 |
| LP 580-33 | 59.497 | 0.026 | k24:Gaia EDR3 | 59.556 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +2.2 |
| L 645-74 | 84.378 | 0.022 | k24:Gaia EDR3 | 84.430 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +2.2 |
| UCAC3 116-493567 | 57.270 | 0.021 | k24:Gaia EDR3 | 57.251 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | -0.8 |
| UCAC4 203-192840 | 83.858 | 0.028 | k24:Gaia EDR3 | 83.994 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +4.6 |
| HD 214749 | 75.325 | 0.023 | k24:Gaia EDR3 | 75.327 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +0.1 |
| L 119-213 | 67.212 | 0.019 | k24:Gaia EDR3 | 67.225 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +0.6 |
| LEHPM 5031 | 80.396 | 0.027 | k24:Gaia EDR3 | 80.474 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +2.7 |
| G 67-15 | 50.465 | 0.041 | k24:Gaia EDR3 | 50.453 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | -0.3 |
| G 127-50 | 50.621 | 0.023 | k24:Gaia EDR3 | 50.605 | 0.013 | gaiadr4_gaia_source | dr3_neighbourhood | -0.6 |
| LP 701-7 | 50.345 | 0.029 | k24:Gaia EDR3 | 50.352 | 0.015 | gaiadr4_gaia_source | dr3_neighbourhood | +0.2 |
| xi Peg A | 60.916 | 0.174 | k24:Gaia EDR3 | 61.076 | 0.047 | gaiadr4_gaia_source | dr3_neighbourhood | +0.9 |
| xi Peg B | 61.081 | 0.020 | k24:Gaia EDR3 | 61.158 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +3.4 |
| HD 216520 | 51.156 | 0.018 | k24:Gaia EDR3 | 51.151 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | -0.3 |
| G 128-3 | 53.910 | 0.025 | k24:Gaia EDR3 | 53.953 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +1.6 |
| LP 521-18 | 51.491 | 0.040 | k24:Gaia EDR3 | 51.570 | 0.020 | gaiadr4_gaia_source | dr3_neighbourhood | +1.8 |
| UCAC4 542-145790 | 53.230 | 0.031 | k24:Gaia EDR3 | 53.244 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +0.4 |
| EGGR 155 | 56.084 | 0.032 | k24:Gaia EDR3 | 56.084 | 0.016 | gaiadr4_gaia_source | dr3_neighbourhood | -0.0 |
| HD 216133 | 68.930 | 0.019 | k24:Gaia EDR3 | 68.944 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +0.6 |
| 2MASS J22502051+5136265 | 55.968 | 0.015 | k24:Gaia EDR3 | 55.956 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | -0.7 |
| G 189-38 | 51.772 | 0.036 | k24:Gaia EDR3 | 51.804 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +0.9 |
| GT Peg | 66.205 | 0.043 | k24:Gaia EDR3 | 66.156 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | -1.1 |
| NLTT 55174 | 66.761 | 0.021 | k24:Gaia EDR3 | 66.707 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | -2.5 |
| Ross 226 | 56.123 | 0.020 | k24:Gaia EDR3 | 56.127 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +0.2 |
| GJ 4306 | 59.063 | 0.021 | k24:Gaia EDR3 | 59.102 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +1.7 |
| L 167-14 | 96.336 | 0.030 | k24:Gaia EDR3 | 96.341 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +0.2 |
| 51 Peg | 64.405 | 0.077 | k24:Gaia EDR3 | 64.593 | 0.024 | gaiadr4_gaia_source | dr3_neighbourhood | +2.3 |
| CD-24 17443 | 50.763 | 0.019 | k24:Gaia EDR3 | 50.770 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +0.3 |
| CD-24 17445 | 50.778 | 0.017 | k24:Gaia EDR3 | 50.784 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +0.3 |
| UCAC4 669-114573 | 77.477 | 0.024 | k24:Gaia EDR3 | 77.435 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | -1.7 |
| CD-50 13863 | 51.149 | 0.018 | k24:Gaia EDR3 | 51.213 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +3.3 |
| TRAPPIST-1 | 80.212 | 0.072 | k24:Gaia EDR3 | 80.262 | 0.032 | gaiadr4_gaia_source | dr3_neighbourhood | +0.6 |
| G 241-44 | 55.402 | 0.029 | k24:Gaia EDR3 | 55.389 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | -0.4 |
| 2MASS J23071998-8452039 | 64.803 | 0.017 | k24:Gaia EDR3 | 64.842 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +2.1 |
| G 241-45 | 64.926 | 0.019 | k24:Gaia EDR3 | 64.987 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +3.1 |
| G 28-39 | 60.666 | 0.021 | k24:Gaia EDR3 | 60.677 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +0.5 |
| HD 218511 | 67.396 | 0.020 | k24:Gaia EDR3 | 67.420 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +1.1 |
| G 233-42 | 60.921 | 0.027 | k24:Gaia EDR3 | 60.937 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +0.5 |
| LSPM J2309+5506E | 60.895 | 0.030 | k24:Gaia EDR3 | 60.932 | 0.019 | gaiadr4_gaia_source | dr3_neighbourhood | +1.0 |
| CD-26 16501 | 67.101 | 0.023 | k24:Gaia EDR3 | 67.100 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | -0.0 |
| LP 762-3 | 55.778 | 0.024 | k24:Gaia EDR3 | 55.847 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +2.6 |
| UCAC4 273-208847 | 61.480 | 0.033 | k24:Gaia EDR3 | 61.491 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +0.3 |
| LP 702-50 | 59.636 | 0.041 | k24:Gaia EDR3 | 59.697 | 0.020 | gaiadr4_gaia_source | dr3_neighbourhood | +1.3 |
| HD 219764 | 50.623 | 0.018 | k24:Gaia EDR3 | 50.677 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +2.8 |
| HD 220140 A | 52.784 | 0.014 | k24:Gaia EDR3 | 52.816 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +2.0 |
| HD 220140 B | 52.840 | 0.021 | k24:Gaia EDR3 | 52.826 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | -0.6 |
| LP 12-90 | 52.834 | 0.030 | k24:Gaia EDR3 | 52.887 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +1.7 |
| G 68-8 | 94.367 | 0.029 | k24:Gaia EDR3 | 94.358 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | -0.3 |
| 2MASS J23224684-3133231 | 50.224 | 0.246 | k24:Gaia EDR3 | 50.490 | 0.125 | gaiadr4_gaia_source | dr3_neighbourhood | +1.0 |
| HD 220339 | 52.164 | 0.028 | k24:Gaia EDR3 | 52.155 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | -0.3 |
| LP 346-21 | 50.355 | 0.028 | k24:Gaia EDR3 | 50.383 | 0.014 | gaiadr4_gaia_source | dr3_neighbourhood | +0.9 |
| LP 822-73 | 54.552 | 0.036 | k24:Gaia EDR3 | 54.672 | 0.016 | gaiadr4_gaia_source | dr3_neighbourhood | +3.0 |
| BD+57 2735 | 75.572 | 0.013 | k24:Gaia EDR3 | 75.565 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | -0.5 |
| LP 822-7 | 54.395 | 0.043 | k24:Gaia EDR3 | 54.444 | 0.025 | gaiadr4_gaia_source | dr3_neighbourhood | +1.0 |
| UCAC2 26134918 | 58.346 | 0.027 | k24:Gaia EDR3 | 58.393 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +1.6 |
| ZZ Psc | 57.062 | 0.025 | k24:Gaia EDR3 | 57.122 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +2.2 |
| G 190-28 | 66.914 | 0.021 | k24:Gaia EDR3 | 67.029 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +5.2 |
| APMPM J2330-4737 | 73.599 | 0.073 | k24:Gaia EDR3 | 73.599 | 0.023 | gaiadr4_gaia_source | dr3_neighbourhood | +0.0 |
| UCAC4 284-213523 | 60.660 | 0.025 | k24:Gaia EDR3 | 60.704 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | +1.6 |
| UCAC4 026-011435 | 78.611 | 0.027 | k24:Gaia EDR3 | 78.640 | 0.006 | gaiadr4_gaia_source | dr3_neighbourhood | +1.0 |
| APMPM J2331-2750 | 73.379 | 0.077 | k24:Gaia EDR3 | 73.536 | 0.032 | gaiadr4_gaia_source | dr3_neighbourhood | +1.9 |
| HD 221354 | 59.367 | 0.017 | k24:Gaia EDR3 | 59.415 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +2.6 |
| HD 221503 | 68.736 | 0.027 | k24:Gaia EDR3 | 68.711 | 0.013 | gaiadr4_gaia_source | dr3_neighbourhood | -0.8 |
| Wolf 1039 | 71.234 | 0.023 | k24:Gaia EDR3 | 71.226 | 0.013 | gaiadr4_gaia_source | dr3_neighbourhood | -0.3 |
| Ross 298 | 60.945 | 0.026 | k24:Gaia EDR3 | 60.930 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | -0.6 |
| L 504-27 | 83.676 | 0.023 | k24:Gaia EDR3 | 83.596 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | -3.3 |
| LP 463-23 | 73.108 | 0.042 | k24:Gaia EDR3 | 73.176 | 0.016 | gaiadr4_gaia_source | dr3_neighbourhood | +1.5 |
| BD-17 6785 | 76.098 | 0.021 | k24:Gaia EDR3 | 76.052 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | -1.9 |
| GD 1212 | 53.581 | 0.017 | k24:Gaia EDR3 | 53.590 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +0.5 |
| HD 222335 | 54.719 | 0.025 | k24:Gaia EDR3 | 54.705 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | -0.5 |
| iota Psc | 73.237 | 0.170 | k24:Gaia EDR3 | 73.329 | 0.044 | gaiadr4_gaia_source | dr3_neighbourhood | +0.5 |
| LP 290-52 | 53.881 | 0.034 | k24:Gaia EDR3 | 53.960 | 0.013 | gaiadr4_gaia_source | dr3_neighbourhood | +2.2 |
| G 130-3 | 77.484 | 0.035 | k24:Gaia EDR3 | 77.616 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +3.6 |
| LAWD 93 | 53.762 | 0.027 | k24:Gaia EDR3 | 53.874 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +3.9 |
| G 217-18 | 55.422 | 0.018 | k24:Gaia EDR3 | 55.400 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | -1.2 |
| G 130-9 | 50.396 | 0.016 | k24:Gaia EDR3 | 50.440 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | +2.5 |
| UCAC3 237-310075 | 64.733 | 0.029 | k24:Gaia EDR3 | 64.716 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | -0.6 |
| L 288-117 | 51.340 | 0.017 | k24:Gaia EDR3 | 51.342 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +0.1 |
| LP 987-23 | 64.980 | 0.033 | k24:Gaia EDR3 | 64.990 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +0.3 |
| LSPM J2346+1129 | 50.825 | 0.143 | k24:Gaia EDR3 | 50.855 | 0.070 | gaiadr4_gaia_source | dr3_neighbourhood | +0.2 |
| LP 763-66 | 59.629 | 0.032 | k24:Gaia EDR3 | 59.647 | 0.017 | gaiadr4_gaia_source | dr3_neighbourhood | +0.5 |
| Ross 249 | 61.257 | 0.021 | k24:Gaia EDR3 | 61.364 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +4.6 |
| G 273-147 | 58.798 | 0.049 | k24:Gaia EDR3 | 58.838 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | +0.8 |
| BD+28 4660 | 50.228 | 0.015 | k24:Gaia EDR3 | 50.277 | 0.009 | gaiadr4_gaia_source | dr3_neighbourhood | +2.8 |
| L 85-31 | 81.136 | 0.025 | k24:Gaia EDR3 | 81.106 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | -1.2 |
| HD 223889 | 98.849 | 0.017 | k24:Gaia EDR3 | 98.864 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | +0.8 |
| L 169-58 | 53.465 | 0.019 | k24:Gaia EDR3 | 53.406 | 0.007 | gaiadr4_gaia_source | dr3_neighbourhood | -2.9 |
| UCAC4 704-119624 | 57.084 | 0.022 | k24:Gaia EDR3 | 57.047 | 0.008 | gaiadr4_gaia_source | dr3_neighbourhood | -1.6 |
| SSSPM J2356-3426 | 52.753 | 0.119 | k24:Gaia EDR3 | 52.748 | 0.067 | gaiadr4_gaia_source | dr3_neighbourhood | -0.0 |
| LP 704-14 | 50.413 | 0.067 | k24:Gaia EDR3 | 50.472 | 0.011 | gaiadr4_gaia_source | dr3_neighbourhood | +0.9 |
| APMPM J2359-6246 | 50.269 | 0.029 | k24:Gaia EDR3 | 50.263 | 0.013 | gaiadr4_gaia_source | dr3_neighbourhood | -0.2 |
| LP 149-14 | 52.113 | 0.025 | k24:Gaia EDR3 | 52.135 | 0.012 | gaiadr4_gaia_source | dr3_neighbourhood | +0.8 |
| G 267-11 | 63.761 | 0.039 | k24:Gaia EDR3 | 63.762 | 0.010 | gaiadr4_gaia_source | dr3_neighbourhood | +0.0 |

