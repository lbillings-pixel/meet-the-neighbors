"""The 10-20 pc shell: the context layer around the vetted 10 pc map.

Members are Kirkpatrick et al. (2024) census leaves with 50 <= parallax < 100 mas, in systems that
have no member in the 10 pc census (Reylé et al.): any Kirkpatrick system with a member matched to a
10 pc object stays entirely with the 10 pc map, so nothing is drawn twice. Every leaf left out is
listed in pipeline/reports/shell.md with the reason.

Values come from the Kirkpatrick table, with parallax, proper motion, position and radial velocity
updated from Gaia DR4 by the 10 pc stage's rules where the layer's DR4 snapshots exist (shell_dr4.py;
membership stays Kirkpatrick's), and the same cited derivations as the 10 pc objects (derive.one):
Teff from the table or estimated from the spectral type, luminosity from absolute V and a bolometric
correction, V measured by Hipparcos where the leaf has its own HIP number, else estimated from Gaia G
and BP-RP (Kirkpatrick's photometry; DR4 photometry is not used here).

The page gets compact columns (pack()): provenance as indexes into one reference table.
"""
from __future__ import annotations

import math
import re
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

from . import derive, motion, spectra
from .census import f
from .crossmatch import _sep_arcsec
from .fetch import load_csv
from .names import _BAYER, GREEK, GREEK_WORD, expand_designation, slugify
from .planets import pack_orbit
from .sources import simple
from .sources.gaia_dr4 import propagate

REPORT = Path(__file__).resolve().parent / "reports" / "shell.md"
PLX_MIN, PLX_MAX = 50.0, 100.0
ANCHOR_ARCSEC = 60.0   # members this close share one drawn point (the page uses the same rule inside 10 pc)
RV_ERR_MAX = 10.0      # km/s, as for Gaia DR4 radial velocities inside 10 pc (dr4.RV_ERR_MAX)
K24_REF = "Kirkpatrick et al. 2024 (2024ApJS..271...55K)"
K24_DIR = simple.K24.parent

_WORD = {GREEK_WORD[ch].lower(): abbr for abbr, ch in GREEK.items() if not abbr.endswith(".") and len(abbr) == 3}
_WORD.update({"mu": "mu", "nu": "nu", "xi": "ksi", "pi": "pi", "eta": "eta", "rho": "rho", "tau": "tau",
              "phi": "phi", "chi": "chi", "psi": "psi"})
_GREEK_LEAD = re.compile(r"^(" + "|".join(sorted(_WORD, key=len, reverse=True)) + r")(\d{0,2})\s")


def k24_designation(name: str) -> str:
    """Kirkpatrick writes 'alpha Aur Aa', 'rho01 Cnc A'; names.expand_designation wants 'alf Aur Aa'."""
    m = _GREEK_LEAD.match(name)
    return _WORD[m[1]] + m[2] + " " + name[m.end():] if m else name


def display(name: str) -> str:
    return expand_designation(k24_designation(name))


def bayer_name(cat: str, d3_bayer: dict | None) -> str | None:
    """Proper name by Bayer letter and constellation ('alpha Gem ABCD' -> Castor) where no HIP number is given."""
    m = _BAYER.match(k24_designation(cat.split(" & ")[0]))
    if not m or not d3_bayer or m["g"] not in GREEK:
        return None
    return d3_bayer.get((GREEK[m["g"]], m["c"], (m["n"] or "").lstrip("0")))


def _clean_common(s: str, row: dict | None = None) -> str | None:
    """'NAME Capella H' -> 'Capella H'; 'Caph (A)' -> 'Caph'. None for a cell that only restates the row's
    Bayer or Flamsteed designation ('NAME I Boo*' on the row of i Boo)."""
    s = re.sub(r"^NAME\s+", "", (s or "").strip())
    s = re.sub(r"\s*\([A-Za-z]{1,3}\)$", "", s)
    if row is not None:
        desig = {re.sub(r"[\s*]", "", d).lower() for d in (row.get("Bayer/Flamsteed") or "").split("|")}
        if re.sub(r"[\s*]", "", s).lower() in desig:
            return None
    return s or None


def _hip(s: str) -> int | None:
    m = re.search(r"(\d+)", s or "")
    return int(m[1]) if m else None


def _ancestors(rows: list[dict], i: int, root: int) -> list[int]:
    """Row indices of the leaf's parent rows, nearest first, up to its system row."""
    depth = lambda j: (len(rows[j]["DefaultName"]) - len(rows[j]["DefaultName"].lstrip("-"))) // 2
    out, d0 = [], depth(i)
    for j in range(i - 1, root - 1, -1):
        if depth(j) < d0:
            out.append(j)
            d0 = depth(j)
            if d0 == 0:
                break
    return out


def _refs_table() -> dict[str, str]:
    """Kirkpatrick reference code -> URL, from the table's three reference lists."""
    out = {}
    for f in ("Astrometry", "SpectralTypes", "Masses", "GeneralNotes"):
        p = K24_DIR / f"Kirkpatrick2024_20pcCensus_Table4_Parameters_{f}_References.csv"
        if p.exists():
            for r in load_csv(p):
                vals = list(r.values())
                if vals and vals[0] and vals[0] != "*":
                    out.setdefault(vals[0].strip(), (vals[1] or "").strip())
    return out


