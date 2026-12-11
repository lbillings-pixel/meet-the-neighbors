"""'The sky from another star': the background star list and constellation figures baked into the
page, and a report. The page moves the observer; this module only prepares the stars.

Every Hipparcos star that could appear at V <= LIMIT from some point within OBS_PC (20.5 pc: the
farthest observer, a system primary of the 10-20 pc layer, is checked against it) is kept (see
sources/sky.py for the fetch-side cut, repeated here exactly). Stars that are 10 pc census objects
are dropped from this list: the page draws those from the census itself, so a neighbor is never
drawn twice. Stars that are points of the 10-20 pc layer stay in the list (Hipparcos measured their
combined light, which the layer may not have: Capella) but take the layer's position, so each star
has one place; layer points with no Hipparcos star are drawn by the page from the layer's data.
Constellation figure vertices are tied to the nearest Hipparcos star (or census object) so the
figures distort with the stars when the observer moves."""
from __future__ import annotations

import math
from collections import Counter
from pathlib import Path

import numpy as np
from astropy.coordinates import SkyCoord
import astropy.units as u

from .sources.sky import OBS_PC

LIMIT = 6.5             # faintest magnitude drawn (a very dark sky); the naked-eye convention stays 6.0
PLX_SNR_MIN = 5.0       # below this a parallax is not used: the star keeps its Earth direction and brightness
MATCH_ARCSEC = 360.0    # figure vertex -> Hipparcos star
REPORT = Path(__file__).resolve().parent / "reports" / "sky.md"


def _galactic_unit(ra, dec):
    c = SkyCoord(ra=np.asarray(ra) * u.deg, dec=np.asarray(dec) * u.deg, frame="icrs").galactic
    return c.cartesian.xyz.value.T          # (n, 3) unit vectors


def _teff_from_bv(mam_rows):
    pts = sorted({(r["B-V"], r["Teff"]) for r in mam_rows if r.get("B-V") is not None and r.get("Teff")})
    bv = np.array([p[0] for p in pts])
    te = np.array([p[1] for p in pts])
    # B-V is not monotonic at the cool end; keep the first (hottest) Teff for each B-V step
    keep = np.concatenate([[True], np.diff(bv) > 0])
    bv, te = bv[keep], te[keep]
    return lambda x: None if x is None else float(np.interp(x, bv, te))


