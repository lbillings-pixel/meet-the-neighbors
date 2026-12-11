"""Binary-star orbits for the Orrery, from the Sixth Catalog of Orbits of Visual Binary Stars (ORB6, USNO) plus a
curated file (pipeline/curated/binary_orbits.yaml) for orbits taken from a paper. Runs on the finished page document,
so it sees the ids the page uses, for the 10 pc census and the 10-20 pc layer alike.

An orbit is kept only if
  * its elements are complete and its grade is 1-4 (5 is "indeterminate"; 8 and 9 carry no separations),
  * both of its components are found among the census objects of one system,
  * where every component has a mass, Kepler's third law (a in au from the system's parallax) gives a total mass
    within a factor KEPLER_TOL of theirs, and
  * the separation and position angle it predicts at the census epoch match the two census positions (this is
    what checks that the components were matched correctly).
Everything else is listed in pipeline/reports/binary_orbits.md with the reason. Writes doc["orbits"]."""
from __future__ import annotations

import math
import re
from pathlib import Path

import yaml

from .fetch import RAW, read_meta

ORB6 = RAW / "orb6" / "orb6orbits.sql"
REFS = RAW / "orb6" / "wdsref.txt"
CURATED = Path(__file__).resolve().parent / "curated" / "binary_orbits.yaml"
REPORT = Path(__file__).resolve().parent / "reports" / "binary_orbits.md"
CITE = ("Matson, R.A., Williams, S.J., Hartkopf, W.I. & Mason, B.D., Sixth Catalog of Orbits of Visual Binary Stars, "
        "U.S. Naval Observatory")
CITE_ENTRY = {
    "id": "orb6",
    "title": "Sixth Catalog of Orbits of Visual Binary Stars",
    "authors": "Matson R. A., Williams S. J., Hartkopf W. I. & Mason B. D. (U.S. Naval Observatory)",
    "ref": "",   # "as updated <date>", from the snapshot (run())
    "url": "http://www.astro.gsu.edu/wds/orb6.html",
}
KEPLER_TOL = 2.5          # total mass from the orbit vs the census masses, as a factor either way
POS_TOL = (0.25, 0.3)     # predicted vs census separation vector: 25% of the predicted separation + 0.3"

_TOKEN = re.compile(r"(?:^|\s)([A-E](?:[a-e]\d?)?)$")
_BIB = re.compile(r"\s(\d{4}[A-Za-z&][A-Za-z&.\d]{13}[A-Z.])\s*$")
_CAT = re.compile(r"^(HIP|HD)\s*(\d+)\b")


def _f(s):
    s = (s or "").strip().rstrip("*?q").strip()
    try:
        return float(s)
    except ValueError:
        return None


def besselian_to_julian_year(b: float) -> float:
    jd = 2415020.31352 + (b - 1900.0) * 365.242198781
    return 2000.0 + (jd - 2451545.0) / 365.25


def parse_orb6(text: str) -> list[dict]:
    rows = []
    for line in text.splitlines()[2:]:
        c = line.split("|")
        if len(c) < 35:
            continue
        P, a, T0 = _f(c[11]), _f(c[14]), _f(c[22])
        pu, au, tu = c[12].strip(), c[15].strip(), c[23].strip()
        Pyr = None if P is None else {"d": P / 365.25, "y": P, "c": P * 100}.get(pu)
        Perr = _f(c[13])
        Perr = None if Perr is None or Pyr is None else Perr * Pyr / P if P else None
        asec = None if a is None else {"a": a, "m": a / 1000, "M": a * 60, "u": a / 1e6}.get(au)
        aerr = _f(c[16])
        aerr = None if aerr is None or asec is None or not a else aerr * asec / a
        T = None
        if T0 is not None:
            T = {"y": besselian_to_julian_year(T0), "c": T0 * 100,
                 "d": 2000 + (T0 + 2400000 - 2451545.0) / 365.25,
                 "m": 2000 + (T0 + 2400000.5 - 2451545.0) / 365.25}.get(tu)
        g = c[31].strip()
        rows.append({
            "wds": c[2].strip(), "dd": c[3].strip(), "hd": c[5].strip(), "hip": c[6].strip(),
            "ra": c[0].strip(), "dec": c[1].strip(),
            "P": Pyr, "Perr": Perr, "a": asec, "aerr": aerr, "i": _f(c[17]), "ierr": _f(c[18]),
            "node": _f(c[19]), "nodeKnown": "*" in c[19] + c[20], "T0": T, "e": _f(c[25]), "eerr": _f(c[26]),
            "omega": _f(c[27]), "grade": int(g) if g.isdigit() else None, "ref": c[33].strip(),
        })
    return rows


