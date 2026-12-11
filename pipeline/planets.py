"""Planets (NASA Exoplanet Archive + curated literature + census-only) and the Gaia DR4
companion-signal layer. Writes pipeline/reports/planet_status.md."""
from __future__ import annotations

import html
import re
from pathlib import Path

from .census import f
from .names import search_keys, slugify

REPORT = Path(__file__).resolve().parent / "reports" / "planet_status.md"
_A = re.compile(r'<a[^>]*href=([^ >]+)[^>]*>(.*?)</a>', re.I)


def _reflink(s: str) -> dict | None:
    if not s:
        return None
    m = _A.search(s)
    if not m:
        return {"text": html.unescape(re.sub("<[^>]+>", "", s)).strip(), "url": None}
    return {"text": html.unescape(re.sub("<[^>]+>", "", m.group(2))).strip(), "url": m.group(1).strip("'\"")}


def _val(r, k):
    return [f(r[k]), f(r.get(k + "err1")), f(r.get(k + "err2"))]


def _calculated(link: str | None) -> bool:
    """The composite table's own calculation (refstr=CALCULATED_VALUE), not a published value."""
    return bool(link) and "CALCULATED_VALUE" in link


def orbit_extras(r: dict) -> dict:
    """Values the Orrery draws and its details give, from a pscomppars row (columns that an older snapshot
    lacks come out as None). Eccentricity limits: 1 = upper limit (e < value), -1 = lower limit."""
    lim = r.get("pl_orbeccenlim")
    out = {"ecc_err": [f(r.get("pl_orbeccenerr1")), f(r.get("pl_orbeccenerr2"))],
           "ecc_lim": int(lim) if lim in ("1", "-1") else None, "ecc_ref": _reflink(r.get("pl_orbeccen_reflink")),
           "incl": _val(r, "pl_orbincl") if r.get("pl_orbincl") is not None else [None, None, None],
           "incl_ref": _reflink(r.get("pl_orbincl_reflink")),
           # argument of periastron, only where it is a value (not a limit); papers differ on whether it is the planet's or the star's
           "omega": _val(r, "pl_orblper") if r.get("pl_orblper") and r.get("pl_orblperlim") in ("0", "") else [None, None, None],
           "omega_ref": _reflink(r.get("pl_orblper_reflink")),
           "radius_err": [f(r.get("pl_radeerr1")), f(r.get("pl_radeerr2"))],
           "radius_ref": _reflink(r.get("pl_rade_reflink")),
           # measured: the planet transits (tran_flag) and the radius is a published value, not the table's own
           # mass-radius estimate (imaged planets' radii are model values and are left out)
           "radius_measured": r.get("tran_flag") == "1" and bool(f(r.get("pl_rade")))
                              and bool(r.get("pl_rade_reflink")) and not _calculated(r.get("pl_rade_reflink")),
           "a_derived": False}
    return out


def pack_orbit(p: dict, rnd) -> dict:
    """The page's fields for orbit_extras (empty ones left out): the Orrery and the planet details."""
    out = {}
    if any(x is not None for x in p.get("ecc_err") or []):
        out["eccErr"] = [rnd(x, 4) for x in p["ecc_err"]]
    if p.get("ecc_lim"):
        out["eccLim"] = p["ecc_lim"]
    if p.get("ecc_ref"):
        out["eccRef"] = p["ecc_ref"]
    if (p.get("incl") or [None])[0] is not None:
        out["incl"] = [rnd(x, 3) for x in p["incl"]]
        out["inclRef"] = p.get("incl_ref")
    if p.get("radius_measured"):
        out["radiusMeasured"] = True
        out["radiusErr"] = [rnd(x, 4) for x in p["radius_err"]]
        out["radiusRef"] = p.get("radius_ref")
    if (p.get("omega") or [None])[0] is not None:
        out["omega"] = [rnd(x, 3) for x in p["omega"]]
        out["omegaRef"] = p.get("omega_ref")
    if p.get("a_derived"):
        out["aDerived"] = True
    if p.get("orbit_note"):
        out["orbitNote"] = p["orbit_note"]
    if p.get("ecc_fixed"):
        out["eccFixed"] = True
    if p.get("ranges_in_note"):
        out["rangesInNote"] = True
    return out


