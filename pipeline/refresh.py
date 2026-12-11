"""Run the whole chain: fetch -> census -> diff -> DR4 -> planets -> additions -> derive -> validate
-> data/neighborhood.json -> dist/index.html.

  uv run python -m pipeline.refresh              # re-fetch everything (DR4 census tables ~5 min), rebuild
  uv run python -m pipeline.refresh --offline    # reuse data/raw snapshots, rebuild
  uv run python -m pipeline.refresh --dr4-scan   # also re-run the full-sky DR4 scan (~40 min)
  uv run python -m pipeline.refresh --no-dr4     # pre-DR4 fallback: census astrometry only
  uv run python -m pipeline.refresh --no-build   # stop after writing data/neighborhood.json
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import sys
import time
from pathlib import Path

import yaml

from . import (additions, binaries, census, crossmatch, derive, diff, dr4, kirkpatrick, motion, planets, scan, shell, sky,
               stage_fetch, validate)
from .fetch import read_meta
from .names import expand_designation, search_keys, slugify
from .sources import gaia_dr4, simple
from .sources import sky as sky_src

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "neighborhood.json"
CUR = Path(__file__).resolve().parent / "curated"


def _yaml(p: Path):
    return yaml.safe_load(p.read_text(encoding="utf-8")) or [] if p.exists() else []


def r(x, n=4):
    return None if x is None else round(float(x), n)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--offline", action="store_true")
    ap.add_argument("--dr4-scan", action="store_true")
    ap.add_argument("--no-dr4", action="store_true")
    ap.add_argument("--no-build", action="store_true")
    args = ap.parse_args(argv)
    t0 = time.time()
    log = lambda *a: print(f"[{time.time() - t0:6.1f}s]", *a, flush=True)
    built = dt.date.today().isoformat()

    if not args.offline:
        stage_fetch.run(dr4=not args.no_dr4, log=log)
    if args.dr4_scan:
        log("Gaia DR4 full-sky scan (slow)")
        gaia_dr4.scan()

    objects, systems, reyle_planets = census.build(simple.load_reyle())
    log(f"census: {len(objects)} objects in {len(systems)} systems; {len(reyle_planets)} census planets")
    meta = {"built": built,
            "reyle_retrieved": read_meta(simple.REYLE)["retrieved"],
            "k24_retrieved": read_meta(simple.K24)["retrieved"],
            "exo_retrieved": read_meta(simple.EXO)["retrieved"],
            "mamajek_retrieved": read_meta(simple.MAMAJEK)["retrieved"]}

    k_rows = simple.load_kirkpatrick()
    leaves = kirkpatrick.leaves(k_rows)
    matches = crossmatch.match(objects, leaves)
    for key, (i, how) in matches.items():
        l = leaves[i]
        objects[key]["k24"] = {"name": l["name"], "match": how, "teff": l["teff"], "teff_err": l["teff_err"],
                               "mass": l["mass"], "mass_err": l["mass_err"], "mass_method": l["mass_method"],
                               "mass_ref": l["mass_ref"], "plx": l["plx"], "plx_err": l["plx_err"],
                               "plx_ref": l["PlxPMRef"], "ids": l["ids"]}
    log("census diff:", diff.run(objects, systems, reyle_planets, leaves, matches, meta))

    overrides = _yaml(CUR / "astrometry_overrides.yaml")
    d4 = None
    if args.no_dr4:
        log("DR4 skipped (--no-dr4): census astrometry only")
        dr4.REPORT.write_text("# Gaia DR4 changes\n\nNot applied in this build (--no-dr4).\n", encoding="utf-8")
    else:
        try:
            d4 = gaia_dr4.load()
            meta["dr4_retrieved"] = d4["retrieved"]
            log("DR4:", dr4.run(objects, d4, overrides, meta))
        except Exception as e:  # time-box: ship census values if DR4 inputs are missing/broken
            log(f"DR4 stage failed ({e!r}); shipping census astrometry")
            d4 = None
    scan_rows = gaia_dr4.load_scan()
    if scan_rows is not None:
        meta["scan_retrieved"] = read_meta(gaia_dr4.SCAN_DIR / "plx95_all.csv")["retrieved"]
    log("DR4 scan triage:", scan.run(scan_rows, objects, simple.load_mamajek(), meta))

    pl, layer = planets.run(objects, systems, reyle_planets, simple.load_exoplanets(),
                            _yaml(CUR / "planet_status.yaml"), d4, meta, _yaml(CUR / "planet_orbits.yaml"))
    log(f"planets: {len(pl)}; DR4 layer entries: {len(layer)}")
    for line in additions.merge(objects, systems, additions.load()):
        log(line)

    mam = derive.Mamajek(simple.load_mamajek())
    objs = sorted(objects.values(), key=lambda o: o["reyle_nb_obj"])
    for o, p in zip(objs, derive.positions(objs)):
        derive.one(o, mam)
        o["derived"].update(p)

    doc = assemble(objects, systems, pl, layer, meta, overrides)
    mstats = motion.run(doc["objects"], doc["systems"])
    motion.report(doc["systems"], mstats)
    log("motion:", mstats)
    doc["meta"]["motion"] = {**motion.CONVENTION, **mstats}
    hip = sky_src.load()
    meta["hipparcos_retrieved"] = read_meta(sky_src.HIP_BRIGHT)["retrieved"]
    meta["constellations_retrieved"] = read_meta(sky_src.D3C_DIR / "constellations.lines.json")["retrieved"]
    doc["meta"]["retrieved"] = {k: v for k, v in meta.items() if k.endswith("_retrieved")}
    d3_names = {int(k): v["name"] for k, v in hip["starnames"].items() if v.get("name")}
    # (Greek letter, constellation, superscript) -> proper name; letters given twice are left out
    sup = str.maketrans("¹²³⁴⁵⁶⁷⁸⁹", "123456789")
    bayer_keys = [((v["bayer"][0], v["c"], v["bayer"][1:].translate(sup)), v["name"]) for v in hip["starnames"].values()
                  if v.get("name") and v.get("bayer")]
    dup = {k for k, n in bayer_keys if sum(1 for k2, _ in bayer_keys if k2 == k) > 1}
    d3_bayer = {k: n for k, n in bayer_keys if k not in dup}
    d4_shell = None
    if d4 is not None:
        try:
            ds = gaia_dr4.load_shell()
            if ds is None:
                log("DR4 for the 10-20 pc layer: no snapshots (fetch them with python -m pipeline.stage_fetch --shell-dr4-only)")
            else:
                d4_shell = {**d4, "xm": ds["xm"], "cones": ds["cones"], "retrieved": ds["retrieved"]}
                meta["shell_dr4_retrieved"] = ds["retrieved"]
                doc["meta"]["retrieved"]["shell_dr4_retrieved"] = ds["retrieved"]
        except Exception as e:  # as for the 10 pc stage: ship census values if the layer's DR4 inputs are broken
            log(f"DR4 for the 10-20 pc layer failed to load ({e!r}); the layer keeps Kirkpatrick et al.'s values")
    doc["shell"], shell_problems, shell_stats = shell.build(leaves, k_rows, matches, hip["stars"], d3_names, mam,
                                                            list(objects.values()),
                                                            {o["id"] for o in doc["objects"]} | {x["id"] for x in doc["systems"]}
                                                            | {x["id"] for x in doc["planets"]}, d3_bayer,
                                                            d4_shell, simple.load_exoplanets_21pc(),
                                                            {search_keys(x["name"])[0] for x in doc["planets"]},
                                                            read_meta(simple.EXO21)["retrieved"] if simple.EXO21.exists() else None)
    if simple.EXO21.exists():
        doc["meta"]["retrieved"]["exo21_retrieved"] = read_meta(simple.EXO21)["retrieved"]
    log("shell:", {k: v for k, v in shell_stats.items() if k != "motion"})
    # the sky comes after the layer: layer stars in the Hipparcos list take the layer's positions
    doc["sky"], sky_stats = sky.build(hip, doc["objects"], simple.load_mamajek(), shell.SKY_PTS)
    sky.report(doc["sky"], sky_stats, doc["objects"], doc["systems"], doc["shell"])
    log(f"sky: {sky_stats['stars']} background stars; figure vertices unmatched: {sky_stats['vertices_unmatched']}; "
        f"Hipparcos stars within 10 pc not in the census: {len(sky_stats['in_10pc_not_census'])}; "
        f"within 20 pc not in the layer: {len(sky_stats['in_20pc_not_census'])}")
    log("binary orbits:", binaries.run(doc))
    problems = validate.run(doc, objects, leaves, matches, meta) + shell_problems
    OUT.write_text(json.dumps(doc, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    log(f"wrote {OUT.relative_to(ROOT)} ({OUT.stat().st_size / 1024:.0f} KB)")
    if problems:
        log("VALIDATION FAILED:\n  " + "\n  ".join(problems))
        return 1
    if not args.no_build:
        from . import build
        log("built", build.run())
    return 0


SOURCES = [simple.REYLE_CITE, simple.K24_CITE, simple.EXO_CITE, simple.EXO_PAPER_CITE, binaries.CITE_ENTRY, gaia_dr4.CITE, gaia_dr4.NSD_CITE, simple.MAMAJEK_CITE,
           sky_src.HIP2_CITE, sky_src.HIP1_CITE, sky_src.D3C_CITE]


def assemble(objects, systems, pl, layer, meta, overrides) -> dict:
    disp = {d["reyle_system"]: d for d in _yaml(CUR / "display_names.yaml")}
    unknown = set(disp) - {s["reyle_name"] for s in systems.values()}
    if unknown:
        raise SystemExit(f"display_names.yaml: unknown census systems {sorted(unknown)}")
    # members that share a display name ('Luhman 16' x2) get their designation instead
    for s in systems.values():
        names = [objects[m]["name"] for m in s["members"]]
        for m in s["members"]:
            o = objects[m]
            if names.count(o["name"]) > 1:
                o["name"] = expand_designation(o["name_catalog"])
    # ids: object slugs and system slugs share one namespace (both are deep-link targets)
    used: set[str] = set()

    def uniq(s):
        base, n = slugify(s), 2
        out = base
        while out in used:
            out = f"{base}-{n}"
            n += 1
        used.add(out)
        return out

    sys_out = []
    order = sorted(systems.values(), key=lambda s: min(objects[m]["derived"]["dist_pc"] for m in s["members"]))
    for s in order:
        mem = sorted((objects[m] for m in s["members"]), key=lambda o: o["reyle_nb_obj"])
        dn = disp.get(s["reyle_name"])
        name = dn["name"] if dn else census.system_display_name(s, objects)
        s["id"] = uniq(dn.get("slug") if dn and dn.get("slug") else name)
        s["name"] = name
        s["aliases"] = (dn or {}).get("aliases", [])

        def lum_rank(o):
            L = o["phys"].get("lum", {}).get("v")
            V = o["derived"]["V"]
            return (L if L is not None else -1, -(V if V is not None else 99))
        s["primary"] = max(mem, key=lum_rank)["key"]
        if dn and len(mem) == 1:
            mem[0]["name"] = name
        for o in mem:
            o["name"] = ((dn or {}).get("objects") or {}).get(o["name_catalog"], o["name"])
    for o in sorted(objects.values(), key=lambda o: o["reyle_nb_obj"]):
        sname = systems[o["system"]]["name"]
        o["id"] = systems[o["system"]]["id"] if len(systems[o["system"]]["members"]) == 1 else uniq(o["name"])

    key2id = {o["key"]: o["id"] for o in objects.values()}
    pl_by_host = {}
    for p in pl:
        pl_by_host.setdefault(p["host"], []).append(p)

    def phys(x):
        return None if not x else {"v": r(x["v"], 5), "e": r(x.get("e"), 5), "ref": x["ref"], "est": bool(x.get("est"))}

    obj_out = []
    for o in sorted(objects.values(), key=lambda o: o["derived"]["dist_pc"]):
        a, dv = o["astrometry"], o["derived"]
        s = systems[o["system"]]
        k24 = o.get("k24") or {}
        keys = search_keys(o["name"], o["name_catalog"], o["ids"]["simbad"], o["ids"]["common"], o["ids"]["gj"],
                           o["ids"]["hd"], o["ids"]["hip"], o["ids"].get("gaia_edr3"), o["ids"].get("gaia_dr2"),
                           o["ids"].get("gaia_dr4"), k24.get("name"),
                           *[v for k, v in (k24.get("ids") or {}).items() if k in ("2MASS", "WISE", "LHS", "Wolf", "Ross",
                                                                                   "LP", "Giclas", "BD", "CD", "LTT", "SCR", "HR", "Karmn")])
        obj_out.append({
            "id": o["id"], "system": s["id"], "name": o["name"], "designation": expand_designation(o["name_catalog"]),
            "catalogName": o["name_catalog"], "kind": o["kind"], "group": o["group"],
            "groupFromCategory": o["group_from_category"], "census": o["census"],
            "flags": sorted(set(o["flags"])), "sptype": o["sptype"]["value"], "sptypeRef": o["sptype"]["ref"],
            "dist": {"pc": r(dv["dist_pc"], 5), "lo": r(dv["dist_pc_lo"], 5), "hi": r(dv["dist_pc_hi"], 5),
                     "ly": r(dv["dist_ly"], 4)},
            "xyz": [r(x, 5) for x in dv["xyz_gal"]],
            "lb": [r(dv["l"], 3), r(dv["b"], 3)],
            "V": r(dv["V"], 2), "Vsrc": dv["V_src"], "MV": r(dv["MV"], 2), "G": r(o["phot"]["G"] if o["phot"]["G"] is not None else o["phot"].get("G_dr4"), 2),
            "J": r(o["phot"]["J"], 2),
            "nakedEye": dv["naked_eye"], "constellation": dv["constellation"],
            "sunV": r(dv["sun_V"], 2), "sunConstellation": dv["sun_constellation"],
            "teff": phys(o["phys"].get("teff")), "mass": phys(o["phys"].get("mass")),
            "radius": phys(o["phys"].get("radius")), "lum": phys(o["phys"].get("lum")),
            "astrometry": {"ra": r(a["ra"], 7), "dec": r(a["dec"], 7), "epoch": a["epoch"], "plx": r(a["plx"], 4),
                           "plxErr": r(a["plx_err"], 4), "pmra": r(a["pmra"], 3), "pmdec": r(a["pmdec"], 3),
                           "rv": r(a["rv"], 3), "rvErr": r(a["rv_err"], 3), "src": a["src"]},
            "history": [{k: (r(v, 4) if isinstance(v, float) else v) for k, v in h.items()} for h in o["history"]],
            "dr4Alt": ({**o["dr4_alt"], "plx": r(o["dr4_alt"]["plx"], 4), "plx_err": r(o["dr4_alt"]["plx_err"], 4)}
                       if o.get("dr4_alt") else None),
            "dr4Match": o.get("dr4_match"),
            "rvAlt": ({**o["rv_alt"], "rv": r(o["rv_alt"]["rv"], 3), "rv_err": r(o["rv_alt"]["rv_err"], 3)}
                      if o.get("rv_alt") else None),
            "ids": {k: v for k, v in o["ids"].items() if v},
            "k24": ({"name": k24["name"], "match": k24["match"], "plx": k24["plx"], "plxRef": k24["plx_ref"]} if k24 else None),
            "comment": o["comment"], "notes": o["notes"], "keys": keys,
            "planets": [p["id"] for p in pl_by_host.get(o["key"], [])],
        })

    sys_list = []
    for s in order:
        mem = [key2id[m] for m in sorted(s["members"], key=lambda k: objects[k]["reyle_nb_obj"])]
        sp = [p for m in s["members"] for p in pl_by_host.get(m, [])]
        prim = objects[s["primary"]]
        sys_list.append({
            "id": s["id"], "name": s["name"], "catalogName": s["reyle_name"], "aliases": s["aliases"], "census": s["census"],
            "members": mem, "primary": key2id[s["primary"]], "n": len(mem),
            "dist": {"pc": r(prim["derived"]["dist_pc"], 5), "ly": r(prim["derived"]["dist_ly"], 4)},
            "planets": {st: sum(1 for p in sp if p["status"] == st) for st in ("confirmed", "candidate", "disputed")},
            "nakedEye": any(objects[m]["derived"]["naked_eye"] for m in s["members"]),
            "keys": search_keys(s["name"], s["reyle_name"], *s["aliases"]),
            "bibcode": next((objects[m]["system_bibcode"] for m in s["members"] if objects[m]["system_bibcode"]), None),
        })

    pl_out = []
    for p in pl:
        pl_out.append({
            "id": p["id"], "name": p["name"], "host": key2id[p["host"]], "system": systems[objects[p["host"]]["system"]]["id"],
            "status": p["status"], "note": p.get("note"), "refs": p.get("refs"), "asOf": p.get("as_of"),
            "method": p.get("method"), "year": p.get("disc_year"), "discRef": p.get("disc_ref"),
            "a": [r(x, 7) for x in p["a_au"]], "aRef": p.get("a_ref"),
            "period": [r(x, 8) for x in p["period_d"]], "periodRef": p.get("period_ref"),
            "ecc": r(p.get("ecc"), 3), "mass": [r(x, 4) for x in p["mass_earth"]], "massKind": p.get("mass_kind"),
            "massRef": p.get("mass_ref"), "radius": r(p.get("radius_earth"), 3), "src": p["src"],
            **planets.pack_orbit(p, r),
        })
    hz = {}
    for o in objects.values():
        t, L = o["phys"].get("teff"), o["phys"].get("lum")
        if o["key"] in pl_by_host and t and L:
            z = derive.hz_au(t["v"], L["v"])
            if z:
                hz[key2id[o["key"]]] = {"inner": r(z[0], 5), "outer": r(z[1], 5), "est": bool(t.get("est") or L.get("est"))}
    dr4_out = [{**x, "host": key2id[x["host"]], "system": systems[objects[x["host"]]["system"]]["id"]} for x in layer]

    return {
        "meta": {"title": "Meet the Neighbors", "built": meta["built"], "dataAsOf": meta["built"],
                 "retrieved": {k: v for k, v in meta.items() if k.endswith("_retrieved")},
                 "sources": SOURCES, "conventions": derive.CONVENTIONS,
                 "apex": derive.solar_apex_galactic(),
                 "galToIcrs": [[r(x, 9) for x in row] for row in derive.gal_to_icrs_matrix()],
                 "overrides": [{"match": o["match"], "ref": o["ref"], "reason": " ".join(o["reason"].split())} for o in overrides],
                 "counts": {}},
        "systems": sys_list, "objects": obj_out, "planets": pl_out, "hz": hz, "dr4": dr4_out,
    }


if __name__ == "__main__":
    sys.exit(main())