def build(hip: dict, objects: list[dict], mam_rows: list[dict], shell_pts: list[dict] | None = None) -> tuple[dict, dict]:
    """hip: sources.sky.load(); objects: assembled page objects; shell_pts: shell.SKY_PTS (the layer's drawn
    points). Returns (sky section, stats)."""
    shell_pts = shell_pts or []
    teff = _teff_from_bv(mam_rows)
    by_hip = {}
    for o in objects:
        h = (o["ids"].get("hip") or "").replace("HIP", "").strip()
        if h.isdigit():
            by_hip[int(h)] = o["id"]

    stars = list(hip["stars"].values())
    xyz = _galactic_unit([s["ra"] for s in stars], [s["dec"] for s in stars])
    for s, v in zip(stars, xyz):
        s["u"] = v
        ok = s["plx"] is not None and s["plx"] > 0 and s["plx_err"] and s["plx"] / s["plx_err"] >= PLX_SNR_MIN
        s["d"] = 1000.0 / s["plx"] if ok else None

    # census objects as 3D points, for position matching of Hipparcos stars the census lists without a HIP id
    cen = [(o["id"], np.array(o["xyz"]), o["dist"]["pc"]) for o in objects]

    def census_match(s):
        if s["hip"] in by_hip:
            return by_hip[s["hip"]], "hip"
        if s["d"] is None or s["d"] > 12:
            return None, None
        p = s["u"] * s["d"]
        best = min(cen, key=lambda c: np.linalg.norm(c[1] - p))
        sep = np.linalg.norm(best[1] - p)
        ang = math.degrees(math.acos(max(-1, min(1, float(np.dot(best[1] / np.linalg.norm(best[1]), s["u"]))))))
        # same direction (proper motion over ~25 years can move a nearby star a few arcminutes) and distance
        return (best[0], "position") if ang < 0.25 and sep < 0.1 * best[2] + 0.05 else (None, None)

    # the layer's points, by Hipparcos number (unique only) and by position
    sp_by_hip: dict[int, list[int]] = {}
    for k, q in enumerate(shell_pts):
        for h in q["hips"]:
            sp_by_hip.setdefault(h, []).append(k)
    sp_xyz = np.array([q["xyz"] for q in shell_pts]) if shell_pts else np.zeros((0, 3))
    sp_d = np.linalg.norm(sp_xyz, axis=1) if shell_pts else np.zeros(0)

    def shell_match(s):
        hit = sp_by_hip.get(s["hip"], [])
        if len(hit) == 1:
            return hit[0], "hip"
        if not shell_pts:
            return None, None
        cosang = np.clip(sp_xyz @ s["u"] / sp_d, -1.0, 1.0)
        # the same star where Hipparcos's parallax is off (binaries: HD 99279 AB): within 1.5' of the point's direction
        # and within 1 mag of its V, or, where the point has no V (HD 3443 AB), within 25 % of its distance
        plx = s["plx"] or 0
        near = (cosang > math.cos(math.radians(1.5 / 60))) & np.array([
            abs(q["V"] - s["V"]) <= 1.0 if q["V"] is not None else 0.75 * sp_d[k] <= (1000 / plx if plx > 0 else 1e9) <= 1.25 * sp_d[k]
            for k, q in enumerate(shell_pts)])
        if near.any():
            return int(np.argmax(np.where(near, cosang, -2.0))), "direction and V"
        if s["d"] is None or s["d"] > OBS_PC + 2:
            return None, None
        # the point nearest in direction among those at a matching distance (a system's points can lie within
        # 0.25 deg of each other at different parallaxes, so the nearest in 3D need not be the right one)
        p = s["u"] * s["d"]
        sep = np.linalg.norm(sp_xyz - p, axis=1)
        ok = (cosang > math.cos(math.radians(0.25))) & (sep < 0.1 * sp_d + 0.05)
        if not ok.any():
            return None, None
        return int(np.argmax(np.where(ok, cosang, -2.0))), "position"

    def could_be_seen(s):
        if s["V"] <= LIMIT:
            return True
        if s["plx"] is None or s["plx"] <= 0:
            return False
        p_close = s["plx"] + 3 * (s["plx_err"] or 0)
        if p_close >= 1000 / (OBS_PC + 0.5):
            return True
        return s["V"] + 5 * math.log10(1 - OBS_PC / 1000 * p_close) <= LIMIT

    # figure vertices -> Hipparcos stars
    feats = hip["lines"]["features"]
    verts = [(f["id"], si, vi, c) for f in feats for si, seg in enumerate(f["geometry"]["coordinates"]) for vi, c in enumerate(seg)]
    vu = _galactic_unit([(c[0] % 360) for _, _, _, c in verts], [c[1] for _, _, _, c in verts])
    su = np.array([s["u"] for s in stars])
    bright = np.array([s["V"] <= 7.5 for s in stars])
    # census objects by direction, for vertices whose star has no Hipparcos astrometry (e.g. ξ UMa)
    cu = _galactic_unit([o["astrometry"]["ra"] for o in objects], [o["astrometry"]["dec"] for o in objects])
    vert_star = []
    unmatched = []
    cos_lim = math.cos(math.radians(MATCH_ARCSEC / 3600))
    for (cid, si, vi, c), v in zip(verts, vu):
        cosang = su @ v
        cand = np.where(bright & (cosang > cos_lim))[0]
        if not len(cand):
            cc = cu @ v
            k = int(np.argmax(cc))
            if cc[k] > cos_lim:
                vert_star.append(("census", objects[k]["id"]))
                continue
            vert_star.append(None)
            unmatched.append((cid, c))
            continue
        # nearest; between near-equal separations prefer the brighter star
        k = max(cand, key=lambda i: (round(float(cosang[i]), 7), -stars[i]["V"]))
        vert_star.append(int(k))
    used_as_vertex = {k for k in vert_star if isinstance(k, int)}

    out_idx, stats_census, in10_not_census = {}, {"hip": 0, "position": 0}, []
    shell_how = []
    stats_shell, in20_not_census, shell_bg = {"hip": 0, "position": 0, "direction and V": 0}, [], {}
    rows = []
    for i, s in enumerate(stars):
        oid, how = census_match(s)
        if oid:
            s["census"] = oid
            stats_census[how] += 1
            continue
        k, how = shell_match(s)
        if k is not None:
            # a point of the 10-20 pc layer: it keeps Hipparcos's V (the light measured there) and takes the layer's
            # position, so the star and the layer agree on where it is (the observer, if this is its system, is there)
            q = shell_pts[k]
            s["hip_d"], s["d"] = s["d"], float(sp_d[k])
            s["u"] = sp_xyz[k] / sp_d[k]
            s["shell_pt"] = k
            stats_shell[how] += 1
            if how != "hip":
                shell_how.append((s["hip"], s["V"], s["hip_d"], float(sp_d[k]), how, " + ".join(q["members"]), q["V"]))
        elif s["d"] is not None and s["d"] <= 10:
            # Hipparcos puts it inside 10 pc but the (Gaia-based) census does not have it: its
            # parallax is not trusted, so it keeps its Earth direction and brightness
            in10_not_census.append(dict(s))
            s["d"] = None
        elif s["d"] is not None and shell_pts and s["plx"] - 3 * s["plx_err"] >= 50:
            # Hipparcos puts it inside 20 pc by 3 sigma and the layer does not have it: listed only. Unlike inside 10 pc,
            # absence from the layer's 50-100 mas cut is no evidence against the parallax (a star on either edge, or one
            # the 10 pc census lacks), so it keeps its Hipparcos distance
            in20_not_census.append(dict(s))
        if could_be_seen(s) or i in used_as_vertex or s.get("shell_pt") is not None:
            out_idx[i] = len(rows)
            if s.get("shell_pt") is not None:
                shell_bg[len(rows)] = s["shell_pt"]
            rows.append(s)

    names = hip["starnames"]
    name_list = []
    for j, s in enumerate(rows):
        n = (names.get(str(s["hip"])) or {}).get("name")
        if n:
            name_list.append([j, n])

    def vref(k):
        if k is None:
            return None
        if isinstance(k, tuple):
            return k[1]
        s = stars[k]
        return s["census"] if s.get("census") else out_idx[k]

    cnames = {f["id"]: f["properties"]["name"] for f in hip["names"]["features"]}
    figures, it = [], iter(vert_star)
    for f in feats:
        segs = []
        for seg in f["geometry"]["coordinates"]:
            refs = [vref(next(it)) for _ in seg]
            # a segment through an unmatched vertex is split there, never bridged
            run = []
            for rf in refs + [None]:
                if rf is None:
                    if len(run) >= 2:
                        segs.append(run)
                    run = []
                else:
                    run.append(rf)
        figures.append({"id": f["id"], "name": cnames.get(f["id"], f["id"]), "lines": segs})

    r5 = lambda x: round(float(x), 5)
    sky = {
        "limit": LIMIT, "plxSnrMin": PLX_SNR_MIN, "epoch": 1991.25, "obsMax": OBS_PC,
        # background star -> the layer point it is (the page skips those points as neighbors)
        "shellPt": {str(j): shell_pts[k]["pt"] for j, k in shell_bg.items()},
        "stars": {
            "x": [r5(s["u"][0]) for s in rows], "y": [r5(s["u"][1]) for s in rows], "z": [r5(s["u"][2]) for s in rows],
            "d": [float(f"{s['d']:.4g}") if s["d"] is not None else 0 for s in rows],
            "V": [round(s["V"], 2) for s in rows],
            "t": [int(round(teff(s["bv"]) / 10) * 10) if s["bv"] is not None else 0 for s in rows],
            "hip": [s["hip"] for s in rows],
        },
        "names": name_list,
        "figures": figures,
        "license": hip["license"],
    }
    stats = {"stars": len(rows), "census_by_hip": stats_census["hip"], "census_by_position": stats_census["position"],
             "no_parallax_used": sum(1 for s in rows if s["d"] is None), "vertices": len(verts),
             "vertices_unmatched": len(unmatched), "in_10pc_not_census": in10_not_census, "unmatched": unmatched,
             "shell_by_hip": stats_shell["hip"], "shell_by_position": stats_shell["position"],
             "shell_by_dir_v": stats_shell["direction and V"], "shell_how": shell_how,
             "in_20pc_not_census": in20_not_census,
             "vertex_hips": [stars[k]["hip"] if isinstance(k, int) else (k[1] if k else None) for k in vert_star]}
    return sky, stats


