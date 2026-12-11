# Gaia DR4 changes to census astrometry

Generated 2026-12-11. Gaia DR4 tables retrieved 2026-12-11T01:22:59+00:00. DR4 reference epoch J2017.5.

Rule (ours, stated in `pipeline/dr4.py`): NSD model `jrk` if jerk S/N > 3, else `acc` if acceleration S/N > 3, else `lin`; otherwise `gaia_source` with the published parallax bias subtracted. Adopted only if valid, at least as precise as the census value, and not in > 5σ and > 5 % disagreement with it. Previous values are kept in each object's `history`.

Radial velocities from DR4 come with adopted astrometry only if their error is at most 10 km/s and they are not more than 5σ (and 2 km/s) from the census value, nor less precise than it.

## Summary

- Census objects matched to a DR4 source: 360
- DR4 astrometry adopted: 326
- Matched but census value kept: 34
- No DR4 match: 117
- Curated overrides applied: 2

## Matched, not adopted (review these)

| object | census plx | ±  | DR4 plx | ± | DR4 solution | Δ (mas) | reason |
|---|---|---|---|---|---|---|---|
| Luhman 16 A | 501.557 | 0.082 | 502.296 | 0.185 | gaiadr4_nsd:jrk | +0.739 | not adopted: DR4 error 0.185 > census 0.082 mas |
| Luhman 16 B | 501.557 | 0.082 | 501.020 | 0.135 | gaiadr4_nsd:jrk | -0.537 | not adopted: DR4 error 0.135 > census 0.082 mas |
| GJ 866 A | 293.600 | 0.900 | 309.489 | 2.760 | gaiadr4_nsd:jrk | +15.889 | not adopted: differs from census by 5σ (+5.4 %): needs review |
| GJ 866 B | 293.600 | 0.900 | 305.442 | 3.733 | gaiadr4_nsd:jrk | +11.842 | not adopted: DR4 error 3.733 > census 0.900 mas |
| SCR J1845-6357 B | 249.665 | 0.133 | 250.176 | 1.207 | gaiadr4_nsd:jrk | +0.511 | not adopted: DR4 error 1.207 > census 0.133 mas |
| Ross 614 B | 242.966 | 0.883 | 244.198 | 1.149 | gaiadr4_nsd:jrk | +1.232 | not adopted: DR4 error 1.149 > census 0.883 mas |
| G 158-50 B | 166.600 | 0.300 | 200.591 | 3.491 | gaiadr4_nsd:acc | +33.992 | not adopted: differs from census by 10σ (+20.4 %): needs review |
| GJ 338 B | 157.882 | 0.021 | 157.840 | 0.023 | gaiadr4_nsd:acc | -0.042 | not adopted: DR4 error 0.023 > census 0.021 mas |
| GJ 644 A | 153.966 | 0.057 | 72.349 | 3.127 | gaiadr4_nsd:jrk | -81.617 | not adopted: differs from census by 26σ (-53.0 %): needs review |
| GJ 644 Ba | 153.966 | 0.057 | 179.489 | 3.051 | gaiadr4_nsd:jrk | +25.524 | not adopted: differs from census by 8σ (+16.6 %): needs review |
| BD-17 588 B | 145.692 | 0.024 | 145.555 | 0.028 | gaiadr4_nsd:jrk | -0.138 | not adopted: DR4 error 0.028 > census 0.024 mas |
| LP 881-64 B | 129.317 | 0.126 | 121.358 | 1.290 | gaiadr4_nsd:jrk | -7.959 | not adopted: differs from census by 6σ (-6.2 %): needs review |
| GJ 623 A | 127.478 | 0.482 | 123.859 | 1.059 | gaiadr4_nsd:jrk | -3.620 | not adopted: DR4 error 1.059 > census 0.482 mas |
| CD-68 47 A | 126.900 | 0.400 | 120.503 | 0.718 | gaiadr4_nsd:jrk | -6.397 | not adopted: differs from census by 8σ (-5.0 %): needs review |
| GJ 831 A | 125.300 | 0.300 | 116.220 | 2.462 | gaiadr4_nsd:jrk | -9.080 | not adopted: DR4 error 2.462 > census 0.300 mas |
| chi Dra A | 124.110 | 0.870 | 120.505 | 1.103 | gaiadr4_nsd:acc | -3.605 | not adopted: DR4 error 1.103 > census 0.870 mas |
| mu. Her Ab | 120.398 | 0.279 | 118.931 | 0.475 | gaiadr4_nsd:jrk | -1.467 | not adopted: DR4 error 0.475 > census 0.279 mas |
| GJ 747 A | 120.200 | 0.200 | 123.358 | 0.777 | gaiadr4_nsd:jrk | +3.158 | not adopted: DR4 error 0.777 > census 0.200 mas |
| GJ 747 B | 120.200 | 0.200 | 115.641 | 1.069 | gaiadr4_nsd:jrk | -4.559 | not adopted: DR4 error 1.069 > census 0.200 mas |
| SCR J1546-5534 A | 119.096 | 0.703 | 107.242 | 0.553 | gaiadr4_nsd:jrk | -11.854 | not adopted: differs from census by 13σ (-10.0 %): needs review |
| HD 32450 A | 119.574 | 0.042 | 119.312 | 0.052 | gaiadr4_gaia_source | -0.262 | not adopted: DR4 error 0.052 > census 0.042 mas |
| HD 32450 B | 118.825 | 0.080 | 118.099 | 0.433 | gaiadr4_nsd:acc | -0.726 | not adopted: DR4 error 0.433 > census 0.080 mas |
| ksi UMa Aa | 114.487 | 0.432 | 110.630 | 2.235 | gaiadr4_nsd:jrk | -3.857 | not adopted: DR4 error 2.235 > census 0.432 mas |
| 41 Ara Ba | 113.855 | 0.031 | 113.399 | 0.310 | gaiadr4_nsd:jrk | -0.456 | not adopted: DR4 error 0.310 > census 0.031 mas |
| GJ 791.2 A | 113.400 | 0.200 | 121.151 | 1.342 | gaiadr4_nsd:jrk | +7.751 | not adopted: differs from census by 6σ (+6.8 %): needs review |
| GJ 867 A | 112.034 | 0.020 | 112.574 | 0.042 | gaiadr4_nsd:jrk | +0.540 | not adopted: DR4 error 0.042 > census 0.020 mas |
| G 193-27 A | 110.826 | 0.695 | 102.197 | 1.550 | gaiadr4_nsd:jrk | -8.630 | not adopted: differs from census by 5σ (-7.8 %): needs review |
| HD 115953 B | 109.984 | 0.829 | 102.050 | 0.098 | gaiadr4_nsd:jrk | -7.934 | not adopted: differs from census by 10σ (-7.2 %): needs review |
| BPS CS 22879-0089 A | 105.156 | 0.266 | 101.542 | 0.527 | gaiadr4_nsd:jrk | -3.614 | not adopted: DR4 error 0.527 > census 0.266 mas |
| Wolf 227 A | 103.879 | 0.023 | 103.438 | 0.058 | gaiadr4_nsd:jrk | -0.442 | not adopted: DR4 error 0.058 > census 0.023 mas |
| G 119-36 B | 102.752 | 0.406 | 100.644 | 0.501 | gaiadr4_nsd:jrk | -2.108 | not adopted: DR4 error 0.501 > census 0.406 mas |
| BD+16 2708 Ba | 100.524 | 0.021 | 98.564 | 0.953 | gaiadr4_nsd:jrk | -1.960 | not adopted: DR4 error 0.953 > census 0.021 mas |
| CWISE J061741.79+194512.8 A | 133.000 |  | 34.437 | 0.375 | gaiadr4_nsd:lin | -98.563 | not adopted: differs from census by 263σ (-74.1 %): needs review |
| CWISE J061741.79+194512.8 B | 133.000 |  | 35.559 | 0.457 | gaiadr4_nsd:lin | -97.441 | not adopted: differs from census by 213σ (-73.3 %): needs review |

## DR4 puts the object on the other side of 10 pc

Membership is not changed automatically. Adopted rows move the object across the line in the app (it is then flagged as on the edge); kept rows are flagged `dr4_disagrees`.

| object | census plx | DR4 plx | ± | solution | adopted? |
|---|---|---|---|---|---|
| GJ 644 A | 153.966 | 72.349 | 3.127 | gaiadr4_nsd:jrk | no |
| BD+16 2708 Ba | 100.524 | 98.564 | 0.953 | gaiadr4_nsd:jrk | no |
| CWISE J061741.79+194512.8 A | 133.000 | 34.437 | 0.375 | gaiadr4_nsd:lin | no |
| CWISE J061741.79+194512.8 B | 133.000 | 35.559 | 0.457 | gaiadr4_nsd:lin | no |

## No DR4 match

Expected for the brightest stars (Sirius A, Procyon A, Altair, Fomalhaut A, Vega, α Cen A/B), close companions Gaia does not resolve, and brown dwarfs too faint for Gaia.

