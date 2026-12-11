"""Gaia DR4 for the 10-20 pc layer, by the 10 pc stage's rules (dr4.adopt).

Each shell object is matched to a DR4 source (Gaia id through dr3_neighbourhood, the nearest-stars
table by id or name, else a 6" cone at J2017.5 with the 10 pc stage's checks), and DR4 parallax and
motion replace Kirkpatrick et al.'s only when the solution is valid, at least as precise, and not in
> 5 sigma and > 5 % disagreement; a DR4 radial velocity comes along only under dr4.rv_rule. A DR4
source already matched to a 10 pc object cannot be taken. Kirkpatrick's values are kept in history.

Copied values. Kirkpatrick marks a parallax measured for another member and used for this one with '*'
(746 shell leaves): mostly the components of an unresolved pair whose row ('LP 362-29 BC') carries the
Gaia measurement. Where this object has no adopted DR4 solution of its own, it follows the member its
value was copied from (the nearest parent row with the same parallax and its own reference, else the
one other leaf in the system with the same parallax and its own reference) when that member's DR4
solution was adopted: parallax and proper motion, and the position too where it was the same position.
Otherwise it keeps Kirkpatrick's value, and the system's members can then disagree slightly.

Membership of the layer is not changed (it stays Kirkpatrick's 50 <= parallax < 100 mas). A DR4 value
on the other side of 20 pc marks the object as on the edge of 20 pc; one inside 10 pc is flagged and
listed for review, never moved into the vetted map."""
from __future__ import annotations

import math
from pathlib import Path

from . import dr4
from .census import f
from .shell import _ancestors, _hip

REPORT = Path(__file__).resolve().parent / "reports" / "shell_dr4.md"
DR3_RELEASES = ("Gaia EDR3", "Gaia DR3")



def _proxy(key, row_ix, name, system, gaia, release, gj, phot, ast):
    return {"key": key, "_row": row_ix, "name_catalog": name, "system": system,
            "ids": {"gaia_edr3": gaia if release in DR3_RELEASES else None, "simbad": name, "reyle": gj},
            "phot": phot, "astrometry": ast, "history": [], "flags": []}


def _ast(plx, plx_err, ra, dec, epoch, pmra, pmdec, rv, rv_err, src):
    return {"plx": plx, "plx_err": plx_err, "ra": ra, "dec": dec, "epoch": epoch, "pmra": pmra, "pmdec": pmdec,
            "pmra_err": None, "pmdec_err": None, "rv": rv, "rv_err": rv_err,
            "src": {"plx": src, "pm": src, "pos": src, "rv": "k24:Gaia_RV" if rv is not None else None}}


def donor(o: dict, leaves: list[dict], rows: list[dict], by_sys: dict) -> tuple[str, int] | None:
    """Where a '*' parallax was copied from: ('row', row index) for a parent row with the same value and its
    own reference, else ('leaf', key) for the one other shell leaf in the system with both."""
    lf = leaves[o["leaf"]]
    if "*" not in (lf["PlxPMRef"] or ""):
        return None
    for j in _ancestors(rows, lf["row"], lf["system_row"]):
        r = rows[j]
        if f(r["Parallax (mas)"]) == lf["plx"] and r["PlxPMRef"] and "*" not in r["PlxPMRef"]:
            return ("row", j)
    sib = [m for m in by_sys[lf["system_row"]] if m is not o and m["astrometry"]["plx"] == lf["plx"]
           and "*" not in (leaves[m["leaf"]]["PlxPMRef"] or "")]
    return ("leaf", sib[0]["key"]) if len(sib) == 1 else None


