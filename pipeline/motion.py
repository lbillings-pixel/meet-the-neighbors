"""Positions over time: each system's velocity relative to the Sun and its closest approach.

Straight-line motion from parallax, proper motion and radial velocity, in Galactic Cartesian
coordinates (the map's frame). A system moves as one: every member uses one velocity, taken from
the most luminous member that has a radial velocity (else the primary, with its radial velocity
unknown: such systems move only across the sky and are flagged). Closest approaches carry a
16-84 % range from a Monte Carlo over the parallax and radial-velocity errors."""
from __future__ import annotations

import math
from pathlib import Path

import astropy.units as u
import numpy as np

from .derive import gal_to_icrs_matrix
from .fetch import load_csv
from .sources.gaia_dr4 import NSD

K = 4.740470463533348            # km/s per (mas/yr / mas) = 1 au / Julian year in km/s
PC_PER_KYR = (1 * u.km / u.s).to(u.pc / u.kyr).value
N_MC = 400
SEED = 20261210
WINDOW_KYR = 100.0               # the slider's range, and the span reported as an approach
REPORT = Path(__file__).resolve().parent / "reports" / "motion.md"


def _basis(ra, dec):
    a, d = np.radians(ra), np.radians(dec)
    r = np.array([np.cos(d) * np.cos(a), np.cos(d) * np.sin(a), np.sin(d)])
    p = np.array([-np.sin(a), np.cos(a), 0.0])
    q = np.array([-np.sin(d) * np.cos(a), -np.sin(d) * np.sin(a), np.cos(d)])
    return r, p, q


ICRS_TO_GAL = np.array(gal_to_icrs_matrix()).T


def velocity_gal(ra, dec, plx, pmra, pmdec, rv):
    """Heliocentric velocity (km/s) in Galactic Cartesian coordinates; plx in mas, pm in mas/yr."""
    r, p, q = _basis(ra, dec)
    v = rv * r + K / plx * (pmra * p + pmdec * q)
    return ICRS_TO_GAL @ v


def closest(r0, v_kms):
    """Straight line r(t) = r0 + v t. Returns (t_kyr, d_pc) at closest approach."""
    v = np.asarray(v_kms) * PC_PER_KYR
    vv = float(v @ v)
    if vv == 0:
        return None, None
    t = -float(np.asarray(r0) @ v) / vv
    return t, float(np.linalg.norm(np.asarray(r0) + v * t))


def nsd_models() -> dict:
    """Gaia DR4 nearest-stars table, all three models per source: {dr4 id: {model: row}}."""
    out = {}
    if not NSD.exists():
        return out
    for r in load_csv(NSD):
        out.setdefault(r["source_id"], {})[r["model_type"]] = r
    return out


def _fl(x):
    return None if x in (None, "") else float(x)


def proper_motion(o, models):
    """(pmra, pmdec, extra 1-sigma error mas/yr, note, accelerating?) for the system velocity.
    A DR4 acceleration or jerk solution gives the star's motion now, including any orbital motion;
    the long-baseline Hipparcos-Gaia proper motion is preferred when the table has one, and the
    spread between DR4's models is carried as extra uncertainty."""
    a = o["astrometry"]
    src = a["src"].get("pm") or ""
    m = models.get(str(o["ids"].get("gaia_dr4") or ""), {})
    accel = src.endswith(":acc") or src.endswith(":jrk")
    pms = [(_fl(r["pmra"]), _fl(r["pmdec"])) for r in m.values() if _fl(r["pmra"]) is not None]
    spread = 0.0
    if len(pms) > 1:
        spread = max(math.hypot(p[0] - q[0], p[1] - q[1]) for p in pms for q in pms) / 2
    hg = next(((_fl(r["hg_pmra"]), _fl(r["hg_pmdec"])) for r in m.values() if _fl(r.get("hg_pmra")) is not None), None)
    if accel and hg:
        return hg[0], hg[1], 0.0, "Hipparcos-Gaia long-baseline proper motion (Gaia DR4 table)", True
    return a["pmra"], a["pmdec"], spread if accel else 0.0, None, accel