# ---------- the same arithmetic the page does, for the report and the tests ----------
def layer_points(shell: dict) -> list[dict]:
    """The layer's points as the page draws them: position, Earth distance, members with a V, a label."""
    O, P, S = shell["objects"], shell["points"], shell["systems"]
    pts = [{"xyz": np.array([P["x"][i], P["y"][i], P["z"][i]]), "sys": P["sys"][i], "V": [], "names": []}
           for i in range(len(P["sys"]))]
    for k, i in enumerate(O["pt"]):
        pts[i]["names"].append(O["name"][k])
        if O["V"][k] is not None:
            pts[i]["V"].append(O["V"][k])
    for q in pts:
        q["dE"] = float(np.linalg.norm(q["xyz"]))
    n_pts = Counter(P["sys"])
    for i, q in enumerate(pts):   # as the page names them (60-sky.js skyPtLabel)
        holds_primary = O["pt"][S["primary"][q["sys"]]] == i
        q["label"] = (S["name"][q["sys"]] if n_pts[q["sys"]] == 1 or holds_primary else
                      " + ".join(q["names"]) if len(q["names"]) <= 2 else f"{q['names'][0]} + {len(q['names']) - 1} more")
    return pts


def apparent(sky: dict, objects: list[dict], observer: np.ndarray, skip_ids=(), shell: dict | None = None,
             skip_pts=()) -> list[tuple[str, float, np.ndarray]]:
    """(label, V seen from `observer` [pc, Galactic], unit direction) for background stars, census objects and the
    layer's points (those that are not background stars); the page does the same arithmetic."""
    st = sky["stars"]
    out = []
    names = dict((j, n) for j, n in sky["names"])
    as_pt = {int(j): k for j, k in sky.get("shellPt", {}).items()}
    lp = layer_points(shell) if shell else None
    label = lambda j: names.get(j) or (lp[as_pt[j]]["label"] if lp and j in as_pt else f"HIP {st['hip'][j]}")
    for j in range(len(st["V"])):
        if as_pt.get(j) in skip_pts:
            continue
        u3 = np.array([st["x"][j], st["y"][j], st["z"][j]])
        d = st["d"][j]
        if lp and j in as_pt:   # a layer star: the layer's position, as the page does (60-sky.js bgPos)
            q = lp[as_pt[j]]["xyz"]
            d, u3 = float(np.linalg.norm(q)), q / float(np.linalg.norm(q))
        if d:
            p = u3 * d - observer
            d2 = float(np.linalg.norm(p))
            if d2 < 0.01:
                continue
            out.append((label(j), st["V"][j] + 5 * math.log10(d2 / d), p / d2))
        else:
            out.append((label(j), st["V"][j], u3))
    if shell:
        drawn = set(as_pt.values())
        for i, q in enumerate(lp):
            if i in drawn or i in skip_pts or not q["V"]:
                continue
            p = q["xyz"] - observer
            d2 = float(np.linalg.norm(p))
            if d2 < 0.01:
                continue
            flux = sum(10 ** (-0.4 * (v + 5 * math.log10(d2 / q["dE"]))) for v in q["V"])
            out.append((q["label"] + " (layer)", -2.5 * math.log10(flux), p / d2))
    for o in objects:
        if o["id"] in skip_ids or o["MV"] is None:
            continue
        p = np.array(o["xyz"]) - observer
        d2 = float(np.linalg.norm(p))
        if d2 < 1e-6:
            continue
        out.append((o["name"], o["MV"] + 5 * math.log10(d2 / 10), p / d2))
    return out