def derive_a(p: dict, st_mass: float | None) -> None:
    """Fill a missing semi-major axis from the period and the host mass the archive gives (Kepler's third law,
    planet mass neglected), marked as derived."""
    P = p["period_d"][0] if p.get("period_d") else None
    if p["a_au"][0] is None and P and st_mass:
        p["a_au"] = [(st_mass * (P / 365.25) ** 2) ** (1 / 3), None, None]
        p["a_ref"] = None
        p["a_derived"] = True


def _host_index(objects: dict) -> dict:
    idx = {}
    for o in objects.values():
        keys = []
        for k in ("gaia_edr3", "gaia_dr2"):
            if o["ids"].get(k):
                keys.append("gaia" + o["ids"][k])
        keys += search_keys(o["ids"]["reyle"], o["ids"]["simbad"], o["ids"]["common"], o["ids"]["gj"],
                            o["ids"]["hip"], o["ids"]["hd"], o["name"])
        for k in keys:
            idx.setdefault(k, []).append(o["key"])
    return idx


def _find_host(idx, *keys):
    for k in keys:
        if k and len(set(idx.get(k, []))) == 1:
            return idx[k][0]
    return None


def apply_orbits(planets: list[dict], entries: list[dict]) -> list[dict]:
    """Orbits read from the papers (curated/planet_orbits.yaml) for planets the archive gives none for."""
    by = {p["name"]: p for p in planets}
    done = []
    for e in entries or []:
        p = by.get(e["name"])
        if p is None:
            raise ValueError(f"planet_orbits.yaml: no planet named {e['name']!r}")
        if p["a_au"][0] is not None or p["period_d"][0] is not None:
            raise ValueError(f"planet_orbits.yaml: {e['name']!r} already has an orbit from {p['src']}")
        ref = {"text": e["ref"]["text"], "url": e["ref"].get("url")}
        if "sep" in e:   # seen once: a projected separation, no orbit
            p["a_au"], p["a_ref"] = [float(e["sep"]), None, None], ref
        else:
            p["period_d"], p["period_ref"] = [float(x) if x is not None else None for x in e["period"]], ref
            p["a_au"], p["a_ref"] = [float(x) if x is not None else None for x in e["a"]], ref
            if e.get("ecc") is not None:
                p["ecc"], p["ecc_ref"] = float(e["ecc"]), ref
                p["ecc_err"] = list(e.get("ecc_err") or [None, None])
            if e.get("mass"):
                p["mass_earth"], p["mass_kind"], p["mass_ref"] = [float(x) if x is not None else None for x in e["mass"]], "Msini", ref
        p["ecc_fixed"] = bool(e.get("ecc_fixed"))
        p["ranges_in_note"] = bool(e.get("ranges_in_note"))
        p["orbit_note"] = " ".join(e["note"].split()) if e.get("note") else None
        p["orbit_as_of"] = str(e["as_of"])
        done.append(p)
    return done