def _j2016(a: dict) -> tuple[float, float]:
    return propagate(a["ra"], a["dec"], a["pmra"] or 0, a["pmdec"] or 0, a["epoch"] or 2016.0, 2016.0)


def select(leaves: list[dict], matches: dict, ten: list[dict]) -> tuple[list[int], list[tuple[int, str]]]:
    """Shell leaf indices, and every leaf left out (with the reason) that is not a 10 pc object.
    A Kirkpatrick system with a leaf within 3" of a 10 pc object is the same system even where the
    cross-check could not pair them (e.g. one object in the 10 pc census, a resolved pair here)."""
    matched = {i for i, _ in matches.values()}
    in10 = {leaves[i]["system_row"] for i in matched}
    tp = [(_j2016(t["astrometry"]), t["name_catalog"]) for t in ten if t["astrometry"]["ra"] is not None]
    same = {}
    for i, lf in enumerate(leaves):
        if i in matched or lf["system_row"] in in10 or lf["ra"] is None:
            continue
        p = _j2016(lf)
        hit = next((n for q, n in tp if abs(q[1] - p[1]) < 0.01 and _sep_arcsec(p, q) < 3), None)
        if hit:
            same[lf["system_row"]] = hit
    keep, out = [], []
    for i, lf in enumerate(leaves):
        if i in matched:
            continue
        plx = lf["plx"]
        if lf["system_row"] in in10:
            out.append((i, "member of a system that is in the 10 pc census, not itself matched to a 10 pc object"))
        elif lf["system_row"] in same:
            out.append((i, f"same system as 10 pc object {same[lf['system_row']]} (within 3\"; not paired by the cross-check)"))
        elif plx is None:
            out.append((i, "no parallax in the table"))
        elif plx >= PLX_MAX:
            out.append((i, "inside 10 pc by Kirkpatrick, no 10 pc census counterpart (see census_diff.md)"))
        elif plx < PLX_MIN:
            out.append((i, "parallax below 50 mas (beyond 20 pc)"))
        else:
            keep.append(i)
    return keep, out


