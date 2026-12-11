"""Planets of the 10-20 pc layer, from the NASA Exoplanet Archive (pscomppars, sy_dist <= 21 pc).

Hosts are matched to layer objects by identifier only, and only where the identifier picks out one
object: the archive's Gaia DR3 id against the census's Gaia (E)DR3 id (the same numbering) or the
object's Gaia DR4 id, then HIP, HD, the archive's host name and its GJ designation against the
object's own identifiers and names. Failing that, the same identifiers on a row of the census for an
unresolved group ('gamma Cep AB', which carries the Gaia id and the planet count while its components A
and B carry nothing): the planet is then shown with the group's first listed component in the layer, and
its note says the census does not say which component it orbits. Planets the 10 pc map already shows are
skipped. Statuses
follow the 10 pc rule (planets.py): confirmed unless the archive flags it controversial
(disputed). Kirkpatrick et al.'s own planet counts are compared with the archive's in the report;
nothing is taken from them. Writes pipeline/reports/shell_planets.md."""
from __future__ import annotations

from collections import defaultdict
from pathlib import Path

from .names import search_keys
from .planets import _reflink, _val, derive_a, orbit_extras
from .shell import _ancestors

REPORT = Path(__file__).resolve().parent / "reports" / "shell_planets.md"
SAME = Path(__file__).resolve().parent / "curated" / "shell_planet_objects.yaml"
SUBSTELLAR = ("L", "T", "Y")


def _index(objs: list[dict], systems: list[dict]) -> dict:
    idx = defaultdict(set)
    for s in systems:
        single = len(s["members"]) == 1
        for o in s["members"]:
            keys = []
            if o["gaia"] and o["gaia_release"] in ("Gaia EDR3", "Gaia DR3"):
                keys.append("gaia" + o["gaia"])
            sid = (o.get("dr4") or {}).get("sid")
            if sid:
                keys.append("gaia" + sid)
            ids = o["ids"]
            keys += search_keys(o["name_catalog"], o["name"], ids.get("GJ"), ids.get("HIP"), ids.get("HD"))
            if single:   # a lone star answers to its system's names too ('HD 40307', a proper name)
                keys += search_keys(s["name"], s["catalog"])
            for k in keys:
                idx[k].add(o["key"])
    return idx


def _group_index(objs: list[dict], leaves: list[dict], rows: list[dict]) -> tuple[dict, dict]:
    """Identifiers of the census's group rows above layer objects -> row index; row index -> its layer objects."""
    idx, below = defaultdict(set), defaultdict(list)
    for o in sorted(objs, key=lambda o: o["leaf"]):
        lf = leaves[o["leaf"]]
        for j in _ancestors(rows, lf["row"], lf["system_row"]):
            r = rows[j]
            if (r["#CompsOnThisRow"] or "1") == "1":
                continue
            below[j].append(o)
            g = r["Gaia"].split()
            keys = (["gaia" + g[-1]] if g and " ".join(g[:2]) in ("Gaia EDR3", "Gaia DR3") else [])
            keys += search_keys(r["DefaultName"].strip(), r["GJ"], r["HIP"], r["HD"], *(r["Bayer/Flamsteed"] or "").split("|"))
            for k in keys:
                idx[k].add(j)
    return idx, below


