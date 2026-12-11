"""Throwaway stress build for the 20 pc extension.

  uv run --no-sync python tests/stress/build_stress.py

Takes the current dist/index.html (run pipeline.build first) and adds the real 10-20 pc shell
positions from Kirkpatrick et al. (2024) as small, dim points with no labels, rings or lines,
plus a "Stress test" panel that drives a fixed sequence (orbit, zoom, names off, time playing)
and reports frame intervals and JS time per frame. Writes tests/stress/out/index.html.

Not the real feature: no Gaia DR4 updates, no vetting, colors from Teff or a rough spectral-class
guess, and systems without a radial velocity move only across the sky. Never publish it over the
real page, and do not share it.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from astropy import units as u  # noqa: E402
from astropy.coordinates import ICRS, SkyCoord  # noqa: E402

from pipeline import kirkpatrick  # noqa: E402
from pipeline.build import FORBIDDEN_JS  # noqa: E402
from pipeline.census import f  # noqa: E402
from pipeline.motion import velocity_gal  # noqa: E402
from pipeline.sources import simple  # noqa: E402

DIST = ROOT / "dist" / "index.html"
OUT = ROOT / "tests" / "stress" / "out" / "index.html"
JS = Path(__file__).with_name("stress.js")

# rough Teff by spectral class, only to color points that have no Teff in the table
CLASS_TEFF = {"O": 30000, "B": 15000, "A": 8500, "F": 6500, "G": 5700, "K": 4500, "M": 3200,
              "L": 1800, "T": 1000, "Y": 400, "D": 9000}


def class_teff(sp: str | None) -> float:
    sp = (sp or "").strip().lstrip("sd").lstrip("esd")
    return CLASS_TEFF.get(sp[:1].upper(), 3200) if sp else 3200


def shell_columns() -> dict:
    leaves = kirkpatrick.leaves(simple.load_kirkpatrick())
    sh = [lf for lf in leaves if lf["plx"] and 50 <= lf["plx"] < 100]
    for lf in sh:   # 92 shell rows give their position only in sexagesimal (beta Cas among them)
        if lf["ra"] is None:
            r = lf["raw"]
            c = SkyCoord(r["SexagesimalRA"].lstrip("="), r["SexagesimalDec"].lstrip("="), unit=(u.hourangle, u.deg))
            lf["ra"], lf["dec"] = float(c.ra.deg), float(c.dec.deg)
    ra = np.array([lf["ra"] for lf in sh]); dec = np.array([lf["dec"] for lf in sh])
    dist = 1000.0 / np.array([lf["plx"] for lf in sh])
    gal = SkyCoord(ra=ra * u.deg, dec=dec * u.deg, distance=dist * u.pc, frame=ICRS()).galactic.cartesian
    sys_names, sys_index = [], {}
    refs, ref_index = [], {}

    def ref(r):
        if not r:
            return -1
        if r not in ref_index:
            ref_index[r] = len(refs); refs.append(r)
        return ref_index[r]

    cols = {k: [] for k in ("name", "sys", "x", "y", "z", "vx", "vy", "vz", "rvKnown", "plx", "plxErr",
                            "pmra", "pmdec", "rv", "G", "sp", "teff", "mass", "plxRef", "spRef")}
    for i, lf in enumerate(sh):
        r = lf["raw"]
        if lf["system_name"] not in sys_index:
            sys_index[lf["system_name"]] = len(sys_names); sys_names.append(lf["system_name"])
        rv = f(r["Gaia_RV"])
        v = velocity_gal(lf["ra"], lf["dec"], lf["plx"], lf["pmra"] or 0.0, lf["pmdec"] or 0.0, rv or 0.0)
        g = f(r["G (mag)"])
        cols["name"].append(lf["name"]); cols["sys"].append(sys_index[lf["system_name"]])
        for k, val in zip("xyz", (gal.x[i], gal.y[i], gal.z[i])):
            cols[k].append(round(float(val.value), 4))
        for k, val in zip(("vx", "vy", "vz"), v):
            cols[k].append(round(float(val), 2))
        cols["rvKnown"].append(1 if rv is not None else 0)
        cols["plx"].append(lf["plx"]); cols["plxErr"].append(lf["plx_err"])
        cols["pmra"].append(lf["pmra"]); cols["pmdec"].append(lf["pmdec"]); cols["rv"].append(rv)
        cols["G"].append(g); cols["sp"].append(lf["sptype"])
        cols["teff"].append(lf["teff"] or class_teff(lf["sptype"]))
        cols["mass"].append(lf["mass"])
        cols["plxRef"].append(ref(lf["PlxPMRef"])); cols["spRef"].append(ref(lf["sptype_ref"]))
    return {"n": len(sh), "systems": sys_names, "refs": refs, **cols}


def main() -> None:
    html = DIST.read_text(encoding="utf-8")
    js = JS.read_text(encoding="utf-8")
    for pat in FORBIDDEN_JS:
        if re.search(pat, js):
            raise SystemExit(f"forbidden API in stress.js: {pat}")
    if "</script" in js.lower():
        raise SystemExit("stress.js must not contain a closing script tag")
    data = shell_columns()
    blob = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    blob = blob.replace("<", "\\u003c").replace(">", "\\u003e").replace("&", "\\u0026")
    shell_bytes = len(blob.encode("utf-8"))
    # let the camera back far enough to frame 20 pc on a phone
    old = "const R_MIN = 0.02, R_MAX = 90;"
    if html.count(old) != 1:
        raise SystemExit("R_MAX line not found exactly once")
    html = html.replace(old, "const R_MIN = 0.02, R_MAX = 180;")
    main_js_end = html.rfind("</script>")
    mod_start = html.rfind('<script type="module">')
    if not (0 <= mod_start < main_js_end):
        raise SystemExit("module script not found")
    html = html[:main_js_end] + "\n// ---- stress.js (throwaway) ----\n" + js + "\n" + html[main_js_end:]
    tag = f'<script id="shell-data" type="application/json">{blob}</script>'
    marker = '<script id="neighborhood-data"'
    if html.count(marker) != 1:
        raise SystemExit("data script not found exactly once")
    html = html.replace(marker, tag + "\n" + marker)
    html = html.replace("__SHELL_BYTES__", str(shell_bytes))
    page_bytes = len(html.encode("utf-8"))
    html = html.replace("__PAGE_BYTES__", str(page_bytes + len(str(page_bytes)) - len("__PAGE_BYTES__")))
    html = re.sub(r"<title>[^<]*</title>", "<title>STRESS TEST, not for sharing: Meet the Neighbors 20 pc</title>", html, count=1)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(html, encoding="utf-8")
    print(f"{OUT.relative_to(ROOT)}: {len(html.encode('utf-8')) / 1024:.0f} KB; shell {data['n']} objects in "
          f"{len(data['systems'])} systems, {shell_bytes / 1024:.0f} KB of data, {len(data['refs'])} refs")


if __name__ == "__main__":
    main()