def apply(objs: list[dict], leaves: list[dict], rows: list[dict], d4: dict | None, claimed: dict) -> dict:
    """Mutates each object's astrometry (and history, `dr4`, `dr4_follow`). d4: gaia_dr4.load() merged with
    gaia_dr4.load_shell() ('xm', 'cones' replaced by the layer's), or None. Returns stats; writes the report."""
    for o in objs:
        lf = leaves[o["leaf"]]
        a = o["astrometry"]
        src = "k24:" + (a["ref"] or "")
        o["astrometry"] = {**_ast(a["plx"], a["plx_err"], a["ra"], a["dec"], a["epoch"], a["pmra"], a["pmdec"],
                                  a["rv"], a["rv_err"], src), "ref": a["ref"]}
        o["history"] = []
        o["plx_k24"] = lf["plx"]
    if d4 is None:
        REPORT.write_text("# Gaia DR4 for the 10-20 pc layer\n\nNot applied in this build (no DR4 snapshots for the "
                          "layer, or --no-dr4): the layer shows Kirkpatrick et al. (2024) values only.\n", encoding="utf-8")
        return {"applied": False}

    by_sys: dict[int, list] = {}
    for o in objs:
        by_sys.setdefault(leaves[o["leaf"]]["system_row"], []).append(o)
    proxies = {}
    for o in objs:
        lf = leaves[o["leaf"]]
        proxies[o["key"]] = _proxy(o["key"], lf["row"], lf["name"], lf["system_row"], lf["gaia"], lf["gaia_release"],
                                   lf["ids"].get("GJ"), {"G": o["phot"]["G"], "V": o["phot"]["V"]}, o["astrometry"])
    donors, groups = {}, {}
    for o in objs:
        dn = donor(o, leaves, rows, by_sys)
        if dn is None:
            continue
        donors[o["key"]] = dn
        kind, j = dn
        if kind == "row" and j not in groups:
            r = rows[j]
            g = r["Gaia"].split()
            ra, dec, ep = f(r["RA (deg)"]), f(r["Dec (deg)"]), f(r["Epoch"])
            if ra is None:   # a group row with no position of its own takes its first leaf child's
                ra, dec, ep = o["astrometry"]["ra"], o["astrometry"]["dec"], o["astrometry"]["epoch"]
            name = r["DefaultName"].lstrip("-").strip()
            groups[j] = _proxy(f"k24row-{j}", j, name, leaves[o["leaf"]]["system_row"], g[-1] if g else None,
                               " ".join(g[:2]) if g else None, r["GJ"] or None,
                               {"G": f(r["G (mag)"]), "V": None},
                               _ast(f(r["Parallax (mas)"]), f(r["Parallax_unc (mas)"]), ra, dec, ep,
                                    f(r["PMRA (mas/yr)"]), f(r["PMDec (mas/yr)"]), None, None, "k24:" + r["PlxPMRef"]))
    k24_pos = {p["key"]: (p["astrometry"]["ra"], p["astrometry"]["dec"]) for p in [*proxies.values(), *groups.values()]}
    every = [*proxies.values(), *groups.values()]
    rows_out, rv_rows, stats, _ = dr4.adopt(every, d4, order=lambda p: p["_row"], edges=(50.0, 100.0), claimed=claimed)
    res = {r[0]["key"]: r for r in rows_out}

    stats.update({"followed": 0, "group_rows": len(groups), "copied": len(donors)})
    for o in objs:
        p = proxies[o["key"]]
        _, sol, _, why, took = res.get(p["key"], (None, None, None, "not considered", False))
        o["history"] = p["history"]
        o["dr4"] = {"sid": p["ids"].get("gaia_dr4"), "how": p.get("dr4_match"), "src": sol["src"] if sol else None,
                    "plx": sol["plx"] if sol else None, "plx_err": sol["plx_err"] if sol else None,
                    "adopted": took, "reason": why, "rv_alt": p.get("rv_alt")}
    for o in objs:
        if o["dr4"]["adopted"] or o["key"] not in donors:
            continue
        kind, j = donors[o["key"]]
        dp = groups.get(j) if kind == "row" else proxies.get(j)
        if dp is not None and not dp["history"]:
            # the measurement this object copies is one DR4 disputes (kept by the rule): the card says so
            alt = dp.get("dr4_alt")
            if alt and "needs review" in alt["reason"]:
                o["dr4_donor_dispute"] = {"name": dp["name_catalog"], "plx": alt["plx"], "plx_err": alt["plx_err"],
                                          "src": alt["src"], "reason": alt["reason"]}
        if dp is None or not dp["history"]:
            continue
        a, da = o["astrometry"], dp["astrometry"]
        o["history"].append({"src": a["src"]["plx"], "plx": a["plx"], "plx_err": a["plx_err"], "pmra": a["pmra"],
                             "pmdec": a["pmdec"], "rv": a["rv"], "epoch": a["epoch"]})
        for k in ("plx", "plx_err", "pmra", "pmdec", "pmra_err", "pmdec_err"):
            a[k] = da[k]
        a["src"]["plx"] = a["src"]["pm"] = da["src"]["plx"]
        if k24_pos[o["key"]] == k24_pos[dp["key"]]:
            a["ra"], a["dec"], a["epoch"] = da["ra"], da["dec"], da["epoch"]
            a["src"]["pos"] = da["src"]["pos"]
        o["dr4_follow"] = {"name": dp["name_catalog"], "sid": dp["ids"].get("gaia_dr4"), "row": kind == "row"}
        stats["followed"] += 1

    _report(objs, groups, res, rv_rows, stats, d4)
    return {"applied": True, **stats}


