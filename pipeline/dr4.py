"""Gaia DR4 refresh of census astrometry, with a per-object report of what changed and why.

Matching: NSD dr3_source_id -> official dr3_neighbourhood probable match -> NSD SIMBAD name ->
cone search at J2017.5 (for objects without a Gaia ID; nearest source within 2" whose parallax
agrees with the census to 30 %).

Solution choice (our rule; the NSD paper gives none):
  NSD model: 'jrk' if jerk_tan_snr > 3, else 'acc' if accel_tan_snr > 3, else 'lin'.
  If no NSD row: gaia_source, parallax corrected by subtracting tentative_parallax_bias.
Adopt only if (a) the solution is valid, (b) its parallax error is <= the census error, and
(c) it does not disagree with the census by > 5 sigma AND > 5 % (a red flag for a corrupted
binary solution; such cases are kept at census values and listed for review).
Old values are always kept in the object's history."""
from __future__ import annotations

import math
from pathlib import Path

from .census import f
from .names import search_keys
from .sources.gaia_dr4 import DR4_EPOCH, propagate

REPORT = Path(__file__).resolve().parent / "reports" / "dr4_changes.md"


def _sep(a, b):
    dra = (a[0] - b[0] + 180) % 360 - 180
    return math.hypot(dra * math.cos(math.radians(a[1])), a[1] - b[1]) * 3600


def _nsd_choice(rows: dict) -> tuple[dict, str, bool]:
    """rows: model_type -> row. Returns (row, model, consistent)."""
    lin, acc, jrk = rows.get("lin"), rows.get("acc"), rows.get("jrk")
    model = "lin"
    if jrk and (f(jrk["jerk_tan_snr"]) or 0) > 3:
        model = "jrk"
    elif acc and (f(acc["accel_tan_snr"]) or 0) > 3:
        model = "acc"
    plx = [f(r["parallax"]) for r in rows.values()]
    err = max(f(r["parallax_error"]) or 0 for r in rows.values())
    consistent = (max(plx) - min(plx)) <= 3 * err if err else True
    return rows[model], model, consistent


RV_ERR_MAX = 10.0   # km/s: a DR4 radial velocity less precise than this is not adopted


def rv_rule(old, old_err, new, new_err):
    """Whether a DR4 radial velocity replaces the census one (ours, stated in the DR4 report)."""
    if new_err is None or new_err > RV_ERR_MAX:
        return False, f"not adopted: DR4 radial-velocity error {'unknown' if new_err is None else f'{new_err:.1f}'} km/s exceeds {RV_ERR_MAX:g}"
    if old is None:
        return True, "adopted"
    comb = math.hypot(new_err, old_err or 0)
    if abs(new - old) > max(5 * comb, 2.0):
        return False, f"not adopted: differs from the census value {old:+.2f} km/s by {new - old:+.1f} km/s ({abs(new - old) / comb:.0f}σ): needs review"
    if old_err is not None and new_err > old_err:
        return False, f"not adopted: less precise than the census value ({new_err:.2f} > {old_err:.2f} km/s)"
    return True, "adopted"


def run(objects: dict, d: dict, overrides: list[dict], meta: dict) -> dict:
    rows, rv_rows, stats, _ = adopt(objects.values(), d, order=lambda o: o["reyle_nb_obj"])

    # curated overrides last (explicit, cited)
    ov_rows = []
    for ov in overrides:
        for o in objects.values():
            if o["name_catalog"] in ov["match"]:
                a = o["astrometry"]
                o["history"].append({"src": a["src"]["plx"], "plx": a["plx"], "plx_err": a["plx_err"]})
                ov_rows.append((o, a["plx"], a["plx_err"], a["src"]["plx"], ov))
                a["plx"], a["plx_err"] = ov["plx"], ov["plx_err"]
                a["src"]["plx"] = f"curated:{ov['ref']}"
                stats["override"] += 1

    _report(rows, ov_rows, stats, d, meta, rv_rows)
    return stats


