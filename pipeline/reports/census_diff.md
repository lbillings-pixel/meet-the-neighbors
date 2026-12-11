# Census diff: Reylé et al. (10 pc sample v2) vs Kirkpatrick et al. (2024) ≤ 10 pc

Generated 2026-12-11. Reylé retrieved 2026-12-11T01:22:10+00:00; Kirkpatrick retrieved 2026-12-11T01:22:10+00:00.

**Nothing in this report is resolved automatically.** The app uses the Reylé census as the membership list; disagreements are surfaced here (and, where they concern distance, as flags in the app). Explicit, cited overrides go in `pipeline/curated/astrometry_overrides.yaml`.

## Summary

- Reylé accepted objects (stars, brown dwarfs, white dwarfs; planets excluded): 456
- Reylé candidates: 21
- Kirkpatrick component rows with parallax ≥ 100 mas (own or inherited from a parent row): 461
- Matched Reylé→Kirkpatrick: 463 (by method: gaia_id 286, gj_id 19, name 101, position 45, system_order 12)
- Reylé accepted, no Kirkpatrick counterpart: 10
- Reylé accepted, matched but Kirkpatrick parallax < 100 mas: 0
- Kirkpatrick ≤ 10 pc, no Reylé counterpart: 15
- Reylé candidates that Kirkpatrick lists (any distance): 17
- Distance disagreements (>2 %, or >3σ and >0.2 %): 16
- Spectral-type disagreements (different class, or >1 subtype): 16
- Systems whose planet counts differ: 9

## Tentative pairings (same system, components paired by order)

The two catalogs label these components differently (e.g. A/B vs Aa/Ab) or resolve the system differently. They were paired only because both sides list the same number of otherwise-unmatched components at the same position. Check before relying on them.

| Reylé | Kirkpatrick | Kirkpatrick system |
|---|---|---|
| GJ 1245 A | G 208-44 Aa | G 208-44 & G 208-45 |
| GJ 1245 C | G 208-44 Ab | G 208-44 & G 208-45 |
| chi Dra A | chi Dra Aa | chi Dra |
| chi Dra B | chi Dra Ab | chi Dra |
| GJ 22 C | BD+66 34 Ab | BD+66 34 AB |
| GJ 22 A | BD+66 34 Aa | BD+66 34 AB |
| GJ 867 A | FK Aqr Aa | FK Aqr & FL Aqr |
| GJ 867 C | FK Aqr Ab | FK Aqr & FL Aqr |
| GJ 867 B | FL Aqr Aa | FK Aqr & FL Aqr |
| GJ 867 D | FL Aqr Ab | FK Aqr & FL Aqr |
| GJ 570 C | HD 131976 Ab | HD 131977 & HD 131976 & 2MASSW J1457150-212148 |
| GJ 570 B | HD 131976 Aa | HD 131977 & HD 131976 & 2MASSW J1457150-212148 |

## In Reylé (accepted) but not found in Kirkpatrick

Usually an unresolved close companion that Kirkpatrick lists as one row, a planetary-mass or brown-dwarf companion Kirkpatrick treats differently, or a naming mismatch the matcher could not bridge.

| Reylé # | object | class | parallax (mas) | comment |
|---|---|---|---|---|
| 435 | WISEP J232519.54-410534.9 | BD | 108.40 |  |
| 370 | LSPM J0036+1821 | BD | 114.47 |  |
| 373 | HD 50281 Bb | LM? | 114.29 | Separation of 39 mas resolved by 2015AJ....150...50T |
| 216 | G 41-14 A | LM | 147.66 |  |
| 218 | G 41-14 C | LM? | 147.66 | Possible M dwarf. G 41-14 A+C is a spectroscopic binary resolved by 2020AJ....159..139L at |
| 90 | WISEP J174124.25+255319.5 | BD | 214.30 |  |
| 326 | mu. Her C | LM? | 119.89 | Possible M dwarf |
| 328 | GJ 747 B | LM? | 120.20 | Possible M dwarf |
| 327 | GJ 747 A | LM | 120.20 |  |
| 535 | L 403-31 | LM | 100.60 |  |

## In Reylé (accepted) but Kirkpatrick's parallax puts it beyond 10 pc

| object | Reylé plx | Kirkpatrick plx | Kirkpatrick ref |
|---|---|---|---|

## In Kirkpatrick (≤ 10 pc) but not in the Reylé census

Candidates for `data/additions.yaml` after review: none are added automatically.