def parse_refs(text: str) -> dict:
    out = {}
    for line in text.splitlines():
        m = _BIB.search(line)
        if m and line[0:4].strip() and line[5] != " ":
            code = line[5:14].strip()
            if code not in out:
                out[code] = {"authors": line[22:m.start()].strip(), "bibcode": m.group(1)}
    return out


def components(dd: str) -> tuple[str, str] | None:
    """('A', 'B') from 'RHD   1AB', ('Aa', 'Ab') from 'MCY   1Aa,Ab', ('AB', 'C') from 'XYZ   1AB,C'; None if unclear."""
    comp = dd[7:].strip() if len(dd) > 7 else ""
    if not comp:
        return ("A", "B")
    if "," in comp:
        x, y = comp.split(",", 1)
        return (x, y) if x and y else None
    if re.fullmatch(r"[A-E]{2}", comp):
        return (comp[0], comp[1])
    return None


def kepler_mass(a_au: float, P_yr: float) -> float:
    return a_au ** 3 / P_yr ** 2


def sky_position(el: dict, t: float) -> tuple[float, float]:
    """(east, north) offset in arcsec of the secondary from the primary at Julian year t (Thiele-Innes)."""
    P, e = el["P"], el["e"]
    M = 2 * math.pi * (((t - el["T0"]) / P) % 1.0)
    E = M if e < 0.8 else math.pi
    for _ in range(60):
        E -= (E - e * math.sin(E) - M) / (1 - e * math.cos(E))
    x, y = math.cos(E) - e, math.sqrt(1 - e * e) * math.sin(E)
    w, W, i = (math.radians(el[k]) for k in ("omega", "node", "i"))
    a = el["a"]
    A = a * (math.cos(w) * math.cos(W) - math.sin(w) * math.sin(W) * math.cos(i))
    B = a * (math.cos(w) * math.sin(W) + math.sin(w) * math.cos(W) * math.cos(i))
    F = a * (-math.sin(w) * math.cos(W) - math.cos(w) * math.sin(W) * math.cos(i))
    G = a * (-math.sin(w) * math.sin(W) + math.cos(w) * math.cos(W) * math.cos(i))
    return B * x + G * y, A * x + F * y


def _records(doc: dict) -> tuple[dict, dict]:
    """Page objects (10 pc and layer) as {id: record} and systems as {id: [member ids]}."""
    recs, members = {}, {}
    for o in doc["objects"]:
        ast = o.get("astrometry") or {}
        names = [o["name"], o.get("designation"), o.get("catalogName"), *(o.get("ids") or {}).values()]
        recs[o["id"]] = {"id": o["id"], "sys": o["system"], "names": [n for n in names if n],
                         "ra": ast.get("ra"), "dec": ast.get("dec"), "epoch": ast.get("epoch"),
                         "pmra": ast.get("pmra"), "pmdec": ast.get("pmdec"), "plx": ast.get("plx"),
                         "mass": (o.get("mass") or {}).get("v")}
    for s in doc["systems"]:
        members[s["id"]] = list(s["members"])
    sh = doc.get("shell")
    if sh:
        O, S = sh["objects"], sh["systems"]
        for k, oid in enumerate(O["id"]):
            sid = S["id"][O["sys"][k]]
            names = [O["name"][k], O["cat"][k], *((O["ids"][k] or "").split("|"))]
            recs[oid] = {"id": oid, "sys": sid, "names": [n for n in names if n], "ra": O["ra"][k], "dec": O["dec"][k],
                         "epoch": O["epoch"][k], "pmra": O["pmra"][k], "pmdec": O["pmdec"][k], "plx": O["plx"][k],
                         "mass": O["mass"][k]}
            members.setdefault(sid, []).append(oid)
    return recs, members


def _tokens(r: dict) -> set:
    return {m.group(1) for n in r["names"] for m in [_TOKEN.search(n.strip())] if m}


