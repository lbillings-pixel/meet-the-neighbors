"""Hand-added objects from data/additions.yaml, merged last and validated strictly."""
from __future__ import annotations

import datetime as dt
import math
from pathlib import Path

import yaml

from .names import expand_designation
from .sources.gaia_dr4 import propagate

PATH = Path(__file__).resolve().parent.parent / "data" / "additions.yaml"
REQUIRED = ("name", "kind", "ra", "dec", "epoch", "plx", "plx_err", "citation", "added")
KINDS = ("star", "low-mass star", "brown dwarf", "white dwarf")


class AdditionError(ValueError):
    pass


def load() -> list[dict]:
    if not PATH.exists():
        return []
    data = yaml.safe_load(PATH.read_text(encoding="utf-8")) or []
    if not isinstance(data, list):
        raise AdditionError("data/additions.yaml must be a YAML list")
    return data


def merge(objects: dict, systems: dict, entries: list[dict]) -> list[str]:
    log = []
    for i, e in enumerate(entries):
        where = f"additions.yaml entry {i + 1} ({e.get('name', '?')})"
        missing = [k for k in REQUIRED if e.get(k) in (None, "")]
        if missing:
            raise AdditionError(f"{where}: missing {', '.join(missing)}")
        if e["kind"] not in KINDS:
            raise AdditionError(f"{where}: kind must be one of {KINDS}")
        try:
            added = dt.date.fromisoformat(str(e["added"]))
        except ValueError as ex:
            raise AdditionError(f"{where}: 'added' must be YYYY-MM-DD") from ex
        if not (0 <= float(e["ra"]) < 360 and -90 <= float(e["dec"]) <= 90 and float(e["plx"]) > 0):
            raise AdditionError(f"{where}: ra/dec/plx out of range")
        p = propagate(float(e["ra"]), float(e["dec"]), float(e.get("pmra") or 0), float(e.get("pmdec") or 0), float(e["epoch"]), 2016.0)
        for o in objects.values():
            if o["name_catalog"].lower() == str(e["name"]).lower():
                raise AdditionError(f"{where}: name already in the census ({o['name_catalog']})")
            a = o["astrometry"]
            q = propagate(a["ra"], a["dec"], a["pmra"] or 0, a["pmdec"] or 0, a["epoch"] or 2016.0, 2016.0)
            dra = (p[0] - q[0] + 180) % 360 - 180
            if math.hypot(dra * math.cos(math.radians(p[1])), p[1] - q[1]) * 3600 < 3:
                raise AdditionError(f"{where}: within 3\" of census object {o['name_catalog']}")
        n = len(objects) + 1
        key = f"a{i + 1}"
        sys_key = None
        if e.get("system"):
            for s in systems.values():
                if s["reyle_name"] == e["system"]:
                    sys_key = s["key"]
            if sys_key is None:
                raise AdditionError(f"{where}: system {e['system']!r} not found")
        else:
            sys_key = f"add{i + 1}"
            systems[sys_key] = {"key": sys_key, "reyle_nb_sys": None, "reyle_name": e["name"], "members": [],
                                "census": "addition"}
        objects[key] = {
            "key": key, "system": sys_key, "reyle_nb_obj": 10_000 + n, "census": "addition", "reyle_cat": None,
            "kind": e["kind"], "class_uncertain": bool(e.get("class_uncertain")),
            "name_catalog": e["name"], "name": expand_designation(e.get("common_name") or e["name"]),
            "ids": {"reyle": None, "simbad": e.get("simbad"), "common": e.get("common_name"), "gj": e.get("gj"),
                    "hd": e.get("hd"), "hip": e.get("hip"), "gaia_dr2": None, "gaia_edr3": e.get("gaia_dr3"),
                    "gaia_dr4": e.get("gaia_dr4")},
            "sptype": {"value": e.get("sptype"), "ref": e.get("sptype_ref") or e["citation"], "method": None},
            "astrometry": {"ra": float(e["ra"]), "dec": float(e["dec"]), "epoch": float(e["epoch"]),
                           "plx": float(e["plx"]), "plx_err": float(e["plx_err"]),
                           "pmra": e.get("pmra"), "pmdec": e.get("pmdec"), "pmra_err": None, "pmdec_err": None,
                           "rv": e.get("rv"), "rv_err": None,
                           "src": {"plx": f"addition:{e['citation']}", "pm": f"addition:{e['citation']}",
                                   "rv": f"addition:{e['citation']}" if e.get("rv") is not None else None,
                                   "pos": f"addition:{e['citation']}"}},
            "phot": {"V": e.get("V"), "V_src": "addition" if e.get("V") is not None else None, "G": e.get("G"),
                     "G_est": None, "BP": e.get("BP"), "RP": e.get("RP"), "J": e.get("J"), "H": None, "K": None},
            "comment": e.get("note"), "system_bibcode": None,
            "flags": ["addition"] + (["class_uncertain"] if e.get("class_uncertain") else []),
            "notes": [{"text": f"Added by hand on {added.isoformat()}.", "ref": e["citation"]}], "history": [],
        }
        systems[sys_key]["members"].append(key)
        log.append(f"added {e['name']} ({e['citation']}, {added})")
    return log