def adopt(objects, d: dict, *, order, edges=(100.0,), claimed: dict | None = None):
    """Match objects to DR4 sources and adopt DR4 astrometry by the rule in the module docstring.

    objects: census-shaped dicts (key, name_catalog, system, ids.gaia_edr3/simbad/reyle, phot.G/V,
    astrometry with src, history, flags). d: gaia_dr4.load()-shaped tables; d["xm"] and d["cones"]
    are the ones for these objects. order: sort key for a stable report. edges: parallaxes (mas) whose
    crossing by a kept DR4 value flags the object `dr4_disagrees`. claimed: DR4 source id -> name of
    objects already matched elsewhere (another stage), which these objects may not take.
    Returns (rows, rv_rows, stats, used_sid)."""
    objects = list(objects)
    nsd_by_sid: dict[str, dict] = {}
    for r in d["nsd"]:
        nsd_by_sid.setdefault(r["source_id"], {})[r["model_type"]] = r
    nsd_by_dr3 = {next(iter(m.values()))["dr3_source_id"]: sid for sid, m in nsd_by_sid.items()
                  if next(iter(m.values()))["dr3_source_id"]}
    nsd_by_name = {}
    for sid, m in nsd_by_sid.items():
        for k in search_keys(next(iter(m.values()))["simbad"]):
            nsd_by_name.setdefault(k, []).append(sid)
    xm = {r["dr3_source_id"]: r for r in d["xm"] if r["probable_match"] == "true"}
    gs = {r["source_id"]: r for r in d["nsd_gs"]}
    gs.update({r["dr4_source_id"]: {**r, "source_id": r["dr4_source_id"]} for r in xm.values()})
    cones: dict[str, list] = {}
    for r in d["cones"]:
        cones.setdefault(r["target_key"], []).append(r)
        gs.setdefault(r["source_id"], r)

    rows, used_sid = [], dict(claimed or {})
    stats = {"matched": 0, "adopted": 0, "kept": 0, "no_match": 0, "override": 0}
    rv_rows = []
    # Pass A: identifier/name matches for everyone, so a cone match can never take a source
    # that belongs to another component by ID.
    chosen: dict[str, tuple[str, str]] = {}
    for o in objects:
        e3 = o["ids"]["gaia_edr3"]
        if e3 and e3 in nsd_by_dr3:
            chosen[o["key"]] = (nsd_by_dr3[e3], "NSD dr3_source_id")
        elif e3 and e3 in xm:
            chosen[o["key"]] = (xm[e3]["dr4_source_id"], "dr3_neighbourhood")
        else:
            for k in search_keys(o["ids"]["simbad"], o["ids"]["reyle"]):
                if len(nsd_by_name.get(k, [])) == 1:
                    chosen[o["key"]] = (nsd_by_name[k][0], "NSD name")
                    break
    id_claimed = {sid for sid, _ in chosen.values()} | set(used_sid)
    # Pass B: cones. Census positions are sometimes the system's position repeated for every
    # member; such objects need a magnitude that agrees with the Gaia source.
    pos_count: dict[tuple, int] = {}
    for o in objects:
        k = (o["system"], o["astrometry"]["ra"], o["astrometry"]["dec"])
        pos_count[k] = pos_count.get(k, 0) + 1
    for o in objects:
        a = o["astrometry"]
        if o["key"] in chosen or o["key"] not in cones or not a["plx"]:
            continue
        shared = pos_count[(o["system"], a["ra"], a["dec"])] > 1
        mag = o["phot"]["G"] if o["phot"]["G"] is not None else o["phot"]["V"]
        ok = []
        for c in cones[o["key"]]:
            p = f(c["parallax"])
            if p is None or abs(p - a["plx"]) > 0.3 * a["plx"] or c["source_id"] in id_claimed:
                continue
            if shared:
                g = f(c["phot_g_mean_mag"])
                if mag is None or g is None or abs(g - mag) > 1.0:
                    continue
            s = _sep((f(c["ra"]), f(c["dec"])), (f(c["target_ra"]), f(c["target_dec"])))
            if s < 2.0:
                ok.append((s, c["source_id"]))
        if ok:
            chosen[o["key"]] = (min(ok)[1], f"cone ({min(ok)[0]:.2f}\" at J2017.5)")

    for o in sorted(objects, key=order):
        a = o["astrometry"]
        e3 = o["ids"]["gaia_edr3"]
        sid, how = chosen.get(o["key"], (None, None))
        if sid in used_sid:  # two census objects claiming one DR4 source (unresolved pair)
            rows.append((o, None, None, f"DR4 source {sid} already matched to {used_sid[sid]}", False))
            o["ids"]["gaia_dr4"] = None
            stats["no_match"] += 1
            continue
        if sid is None:
            reason = "no Gaia ID and no DR4 source in the cone" if not e3 else "no probable DR4 match"
            rows.append((o, None, None, reason, False))
            stats["no_match"] += 1
            continue
        used_sid[sid] = o["name_catalog"]
        o["ids"]["gaia_dr4"] = sid
        o["dr4_match"] = how
        stats["matched"] += 1

        if sid in nsd_by_sid:
            r, model, consistent = _nsd_choice(nsd_by_sid[sid])
            sol = {"src": f"gaiadr4_nsd:{model}", "plx": f(r["parallax"]), "plx_err": f(r["parallax_error"]),
                   "ra": f(r["ra"]), "dec": f(r["dec"]), "pmra": f(r["pmra"]), "pmdec": f(r["pmdec"]),
                   "pmra_err": f(r["pmra_error"]), "pmdec_err": f(r["pmdec_error"]),
                   "rv": f(r["rv_spect"]), "rv_err": f(r["rv_spect_tot_error"]),
                   "rv_src": ("gaiadr4_nsd:rv_spect (" + r["rv_ref"] + ")") if r["rv_spect"] else None,
                   "valid": consistent or model != "lin",
                   "why_invalid": "the three NSD models disagree by > 3σ and none is significant",
                   "nsd": {"model": model, "consistent": consistent,
                           "teff": [f(r["teff"]), f(r["teff_error"]), r["teff_ref"]],
                           "radius": [f(r["radius"]), f(r["radius_error"]), r["radius_ref"]],
                           "mass": [f(r["mass"]), f(r["mass_error"]), r["mass_ref"]],
                           "plx_models": {m: f(x["parallax"]) for m, x in nsd_by_sid[sid].items()}}}
            g = gs.get(sid)
        else:
            g = gs.get(sid)
            if g is None or not g.get("parallax"):
                rows.append((o, None, None, "DR4 source has no parallax", False))
                continue
            bias = f(g["tentative_parallax_bias"]) or 0.0
            ruwe = f(g["ruwe"])
            flag = g["unreliable_astrometry"]
            sol = {"src": "gaiadr4_gaia_source", "plx": f(g["parallax"]) - bias, "plx_err": f(g["parallax_error"]),
                   "ra": f(g["ra"]), "dec": f(g["dec"]), "pmra": f(g["pmra"]), "pmdec": f(g["pmdec"]),
                   "pmra_err": f(g["pmra_error"]), "pmdec_err": f(g["pmdec_error"]),
                   "rv": f(g["radial_velocity"]), "rv_err": f(g["radial_velocity_error"]),
                   "rv_src": "gaiadr4_gaia_source" if g["radial_velocity"] else None,
                   "valid": flag == "false" or (flag in ("", None) and ruwe is not None and ruwe < 1.4),
                   "why_invalid": f"unreliable_astrometry={flag or 'blank'}, RUWE={ruwe}"}
        if g is not None:
            o["phot"]["G_dr4"] = f(g.get("phot_g_mean_mag"))
            o["phot"]["BP_dr4"] = f(g.get("phot_bp_mean_mag"))
            o["phot"]["RP_dr4"] = f(g.get("phot_rp_mean_mag"))
            o["ruwe_dr4"] = f(g.get("ruwe"))
        if "nsd" in sol:
            o["nsd"] = sol["nsd"]

        old_err = a["plx_err"]
        new, olde = sol["plx"], old_err
        comb = math.hypot(sol["plx_err"] or 0, olde or 0)
        delta = new - a["plx"]
        nsig = abs(delta) / comb if comb else float("inf")
        big = nsig > 5 and abs(delta) / a["plx"] > 0.05
        better = olde is None or (sol["plx_err"] is not None and sol["plx_err"] <= olde)
        if not sol["valid"]:
            take, reason = False, "not adopted: " + sol["why_invalid"]
        elif big:
            take, reason = False, f"not adopted: differs from census by {nsig:.0f}σ ({100 * delta / a['plx']:+.1f} %): needs review"
        elif not better:
            take, reason = False, f"not adopted: DR4 error {sol['plx_err']:.3f} > census {olde:.3f} mas"
        else:
            take, reason = True, "adopted"
        if take:
            o["history"].append({"src": a["src"]["plx"], "plx": a["plx"], "plx_err": a["plx_err"],
                                 "pmra": a["pmra"], "pmdec": a["pmdec"], "rv": a["rv"], "epoch": a["epoch"]})
            a.update({k: sol[k] for k in ("plx", "plx_err", "ra", "dec", "pmra", "pmdec", "pmra_err", "pmdec_err")})
            a["epoch"] = DR4_EPOCH
            a["src"].update({"plx": sol["src"], "pm": sol["src"], "pos": sol["src"]})
            if sol["rv"] is not None:
                use, why_rv = rv_rule(a["rv"], a["rv_err"], sol["rv"], sol["rv_err"])
                if use:
                    a["rv"], a["rv_err"] = sol["rv"], sol["rv_err"]
                    a["src"]["rv"] = sol["rv_src"]
                elif "less precise" not in why_rv:   # the routine case (census more precise) is not listed
                    o["rv_alt"] = {"rv": sol["rv"], "rv_err": sol["rv_err"], "src": sol["rv_src"], "reason": why_rv}
                    rv_rows.append((o, sol, why_rv))
            stats["adopted"] += 1
        else:
            stats["kept"] += 1
            o["dr4_alt"] = {"plx": sol["plx"], "plx_err": sol["plx_err"], "src": sol["src"], "reason": reason}
            # DR4 disagreeing about which side of 10 pc the object sits on is surfaced in the app
            if any((sol["plx"] < e) != (a["plx"] < e) for e in edges):
                o["flags"].append("dr4_disagrees")
        rows.append((o, sol, delta, reason, take))
    return rows, rv_rows, stats, used_sid


