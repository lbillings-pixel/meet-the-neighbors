"""Triage of the Gaia DR4 full-sky parallax > 95 mas scan into a review list of possible
neighbors missing from the census. Nothing here is ever added to the data automatically."""
from __future__ import annotations

import csv
import math
from pathlib import Path

from .census import f
from .sources.gaia_dr4 import DR4_EPOCH, SCAN_DIR, propagate

REPORT = Path(__file__).resolve().parent / "reports" / "dr4_new_candidates.md"
TIER_B_CSV = SCAN_DIR / "tier_b.csv"


def _ms_mg(mam_rows):
    pts = sorted((r["Bp-Rp"], r["M_G"]) for r in mam_rows if r.get("Bp-Rp") is not None and r.get("M_G") is not None)
    def at(x):
        if x < pts[0][0] or x > pts[-1][0]:
            return None
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            if x0 <= x <= x1:
                return y0 + (y1 - y0) * (x - x0) / (x1 - x0) if x1 > x0 else y0
        return None
    return at


def run(scan_rows: list[dict] | None, objects: dict, mam_rows: list[dict], meta: dict) -> dict:
    if scan_rows is None:
        REPORT.write_text("# Gaia DR4 objects with parallax > 100 mas not in the census\n\n"
                          "The full-sky scan has not been run. Run `uv run python -m pipeline.refresh --dr4-scan`.\n",
                          encoding="utf-8")
        return {"ran": False}
    known = {o["ids"].get("gaia_dr4") for o in objects.values()} - {None}
    pos = []
    for o in objects.values():
        a = o["astrometry"]
        if a["ra"] is not None:
            pos.append(propagate(a["ra"], a["dec"], a["pmra"] or 0, a["pmdec"] or 0, a["epoch"] or 2016.0, DR4_EPOCH))
    pos.sort(key=lambda p: p[1])
    decs = [p[1] for p in pos]
    import bisect

    def near_census(ra, dec, r_arcsec=10):
        i = bisect.bisect_left(decs, dec - r_arcsec / 3600)
        while i < len(pos) and pos[i][1] <= dec + r_arcsec / 3600:
            dra = (pos[i][0] - ra + 180) % 360 - 180
            if math.hypot(dra * math.cos(math.radians(dec)), pos[i][1] - dec) * 3600 < r_arcsec:
                return True
            i += 1
        return False

    ms = _ms_mg(mam_rows)
    counts = {"total": len(scan_rows), "plx100": 0, "known": 0, "flag_false": 0, "flag_blank": 0, "flag_true": 0}
    tier_a, tier_b, no_colour, rest = [], [], [], 0
    for r in scan_rows:
        plx = f(r["parallax"])
        counts["flag_" + (r["unreliable_astrometry"] or "blank")] = counts.get("flag_" + (r["unreliable_astrometry"] or "blank"), 0) + 1
        if plx is None or plx <= 100:
            continue
        counts["plx100"] += 1
        if r["source_id"] in known or near_census(f(r["ra"]), f(r["dec"])):
            counts["known"] += 1
            continue
        err = f(r["parallax_error"])
        pm = math.hypot(f(r["pmra"]) or 0, f(r["pmdec"]) or 0)
        vt = 4.74047 * pm / plx
        g, bprp = f(r["phot_g_mean_mag"]), f(r["bp_rp"])
        ok = err and plx / err > 10 and plx < 768.5 and 5 <= vt <= 300
        cmd = "no color"
        if ok and g is not None and bprp is not None:
            mg = g + 5 * math.log10(plx / 100)
            m0 = ms(bprp)
            if m0 is not None and -2.5 <= mg - m0 <= 3.0:
                cmd = "main sequence"
            elif -0.6 <= bprp <= 2.0 and 10 <= mg <= 17 and (m0 is None or mg - m0 > 3.0):
                cmd = "white-dwarf region"
            else:
                cmd = "implausible"
                ok = False
        row = {**r, "vtan": vt, "pm": pm, "cmd": cmd}
        if not ok:
            rest += 1
        elif (r["unreliable_astrometry"] or "") in ("false", ""):
            tier_a.append(row)
        elif cmd == "no color":
            no_colour.append(row)
        else:
            tier_b.append(row)
    tier_b.sort(key=lambda r: -f(r["parallax"]))
    TIER_B_CSV.parent.mkdir(parents=True, exist_ok=True)
    with open(TIER_B_CSV, "w", newline="", encoding="utf-8") as fh:
        allb = [dict(x, tier="B") for x in tier_b] + [dict(x, tier="C") for x in no_colour]
        if allb:
            w = csv.DictWriter(fh, list(allb[0].keys()))
            w.writeheader()
            w.writerows(allb)

    L = ["# Gaia DR4 objects with parallax > 100 mas that are not in the census", "",
         f"Generated {meta['built']} from the cached full-sky scan ({meta['scan_retrieved']}).",
         "**For review only. Nothing here is added to the map.** To add an object after checking it, "
         "put it in `data/additions.yaml` with a citation.", "",
         "## How the list was cut", "",
         f"- DR4 `gaia_source` rows with parallax > 95 mas: **{counts['total']:,}** "
         f"(`unreliable_astrometry` false: {counts.get('flag_false', 0):,}; blank: {counts.get('flag_blank', 0):,}; "
         f"true: {counts.get('flag_true', 0):,}).",
         f"- Of those with parallax > 100 mas ({counts['plx100']:,}), {counts['known']:,} are census objects "
         "(matched DR4 ID, or within 10″ of a census position at J2017.5).",
         "- Plausibility, applied to the rest: parallax/error > 10; parallax below Proxima's; tangential "
         "velocity 5–300 km/s; and where BP−RP exists, absolute G within −2.5/+3.0 mag of the Pecaut & Mamajek "
         "main sequence or inside a loose white-dwarf region.",
         f"- **Tier A** (plausible, astrometry not flagged unreliable): **{len(tier_a)}**",
         f"- **Tier B** (flagged unreliable, but passes the color–magnitude test): **{len(tier_b)}** (top 200 "
         "below; all in `data/raw/gaia_dr4_scan/tier_b.csv`)",
         f"- **Tier C** (flagged unreliable and no BP−RP color, so untestable): {len(no_colour):,} (CSV only)",
         f"- Implausible or too uncertain: {rest:,}", "",
         "Almost all DR4 sources above 100 mas are spurious solutions in crowded fields toward the Galactic bulge "
         "(note the clustering near RA 17–19 h, Dec −20° to −35° below).", ""]

    def tab(rows):
        L.append("| Gaia DR4 source_id | RA | Dec | parallax (mas) | ± | G | BP−RP | v_tan (km/s) | RUWE | flag | CMD | astrometry origin |")
        L.append("|---|---|---|---|---|---|---|---|---|---|---|---|")
        for r in rows:
            L.append(f"| {r['source_id']} | {f(r['ra']):.5f} | {f(r['dec']):.5f} | {f(r['parallax']):.2f} | "
                     f"{f(r['parallax_error']):.3f} | {r['phot_g_mean_mag'][:6]} | {r['bp_rp'][:5]} | {r['vtan']:.0f} | "
                     f"{r['ruwe'][:5]} | {r['unreliable_astrometry'] or 'blank'} | {r['cmd']} | {r['astrometry_origin']} |")
        L.append("")
    L += ["## Tier A", ""]
    tab(tier_a) if tier_a else L.append("None.\n")
    L += ["## Tier B (top 200 by parallax)", ""]
    tab(tier_b[:200]) if tier_b else L.append("None.\n")
    REPORT.write_text("\n".join(L), encoding="utf-8")
    return {"ran": True, "tier_a": len(tier_a), "tier_b": len(tier_b), "tier_c": len(no_colour), **counts}
