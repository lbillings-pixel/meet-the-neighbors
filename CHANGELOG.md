# Changelog

## 1.4.1 (2026-12-13)

### Fixed
- Play under Time stood still on displays refreshing at 144 Hz or more, and crept at 120 Hz:
  each frame's step was rounded to the nearest 100 years before it was added, and at those rates
  a step is under 50 years. At 75–100 Hz the same rounding made playback run up to 1.7 times too
  fast. Play now keeps its own unrounded clock and advances 6,000 years a second at any refresh
  rate. The slider was not affected. The browser check now plays time on a simulated 240 Hz display.

## 1.4.0 (2026-12-11)

### Added
- The Orrery: a button on a system's card (near the top) opens a flat, animated view of that
  system in place of the map. The button appears for systems with more than one component or a
  planet with a known orbit size. Back to the map or Escape returns to the card. Two levels:
  - **Stars:** as seen from Earth (north up, east left), to scale in au, each at its measured
    position. 27 pairs follow published orbits from the Sixth Catalog of Orbits of Visual Binary
    Stars (USNO, a new source) for the date shown, α Cen A and B and Sirius A and B among them.
    Census members that are also planets (GJ 504 b is the census's e Vir Ab) appear only as planets.
  - **Planets:** one star's planets, face-on, drawn from their semi-major axes and eccentricities and
    turned by the argument of periastron where given. Their speeds are real relative to each other;
    where each planet sits along its orbit is illustrative. Candidate orbits are dashed, disputed
    ones dotted. Planets with no period (imaged ones such as GJ 504 b, and α Cen A's candidate S1)
    show their separation as a dotted circle.
  - Selecting a planet gives:
    - status and mass (minimum, true or estimated);
    - radius and density where measured;
    - period, orbit size, eccentricity (or its limit), inclination and argument of periastron;
    - a reference for each.
  - Controls: Play/Pause, Slower and Faster, zoom, and Fit.
  - Deep links: `#orrery-<system>` and `#orrery-<system>/<star>`.
  - With reduced motion it opens paused, and the map draws nothing while it is open.
- Binary orbits from the catalog are kept only if all of these hold:
  - grade 1–4, with complete elements;
  - both components are separate census objects;
  - the orbit agrees with the census, which can mean either of two things:
    - its predicted position matches the census positions, with Kepler's law agreeing with the
      census masses where both are known;
    - or, where the census gives the two stars one position (or none), Kepler's law agrees with
      the masses alone;
  - the pipeline's computation of the orbit reproduces the catalog's own 2025–2029 ephemeris
    (all kept orbits do, to 0.32° or better).

  Grade 1–2 orbits of named components whose masses fit are kept even when the census positions
  miss them (Sirius); the card says so. Pairs the census and the catalog label the other way
  round (36 Oph, γ CrA, HD 158614, p Eri) are left out. All 122 left-out orbits are listed in
  `pipeline/reports/binary_orbits.md` with the reason. Among them:
  - van de Kamp's grade-9 astrometric orbits for Barnard's Star;
  - Procyon (grade 3, its position angle 158° from the census's);
  - the catalog's Proxima orbit (grade 5), whose 188.62′ semi-major axis would need about
    11 solar masses.
- Proxima's orbit from Kervella, Thévenin & Lovis (2017, Table 3) is given in its details but not
  drawn: its angles do not reproduce Proxima's measured position in this view's frame.
- Planet data: argument of periastron, inclination, and uncertainties for eccentricity and radius,
  from both NASA Exoplanet Archive snapshots (refetched; no existing value changed). A radius counts
  as measured only for a transiting planet (the archive's transit flag) with a published value; the
  system cards now use the same rule.
- `python -m pipeline.stage_fetch --orb6-only` fetches the orbit catalog (and the full fetch does too).
- Orbits for nine candidate and disputed planets the archive does not list, read from the papers'
  own tables (new file `pipeline/curated/planet_orbits.yaml`; each value checked against the
  paper's text): τ Cet e (Feng et al. 2017), LTT 1445 A d (Lavie et al. 2023), GJ 411 d (Hurt et
  al. 2022), HD 20794 c (Pepe et al. 2011), GJ 9066 b (Feng et al. 2020), HD 102365 A b (Tinney et
  al. 2011), GJ 832 c (Wittenmyer et al. 2014), Proxima c (Damasso et al. 2020) and GJ 22 B's
  possible companion (Docobo et al. 2008, a model rather than a detection). Each orbit is shown
  with a note saying where it comes from and anything the paper qualifies: a circular fit, an
  eccentricity assumed rather than measured, or intervals that are not standard errors. α Cen A's
  S1 gets its projected separation (about 2 au, Beichman et al. 2025); its orbit is unknown.
- GJ 832 c is now marked disputed: Gorrini et al. (2022) find its signal is better explained by
  the star's activity.
- A row of buttons near the top of every system card: **Orrery**, **See its sky** (it was further
  down the card) and **Closest pass**, which plays the system's motion to its closest approach to
  the Sun.
- While the map shows another time, a bar at the top says so (“Stars as they will be 9,700 years
  from now”) with a **Back to now** button. The bar is larger and outlined, and it pulses briefly
  when it appears. A Closest pass button turns into Back to now while its motion is shown.
- Tour: stop 1 introduces the Orrery and See its sky with the card's own buttons, stop 2 uses
  Closest pass and points out the bar and Back to now, the Sirius stop opens Sirius A and B's
  orbit, and Crowded systems has an Orrery link for each system. Leaving the sky or the Orrery
  (Back, or Escape) returns to the same tour stop, and moving to another stop returns to the present.

### Fixed
- “Show it” (tour stop 2) and the closest-approach buttons jumped straight to the approach date, so
  Barnard's Star appeared at its new place with only its motion trail drawn. They now play the
  motion over a few seconds, once the camera has arrived.
- Nine planets with no semi-major axis in the archive (GJ 367 c and d, AU Mic d and e, and five
  more) now get one from their period and the star's mass, and their cards say so (“≈ … AU, from
  its period and the star's mass”) rather than “unknown”.
- Planet periods and semi-major axes keep more decimal places in the page data (8 and 7), so
  small uncertainties no longer round to 0 (55 Cnc e's period is known to about a millionth of a day).

## 1.3.4 (2026-12-11)

### Changed
- The page now presents itself as a map out to 20 parsecs. Subtitle: “The known universe, out to
  20 parsecs”. About's opening, the citation title, the page description, the map's screen-reader
  label and the README say so too, and that the inner 10 pc is checked against two censuses while
  the 10–20 pc layer comes from one. The census panel and the footer counts now say they cover the
  inner 10 pc and give the layer's counts beside them.
- While the 10–20 pc layer is off, it is now drawn as a faint backdrop: its points at a fifth of their
  strength, and those of systems with a naked-eye star at full strength. They have no names, can't be
  tapped, and follow the filters; the Key explains them. Overview still frames 10 pc. Turned on, the
  layer is as before. The extra points cost nothing measurable (the 1.2.0 phone stress test).

### Added
- An “Out to 20 pc” button beside Overview turns the 10–20 pc layer on and off. It is the same
  switch as Filters → Beyond 10 pc, and shows as pressed while the layer is on.
- An eighth tour stop, “Out to 20 parsecs”, turns the layer on and frames the whole 20 pc. It gives
  the layer's counts, its naked-eye systems (“at least”, since seven of them have no V in the census)
  and planets, and how it differs from the inner 10 pc. The layer stays on after the tour.

### Fixed
- Eleven planet masses that the NASA Exoplanet Archive estimates from the planet's radius (its
  “M-R relationship”, e.g. LHS 475 b, HD 101581 b and c, GJ 238 b) were shown as plain “mass”, like
  a measurement. They now read “≈ … M⊕, estimated from its radius, not measured”.

## 1.3.3 (2026-12-11)

### Changed
- Dark by default on every device. Until now the page followed the device's (or the Claude app's)
  light/dark setting, so most desktops showed it light. A light/dark switch (sun or moon icon) now
  sits at the right end of the header, or at the end of the search row on phones. The choice is
  remembered where the browser allows storage; otherwise each visit opens dark. The sky view stays
  night either way.

## 1.3.2 (2026-12-11)

### Changed
- US spelling throughout: the page (e.g. “toward the Galactic center”, color, neighbor, catalog,
  license, labeled, gray, artifact), the data's notes, the reports, the docs and code comments.
  The About section's anchor is now `#license`. Names from outside sources keep their spelling: the
  Gaia table `dr3_neighbourhood`, the Gaia solution type `JerkColour`, the title *The Hipparcos and
  Tycho Catalogues*, URLs, and the raw snapshots.

### Fixed
- About no longer says the 20 pc neighborhood is “not included yet” (the 10–20 pc layer has been in
  since 1.2.0).

## 1.3.1 (2026-12-11)

### Added
- Caveats for the layer's Gaia DR4 disagreements, told only under a card's Sources (collapsed) and in
  About, nothing on the map or the card's face. Where DR4 differs from Kirkpatrick et al. by more than
  the rule allows (over 5σ and 5 % in parallax, over 5σ and 2 km/s in radial velocity), the census
  value is still kept. The card now gives both values, the size of the gap, the distance DR4 would
  imply (and whether that is beyond 20 pc), and that neither has been checked further. The Sources
  heading adds “and where Gaia DR4 disagrees”. 12 objects:
  - parallax: BD−17 3088 and 2MASS J16334908−6808480;
  - parallax of a pair's row that the members copy (until now not shown on their cards): HD 10307 AB
    (+25.9 %), HD 184467 AB, and G 179-20 AB and BD+82 733 AB, which DR4 would put beyond 20 pc
    (both members of each);
  - radial velocity: β Pic and G 82-33.
- Layer cards now give a DR4 radial velocity that was not adopted for another reason (error over
  10 km/s), as 10 pc cards already did (27 objects).

## 1.3.0 (2026-12-11)

### Changed
- The 10–20 pc layer now takes parallaxes, proper motions and positions from Gaia DR4 by the same
  rule as the 10 pc map: a DR4 solution replaces the census value only when it is valid, at least
  as precise, and not more than 5σ and 5 % away; a DR4 radial velocity comes with it only if its
  error is at most 10 km/s and it agrees with the census value or there is none. Kirkpatrick et
  al.'s values are kept, and every card gives both under Sources, or says why DR4 was not used.
  - 1,799 objects take their own DR4 solution. 211 more, whose parallax the census copied from
    an unresolved pair's row (“Gaia EDR3*”), follow that row's DR4 solution, and their cards say
    so. 161 keep the census value (two disagree by more than 5σ and 5 % and are listed for review:
    BD−17 3088 and 2MASS J16334908−6808480); 1,055 have no DR4 solution (stars too bright for
    Gaia's standard processing, such as Arcturus, unresolved companions and faint brown dwarfs).
    A DR4 source already matched to a 10 pc object is never taken.
  - Adopted DR4 parallaxes are larger than the census's Gaia EDR3 ones by a median 0.025 mas,
    as expected from EDR3's parallax zero point, which DR4's published bias correction removes.
  - 1,295 objects take a DR4 radial velocity: 1,463 systems now have full 3D motion (was 1,321),
    and 157 come inside 10 pc within ±100,000 years (was 142). The 15 new ones all pass
    between 4.7 and 10 pc. Seven new white-dwarf radial velocities are dropped by the existing rule.
  - Membership of the layer is unchanged (Kirkpatrick et al.'s 50–100 mas). Five objects whose
    adopted DR4 parallax puts them beyond 20 pc are drawn where DR4 places them, marked as on the
    edge of 20 pc, and their cards explain it; so is any object whose DR4 value, adopted or not,
    is on the other side of 20 pc. 101 objects are on the edge now (was 107). None moves inside 10 pc.
  - Gaia DR4 acceleration solutions now feed the layer's motion as they do inside 10 pc (none of
    its velocity stars has one in this release).
- The layer's Filters label, Key row and About paragraph say where its values come from.

### Added
- Planets for the 10–20 pc layer from the NASA Exoplanet Archive (Planetary Systems Composite
  Parameters, hosts within 21 pc, in a snapshot of its own so the 10 pc map's planets do not
  change): 192 planets (188 confirmed, 4 flagged controversial by the archive and shown as
  disputed) around 116 stars in 115 systems. Cards show them as the 10 pc map does, with orbit
  schematics and habitable zones; search finds them; the planet filters now include the layer
  (it hid the whole layer before).
  - Hosts are matched by identifier only (Gaia, HIP, HD, GJ, name), and only where it picks out one
    object. Where the archive's host is a row the census keeps for an unresolved pair (γ Cep AB,
    GJ 676 A), the planet is shown with the pair's first listed component and its note says the
    census does not say which component it orbits. 33 archive planets have no host in the layer and
    are listed in `pipeline/reports/shell_planets.md` (mostly hosts beyond 20 pc by the census's
    parallax, or not in the census).
  - Four directly imaged planets are also members in the census (Ross 458 c, GJ 504 b, HN Peg b,
    WD 0806−661 b). Both entries stay, and each says it is the same object as the other; the
    evidence for each is in `pipeline/curated/shell_planet_objects.yaml`.
  - Where the census's own planet count differs from the archive's (39 systems, mostly planets
    found since), the card gives both.
- The sky from another star is offered from the 10–20 pc layer too: from every system whose
  primary is within 20.5 pc (all but UPM J1051−5052, which Gaia DR4 places at 25 pc; its card says
  why). The background list is cut for observers out to 20.5 pc (17,275 Hipparcos stars, was
  11,857; the page grows by about 260 KB). It holds Hipparcos stars only: from the layer's
  systems, up to about 160 fainter stars just beyond 20 pc that Hipparcos did not observe could
  appear brighter than V 6.5 (by Gaia DR3 G, 30–50 mas, measured 2026-12-11), and are not drawn;
  the sky card and About say so.
  - Each star has one place: the 719 Hipparcos stars that are the layer's 709 points keep their
    Hipparcos V but stand where the layer puts them, and the page does not draw those points again.
    The layer's other points are drawn from their members' V; members with none are not drawn
    (565 of 2,404 points; five of them might be visible from somewhere, and are listed in the
    report). Tooltips mark the layer's stars.
  - Seen from Arcturus, Muphrid (η Boo, about 1 pc away) is the brightest star, at V −2.6.
  - From the 10 pc map, the skies change a little: layer stars now stand at the layer's distances
    (a few tenths of a magnitude for some), and 13 of 354 systems see one or two more faint stars
    (V 4.9–6.4) that only the layer has. Constellation figures are unchanged.
  - Hipparcos stars inside 20 pc by 3σ that the layer does not have are listed in
    `pipeline/reports/sky.md` and keep their Hipparcos distances.
- Planet cards (both maps) name the reference for a planet's mass, and say when the archive
  gives no uncertainty for it. Six layer planets have archive masses of over 1,000 Earth masses
  with no uncertainty, from Kiefer et al. (2021) (HD 40307 b, c, d and HD 7924 b, c, d); they are
  shown as the archive gives them.

### Fixed
- The layer's planet counts from the census missed planets the census counts on the row for an
  unresolved group rather than on a component (eight groups, γ Cep AB among them).
- “Chamaeleon” was spelled “Chamaleon” (as astropy's constellation lookup spells it), on four
  10 pc objects and in the layer.
- A census system name with a trailing space (e Vir) was shown again as an alias of itself.
- The layer's visual magnitudes: 197 more objects take a Hipparcos V instead of one estimated from
  Gaia G and BP−RP, now that the Hipparcos snapshot reaches the fainter stars of the layer.

## 1.2.0 (2026-12-11)

### Added
- A 10–20 pc layer, off by default (Filters → Beyond 10 pc): 3,015 objects in 2,319 systems from
  Kirkpatrick et al. (2024), at parallaxes of 50 to 100 mas, in systems with no member in the
  10 pc map. It is context, not part of the vetted map: its values are that one census's, not
  cross-checked and not updated from Gaia DR4, and every card, tooltip and the About panel say so.
  - Drawn as small dim points (members within 60″ share one), colored and sized like the 10 pc
    map's stars: by the main member's temperature and luminosity, or by its class's typical
    color and median size where those are unknown (gray with no class either). Only the selected system gets rings
    and a line to the plane. Selected and hovered systems are always named; naked-eye systems,
    systems near the camera, and every shown system once a filter leaves 300 or fewer, are named
    where the 10 pc map's label cap leaves room (10 pc names come first).
  - Objects whose parallax is within 2σ of 50 mas are marked as on the edge of 20 pc (107), with
    a dashed ring when selected and “?” after the name. The 70 census entries with no measured
    parallax are left out, not placed at an estimated distance; every left-out entry is listed in
    `pipeline/reports/shell.md` with its reason.
  - With the layer on, Overview frames all of 20 pc; turning it off returns to the 10 pc view.
  - Cards give distance, position, motion, the closest approach (142 systems come inside 10 pc
    within ±100,000 years), the Sun as seen from there, components and their sources, and
    Kirkpatrick's own planet counts, labeled as such. There is no sky view from them yet, and
    the card says why.
  - Search finds them by name, Bayer or catalog designation, or identifier, and turns the
    layer on. 10 pc results come first unless the name typed is exact. The time panel counts them, and lists their closest approaches, while it is on.
  - The class, naked-eye and multiplicity filters apply to the layer too. “Systems with any planet” uses
    Kirkpatrick's counts; “Systems with a confirmed planet” hides the layer, since those counts are not vetted
    against the NASA Exoplanet Archive's statuses.
  - Values follow the 10 pc map's derivations, with three rules for this sample. Giants and
    subgiants (luminosity class I to IV; 16 of them, Arcturus, Pollux and Capella among them)
    get no temperature or luminosity estimate, because the table those estimates come from is
    for dwarfs: it gave 5270 K for Arcturus. Their cards say so. A white dwarf is not made the
    primary just because it is the only member with photometry beside an unresolved pair of
    stars (CM Draconis). Where Hipparcos measured several components together, the card gives
    that combined V (Capella, V = 0.08).

### Changed
- Kirkpatrick et al. (2024) rows that give only a sexagesimal position (121 rows, β Cas among
  them) are now read, as J2000.0. They were skipped before, which left eight 10 pc objects
  without their cross-check match: GJ 570 B and C (HD 131976 Aa, Ab), Scholz's Star A and B
  (WISE J0720−0846 A, B), ξ UMa Aa and Ab, CWISE J1810−1010 and WISEP J2134−7137. They now
  match (463 matched, was 455), and two temperatures that were estimated from the spectral type
  now come from Kirkpatrick et al.: Scholz's Star B 1183 ± 88 K (was about 1160 K) and
  WISEP J2134−7137 481 ± 88 K (was about 560 K).
- Zooming out now stops at 120 (was 90), so a phone can frame 20 pc.

## 1.1.4 (2026-12-11)

### Changed
- Rings and lines to the plane follow one rule at every screen size (1.1.3 applied it to phones
  only): at Overview only named, selected, hovered or highlighted systems keep them, and systems
  near the camera get them back as you zoom in. With names turned off, the systems that would be
  named keep theirs. On a desktop window, 42 of the 354 systems keep them at Overview (all 354
  before).
- The dashed ring around uncertain objects follows the same rule, so at Overview an unnamed
  uncertain object now looks like a confirmed one. Its name, wherever it is shown, still ends in
  “?”, and its card still says why it is uncertain. Census candidates keep their rings and lines
  while the Census candidates filter shows them.
- Zooming in brings rings and lines back sooner. How near a system must be now grows with the
  camera's distance from the Sun, stopping just short of the sphere at Overview, instead of a
  fixed 3 to 6 pc. On a 390 px phone (Overview at 46 pc) they start coming back at about 35 pc,
  where 1.1.3 waited until about 16 pc; at 23 pc, 28 systems have them (22 at half strength or
  more; 10 in 1.1.3) and at 14 pc, 46 (36; 15 in 1.1.3).
- Rings and lines fade in and out over 0.3 s instead of switching at once (at once with reduced
  motion). The page still stops drawing once nothing changes.
- The Key explains the rule at every size.

### Fixed
- In a short window the Key could run off the top of the map and over the Overview button (at
  1440 × 560 its top was 7 px below the top of the map). It now stops below that button, and
  its text scrolls.
- Moving the mouse off the map now ends a hover at once: the hovered star's name stayed until
  the next change, and with this release its ring and line would have stayed too.

## 1.1.3 (2026-12-10)

### Changed
- Phones: multiple-system rings and lines to the plane are drawn only for named, selected,
  hovered or highlighted systems, and fade in for any system within 3 to 6 pc of the camera as
  you zoom in. This applies where the sphere is drawn small (view scale below 0.75: a phone is
  about 0.53); a 720 px window (about 0.92) and desktop windows keep them for every system. The
  dashed ring for uncertain objects is always drawn. With names turned off, the systems that
  would have been named keep their rings and lines, so the lines filter still has something to
  switch. On those screens the Key says so.
- Labels are no longer placed under an open panel, card or Key, where they were hidden but still
  counted toward the label cap. On a phone with a card open, the α Centauri view now shows 7
  names above the sheet (4 before) and the closest-approach view 9 (4 before). On larger screens
  names change only while a panel is open; the overviews are unchanged.

### Fixed
- While time played, the dots at the foot of each plane line were rebuilt on every frame
  without freeing the old ones.

## 1.1.2 (2026-12-10)

### Fixed
- Phones: the view could get stuck zoomed in. A pinch on the header, a button, a panel or the
  footer zoomed the whole page, and pinching the map could not undo it, because the map handles
  its own pinches; Overview reset only the map. The page now turns off the browser's own page
  zoom (`touch-action: pan-x pan-y`); the map's own zoom is unchanged. Reproduced and checked in
  Chromium with pinches, as a page and inside a sandboxed frame as on claude.ai; not yet checked
  in iOS Safari, nor with double-taps. The browser check now tests it, and that panels still
  scroll, the time slider still drags and a pinch on the map still zooms the map.

### Changed
- Narrow screens (below 900 px): the 10 pc sphere is drawn at about half its desktop size on a
  phone, so desktop-sized markers made it about four times as crowded. Dots, their rings and
  halos, the plane lines and the number of labels now follow the sphere's on-screen size (the
  dots at every zoom, not only the overview), and map labels are a little smaller below 600 px
  (not in the sky view). The dashed ring for uncertain objects and the
  hollow marker keep minimum sizes, the selection ring stays prominent, and the Key's size
  samples match the dots. Desktop windows are unchanged (checked by the browser test).

## 1.1.1 (2026-12-10)

- Credits and license. The page says it was made by Lee Billings (footer and About panel), and
  the suggested citation names the author. Code: MIT License (`LICENSE`). Text and design:
  CC BY 4.0. Catalog data are not relicensed; ESA distributes the Gaia and Hipparcos data
  under CC BY-NC 3.0 IGO, so the page and dataset as a whole are for non-commercial reuse, with
  credit (README, "License and credits").
- Sources: the NASA Exoplanet Archive's own paper (Christiansen et al. 2025, PSJ 6, 186), which
  the archive asks users to cite.

## 1.1.0 (2026-12-10)

### New
- **The sky from another star.** Every system card (and the first tour stop) has "See the sky
  from here": a full-screen planetarium view from that system's primary, opening on our Sun
  (circled). 11 857 Hipparcos stars that could reach V 6.5 from somewhere within 10 pc, each
  moved to where it would appear, plus the census neighbors themselves, with brightnesses from
  the inverse-square law. Constellation figures (d3-celestial) are drawn between the same stars,
  so they distort; Earth's figures can be overlaid for comparison. The card states the Sun's
  brightness and constellation, the brightest stars, the biggest shift, and which companions
  are too close to place. Drag to look around, scroll or pinch to zoom; search moves the
  observer. Deep link `#sky-<system>`.
- **Positions over time.** A Time panel with a ±100 000-year slider and Play: each system moves
  in a straight line at its measured velocity, with tracks from today; the nearest system and
  the count inside 10 pc update live. A list of the closest approaches to the Sun (with 16–84 %
  ranges) jumps to each one; every system card gives its closest approach. Deep link `#time`.
- Tour: stop 1 opens the sky from α Centauri; stop 2 shows Barnard's Star's approach.

### Data
- Hipparcos (ESA 1997; van Leeuwen 2007) and d3-celestial (pinned commit) snapshots added.
- System velocities and closest approaches (`motion.md`): 274 systems with full 3D motion,
  80 with sky motion only. α Centauri passes 0.96 pc from the Sun in about 27 800 years and
  Ross 248 0.93 pc in about 36 300 years, in line with published estimates.
- Gaia DR4 radial velocities are no longer taken along with DR4 astrometry unconditionally:
  11 that disagree with the census or are too uncertain are now listed for review and not used
  (among them L 788-34, −1486 km/s in DR4 vs −1.97 km/s in the census, which 1.0 displayed).
  Where both agree, the more precise value is kept.
- For 115 systems Gaia DR4 needed an acceleration or jerk model; their motion over time uses the
  long-baseline Hipparcos–Gaia proper motion where available, otherwise a wider uncertainty, and
  they are marked.

### Fixed
- Map labels no longer slide under the Overview button, the time chip or the Key button.

## 1.0.0 (2026-12-10)

First release of **Meet the Neighbors**.

### Data (as of 2026-12-10)
- 477 objects in 354 systems: the 456 accepted objects and 21 candidates of the 10 pc census
  (Reylé et al., version 2), cross-checked object by object against Kirkpatrick et al. (2024);
  23 Kirkpatrick-only objects and 18 Reylé-only objects are listed in `census_diff.md`, not merged.
- Gaia DR4 (released 2026-12-02): 360 census objects matched, 326 parallaxes and motions updated
  (mostly from the nearest-stars dynamics table), 34 kept at census values with the reason
  recorded, 117 with no DR4 match (71 of them T, Y or untyped brown dwarfs; the rest mostly
  M dwarfs and bright stars).
- α Cen A/B parallax from Akeson et al. (2021), replacing the census value (curated override).
- 148 planets and planet claims: 109 confirmed (NASA Exoplanet Archive), 9 candidates and
  30 disputed, each unconfirmed one with a note and references; Proxima Cen c, the α Cen A
  "S1" candidate and the 2018 Barnard's Star b claim are not presented as settled.
- Gaia DR4 companion signals for 10 pc hosts (exoplanet candidates, NSS orbits and
  accelerations) as a separate layer, off by default.
- Full-sky DR4 scan for parallax > 100 mas sources missing from the census: 0 tier-A and
  16 tier-B candidates for review in `dr4_new_candidates.md`; none added.

### App
- 3D map centered on the Sun: 10 pc sphere, distance rings (ly or pc), lines to the Galactic
  plane (or the celestial equator), directions to the Galactic center and of the Sun's motion.
- Temperature color, luminosity size, markers for multiple systems, uncertain objects and
  unknown luminosity; labels de-cluttered; close components fan out on zoom.
- Orbit, pan and zoom by mouse, touch and keyboard; fly-to; search by name or catalog ID;
  `#name` deep links.
- System card: distance and light-travel time, the Sun as seen from there, components with
  sourced physical values, planets with status, a to-scale orbit schematic with the habitable
  zone, and full provenance.
- Census panel with live counts and a list of all systems; filters; a seven-stop tour whose
  numbers are all read from the data; light and dark themes; reduced-motion support.