def run(objects: list[dict], systems: list[dict]) -> dict:
    """Adds 'motion' to each system dict (page JSON). Returns stats."""
    by_id = {o["id"]: o for o in objects}
    models = nsd_models()
    n_accel = 0
    rng = np.random.default_rng(SEED)
    n_rv = n_none = 0
    for s in systems:
        mem = [by_id[m] for m in s["members"]]
        prim = by_id[s["primary"]]
        with_rv = [o for o in mem if o["astrometry"]["rv"] is not None and o["astrometry"]["pmra"] is not None]
        # most luminous member with a radial velocity (the primary first)
        with_rv.sort(key=lambda o: (o["id"] != prim["id"], -((o["lum"] or {}).get("v") or 0)))
        src = with_rv[0] if with_rv else prim
        a = src["astrometry"]
        if a["pmra"] is None or a["plx"] is None or a["plx"] <= 0:
            s["motion"] = None
            n_none += 1
            continue
        has_rv = a["rv"] is not None
        pmra, pmdec, pm_extra, pm_note, accel = proper_motion(src, models)
        n_accel += accel
        v = velocity_gal(a["ra"], a["dec"], a["plx"], pmra, pmdec, a["rv"] if has_rv else 0.0)
        m = {"v": [round(float(x), 3) for x in v], "from": src["id"], "rv": has_rv, "accel": accel,
             "pmNote": pm_note, "approach": None}
        if has_rv:
            n_rv += 1
            r0 = np.array(prim["xyz"])
            t, d = closest(r0, v)
            # Monte Carlo over parallax and radial velocity errors (proper-motion errors are negligible here)
            r_hat = r0 / np.linalg.norm(r0)
            plx = rng.normal(a["plx"], a["plxErr"] or 0, N_MC)
            rv = rng.normal(a["rv"], a["rvErr"] or 0, N_MC)
            plx = np.where(plx > 0, plx, a["plx"])
            rr, pp, qq = _basis(a["ra"], a["dec"])
            pa = rng.normal(pmra, pm_extra, N_MC) if pm_extra else np.full(N_MC, pmra)
            pd = rng.normal(pmdec, pm_extra, N_MC) if pm_extra else np.full(N_MC, pmdec)
            vs = (rv[:, None] * rr + (K / plx)[:, None] * (pa[:, None] * pp + pd[:, None] * qq)) @ ICRS_TO_GAL.T * PC_PER_KYR
            rs = r_hat[None, :] * (np.linalg.norm(r0) * a["plx"] / plx)[:, None]   # distance scales as 1/parallax
            ts = -np.einsum("ij,ij->i", rs, vs) / np.einsum("ij,ij->i", vs, vs)
            ds = np.linalg.norm(rs + vs * ts[:, None], axis=1)
            m["approach"] = {"t": round(t, 3), "d": round(d, 4),
                             "tLo": round(float(np.percentile(ts, 16)), 3), "tHi": round(float(np.percentile(ts, 84)), 3),
                             "dLo": round(float(np.percentile(ds, 16)), 4), "dHi": round(float(np.percentile(ds, 84)), 4),
                             "rvErr": a["rvErr"] is not None}
        s["motion"] = m
    stats = {"systems": len(systems), "with_rv": n_rv, "sky_motion_only": len(systems) - n_rv - n_none, "no_motion": n_none,
             "accelerating": n_accel}
    return stats


CONVENTION = {"pcPerKyr": PC_PER_KYR, "windowKyr": WINDOW_KYR,
              "note": "Positions over time: straight-line motion at each system's measured velocity relative to the Sun "
                      "(parallax, proper motion, radial velocity). Over ±100,000 years this is a good approximation; the "
                      "Galaxy's pull and orbits within systems are ignored."}


def report(systems: list[dict], stats: dict) -> None:
    near = [s for s in systems if s.get("motion") and s["motion"]["approach"] and abs(s["motion"]["approach"]["t"]) <= WINDOW_KYR]
    near.sort(key=lambda s: s["motion"]["approach"]["d"])
    L = ["# Positions over time: input report", "",
         f"Systems: {stats['systems']}. With a radial velocity (full 3D motion): **{stats['with_rv']}**. "
         f"Motion across the sky only (no radial velocity; drawn faded when the time slider is away from now): "
         f"{stats['sky_motion_only']}. No usable motion: {stats['no_motion']}.", "",
         f"Systems whose velocity star needed a Gaia DR4 acceleration or jerk model: {stats['accelerating']}. Their measured "
         "motion includes some orbital motion; the Hipparcos-Gaia long-baseline proper motion is used where the DR4 table "
         "gives one, otherwise the spread between DR4's models is added to the proper-motion uncertainty (marked * below).", "",
         "Straight-line motion relative to the Sun. Ranges are 16-84 % over the parallax and radial-velocity errors "
         f"and, for accelerating stars, the spread between DR4's motion models ({N_MC} draws). Formal proper-motion "
         "errors (tiny here), the Galaxy's pull and orbital motion within systems are ignored.", "",
         f"## Closest approaches within ±{WINDOW_KYR:g} thousand years, nearest first", "",
         "| System | closest (pc) | range | when (thousand years from now) | range | velocity from |", "|---|---|---|---|---|---|"]
    for s in near:
        a = s["motion"]["approach"]
        L.append(f"| {s['name']}{' *' if s['motion']['accel'] and not s['motion']['pmNote'] else ''} | {a['d']:.3f} | {a['dLo']:.3f}-{a['dHi']:.3f} | {a['t']:+.1f} | {a['tLo']:+.1f} to {a['tHi']:+.1f} | "
                 f"{s['motion']['from']}{'' if a['rvErr'] else ' (no RV error given)'} |")
    REPORT.write_text("\n".join(L) + "\n", encoding="utf-8")