def _fmt(x, n=3):
    return "" if x is None else f"{x:.{n}f}"


def _report(objs, groups, res, rv_rows, stats, d4) -> None:
    L = ["# Gaia DR4 for the 10-20 pc layer", "",
         f"Gaia DR4 tables for the layer retrieved {d4['retrieved']}. Rules: as for the 10 pc map "
         "(`pipeline/dr4.py`, see `dr4_changes.md`), with the layer's own matching inputs; see `pipeline/shell_dr4.py` "
         "for the rule on copied (`*`) parallaxes. Membership of the layer is not changed.", "",
         "## Summary", "",
         f"- Objects and group rows matched to a DR4 source: {stats['matched']} (group rows considered: {stats['group_rows']})",
         f"- DR4 astrometry adopted: {stats['adopted']}",
         f"- Matched but Kirkpatrick et al.'s value kept: {stats['kept']}",
         f"- No DR4 match: {stats['no_match']}",
         f"- Objects with a copied (`*`) parallax: {stats['copied']}; now following their donor's adopted DR4 value: "
         f"{stats['followed']}", ""]
    ad = [o for o in objs if o["dr4"]["adopted"]]
    z = sorted((o["astrometry"]["plx"] - o["history"][-1]["plx"]) / math.hypot(o["history"][-1]["plx_err"] or 0, o["astrometry"]["plx_err"] or 0)
               for o in ad if math.hypot(o["history"][-1]["plx_err"] or 0, o["astrometry"]["plx_err"] or 0) > 0)
    if z:
        q = lambda p: z[min(len(z) - 1, int(p * len(z)))]
        L += [f"Adopted parallaxes, (DR4 - Kirkpatrick) / combined sigma: median {q(0.5):+.2f}, 16-84 % "
              f"{q(0.16):+.2f} to {q(0.84):+.2f}, n = {len(z)}.", ""]

    def tab(head, rs):
        L.append("| " + " | ".join(head) + " |")
        L.append("|" + "---|" * len(head))
        L.extend("| " + " | ".join(str(c).replace("|", "/") for c in r) + " |" for r in rs)
        L.append("")

    def k24plx(o):
        return o["history"][0]["plx"] if o["history"] else o["astrometry"]["plx"]

    cross = [o for o in objs if (o["dr4"]["plx"] is not None and ((o["dr4"]["plx"] < 50) != (o["plx_k24"] < 50)))]
    L += ["## DR4 puts the object on the other side of 20 pc (marked on the edge of 20 pc)", ""]
    tab(["object", "Kirkpatrick plx", "DR4 plx", "±", "solution", "adopted?"],
        [(o["name_catalog"], _fmt(o["plx_k24"]), _fmt(o["dr4"]["plx"]), _fmt(o["dr4"]["plx_err"]), o["dr4"]["src"],
          "yes" if o["dr4"]["adopted"] else "no") for o in cross])
    inside = [o for o in objs if o["dr4"]["plx"] is not None and o["dr4"]["plx"] >= 100]
    L += ["## DR4 puts the object inside 10 pc (review: not in the 10 pc census; it stays in the layer)", ""]
    tab(["object", "Kirkpatrick plx", "DR4 plx", "±", "solution", "adopted?", "DR4 source"],
        [(o["name_catalog"], _fmt(o["plx_k24"]), _fmt(o["dr4"]["plx"]), _fmt(o["dr4"]["plx_err"]), o["dr4"]["src"],
          "yes" if o["dr4"]["adopted"] else "no", o["dr4"]["sid"]) for o in inside])
    kept = [o for o in objs if o["dr4"]["src"] and not o["dr4"]["adopted"]]
    L += ["## Matched, not adopted (review the 'needs review' rows)", ""]
    tab(["object", "Kirkpatrick plx", "±", "DR4 plx", "±", "solution", "reason"],
        [(o["name_catalog"], _fmt(k24plx(o)), _fmt(o["history"][0]["plx_err"] if o["history"] else o["astrometry"]["plx_err"]),
          _fmt(o["dr4"]["plx"]), _fmt(o["dr4"]["plx_err"]), o["dr4"]["src"], o["dr4"]["reason"]) for o in kept])
    L += ["## Group rows (unresolved pairs whose parallax their components copy)", ""]
    tab(["row", "Kirkpatrick plx", "DR4 plx", "±", "solution", "outcome"],
        [(g["name_catalog"], _fmt(g["history"][0]["plx"] if g["history"] else g["astrometry"]["plx"]),
          _fmt(res[g["key"]][1]["plx"]) if res.get(g["key"]) and res[g["key"]][1] else "",
          _fmt(res[g["key"]][1]["plx_err"]) if res.get(g["key"]) and res[g["key"]][1] else "",
          res[g["key"]][1]["src"] if res.get(g["key"]) and res[g["key"]][1] else "",
          res[g["key"]][3] if res.get(g["key"]) else "not considered") for g in groups.values()])
    L += ["## DR4 radial velocities not adopted (review these)", ""]
    tab(["object", "kept RV", "±", "DR4 RV", "±", "reason"],
        [(o["name_catalog"], _fmt(o["astrometry"]["rv"]), _fmt(o["astrometry"]["rv_err"]), _fmt(sl["rv"]), _fmt(sl["rv_err"]), why)
         for o, sl, why in rv_rows])
    nm = [o for o in objs if not o["dr4"]["src"]]
    L += [f"## No DR4 solution: {len(nm)}", "",
          "Expected for stars too bright for Gaia's standard processing, close companions Gaia does not resolve, and "
          "brown dwarfs too faint for Gaia.", ""]
    tab(["object", "type", "Kirkpatrick plx", "reason", "follows"],
        [(o["name_catalog"], o["sptype"]["value"] or "", _fmt(o["plx_k24"]), o["dr4"]["reason"],
          o.get("dr4_follow", {}).get("name", "")) for o in nm])
    L += ["## Adopted (all)", ""]
    tab(["object", "Kirkpatrick plx", "±", "ref", "DR4 plx", "±", "solution", "match", "Δ/σ"],
        [(o["name_catalog"], _fmt(o["history"][0]["plx"]), _fmt(o["history"][0]["plx_err"]), o["history"][0]["src"],
          _fmt(o["astrometry"]["plx"]), _fmt(o["astrometry"]["plx_err"]), o["dr4"]["src"], o["dr4"]["how"],
          f"{(o['astrometry']['plx'] - o['history'][0]['plx']) / (math.hypot(o['history'][0]['plx_err'] or 0, o['astrometry']['plx_err'] or 0) or 1e-9):+.1f}")
         for o in ad])
    REPORT.write_text("\n".join(L) + "\n", encoding="utf-8")
