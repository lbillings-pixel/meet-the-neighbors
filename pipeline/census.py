"""Build the object/system model from the Reylé 10 pc sample (accepted + candidates).

Every value carries the reference Reylé gives for it. Where Reylé leaves a reference blank
because the value was taken from another member of the system, we record that explicitly."""
from __future__ import annotations

import re

from .names import GENITIVE, expand_designation

_VARSTAR = re.compile(r"^(?:V\d{3,4}|[A-Z]{1,2})\s+(?P<c>[A-Z][a-z]{2})(?:\s+[A-H][a-c]?)?$")


def is_variable_designation(name: str | None) -> bool:
    """'CN Leo', 'V577 Mon A': a variable-star designation, which we keep as an alias rather
    than the display name (the object's catalog name is more recognizable: 'Wolf 359')."""
    m = _VARSTAR.match(name or "")
    return bool(m and m.group("c") in GENITIVE)


def display_name(common: str | None, catalog: str) -> str:
    return expand_designation(common if common and not is_variable_designation(common) else catalog)


CLASS_FROM_CAT = {"*": "star", "LM": "low-mass star", "BD": "brown dwarf", "WD": "white dwarf"}


def f(x):
    try:
        return float(x) if x not in ("", None) else None
    except ValueError:
        return None


def _ref(bib: str, fallback: str = "taken from another member of the system (Reylé et al.)"):
    return bib if bib else fallback


def build(rows: list[dict]) -> tuple[dict, dict, list[dict]]:
    """Returns (objects by key, systems by key, reyle_planets)."""
    objects, systems, planets = {}, {}, []
    for r in rows:
        nb_obj, nb_sys = int(r["nb_obj"]), int(r["nb_sys"])
        skey = f"s{nb_sys}"
        sysd = systems.setdefault(skey, {"key": skey, "reyle_nb_sys": nb_sys,
                                         "reyle_name": r["system_name"], "members": [],
                                         "census": "candidate" if nb_obj > 1000 else "accepted"})
        if r["obj_cat"] == "Planet":
            planets.append({"name": r["obj_name"], "system": skey, "comment": r["comment"],
                            "bibcode": r["system_bibcode"]})
            continue
        cat = r["obj_cat"].rstrip("?")
        comment = r["comment"].strip()
        g_measured = r["g_code"] in ("2", "3")
        o = {
            "key": f"r{nb_obj}",
            "system": skey,
            "reyle_nb_obj": nb_obj,
            "census": "candidate" if nb_obj > 1000 else "accepted",
            "reyle_cat": r["obj_cat"],
            "kind": CLASS_FROM_CAT[cat],
            "class_uncertain": r["obj_cat"].endswith("?"),
            "name_catalog": r["obj_name"],
            "name": display_name(r["common_name"], r["obj_name"]),
            "ids": {
                "reyle": r["obj_name"], "simbad": r["simbad_name"] or None,
                "common": r["common_name"] or None, "gj": r["gj"] or None,
                "hd": r["hd"] or None, "hip": r["hip"] or None,
                "gaia_dr2": r["gaia_dr2"] or None, "gaia_edr3": r["gaia_edr3"] or None,
            },
            "sptype": {"value": r["sp_type"] or None, "ref": r["sp_bibcode"] or None,
                       "method": r["sp_method"] or None},
            "astrometry": {
                "ra": f(r["ra"]), "dec": f(r["dec"]), "epoch": f(r["epoch"]),
                "plx": f(r["parallax"]), "plx_err": f(r["parallax_error"]),
                "pmra": f(r["pmra"]), "pmdec": f(r["pmdec"]),
                "pmra_err": f(r["pmra_error"]), "pmdec_err": f(r["pmdec_error"]),
                "rv": f(r["rv"]), "rv_err": f(r["rv_error"]),
                "src": {"plx": "reyle2023:" + _ref(r["parallax_bibcode"]),
                        "pm": "reyle2023:" + _ref(r["pm_bibcode"]),
                        "rv": ("reyle2023:" + r["rv_bibcode"]) if r["rv"] else None,
                        "pos": "reyle2023"},
            },
            "phot": {
                "V": f(r["mag_v"]), "V_src": "reyle2023" if r["mag_v"] else None,
                "G": f(r["mag_g"]) if g_measured else None,
                "G_est": None if g_measured else f(r["mag_g_estimate"]),
                "BP": f(r["mag_gbp"]), "RP": f(r["mag_grp"]),
                "J": f(r["mag_j"]), "H": f(r["mag_h"]), "K": f(r["mag_k"]),
            },
            "comment": comment or None,
            "system_bibcode": r["system_bibcode"] or None,
            "flags": [],
            "notes": [],
            "history": [],
        }
        if "only an estimate" in comment.lower():
            o["flags"].append("distance_estimated")
        if o["class_uncertain"]:
            o["flags"].append("class_uncertain")
        if o["census"] == "candidate":
            o["flags"].append("candidate")
        objects[o["key"]] = o
        sysd["members"].append(o["key"])
    return objects, systems, planets


_SUFFIX = re.compile(r"\s+(?:[A-H][a-c]?|[A-H]{2,4}|[a-c])$")


def system_display_name(sysd: dict, objects: dict) -> str:
    """Prefer a common name shared by the members ('Luhman 16'), else the system name with
    designations expanded ('alf Cen' -> 'α Centauri')."""
    mem = [objects[k] for k in sysd["members"]]
    commons = [m["ids"]["common"] for m in mem if m["ids"]["common"] and not is_variable_designation(m["ids"]["common"])]
    base = sysd["reyle_name"]
    if len(mem) == 1:
        return mem[0]["name"]
    if commons and len(set(_SUFFIX.sub("", c) for c in commons)) == 1 and len(commons) == len(mem):
        return expand_designation(_SUFFIX.sub("", commons[0]))
    return expand_designation(base)
