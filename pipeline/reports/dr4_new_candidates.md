# Gaia DR4 objects with parallax > 100 mas that are not in the census

Generated 2026-12-11 from the cached full-sky scan (2026-12-10T23:20:38+00:00).
**For review only. Nothing here is added to the map.** To add an object after checking it, put it in `data/additions.yaml` with a citation.

## How the list was cut

- DR4 `gaia_source` rows with parallax > 95 mas: **237,822** (`unreliable_astrometry` false: 309; blank: 168; true: 237,345).
- Of those with parallax > 100 mas (213,195), 317 are census objects (matched DR4 ID, or within 10″ of a census position at J2017.5).
- Plausibility, applied to the rest: parallax/error > 10; parallax below Proxima's; tangential velocity 5–300 km/s; and where BP−RP exists, absolute G within −2.5/+3.0 mag of the Pecaut & Mamajek main sequence or inside a loose white-dwarf region.
- **Tier A** (plausible, astrometry not flagged unreliable): **0**
- **Tier B** (flagged unreliable, but passes the color–magnitude test): **16** (top 200 below; all in `data/raw/gaia_dr4_scan/tier_b.csv`)
- **Tier C** (flagged unreliable and no BP−RP color, so untestable): 17,616 (CSV only)
- Implausible or too uncertain: 195,246

Almost all DR4 sources above 100 mas are spurious solutions in crowded fields toward the Galactic bulge (note the clustering near RA 17–19 h, Dec −20° to −35° below).

## Tier A

None.

## Tier B (top 200 by parallax)

| Gaia DR4 source_id | RA | Dec | parallax (mas) | ± | G | BP−RP | v_tan (km/s) | RUWE | flag | CMD | astrometry origin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 5374950845654626944 | 169.11478 | -45.87984 | 398.98 | 21.952 | 12.759 | 0.567 | 5 | 80.93 | true | white-dwarf region | all_source_astrometry |
| 418586348743966720 | 8.94873 | 55.70718 | 270.40 | 15.355 | 13.631 | -0.45 | 11 | 29.32 | true | white-dwarf region | all_source_astrometry |
| 5822344738358108672 | 237.68627 | -66.48966 | 206.86 | 9.082 | 13.068 | 0.624 | 7 | 71.63 | true | white-dwarf region | all_source_astrometry |
| 3023900213270475264 | 86.54952 | -3.87522 | 133.55 | 10.138 | 13.336 | 1.220 | 6 | 201.8 | true | white-dwarf region | all_source_astrometry |
| 4050085685654956672 | 271.98092 | -29.96862 | 118.25 | 10.214 | 16.298 | 1.299 | 9 | 48.18 | true | white-dwarf region | all_source_astrometry |
| 6029365357595694464 | 255.30549 | -30.11397 | 112.55 | 9.176 | 14.692 | 1.691 | 9 | 165.9 | true | white-dwarf region | all_source_astrometry |
| 413538250341099648 | 18.10613 | 57.49998 | 112.53 | 8.053 | 13.544 | 1.160 | 5 | 114.7 | true | white-dwarf region | all_source_astrometry |
| 4109332281123825152 | 257.68728 | -25.97121 | 109.08 | 1.449 | 15.558 | 1.593 | 32 | 21.68 | true | white-dwarf region | all_source_astrometry |
| 4062354964185825920 | 270.05375 | -29.18731 | 108.90 | 10.541 | 16.582 | 1.937 | 6 | 101.1 | true | white-dwarf region | all_source_astrometry |
| 4268226078065241600 | 288.06948 | 2.88383 | 108.38 | 1.179 | 10.163 | 2.661 | 82 | 58.19 | true | main sequence | all_source_astrometry |
| 975968340912517248 | 112.69556 | 48.16787 | 105.84 | 4.486 | 15.275 | 1.237 | 58 | 172.2 | true | white-dwarf region | all_source_astrometry |
| 1976916447850972928 | 331.24538 | 50.05867 | 105.30 | 4.910 | 13.886 | 0.970 | 10 | 150.5 | true | white-dwarf region | all_source_astrometry |
| 4062500718197389952 | 270.74977 | -28.36712 | 103.78 | 8.506 | 16.832 | 1.154 | 5 | 39.59 | true | white-dwarf region | all_source_astrometry |
| 274805102963057664 | 62.32021 | 52.08251 | 103.38 | 9.107 | 13.997 | 1.066 | 26 | 74.12 | true | white-dwarf region | all_source_astrometry |
| 4534091975335558144 | 282.10754 | 23.95815 | 100.64 | 6.069 | 16.647 | 1.892 | 7 | 125.1 | true | white-dwarf region | all_source_astrometry |
| 1677568531662982656 | 192.25628 | 66.10974 | 100.62 | 1.293 | 10.990 | 2.652 | 20 | 50.35 | true | main sequence | all_source_astrometry |