def run(objects: dict, systems: dict, reyle_planets: list[dict], archive: list[dict], curated: list[dict],
        d4: dict | None, meta: dict, orbits: list[dict] | None = None) -> tuple[list[dict], list[dict]]:
    idx = _host_index(objects)
    planets, unmatched_hosts = [], []
    for r in archive:
        g = (r["gaia_dr3_id"] or "").split()[-1] if r["gaia_dr3_id"] else None
        host = _find_host(idx, "gaia" + g if g else None, *search_keys(r["hip_name"], r["hd_name"], r["hostname"]))
        if host is None:
            unmatched_hosts.append(r)
            continue
        controv = r["pl_controv_flag"] == "1"
        planets.append({
            "name": r["pl_name"], "host": host, "letter": r["pl_letter"],
            "status": "disputed" if controv else "confirmed",
            "note": ("Flagged controversial by the NASA Exoplanet Archive." if controv else None),
            "method": r["discoverymethod"], "disc_year": int(f(r["disc_year"]) or 0) or None,
            "disc_ref": _reflink(r["disc_refname"]),
            "a_au": _val(r, "pl_orbsmax"), "a_ref": _reflink(r["pl_orbsmax_reflink"]),
            "period_d": _val(r, "pl_orbper"), "period_ref": _reflink(r["pl_orbper_reflink"]),
            "ecc": f(r["pl_orbeccen"]),
            "mass_earth": _val(r, "pl_bmasse"), "mass_kind": r["pl_bmassprov"] or None,
            "mass_ref": _reflink(r["pl_bmasse_reflink"]),
            "radius_earth": f(r["pl_rade"]),
            "host_teff_archive": [f(r["st_teff"]), _reflink(r["st_teff_reflink"])],
            "host_lum_archive": [f(r["st_lum"]), _reflink(r["st_lum_reflink"])],  # log10(L/Lsun)
            "src": "nasa_exoplanet_archive:pscomppars",
            **orbit_extras(r),
        })
        derive_a(planets[-1], f(r["st_mass"]))

    def norm(name):
        return search_keys(name)[0]

    have = {norm(p["name"]): p for p in planets}
    curated_rows = []
    for c in curated:
        host = _find_host(idx, *search_keys(c["host"]))
        if host is None:
            raise ValueError(f"curated planet {c['name']!r}: host {c['host']!r} not found in census")
        if c["status"] not in ("confirmed", "candidate", "disputed"):
            raise ValueError(f"curated planet {c['name']!r}: bad status {c['status']!r}")
        k = norm(c["name"])
        if k in have:
            if not c.get("override"):
                raise ValueError(f"curated planet {c['name']!r} is in the archive; set override: true to replace its status")
            have[k].update(status=c["status"], note=" ".join(c["note"].split()), refs=c["refs"], as_of=str(c["as_of"]),
                           src=have[k]["src"] + "+curated")
            curated_rows.append((c, "override"))
            continue
        p = {"name": c["name"], "host": host, "letter": None, "status": c["status"],
             "note": " ".join(c["note"].split()), "refs": c["refs"], "as_of": str(c["as_of"]),
             "method": None, "a_au": [None, None, None], "period_d": [None, None, None],
             "mass_earth": [None, None, None], "src": "curated"}
        planets.append(p)
        have[k] = p
        curated_rows.append((c, "added"))

    # Planets the census lists that neither the archive nor the curated file mention.
    census_only = []
    for rp in reyle_planets:
        k = norm(rp["name"])
        alt = [k]
        if k not in have:
            # the archive often uses another host designation ("GJ 411 b" vs "HD 95735 b")
            host_objs = systems[rp["system"]]["members"]
            letter = rp["name"].split()[-1]
            hit = [p for p in planets if p["host"] in host_objs and (p.get("letter") == letter or
                   p["name"].endswith(" " + letter))]
            if hit:
                continue
            host = host_objs[0] if len(host_objs) == 1 else _find_host(idx, *search_keys(rp["name"].rsplit(" ", 1)[0]))
            p = {"name": rp["name"], "host": host or host_objs[0], "letter": letter, "status": "candidate",
                 "note": ("Listed as a confirmed planet by the 10 pc census (2023), but not in the NASA "
                          f"Exoplanet Archive's confirmed table as retrieved {meta['exo_retrieved'][:10]}."
                          + (f" Census note: {rp['comment']}" if rp["comment"] else "")),
                 "refs": [rp["bibcode"] or "2021A&A...650A.201R"], "as_of": meta["exo_retrieved"][:10],
                 "method": None, "a_au": [None, None, None], "period_d": [None, None, None],
                 "mass_earth": [None, None, None], "src": "reyle2023"}
            planets.append(p)
            census_only.append(p)
            have[k] = p

    from_papers = apply_orbits(planets, orbits)

    used = set()
    for p in planets:
        sid = slugify(p["name"])
        while sid in used:
            sid += "-x"
        used.add(sid)
        p["id"] = sid

    layer = _dr4_layer(objects, d4) if d4 else []
    _report(planets, unmatched_hosts, curated_rows, census_only, layer, objects, meta, from_papers)
    return planets, layer


def _dr4_layer(objects: dict, d4: dict) -> list[dict]:
    by_sid = {o["ids"].get("gaia_dr4"): o["key"] for o in objects.values() if o["ids"].get("gaia_dr4")}
    out = []
    for r in d4["exocand"]:
        host = by_sid.get(r["source_id"])
        if not host:
            continue
        spurious = "SPURIOUS" in (r["comments"] or "").upper()
        out.append({"host": host, "kind": "exoplanet candidate", "gaia_id": r["gaia_candidate_id"],
                    "solution": r["solution_type"], "origin": r["origin"], "known_system": r["known_system"] or None,
                    "spurious": spurious, "comment": r["comments"] or None})
    best = {}
    rank = {"Orbital": 0, "AstroSpectroSB1": 1, "SB2": 2, "SB1": 3, "OrbitalPoorlyConstrained": 4, "OrbitalAlternative": 5}
    for r in d4["nss"]["nss_two_body_orbit"]:
        if r["source_id"] in by_sid:
            cur = best.get(r["source_id"])
            if cur is None or rank.get(r["solution_type"], 9) < rank.get(cur["solution_type"], 9):
                best[r["source_id"]] = r
    for sid, r in best.items():
        out.append({"host": by_sid[sid], "kind": "orbit", "solution": r["solution_type"],
                    "period_d": [f(r["period"]), f(r["period_error"])], "significance": f(r["significance"])})
    for r in d4["nss"]["nss_acceleration_astro"]:
        if r["source_id"] in by_sid:
            out.append({"host": by_sid[r["source_id"]], "kind": "acceleration", "solution": r["solution_type"],
                        "significance": f(r["significance"])})
    for r in d4["nss"]["nss_multiple_orbits"]:
        if r["source_id"] in by_sid:
            out.append({"host": by_sid[r["source_id"]], "kind": "multiple orbits", "solution": r["solution_type"]})
    return out


