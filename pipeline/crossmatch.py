"""Match census objects (Reylé) to Kirkpatrick 2024 leaves.

Order: Gaia (E)DR3 ID -> exact catalog IDs (GJ, HIP, HD) -> normalized names -> position
(both propagated to J2016.0) within 10". Close pairs that share an inherited position are
disambiguated by their component letter. Each match records how it was made."""
from __future__ import annotations

import math
import re

from .names import search_keys
from .sources.gaia_dr4 import propagate

_LETTER = re.compile(r"\s([A-F][a-c]?|[a-c])$")


def _norm(s):
    k = search_keys(s.replace("NAME ", "").replace("* ", "")) if s else []
    return k[0] if k else None


def _letter(name: str | None) -> str | None:
    if not name:
        return None
    m = _LETTER.search(name.strip())
    return m.group(1) if m else None


def _sep_arcsec(a, b):
    (r1, d1), (r2, d2) = a, b
    dra = (r1 - r2 + 180) % 360 - 180
    return math.hypot(dra * math.cos(math.radians((d1 + d2) / 2)), d1 - d2) * 3600


def match(objects: dict, k_leaves: list[dict]) -> dict:
    """Returns {object_key: (leaf_index, method)}; one-to-one."""
    by_gaia, by_id, by_name = {}, {}, {}
    for i, l in enumerate(k_leaves):
        if l["gaia"]:
            by_gaia.setdefault(l["gaia"], []).append(i)
        for c in ("GJ", "HIP", "HD"):
            v = l["ids"].get(c)
            if v:
                by_id.setdefault(_norm(v), []).append(i)
        for n in l["names"]:
            for part in (n or "").split("|"):
                k = _norm(part)
                if k:
                    by_name.setdefault(k, []).append(i)
    used, out = set(), {}

    def take(okey, cands, method):
        cands = [c for c in dict.fromkeys(cands) if c not in used]
        if len(cands) == 1:
            out[okey] = (cands[0], method)
            used.add(cands[0])
            return True
        return False

    objs = sorted(objects.values(), key=lambda o: o["reyle_nb_obj"])
    for o in objs:  # pass 1: Gaia
        g = o["ids"]["gaia_edr3"] or o["ids"]["gaia_dr2"]
        if g and g in by_gaia:
            take(o["key"], by_gaia[g], "gaia_id")
    for o in objs:  # pass 2: catalog IDs
        if o["key"] in out:
            continue
        for c in ("gj", "hip", "hd"):
            v = o["ids"].get(c)
            if v and _norm(v) in by_id and take(o["key"], by_id[_norm(v)], f"{c}_id"):
                break
    for o in objs:  # pass 3: names
        if o["key"] in out:
            continue
        for n in (o["ids"]["reyle"], o["ids"]["simbad"], o["ids"]["common"]):
            k = _norm(n)
            if k and k in by_name and take(o["key"], by_name[k], "name"):
                break
    # pass 4: position at J2016.0, letter-disambiguated
    kpos = []
    for i, l in enumerate(k_leaves):
        if l["ra"] is None or l["dec"] is None:
            kpos.append(None)
            continue
        kpos.append(propagate(l["ra"], l["dec"], l["pmra"] or 0, l["pmdec"] or 0, l["epoch"] or 2016.0, 2016.0))
    for o in objs:
        if o["key"] in out:
            continue
        a = o["astrometry"]
        if a["ra"] is None:
            continue
        p = propagate(a["ra"], a["dec"], a["pmra"] or 0, a["pmdec"] or 0, a["epoch"] or 2016.0, 2016.0)
        near = [i for i, q in enumerate(kpos) if q and i not in used and abs(q[1] - p[1]) < 0.01
                and _sep_arcsec(p, q) < 10]
        if len(near) > 1:
            lt = _letter(o["ids"]["reyle"])
            near = [i for i in near if _letter(k_leaves[i]["name"]) == lt] or near
        take(o["key"], near, "position") if len(near) == 1 else None
    # pass 5: leftover components of the same system, paired by order when counts agree
    # (e.g. Reylé "chi Dra A/B" vs Kirkpatrick "chi Dra Aa/Ab"). Reported as tentative.
    groups = {}
    for o in objs:
        if o["key"] not in out and o["astrometry"]["ra"] is not None:
            groups.setdefault(o["system"], []).append(o)
    for sys_key, members in groups.items():
        # cluster members by the set of unmatched Kirkpatrick leaves within 5" (a close pair
        # shares one inherited position on the Kirkpatrick side); pair only inside a cluster
        clusters = {}
        for o in members:
            a = o["astrometry"]
            p = propagate(a["ra"], a["dec"], a["pmra"] or 0, a["pmdec"] or 0, a["epoch"] or 2016.0, 2016.0)
            near = tuple(sorted(i for i, q in enumerate(kpos) if q and i not in used
                                and abs(q[1] - p[1]) < 0.01 and _sep_arcsec(p, q) < 5))
            if near:
                clusters.setdefault(near, []).append(o)
        for cands, mem in clusters.items():
            if len(cands) == len(mem) and not any(i in used for i in cands):
                for o, i in zip(sorted(mem, key=lambda o: o["ids"]["reyle"]),
                                sorted(cands, key=lambda i: k_leaves[i]["name"])):
                    out[o["key"]] = (i, "system_order")
                    used.add(i)
    return out