def report(sky: dict, stats: dict, objects: list[dict], systems: list[dict], shell: dict | None = None) -> None:
    L = ["# The sky from another star: input report", "",
         f"Background stars kept: **{stats['stars']}** Hipparcos stars that could appear at V <= {LIMIT} from "
         f"somewhere within {OBS_PC:g} pc (or that a constellation figure passes through, or that are points of the "
         "10-20 pc layer).",
         f"Hipparcos stars dropped because they are census objects (drawn from the census instead): "
         f"{stats['census_by_hip']} by HIP number, {stats['census_by_position']} by position and distance.",
         f"Stars whose parallax is not used (S/N < {PLX_SNR_MIN:g}; they keep their Earth direction and brightness): "
         f"{stats['no_parallax_used']}.",
         f"Constellation figure vertices: {stats['vertices']}, of which {stats['vertices_unmatched']} matched no star "
         f"within {MATCH_ARCSEC / 60:g}′ (segments are split there, never bridged).", ""]
    if stats["unmatched"]:
        L += ["| Figure | RA | Dec |", "|---|---|---|"] + [f"| {c} | {p[0] % 360:.3f} | {p[1]:.3f} |" for c, p in stats["unmatched"]] + [""]
    if shell:
        L += [f"Hipparcos stars that are points of the 10-20 pc layer (they keep Hipparcos's V and take the layer's "
              f"position; the page does not draw those points again): {stats['shell_by_hip']} by HIP number, "
              f"{stats['shell_by_position']} by position and distance, {stats['shell_by_dir_v']} by direction (1.5') and V "
              "(1 mag) where Hipparcos's parallax disagrees.", "",
              "| HIP | V | Hipparcos d (pc) | layer d (pc) | matched by | layer point | its V |", "|---|---|---|---|---|---|---|"]
        L += [f"| {h} | {v:.2f} | {'' if hd is None else f'{hd:.2f}'} | {ld:.2f} | {how} | {nm} | {'' if pv is None else f'{pv:.2f}'} |"
              for h, v, hd, ld, how, nm, pv in stats["shell_how"]] + [""]
    L += ["## Hipparcos stars within 10 pc that are not census objects", "",
          "Listed for review. Their Hipparcos parallaxes are not used (they keep their Earth direction and "
          "brightness); nothing is added to the census."]
    if stats["in_10pc_not_census"]:
        L += ["", "| HIP | V | parallax (mas) |", "|---|---|---|"]
        L += [f"| {s['hip']} | {s['V']:.2f} | {s['plx']:.2f} ± {s['plx_err']:.2f} |" for s in stats["in_10pc_not_census"]]
    else:
        L += ["", "None."]
    if shell:
        L += ["", "## Hipparcos stars inside 20 pc by 3 sigma that are not in the layer", "",
              "Listed for review. They keep their Hipparcos distances: absence from the layer's 50-100 mas cut is no "
              "evidence against a parallax near either edge (Wolf 1062 AB, HIP 94349, is inside 10 pc by Kirkpatrick et "
              "al. and missing from the 10 pc census: see census_diff.md)."]
        if stats["in_20pc_not_census"]:
            L += ["", "| HIP | V | parallax (mas) |", "|---|---|---|"]
            L += [f"| {s['hip']} | {s['V']:.2f} | {s['plx']:.2f} ± {s['plx_err']:.2f} |" for s in stats["in_20pc_not_census"]]
        else:
            L += ["", "None."]
        L += _layer_checks(sky, objects, shell)
    by_id = {o["id"]: o for o in objects}
    for sid in ("alpha-centauri", "sirius", "tau-ceti"):
        s = next((x for x in systems if x["id"] == sid), None)
        if not s:
            continue
        prim = by_id[s["primary"]]
        obs = np.array(prim["xyz"])
        seen = sorted(apparent(sky, objects, obs, skip_ids=set(s["members"])), key=lambda t: t[1])
        sun_v = 4.81 + 5 * math.log10(float(np.linalg.norm(obs)) / 10)
        L += ["", f"## Check: brightest stars seen from {s['name']}", "",
              f"The Sun: V = {sun_v:.2f} (the page's card says {prim['sunV']:.2f}, in {prim['sunConstellation']}).", "",
              "| Star | V from there |", "|---|---|"] + [f"| {n} | {v:.2f} |" for n, v, _ in seen[:10]]
    REPORT.write_text("\n".join(L) + "\n", encoding="utf-8")