def build(leaves: list[dict], rows: list[dict], matches: dict, hip: dict, d3_names: dict,
          mam: derive.Mamajek, ten_pc_objects: list[dict], used_ids: set[str],
          d3_bayer: dict | None = None, d4: dict | None = None, archive21: list[dict] | None = None,
          skip_planets: set[str] = frozenset(), archive21_retrieved: str | None = None) -> tuple[dict, list[str], dict]:
    """Returns (page columns, validation problems, stats); writes the shell report.
    d4: Gaia DR4 tables with the layer's own 'xm' and 'cones' (see shell_dr4), or None for Kirkpatrick values only."""
    from . import shell_dr4, shell_planets
    keep, excluded = select(leaves, matches, ten_pc_objects)
    codes = _refs_table()
    objs = []
    for i in keep:
        lf = leaves[i]
        r = lf["raw"]
        own_hip = _hip(r["HIP"])
        V = hip[own_hip]["V"] if own_hip in hip else None
        rv, rv_err = f(r["Gaia_RV"]), f(r["Gaia_RV_unc"])
        if rv is not None and (rv_err is None or rv_err > RV_ERR_MAX):
            rv = rv_err = None
        o = {"key": f"k24-{lf['row']}", "leaf": i, "name_catalog": lf["name"], "kind": None, "flags": [],
             "sptype": {"value": lf["sptype"], "ref": lf["sptype_ref"]},
             "phot": {"V": V, "G": f(r["G (mag)"]), "BP": f(r["G_BP (mag)"]), "RP": f(r["G_RP (mag)"]),
                      "J": f(r["J2MASS (mag)"]) if r["J2MASS (mag)"] else f(r["JMKO (mag)"]), "G_est": None},
             "astrometry": {"ra": lf["ra"], "dec": lf["dec"], "epoch": lf["epoch"], "plx": lf["plx"], "plx_err": lf["plx_err"],
                            "pmra": lf["pmra"], "pmdec": lf["pmdec"], "rv": rv, "rv_err": rv_err,
                            "ref": lf["PlxPMRef"] or None},
             "k24": {"teff": lf["teff"], "teff_err": lf["teff_err"], "mass": lf["mass"], "mass_err": lf["mass_err"],
                     "mass_method": lf["mass_method"], "mass_ref": lf["mass_ref"]},
             "hip": own_hip, "ids": lf["ids"], "gaia": lf["gaia"], "gaia_release": lf["gaia_release"], "n_planets": lf["n_planets"],
             "pos_from": lf["pos_from"]}
        objs.append(o)
    claimed = {t["ids"]["gaia_dr4"]: t["name_catalog"] for t in ten_pc_objects if t["ids"].get("gaia_dr4")}
    dr4_stats = shell_dr4.apply(objs, leaves, rows, d4, claimed)
    for o in objs:
        lf, V = leaves[o["leaf"]], o["phot"]["V"]
        derive.one(o, mam)
        ph = o["phys"]
        if not_dwarf(lf["sptype"]) and ph.get("teff", {}).get("ref", "").startswith("estimated from spectral type"):
            # the Pecaut & Mamajek table is for dwarfs: a giant's or subgiant's Teff is not read from it (it gave
            # 5270 K for Arcturus, K0 III), nor a luminosity whose bolometric correction came from that Teff
            o["teff_not_estimated"] = ph.pop("teff")["v"]
            if ph.get("lum", {}).get("ref", "").startswith("from absolute V"):
                ph.pop("lum")
        if o["group"] == "WD" and o["astrometry"]["rv"] is not None:
            # Gaia radial velocities come from fitting spectral lines; white dwarf spectra (a DC has none)
            # do not give a usable one (UPM J0812-3529, a DC, has -374 km/s), so the system moves across the sky only
            o["rv_dropped"] = (o["astrometry"]["rv"], o["astrometry"]["rv_err"])
            o["astrometry"]["rv"] = o["astrometry"]["rv_err"] = o["astrometry"]["src"]["rv"] = None
        if V is not None:
            o["derived"]["V_src"] = "Hipparcos (ESA 1997)"
        a = o["astrometry"]
        fl = [f for f in o["flags"] if f not in ("on_edge", "beyond_10pc", "dr4_disagrees")]
        dr4plx = (o.get("dr4") or {}).get("plx")
        # on the edge: within 2 sigma of 50 mas, or Gaia DR4 (adopted or not) on the other side of 20 pc from the census
        if (a["plx_err"] and abs(a["plx"] - PLX_MIN) <= 2 * a["plx_err"]) or a["plx"] < PLX_MIN \
                or (dr4plx is not None and (dr4plx < PLX_MIN) != (o["plx_k24"] < PLX_MIN)):
            fl.append("edge_20pc")
        if a["plx"] >= PLX_MAX or (dr4plx is not None and dr4plx >= PLX_MAX):
            fl.append("dr4_inside_10pc")
        if "*" in (a["ref"] or "") and not (o.get("dr4") or {}).get("adopted"):
            fl.append("plx_from_companion")
        if lf["pos_from"] == "sexagesimal_j2000":
            fl.append("pos_sexagesimal_j2000")
        if o.get("teff_not_estimated"):
            fl.append("giant_no_teff")
        o["flags"] = fl
    for o, p in zip(objs, derive.positions(objs)):
        o["derived"].update(p)

    # systems, primaries, drawn points
    by_sys = defaultdict(list)
    for o in objs:
        by_sys[leaves[o["leaf"]]["system_row"]].append(o)
    systems = []
    for srow, mem in by_sys.items():
        def lum_rank(o):
            L = (o["phys"].get("lum") or {}).get("v")
            V = o["derived"]["V"]
            return (L if L is not None else -1, -(V if V is not None else 99), -(o["phot"]["G"] or -99))
        mem.sort(key=lambda o: o["leaf"])
        prim = max(mem, key=lum_rank)
        # stars too bright for Gaia and 2MASS have no photometry in the table, so no luminosity (Capella's giants
        # beside its M-dwarf companions): a member without one whose type is at least a subclass earlier wins
        pn = spectra.numeric(prim["sptype"]["value"])
        brighter = [o for o in mem if not o["phys"].get("lum") and spectra.numeric(o["sptype"]["value"]) is not None
                    and (spectra.numeric(o["sptype"]["value"]) <= pn - 1 if pn is not None else o["group"] == "OK")]
        if brighter:
            prim = min(brighter, key=lambda o: (spectra.numeric(o["sptype"]["value"]), o["leaf"]))
            s_note = "primary by spectral type (no photometry in the table)"
        else:
            s_note = None
        anc = {o["key"]: _ancestors(rows, leaves[o["leaf"]]["row"], srow) for o in mem}
        if prim["group"] == "WD":
            # a white dwarf is the only member with photometry of its own beside an unresolved pair of stars whose
            # light the table gives only on their parent row (CM Dra beside EGGR 258): the stars are the primary
            def comb_group(o):
                t = next((rows[j]["SpecTypeOpt"] or rows[j]["SpecTypeNIR"] for j in anc[o["key"]]
                          if rows[j]["SpecTypeOpt"] or rows[j]["SpecTypeNIR"]), None)
                return spectra.parse(t)[0] if t else None
            dark = [o for o in mem if o["group"] != "WD" and o["derived"]["V"] is None and o["phot"]["G"] is None
                    and (o["group"] if o["sptype"]["value"] else comb_group(o)) in ("OK", "M")]
            if dark:
                prim = dark[0]
                s_note = "primary: the unresolved stars, not the white dwarf (no photometry of their own in the table)"
        # HIP numbers on the system row and on every member's parent rows: proper names and combined V
        hips = [h for h in [_hip(rows[srow]["HIP"])] + [o["hip"] for o in mem] +
                [_hip(rows[j]["HIP"]) for o in mem for j in anc[o["key"]]] if h]
        sys_cat = rows[srow]["DefaultName"].strip()   # some names end in a space ("e Vir ")
        proper = next((d3_names[h] for h in hips if d3_names.get(h)), None) or bayer_name(sys_cat, d3_bayer)
        common = _clean_common(rows[srow]["CommonName"], rows[srow]) or _clean_common(leaves[prim["leaf"]]["raw"]["CommonName"],
                                                                                      leaves[prim["leaf"]]["raw"])
        name = proper or common or display(sys_cat.split(" & ")[0])
        for o in mem:
            o["name"] = proper if (proper and len(mem) == 1) else display(o["name_catalog"])
        combined_V = [hip[h]["V"] for h in hips if h in hip]
        # the brightest Hipparcos V measured for more than one component (a HIP number on the system or a parent row)
        own = {o["hip"] for o in mem if o["hip"]}
        joint_V = min((hip[h]["V"] for h in set(hips) - own if h in hip and hip[h]["V"] is not None), default=None)
        naked = any(o["derived"]["naked_eye"] for o in mem) or any(v <= 6.0 for v in combined_V)
        # points: members join the first point within 60" (primary first), else start their own
        pts = []
        for o in [prim] + [o for o in mem if o is not prim]:
            a = o["astrometry"]
            p0 = propagate(a["ra"], a["dec"], a["pmra"] or 0, a["pmdec"] or 0, a["epoch"] or 2016.0, 2016.0)
            for pt in pts:
                if _sep_arcsec(pt["pos"], p0) < ANCHOR_ARCSEC:
                    pt["members"].append(o)
                    break
            else:
                pts.append({"pos": p0, "members": [o], "anchor": o})
        for pt in pts:
            # the point's color is its main member's: the system's primary where it is here (chosen above, with the
            # override for giants that have no luminosity), else the brightest. A main member with a type but no Teff
            # (a giant: no dwarf-table estimate) leaves it to the page's class color. One without a type takes the
            # combined type of the light here, from the nearest parent row that has one (never given to a component
            # as its own type), and failing that the brightest member that has a Teff.
            main = prim if prim in pt["members"] else max(pt["members"], key=lum_rank)
            pt["main"] = main
            t = te = None
            if main["phys"].get("teff"):
                pt["teff"], pt["teff_src"] = main["phys"]["teff"]["v"], "member"
            elif main["sptype"]["value"]:
                pt["teff"], pt["teff_src"] = None, None
            else:
                rws = [j for o in pt["members"] for j in anc[o["key"]]]
                t = next((rows[j]["SpecTypeOpt"] or rows[j]["SpecTypeNIR"] for j in rws
                          if rows[j]["SpecTypeOpt"] or rows[j]["SpecTypeNIR"]), None)
                te = mam.teff_from_sptype(t) if t else None
                typed = [o for o in pt["members"] if o["phys"].get("teff")]
                if te:
                    pt["teff"], pt["teff_src"] = te, f"combined type {t}"
                elif typed:
                    pt["teff"], pt["teff_src"] = max(typed, key=lum_rank)["phys"]["teff"]["v"], "member"
                else:
                    pt["teff"], pt["teff_src"] = None, None
            if t:
                for o in pt["members"]:
                    if not o["sptype"]["value"]:
                        o["combined_sptype"] = t
            lums = [(o["phys"].get("lum") or {}).get("v") for o in pt["members"]]
            pt["lum"] = max((x for x in lums if x is not None), default=None)
            # Hipparcos numbers for the light at this point (the sky view matches its background stars by them): the
            # members' own, their group rows', and the system row's at the primary's point (the census gives a system row
            # the Hipparcos number of its brightest component: 20 LMi ABC carries HIP 49081, 20 LMi A's)
            pt["hips"] = sorted({o["hip"] for o in pt["members"] if o["hip"]} | {
                h for o in pt["members"] for j in anc[o["key"]] if (h := _hip(rows[j]["HIP"]))
                and (j != srow or len(pts) == 1 or prim in pt["members"])})
        systems.append({"row": srow, "name": name, "catalog": sys_cat, "proper": proper, "members": mem,
                        "primary": prim, "primary_note": s_note, "points": pts, "naked": naked, "combined_V": combined_V, "joint_V": joint_V,
                        # the census puts the count on the row that has the measurement: a component's, or an unresolved
                        # group's ('gamma Cep AB'; no count is repeated on a row below it, checked 2026-12-11)
                        "n_planets": sum(o["n_planets"] for o in mem) + sum(
                            int(f(rows[j]["#Planets"]) or 0) for j in {j for o in mem for j in anc[o["key"]]}
                            if (rows[j]["#CompsOnThisRow"] or "1") != "1")})
    systems.sort(key=lambda s: s["primary"]["derived"]["dist_pc"])

    # motion: the page's convention (one velocity per system), with motion.run on page-shaped records
    recs, srecs = [], []
    for si, s in enumerate(systems):
        for o in s["members"]:
            a = o["astrometry"]
            pm_sid = (o.get("dr4_follow") or {}).get("sid") or (o.get("dr4") or {}).get("sid")
            recs.append({"id": o["key"], "ids": {"gaia_dr4": pm_sid}, "lum": o["phys"].get("lum"), "xyz": o["derived"]["xyz_gal"],
                         "astrometry": {"ra": a["ra"], "dec": a["dec"], "plx": a["plx"], "plxErr": a["plx_err"],
                                        "pmra": a["pmra"], "pmdec": a["pmdec"], "rv": a["rv"], "rvErr": a["rv_err"],
                                        "src": {"pm": a["src"]["pm"]}}})
        srecs.append({"id": f"s{si}", "members": [o["key"] for o in s["members"]], "primary": s["primary"]["key"]})
    mstats = motion.run(recs, srecs)
    by_key = {o["key"]: o for o in objs}
    for s, sr in zip(systems, srecs):
        s["motion"] = m = sr["motion"]
        src = by_key[m["from"]] if m and m["rv"] else None
        for o in s["members"]:
            a = o["astrometry"]
            # a bound companion cannot move 100 km/s relative to the member the system's velocity comes from
            if src and o is not src and a["rv"] is not None and abs(a["rv"] - src["astrometry"]["rv"]) > 100:
                o["rv_disagrees"] = (a["rv"], a["rv_err"], src["name_catalog"], src["astrometry"]["rv"])
                a["rv"] = a["rv_err"] = a["src"]["rv"] = None

    planets = shell_planets.match(objs, systems, archive21, set(skip_planets), archive21_retrieved, leaves, rows)
    problems, checks = _validate(leaves, matches, keep, excluded, objs, systems, hip, ten_pc_objects)
    stats = {"objects": len(objs), "systems": len(systems), "points": sum(len(s["points"]) for s in systems),
             "excluded": len(excluded), "edge_20pc": sum("edge_20pc" in o["flags"] for o in objs),
             "naked_eye_systems": sum(s["naked"] for s in systems), "motion": mstats,
             "dr4": {k: v for k, v in dr4_stats.items() if k in ("applied", "matched", "adopted", "kept", "no_match", "followed")},
             "planets": None if planets is None else len(planets)}
    _report(objs, systems, excluded, leaves, checks, stats)
    dr4_meta = {"applied": bool(dr4_stats.get("applied")), "retrieved": (d4 or {}).get("retrieved"),
                "cols": ["plxSrc", "posDr4", "rvSrc", "via", "k24Plx", "k24PlxErr", "id", "dr4Plx", "dr4PlxErr", "why", "dr4Src",
                         "dr4Rv", "dr4RvErr", "rvWhy", "dr4RvSrc", "donor", "donorPlx", "donorPlxErr", "donorWhy", "donorSrc"]}
    return pack(objs, systems, codes, used_ids, dr4_meta, planets, archive21_retrieved), problems, stats