def _report(planets, unmatched, curated_rows, census_only, layer, objects, meta, from_papers=()):
    n = {s: sum(1 for p in planets if p["status"] == s) for s in ("confirmed", "candidate", "disputed")}
    L = ["# Planet status", "", f"Generated {meta['built']}. NASA Exoplanet Archive (pscomppars, sy_dist ≤ 10.6 pc) "
         f"retrieved {meta['exo_retrieved']}.", "",
         "Status rule: **confirmed** = in the archive's confirmed table and not flagged controversial; "
         "**disputed** = flagged controversial by the archive, or published counter-evidence (curated); "
         "**candidate** = proposed but not confirmed, no strong counter-evidence. Gaia DR4 signals are a "
         "separate layer and never counted as planets.", "",
         f"## Totals\n\n- confirmed: {n['confirmed']}\n- candidate: {n['candidate']}\n- disputed: {n['disputed']}\n", ""]

    def tab(head, rows):
        L.append("| " + " | ".join(head) + " |")
        L.append("|" + "---|" * len(head))
        L.extend("| " + " | ".join(str(c).replace("|", "/") for c in r) + " |" for r in rows)
        L.append("")
    name = lambda k: objects[k]["name_catalog"]
    for st in ("disputed", "candidate"):
        L += [f"## {st.capitalize()}", ""]
        tab(["planet", "host", "source", "note", "refs"],
            [(p["name"], name(p["host"]), p["src"], p.get("note") or "", ", ".join(p.get("refs") or []) or
              ((p.get("disc_ref") or {}).get("text") or "")) for p in planets if p["status"] == st])
    L += ["## Confirmed", ""]
    tab(["planet", "host", "method", "year", "a (AU)", "mass (M⊕)", "kind"],
        [(p["name"], name(p["host"]), p["method"], p["disc_year"], (f"≈{p['a_au'][0]:.4f} (from P and M*)" if p.get("a_derived") else p["a_au"][0] or ""), p["mass_earth"][0] or "",
          p["mass_kind"] or "") for p in planets if p["status"] == "confirmed"])
    L += ["## Archive planets whose host is not in the census (dropped)", ""]
    tab(["planet", "host", "archive distance (pc)"], [(r["pl_name"], r["hostname"], r["sy_dist"]) for r in unmatched])
    L += ["## Curated entries applied", ""]
    tab(["planet", "action", "status", "as of"], [(c["name"], a, c["status"], c["as_of"]) for c, a in curated_rows])
    L += ["## Census-listed planets missing from the archive (shown as candidates)", ""]
    tab(["planet", "host"], [(p["name"], name(p["host"])) for p in census_only])
    L += ["## Orbits read from the papers (curated/planet_orbits.yaml)", ""]
    tab(["planet", "period (d)", "a (au)", "e", "source", "checked"], [(p["name"], p["period_d"][0] or "", p["a_au"][0], p.get("ecc") if p.get("ecc") is not None else "", p["a_ref"]["text"], p["orbit_as_of"]) for p in from_papers])
    L += ["## Gaia DR4 companion signals (layer, off by default)", ""]
    tab(["host", "kind", "solution", "detail"],
        [(name(x["host"]), x["kind"], x["solution"],
          ("SPURIOUS per Gaia; " if x.get("spurious") else "") + (x.get("gaia_id") or "") +
          (f" known system {x['known_system']}" if x.get("known_system") else "") +
          (f" P = {x['period_d'][0]:.1f} d" if x.get("period_d") and x["period_d"][0] else ""))
         for x in layer])
    REPORT.write_text("\n".join(L), encoding="utf-8")