def match(objs: list[dict], systems: list[dict], archive: list[dict] | None, skip: set[str], retrieved: str | None,
          leaves: list[dict] | None = None, rows: list[dict] | None = None):
    """Returns planet dicts (planets.py's shape; host = object key). skip: normalized names of the 10 pc map's planets."""
    if archive is None:
        REPORT.write_text("# Planets of the 10-20 pc layer\n\nNo archive snapshot for 21 pc (fetch it with "
                          "`python -m pipeline.stage_fetch --planets-21pc-only`): the layer shows Kirkpatrick et al.'s "
                          "planet counts only.\n", encoding="utf-8")
        return None
    idx = _index(objs, systems)
    gidx, below = _group_index(objs, leaves, rows) if rows is not None else ({}, {})
    by_key = {o["key"]: o for o in objs}
    planets, unmatched, ambiguous = [], [], []
    for r in archive:
        if search_keys(r["pl_name"])[0] in skip:
            continue
        g = r["gaia_dr3_id"].split()[-1] if r["gaia_dr3_id"] else None
        keys = (["gaia" + g] if g else []) + search_keys(r["hip_name"], r["hd_name"], r["hostname"])
        host, why = None, "no layer object with these identifiers"
        for k in keys:
            hit = idx.get(k)
            if hit and len(hit) == 1:
                host = next(iter(hit))
                break
            if hit:
                why = f"{k} names {len(hit)} layer objects"
        group = None
        if host is None:
            for k in keys:
                hit = gidx.get(k)
                if hit and len(hit) == 1:
                    group = next(iter(hit))
                    host = below[group][0]["key"]
                    break
        if host is None:
            (ambiguous if "names" in why else unmatched).append((r, why))
            continue
        controv = r["pl_controv_flag"] == "1"
        note = "Flagged controversial by the NASA Exoplanet Archive." if controv else None
        if group is not None and len(below[group]) > 1:
            names = [o["name"] for o in below[group]]
            gn = rows[group]["DefaultName"].lstrip("-").strip()
            note = ((note + " ") if note else "") + (
                f"The archive's host is {r['hostname']}, which the census lists as {gn} ({', '.join(names)}) without "
                f"saying which component the planet orbits; it is shown with {names[0]}, the first listed.")
        planets.append({
            "name": r["pl_name"], "host": host, "letter": r["pl_letter"], "status": "disputed" if controv else "confirmed",
            "note": note, "group_row": group, "controv_note": "Flagged controversial by the NASA Exoplanet Archive." if controv else None,
            "method": r["discoverymethod"], "disc_year": int(float(r["disc_year"] or 0)) or None,
            "disc_ref": _reflink(r["disc_refname"]),
            "a_au": _val(r, "pl_orbsmax"), "a_ref": _reflink(r["pl_orbsmax_reflink"]),
            "period_d": _val(r, "pl_orbper"), "period_ref": _reflink(r["pl_orbper_reflink"]),
            "ecc": float(r["pl_orbeccen"]) if r["pl_orbeccen"] else None,
            "mass_earth": _val(r, "pl_bmasse"), "mass_kind": r["pl_bmassprov"] or None,
            "mass_ref": _reflink(r["pl_bmasse_reflink"]),
            "radius_earth": float(r["pl_rade"]) if r["pl_rade"] else None,
            "src": "nasa_exoplanet_archive:pscomppars", "sy_dist": r["sy_dist"], "hostname": r["hostname"],
            **orbit_extras(r),
        })
        derive_a(planets[-1], float(r["st_mass"]) if r["st_mass"] else None)
    # imaged planets that the census also lists as members (curated, cited); a bad entry stops the build
    import yaml
    sys_of = {o["key"]: s for s in systems for o in s["members"]}
    by_name = {p["name"]: p for p in planets}
    for c in yaml.safe_load(SAME.read_text(encoding="utf-8")) or []:
        p = by_name.get(c["planet"])
        if p is None:
            raise ValueError(f"{SAME.name}: planet {c['planet']!r} is not among the layer's planets")
        o = next((m for m in sys_of[p["host"]]["members"] if m["name_catalog"] == c["object"]), None)
        if o is None or o["key"] == p["host"]:
            raise ValueError(f"{SAME.name}: {c['object']!r} is not another member of {c['planet']!r}'s system")
        p["same_as"], p["same_as_evidence"] = o["key"], " ".join(c["evidence"].split())
        if p.get("group_row") is not None:
            # a host found through an unresolved group: if the planet is one of the group's two members, the other is the host
            rest = [m for m in below[p["group_row"]] if m["key"] != o["key"]]
            if len(rest) == 1:
                p["host"], p["note"] = rest[0]["key"], p["controv_note"]
    loose = [(p, m) for p in planets if p["method"] == "Imaging" and not p.get("same_as")
             for m in sys_of[p["host"]]["members"] if m["key"] != p["host"]
             and (m["group"] in SUBSTELLAR or (m["k24"]["teff"] is not None and m["k24"]["teff"] < 2400))]
    _report(planets, unmatched, ambiguous, systems, by_key, retrieved, loose)
    return planets


def _report(planets, unmatched, ambiguous, systems, by_key, retrieved, loose=()):
    n = {st: sum(p["status"] == st for p in planets) for st in ("confirmed", "disputed")}
    L = ["# Planets of the 10-20 pc layer", "",
         f"NASA Exoplanet Archive (pscomppars, sy_dist <= 21 pc) retrieved {retrieved}. Planets already on the 10 pc map "
         "are skipped. Hosts matched by identifier only (see `pipeline/shell_planets.py`).", "",
         f"Matched: {len(planets)} planets ({n['confirmed']} confirmed, {n['disputed']} disputed) around "
         f"{len({p['host'] for p in planets})} hosts. Not matched: {len(unmatched)}; ambiguous: {len(ambiguous)}.", ""]

    def tab(head, rows):
        L.append("| " + " | ".join(head) + " |")
        L.append("|" + "---|" * len(head))
        L.extend("| " + " | ".join(str(c).replace("|", "/") for c in r) + " |" for r in rows)
        L.append("")
    L += ["## Archive planets with no layer host (not shown)", "",
          "Expected: hosts beyond 20 pc by the census's parallax, hosts the census lists without a parallax, and hosts "
          "in systems the 10 pc map holds.", ""]
    tab(["planet", "host", "archive distance (pc)", "Gaia DR3", "reason"],
        [(r["pl_name"], r["hostname"], r["sy_dist"], r["gaia_dr3_id"], why) for r, why in unmatched + ambiguous])
    # Kirkpatrick et al.'s counts against the archive's
    arch = defaultdict(int)
    for p in planets:
        arch[id(next(s for s in systems if any(o["key"] == p["host"] for o in s["members"])))] += 1
    diff = [(s["name"], s["n_planets"], arch.get(id(s), 0)) for s in systems if s["n_planets"] != arch.get(id(s), 0)]
    L += [f"## Systems where Kirkpatrick et al.'s planet count differs from the archive's: {len(diff)}", "",
          "The census's count is as of its compilation; the page shows the archive's planets and says so.", ""]
    tab(["system", "Kirkpatrick et al.", "archive"], sorted(diff))
    L += [f"## Imaged planets whose system has another substellar member not in `{SAME.name}`: {len(loose)}", "",
          "Check whether the member is the planet; if so, add an entry (with the evidence) to the curated file.", ""]
    tab(["planet", "member", "type"], [(p["name"], m["name_catalog"], m["sptype"]["value"] or "") for p, m in loose])
    same = [p for p in planets if p.get("same_as")]
    L += [f"## Planets the census also lists as members (from `{SAME.name}`): {len(same)}", ""]
    tab(["planet", "member", "evidence"], [(p["name"], by_key[p["same_as"]]["name_catalog"], p["same_as_evidence"]) for p in same])
    L += ["## Matched", ""]
    tab(["planet", "status", "host (layer object)", "archive host", "archive distance (pc)", "host distance (pc)"],
        [(p["name"], p["status"], by_key[p["host"]]["name_catalog"], p["hostname"], p["sy_dist"],
          f"{by_key[p['host']]['derived']['dist_pc']:.2f}") for p in planets])
    REPORT.write_text("\n".join(L) + "\n", encoding="utf-8")