| object | class | census plx | reason |
|---|---|---|---|
| alf Cen A | * | 750.810 | no Gaia ID and no DR4 source in the cone |
| alf Cen B | * | 750.810 | no Gaia ID and no DR4 source in the cone |
| WISEA J085510.74-071442.5 | BD | 439.000 | no Gaia ID and no DR4 source in the cone |
| alf CMa A | * | 379.210 | no Gaia ID and no DR4 source in the cone |
| GJ 866 C | LM? | 293.600 | no Gaia ID and no DR4 source in the cone |
| alf CMi A | * | 284.560 | no Gaia ID and no DR4 source in the cone |
| alf CMi B | WD | 284.560 | no Gaia ID and no DR4 source in the cone |
| UGPS J072227.51-054031.2 | BD | 242.800 | no Gaia ID and no DR4 source in the cone |
| WISE J163940.83-684738.6 | BD | 219.600 | no Gaia ID and no DR4 source in the cone |
| WISEP J174124.25+255319.5 | BD | 214.300 | no Gaia ID and no DR4 source in the cone |
| alf Aql | * | 194.950 | no Gaia ID and no DR4 source in the cone |
| 2MASS J09393548-2448279 | BD | 187.300 | no Gaia ID and no DR4 source in the cone |
| 2MASS J11145133-2618235 | BD | 179.200 | no Gaia ID and no DR4 source in the cone |
| WISE J035000.32-565830.2 | BD | 176.400 | no Gaia ID and no DR4 source in the cone |
| 2MASSI J0415195-093506 | BD | 175.200 | no Gaia ID and no DR4 source in the cone |
| GJ 229 B | BD | 173.190 | no Gaia ID and no DR4 source in the cone |
| GJ 570 C | LM? | 168.770 | no Gaia ID and no DR4 source in the cone |
| GJ 570 D | BD | 169.300 | no Gaia ID and no DR4 source in the cone |
| Legget A | LM | 167.290 | no probable DR4 match |
| GJ 661 B | LM? | 167.290 | no probable DR4 match |
| WISE J154151.65-225024.9 | BD | 166.900 | no Gaia ID and no DR4 source in the cone |
| GJ 783 B | LM | 166.327 | no Gaia ID and no DR4 source in the cone |
| GJ 268 B | LM | 165.215 | no Gaia ID and no DR4 source in the cone |
| 2MASSI J0937347+293142 | BD | 162.850 | no Gaia ID and no DR4 source in the cone |
| WISE J220905.73+271143.9 | BD | 161.700 | no Gaia ID and no DR4 source in the cone |
| WISE J140518.39+553421.3 | BD | 158.200 | no Gaia ID and no DR4 source in the cone |
| GJ 644 Bb | LM? | 153.966 | no Gaia ID and no DR4 source in the cone |
| WISEA J082507.37+280548.2 | BD | 152.600 | no Gaia ID and no DR4 source in the cone |
| WISE J041022.71+150248.4 | BD | 151.300 | no Gaia ID and no DR4 source in the cone |
| 2MASS J05212615+1025328 | BD | 150.200 | no Gaia ID and no DR4 source in the cone |
| G 41-14 C | LM? | 147.660 | no Gaia ID and no DR4 source in the cone |
| GJ 829 B | LM? | 147.496 | no Gaia ID and no DR4 source in the cone |
| Scholtz's Star B | BD | 147.100 | DR4 source 3048443305671969152 already matched to Scholtz's Star A |
| WISEPA J025409.45+022359.1 | BD | 146.100 | no Gaia ID and no DR4 source in the cone |
| BD-17 588 C | LM? | 145.692 | no Gaia ID and no DR4 source in the cone |
| CWISE J105512.11+544328.3 | BD | 145.000 | no Gaia ID and no DR4 source in the cone |
| WISE J205628.91+145953.2 | BD | 140.800 | no Gaia ID and no DR4 source in the cone |
| WISE J004945.61+215120.0 | BD | 140.400 | no Gaia ID and no DR4 source in the cone |
| GJ 105 C | LM | 138.340 | no Gaia ID and no DR4 source in the cone |
| GJ 667 A | * | 138.066 | no Gaia ID and no DR4 source in the cone |
| GJ 667 B | * | 138.066 | no Gaia ID and no DR4 source in the cone |
| WISEP J031325.96+780744.2 | BD | 135.600 | no Gaia ID and no DR4 source in the cone |
| WISE J200050.19+362950.1 | BD | 133.400 | no Gaia ID and no DR4 source in the cone |
| G 203-47 B | WD? | 131.600 | no Gaia ID and no DR4 source in the cone |
| alf PsA A | * | 129.810 | no Gaia ID and no DR4 source in the cone |
| GJ 53 B | LM | 130.288 | no Gaia ID and no DR4 source in the cone |
| WISE J173835.53+273259.0 | BD | 130.900 | no Gaia ID and no DR4 source in the cone |
| WISEA J235402.79+024014.1 | BD | 130.600 | no Gaia ID and no DR4 source in the cone |
| alf Lyr | * | 130.230 | no Gaia ID and no DR4 source in the cone |
| LP 881-64 C | LM | 129.317 | no Gaia ID and no DR4 source in the cone |
| GJ 623 B | LM? | 127.478 | no Gaia ID and no DR4 source in the cone |
| CD-68 47 B | LM? | 126.900 | no Gaia ID and no DR4 source in the cone |
| WISE J000517.48+373720.5 | BD | 126.900 | no Gaia ID and no DR4 source in the cone |
| 2MASS J07290002-3954043 | BD | 126.300 | no Gaia ID and no DR4 source in the cone |
| GJ 831 B | LM? | 125.300 | no Gaia ID and no DR4 source in the cone |
| chi Dra B | * | 124.110 | no Gaia ID and no DR4 source in the cone |
| UGPS J052127.27+364048.6 | BD | 122.200 | no Gaia ID and no DR4 source in the cone |
| WISE J115013.85+630241.5 | BD | 121.400 | no Gaia ID and no DR4 source in the cone |
| mu. Her C | LM? | 119.887 | no Gaia ID and no DR4 source in the cone |
| 2MASS J03480772-6022270 | BD | 120.100 | no Gaia ID and no DR4 source in the cone |
| 2MASS J00345157+0523050 | BD | 118.800 | no Gaia ID and no DR4 source in the cone |
| CWISEP J040235.55-265145.4 | BD | 116.400 | no Gaia ID and no DR4 source in the cone |
| chi01 Ori B | LM? | 114.950 | no Gaia ID and no DR4 source in the cone |
| ksi UMa Ab | LM | 114.487 | no Gaia ID and no DR4 source in the cone |
| ksi UMa Bb | * | 114.487 | no Gaia ID and no DR4 source in the cone |
| WISE J111838.70+312537.9 | BD | 114.487 | no Gaia ID and no DR4 source in the cone |
| HD 50281 Bb | LM? | 114.291 | no Gaia ID and no DR4 source in the cone |
| WISENF J193656.08+040801.2 | BD | 113.900 | no Gaia ID and no DR4 source in the cone |
| 41 Ara Bb | LM? | 113.855 | no Gaia ID and no DR4 source in the cone |
| GJ 791.2 B | LM? | 113.400 | no Gaia ID and no DR4 source in the cone |
| 2MASSI J0727182+171001 | BD | 112.500 | no Gaia ID and no DR4 source in the cone |
| CWISEP J181006.00-101001.1 | BD | 112.500 | no Gaia ID and no DR4 source in the cone |
| GJ 867 C | LM | 112.034 | no Gaia ID and no DR4 source in the cone |
| GJ 867 D | BD? | 112.987 | no Gaia ID and no DR4 source in the cone |
| G 193-27 B | LM? | 110.826 | DR4 source 981548637301374336 already matched to G 193-27 A |
| HD 115953 Ab | LM? | 109.984 | no Gaia ID and no DR4 source in the cone |
| WT 460 B | LM | 109.732 | no Gaia ID and no DR4 source in the cone |
| ULAS J141623.94+134836.3 | BD | 109.700 | no Gaia ID and no DR4 source in the cone |
| WISE J071322.55-291751.9 | BD | 109.300 | no Gaia ID and no DR4 source in the cone |
| WISEP J213456.73-713743.6 | BD | 109.100 | no Gaia ID and no DR4 source in the cone |
| 2MASS J17502484-0016151 B | BD? | 108.581 | DR4 source 4371611781971072768 already matched to 2MASS J17502484-0016151 A |
| WISEP J232519.54-410534.9 | BD | 108.400 | no Gaia ID and no DR4 source in the cone |
| L 737-9 B | LM? | 108.325 | no Gaia ID and no DR4 source in the cone |
| WISE J121756.90+162640.8 A | BD | 107.400 | no Gaia ID and no DR4 source in the cone |
| WISE J121756.90+162640.8 B | BD | 107.400 | no Gaia ID and no DR4 source in the cone |
| BD-18 359 B | LM? | 107.297 | no Gaia ID and no DR4 source in the cone |
| WISEPA J045853.89+643452.9 A | BD | 106.700 | no Gaia ID and no DR4 source in the cone |
| WISEPA J045853.89+643452.9 B | BD | 106.700 | no Gaia ID and no DR4 source in the cone |
| WISEA J193054.55-205949.4 | BD | 106.300 | no Gaia ID and no DR4 source in the cone |
| BPS CS 22879-0089 B | LM? | 105.156 | DR4 source 6678510081826546048 already matched to BPS CS 22879-0089 A |
| WISE J114156.71-332635.8 | BD | 104.000 | no Gaia ID and no DR4 source in the cone |
| Wolf 227 B | BD? | 103.879 | no Gaia ID and no DR4 source in the cone |
| G 161-7 A | LM | 103.330 | no probable DR4 match |
| G 161-7 B | LM | 103.330 | no Gaia ID and no DR4 source in the cone |
| CFBDS J005910-011401 | BD | 103.200 | no Gaia ID and no DR4 source in the cone |
| L 768-119 B | BD? | 103.180 | no Gaia ID and no DR4 source in the cone |
| WISE J223617.59+510551.9 | BD | 102.800 | no Gaia ID and no DR4 source in the cone |
| WISE J111239.24-385700.7 | BD | 102.600 | no Gaia ID and no DR4 source in the cone |
| CWISEP J225628.97+400227.3 | BD | 101.800 | no Gaia ID and no DR4 source in the cone |
| GJ 1230 C | LM | 100.685 | no Gaia ID and no DR4 source in the cone |
| BD+16 2708 Bb | BD | 100.524 | no Gaia ID and no DR4 source in the cone |
| WISE J182831.08+265037.7 | BD | 100.300 | no Gaia ID and no DR4 source in the cone |
| Gaia EDR3 6305165514134625024 | BD? | 174.025 | no Gaia ID and no DR4 source in the cone |
| ULAS J133553.45+113005.2 | BD | 99.900 | no Gaia ID and no DR4 source in the cone |
| WISE J033605.05-014350.4 | BD | 99.800 | no Gaia ID and no DR4 source in the cone |
| 2MASS J13243559+6358284 | BD | 99.700 | no Gaia ID and no DR4 source in the cone |
| WISE J064723.23-623235.5 | BD | 99.500 | no Gaia ID and no DR4 source in the cone |
| WISEPA J181210.85+272144.3 | BD | 98.500 | no Gaia ID and no DR4 source in the cone |
| WISE J081117.81-805141.3 | BD | 98.500 | no Gaia ID and no DR4 source in the cone |
| WISEU J050305.68-564834.0 | BD | 98.300 | no Gaia ID and no DR4 source in the cone |
| WISE J161441.46+173935.5 | BD | 98.200 | no Gaia ID and no DR4 source in the cone |
| WISEPA J075108.79-763449.6 | BD | 97.900 | no Gaia ID and no DR4 source in the cone |
| WISE J094305.98+360723.5 | BD | 97.100 | no Gaia ID and no DR4 source in the cone |
| 2MASS J12373919+6526148 | BD | 96.070 | no Gaia ID and no DR4 source in the cone |
| CWISEP J144606.62-231717.8 | BD | 95.600 | no Gaia ID and no DR4 source in the cone |
| WISEA J083011.95+283716.0 | BD | 90.600 | no Gaia ID and no DR4 source in the cone |
| CWISEP J023842.60-133210.7 | BD | 85.800 | no Gaia ID and no DR4 source in the cone |

## Curated overrides

| object | previous plx | ± | previous source | new plx | ± | ref | reason |
|---|---|---|---|---|---|---|---|
| alf Cen A | 743.000 | 1.300 | reyle2023:2016A&A...586A..90P | 750.81 | 0.38 | 2021AJ....162...14A | The census uses 743 ± 1.3 mas (Pourbaix & Boffin 2016); Akeson et al. (2021) fit the AB orbit with ~3x smaller error. Value is for the AB barycenter. |
| alf Cen B | 743.000 | 1.300 | reyle2023:2016A&A...586A..90P | 750.81 | 0.38 | 2021AJ....162...14A | The census uses 743 ± 1.3 mas (Pourbaix & Boffin 2016); Akeson et al. (2021) fit the AB orbit with ~3x smaller error. Value is for the AB barycenter. |

## DR4 radial velocities not adopted (review these)

The census radial velocity (or none) is kept; the DR4 value is shown in the object's sources.