| Kirkpatrick name | system | parallax (mas) | ± | ref | spectral type | inherited fields |
|---|---|---|---|---|---|---|
| 2MASSW J0036159+182110 A | 2MASSW J0036159+182110 | 114.474 | 0.1381 | Gaia EDR3* |  | RA (deg),Dec (deg),Epoch,Constellation |
| 2MASSW J0036159+182110 B | 2MASSW J0036159+182110 | 114.474 | 0.1381 | Gaia EDR3* |  | RA (deg),Dec (deg),Epoch,Constellation |
| G 41-14 Aa | G 41-14 AB | 146.970 | 1.51 | Henry2018* |  | RA (deg),Dec (deg),Constellation |
| G 41-14 Ab | G 41-14 AB | 146.970 | 1.51 | Henry2018* |  | RA (deg),Dec (deg),Constellation |
| 2MASS J09393548-2448279 A | 2MASS J09393548-2448279 A[B] | 189.800 | 2.68 | Kirkpatrick2024* |  | RA (deg),Dec (deg),Epoch |
| L 403-31 A | L 403-31 AB | 100.603 | 0.0336 | Gaia EDR3* |  | RA (deg),Dec (deg),Epoch,Constellation |
| L 403-31 B | L 403-31 AB | 100.603 | 0.0336 | Gaia EDR3* |  | RA (deg),Dec (deg),Epoch,Constellation |
| WISEPA J174124.26+255319.5 | WISEPA J174124.26+255319.5 | 214.300 | 2.8 | Kirkpatrick2019 | T9 | - |
| mu01 Her Ab | mu01 Her A & mu02 Her BC | 119.925 | 0.1543 | Gaia EDR3* |  | RA (deg),Dec (deg),Epoch,Constellation |
| G 207-16 A | G 207-16 AB | 122.300 | 2.5 | vanAltena1995* |  | RA (deg),Dec (deg) |
| G 207-16 B | G 207-16 AB | 122.300 | 2.5 | vanAltena1995* |  | RA (deg),Dec (deg) |
| Wolf 1062 A | Wolf 1062 AB | 106.279 | 1.0634 | Gaia DR2* |  | RA (deg),Dec (deg),Epoch |
| Wolf 1062 B | Wolf 1062 AB | 106.279 | 1.0634 | Gaia DR2* |  | RA (deg),Dec (deg),Epoch |
| 2MASS J21392676+0220226 | 2MASS J21392676+0220226 | 101.500 | 2.0 | Smart2013 | T2 | - |
| WISEPC J232519.54-410534.9 | WISEPC J232519.54-410534.9 | 108.400 | 3.7 | Tinney2014 | T9 pec | - |

## Reylé candidates that Kirkpatrick lists

| object | Reylé plx | Kirkpatrick plx | Kirkpatrick ≤ 10 pc? |
|---|---|---|---|
| 2MASS J13243559+6358284 | 99.70 | 99.70 | no |
| 2MASS J12373919+6526148 | 96.07 | 96.07 | no |
| CWISEP J023842.60-133210.7 | 85.80 | 85.80 | no |
| G 100-28 A | 97.60 | 97.60 | no |
| G 100-28 B | 97.60 | 97.60 | no |
| WISEA J083011.95+283716.0 | 90.60 | 90.60 | no |
| Ross 440 A | 99.88 | 99.88 | no |
| Ross 440 B | 99.88 | 99.88 | no |
| CWISEP J144606.62-231717.8 | 95.60 | 95.60 | no |
| WISE J094305.98+360723.5 | 97.10 | 97.10 | no |
| ULAS J133553.45+113005.2 | 99.90 | 99.90 | no |
| WISE J161441.46+173935.5 | 98.20 | 98.20 | no |
| WISEPA J181210.85+272144.3 | 98.50 | 98.50 | no |
| WISE J081117.81-805141.3 | 98.50 | 99.10 | no |
| WISEPA J075108.79-763449.6 | 97.90 | 97.90 | no |
| WISE J064723.23-623235.5 | 99.50 | 99.50 | no |
| WISEU J050305.68-564834.0 | 98.30 | 98.30 | no |

## Distance disagreements

Δ = Reylé − Kirkpatrick parallax. σ combines both quoted errors (blank errors count as 0).