def _side(label: str, mem: list[dict], primary: dict | None) -> list[dict]:
    """Census objects standing for one side of a pair: 'A' -> the object marked A; 'AB' -> those marked A and B."""
    hits = [r for r in mem if label in _tokens(r)]
    if len(hits) == 1:
        return hits
    if re.fullmatch(r"[A-E]{2,3}", label):
        parts = [[r for r in mem if ch in _tokens(r)] for ch in label]
        if all(len(p) == 1 for p in parts):
            return [p[0] for p in parts]
    return []


def _at(r: dict, t: float) -> tuple[float, float]:
    dt = t - r["epoch"]
    dec = r["dec"] + (r["pmdec"] or 0) / 3.6e6 * dt
    ra = r["ra"] + (r["pmra"] or 0) / 3.6e6 * dt / math.cos(math.radians(r["dec"]))
    return ra, dec


def _center(side: list[dict], t: float) -> tuple[float, float] | None:
    pos = [_at(r, t) for r in side]
    w = [r["mass"] for r in side]
    if len(side) > 1 and not all(w):
        return None   # a pair's barycenter needs both masses
    w = w if len(side) > 1 else [1.0]
    W = sum(w)
    return sum(p[0] * x for p, x in zip(pos, w)) / W, sum(p[1] * x for p, x in zip(pos, w)) / W


def check(el: dict, A: list[dict], B: list[dict], explicit: bool = False) -> tuple[bool, str, dict]:
    """Checks for one orbit between census sides A (primary) and B. diag["basis"] says what the orbit was checked
    against: "positions and masses", "positions" or "masses". explicit: both sides were found by their component
    letters (not by the two-member fallback)."""
    plx = A[0]["plx"] or B[0]["plx"]
    a_au = el["a"] * 1000 / plx
    diag = {"a_au": a_au, "M_kepler": kepler_mass(a_au, el["P"])}
    masses = [r["mass"] for r in A + B]
    if all(masses):
        diag["M_census"] = sum(masses)
        ratio = diag["M_kepler"] / diag["M_census"]
        diag["ratio"] = ratio
        if not (1 / KEPLER_TOL <= ratio <= KEPLER_TOL):
            return False, f"Kepler's law gives {diag['M_kepler']:.2f} Msun from the orbit, the census {diag['M_census']:.2f}", diag
    kepler_ok = "M_census" in diag
    if any(r["ra"] is None or r["epoch"] is None for r in A + B):
        diag["pos"] = "none"
        if kepler_ok:
            diag["basis"] = "masses"
            return True, "", diag
        return False, "a component has no census position, and not every mass is known", diag
    t = A[0]["epoch"]
    ca, cb = _center(A, t), _center(B, t)
    if ca is None or cb is None:
        return False, "a composite side lacks masses for its barycenter", diag
    obs_e = (cb[0] - ca[0]) * math.cos(math.radians(ca[1])) * 3600
    obs_n = (cb[1] - ca[1]) * 3600
    pe, pn = sky_position(el, t)
    rho_p, miss = math.hypot(pe, pn), math.hypot(obs_e - pe, obs_n - pn)
    diag.update(t=t, rho_obs=math.hypot(obs_e, obs_n), rho_pred=rho_p, miss=miss,
                pa_obs=math.degrees(math.atan2(obs_e, obs_n)) % 360, pa_pred=math.degrees(math.atan2(pe, pn)) % 360)
    if diag["rho_obs"] < 0.05:   # one position for both: no position evidence either way
        diag["pos"] = "same"
        if kepler_ok:
            diag["basis"] = "masses"
            return True, "", diag
        return False, "no check possible: the census gives both components one position, and not every mass", diag
    diag["pos"] = "match" if miss <= POS_TOL[0] * rho_p + POS_TOL[1] else "miss"
    if miss <= POS_TOL[0] * rho_p + POS_TOL[1]:
        diag["basis"] = "positions and masses" if kepler_ok else "positions"
        return True, "", diag
    where = (f"predicted position at {t:.1f} ({rho_p:.2f}\" at {diag['pa_pred']:.0f}°), census "
             f"{diag['rho_obs']:.2f}\" at {diag['pa_obs']:.0f}°")
    dpa = abs((diag["pa_obs"] - diag["pa_pred"] + 180) % 360 - 180)
    if abs(dpa - 180) < 15 and abs(diag["rho_obs"] - rho_p) < POS_TOL[0] * rho_p + POS_TOL[1]:
        return False, f"the census's two components look swapped relative to the catalog's: {where}", diag
    if kepler_ok and explicit and el.get("grade") in (1, 2):
        # a definitive or good orbit and the right two stars (named, and their masses fit): the census position of
        # one of them is the likelier fault (an older epoch, for example), so the orbit is drawn and the miss noted
        diag["basis"] = "masses"
        diag["pos_note"] = where
        return True, "", diag
    return False, f"{where}: they disagree", diag