| object | census RV | ± | census source | DR4 RV | ± | DR4 source | reason |
|---|---|---|---|---|---|---|---|
| GJ 1061 | 14.499 | 0.002 | reyle2023:2014MNRAS.439.3094B | 0.241 | 0.065 | gaiadr4_nsd:rv_spect (dace) | not adopted: differs from the census value +14.50 km/s by -14.3 km/s (219σ): needs review |
| L 143-23 | 155.605 | 1.272 | reyle2023:2022yCat.1355....0G | 163.082 | 0.064 | gaiadr4_nsd:rv_spect (dace) | not adopted: differs from the census value +155.60 km/s by +7.5 km/s (6σ): needs review |
| GJ 752 B | 35.731 | 0.028 | reyle2023:2020A&A...636A..36L | 23.712 | 14.244 | gaiadr4_nsd:rv_spect (dace) | not adopted: DR4 radial-velocity error 14.2 km/s exceeds 10 |
| eta Cas A | 8.404 | 0.004 | reyle2023:2018A&A...616A...7S | -0.559 | 0.270 | gaiadr4_nsd:rv_spect (dace) | not adopted: differs from the census value +8.40 km/s by -9.0 km/s (33σ): needs review |
| LP 944-20 | 7.430 | 0.720 | reyle2023:2016ApJS..225...10F | -258.849 | 42.358 | gaiadr4_nsd:rv_spect (dace) | not adopted: DR4 radial-velocity error 42.4 km/s exceeds 10 |
| L 788-34 | -1.972 | 0.024 | reyle2023:2020A&A...636A..36L | -1485.684 | 0.207 | gaiadr4_nsd:rv_spect (dace) | not adopted: differs from the census value -1.97 km/s by -1483.7 km/s (7129σ): needs review |
| G 258-33 | 5.355 | 0.049 | reyle2023:2020A&A...636A..36L | 2.562 | 0.152 | gaiadr4_nsd:rv_spect (dace) | not adopted: differs from the census value +5.36 km/s by -2.8 km/s (17σ): needs review |
| CD-44 3045 B |  |  | None | -20.907 | 10.000 | gaiadr4_nsd:rv_spect (1996AJ....112.2799H) | not adopted: DR4 radial-velocity error 10.0 km/s exceeds 10 |
| mu. Her Aa | -17.780 | 0.030 | reyle2023:2018A&A...615A..31D | -0.755 | 0.257 | gaiadr4_nsd:rv_spect (dace) | not adopted: differs from the census value -17.78 km/s by +17.0 km/s (66σ): needs review |
| LEHPM 3396 | 73.732 | 0.006 | reyle2023:2014MNRAS.439.3094B | 62.553 | 27.093 | gaiadr4_nsd:rv_spect (dace) | not adopted: DR4 radial-velocity error 27.1 km/s exceeds 10 |
| GJ 1230 B | -11.484 | 0.466 | reyle2023:2022yCat.1355....0G | -31.067 | 1.640 | gaiadr4_nsd:rv_spect (dace) | not adopted: differs from the census value -11.48 km/s by -19.6 km/s (11σ): needs review |

## Adopted (all)