| object | Reylé plx | ref | Kirkpatrick plx | ref | Δ (mas) | Δ/σ | Δ % |
|---|---|---|---|---|---|---|---|
| G 158-50 B | 166.600 | taken from another member of the system (Reylé et al.) | 200.530 | Hipparcos* | -33.930 | 3.6 | 20.37 |
| G 158-50 A | 166.600 | 2016AJ....152..141B | 200.530 | Hipparcos | -33.930 | 3.6 | 20.37 |
| GJ 791.2 A | 113.400 | 2016AJ....152..141B | 133.811 | Gaia DR2* | -20.411 | 14.6 | 18.00 |
| GJ 791.2 B | 113.400 | taken from another member of the system (Reylé et al.) | 133.811 | Gaia DR2* | -20.411 | 14.6 | 18.00 |
| 2MASS J07290002-3954043 | 126.300 | 2012ApJ...752...56F | 110.800 | Kirkpatrick2024 | +15.500 | 1.8 | 12.27 |
| GJ 831 A | 125.300 | 2016AJ....152..141B | 134.083 | Gaia DR2* | -8.783 | 7.6 | 7.01 |
| GJ 831 B | 125.300 | taken from another member of the system (Reylé et al.) | 134.083 | Gaia DR2* | -8.783 | 7.6 | 7.01 |
| GJ 644 A | 153.966 | 2020yCat.1350....0G | 161.410 | Hipparcos* | -7.444 | 1.3 | 4.83 |
| GJ 644 Bb | 153.966 | taken from another member of the system (Reylé et al.) | 161.410 | Hipparcos* | -7.444 | 1.3 | 4.83 |
| GJ 644 Ba | 153.966 | taken from another member of the system (Reylé et al.) | 161.410 | Hipparcos* | -7.444 | 1.3 | 4.83 |
| CD-68 47 A | 126.900 | 2016AJ....152..141B | 121.449 | Gaia DR2* | +5.451 | 4.3 | 4.30 |
| CD-68 47 B | 126.900 | taken from another member of the system (Reylé et al.) | 121.449 | Gaia DR2* | +5.451 | 4.3 | 4.30 |
| GJ 667 A | 138.066 | taken from another member of the system (Reylé et al.) | 140.880 | Lurie2014* | -2.814 | 1.4 | 2.04 |
| GJ 667 B | 138.066 | taken from another member of the system (Reylé et al.) | 140.880 | Lurie2014* | -2.814 | 1.4 | 2.04 |
| alf Cen A | 743.000 | 2016A&A...586A..90P | 750.810 | Akeson2021 | -7.810 | 5.8 | 1.05 |
| alf Cen B | 743.000 | 2016A&A...586A..90P | 750.810 | Akeson2021 | -7.810 | 5.8 | 1.05 |

## Spectral-type disagreements

| object | Reylé | ref | Kirkpatrick | ref |
|---|---|---|---|---|
| eta Cas B | K7e | 2015A&A...577A.128A | M0- V | Keenan1989 |
| HD 88230 | K7.5e | 2013AJ....145..102L | K6e V Fe-1 | Keenan1989 |
| GJ 338 B | M0 | 2015A&A...577A.128A | K7 V | Kirkpatrick1991 |
| GJ 887 | M2 | 2006A&A...460..695T | M0.5 V | Reid1995 |
| LP 881-64 C | L0 | 2012A&A...545A..85R | M9.5 V | Leinert2000 |
| 2MASS J08354256-0819237 | L6.5 | 2014AJ....147...34S | L5 | Cruz2003 |
| G 9-38 B | M7 | 2014AJ....147...20N | M5.5 V | Reid1995 |
| G 9-38 A | M7 | 2014AJ....147...20N | M5.5 V | Reid1995 |
| BD+16 2708 A | M1 | 2015A&A...577A.128A | M3 V | Kirkpatrick1991 |
| 36 Oph A | K2 | 2006A&A...460..695T | K0 V | Abt1981 |
| GJ 686 | M1.5e | 2013AJ....145..102L | M0 V | Henry1994 |
| HD 151288 | K5 | 1995AJ....110.1838R | K7 V | Gray2003 |
| CD-48 11837 A | M3 | 2006AJ....132..161G | M1.5 V | Gray2006 |
| AX Mic | M1 | 2014MNRAS.443.2561G | K7 V | Reid1995 |
| bet Hyi | G2 | 1957MNRAS.117..534E | G0 V | Gray2006 |
| HD 20794 | G8 | 2006AJ....132..161G | G6 V | Keenan1989 |

## Planet counts per system

Reylé lists confirmed planets as of early 2023; Kirkpatrick's `#Planets` is per component. The app takes planets from the NASA Exoplanet Archive plus curated literature (see `planet_status.md`).

| system | Reylé planets | Kirkpatrick #Planets |
|---|---|---|
| HD 219134 | 4 | 6 |
| Wolf 1069 | 1 | 0 |
| BD+68 946 | 1 | 2 |
| tau Cet | 0 | 4 |
| omi02 Eri | 0 | 1 |
| HD 156384 | 2 | 5 |
| AT Mic | 1 | 2 |
| Kapteyn's Star | 0 | 1 |
| e Eri | 2 | 4 |