def _validate(leaves, matches, keep, excluded, objs, systems, hip, ten):
    problems, checks = [], {}
    n_matched = len({i for i, _ in matches.values()})
    if n_matched + len(keep) + len(excluded) != len(leaves):
        problems.append(f"shell: leaves do not reconcile ({n_matched} matched + {len(keep)} shell + {len(excluded)} "
                        f"left out != {len(leaves)})")
    bad = [o["name_catalog"] for o in objs if not (PLX_MIN <= o["plx_k24"] < PLX_MAX)]
    if bad:
        problems.append(f"shell: census parallax outside 50-100 mas: {bad[:5]}")
    for o in objs:
        rv = o["astrometry"]["rv"]
        if rv is not None and abs(rv) > 600:
            problems.append(f"shell: {o['name_catalog']}: implausible radial velocity {rv} km/s")
    for s in systems:
        m = s["motion"]
        if m and (not all(math.isfinite(v) for v in m["v"]) or math.hypot(*m["v"]) > 700):
            problems.append(f"shell: {s['name']}: implausible space velocity {m['v']}")
    if any(o["astrometry"]["ref"] is None for o in objs):
        problems.append("shell: an object without an astrometry reference")
    # nothing drawn twice: no shell object within 3" of a 10 pc object (J2016 positions)
    tp = [_j2016(t["astrometry"]) for t in ten if t["astrometry"]["ra"] is not None]
    dup = []
    for o in objs:
        p = _j2016(o["astrometry"])
        if any(abs(q[1] - p[1]) < 0.01 and _sep_arcsec(p, q) < 3 for q in tp):
            dup.append(o["name_catalog"])
    if dup:
        problems.append(f"shell: {len(dup)} objects within 3\" of a 10 pc object: {dup[:5]}")
    # distances of the bright shell stars against Hipparcos (van Leeuwen 2007), by their own HIP number
    rows = []
    for o in objs:
        h = hip.get(o["hip"]) if o["hip"] else None
        if not h or h.get("plx") is None or h.get("astrometry") != "hip2":
            continue
        a = o["astrometry"]
        diff = a["plx"] - h["plx"]
        sig = math.hypot(a["plx_err"] or 0, h["plx_err"] or 0) or 1e-9
        rows.append((o, h, diff, diff / sig, diff / h["plx"]))
    checks["hip"] = rows
    for o, h, d, z, frac in rows:
        if h["V"] <= 4.0 and abs(frac) > 0.05 and abs(z) > 5:
            problems.append(f"shell: {o['name_catalog']} (V {h['V']:.2f}) parallax {o['astrometry']['plx']:.2f} mas vs "
                            f"Hipparcos {h['plx']:.2f} mas ({frac:+.1%}, {z:+.1f} sigma)")
    return problems, checks


