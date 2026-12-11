"""Derived fields. Every constant has a cited source in CONVENTIONS (copied into the JSON)."""
from __future__ import annotations

import bisect
import math

import astropy.units as u
import numpy as np
from astropy.coordinates import ICRS, LSR, Galactic, SkyCoord, get_constellation

from . import spectra

PC_TO_LY = 3.261563777  # IAU: 1 pc = 648000/pi au; 1 ly = Julian year * c
CONVENTIONS = {
    "naked_eye_V": {"value": 6.0, "note": "Dark-sky naked-eye limit, a stated convention (not a measurement)."},
    "M_V_sun": {"value": 4.81, "ref": "2018ApJS..236...47W", "note": "Willmer 2018, absolute V magnitude of the Sun (Vega system)."},
    "M_bol_sun": {"value": 4.74, "ref": "IAU 2015 Resolution B2", "note": "Nominal solar bolometric magnitude."},
    "Teff_sun": {"value": 5772, "ref": "IAU 2015 Resolution B3 (2016AJ....152...41P)", "note": "Nominal solar effective temperature."},
    "pc_to_ly": {"value": PC_TO_LY, "note": "1 pc = 3.26156 ly."},
    "solar_motion": {"value": [11.1, 12.24, 7.25], "unit": "km/s (U, V, W)", "ref": "2010MNRAS.403.1829S",
                     "note": "Sun's motion relative to the local standard of rest (astropy LSR default)."},
    "habitable_zone": {"ref": "2014ApJ...787L..29K", "note": "Kopparapu et al. 2014 conservative HZ: Runaway "
                       "Greenhouse (1 Earth mass) to Maximum Greenhouse; 2600 K <= Teff <= 7200 K; needs L."},
    "bolometric_correction": {"ref": "2013ApJS..208....9P", "note": "BC_V vs Teff from Mamajek's dwarf table "
                              "(v2022.04.16), used for luminosity only when radius is not available."},
    "G_minus_V": {"ref": "2013ApJS..208....9P", "note": "V estimated from Gaia G and BP-RP via Mamajek's "
                  "dwarf table (G-V vs Bp-Rp), marked 'estimated'."},
    "edge": {"note": "On the edge: parallax within 2 sigma of 100 mas, parallax only an estimate, adopted "
             "parallax below 100 mas, or Gaia DR4 disagrees about which side of 10 pc the object is on."},
}
HZ = {  # Kopparapu et al. 2014, Table 1 (from the paper source, arXiv:1404.5292)
    "inner": (1.107, 1.332e-4, 1.58e-8, -8.308e-12, -1.931e-15),   # Runaway Greenhouse, 1 Earth mass
    "outer": (0.356, 6.171e-5, 1.698e-9, -3.198e-12, -5.575e-16),  # Maximum Greenhouse
}


def hz_au(teff: float | None, lum: float | None):
    if teff is None or lum is None or not (2600 <= teff <= 7200):
        return None
    t = teff - 5780.0
    out = []
    for k in ("inner", "outer"):
        s0, a, b, c, d = HZ[k]
        seff = s0 + a * t + b * t ** 2 + c * t ** 3 + d * t ** 4
        out.append(math.sqrt(lum / seff))
    return out


class Mamajek:
    def __init__(self, rows):
        self.bc = sorted((r["Teff"], r["BCv"]) for r in rows if r.get("Teff") and r.get("BCv") is not None)
        gv = sorted((r["Bp-Rp"], r["G-V"]) for r in rows if r.get("Bp-Rp") is not None and r.get("G-V") is not None)
        self.gv = gv
        self.sp = [(r["SpT"], r["Teff"]) for r in rows if r.get("Teff")]

    @staticmethod
    def _interp(table, x):
        xs = [t[0] for t in table]
        if not table or x < xs[0] or x > xs[-1]:
            return None
        i = bisect.bisect_left(xs, x)
        if xs[i] == x:
            return table[i][1]
        (x0, y0), (x1, y1) = table[i - 1], table[i]
        return y0 + (y1 - y0) * (x - x0) / (x1 - x0)

    def bcv(self, teff):
        return self._interp(self.bc, teff)

    def g_minus_v(self, bp_rp):
        return self._interp(self.gv, bp_rp)

    def teff_from_sptype(self, sptype: str | None):
        g, letter, sub = spectra.parse(sptype)
        if letter is None or letter == "D" or sub is None:
            return None
        key = f"{letter}{sub:g}V"
        for s, t in self.sp:
            if s == key:
                return t
        # nearest half-subtype
        n = spectra.ORDER.index(letter) * 10 + sub
        best = min(self.sp, key=lambda st: abs((spectra.numeric(st[0][:-1]) or 1e9) - n))
        return best[1] if abs((spectra.numeric(best[0][:-1]) or 1e9) - n) <= 1 else None