| object | old plx | ± | old source | DR4 plx | ± | solution | Δ (mas) | Δ/σ_old |
|---|---|---|---|---|---|---|---|---|
| Proxima Cen | 768.067 | 0.050 | reyle2023:2020yCat.1350....0G | 768.081 | 0.012 | gaiadr4_nsd:acc | +0.014 | 0.3 |
| Barnard's Star | 546.976 | 0.040 | reyle2023:2020yCat.1350....0G | 546.974 | 0.021 | gaiadr4_nsd:jrk | -0.002 | 0.0 |
| Wolf 359 | 415.179 | 0.068 | reyle2023:2020yCat.1350....0G | 415.173 | 0.013 | gaiadr4_nsd:lin | -0.006 | 0.1 |
| HD 95735 | 392.753 | 0.032 | reyle2023:2020yCat.1350....0G | 392.803 | 0.010 | gaiadr4_nsd:acc | +0.050 | 1.6 |
| alf CMa B | 374.490 | 0.231 | reyle2023:2020yCat.1350....0G | 380.669 | 0.028 | gaiadr4_nsd:jrk | +6.180 | 26.7 |
| G 272-61 A | 367.712 | 0.742 | reyle2023:2020yCat.1350....0G | 370.669 | 0.018 | gaiadr4_nsd:jrk | +2.957 | 4.0 |
| G 272-61 B | 373.844 | 0.501 | reyle2023:2020yCat.1350....0G | 370.864 | 0.021 | gaiadr4_nsd:jrk | -2.981 | 6.0 |
| Ross 154 | 336.027 | 0.032 | reyle2023:2020yCat.1350....0G | 336.082 | 0.015 | gaiadr4_nsd:lin | +0.055 | 1.7 |
| Ross 248 | 316.481 | 0.044 | reyle2023:2020yCat.1350....0G | 316.575 | 0.012 | gaiadr4_nsd:lin | +0.093 | 2.1 |
| eps Eri | 310.577 | 0.135 | reyle2023:2020yCat.1350....0G | 310.761 | 0.073 | gaiadr4_nsd:jrk | +0.184 | 1.4 |
| GJ 887 | 304.135 | 0.020 | reyle2023:2020yCat.1350....0G | 304.209 | 0.010 | gaiadr4_nsd:lin | +0.074 | 3.7 |
| Ross 128 | 296.305 | 0.030 | reyle2023:2020yCat.1350....0G | 296.294 | 0.013 | gaiadr4_nsd:lin | -0.011 | 0.4 |
| 61 Cyg A | 285.995 | 0.060 | reyle2023:2020yCat.1350....0G | 286.104 | 0.026 | gaiadr4_nsd:acc | +0.109 | 1.8 |
| 61 Cyg B | 286.005 | 0.029 | reyle2023:2020yCat.1350....0G | 286.141 | 0.013 | gaiadr4_nsd:acc | +0.136 | 4.7 |
| HD 173739 | 283.840 | 0.022 | reyle2023:2020yCat.1350....0G | 283.829 | 0.009 | gaiadr4_nsd:acc | -0.011 | 0.5 |
| HD 173740 | 283.838 | 0.029 | reyle2023:2020yCat.1350....0G | 283.831 | 0.009 | gaiadr4_nsd:acc | -0.007 | 0.2 |
| GJ 15 A | 280.707 | 0.020 | reyle2023:2020yCat.1350....0G | 280.759 | 0.011 | gaiadr4_nsd:acc | +0.052 | 2.6 |
| GJ 15 B | 280.695 | 0.028 | reyle2023:2020yCat.1350....0G | 280.772 | 0.011 | gaiadr4_nsd:jrk | +0.078 | 2.8 |
| G 51-15 | 279.250 | 0.064 | reyle2023:2020yCat.1350....0G | 279.222 | 0.013 | gaiadr4_nsd:lin | -0.028 | 0.4 |
| eps Ind A | 274.843 | 0.096 | reyle2023:2020yCat.1350....0G | 274.752 | 0.042 | gaiadr4_nsd:acc | -0.091 | 1.0 |
| eps Ind B | 270.658 | 0.690 | reyle2023:2020yCat.1350....0G | 274.968 | 0.165 | gaiadr4_nsd:jrk | +4.310 | 6.3 |
| eps Ind C | 270.658 | 0.690 | reyle2023:taken from another member of the system (Reylé et al.) | 273.541 | 0.446 | gaiadr4_nsd:jrk | +2.883 | 4.2 |
| tau Cet | 273.810 | 0.170 | reyle2023:2020yCat.1350....0G | 273.940 | 0.072 | gaiadr4_nsd:lin | +0.130 | 0.8 |
| GJ 1061 | 272.162 | 0.032 | reyle2023:2020yCat.1350....0G | 272.177 | 0.008 | gaiadr4_nsd:acc | +0.015 | 0.5 |
| YZ Cet | 269.057 | 0.034 | reyle2023:2020yCat.1350....0G | 268.981 | 0.013 | gaiadr4_nsd:lin | -0.076 | 2.3 |
| GJ 273 | 264.127 | 0.041 | reyle2023:2020yCat.1350....0G | 264.170 | 0.014 | gaiadr4_nsd:lin | +0.043 | 1.1 |
| Teegarden's Star | 260.988 | 0.093 | reyle2023:2020yCat.1350....0G | 260.753 | 0.015 | gaiadr4_nsd:lin | -0.236 | 2.5 |
| Kapteyn's Star | 254.199 | 0.017 | reyle2023:2020yCat.1350....0G | 254.166 | 0.010 | gaiadr4_nsd:lin | -0.033 | 2.0 |
| AX Mic | 251.912 | 0.035 | reyle2023:2020yCat.1350....0G | 251.938 | 0.012 | gaiadr4_nsd:lin | +0.026 | 0.7 |
| HD 239960 A | 249.393 | 0.165 | reyle2023:2018yCat.1345....0G | 247.008 | 0.040 | gaiadr4_nsd:jrk | -2.385 | 14.4 |
| HD 239960 B | 249.967 | 0.741 | reyle2023:2018yCat.1345....0G | 247.308 | 0.061 | gaiadr4_nsd:jrk | -2.659 | 3.6 |
| SCR J1845-6357 A | 249.665 | 0.133 | reyle2023:2020yCat.1350....0G | 249.701 | 0.021 | gaiadr4_nsd:jrk | +0.036 | 0.3 |
| DENIS J104814.6-395606 | 247.216 | 0.051 | reyle2023:2020yCat.1350....0G | 247.214 | 0.020 | gaiadr4_nsd:jrk | -0.001 | 0.0 |
| Ross 614 A | 242.966 | 0.883 | reyle2023:2018yCat.1345....0G | 245.688 | 0.416 | gaiadr4_nsd:jrk | +2.722 | 3.1 |
| Wolf 1061 | 232.139 | 0.027 | reyle2023:2020yCat.1350....0G | 232.191 | 0.014 | gaiadr4_nsd:lin | +0.052 | 1.9 |
| Wolf 28 | 231.780 | 0.018 | reyle2023:2020yCat.1350....0G | 231.843 | 0.009 | gaiadr4_nsd:acc | +0.063 | 3.5 |
| Wolf 424 A | 231.118 | 0.512 | reyle2023:2020yCat.1350....0G | 228.914 | 0.045 | gaiadr4_nsd:jrk | -2.205 | 4.3 |
| Wolf 424 B | 223.477 | 0.466 | reyle2023:2020yCat.1350....0G | 229.022 | 0.058 | gaiadr4_nsd:jrk | +5.544 | 11.9 |
| HD 225213 | 230.097 | 0.036 | reyle2023:2020yCat.1350....0G | 230.126 | 0.013 | gaiadr4_nsd:lin | +0.029 | 0.8 |
| GJ 9066 | 223.732 | 0.070 | reyle2023:2020yCat.1350....0G | 223.635 | 0.030 | gaiadr4_nsd:jrk | -0.097 | 1.4 |
| GJ 687 | 219.790 | 0.021 | reyle2023:2020yCat.1350....0G | 219.835 | 0.010 | gaiadr4_nsd:lin | +0.045 | 2.1 |
| GJ 674 | 219.646 | 0.026 | reyle2023:2020yCat.1350....0G | 219.645 | 0.013 | gaiadr4_nsd:lin | -0.002 | 0.1 |
| LP 731-58 | 219.330 | 0.060 | reyle2023:2020yCat.1350....0G | 219.374 | 0.012 | gaiadr4_nsd:lin | +0.044 | 0.7 |
| LAWD 37 | 215.675 | 0.018 | reyle2023:2020yCat.1350....0G | 215.721 | 0.009 | gaiadr4_nsd:acc | +0.046 | 2.5 |
| GJ 1245 A | 213.133 | 0.574 | reyle2023:2018yCat.1345....0G | 214.589 | 0.204 | gaiadr4_nsd:jrk | +1.456 | 2.5 |
| GJ 1245 C | 213.133 | 0.574 | reyle2023:taken from another member of the system (Reylé et al.) | 215.018 | 0.186 | gaiadr4_nsd:jrk | +1.885 | 3.3 |
| GJ 1245 B | 214.575 | 0.048 | reyle2023:2020yCat.1350....0G | 214.710 | 0.007 | gaiadr4_nsd:acc | +0.135 | 2.8 |
| GJ 876 | 213.787 | 0.074 | reyle2023:2022yCat.1355....0G | 213.998 | 0.020 | gaiadr4_nsd:jrk | +0.210 | 2.8 |
| L 143-23 | 206.970 | 0.045 | reyle2023:2020yCat.1350....0G | 206.840 | 0.009 | gaiadr4_nsd:lin | -0.130 | 2.9 |
| G 158-27 | 206.350 | 0.047 | reyle2023:2020yCat.1350....0G | 206.334 | 0.012 | gaiadr4_nsd:lin | -0.016 | 0.3 |
| DENIS J025503.3-470049 | 205.425 | 0.186 | reyle2023:2020yCat.1350....0G | 205.405 | 0.118 | gaiadr4_nsd:lin | -0.020 | 0.1 |
| HD 88230 | 205.315 | 0.022 | reyle2023:2020yCat.1350....0G | 205.455 | 0.013 | gaiadr4_nsd:jrk | +0.140 | 6.3 |
| BD+44 2051 A | 203.888 | 0.033 | reyle2023:2020yCat.1350....0G | 203.982 | 0.013 | gaiadr4_nsd:acc | +0.094 | 2.8 |
| BD+44 2051 B | 203.832 | 0.050 | reyle2023:2020yCat.1350....0G | 203.957 | 0.010 | gaiadr4_nsd:acc | +0.125 | 2.5 |
| BD+20 2465 | 201.406 | 0.030 | reyle2023:2020yCat.1350....0G | 201.436 | 0.015 | gaiadr4_nsd:jrk | +0.030 | 1.0 |
| GJ 832 | 201.325 | 0.024 | reyle2023:2020yCat.1350....0G | 201.348 | 0.015 | gaiadr4_nsd:jrk | +0.023 | 0.9 |
| GJ 682 | 199.694 | 0.031 | reyle2023:2020yCat.1350....0G | 199.834 | 0.013 | gaiadr4_nsd:jrk | +0.140 | 4.5 |
| GJ 166 A | 199.608 | 0.121 | reyle2023:2020yCat.1350....0G | 199.627 | 0.042 | gaiadr4_nsd:acc | +0.019 | 0.2 |
| GJ 166 B | 199.691 | 0.051 | reyle2023:2020yCat.1350....0G | 199.642 | 0.015 | gaiadr4_nsd:acc | -0.049 | 1.0 |
| GJ 166 C | 199.452 | 0.069 | reyle2023:2020yCat.1350....0G | 199.626 | 0.013 | gaiadr4_nsd:jrk | +0.174 | 2.5 |
| EV Lac | 197.957 | 0.022 | reyle2023:2020yCat.1350....0G | 197.962 | 0.009 | gaiadr4_nsd:lin | +0.005 | 0.2 |
| G 9-38 A | 194.144 | 0.123 | reyle2023:2020yCat.1350....0G | 194.932 | 0.014 | gaiadr4_nsd:jrk | +0.788 | 6.4 |
| G 9-38 B | 196.262 | 0.198 | reyle2023:2020yCat.1350....0G | 194.962 | 0.017 | gaiadr4_nsd:jrk | -1.300 | 6.6 |
| 70 Oph A | 195.567 | 0.196 | reyle2023:2020yCat.1350....0G | 195.665 | 0.049 | gaiadr4_nsd:jrk | +0.098 | 0.5 |
| 70 Oph B | 195.856 | 0.253 | reyle2023:2020yCat.1350....0G | 195.677 | 0.018 | gaiadr4_nsd:acc | -0.179 | 0.7 |
| 2MASS J15065257+7027247 | 193.941 | 0.628 | reyle2023:2020yCat.1350....0G | 194.388 | 0.347 | gaiadr4_nsd:lin | +0.446 | 0.7 |
| G 99-49 | 192.013 | 0.031 | reyle2023:2020yCat.1350....0G | 191.958 | 0.013 | gaiadr4_nsd:lin | -0.055 | 1.8 |
| 2MASS J08173001-6155158 | 191.836 | 0.419 | reyle2023:2020yCat.1350....0G | 191.870 | 0.261 | gaiadr4_nsd:lin | +0.034 | 0.1 |
| G 254-29 | 190.325 | 0.019 | reyle2023:2020yCat.1350....0G | 190.300 | 0.008 | gaiadr4_nsd:lin | -0.025 | 1.3 |
| WISEA J154045.67-510139.3 | 187.729 | 0.050 | reyle2023:2020yCat.1350....0G | 187.812 | 0.011 | gaiadr4_nsd:lin | +0.083 | 1.7 |
| GJ 3323 | 186.047 | 0.028 | reyle2023:2020yCat.1350....0G | 186.041 | 0.012 | gaiadr4_nsd:lin | -0.006 | 0.2 |
| HD 119850 | 183.996 | 0.025 | reyle2023:2020yCat.1350....0G | 184.005 | 0.013 | gaiadr4_nsd:lin | +0.009 | 0.4 |
| GJ 169.1 A | 181.244 | 0.050 | reyle2023:2020yCat.1350....0G | 181.287 | 0.012 | gaiadr4_nsd:acc | +0.043 | 0.9 |
| GJ 169.1 B | 181.273 | 0.020 | reyle2023:2020yCat.1350....0G | 181.286 | 0.009 | gaiadr4_nsd:acc | +0.013 | 0.6 |
| GJ 251 | 179.063 | 0.028 | reyle2023:2020yCat.1350....0G | 179.079 | 0.013 | gaiadr4_nsd:lin | +0.016 | 0.6 |
| LP 816-60 | 177.931 | 0.037 | reyle2023:2020yCat.1350....0G | 177.974 | 0.015 | gaiadr4_nsd:jrk | +0.042 | 1.2 |
| 2MASSI J1835379+325954 | 175.793 | 0.047 | reyle2023:2020yCat.1350....0G | 175.846 | 0.019 | gaiadr4_nsd:lin | +0.053 | 1.1 |
| HD 36395 | 175.313 | 0.020 | reyle2023:2020yCat.1350....0G | 175.326 | 0.012 | gaiadr4_nsd:lin | +0.013 | 0.6 |
| GJ 229 A | 173.574 | 0.017 | reyle2023:2020yCat.1350....0G | 173.649 | 0.010 | gaiadr4_nsd:jrk | +0.075 | 4.4 |
| sig Dra | 173.494 | 0.075 | reyle2023:2020yCat.1350....0G | 173.408 | 0.029 | gaiadr4_nsd:lin | -0.086 | 1.1 |
| Ross 47 | 172.676 | 0.029 | reyle2023:2020yCat.1350....0G | 172.765 | 0.012 | gaiadr4_nsd:lin | +0.089 | 3.1 |
| GJ 570 A | 169.884 | 0.065 | reyle2023:2020yCat.1350....0G | 170.008 | 0.024 | gaiadr4_nsd:acc | +0.123 | 1.9 |
| GJ 570 B | 168.770 | 21.540 | reyle2023:2007A&A...474..653V | 182.286 | 1.866 | gaiadr4_nsd:jrk | +13.516 | 0.6 |
| L 205-128 | 169.804 | 0.046 | reyle2023:2020yCat.1350....0G | 169.912 | 0.012 | gaiadr4_nsd:lin | +0.108 | 2.3 |
| L 347-14 | 169.235 | 0.059 | reyle2023:2020yCat.1350....0G | 169.393 | 0.012 | gaiadr4_nsd:lin | +0.158 | 2.7 |
| BR Psc | 169.216 | 0.028 | reyle2023:2020yCat.1350....0G | 169.293 | 0.015 | gaiadr4_nsd:lin | +0.077 | 2.7 |
| GJ 752 A | 169.062 | 0.024 | reyle2023:2020yCat.1350....0G | 169.079 | 0.015 | gaiadr4_nsd:acc | +0.018 | 0.8 |
| GJ 752 B | 168.954 | 0.067 | reyle2023:2020yCat.1350....0G | 169.088 | 0.022 | gaiadr4_nsd:lin | +0.135 | 2.0 |
| CD-40 9712 | 168.997 | 0.027 | reyle2023:2020yCat.1350....0G | 169.057 | 0.015 | gaiadr4_nsd:lin | +0.060 | 2.2 |
| eta Cas A | 168.832 | 0.166 | reyle2023:2020yCat.1350....0G | 168.768 | 0.060 | gaiadr4_nsd:acc | -0.064 | 0.4 |
| eta Cas B | 168.719 | 0.022 | reyle2023:2020yCat.1350....0G | 168.784 | 0.011 | gaiadr4_nsd:acc | +0.065 | 3.0 |
| 36 Oph A | 168.130 | 0.108 | reyle2023:2020yCat.1350....0G | 168.312 | 0.044 | gaiadr4_nsd:lin | +0.182 | 1.7 |
| 36 Oph B | 168.003 | 0.134 | reyle2023:2020yCat.1350....0G | 168.313 | 0.062 | gaiadr4_nsd:acc | +0.310 | 2.3 |
| 36 Oph C | 167.962 | 0.031 | reyle2023:2020yCat.1350....0G | 168.008 | 0.013 | gaiadr4_nsd:lin | +0.046 | 1.5 |
| YZ CMi | 166.977 | 0.034 | reyle2023:2020yCat.1350....0G | 167.026 | 0.018 | gaiadr4_nsd:lin | +0.050 | 1.4 |
| G 158-50 A | 166.600 | 0.300 | reyle2023:2016AJ....152..141B | 168.037 | 0.080 | gaiadr4_nsd:jrk | +1.438 | 4.8 |
| GJ 783 A | 166.327 | 0.107 | reyle2023:2020yCat.1350....0G | 166.268 | 0.041 | gaiadr4_nsd:acc | -0.059 | 0.6 |
| HD 20794 | 165.524 | 0.078 | reyle2023:2020yCat.1350....0G | 165.658 | 0.033 | gaiadr4_nsd:lin | +0.134 | 1.7 |
| GJ 268 A | 165.215 | 0.064 | reyle2023:2020yCat.1350....0G | 165.329 | 0.022 | gaiadr4_nsd:jrk | +0.114 | 1.8 |
| del Pav | 163.954 | 0.122 | reyle2023:2020yCat.1350....0G | 163.734 | 0.050 | gaiadr4_nsd:lin | -0.220 | 1.8 |
| SIMP J013656.5+093347.3 | 163.448 | 0.463 | reyle2023:2020yCat.1350....0G | 163.709 | 0.296 | gaiadr4_nsd:lin | +0.261 | 0.6 |
| HD 191849 | 162.217 | 0.022 | reyle2023:2020yCat.1350....0G | 162.221 | 0.012 | gaiadr4_nsd:lin | +0.004 | 0.2 |
| EGGR 372 | 160.995 | 0.012 | reyle2023:2020yCat.1350....0G | 161.038 | 0.008 | gaiadr4_nsd:lin | +0.043 | 3.6 |
| BD-11 3759 | 159.923 | 0.055 | reyle2023:2020yCat.1350....0G | 159.888 | 0.014 | gaiadr4_nsd:lin | -0.034 | 0.6 |
| BD+19 5116 A | 159.663 | 0.034 | reyle2023:2020yCat.1350....0G | 159.841 | 0.015 | gaiadr4_nsd:acc | +0.177 | 5.2 |
| BD+19 5116 B | 159.908 | 0.051 | reyle2023:2020yCat.1350....0G | 159.823 | 0.013 | gaiadr4_nsd:jrk | -0.086 | 1.7 |
| GJ 581 | 158.718 | 0.030 | reyle2023:2020yCat.1350....0G | 158.651 | 0.013 | gaiadr4_nsd:lin | -0.067 | 2.2 |
| GJ 338 A | 157.888 | 0.020 | reyle2023:2020yCat.1350....0G | 157.938 | 0.012 | gaiadr4_nsd:acc | +0.050 | 2.5 |
| LP 368-128 | 157.269 | 0.054 | reyle2023:2020yCat.1350....0G | 157.327 | 0.019 | gaiadr4_nsd:acc | +0.059 | 1.1 |
| 2MASS J15031961+2525196 | 155.776 | 0.756 | reyle2023:2020yCat.1350....0G | 156.144 | 0.466 | gaiadr4_nsd:lin | +0.368 | 0.5 |
| LP 944-20 | 155.598 | 0.052 | reyle2023:2020yCat.1350....0G | 155.602 | 0.025 | gaiadr4_nsd:lin | +0.004 | 0.1 |
| EGGR 45 | 155.237 | 0.017 | reyle2023:2020yCat.1350....0G | 155.311 | 0.014 | gaiadr4_nsd:acc | +0.074 | 4.2 |
| GL Vir | 154.700 | 0.044 | reyle2023:2020yCat.1350....0G | 154.590 | 0.012 | gaiadr4_nsd:lin | -0.110 | 2.5 |
| GJ 625 | 154.350 | 0.016 | reyle2023:2020yCat.1350....0G | 154.380 | 0.008 | gaiadr4_nsd:acc | +0.030 | 1.9 |
| GJ 644 C | 153.966 | 0.057 | reyle2023:2020yCat.1350....0G | 154.085 | 0.019 | gaiadr4_nsd:lin | +0.119 | 2.1 |
| GJ 643 | 153.875 | 0.047 | reyle2023:2020yCat.1350....0G | 153.994 | 0.012 | gaiadr4_nsd:acc | +0.119 | 2.5 |
| L 100-115 | 153.759 | 0.025 | reyle2023:2020yCat.1350....0G | 153.779 | 0.009 | gaiadr4_nsd:acc | +0.019 | 0.8 |
| HD 219134 | 152.864 | 0.049 | reyle2023:2020yCat.1350....0G | 152.982 | 0.020 | gaiadr4_nsd:jrk | +0.118 | 2.4 |
| L 471-42 | 150.078 | 0.032 | reyle2023:2020yCat.1350....0G | 150.065 | 0.011 | gaiadr4_nsd:jrk | -0.013 | 0.4 |
| Ross 104 | 148.199 | 0.025 | reyle2023:2020yCat.1350....0G | 148.212 | 0.013 | gaiadr4_nsd:lin | +0.014 | 0.5 |
| ksi Boo A | 148.069 | 0.132 | reyle2023:2020yCat.1350....0G | 148.291 | 0.040 | gaiadr4_nsd:acc | +0.221 | 1.7 |
| ksi Boo B | 148.179 | 0.055 | reyle2023:2020yCat.1350....0G | 148.314 | 0.013 | gaiadr4_nsd:jrk | +0.135 | 2.5 |
| Ross 619 | 147.722 | 0.095 | reyle2023:2020yCat.1350....0G | 147.710 | 0.015 | gaiadr4_nsd:lin | -0.012 | 0.1 |
| G 41-14 A | 147.660 | 1.980 | reyle2023:2006AJ....132.2360H | 138.542 | 0.330 | gaiadr4_nsd:jrk | -9.118 | 4.6 |
| G 41-14 B | 147.660 | 1.980 | reyle2023:taken from another member of the system (Reylé et al.) | 141.498 | 0.430 | gaiadr4_nsd:jrk | -6.162 | 3.1 |
| GJ 829 A | 147.496 | 0.026 | reyle2023:2020yCat.1350....0G | 147.516 | 0.013 | gaiadr4_nsd:lin | +0.020 | 0.8 |
| Scholtz's Star A | 147.100 | 1.200 | reyle2023:2019AJ....158..174D | 149.459 | 0.238 | gaiadr4_nsd:jrk | +2.359 | 2.0 |
| 2MASS J19284155+2356016 | 146.407 | 1.200 | reyle2023:2020yCat.1350....0G | 148.122 | 0.702 | gaiadr4_nsd:lin | +1.715 | 1.4 |
| BD-17 588 A | 145.692 | 0.024 | reyle2023:2020yCat.1350....0G | 145.645 | 0.012 | gaiadr4_nsd:acc | -0.047 | 1.9 |
| HD 216899 | 145.623 | 0.025 | reyle2023:2020yCat.1350....0G | 145.652 | 0.014 | gaiadr4_nsd:lin | +0.029 | 1.1 |
| Wolf 358 | 143.539 | 0.029 | reyle2023:2020yCat.1350....0G | 143.496 | 0.011 | gaiadr4_nsd:lin | -0.043 | 1.5 |
| BD+01 2447 | 142.095 | 0.021 | reyle2023:2020yCat.1350....0G | 142.089 | 0.016 | gaiadr4_nsd:lin | -0.006 | 0.3 |
| HD 199305 | 142.054 | 0.016 | reyle2023:2020yCat.1350....0G | 142.081 | 0.009 | gaiadr4_nsd:acc | +0.026 | 1.6 |
| UCAC4 642-113039 | 141.895 | 0.021 | reyle2023:2020yCat.1350....0G | 141.865 | 0.009 | gaiadr4_nsd:lin | -0.030 | 1.4 |
| LP 914-54 | 141.789 | 0.062 | reyle2023:2020yCat.1350....0G | 141.626 | 0.020 | gaiadr4_nsd:jrk | -0.163 | 2.6 |
| L 230-188 | 140.696 | 0.021 | reyle2023:2020yCat.1350....0G | 140.625 | 0.008 | gaiadr4_nsd:lin | -0.071 | 3.3 |
| G 157-77 | 139.339 | 0.044 | reyle2023:2020yCat.1350....0G | 139.436 | 0.012 | gaiadr4_nsd:lin | +0.097 | 2.2 |
| GJ 105 A | 138.340 | 0.318 | reyle2023:2020yCat.1350....0G | 138.613 | 0.193 | gaiadr4_nsd:jrk | +0.273 | 0.9 |
| GJ 105 B | 138.437 | 0.042 | reyle2023:2020yCat.1350....0G | 138.566 | 0.015 | gaiadr4_nsd:acc | +0.129 | 3.1 |
| 2MASS J08354256-0819237 | 138.315 | 0.214 | reyle2023:2020yCat.1350....0G | 138.386 | 0.132 | gaiadr4_nsd:lin | +0.071 | 0.3 |
| L 788-34 | 138.228 | 0.048 | reyle2023:2020yCat.1350....0G | 138.084 | 0.012 | gaiadr4_nsd:acc | -0.144 | 3.0 |
| GJ 667 C | 138.066 | 0.028 | reyle2023:2020yCat.1350....0G | 138.103 | 0.015 | gaiadr4_nsd:acc | +0.037 | 1.3 |
| 2MASS J06073908+2429574 | 138.062 | 0.518 | reyle2023:2020yCat.1350....0G | 137.699 | 0.335 | gaiadr4_nsd:lin | -0.362 | 0.7 |
| 2MASSW J1507476-162738 | 134.947 | 0.261 | reyle2023:2020yCat.1350....0G | 135.360 | 0.114 | gaiadr4_nsd:acc | +0.413 | 1.6 |
| HD 4628 | 134.495 | 0.058 | reyle2023:2020yCat.1350....0G | 134.635 | 0.022 | gaiadr4_nsd:lin | +0.141 | 2.4 |
| bet Hyi | 133.719 | 0.272 | reyle2023:2020yCat.1350....0G | 133.641 | 0.076 | gaiadr4_nsd:jrk | -0.079 | 0.3 |
| G 203-47 A | 131.600 | 0.428 | reyle2023:2020yCat.1350....0G | 131.984 | 0.358 | gaiadr4_nsd:jrk | +0.384 | 0.9 |
| alf PsA B | 131.553 | 0.028 | reyle2023:2020yCat.1350....0G | 131.561 | 0.012 | gaiadr4_nsd:lin | +0.008 | 0.3 |
| alf PsA C | 130.271 | 0.032 | reyle2023:2020yCat.1350....0G | 130.335 | 0.013 | gaiadr4_nsd:lin | +0.065 | 2.0 |
| GJ 53 A | 130.288 | 0.435 | reyle2023:2020yCat.1350....0G | 134.424 | 0.249 | gaiadr4_nsd:jrk | +4.136 | 9.5 |
| VX Ari | 130.196 | 0.028 | reyle2023:2020yCat.1350....0G | 130.172 | 0.012 | gaiadr4_nsd:lin | -0.024 | 0.9 |
| G 141-36 | 131.279 | 0.040 | reyle2023:2020yCat.1350....0G | 131.213 | 0.011 | gaiadr4_nsd:lin | -0.066 | 1.7 |
| BD+11 2576 | 131.101 | 0.027 | reyle2023:2020yCat.1350....0G | 131.132 | 0.016 | gaiadr4_nsd:lin | +0.031 | 1.2 |
| G 258-33 | 130.853 | 0.022 | reyle2023:2020yCat.1350....0G | 130.834 | 0.006 | gaiadr4_nsd:acc | -0.019 | 0.9 |
| 107 Psc | 130.823 | 0.153 | reyle2023:2020yCat.1350....0G | 131.194 | 0.044 | gaiadr4_nsd:acc | +0.370 | 2.4 |
| L 499-56 | 130.419 | 0.053 | reyle2023:2020yCat.1350....0G | 130.349 | 0.011 | gaiadr4_nsd:lin | -0.070 | 1.3 |
| AN Sex | 129.754 | 0.025 | reyle2023:2020yCat.1350....0G | 129.790 | 0.015 | gaiadr4_nsd:jrk | +0.036 | 1.4 |
| HD 157881 | 129.646 | 0.017 | reyle2023:2020yCat.1350....0G | 129.680 | 0.012 | gaiadr4_nsd:lin | +0.034 | 2.0 |
| SIPS J1259-4336 | 129.429 | 0.062 | reyle2023:2020yCat.1350....0G | 129.435 | 0.022 | gaiadr4_nsd:jrk | +0.006 | 0.1 |
| LP 881-64 A | 129.317 | 0.126 | reyle2023:2020yCat.1350....0G | 129.711 | 0.058 | gaiadr4_nsd:jrk | +0.394 | 3.1 |
| G 192-13 | 129.301 | 0.028 | reyle2023:2020yCat.1350....0G | 129.342 | 0.012 | gaiadr4_nsd:lin | +0.041 | 1.4 |
| HD 165222 | 129.218 | 0.026 | reyle2023:2020yCat.1350....0G | 129.293 | 0.013 | gaiadr4_nsd:lin | +0.075 | 2.9 |
| G 109-35 | 128.987 | 0.061 | reyle2023:2020yCat.1350....0G | 129.121 | 0.013 | gaiadr4_nsd:lin | +0.135 | 2.2 |
| G 227-22 | 128.306 | 0.032 | reyle2023:2020yCat.1350....0G | 128.360 | 0.007 | gaiadr4_nsd:acc | +0.055 | 1.7 |
| WISEP J180026.60+013453.1 | 128.055 | 0.510 | reyle2023:2020yCat.1350....0G | 127.698 | 0.290 | gaiadr4_nsd:lin | -0.357 | 0.7 |
| G 154-44 | 125.451 | 0.031 | reyle2023:2020yCat.1350....0G | 125.409 | 0.010 | gaiadr4_nsd:lin | -0.042 | 1.4 |
| SCR J0740-4257 | 125.303 | 0.022 | reyle2023:2020yCat.1350....0G | 125.216 | 0.008 | gaiadr4_nsd:lin | -0.087 | 4.0 |
| pi.03 Ori | 124.620 | 0.225 | reyle2023:2020yCat.1350....0G | 124.579 | 0.095 | gaiadr4_nsd:lin | -0.041 | 0.2 |
| CD-44 3045 A | 124.570 | 0.049 | reyle2023:2020yCat.1350....0G | 124.481 | 0.010 | gaiadr4_nsd:jrk | -0.089 | 1.8 |
| CD-44 3045 B | 124.357 | 0.040 | reyle2023:2020yCat.1350....0G | 124.497 | 0.009 | gaiadr4_nsd:jrk | +0.140 | 3.5 |
| GJ 1151 | 124.338 | 0.055 | reyle2023:2020yCat.1350....0G | 124.304 | 0.010 | gaiadr4_nsd:lin | -0.033 | 0.6 |
| L 399-68 | 124.185 | 0.030 | reyle2023:2020yCat.1350....0G | 124.140 | 0.013 | gaiadr4_nsd:lin | -0.046 | 1.5 |
| GJ 486 | 123.776 | 0.033 | reyle2023:2020yCat.1350....0G | 123.849 | 0.014 | gaiadr4_nsd:lin | +0.073 | 2.2 |
| 2MASSW J2148162+400359 | 123.675 | 0.360 | reyle2023:2020yCat.1350....0G | 123.439 | 0.242 | gaiadr4_nsd:lin | -0.236 | 0.7 |
| G 262-15 | 123.655 | 0.015 | reyle2023:2020yCat.1350....0G | 123.718 | 0.007 | gaiadr4_nsd:lin | +0.063 | 4.3 |
| G 13-22 | 123.643 | 0.045 | reyle2023:2020yCat.1350....0G | 123.398 | 0.011 | gaiadr4_nsd:lin | -0.245 | 5.5 |
| L 674-15 | 123.203 | 0.024 | reyle2023:2020yCat.1350....0G | 123.232 | 0.011 | gaiadr4_nsd:lin | +0.029 | 1.2 |
| EGGR 290 | 123.199 | 0.017 | reyle2023:2020yCat.1350....0G | 123.243 | 0.014 | gaiadr4_nsd:lin | +0.044 | 2.6 |
| IRAS 21500+5903 | 123.057 | 0.594 | reyle2023:2018yCat.1345....0G | 118.420 | 0.353 | gaiadr4_nsd:jrk | -4.637 | 7.8 |
| UCAC4 747-070768 | 118.155 | 0.016 | reyle2023:2020yCat.1350....0G | 118.177 | 0.011 | gaiadr4_nsd:acc | +0.021 | 1.4 |
| GJ 686 | 122.555 | 0.018 | reyle2023:2020yCat.1350....0G | 122.555 | 0.012 | gaiadr4_nsd:lin | +0.000 | 0.0 |
| LAWD 26 | 122.413 | 0.011 | reyle2023:2020yCat.1350....0G | 122.418 | 0.009 | gaiadr4_nsd:lin | +0.005 | 0.5 |
| GJ 66 A | 122.003 | 0.032 | reyle2023:2020yCat.1350....0G | 122.119 | 0.014 | gaiadr4_nsd:acc | +0.116 | 3.6 |
| GJ 66 B | 122.109 | 0.037 | reyle2023:2020yCat.1350....0G | 122.117 | 0.014 | gaiadr4_nsd:acc | +0.008 | 0.2 |
| L 173-19 | 121.708 | 0.032 | reyle2023:2020yCat.1350....0G | 121.734 | 0.009 | gaiadr4_nsd:acc | +0.026 | 0.8 |
| HD 217357 | 121.472 | 0.025 | reyle2023:2020yCat.1350....0G | 121.542 | 0.014 | gaiadr4_nsd:acc | +0.070 | 2.8 |
| Ross 318 | 121.460 | 0.016 | reyle2023:2020yCat.1350....0G | 121.510 | 0.008 | gaiadr4_nsd:lin | +0.050 | 3.2 |
| LAWD 96 | 120.014 | 0.022 | reyle2023:2020yCat.1350....0G | 120.032 | 0.010 | gaiadr4_nsd:lin | +0.018 | 0.8 |
| mu. Her Aa | 119.925 | 0.154 | reyle2023:2020yCat.1350....0G | 120.097 | 0.057 | gaiadr4_nsd:jrk | +0.173 | 1.1 |
| mu. Her B | 119.887 | 0.206 | reyle2023:2020yCat.1350....0G | 120.056 | 0.035 | gaiadr4_nsd:jrk | +0.169 | 0.8 |
| Wolf 489 | 119.757 | 0.030 | reyle2023:2020yCat.1350....0G | 119.787 | 0.017 | gaiadr4_nsd:acc | +0.031 | 1.0 |
| G 227-29 | 119.752 | 0.034 | reyle2023:2020yCat.1350....0G | 119.769 | 0.006 | gaiadr4_nsd:acc | +0.018 | 0.5 |
| G 130-4 | 119.579 | 0.056 | reyle2023:2020yCat.1350....0G | 119.702 | 0.011 | gaiadr4_nsd:lin | +0.123 | 2.2 |
| SCR J1546-5534 B | 119.096 | 0.703 | reyle2023:taken from another member of the system (Reylé et al.) | 115.428 | 0.565 | gaiadr4_nsd:jrk | -3.668 | 5.2 |
| SCR J1138-7721 | 119.342 | 0.030 | reyle2023:2020yCat.1350....0G | 119.409 | 0.008 | gaiadr4_nsd:lin | +0.067 | 2.2 |
| bet CVn | 118.027 | 0.153 | reyle2023:2020yCat.1350....0G | 118.216 | 0.040 | gaiadr4_nsd:lin | +0.189 | 1.2 |
| Ross 64 | 117.726 | 0.028 | reyle2023:2020yCat.1350....0G | 117.680 | 0.011 | gaiadr4_nsd:lin | -0.046 | 1.7 |
| CD-37 10765 A | 117.472 | 0.029 | reyle2023:2020yCat.1350....0G | 117.535 | 0.014 | gaiadr4_nsd:acc | +0.063 | 2.2 |
| CD-37 10765 B | 117.679 | 0.107 | reyle2023:2020yCat.1350....0G | 117.577 | 0.015 | gaiadr4_nsd:acc | -0.102 | 1.0 |
| CD-32 5613 | 117.396 | 0.020 | reyle2023:2020yCat.1350....0G | 117.407 | 0.008 | gaiadr4_nsd:acc | +0.011 | 0.5 |
| 61 Vir | 117.173 | 0.146 | reyle2023:2020yCat.1350....0G | 117.408 | 0.050 | gaiadr4_nsd:lin | +0.236 | 1.6 |
| EGGR 453 | 117.139 | 0.034 | reyle2023:2020yCat.1350....0G | 117.172 | 0.024 | gaiadr4_nsd:lin | +0.033 | 1.0 |
| Wolf 461 | 117.033 | 0.061 | reyle2023:2020yCat.1350....0G | 116.945 | 0.013 | gaiadr4_nsd:lin | -0.088 | 1.4 |
| G 89-32 A | 116.600 | 0.970 | reyle2023:2006AJ....132.2360H | 112.851 | 0.218 | gaiadr4_nsd:jrk | -3.749 | 3.9 |
| G 89-32 B | 116.600 | 0.970 | reyle2023:taken from another member of the system (Reylé et al.) | 111.632 | 0.205 | gaiadr4_nsd:jrk | -4.968 | 5.1 |
| L 49-19 | 116.313 | 0.017 | reyle2023:2020yCat.1350....0G | 116.361 | 0.009 | gaiadr4_nsd:jrk | +0.047 | 2.8 |
| CD Cet | 116.268 | 0.043 | reyle2023:2020yCat.1350....0G | 116.100 | 0.010 | gaiadr4_nsd:lin | -0.167 | 3.9 |
| zet Tuc | 116.183 | 0.133 | reyle2023:2020yCat.1350....0G | 116.356 | 0.034 | gaiadr4_nsd:lin | +0.173 | 1.3 |
| NLTT 40406 | 116.042 | 0.044 | reyle2023:2020yCat.1350....0G | 116.158 | 0.013 | gaiadr4_nsd:lin | +0.115 | 2.7 |
| LP 666-9 | 115.488 | 0.073 | reyle2023:2020yCat.1350....0G | 115.212 | 0.044 | gaiadr4_nsd:jrk | -0.275 | 3.8 |
| AP Col | 115.398 | 0.030 | reyle2023:2020yCat.1350....0G | 115.404 | 0.009 | gaiadr4_nsd:jrk | +0.006 | 0.2 |
| PM J11413-3624 | 115.083 | 0.036 | reyle2023:2020yCat.1350....0G | 115.137 | 0.011 | gaiadr4_nsd:lin | +0.053 | 1.5 |
| chi01 Ori A | 114.950 | 0.528 | reyle2023:2020yCat.1350....0G | 113.859 | 0.189 | gaiadr4_nsd:jrk | -1.091 | 2.1 |
| G 19-7 | 114.916 | 0.025 | reyle2023:2020yCat.1350....0G | 114.921 | 0.011 | gaiadr4_nsd:lin | +0.005 | 0.2 |
| LP 991-84 | 114.604 | 0.040 | reyle2023:2020yCat.1350....0G | 114.483 | 0.009 | gaiadr4_nsd:lin | -0.121 | 3.0 |
| ksi UMa Ba | 114.487 | 0.432 | reyle2023:2018yCat.1345....0G | 116.285 | 0.166 | gaiadr4_nsd:acc | +1.798 | 4.2 |
| LSPM J0036+1821 | 114.473 | 0.138 | reyle2023:2020yCat.1350....0G | 114.626 | 0.072 | gaiadr4_nsd:lin | +0.153 | 1.1 |
| HD 50281 A | 114.355 | 0.042 | reyle2023:2020yCat.1350....0G | 114.307 | 0.011 | gaiadr4_nsd:acc | -0.048 | 1.1 |
| HD 50281 Ba | 114.291 | 0.022 | reyle2023:2020yCat.1350....0G | 114.322 | 0.011 | gaiadr4_nsd:jrk | +0.031 | 1.4 |
| MCC 135 | 114.085 | 0.019 | reyle2023:2020yCat.1350....0G | 114.143 | 0.011 | gaiadr4_nsd:lin | +0.057 | 3.0 |
| 41 Ara A | 113.751 | 0.073 | reyle2023:2020yCat.1350....0G | 113.782 | 0.028 | gaiadr4_nsd:acc | +0.031 | 0.4 |
| HD 192310 | 113.487 | 0.052 | reyle2023:2020yCat.1350....0G | 113.527 | 0.021 | gaiadr4_nsd:lin | +0.040 | 0.8 |
| GJ 849 | 113.445 | 0.030 | reyle2023:2020yCat.1350....0G | 113.463 | 0.020 | gaiadr4_nsd:jrk | +0.018 | 0.6 |
| GJ 745 A | 113.252 | 0.030 | reyle2023:2020yCat.1350....0G | 113.230 | 0.011 | gaiadr4_nsd:lin | -0.023 | 0.8 |
| GJ 745 B | 113.223 | 0.019 | reyle2023:2020yCat.1350....0G | 113.236 | 0.010 | gaiadr4_nsd:lin | +0.013 | 0.7 |
| L 32-8 | 113.132 | 0.018 | reyle2023:2020yCat.1350....0G | 113.131 | 0.009 | gaiadr4_nsd:acc | -0.000 | 0.0 |
| L 32-9 | 113.130 | 0.017 | reyle2023:2020yCat.1350....0G | 113.132 | 0.009 | gaiadr4_nsd:acc | +0.001 | 0.1 |
| HD 32147 | 113.071 | 0.022 | reyle2023:2020yCat.1350....0G | 113.089 | 0.012 | gaiadr4_nsd:lin | +0.018 | 0.8 |
| G 111-47 | 112.993 | 0.026 | reyle2023:2020yCat.1350....0G | 113.027 | 0.012 | gaiadr4_nsd:lin | +0.034 | 1.3 |
| Ross 695 | 112.674 | 0.024 | reyle2023:2020yCat.1350....0G | 112.700 | 0.012 | gaiadr4_nsd:lin | +0.026 | 1.1 |
| LEHPM 3396 | 112.610 | 0.056 | reyle2023:2020yCat.1350....0G | 112.533 | 0.025 | gaiadr4_nsd:lin | -0.077 | 1.4 |
| SCR J0630-7643 A | 112.658 | 0.093 | reyle2023:2020yCat.1350....0G | 112.548 | 0.019 | gaiadr4_nsd:jrk | -0.110 | 1.2 |
| SCR J0630-7643 B | 112.599 | 0.131 | reyle2023:2020yCat.1350....0G | 112.455 | 0.055 | gaiadr4_nsd:jrk | -0.144 | 1.1 |
| GJ 216 A | 112.296 | 0.145 | reyle2023:2020yCat.1350....0G | 112.487 | 0.054 | gaiadr4_nsd:lin | +0.191 | 1.3 |
| GJ 216 B | 112.466 | 0.022 | reyle2023:2020yCat.1350....0G | 112.506 | 0.011 | gaiadr4_nsd:lin | +0.040 | 1.8 |
| GJ 867 B | 112.987 | 0.039 | reyle2023:2020yCat.1350....0G | 113.037 | 0.026 | gaiadr4_nsd:jrk | +0.050 | 1.3 |
| G 113-20 | 111.870 | 0.023 | reyle2023:2020yCat.1350....0G | 111.931 | 0.013 | gaiadr4_nsd:lin | +0.061 | 2.7 |
| SZ UMa | 110.231 | 0.017 | reyle2023:2020yCat.1350....0G | 110.266 | 0.009 | gaiadr4_nsd:jrk | +0.036 | 2.1 |
| GJ 433 | 110.171 | 0.020 | reyle2023:2020yCat.1350....0G | 110.192 | 0.013 | gaiadr4_nsd:lin | +0.021 | 1.0 |
| del Eri | 110.025 | 0.194 | reyle2023:2020yCat.1350....0G | 109.833 | 0.066 | gaiadr4_nsd:lin | -0.193 | 1.0 |
| HD 115953 Aa | 109.984 | 0.829 | reyle2023:2018yCat.1345....0G | 105.174 | 0.804 | gaiadr4_nsd:acc | -4.810 | 5.8 |
| LP 469-206 | 109.950 | 0.070 | reyle2023:2020yCat.1350....0G | 110.193 | 0.016 | gaiadr4_nsd:lin | +0.243 | 3.5 |
| EGGR 246 | 109.928 | 0.020 | reyle2023:2020yCat.1350....0G | 109.950 | 0.015 | gaiadr4_nsd:lin | +0.022 | 1.1 |
| V374 Peg | 109.855 | 0.026 | reyle2023:2020yCat.1350....0G | 109.894 | 0.012 | gaiadr4_nsd:jrk | +0.039 | 1.5 |
| 2MASS J06523073+4710348 | 109.765 | 0.278 | reyle2023:2020yCat.1350....0G | 109.908 | 0.153 | gaiadr4_nsd:lin | +0.143 | 0.5 |
| WT 460 A | 109.732 | 0.232 | reyle2023:2020yCat.1350....0G | 109.174 | 0.074 | gaiadr4_nsd:jrk | -0.558 | 2.4 |
| 2MASS J14162408+1348263 | 107.737 | 0.216 | reyle2023:2020yCat.1350....0G | 107.578 | 0.123 | gaiadr4_nsd:lin | -0.160 | 0.7 |
| GJ 283 A | 109.344 | 0.018 | reyle2023:2020yCat.1350....0G | 109.276 | 0.010 | gaiadr4_nsd:acc | -0.068 | 3.7 |
| GJ 283 B | 109.254 | 0.039 | reyle2023:2020yCat.1350....0G | 109.255 | 0.016 | gaiadr4_nsd:acc | +0.000 | 0.0 |
| 2MASS J03552337+1133437 | 109.138 | 0.483 | reyle2023:2020yCat.1350....0G | 109.019 | 0.298 | gaiadr4_nsd:lin | -0.119 | 0.2 |
| HD 103095 | 109.030 | 0.020 | reyle2023:2020yCat.1350....0G | 109.044 | 0.010 | gaiadr4_nsd:acc | +0.015 | 0.8 |
| Ross 1015 | 108.790 | 0.044 | reyle2023:2020yCat.1350....0G | 108.898 | 0.012 | gaiadr4_nsd:lin | +0.108 | 2.5 |
| bet Com | 108.725 | 0.164 | reyle2023:2020yCat.1350....0G | 109.130 | 0.049 | gaiadr4_nsd:lin | +0.405 | 2.5 |
| 2MASS J17502484-0016151 A | 108.581 | 0.198 | reyle2023:2020yCat.1350....0G | 108.601 | 0.124 | gaiadr4_nsd:lin | +0.020 | 0.1 |
| L 737-9 A | 108.325 | 0.098 | reyle2023:2020yCat.1350....0G | 108.834 | 0.076 | gaiadr4_nsd:acc | +0.508 | 5.2 |
| LP 776-46 | 108.273 | 0.040 | reyle2023:2020yCat.1350....0G | 108.302 | 0.011 | gaiadr4_nsd:lin | +0.029 | 0.7 |
| LP 469-67 | 108.258 | 0.058 | reyle2023:2020yCat.1350....0G | 108.339 | 0.018 | gaiadr4_nsd:lin | +0.080 | 1.4 |
| gam Pav | 108.010 | 0.106 | reyle2023:2020yCat.1350....0G | 108.217 | 0.038 | gaiadr4_nsd:acc | +0.206 | 1.9 |
| G 112-50 | 107.849 | 0.042 | reyle2023:2020yCat.1350....0G | 107.723 | 0.012 | gaiadr4_nsd:lin | -0.126 | 3.0 |
| kap01 Cet | 107.802 | 0.184 | reyle2023:2020yCat.1350....0G | 108.032 | 0.045 | gaiadr4_nsd:lin | +0.230 | 1.3 |
| HD 102365 A | 107.302 | 0.087 | reyle2023:2020yCat.1350....0G | 107.340 | 0.034 | gaiadr4_nsd:acc | +0.038 | 0.4 |
| HD 102365 B | 107.424 | 0.035 | reyle2023:2020yCat.1350....0G | 107.346 | 0.011 | gaiadr4_nsd:jrk | -0.078 | 2.2 |
| 2MASS J00113182+5908400 | 107.387 | 0.027 | reyle2023:2020yCat.1350....0G | 107.401 | 0.010 | gaiadr4_nsd:lin | +0.013 | 0.5 |
| BD-18 359 A | 107.297 | 0.231 | reyle2023:2020yCat.1350....0G | 107.355 | 0.116 | gaiadr4_nsd:jrk | +0.058 | 0.3 |
| 2MASS J18212815+1414010 | 107.034 | 0.186 | reyle2023:2020yCat.1350....0G | 106.909 | 0.121 | gaiadr4_nsd:lin | -0.125 | 0.7 |
| 2MASSI J0340094-672405 | 106.860 | 0.438 | reyle2023:2020yCat.1350....0G | 106.669 | 0.289 | gaiadr4_nsd:lin | -0.191 | 0.4 |
| Ross 837 | 106.840 | 0.041 | reyle2023:2020yCat.1350....0G | 106.853 | 0.011 | gaiadr4_gaia_source | +0.012 | 0.3 |
| CD-30 731 | 106.610 | 0.027 | reyle2023:2020yCat.1350....0G | 106.549 | 0.012 | gaiadr4_nsd:lin | -0.061 | 2.2 |
| EGGR 41 | 106.339 | 0.015 | reyle2023:2020yCat.1350....0G | 106.379 | 0.013 | gaiadr4_nsd:lin | +0.040 | 2.6 |
| CD-45 5378 | 106.173 | 0.014 | reyle2023:2020yCat.1350....0G | 106.185 | 0.009 | gaiadr4_nsd:lin | +0.012 | 0.9 |
| GJ 357 | 105.979 | 0.023 | reyle2023:2020yCat.1350....0G | 105.988 | 0.012 | gaiadr4_nsd:lin | +0.009 | 0.4 |
| 1RXS J115928.5-524717 | 105.705 | 0.092 | reyle2023:2020yCat.1350....0G | 105.548 | 0.032 | gaiadr4_nsd:lin | -0.157 | 1.7 |
| G 222-11 | 105.690 | 0.014 | reyle2023:2020yCat.1350....0G | 105.697 | 0.008 | gaiadr4_nsd:lin | +0.006 | 0.4 |
| UCAC4 379-100760 | 105.523 | 0.036 | reyle2023:2020yCat.1350....0G | 105.526 | 0.015 | gaiadr4_nsd:lin | +0.003 | 0.1 |
| GJ 176 | 105.427 | 0.021 | reyle2023:2020yCat.1350....0G | 105.464 | 0.013 | gaiadr4_nsd:lin | +0.037 | 1.7 |
| CD-51 6859 | 105.347 | 0.021 | reyle2023:2020yCat.1350....0G | 105.365 | 0.011 | gaiadr4_nsd:jrk | +0.019 | 0.9 |
| GJ 3512 | 105.294 | 0.031 | reyle2023:2020yCat.1350....0G | 105.319 | 0.012 | gaiadr4_nsd:jrk | +0.026 | 0.8 |
| L 35-12 | 105.034 | 0.026 | reyle2023:2020yCat.1350....0G | 105.083 | 0.008 | gaiadr4_nsd:lin | +0.050 | 1.9 |
| G 192-15 | 104.959 | 0.035 | reyle2023:2020yCat.1350....0G | 104.862 | 0.010 | gaiadr4_nsd:acc | -0.097 | 2.8 |
| G 144-25 | 104.919 | 0.030 | reyle2023:2020yCat.1350....0G | 104.947 | 0.011 | gaiadr4_nsd:lin | +0.028 | 0.9 |
| BD+43 2796 | 104.915 | 0.018 | reyle2023:2020yCat.1350....0G | 104.966 | 0.008 | gaiadr4_nsd:lin | +0.051 | 2.9 |
| G 42-24 | 104.764 | 0.036 | reyle2023:2020yCat.1350....0G | 104.633 | 0.011 | gaiadr4_nsd:acc | -0.131 | 3.7 |
| HD 100623 A | 104.613 | 0.028 | reyle2023:2020yCat.1350....0G | 104.695 | 0.013 | gaiadr4_nsd:acc | +0.082 | 3.0 |
| HD 100623 B | 104.657 | 0.027 | reyle2023:2020yCat.1350....0G | 104.693 | 0.017 | gaiadr4_nsd:acc | +0.036 | 1.3 |
| Wolf 1069 | 104.441 | 0.026 | reyle2023:2020yCat.1350....0G | 104.421 | 0.006 | gaiadr4_nsd:lin | -0.021 | 0.8 |
| 61 UMa | 104.425 | 0.100 | reyle2023:2020yCat.1350....0G | 104.519 | 0.028 | gaiadr4_nsd:lin | +0.094 | 0.9 |
| PM J20502-3424 | 104.131 | 0.035 | reyle2023:2020yCat.1350....0G | 104.057 | 0.011 | gaiadr4_nsd:acc | -0.074 | 2.1 |
| CD-40 5404 | 104.096 | 0.018 | reyle2023:2020yCat.1350....0G | 104.099 | 0.009 | gaiadr4_nsd:acc | +0.003 | 0.2 |
| 2MASS J14053729+8350248 | 103.447 | 0.487 | reyle2023:2020yCat.1350....0G | 103.761 | 0.304 | gaiadr4_nsd:lin | +0.314 | 0.6 |
| CD-48 11837 A | 103.308 | 0.022 | reyle2023:2020yCat.1350....0G | 103.303 | 0.011 | gaiadr4_nsd:jrk | -0.005 | 0.2 |
| CD-48 11837 B | 103.203 | 0.046 | reyle2023:2020yCat.1350....0G | 103.238 | 0.015 | gaiadr4_nsd:jrk | +0.036 | 0.8 |
| L 768-119 A | 103.180 | 0.316 | reyle2023:2020yCat.1350....0G | 103.285 | 0.259 | gaiadr4_nsd:jrk | +0.105 | 0.3 |
| AT Mic A | 100.792 | 0.073 | reyle2023:2020yCat.1350....0G | 101.369 | 0.014 | gaiadr4_nsd:jrk | +0.577 | 7.9 |
| AT Mic B | 101.972 | 0.077 | reyle2023:2020yCat.1350....0G | 101.401 | 0.014 | gaiadr4_nsd:jrk | -0.572 | 7.4 |
| AU Mic | 102.943 | 0.023 | reyle2023:2020yCat.1350....0G | 102.941 | 0.013 | gaiadr4_nsd:lin | -0.002 | 0.1 |
| L 88-59 | 102.874 | 0.013 | reyle2023:2022yCat.1355....0G | 102.931 | 0.009 | gaiadr4_nsd:lin | +0.057 | 4.5 |
| 2MASS J20304235+0749358 | 102.797 | 0.801 | reyle2023:2020yCat.1350....0G | 102.543 | 0.527 | gaiadr4_nsd:lin | -0.253 | 0.3 |
| G 119-36 A | 102.752 | 0.406 | reyle2023:2020yCat.1350....0G | 102.173 | 0.106 | gaiadr4_nsd:jrk | -0.580 | 1.4 |
| 2MASS J02572581-3105523 | 102.699 | 0.476 | reyle2023:2020yCat.1350....0G | 103.109 | 0.313 | gaiadr4_nsd:lin | +0.409 | 0.9 |
| LP 655-48 | 102.594 | 0.061 | reyle2023:2020yCat.1350....0G | 102.598 | 0.031 | gaiadr4_nsd:jrk | +0.003 | 0.1 |
| GJ 436 | 102.301 | 0.030 | reyle2023:2020yCat.1350....0G | 102.333 | 0.012 | gaiadr4_nsd:jrk | +0.031 | 1.0 |
| G 268-110 | 102.283 | 0.036 | reyle2023:2020yCat.1350....0G | 102.264 | 0.011 | gaiadr4_nsd:lin | -0.019 | 0.5 |
| 2MASSW J1515008+484742 | 101.964 | 0.257 | reyle2023:2020yCat.1350....0G | 102.570 | 0.145 | gaiadr4_nsd:lin | +0.606 | 2.4 |
| HD 151288 | 101.561 | 0.015 | reyle2023:2020yCat.1350....0G | 101.590 | 0.008 | gaiadr4_nsd:lin | +0.029 | 1.9 |
| BD+61 195 | 101.424 | 0.017 | reyle2023:2020yCat.1350....0G | 101.487 | 0.009 | gaiadr4_nsd:lin | +0.064 | 3.8 |
| BD+61 195 B | 101.372 | 0.048 | reyle2023:2020yCat.1350....0G | 101.431 | 0.007 | gaiadr4_nsd:lin | +0.059 | 1.2 |
| GJ 22 A | 101.086 | 0.461 | reyle2023:2020yCat.1350....0G | 100.254 | 0.053 | gaiadr4_nsd:jrk | -0.833 | 1.8 |
| GJ 22 B | 100.397 | 0.037 | reyle2023:2020yCat.1350....0G | 100.435 | 0.009 | gaiadr4_nsd:acc | +0.038 | 1.0 |
| GJ 22 C | 101.086 | 0.461 | reyle2023:taken from another member of the system (Reylé et al.) | 100.885 | 0.125 | gaiadr4_nsd:jrk | -0.202 | 0.4 |
| 12 Oph | 101.072 | 0.050 | reyle2023:2020yCat.1350....0G | 101.118 | 0.019 | gaiadr4_nsd:acc | +0.046 | 0.9 |
| UPM J0815-2344 | 101.041 | 0.027 | reyle2023:2020yCat.1350....0G | 101.051 | 0.012 | gaiadr4_nsd:acc | +0.010 | 0.4 |
| G 203-42 | 100.927 | 0.022 | reyle2023:2020yCat.1350....0G | 100.909 | 0.007 | gaiadr4_nsd:lin | -0.018 | 0.8 |
| HD 232979 | 100.916 | 0.027 | reyle2023:2020yCat.1350....0G | 100.936 | 0.015 | gaiadr4_nsd:lin | +0.019 | 0.7 |
| G 48-20 | 100.903 | 0.026 | reyle2023:2020yCat.1350....0G | 100.995 | 0.012 | gaiadr4_nsd:lin | +0.092 | 3.5 |
| G 160-28 | 100.730 | 0.041 | reyle2023:2020yCat.1350....0G | 100.609 | 0.012 | gaiadr4_nsd:lin | -0.121 | 2.9 |
| GJ 1230 A | 100.685 | 0.021 | reyle2023:2020yCat.1350....0G | 100.638 | 0.009 | gaiadr4_nsd:jrk | -0.047 | 2.2 |
| GJ 1230 B | 100.555 | 0.031 | reyle2023:2020yCat.1350....0G | 100.643 | 0.010 | gaiadr4_nsd:jrk | +0.087 | 2.8 |
| BD+16 2708 A | 100.524 | 0.021 | reyle2023:2020yCat.1350....0G | 100.564 | 0.012 | gaiadr4_nsd:jrk | +0.040 | 1.9 |
| L 403-31 | 100.603 | 0.034 | reyle2023:2020yCat.1350....0G | 100.468 | 0.011 | gaiadr4_nsd:lin | -0.135 | 4.0 |
| LP 98-79 | 100.311 | 0.044 | reyle2023:2020yCat.1350....0G | 100.346 | 0.016 | gaiadr4_nsd:lin | +0.035 | 0.8 |
| G 36-24 | 100.147 | 0.043 | reyle2023:2020yCat.1350....0G | 100.121 | 0.012 | gaiadr4_nsd:acc | -0.025 | 0.6 |
| HD 260655 | 100.023 | 0.021 | reyle2023:2020yCat.1350....0G | 100.060 | 0.012 | gaiadr4_nsd:acc | +0.037 | 1.8 |
| Ross 440 A | 99.880 | 3.600 | reyle2023:2007A&A...474..653V | 98.238 | 0.046 | gaiadr4_nsd:jrk | -1.642 | 0.5 |
| Ross 440 B | 99.880 | 3.600 | reyle2023:taken from another member of the system (Reylé et al.) | 97.291 | 0.076 | gaiadr4_nsd:jrk | -2.589 | 0.7 |
| G 100-28 A | 97.600 | 2.800 | reyle2023:2014ApJ...784..156D | 95.848 | 0.045 | gaiadr4_nsd:jrk | -1.752 | 0.6 |
| G 100-28 B | 97.600 | 2.800 | reyle2023:taken from another member of the system (Reylé et al.) | 95.018 | 0.509 | gaiadr4_nsd:acc | -2.582 | 0.9 |