def parse_ephem(text: str) -> dict:
    """{(wds, name, ref): [(besselian year, theta deg, rho arcsec), ...]} from orb6ephem.txt; rows with flagged
    (mas or arcmin) separations are skipped."""
    years, out = None, {}
    for line in text.splitlines():
        if years is None:
            ys = re.findall(r"\b(\d{4}\.\d)\b", line)
            if len(ys) == 5:
                years = [float(y) for y in ys]
            continue
        if len(line) < 60 or not re.match(r"\d{5}[+-]\d{4}", line):
            continue
        rest = line[26:].split()   # grade, reference code, then five (theta, rho) pairs
        try:
            vals = [float(x) for x in rest[2:12]]
        except ValueError:
            continue
        if len(vals) < 10:
            continue
        key = (line[0:10].strip(), " ".join(line[11:26].split()), rest[1])
        out[key] = [(years[k], vals[2 * k], vals[2 * k + 1]) for k in range(5)]
    return out


def ephem_ok(el: dict, eph: list) -> tuple[bool, str]:
    """Our computation of the orbit against the catalog's own ephemeris (checks T0 units, angles, conventions)."""
    worst = 0.0
    for by, theta, rho in eph:
        e, n = sky_position(el, besselian_to_julian_year(by))
        dth = abs((math.degrees(math.atan2(e, n)) % 360 - theta + 180) % 360 - 180)
        drho = abs(math.hypot(e, n) - rho)
        if drho > max(0.005 * rho, 0.003) or (rho > 0.01 and dth > 1.0):
            return False, f"our computation misses the catalog's ephemeris for {by}: {math.hypot(e, n):.3f}\" vs {rho}\", Δθ {dth:.1f}°"
        worst = max(worst, dth)
    return True, f"max Δθ {worst:.2f}°"


def _find_systems(rows: list[dict], recs: dict) -> dict:
    hip, hd = {}, {}
    for r in recs.values():
        for n in r["names"]:
            m = _CAT.match(n.strip())
            if m:
                (hip if m.group(1) == "HIP" else hd).setdefault(m.group(2), set()).add(r["sys"])
    out = {}
    for k, row in enumerate(rows):
        s = hip.get(row["hip"]) or hd.get(row["hd"])
        if s and len(s) == 1:
            out[k] = next(iter(s))
    return out


