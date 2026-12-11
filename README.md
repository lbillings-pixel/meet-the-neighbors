# Meet the Neighbors

“The known universe, out to 20 parsecs”: an interactive 3D map of the known stars, white dwarfs
and brown dwarfs out to 20 parsecs (65.2 light-years) from the Sun, and their known planets. The
inner 10 parsecs (32.6 light-years) is the vetted map, checked against two censuses; the 10–20 pc
layer comes from one and is drawn faint until the visitor turns it on. It is a visualization, not a discovery
tool: every value comes from a published catalog and carries its provenance, and anything
uncertain (census candidates, objects on the edge of 10 pc, unconfirmed or disputed planets)
is labeled as such in the page.

An optional **10–20 pc layer** (drawn faint, without names, by default; the “Out to 20 pc” button beside Overview, or Filters, turns it on in full) shows the stars, white dwarfs and
brown dwarfs between 10 and 20 pc as context. It comes from one census, Kirkpatrick et al. (2024),
not cross-checked against a second one, and it says so wherever it appears; parallaxes and motions
are updated from Gaia DR4 by the same rule as inside 10 pc, with the census values kept and shown.

The **Orrery** (a button near the top of the card of any system with more than one component or a planet with a known orbit) shows
one system flat and in motion: its stars as seen from Earth, with binary orbits from the Sixth
Catalog of Orbits of Visual Binary Stars where they agree with the census's positions or masses
(`pipeline/binaries.py`), and each star's planets face-on, drawn from the NASA Exoplanet Archive's
orbit sizes and eccentricities, or for candidates it does not list, from the papers' own tables
(`pipeline/curated/planet_orbits.yaml`); where each planet is along its orbit is illustrative.