def _fmt(x, n=3):
    return "" if x is None else f"{x:.{n}f}"


def _report(rows, ov_rows, stats, d, meta, rv_rows=()):
    L = ["# Gaia DR4 changes to census astrometry", "",
         f"Generated {meta['built']}. Gaia DR4 tables retrieved {d['retrieved']}. DR4 reference epoch J2017.5.", "",
         "Rule (ours, stated in `pipeline/dr4.py`): NSD model `jrk` if jerk S/N > 3, else `acc` if "
         "acceleration S/N > 3, else `lin`; otherwise `gaia_source` with the published parallax bias "
         "subtracted. Adopted only if valid, at least as precise as the census value, and not in "
         "> 5σ and > 5 % disagreement with it. Previous values are kept in each object's `history`.", "",
         f"Radial velocities from DR4 come with adopted astrometry only if their error is at most {RV_ERR_MAX:g} km/s "
         "and they are not more than 5σ (and 2 km/s) from the census value, nor less precise than it.", "",
         "## Summary", "",
         f"- Census objects matched to a DR4 source: {stats['matched']}",
         f"- DR4 astrometry adopted: {stats['adopted']}",
         f"- Matched but census value kept: {stats['kept']}",
         f"- No DR4 match: {stats['no_match']}",
         f"- Curated overrides applied: {stats['override']}", ""]

    def tab(head, rs):
        L.append("| " + " | ".join(head) + " |")
        L.append("|" + "---|" * len(head))
        L.extend("| " + " | ".join(str(c).replace("|", "/") for c in r) + " |" for r in rs)
        L.append("")

    kept = [r for r in rows if r[1] is not None and not r[4]]
    L += ["## Matched, not adopted (review these)", ""]
    tab(["object", "census plx", "± ", "DR4 plx", "±", "DR4 solution", "Δ (mas)", "reason"],
        [(o["name_catalog"], _fmt(o["astrometry"]["plx"]), _fmt(o["astrometry"]["plx_err"]), _fmt(s["plx"]),
          _fmt(s["plx_err"]), s["src"], f"{dl:+.3f}", why) for o, s, dl, why, _ in kept])
    cross = [r for r in rows if r[1] is not None and (r[1]["plx"] < 100) != ((r[0]["history"][-1]["plx"] if r[4] and r[0]["history"] else r[0]["astrometry"]["plx"]) < 100)]
    L += ["## DR4 puts the object on the other side of 10 pc", "",
          "Membership is not changed automatically. Adopted rows move the object across the line in the app "
          "(it is then flagged as on the edge); kept rows are flagged `dr4_disagrees`.", ""]
    tab(["object", "census plx", "DR4 plx", "±", "solution", "adopted?"],
        [(o["name_catalog"], _fmt((o["history"][-1]["plx"] if a and o["history"] else o["astrometry"]["plx"])),
          _fmt(s["plx"]), _fmt(s["plx_err"]), s["src"], "yes" if a else "no") for o, s, dl, why, a in cross])
    L += ["## No DR4 match", "", "Expected for the brightest stars (Sirius A, Procyon A, Altair, Fomalhaut A, Vega, "
          "α Cen A/B), close companions Gaia does not resolve, and brown dwarfs too faint for Gaia.", ""]
    tab(["object", "class", "census plx", "reason"],
        [(o["name_catalog"], o["reyle_cat"], _fmt(o["astrometry"]["plx"]), why) for o, s, dl, why, a in rows if s is None])
    L += ["## Curated overrides", ""]
    tab(["object", "previous plx", "±", "previous source", "new plx", "±", "ref", "reason"],
        [(o["name_catalog"], _fmt(p), _fmt(e), src, ov["plx"], ov["plx_err"], ov["ref"], " ".join(ov["reason"].split()))
         for o, p, e, src, ov in ov_rows])
    L += ["## DR4 radial velocities not adopted (review these)", "",
          "The census radial velocity (or none) is kept; the DR4 value is shown in the object's sources.", ""]
    tab(["object", "census RV", "±", "census source", "DR4 RV", "±", "DR4 source", "reason"],
        [(o["name_catalog"], _fmt(o["astrometry"]["rv"]), _fmt(o["astrometry"]["rv_err"]), o["astrometry"]["src"].get("rv"),
          _fmt(sl["rv"]), _fmt(sl["rv_err"]), sl["rv_src"], why) for o, sl, why in rv_rows])
    ad = [r for r in rows if r[4]]
    L += ["## Adopted (all)", ""]
    tab(["object", "old plx", "±", "old source", "DR4 plx", "±", "solution", "Δ (mas)", "Δ/σ_old"],
        [(o["name_catalog"], _fmt(o["history"][-1]["plx"]), _fmt(o["history"][-1]["plx_err"]),
          o["history"][-1]["src"], _fmt(s["plx"]), _fmt(s["plx_err"]), s["src"], f"{dl:+.3f}",
          f"{abs(dl) / o['history'][-1]['plx_err']:.1f}" if o["history"][-1]["plx_err"] else "")
         for o, s, dl, why, a in ad])
    REPORT.write_text("\n".join(L), encoding="utf-8")