def positions(objects: list[dict]):
    """Heliocentric Cartesian coordinates (pc), Galactic (x to Galactic center, z to NGP) and ICRS."""
    ra = np.array([o["astrometry"]["ra"] for o in objects])
    dec = np.array([o["astrometry"]["dec"] for o in objects])
    dist = np.array([1000.0 / o["astrometry"]["plx"] for o in objects])
    c = SkyCoord(ra=ra * u.deg, dec=dec * u.deg, distance=dist * u.pc, frame=ICRS())
    gal = c.galactic.cartesian
    eq = c.cartesian
    const = get_constellation(c)
    sun_dir = SkyCoord(ra=((ra + 180) % 360) * u.deg, dec=-dec * u.deg, frame=ICRS())
    sun_const = get_constellation(sun_dir)
    gl = c.galactic
    return [{"xyz_gal": [float(gal.x[i].value), float(gal.y[i].value), float(gal.z[i].value)],
             "xyz_eq": [float(eq.x[i].value), float(eq.y[i].value), float(eq.z[i].value)],
             "l": float(gl.l[i].deg), "b": float(gl.b[i].deg),
             "constellation": _con(const[i]), "sun_constellation": _con(sun_const[i])} for i in range(len(objects))]


def _con(name) -> str:
    """astropy's get_constellation spells Chamaeleon 'Chamaleon'; the IAU name is Chamaeleon."""
    return {"Chamaleon": "Chamaeleon"}.get(str(name), str(name))


def gal_to_icrs_matrix():
    """3x3 matrix M with icrs_xyz = M @ galactic_xyz (columns: Galactic unit vectors in ICRS)."""
    cols = []
    for l, b in ((0, 0), (90, 0), (0, 90)):
        c = SkyCoord(l=l * u.deg, b=b * u.deg, frame=Galactic()).icrs.cartesian
        cols.append([float(c.x), float(c.y), float(c.z)])
    return [[cols[j][i] for j in range(3)] for i in range(3)]


def solar_apex_galactic():
    """Unit vector of the Sun's motion relative to the LSR in Galactic Cartesian coordinates."""
    v = LSR.frame_attributes["v_bary"].default.xyz.to_value(u.km / u.s)
    n = math.sqrt(sum(x * x for x in v))
    l = math.degrees(math.atan2(v[1], v[0])) % 360
    b = math.degrees(math.asin(v[2] / n))
    return {"unit": [v[0] / n, v[1] / n, v[2] / n], "l": l, "b": b, "speed_kms": n}