Made by Lee Billings. The code is under the MIT License and the text and design under CC BY 4.0;
the catalog data keep their providers' terms, which make the page and dataset as a whole
non-commercial (see [License and credits](#license-and-credits)).

The whole app is one self-contained file, `dist/index.html`, with the data built in. It loads
only three.js (pinned, from cdnjs) and two Google Fonts; nothing else leaves the page.

**Data as of 2026-12-11**: 477 objects (456 accepted by the 10 pc census plus 21 census
candidates) in 354 systems, and 148 planets and planet claims (109 confirmed, 9 candidate,
30 disputed). The 10–20 pc layer: 3,015 objects in 2,319 systems.

## What is in the repository

```
app/                     source of the page (template, CSS, JS modules concatenated by the build)
data/neighborhood.json   the generated dataset the page is built from
data/additions.yaml      hand-added objects (empty for now), merged last
data/raw/                dated snapshots of every catalog query (+ .meta.json: URL, query, time, sha256)
pipeline/                the Python pipeline (fetch, merge, derive, validate, build)
pipeline/curated/        hand-curated inputs, each entry cited and dated
pipeline/reports/        human-readable reports written by every run (read these after a refresh)
pipeline/tests/          pytest checks
tests/e2e/check.py       headless-browser check (layouts, console errors, network allow-list)
dist/index.html          the built page
LICENSE                  MIT license for the code (text, design and data: see "License and credits")
```

## Requirements

- [uv](https://docs.astral.sh/uv/) (it installs Python 3.12 and the pinned dependencies:
  astropy, httpx, pyyaml; pytest for tests).
- Network access to the catalog services for a full refresh (not for `--offline`).

```
uv sync
```

## Refreshing the data (from a cold start)

One command re-runs everything and rebuilds the page:

```
uv run python -m pipeline.refresh              # re-fetch all catalogs, rebuild data and dist/
uv run python -m pipeline.refresh --offline    # reuse the snapshots in data/raw/, rebuild
uv run python -m pipeline.refresh --dr4-scan   # also redo the full-sky Gaia DR4 scan (slow, ~40 min)
uv run python -m pipeline.refresh --no-dr4     # census astrometry only, no DR4 and no curated overrides
uv run python -m pipeline.refresh --no-build   # stop after writing data/neighborhood.json
```

What it does, in order:

1. **Fetch** (`pipeline/stage_fetch.py`) dated snapshots into `data/raw/`:
   - the 10 pc census of Reylé et al. (GAVO TAP table `tenpc.main`, accepted + candidates);
   - the Kirkpatrick et al. (2024) 20 pc census (CSV files from the NASA Exoplanet Archive);
   - NASA Exoplanet Archive `pscomppars`, hosts within 10.6 pc, and a separate snapshot to 21 pc for
     the 10–20 pc layer (`--planets-21pc-only` fetches it alone);
   - E. Mamajek's dwarf color/temperature table (bolometric corrections, G−V);
   - Hipparcos (from the Gaia archive): the original catalog for V and B−V, the new reduction
     (van Leeuwen 2007) for positions and parallaxes, cut to stars that could reach V ≤ 6.6 from
     somewhere within 10 pc, and in a snapshot of its own (`hip1_near_shell.csv`) from somewhere
     within 20.5 pc (`pipeline/sources/sky.py: OBS_PC`; the archive times out on a join, so the
     tables come separately and are joined in Python);
   - d3-celestial constellation figures, names and star names, pinned to one commit (BSD-3-Clause;
     the license is kept in `data/raw/constellations/LICENSE.txt` and shown in the page);
   - Gaia DR4: the nearest-stars dynamics table (NSD), `dr3_neighbourhood`, `gaia_source` rows
     for every census Gaia ID, 6″ cones (propagated to J2017.5) for census objects without one,
     bright-star astrometry, exoplanet candidates and the non-single-star tables. About 5 minutes.
2. **Census** (`census.py`): Reylé objects and systems, with every value's reference.
3. **Cross-check** (`kirkpatrick.py`, `crossmatch.py`, `diff.py`) against Kirkpatrick et al.
   (2024) ≤ 10 pc → `pipeline/reports/census_diff.md`. Nothing is resolved automatically.
4. **Gaia DR4** (`dr4.py`) → `pipeline/reports/dr4_changes.md`. A DR4 parallax and motion
   replace the census values only when the DR4 solution is valid, at least as precise, and not
   wildly different (> 5σ and > 5 %); the old values are kept in each object's `history`.
   A DR4 radial velocity comes along only if its error is ≤ 10 km/s and it agrees with the census
   value (≤ 5σ and 2 km/s) or there is none, and is not less precise; disagreements are listed for
   review (the DR4 table has some badly wrong ones, e.g. −1486 km/s for L 788-34).
   Curated overrides (`pipeline/curated/astrometry_overrides.yaml`) are applied last.
5. **New-candidate triage** (`scan.py`) of the cached full-sky DR4 scan (parallax > 95 mas)
   → `pipeline/reports/dr4_new_candidates.md`. **Nothing from it is added automatically.**
6. **Planets** (`planets.py`), with statuses from the archive plus
   `pipeline/curated/planet_status.yaml` → `pipeline/reports/planet_status.md`; Gaia DR4
   companion signals go to a separate layer, off by default.
7. **Additions** from `data/additions.yaml` (validated; a bad entry stops the run).
8. **Derived fields** (`derive.py`): Galactic and ICRS positions, distances with ranges, apparent
   and absolute V (estimated from Gaia G and BP−RP where no V exists, and marked so), naked-eye
   visibility, class group, Teff/mass/radius/luminosity with references, constellation, the
   Sun's brightness and constellation as seen from each system, "on the edge" flags,
   habitable zones.
9. **10–20 pc layer** (`shell.py`) → `pipeline/reports/shell.md`: Kirkpatrick et al. (2024)
   leaves with 50 ≤ parallax < 100 mas, in systems with no member matched to a 10 pc object (and
   none within 3″ of one), so nothing is drawn twice. Every leaf left out is listed with its
   reason (70 have no parallax in the table and are not placed). The same derivations as the 10 pc
   objects (Teff, luminosity, V from Hipparcos or estimated from Gaia; no dwarf-table Teff for
   giants and subgiants, which are listed), the same motion model
   (white-dwarf radial velocities are not used, nor a companion's that disagrees by > 100 km/s),
   and its own checks (Hipparcos parallaxes for bright stars; nothing within 3″ of a 10 pc object).
   Gaia DR4 (`shell_dr4.py`) → `pipeline/reports/shell_dr4.md`: the 10 pc stage's matching and
   adoption rule (`dr4.adopt`), on the layer's own snapshots (`dr3_neighbourhood_shell.csv`,
   `cones_shell.csv`; fetch them alone with `python -m pipeline.stage_fetch --shell-dr4-only`). A DR4
   source already matched to a 10 pc object is never taken. Components whose parallax Kirkpatrick
   copied from an unresolved pair's row (`Gaia EDR3*`) follow that row's adopted DR4 solution.
   Membership stays Kirkpatrick's; a DR4 value across 20 pc marks the object as on the edge, and
   one inside 10 pc is flagged and listed for review.
   Planets (`shell_planets.py`) → `pipeline/reports/shell_planets.md`: the archive's planets matched
   to layer objects by identifier (or to the census's row for an unresolved group, shown with its
   first listed component), statuses as inside 10 pc, the census's own counts compared. Imaged
   planets that the census also lists as members are cross-referenced from
   `pipeline/curated/shell_planet_objects.yaml`; the report lists any it should check.
   Rows that give only a sexagesimal position are read as J2000.0 (`kirkpatrick.py`; this also
   fixed eight 10 pc cross-matches, see the changelog).
10. **Motion** (`motion.py`) → `pipeline/reports/motion.md`: each system's velocity relative to
   the Sun (from the most luminous member with a radial velocity) and its straight-line closest
   approach, with a 16–84 % range from a Monte Carlo over the parallax and radial-velocity errors.
   Where Gaia DR4 needed an acceleration or jerk model, the measured motion includes orbital
   motion: the Hipparcos–Gaia long-baseline proper motion is used if the DR4 table gives one,
   otherwise the spread between DR4's models is added to the uncertainty and the system is marked.
11. **Sky** (`sky.py`, after the layer) → `pipeline/reports/sky.md`: the background stars for "the
   sky from another star" (10 pc census objects are dropped from it, so nothing is drawn twice;
   Hipparcos stars that are points of the 10–20 pc layer stay, keep their Hipparcos V and take the
   layer's position, matched by HIP number, then by direction within 1.5′ and V within 1 mag, then
   by position and distance; the page draws the layer's other points from their members' V),
   constellation figure vertices tied to stars, Hipparcos stars within 10 pc that are not census
   objects (they keep their Earth direction) and within 20 pc by 3σ that are not in the layer
   (they keep their Hipparcos distance; both listed for review, never added), the layer systems too far for the star list (offered no sky view),
   layer points with no V that might be visible from somewhere, and the brightest stars seen from
   three 10 pc systems and from Arcturus, Capella and Castor.
12. **Validation** (`validate.py`) → `pipeline/reports/validation.md`: distances of famous
   neighbors against Kirkpatrick et al. (2024), count reconciliation with the census, id and
   provenance checks, plausible velocities, sky-figure integrity. **A failure stops the build.**
13. **Build** (`build.py`) → `dist/index.html`.

After a refresh, read the eight reports. In particular:

- If the census itself was updated upstream, `validate.py` will fail on the expected totals
  (456 accepted, 21 candidates). Check `census_diff.md`, then update `expect_acc, expect_cand` in `validate.py`.
- `dr4_changes.md` lists DR4 solutions, and DR4 radial velocities, that were *not* adopted ("needs review").
- `motion.md` lists the closest approaches; a surprising one (a star passing within a fraction
  of a parsec soon) usually means a bad input velocity: check it in `dr4_changes.md` first.
- Every planet status in `planet_status.yaml` has an `as_of` date; review the old ones.

### Gaia DR4 notes

- Archive: `https://gea.esac.esa.int/tap-server/tap/sync`. DR4 positions are at epoch
  **J2017.5** (checked on load, not assumed). Anonymous sync queries are capped at 50 000 rows
  and about 2 minutes; anonymous async jobs are aborted after 60 s, and uploaded-table joins
  time out, so the pipeline uses sliced sync queries and per-object cones.
- `unreliable_astrometry` cannot be used on its own: 18 real neighbors have it set.
- If Gaia is unreachable, the pipeline keeps going with census astrometry (`--no-dr4` forces this).

## Adding an object by hand

Edit `data/additions.yaml` (the format is documented at the top of the file). Each entry needs
a name, kind, position with epoch, parallax with error, a citation (bibcode, DOI or arXiv ID)
and the date it was added. Then:

```
uv run python -m pipeline.refresh --offline
```

The entry is validated (required fields, ranges, not a duplicate of a census object within 3″)
and appears in the page flagged "Hand-added", with its citation as the source of every value.

Other curated inputs, all in `pipeline/curated/`:

- `planet_status.yaml`: candidate/disputed planets and their one-line notes, each with
  references and an `as_of` date. An archive planet can only be overridden with `override: true`.
- `astrometry_overrides.yaml`: parallaxes better than both the census and DR4 (currently
  α Cen A/B from Akeson et al. 2021).
- `display_names.yaml`: the names people know systems by (Wolf 359, Luyten 726-8, …) and
  search aliases. Names only; no scientific values.

## Rebuilding the page only

After editing anything in `app/`:

```
uv run python -m pipeline.build
```

The build refuses output that breaks the hosting rules (resources from other hosts, network
APIs, browser dialogs, missing search metadata, size over 16 MiB).

## Tests

```
uv run pytest -q                                                     # pipeline checks
uv run --with playwright==1.66.0 python -m playwright install chromium   # once
uv run --with playwright==1.66.0 python tests/e2e/check.py            # browser check
```

The browser check opens the page at 390, 720 and 1440 px wide in dark and light, exercises
search, deep links, the card, census, filters, tour, the sky view (it must open on the Sun, a
drag must move the sky with the pointer, Escape must return to the card) and the time panel
(slider, Play, closest-approach jumps, back to now). No label may sit under an open panel or
Key. At every size it checks that rings and plane lines are kept only for named systems at the
overview (an unnamed uncertain object shows no dashed ring, and hovering it brings the ring back)
and come back up close; that they fade, at once with reduced motion; that the page stops drawing
once nothing changes; and that the Key fits a short window. On the phone size it also checks
touch: a pinch outside the map must not zoom the whole page (also inside a sandboxed frame), while
panels still scroll, the time slider still drags and a pinch on the map zooms the map. It waits for
fades to end before each screenshot, writes screenshots to `tests/e2e/out/`, and fails on console
errors, horizontal overflow, or any request outside cdnjs and Google Fonts. At every size it also
turns on the 10–20 pc layer (Overview must frame 20 pc, Arcturus's card must say where it comes
from, the sky from Arcturus must open on the Sun without Arcturus in it and with Muphrid
brightest, `#sky-upm-j1051-5052` must not open, a tap on a shell point must select it) and off
again, which must restore the 10 pc Overview exactly.

`tests/stress/` is a throwaway timing build (shell points with the stress panel) used to measure
the layer on a phone before it was built; see the comments in `build_stress.py`.

## Conventions

- Distance = 1/parallax (no prior); the range shown is from ±1σ in parallax.
- Naked-eye: V ≤ 6.0. The Sun's absolute V is 4.81 (Willmer 2018).
- "On the edge": parallax within 2σ of 100 mas, a distance that is only an estimate, or a
  Gaia DR4 value that would put the object on the other side of 10 pc.
- Color is effective temperature (blackbody-like above 2400 K; false color below ~2000 K).
  Size is luminosity on a log scale; hollow markers have no luminosity available.
- Habitable zone: Kopparapu et al. (2014) conservative limits, only for 2600–7200 K hosts
  with a luminosity.
- Positions over time: straight lines at each system's velocity relative to the Sun, ±100 000
  years; a system moves as one. Systems without a radial velocity move only across the sky and
  are drawn faded away from the present. Only today's neighbors are on the map.
- The sky from another star: stars to V 6.5 (`pipeline/sky.py: LIMIT`), seen from the system's
  primary at today's positions; stars whose parallax S/N is below 5 keep their Earth direction
  and brightness; system members closer than 0.01 pc to the observer are not drawn. Offered from
  every system whose primary is within 20.5 pc (all but one of the layer's). Deep link:
  `#sky-<system id>`; `#time` opens the time panel.
- Screen size: below 900 px wide, dots, rings, halos, plane lines and the number of labels scale
  with the sphere's on-screen size (`updateViewScale()` in `app/js/10-scene.js`), so a phone
  shows the desktop picture smaller rather than more crowded; desktop windows are unchanged. The
  page turns off the browser's own page zoom (`touch-action: pan-x pan-y`): the map has its own
  zoom, and a page zoomed by the browser could not be undone from the map. Checked in Chromium
  with pinches; iOS Safari and double-taps are untested.
- At every size, rings (around multiple systems, and the dashed ring of uncertain objects) and
  lines to the plane are drawn only for systems that are named (or would be, with names off),
  selected, hovered or highlighted, for census candidates while that filter shows them, and for
  systems near the camera (`applyDeco()` in `app/js/10-scene.js`). "Near" grows with the camera's
  distance from the Sun (`decoReach()`): at Overview it stops just short of the sphere, so zooming
  in brings them back for the front of the sphere first. Changes fade over 0.3 s (at once with
  reduced motion), and the page stops drawing once a fade ends. Uncertain objects' names end in
  "?" wherever they are shown. Labels are never placed under an open panel or Key, so the label
  cap counts only names you can see. The Key never runs taller than the map; its text scrolls.
- Members of a system within 60″ of its primary are drawn at the primary's position (their
  true separations are far too small to show) and fan out when you zoom in; wider companions
  (such as Proxima Centauri) are drawn at their own positions.

## Extending

- **Sky over time**: the sky view uses today's positions; `xyzAt()` in `app/js/10-scene.js` gives
  any neighbor's position at another time, but the background stars would need their proper
  motions too (they are in the Hipparcos snapshots, not yet in the page data).
- **10–20 pc layer, next steps**: candidate and disputed planet claims from the literature for its
  stars (only the archive's controversial flag is used there now), and a second census to cross-check against.
  The layer lives in `pipeline/shell.py` and `app/js/47-shell.js`; it is kept out of the 10 pc
  map's per-object loops (`nodes`, `clusters`), which is what keeps a phone at 60 fps.

## License and credits

Made by Lee Billings.

- **Code** (`pipeline/`, `app/`, `tests/`): MIT License, in `LICENSE`.
- **Text and design** (the page's writing, layout and visual encodings, and this documentation):
  CC BY 4.0, https://creativecommons.org/licenses/by/4.0/; credit "Lee Billings, Meet the Neighbors".
- **Data**: not relicensed. Every catalog value keeps its provider's terms:

| Source | Terms | Credit asked for |
|---|---|---|
| Gaia DR4 (ESA) | CC BY-NC 3.0 IGO | "ESA, Gaia DPAC" |
| Hipparcos (ESA 1997; van Leeuwen 2007) | CC BY-NC 3.0 IGO | "ESA"; cite ESA SP-1200 |
| 10 pc sample, Reylé et al. (Zenodo, doi:10.5281/zenodo.7669746) | CC BY 4.0 | cite Reylé et al. 2021 |
| Kirkpatrick et al. 2024 (NASA Exoplanet Archive contributed data) | the archive states no license; its census page asks users to cite the article and acknowledge the NASA Exoplanet Archive. The article (ApJS 271, 55) is CC BY 4.0: "Original content from this work may be used under the terms of the Creative Commons Attribution 4.0 licence." | cite Kirkpatrick et al. 2024; acknowledge the NASA Exoplanet Archive |
| NASA Exoplanet Archive | no license stated; acknowledgement requested | the archive's standard acknowledgement; cite Christiansen et al. 2025 |
| Mamajek dwarf color/temperature table | no license stated; citation requested | cite Pecaut & Mamajek 2013 |
| Sixth Catalog of Orbits of Visual Binary Stars (USNO) | no license stated; the Washington Double Star Catalog asks for the acknowledgement "This research has made use of the Washington Double Star Catalog maintained at the U.S. Naval Observatory." | that acknowledgement; cite each orbit's own reference (given in the page) |
| d3-celestial (Olaf Frohn) | BSD-3-Clause | license kept in `data/raw/constellations/LICENSE.txt` and shown in the page |

ESA distributes the Gaia and Hipparcos data under CC BY-NC 3.0 IGO
(https://www.cosmos.esa.int/web/gaia-users/license, https://www.cosmos.esa.int/web/hipparcos/catalogues).
The built page (`dist/index.html`) and the dataset (`data/neighborhood.json`) contain values
from both, so as a whole they can be reused for non-commercial purposes, with credit to this
project and to the sources. ESA's terms (https://www.cosmos.esa.int/web/esdc/terms-and-conditions)
require a request for authorization before any commercial use, including use that directly or
indirectly generates a financial gain. The snapshots in `data/raw/` are unmodified third-party
files under their providers' terms.

The public repository includes the snapshots whose providers' terms allow sharing them: Gaia DR4
and Hipparcos (CC BY-NC 3.0 IGO), the 10 pc sample (CC BY 4.0), Kirkpatrick et al. 2024 (the article is
CC BY 4.0) and d3-celestial (BSD-3-Clause). The NASA Exoplanet Archive, Sixth Orbit Catalog and Mamajek
snapshots, whose providers state no license, are left out; their `.meta.json` records (URL, query,
date, SHA-256) are kept. Fetch them before an offline refresh:

```
uv run --no-sync python -m pipeline.stage_fetch --not-redistributed
uv run --no-sync python -m pipeline.refresh --offline
```

A fresh fetch can differ from the snapshot the page was built from (the archive and the catalog are
updated); `data/neighborhood.json` is the dataset the page uses.

The page loads three.js from cdnjs and two fonts from Google Fonts at run time; neither is bundled.

## Sources

- Reylé C. et al. 2021, A&A 650, A201: the 10 parsec sample in the Gaia era (version 2, 2023;
  doi:10.5281/zenodo.7669746).
- Kirkpatrick J. D. et al. 2024, ApJS 271, 55: the full-sky 20 pc census.
- Gaia Collaboration, Gaia Data Release 4 (2026); Gaia Collaboration, Kervella P. et al.,
  "High-accuracy dynamics of the nearest stars" (arXiv:2612.03619).
- NASA Exoplanet Archive, Planetary Systems Composite Parameters, doi:10.26133/NEA13;
  Christiansen J. L. et al. 2025, PSJ 6, 186 (the archive's paper, doi:10.3847/PSJ/ade3c2).
- Pecaut M. J. & Mamajek E. E. 2013, ApJS 208, 9 (table version 2022.04.16).
- ESA 1997, The Hipparcos and Tycho Catalogues (ESA SP-1200); van Leeuwen F. 2007, A&A 474, 653
  (the new Hipparcos reduction).
- Frohn O., d3-celestial (BSD-3-Clause): constellation figures, names and star names.
- Kopparapu R. K. et al. 2014, ApJL 787, L29; Willmer C. N. A. 2018, ApJS 236, 47;
  Schönrich R., Binney J. & Dehnen W. 2010, MNRAS 403, 1829.

Please cite these catalogs for any scientific use. This project adds no measurements.