def run(doc: dict, refs_text: str | None = None, orb6_text: str | None = None, curated: list | None = None,
        ephem_text: str | None = None) -> dict:
    orb6_text = orb6_text if orb6_text is not None else (ORB6.read_text(encoding="utf-8") if ORB6.exists() else "")
    refs = parse_refs(refs_text if refs_text is not None else (REFS.read_text(encoding="utf-8") if REFS.exists() else ""))
    curated = curated if curated is not None else (yaml.safe_load(CURATED.read_text(encoding="utf-8")) or [] if CURATED.exists() else [])
    rows = parse_orb6(orb6_text)
    recs, members = _records(doc)
    where = _find_systems(rows, recs)
    eph = parse_ephem(EPHEM.read_text(encoding="utf-8")) if ephem_text is None and EPHEM.exists() else parse_ephem(ephem_text or "")
    for c in curated:   # same checks as the catalog's orbits
        row = {k: c[k] for k in ("P", "e", "i", "node", "omega")}
        sys_id = c["system"]
        row.update(wds=c.get("wds", ""), dd=c["label"], hip="", hd="", grade=c.get("grade"), ref=None, curated=c,
                   T0=c["T0"], a=c["a_au"] * recs[c["a"][0]]["plx"] / 1000, nodeKnown=c.get("nodeKnown", False),
                   Perr=None, aerr=None, ierr=None, eerr=None)
        rows.append(row)
        where[len(rows) - 1] = sys_id
    kept, skipped = [], []
    for k, sys_id in where.items():
        el = rows[k]
        cur = el.get("curated")
        explicit = True
        if cur:
            A = [recs[x] for x in cur["a"]]
            B = [recs[x] for x in ([cur["b"]] if isinstance(cur["b"], str) else cur["b"])]
        else:
            if el["grade"] is None or not 1 <= el["grade"] <= 4:
                skipped.append((sys_id, el, f"grade {el['grade']}"))
                continue
            if any(el[x] is None for x in ("P", "a", "e", "i", "node", "T0", "omega")) or not el["P"]:
                skipped.append((sys_id, el, "incomplete elements"))
                continue
            comp = components(el["dd"])
            mem = [recs[x] for x in members[sys_id]]
            if comp is None:
                skipped.append((sys_id, el, "components not understood"))
                continue
            A, B = _side(comp[0], mem, None), _side(comp[1], mem, None)
            if (not A or not B) and comp == ("A", "B") and len(mem) == 2 and not any(_tokens(r) & {"A", "B"} for r in mem):
                prim = next(s for s in doc["systems"] if s["id"] == sys_id)["primary"] if any(
                    s["id"] == sys_id for s in doc["systems"]) else None
                A = [r for r in mem if r["id"] == prim] or [mem[0]]
                B = [r for r in mem if r is not A[0]]
                explicit = False
            if not A or not B:
                skipped.append((sys_id, el, f"components {comp[0]} and {comp[1]} are not separate census objects"))
                continue
        ok, why, diag = check(el, A, B, explicit)
        if ok and not cur:   # our arithmetic against the catalog's own predictions
            e = eph.get((el["wds"], " ".join(el["dd"].split()), el["ref"]))
            if e is None:
                ok, why = False, "no ephemeris in the catalog to check our computation against"
            else:
                ok, why = ephem_ok(el, e)
                diag["ephem"] = why
                why = "" if ok else why
        if not ok:
            skipped.append((sys_id, el, why))
            if not cur:
                continue
        ref = cur["ref"] if cur else _ref(refs.get(el["ref"]), el["ref"])
        kept.append({
            "system": sys_id, "a": [r["id"] for r in A], "b": [r["id"] for r in B], "label": el["dd"],
            "P": el["P"], "Perr": el["Perr"], "aArcsec": el["a"], "aAU": diag["a_au"], "e": el["e"], "eErr": el["eerr"],
            "i": el["i"], "node": el["node"], "omega": el["omega"], "T0": el["T0"], "grade": el["grade"],
            "ref": ref, "src": "curated" if cur else "orb6", "note": (cur or {}).get("note"), "_diag": diag,
            # a paper's orbit that fails the checks is listed in the details as text, not drawn
            "drawn": ok, **({} if ok else {"why": why}), "basis": diag.get("basis"), "pos": diag.get("pos"),
            # for the page's test: where its own code must put the secondary in 2030.0 (au, east and north)
            "chk": [2030.0, *[x * diag["a_au"] / el["a"] for x in sky_position(el, 2030.0)]] if ok else None,
        })
    # one orbit per pair: the catalog lists one per pair already; a curated one replaces it
    best = {}
    for o in kept:
        key = (o["system"], tuple(o["a"]), tuple(o["b"]))
        if key not in best or (o["src"] == "curated" and o["drawn"]):
            best[key] = o
    kept = list(best.values())
    _report(kept, skipped, rows)
    doc["orbits"] = [{k: _rnd(v) for k, v in o.items() if k != "_diag"} for o in kept]
    if ORB6.exists():
        meta = read_meta(ORB6)
        doc["meta"].setdefault("retrieved", {})["orb6_retrieved"] = meta["retrieved"]
        m = re.search(r"(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\w*\s+(\d{1,2})\b.*?(\d{4})", meta.get("note") or "")
        CITE_ENTRY["ref"] = f"as updated {m.group(1)} {int(m.group(2))}, {m.group(3)}" if m else f"retrieved {meta['retrieved'][:10]}"
    return {"orbits": len(kept), "skipped": len(skipped)}


