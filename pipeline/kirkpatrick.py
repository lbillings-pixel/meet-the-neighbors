"""Parse the Kirkpatrick et al. (2024) 20 pc census table into component leaves.

Layout: a system row ("LP 881-64 ABC", #CompsOnThisRow=3) is followed by child rows whose
DefaultName is prefixed by '--' per nesting level. Positions, parallaxes and epochs are often
given only on an ancestor row; leaves inherit them (recorded as `inherited`)."""
from __future__ import annotations

from .census import f

INHERIT = ["RA (deg)", "Dec (deg)", "Epoch", "Parallax (mas)", "Parallax_unc (mas)",
           "PMRA (mas/yr)", "PMDec (mas/yr)", "PlxPMRef", "Constellation"]
ID_COLS = ["GJ", "HIP", "HD", "2MASS", "WISE", "LHS", "Wolf", "Ross", "LP", "Giclas", "BD", "CD",
           "LTT", "NLTT", "SCR", "WD", "LAWD", "EGGR", "Karmn", "TIC", "HR"]


def _sexagesimal(ra: str, dec: str) -> tuple[float, float]:
    """'hh mm ss.s', '+dd mm ss' -> degrees. Some cells carry a leading '=' (a spreadsheet artifact)."""
    h, m, sec = (float(x) for x in ra.lstrip("=").split())
    d = dec.lstrip("=").strip()
    sign = -1.0 if d.startswith("-") else 1.0
    dd, dm, ds = (float(x) for x in d.lstrip("+-").split())
    return 15.0 * (h + m / 60 + sec / 3600), sign * (dd + dm / 60 + ds / 3600)


def _depth(name: str) -> int:
    n = len(name) - len(name.lstrip("-"))
    return n // 2


def leaves(rows: list[dict]) -> list[dict]:
    out, stack = [], []  # stack of (depth, row)
    sys_root, sys_idx = None, None
    for idx, r in enumerate(rows):
        name = r["DefaultName"]
        if name == "Sun":
            continue
        d = _depth(name)
        while stack and stack[-1][0] >= d:
            stack.pop()
        if d == 0:
            sys_root, sys_idx = r, idx
        stack.append((d, r))
        if (r["#CompsOnThisRow"] or "1") != "1":
            continue
        leaf = {"row": idx, "name": name.lstrip("-").strip(), "system_name": sys_root["DefaultName"],
                "system_row": sys_idx, "inherited": [], "raw": r}
        for col in INHERIT:
            val = r[col]
            if not val:
                for _, anc in reversed(stack[:-1]):
                    if anc[col]:
                        val = anc[col]
                        leaf["inherited"].append(col)
                        break
            leaf[col] = val
        g = r["Gaia"].split()
        leaf["gaia"] = g[-1] if g else None
        leaf["gaia_release"] = " ".join(g[:2]) if g else None
        leaf["ids"] = {c: r[c] for c in ID_COLS if r.get(c)}
        leaf["plx"], leaf["plx_err"] = f(leaf["Parallax (mas)"]), f(leaf["Parallax_unc (mas)"])
        leaf["ra"], leaf["dec"], leaf["epoch"] = f(leaf["RA (deg)"]), f(leaf["Dec (deg)"]), f(leaf["Epoch"])
        leaf["pos_from"] = "decimal" if leaf["ra"] is not None else None
        if leaf["ra"] is None and r["SexagesimalRA"] and r["SexagesimalDec"]:
            # 121 rows (beta Cas among them) leave RA/Dec (deg) and Epoch empty and give only the
            # sexagesimal position. Where a row has both, the sexagesimal one is the decimal one
            # propagated to J2000.0 (median 0.001", 2675 rows), so it is read as epoch 2000.0.
            leaf["ra"], leaf["dec"] = _sexagesimal(r["SexagesimalRA"], r["SexagesimalDec"])
            leaf["epoch"], leaf["pos_from"] = 2000.0, "sexagesimal_j2000"
        leaf["pmra"], leaf["pmdec"] = f(leaf["PMRA (mas/yr)"]), f(leaf["PMDec (mas/yr)"])
        leaf["sptype"] = r["SpecTypeOpt"] or r["SpecTypeNIR"] or None
        leaf["sptype_ref"] = r["SpTOpt_ref"] if r["SpecTypeOpt"] else (r["SpTNIR_ref"] or None)
        leaf["teff"], leaf["teff_err"] = f(r["Teff (K)"]), f(r["Teff_unc (K)"])
        leaf["mass"], leaf["mass_err"] = f(r["Mass (Msun)"]), f(r["MassErr (Msun)"])
        leaf["mass_method"], leaf["mass_ref"] = r["MassMethod"] or None, r["MassRef"] or None
        leaf["n_planets"] = int(f(r["#Planets"]) or 0)
        leaf["names"] = [leaf["name"], r["CommonName"], r["Bayer/Flamsteed"], r["GJ"],
                         r["HIP"], r["HD"], r["2MASS"], r["WISE"]]
        out.append(leaf)
    return out


def within(leaves_: list[dict], plx_min: float) -> list[dict]:
    return [l for l in leaves_ if l["plx"] is not None and l["plx"] >= plx_min]