def one(o: dict, mam: Mamajek) -> None:
    a, ph = o["astrometry"], o["phot"]
    plx, err = a["plx"], a["plx_err"]
    dpc = 1000.0 / plx
    lo = 1000.0 / (plx + err) if err else None
    hi = 1000.0 / (plx - err) if err and plx > err else None
    group, letter, sub = spectra.parse(o["sptype"]["value"], o["kind"])
    o["group_from_category"] = False
    if group is None:
        # no usable spectral type: the census category fixes the group for stars ("*" = earlier
        # than M, "LM" = M dwarf by the census's definition); brown dwarfs without a type get "BD"
        # brown dwarfs without a type get "BD" (brown dwarf, spectral type unknown)
        group = {"low-mass star": "M", "star": "OK", "white dwarf": "WD", "brown dwarf": "BD"}.get(o["kind"])
        o["group_from_category"] = group is not None
    o["group"] = group

    # Teff / radius / mass with provenance
    phys = {}
    nsd = o.get("nsd")
    k24 = o.get("k24") or {}
    if nsd and nsd["teff"][0]:
        est = nsd["teff"][2] == "Spectral type"
        phys["teff"] = {"v": nsd["teff"][0], "e": nsd["teff"][1], "ref": "Gaia DR4 NSD table, " +
                        ("estimated from spectral type" if est else nsd["teff"][2]), "est": est}
    elif k24.get("teff"):
        phys["teff"] = {"v": k24["teff"], "e": k24.get("teff_err"), "ref": "Kirkpatrick et al. 2024 (2024ApJS..271...55K)", "est": False}
    else:
        t = mam.teff_from_sptype(o["sptype"]["value"]) if group not in ("WD", None) else None
        if t:
            phys["teff"] = {"v": t, "e": None, "ref": "estimated from spectral type (Pecaut & Mamajek 2013 table)", "est": True}
    if nsd and nsd["radius"][0]:
        est = nsd["radius"][2] == "Spectral type"
        phys["radius"] = {"v": nsd["radius"][0], "e": nsd["radius"][1], "ref": "Gaia DR4 NSD table, " +
                          ("estimated from spectral type" if est else nsd["radius"][2]), "est": est}
    if nsd and nsd["mass"][0]:
        est = nsd["mass"][2] == "Spectral type"
        phys["mass"] = {"v": nsd["mass"][0], "e": nsd["mass"][1], "ref": "Gaia DR4 NSD table, " +
                        ("estimated from spectral type" if est else nsd["mass"][2]), "est": est}
    elif k24.get("mass"):
        phys["mass"] = {"v": k24["mass"], "e": k24.get("mass_err"), "ref": f"Kirkpatrick et al. 2024 ({k24.get('mass_method') or 'method not given'}"
                        + (f"; {k24['mass_ref']}" if k24.get("mass_ref") else "") + ")", "est": False}

    # apparent V (measured, else estimated from G and BP-RP)
    V, vsrc = ph["V"], "measured (10 pc census)" if ph["V"] is not None else None
    G = ph["G"] if ph["G"] is not None else ph.get("G_dr4")
    bp = ph["BP"] if ph["BP"] is not None else ph.get("BP_dr4")
    rp = ph["RP"] if ph["RP"] is not None else ph.get("RP_dr4")
    if V is None and G is not None and bp is not None and rp is not None:
        gv = mam.g_minus_v(bp - rp)
        if gv is not None:
            V, vsrc = G - gv, "estimated from Gaia G and BP−RP"
    MV = V - 5 * math.log10(dpc / 10) if V is not None else None

    # luminosity
    lum = None
    t = phys.get("teff")
    r = phys.get("radius")
    if t and r:
        L = r["v"] ** 2 * (t["v"] / 5772.0) ** 4
        lum = {"v": L, "ref": "from radius and Teff (Stefan–Boltzmann)", "est": t["est"] or r["est"]}
    elif t and MV is not None and mam.bcv(t["v"]) is not None and group != "WD":
        mbol = MV + mam.bcv(t["v"])
        lum = {"v": 10 ** (-0.4 * (mbol - 4.74)), "ref": "from absolute V and a bolometric correction (Pecaut & Mamajek 2013)",
               "est": True}
    if lum:
        phys["lum"] = lum
    o["phys"] = phys

    if V is not None:
        naked, basis = V <= 6.0, "V"
    else:
        faint = [m for m in (G, ph.get("G_est"), ph["J"]) if m is not None]
        # every object here is cooler than A0, so V is fainter than G and J: G > 6 or J > 6 means V > 6
        naked, basis = (False, "G or J fainter than 6") if faint and min(faint) > 6 else (None, "no optical magnitude")
    flags = o["flags"]
    if err and abs(plx - 100) <= 2 * err and "on_edge" not in flags:
        flags.append("on_edge")
    if plx < 100 and "beyond_10pc" not in flags:
        flags.append("beyond_10pc")
    if ("distance_estimated" in flags or "dr4_disagrees" in flags) and "on_edge" not in flags:
        flags.append("on_edge")
    if lo is None and "on_edge" not in flags and "distance_estimated" not in flags:
        pass
    o["derived"] = {
        "dist_pc": dpc, "dist_pc_lo": lo, "dist_pc_hi": hi, "dist_ly": dpc * PC_TO_LY,
        "V": V, "V_src": vsrc, "MV": MV, "naked_eye": naked, "naked_eye_basis": basis,
        "sun_V": 4.81 + 5 * math.log10(dpc / 10),
    }