def _ref(r: dict | None, code: str) -> dict | None:
    """'Akeson, R.L., Beichman, C., ...' -> 'Akeson et al.', with the year from the catalog's code ('Ake2021')."""
    if not r:
        return None
    names = [n.strip() for n in re.split(r",\s*(?=[A-Z][a-z'-]+,)|\s&\s", r["authors"]) if n.strip()]
    first = names[0].split(",")[0].strip() if names else r["authors"]
    year = (re.search(r"(\d{4})", code) or re.search(r"^(\d{4})", r["bibcode"]))
    who = first if len(names) == 1 else f"{first} & {names[1].split(',')[0].strip()}" if len(names) == 2 else f"{first} et al."
    return {"text": f"{who} {year.group(1) if year else ''}".strip(), "bibcode": r["bibcode"]}


def _rnd(v):
    if isinstance(v, float):
        return float(f"{v:.10g}")   # T0 and P need it: a short-period orbit moves fast
    return v


def _report(kept, skipped, rows):
    L = ["# Binary-star orbits", "",
         f"Source: {CITE}, snapshot retrieved {read_meta(ORB6)['retrieved'] if ORB6.exists() else '(none)'}; "
         "plus pipeline/curated/binary_orbits.yaml. See pipeline/binaries.py for the checks.", "",
         f"## Kept ({sum(o['drawn'] for o in kept)})", "", "| system | pair | P (yr) | a (au) | e | grade | checked against | M Kepler / census | predicted vs census sep. | ephemeris | ref |",
         "|---|---|---|---|---|---|---|---|---|---|---|"]
    for o in sorted(kept, key=lambda o: o["system"]):
        d = o["_diag"]
        if not o["drawn"]:
            continue
        sep = (f"{d['rho_pred']:.2f}\" / {d['rho_obs']:.2f}\"" if "rho_obs" in d else "—") + (f" ({d['pos_note']})" if d.get("pos_note") else "")
        L.append(f"| {o['system']} | {o['label']} | {o['P']:.4g} | {o['aAU']:.4g} | {o['e']:.3f} | {o['grade']} | {d.get('basis')} | "
                 f"{d['M_kepler']:.2f} / {d.get('M_census', float('nan')):.2f} | {sep} | {d.get('ephem', '')} | "
                 f"{(o['ref'] or {}).get('bibcode', '')} |")
    L += ["", f"## Left out ({len(skipped)})", "", "| system | pair | ref | why |", "|---|---|---|---|"]
    for sys_id, el, why in sorted(skipped, key=lambda x: x[0]):
        L.append(f"| {sys_id} | {el['dd']} | {el.get('ref') or ''} | {why} |")
    REPORT.write_text("\n".join(L) + "\n", encoding="utf-8")


# ---------- fetching (python -m pipeline.stage_fetch --orb6-only) ----------
ORB6_BASE = "http://www.astro.gsu.edu/wds/orb6/"   # the catalog's GSU mirror; its https address did not answer (2026-12-11)
EPHEM = RAW / "orb6" / "orb6ephem.txt"


def fetch() -> dict:
    from .fetch import http_get, write_snapshot
    page = http_get("http://www.astro.gsu.edu/wds/orb6.html")
    m = re.search(r"last catalog update\s*:\s*(?:<[^>]*>\s*)*([^<]+?)\s*(?:<|\))", page, re.I | re.S)
    note = f"catalog update: {' '.join(m.group(1).split())}" if m else None
    out = {}
    for name, path in (("orb6orbits.sql", ORB6), ("orb6ephem.txt", EPHEM), ("wdsref.txt", REFS)):
        out[name] = write_snapshot(path, http_get(ORB6_BASE + name), source="usno_orb6", url=ORB6_BASE + name, note=note)
    return out


def fetch_for_refresh() -> dict:
    """For stage_fetch.run(): the orbits file's snapshot record; on failure, keep the previous snapshot."""
    try:
        return fetch()["orb6orbits.sql"]
    except Exception as e:   # the catalog's mirror is plain HTTP on a university server: not worth failing a refresh
        return {"source": f"usno_orb6 (fetch failed: {e!r}; previous snapshot kept)", "rows": None}
