"""Background sky for 'the sky from another star': Hipparcos bright stars, plus constellation
figures and star names from d3-celestial (BSD-3-Clause, pinned to one commit).

Hipparcos comes from the Gaia archive's copies of the original catalog (ESA 1997, for V and
B-V) and the new reduction (van Leeuwen 2007, for positions and parallaxes). The archive times
out on a join, so the tables are fetched separately and joined here.

Selection: every star that is V <= 7.0 from Earth, plus every fainter star that could reach
V <= 6.6 seen from some point within OBS_PC of the Sun (taking its parallax 3 sigma closer). OBS_PC was
10 pc until the sky view was offered from the 10-20 pc layer; the wider cut is a snapshot of its own
(hip1_near_shell.csv), so the 10 pc one is unchanged."""
from __future__ import annotations

import json
from pathlib import Path

from ..fetch import GAIA_TAP, RAW, http_get, load_csv, tap_sync, write_snapshot

HIP_DIR = RAW / "hipparcos"
HIP_BRIGHT = HIP_DIR / "hip1_bright.csv"      # original catalog, V <= 7
HIP_NEAR = HIP_DIR / "hip1_near.csv"          # original catalog, fainter but near enough to matter
HIP2_BRIGHT = HIP_DIR / "hip2_bright.csv"     # new reduction, Hp <= 7.3
HIP2_NEAR = HIP_DIR / "hip2_near.csv"         # new reduction, plx >= 8 mas
HIP_NEAR_SHELL = HIP_DIR / "hip1_near_shell.csv"   # original catalog, fainter, near enough to matter from OBS_PC
OBS_PC = 20.5   # observers (system primaries) are within this distance of the Sun; sky.py checks it

D3C_COMMIT = "7e720a3de062059d4c5400a379146a601d9010e0"   # ofrohn/d3-celestial master, 2024-08-12
D3C_BASE = f"https://raw.githubusercontent.com/ofrohn/d3-celestial/{D3C_COMMIT}"
D3C_DIR = RAW / "constellations"
D3C_FILES = {"lines": "data/constellations.lines.json", "names": "data/constellations.json",
             "starnames": "data/starnames.json", "license": "LICENSE"}

_H1_COLS = "hip, vmag, b_v, e_b_v, ra, de, plx, e_plx"
_H2_COLS = "hip, ra, dec, plx, e_plx, b_v, e_b_v, hp_mag"
QUERIES = {
    HIP_BRIGHT: f"SELECT {_H1_COLS} FROM public.hipparcos WHERE vmag <= 7.0",
    # fainter stars that could reach V <= 6.6 from somewhere within 10 pc: V + 5 log10(1 - 10/d) <= 6.6,
    # with d from parallax + 3 sigma; anything that could come within ~0.5 pc is kept regardless
    HIP_NEAR: (f"SELECT {_H1_COLS} FROM public.hipparcos WHERE vmag > 7.0 AND plx > 0 AND "
               "(plx + 3*e_plx >= 95 OR vmag + 5*LOG10(1 - 0.01*(plx + 3*e_plx)) <= 6.6)"),
    HIP2_BRIGHT: f"SELECT {_H2_COLS} FROM public.hipparcos_newreduction WHERE hp_mag <= 7.3",
    HIP2_NEAR: f"SELECT {_H2_COLS} FROM public.hipparcos_newreduction WHERE plx >= 8",
    # the same for observers out to OBS_PC: V + 5 log10(1 - OBS_PC/d) <= 6.6; within ~0.5 pc of OBS_PC kept regardless.
    # (hip2_near's plx >= 8 still covers every star that can qualify: at 8 mas the shift is at most 0.4 mag.)
    HIP_NEAR_SHELL: (f"SELECT {_H1_COLS} FROM public.hipparcos WHERE vmag > 7.0 AND plx > 0 AND "
                     f"(plx + 3*e_plx >= {1000 / (OBS_PC + 0.5):.3f} OR "
                     f"vmag + 5*LOG10(1 - {OBS_PC / 1000:g}*(plx + 3*e_plx)) <= 6.6)"),
}

HIP1_CITE = {
    "id": "hipparcos1997",
    "title": "The Hipparcos and Tycho Catalogues (V magnitudes and B-V colors)",
    "authors": "ESA (1997)",
    "ref": "1997ESASP1200.....E",
    "url": "https://www.cosmos.esa.int/web/hipparcos",
}
HIP2_CITE = {
    "id": "hipparcos2007",
    "title": "Validation of the new Hipparcos reduction (positions and parallaxes)",
    "authors": "van Leeuwen F. (2007)",
    "ref": "2007A&A...474..653V",
    "doi": "10.1051/0004-6361:20078357",
    "url": "https://www.cosmos.esa.int/web/hipparcos",
}
D3C_CITE = {
    "id": "d3celestial",
    "title": "d3-celestial: constellation figures and star names (BSD-3-Clause)",
    "authors": "Frohn O. (2015-2024)",
    "ref": f"https://github.com/ofrohn/d3-celestial/tree/{D3C_COMMIT}",
    "url": "https://github.com/ofrohn/d3-celestial",
}


def fetch(log=print, only=None) -> None:
    for path, adql in QUERIES.items():
        if only and path not in only:
            continue
        m = write_snapshot(path, tap_sync(GAIA_TAP, adql), source="gaia_archive_hipparcos", url=GAIA_TAP, query=adql)
        log(f"fetched {path.name}: {m['rows']} rows")
    if only:
        return
    for key, rel in D3C_FILES.items():
        url = f"{D3C_BASE}/{rel}"
        name = Path(rel).name if key != "license" else "LICENSE.txt"
        write_snapshot(D3C_DIR / name, http_get(url), source="d3-celestial", url=url,
                       note=f"pinned commit {D3C_COMMIT}; BSD-3-Clause, see LICENSE.txt")
    log("fetched d3-celestial constellation lines, names and star names")


def _f(x):
    return None if x in (None, "") else float(x)


def load() -> dict:
    """Joined Hipparcos rows (new-reduction astrometry where available) and the d3-celestial data."""
    h2 = {}
    for p in (HIP2_BRIGHT, HIP2_NEAR):
        for r in load_csv(p):
            h2[int(r["hip"])] = r
    stars = {}
    for p in (HIP_BRIGHT, HIP_NEAR, HIP_NEAR_SHELL):
        if not p.exists():
            continue
        for r in load_csv(p):
            hip = int(r["hip"])
            if r["vmag"] in (None, ""):
                continue
            n = h2.get(hip)
            if not n and r["ra"] in (None, ""):
                continue   # no astrometric solution in either reduction
            stars[hip] = {
                "hip": hip, "V": float(r["vmag"]),
                "bv": _f(n["b_v"]) if n and n.get("b_v") not in (None, "") else _f(r["b_v"]),
                "ra": float(n["ra"]) if n else float(r["ra"]), "dec": float(n["dec"]) if n else float(r["de"]),
                "plx": _f(n["plx"]) if n else _f(r["plx"]), "plx_err": _f(n["e_plx"]) if n else _f(r["e_plx"]),
                "astrometry": "hip2" if n else "hip1",
            }
    d3 = {k: json.loads((D3C_DIR / Path(v).name).read_text(encoding="utf-8")) for k, v in D3C_FILES.items() if k != "license"}
    d3["license"] = (D3C_DIR / "LICENSE.txt").read_text(encoding="utf-8")
    return {"stars": stars, **d3}