def _layer_checks(sky: dict, objects: list[dict], shell: dict) -> list[str]:
    S, O = shell["systems"], shell["objects"]
    pts = layer_points(shell)
    prim_pt = [O["pt"][S["primary"][j]] for j in range(len(S["name"]))]
    far = [(S["name"][j], pts[prim_pt[j]]["dE"]) for j in range(len(S["name"])) if pts[prim_pt[j]]["dE"] > OBS_PC]
    L = ["", "## Observers", "",
         f"The background list is cut for observers within {OBS_PC:g} pc of the Sun (Hipparcos stars only: stars it did "
         "not observe are drawn only where a census has them). Layer systems whose primary is farther (by its Gaia DR4 "
         "or census parallax) are not offered the sky view:"]
    L += [""] + ([f"- {n}: {d:.2f} pc" for n, d in far] or ["None."])
    # points with no V: drawn nowhere; list any that might matter (G as a rough stand-in) from some observer
    obs = np.array([pts[i]["xyz"] for i in prim_pt] + [o["xyz"] for o in objects] + [[0.0, 0.0, 0.0]])
    G = {}
    for k, i in enumerate(O["pt"]):
        if O["G"][k] is not None:
            G[i] = min(G.get(i, 99), O["G"][k])
    risky = []
    for i, q in enumerate(pts):
        if q["V"] or i not in G:
            continue
        own = {prim_pt[q["sys"]]}
        dmin = min(float(np.linalg.norm(q["xyz"] - x)) for x in obs if float(np.linalg.norm(q["xyz"] - x)) > 0.01
                   and not any(np.allclose(x, pts[j]["xyz"]) for j in own))
        m = G[i] + 5 * math.log10(dmin / q["dE"])
        if m <= LIMIT + 1:
            risky.append((q["label"], G[i], dmin, m))
    L += ["", "## Layer points with no V", "",
          f"{sum(1 for q in pts if not q['V'])} of {len(pts)} points have no member with a V; the sky does not draw them. "
          f"Those whose Gaia G (a rough stand-in) would reach V {LIMIT + 1:g} from the nearest observer:"]
    L += [""] + ([f"- {n}: G {g:.2f}, nearest observer {d:.2f} pc, G there {m:.2f}" for n, g, d, m in risky] or ["None."])
    for name in ("Arcturus", "Capella", "Castor"):
        j = next((j for j in range(len(S["name"])) if S["name"][j] == name), None)
        if j is None:
            continue
        i = prim_pt[j]
        own_pts = {k for k, q in enumerate(pts) if q["sys"] == j}
        obs1 = pts[i]["xyz"]
        seen = sorted(apparent(sky, objects, obs1, shell=shell, skip_pts={i}), key=lambda t: t[1])
        sun_v = 4.81 + 5 * math.log10(pts[i]["dE"] / 10)
        L += ["", f"## Check: brightest stars seen from {name} (layer)", "",
              f"The Sun: V = {sun_v:.2f}. Other points of the system: {len(own_pts) - 1}.", "",
              "| Star | V from there |", "|---|---|"] + [f"| {n} | {v:.2f} |" for n, v, _ in seen[:10]]
    return L