SKY_PTS: list[dict] = []   # filled by pack(): every drawn point, for sky.build


def pack(objs, systems, codes, used_ids: set[str], dr4_meta: dict | None = None, planets: list[dict] | None = None,
         planets_retrieved: str | None = None) -> dict:
    """Compact columns for the page."""
    refs, ref_ix = [], {}

    def ref(label, url=None):
        if not label:
            return -1
        key = (label, url)
        if key not in ref_ix:
            ref_ix[key] = len(refs)
            refs.append([label, url] if url else [label])
        return ref_ix[key]

    def kref(code):   # a Kirkpatrick reference code, with its URL where the table gives one
        if not code:
            return -1
        base = code.rstrip("*").strip()
        return ref(code, codes.get(base) or None)

    rnd = lambda x, n: None if x is None else round(float(x), n)
    used = set(used_ids)

    def uniq(name):   # deep-link ids share one namespace with the 10 pc map's
        base = slugify(name)
        if base.startswith("sky-") or base in ("time", "tour", "census", "about"):
            base = "star-" + base
        out, n = base, 2
        while out in used:
            out, n = f"{base}-{n}", n + 1
        used.add(out)
        return out
    O = defaultdict(list)
    S = defaultdict(list)
    D4, PMN = {}, {}
    SKY_PTS.clear()
    P = defaultdict(list)
    order = [o for s in systems for o in s["members"]]
    oix = {o["key"]: k for k, o in enumerate(order)}
    flag_bits = {"edge_20pc": 1, "plx_from_companion": 2, "pos_sexagesimal_j2000": 4, "giant_no_teff": 8, "dr4_inside_10pc": 16}

    d4codes, code_ix = [], {}

    def code(x):   # a Gaia DR4 provenance code or reason -> index into dr4.codes; -1 for none (Kirkpatrick et al.'s value)
        if not x:
            return -1
        if x not in code_ix:
            code_ix[x] = len(d4codes)
            d4codes.append(x)
        return code_ix[x]
    for si, s in enumerate(systems):
        for pt in s["points"]:
            pi = len(P["sys"])
            xyz = pt["anchor"]["derived"]["xyz_gal"]
            P["sys"].append(si)
            P["x"].append(rnd(xyz[0], 4)); P["y"].append(rnd(xyz[1], 4)); P["z"].append(rnd(xyz[2], 4))
            P["teff"].append(rnd(pt["teff"], 0)); P["teffCombined"].append(1 if pt["teff_src"] and pt["teff_src"] != "member" else 0)
            P["lum"].append(rnd(pt["lum"], 6))
            P["main"].append(oix[pt["main"]["key"]])
            for o in pt["members"]:
                o["point"] = pi
            vs = [o["derived"]["V"] for o in pt["members"] if o["derived"]["V"] is not None]
            SKY_PTS.append({"pt": pi, "sys": si, "hips": pt["hips"], "xyz": list(xyz),
                            "V": -2.5 * math.log10(sum(10 ** (-0.4 * v) for v in vs)) if vs else None,
                            "members": [o["name"] for o in pt["members"]]})
        sid = uniq(s["name"])
        for o in s["members"]:
            a, dv, ph = o["astrometry"], o["derived"], o["phys"]
            O["id"].append(sid if len(s["members"]) == 1 else uniq(o["name"]))
            O["name"].append(o["name"]); O["cat"].append(None if o["name_catalog"] == o["name"] else o["name_catalog"]); O["sys"].append(si); O["pt"].append(o["point"])
            O["sp"].append(o["sptype"]["value"]); O["spRef"].append(kref(o["sptype"]["ref"]))
            O["spCombined"].append(o.get("combined_sptype"))
            O["group"].append(o["group"]); O["groupFromCategory"].append(1 if o["group_from_category"] else 0)
            for k in ("teff", "mass", "lum"):
                x = ph.get(k)
                O[k].append(rnd(x["v"], 6) if x else None)
                O[k + "Err"].append(rnd(x.get("e"), 6) if x else None)
                O[k + "Ref"].append(ref(x["ref"]) if x else -1)
                O[k + "Est"].append(1 if x and x.get("est") else 0)
            O["plx"].append(rnd(a["plx"], 4)); O["plxErr"].append(rnd(a["plx_err"], 4)); O["astRef"].append(kref(a["ref"]))
            # Gaia DR4 (shell_dr4), sparse: only objects matched to a DR4 source or following one. Which values it replaced
            # (DR4 provenance code, null = Kirkpatrick et al.'s), the values it replaced, and why a matched solution was not adopted
            d4o, h0 = o.get("dr4") or {}, (o.get("history") or [None])[0]
            follow = (o.get("dr4_follow") or {}).get("name")
            rva, dd = d4o.get("rv_alt"), o.get("dr4_donor_dispute")
            if d4o.get("sid") or follow or dd:
                kept = bool(d4o.get("src")) and not d4o.get("adopted")
                src = lambda x: code(x) if x and x.startswith("gaiadr4") else -1
                row = [src(a["src"]["plx"]), 1 if a["src"]["pos"].startswith("gaiadr4") else 0, src(a["src"]["rv"]), follow,
                       rnd(h0["plx"], 4) if h0 else None, rnd(h0["plx_err"], 4) if h0 else None,
                       # the DR4 source: null (or absent) = the same id as the object's Gaia (E)DR3 one, 0 = none matched
                       0 if not d4o.get("sid") else None if d4o["sid"] == o["gaia"] else d4o["sid"],
                       rnd(d4o["plx"], 4) if kept else None, rnd(d4o["plx_err"], 4) if kept else None,
                       code(d4o["reason"]) if kept else -1, code(d4o["src"]) if kept else -1,
                       # a DR4 radial velocity not adopted (shown on the card), and a disputed measurement this one copies
                       rnd(rva["rv"], 3) if rva else None, rnd(rva["rv_err"], 3) if rva else None,
                       code(rva["reason"]) if rva else -1, code(rva["src"]) if rva else -1,
                       dd["name"] if dd else None, rnd(dd["plx"], 4) if dd else None, rnd(dd["plx_err"], 4) if dd else None,
                       code(dd["reason"]) if dd else -1, code(dd["src"]) if dd else -1]
                while row and row[-1] in (None, -1):
                    row.pop()
                D4[str(len(O["name"]) - 1)] = row
            O["ra"].append(rnd(a["ra"], 6)); O["dec"].append(rnd(a["dec"], 6)); O["epoch"].append(None if a["epoch"] == 2016.0 else a["epoch"])
            O["pmra"].append(rnd(a["pmra"], 2)); O["pmdec"].append(rnd(a["pmdec"], 2))
            O["rv"].append(rnd(a["rv"], 2)); O["rvErr"].append(rnd(a["rv_err"], 2))
            O["V"].append(rnd(dv["V"], 2)); O["Vsrc"].append(ref(dv["V_src"])); O["G"].append(rnd(o["phot"]["G"], 2))
            O["naked"].append(None if dv["naked_eye"] is None else int(dv["naked_eye"]))
            O["con"].append(dv["constellation"]); O["sunCon"].append(dv["sun_constellation"])
            O["flags"].append(sum(b for f, b in flag_bits.items() if f in o["flags"]))
            # identifiers as written in the table (each carries its catalog prefix); the page builds search keys
            ids = [v for k, v in o["ids"].items() if k in ("GJ", "HIP", "HD", "2MASS", "WISE", "LHS", "Karmn", "HR")]
            if o["gaia"]:
                ids.append(f"{o['gaia_release'] or 'Gaia'} {o['gaia']}")
            if d4o.get("sid") and d4o["sid"] != o["gaia"]:
                ids.append(f"Gaia DR4 {d4o['sid']}")
            O["ids"].append("|".join(ids) or None)
        m = s["motion"]
        S["id"].append(sid); S["name"].append(s["name"]); S["cat"].append(None if s["catalog"] == s["name"] else s["catalog"]); S["primary"].append(oix[s["primary"]["key"]])
        S["n"].append(len(s["members"])); S["naked"].append(1 if s["naked"] else 0); S["jointV"].append(rnd(s["joint_V"], 2))
        S["v"].append(m["v"] if m else None); S["rv"].append(1 if m and m["rv"] else 0)
        S["accel"].append(1 if m and m["accel"] else 0)
        if m and m["pmNote"]:
            PMN[str(si)] = m["pmNote"]
        # closest approaches only for shell systems that come inside 10 pc within the time window (the
        # card says the others stay beyond 10 pc throughout it)
        S["approach"].append(m["approach"] if inside10(s) else None)
        S["kPlanets"].append(s["n_planets"])
    # planets (shell_planets), in the 10 pc map's page shape (refresh.assemble), and habitable zones for their hosts
    oid = {o["key"]: O["id"][k] for k, o in enumerate(order)}
    ssid = {o["key"]: S["id"][si] for si, s in enumerate(systems) for o in s["members"]}
    pl_out, hz = [], {}
    for p in planets or []:
        pl_out.append({"id": uniq(p["name"]), "name": p["name"], "host": oid[p["host"]], "system": ssid[p["host"]],
                       "status": p["status"], "note": p["note"], "method": p["method"], "year": p["disc_year"],
                       "discRef": p["disc_ref"], "a": [rnd(x, 7) for x in p["a_au"]], "aRef": p["a_ref"],
                       "period": [rnd(x, 8) for x in p["period_d"]], "periodRef": p["period_ref"], "ecc": rnd(p["ecc"], 3),
                       "mass": [rnd(x, 4) for x in p["mass_earth"]], "massKind": p["mass_kind"], "massRef": p["mass_ref"],
                       "radius": rnd(p["radius_earth"], 3), "src": p["src"], **pack_orbit(p, rnd),
                       **({"sameAs": oid[p["same_as"]]} if p.get("same_as") else {})})
    for o in order:
        t, L = o["phys"].get("teff"), o["phys"].get("lum")
        if planets and any(p["host"] == o["key"] for p in planets) and t and L:
            z = derive.hz_au(t["v"], L["v"])
            if z:
                hz[oid[o["key"]]] = {"inner": rnd(z[0], 5), "outer": rnd(z[1], 5), "est": bool(t.get("est") or L.get("est"))}
    return {"count": {"objects": len(order), "systems": len(systems), "points": len(P["sys"])},
            "planets": None if planets is None else pl_out, "planetsRetrieved": planets_retrieved, "hz": hz, "dr4": {**(dr4_meta or {}), "codes": d4codes, "rows": D4}, "pmNotes": PMN,
            "flagBits": flag_bits, "refs": refs, "objects": dict(O), "systems": dict(S), "points": dict(P)}


def inside10(s) -> bool:
    """Does the system's straight line come inside 10 pc within the time window?"""
    m = s["motion"]
    if not m or not m["rv"] or not m["approach"]:
        return False
    t = max(-motion.WINDOW_KYR, min(motion.WINDOW_KYR, m["approach"]["t"]))
    r = np.array(s["primary"]["derived"]["xyz_gal"]) + np.array(m["v"]) * motion.PC_PER_KYR * t
    return float(np.linalg.norm(r)) < 10


_NOT_DWARF = re.compile(r"(?<![A-Za-z])(?:I{1,3}|IV|Ia|Iab|Ib|IIIa|IIIb)(?:[-/](?:I{1,3}|IV|V|IIIb|IIIa))*(?![A-Za-z-])")


def not_dwarf(sptype: str | None) -> bool:
    """True for luminosity classes I to IV (giants and subgiants; "IV-V" and "V" count as dwarfs)."""
    if not sptype:
        return False
    return any(not re.search(r"(^|[-/])V$", m.group(0)) for m in _NOT_DWARF.finditer(sptype))


def _report(objs, systems, excluded, leaves, checks, stats) -> None:
    L = ["# The 10-20 pc shell", "",
         f"Kirkpatrick et al. (2024) leaves with 50 <= parallax < 100 mas, in systems with no member in the 10 pc census: "
         f"**{stats['objects']} objects in {stats['systems']} systems**, drawn as {stats['points']} points (members within "
         f"{ANCHOR_ARCSEC:g}\" share one). On the edge of 20 pc (parallax within 2 sigma of 50 mas): {stats['edge_20pc']}. "
         f"Naked-eye systems (V <= 6, own or combined light): {stats['naked_eye_systems']}.", "",
         f"Motion: {stats['motion']}.", "",
         ("Values: Kirkpatrick et al. (2024), with parallax, motion and position updated from Gaia DR4 where the 10 pc "
          f"stage's rule allows: {stats['dr4']} (see `shell_dr4.md`). " if stats["dr4"].get("applied") else
          "Values: Kirkpatrick et al. (2024) only; Gaia DR4 was not applied in this build. ") +
         f"Kirkpatrick's Gaia radial velocities with an error above {RV_ERR_MAX:g} km/s are not used.", ""]
    c = Counter(o["group"] for o in objs)
    L += ["## Class groups", "", ", ".join(f"{k or 'unknown'}: {v}" for k, v in c.most_common()), "",
          f"Objects with no spectral type of their own: {sum(1 for o in objs if not o['sptype']['value'])} "
          f"(of these, {sum(1 for o in objs if o.get('combined_sptype'))} sit at a point whose combined type is known).", ""]
    sx = [o for o in objs if "pos_sexagesimal_j2000" in o["flags"]]
    L += [f"## Positions read from the sexagesimal columns (J2000.0): {len(sx)}", "", ", ".join(o["name_catalog"] for o in sx), ""]
    L += [f"## Leaves left out: {len(excluded)}", "", "| leaf | system | parallax (mas) | reason |", "|---|---|---|---|"]
    for i, why in sorted(excluded, key=lambda x: (x[1], leaves[x[0]]["name"])):
        lf = leaves[i]
        L.append(f"| {lf['name']} | {lf['system_name']} | {lf['plx'] if lf['plx'] is not None else ''} | {why} |")
    L += ["", "## Parallax against Hipparcos (van Leeuwen 2007), shell stars with their own HIP number", "",
          f"{len(checks['hip'])} stars. Listed: differences over 5 sigma and 5 %.", "",
          "| star | V | Kirkpatrick (mas) | ref | Hipparcos (mas) | diff | sigma |", "|---|---|---|---|---|---|---|"]
    for o, h, d, z, frac in sorted(checks["hip"], key=lambda r: -abs(r[3])):
        if abs(z) > 5 and abs(frac) > 0.05:
            L.append(f"| {o['name_catalog']} | {h['V']:.2f} | {o['astrometry']['plx']:.2f} ± {o['astrometry']['plx_err'] or 0:.2f} | "
                     f"{o['astrometry']['ref']} | {h['plx']:.2f} ± {h['plx_err'] or 0:.2f} | {frac:+.1%} | {z:+.1f} |")
    nd = [o for o in objs if o.get("teff_not_estimated")]
    L += [f"## Giants and subgiants: no Teff from the dwarf table ({len(nd)})", "",
          "Their spectral type has luminosity class I to IV, so the Pecaut & Mamajek dwarf table does not apply: Teff, and a "
          "luminosity from a bolometric correction at that Teff, are left unknown (the dwarf table's value in brackets).", ""]
    L += [f"- {o['name_catalog']} ({o['sptype']['value']}): [{o['teff_not_estimated']:.0f} K]" for o in nd]
    L += [""]
    dropped = [o for o in objs if o.get("rv_dropped")]
    L += ["", f"## Gaia radial velocities not used for white dwarfs: {len(dropped)}", ""]
    L += [f"- {o['name_catalog']} ({o['sptype']['value'] or 'WD'}): {o['rv_dropped'][0]} ± {o['rv_dropped'][1]} km/s" for o in dropped]
    dis = [o for o in objs if o.get("rv_disagrees")]
    L += ["", f"## Radial velocities not shown, more than 100 km/s from the system's velocity source: {len(dis)}", ""]
    L += [f"- {o['name_catalog']}: {o['rv_disagrees'][0]} ± {o['rv_disagrees'][1]} km/s; {o['rv_disagrees'][2]}: "
          f"{o['rv_disagrees'][3]} km/s" for o in dis]
    fast = sorted((o for o in objs if o["astrometry"]["rv"] is not None and abs(o["astrometry"]["rv"]) > 150),
                  key=lambda o: -abs(o["astrometry"]["rv"]))
    L += ["", f"## Radial velocities above 150 km/s, for review: {len(fast)}", ""]
    L += [f"- {o['name_catalog']} ({o['sptype']['value'] or 'no type'}): {o['astrometry']['rv']} ± {o['astrometry']['rv_err']} km/s" for o in fast]
    near = [s for s in systems if inside10(s)]
    L += ["", f"## Shell systems that come inside 10 pc within ±{motion.WINDOW_KYR:g} thousand years: {len(near)}", ""]
    for s in sorted(near, key=lambda s: s["motion"]["approach"]["d"]):
        a = s["motion"]["approach"]
        L.append(f"- {s['name']}: {a['d']:.2f} pc at {a['t']:+.1f} thousand years")
    REPORT.write_text("\n".join(L) + "\n", encoding="utf-8")
