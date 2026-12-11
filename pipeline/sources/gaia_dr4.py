"""Gaia DR4 (released 2026-12-02) via the ESA archive TAP service.

Archive behavior observed in release week (2026-12-10): sync queries cap at 50,000 rows and
~120 s; anonymous async jobs are aborted after 60 s; uploaded-table spatial joins time out.
Everything here is therefore small sync queries (ID lists, single cones, sky slices).

DR4 reference epoch is J2017.5 (checked on every row we read; not assumed)."""
from __future__ import annotations

import concurrent.futures as cf
import math
from pathlib import Path

from ..fetch import (GAIA_TAP, RAW, SYNC_ROW_CAP, FetchError, load_csv, parse_csv, read_meta,
                     tap_sync, write_snapshot)

DIR = RAW / "gaia_dr4"
NSD = DIR / "nearest_stars_dynamics.csv"
XM = DIR / "dr3_neighbourhood_census.csv"
NSD_GS = DIR / "gaia_source_nsd.csv"
CONES = DIR / "cones_no_gaia_id.csv"
BRIGHT = DIR / "bright_source_astrometry.csv"
EXOCAND = DIR / "gaia_exoplanet_candidates_census.csv"
NSS = {t: DIR / f"{t}_census.csv" for t in ("nss_two_body_orbit", "nss_acceleration_astro",
                                             "nss_multiple_orbits")}
SCAN_DIR = RAW / "gaia_dr4_scan"

DR4_EPOCH = 2017.5
CITE = {
    "id": "gaiadr4",
    "title": "Gaia Data Release 4",
    "authors": "Gaia Collaboration",
    "ref": "Gaia DR4 (2026); archive https://gea.esac.esa.int/archive/",
    "doi": None,
    "url": "https://www.cosmos.esa.int/web/gaia/dr4",
}
NSD_CITE = {
    "id": "gaiadr4_nsd",
    "title": "Gaia Data Release 4: High-accuracy dynamics of the nearest stars",
    "authors": "Gaia Collaboration, Kervella P., Panuzzo P., Arenou F. et al.",
    "ref": "arXiv:2612.03619 (A&A, in press)",
    "doi": None,
    "url": "https://arxiv.org/abs/2612.03619",
}

GS_COLS = ("source_id, ra, dec, ref_epoch, parallax, parallax_error, tentative_parallax_bias, "
           "pmra, pmra_error, pmdec, pmdec_error, radial_velocity, radial_velocity_error, "
           "phot_g_mean_mag, phot_bp_mean_mag, phot_rp_mean_mag, bp_rp, ruwe, "
           "unreliable_astrometry, astrometry_origin")


def _ids_sql(ids) -> str:
    ids = sorted({str(i) for i in ids if i})
    if not ids:
        raise ValueError("empty id list")
    return ",".join(ids)


def _q(path: Path, adql: str, note: str | None = None):
    return write_snapshot(path, tap_sync(GAIA_TAP, adql), source="gaiadr4", url=GAIA_TAP,
                          query=adql, note=note)


def fetch(census_edr3_ids: list[str], cone_targets: list[dict], workers: int = 4) -> None:
    """census_edr3_ids: Gaia (E)DR3 IDs from the census.
    cone_targets: [{'key':..., 'ra':..., 'dec':...}] positions already propagated to J2017.5
    for census objects without a Gaia ID."""
    _q(NSD, "SELECT * FROM gaiadr4.nearest_stars_dynamics")
    nsd = load_csv(NSD)
    dr3 = set(census_edr3_ids) | {r["dr3_source_id"] for r in nsd if r["dr3_source_id"]}
    _q(XM, "SELECT n.dr3_source_id, n.source_id AS dr4_source_id, n.angular_distance, "
           "n.magnitude_difference, n.proper_motion_propagation, n.probable_match, "
           + ", ".join("g." + c.strip() for c in GS_COLS.split(",")) +
           " FROM gaiadr4.dr3_neighbourhood AS n LEFT JOIN gaiadr4.gaia_source AS g "
           f"ON g.source_id = n.source_id WHERE n.dr3_source_id IN ({_ids_sql(dr3)})")
    _q(NSD_GS, f"SELECT {GS_COLS} FROM gaiadr4.gaia_source "
               f"WHERE source_id IN ({_ids_sql(r['source_id'] for r in nsd)})")
    _q(BRIGHT, "SELECT * FROM gaiadr4.bright_source_astrometry")
    _fetch_cones(cone_targets, workers)
    # Companion / exoplanet tables, joined through every DR4 ID we now know for the census.
    dr4 = {r["source_id"] for r in nsd}
    dr4 |= {r["dr4_source_id"] for r in load_csv(XM) if r["probable_match"] == "true"}
    dr4 |= {r["source_id"] for r in load_csv(CONES) if r.get("source_id")}
    ids = _ids_sql(dr4)
    _q(EXOCAND, f"SELECT * FROM gaiadr4.gaia_exoplanet_candidates WHERE source_id IN ({ids})")
    for t, p in NSS.items():
        _q(p, f"SELECT * FROM gaiadr4.{t} WHERE source_id IN ({ids})")


XM_SHELL = DIR / "dr3_neighbourhood_shell.csv"
CONES_SHELL = DIR / "cones_shell.csv"
XM_COLS = ("n.dr3_source_id, n.source_id AS dr4_source_id, n.angular_distance, n.magnitude_difference, "
           "n.proper_motion_propagation, n.probable_match, " + ", ".join("g." + c.strip() for c in GS_COLS.split(",")))


def fetch_shell(edr3_ids: list[str], cone_targets: list[dict], workers: int = 4, slice_size: int = 250) -> None:
    """The 10-20 pc layer's own snapshots (the 10 pc ones are not touched): dr3_neighbourhood + gaia_source
    for its (E)DR3 ids, in slices (one IN list of ~2,000 ids is too slow for a sync query), and cones for
    its leaves without a DR3 id. Cone targets that share a position (companions that inherit their
    parent row's) are fetched once; their keys are joined with ';' in target_key."""
    ids = sorted({str(i) for i in edr3_ids if i})
    parts, failed = [], []
    for k in range(0, len(ids), slice_size):
        chunk = ids[k:k + slice_size]
        adql = (f"SELECT {XM_COLS} FROM gaiadr4.dr3_neighbourhood AS n LEFT JOIN gaiadr4.gaia_source AS g "
                f"ON g.source_id = n.source_id WHERE n.dr3_source_id IN ({','.join(chunk)})")
        try:
            parts.append(tap_sync(GAIA_TAP, adql))
        except FetchError:
            failed.append(k // slice_size)
    if failed:
        raise FetchError(f"dr3_neighbourhood slices failed: {failed} (of {math.ceil(len(ids) / slice_size)})")
    head = parts[0].lstrip("﻿").split("\n", 1)[0]
    body = [line for p in parts for line in p.lstrip("﻿").split("\n")[1:] if line.strip()]
    write_snapshot(XM_SHELL, "\n".join([head] + body) + "\n", source="gaiadr4", url=GAIA_TAP,
                   query=(f"SELECT {XM_COLS} FROM gaiadr4.dr3_neighbourhood AS n LEFT JOIN gaiadr4.gaia_source AS g "
                          "ON g.source_id = n.source_id WHERE n.dr3_source_id IN (...)"),
                   note=f"{len(ids)} (E)DR3 ids from the 10-20 pc layer, in {len(parts)} slices of {slice_size}")
    by_pos: dict[tuple, dict] = {}
    for t in cone_targets:
        k = (round(t["ra"], 7), round(t["dec"], 7))
        if k in by_pos:
            by_pos[k]["key"] += ";" + t["key"]
        else:
            by_pos[k] = dict(t)
    _fetch_cones(list(by_pos.values()), workers, path=CONES_SHELL, retries=2)


def load_shell() -> dict | None:
    """The layer's snapshots, or None if they have not been fetched. Cone rows are expanded to one
    per target key. The reference epoch is checked as in load()."""
    if not (XM_SHELL.exists() and CONES_SHELL.exists()):
        return None
    cones = []
    for r in load_csv(CONES_SHELL):
        for k in r["target_key"].split(";"):
            cones.append({**r, "target_key": k})
    d = {"xm": load_csv(XM_SHELL), "cones": cones, "retrieved": read_meta(XM_SHELL)["retrieved"],
         "cones_meta": read_meta(CONES_SHELL)}
    epochs = {r["ref_epoch"] for k in ("xm", "cones") for r in d[k] if r.get("ref_epoch")}
    if epochs - {"2017.5"}:
        raise FetchError(f"unexpected DR4 reference epochs {epochs}; the pipeline assumes J2017.5")
    return d


def _fetch_cones(targets: list[dict], workers: int, radius_arcsec: float = 6.0, path: Path = CONES,
                 retries: int = 0) -> None:
    """One indexed cone per target (spatial joins on uploads time out). Keeps every source in
    the cone; matching/selection happens later in dr4.py where it is reported. Failed cones are
    tried again `retries` more times, one at a time; any still failing are named in the meta."""
    def one(t):
        adql = (f"SELECT {GS_COLS} FROM gaiadr4.gaia_source WHERE 1=CONTAINS(POINT(ra,dec),"
                f"CIRCLE({t['ra']:.7f},{t['dec']:.7f},{radius_arcsec / 3600:.7f}))")
        rows = parse_csv(tap_sync(GAIA_TAP, adql))
        for r in rows:
            r["target_key"] = t["key"]
            r["target_ra"], r["target_dec"] = f"{t['ra']:.7f}", f"{t['dec']:.7f}"
        return rows
    out, failed = [], []
    with cf.ThreadPoolExecutor(workers) as ex:
        futs = {ex.submit(one, t): t for t in targets}
        for f in cf.as_completed(futs):
            try:
                out += f.result()
            except FetchError:
                failed.append(futs[f])
    for _ in range(retries):
        again, failed = failed, []
        for t in again:
            try:
                out += one(t)
            except FetchError:
                failed.append(t)
    failed = [t["key"] for t in failed]
    cols = ["target_key", "target_ra", "target_dec"] + [c.strip() for c in GS_COLS.split(",")]
    out.sort(key=lambda r: (r["target_key"], r["source_id"]))
    lines = [",".join(cols)] + [",".join(str(r.get(c, "")) for c in cols) for r in out]
    write_snapshot(path, "\n".join(lines) + "\n", source="gaiadr4", url=GAIA_TAP,
                   query=f"per-target CONTAINS cone r={radius_arcsec}\" at J{DR4_EPOCH}",
                   note=f"{len(targets)} targets; failed: {failed}")


def load() -> dict:
    d = {"nsd": load_csv(NSD), "xm": load_csv(XM), "nsd_gs": load_csv(NSD_GS),
         "cones": load_csv(CONES), "bright": load_csv(BRIGHT), "exocand": load_csv(EXOCAND),
         "nss": {t: load_csv(p) for t, p in NSS.items()},
         "retrieved": read_meta(NSD)["retrieved"]}
    epochs = {r["ref_epoch"] for k in ("nsd", "xm", "nsd_gs", "cones") for r in d[k] if r.get("ref_epoch")}
    if epochs - {"2017.5"}:
        raise FetchError(f"unexpected DR4 reference epochs {epochs}; the pipeline assumes J2017.5")
    return d


# --- full-sky scan for objects missing from the census ------------------------------------
SOURCE_ID_MAX = 6917528997577384320  # HEALPix level-12 index range x 2**35


def scan(n_slices: int = 48, split_above: int = 45_000) -> Path:
    """Download every gaia_source row with parallax > 95 mas, by source_id (sky) slices,
    recursively splitting slices that approach the row cap or time out. Slow (~40 min)."""
    sdir = SCAN_DIR / "slices"
    sdir.mkdir(parents=True, exist_ok=True)
    step = SOURCE_ID_MAX // n_slices
    todo = [(i * step, SOURCE_ID_MAX + 1 if i == n_slices - 1 else (i + 1) * step) for i in range(n_slices)]
    done = []
    while todo:
        lo, hi = todo.pop(0)
        path = sdir / f"{lo}_{hi}.csv"
        if path.exists():
            done.append(path)
            continue
        adql = (f"SELECT {GS_COLS} FROM gaiadr4.gaia_source WHERE source_id >= {lo} "
                f"AND source_id < {hi} AND parallax > 95")
        try:
            text = tap_sync(GAIA_TAP, adql, retries=2)
            n = text.count("\n") - 1
        except FetchError:
            n = SYNC_ROW_CAP
        if n >= split_above:
            mid = lo + (hi - lo) // 2
            todo[:0] = [(lo, mid), (mid, hi)]
            continue
        path.write_text(text, encoding="utf-8")
        done.append(path)
    rows = []
    for p in sorted(done):
        rows += load_csv(p)
    seen = {r["source_id"]: r for r in rows}
    cols = [c.strip() for c in GS_COLS.split(",")]
    out = SCAN_DIR / "plx95_all.csv"
    lines = [",".join(cols)] + [",".join(r.get(c, "") for c in cols) for r in seen.values()]
    write_snapshot(out, "\n".join(lines) + "\n", source="gaiadr4", url=GAIA_TAP,
                   query="SELECT ... FROM gaiadr4.gaia_source WHERE parallax > 95 (sliced by source_id)",
                   note=f"{len(done)} slices")
    return out


def load_scan() -> list[dict] | None:
    p = SCAN_DIR / "plx95_all.csv"
    return load_csv(p) if p.exists() else None


def propagate(ra: float, dec: float, pmra: float, pmdec: float, from_ep: float, to_ep: float):
    """Linear proper-motion propagation on the sphere (small-angle; fine for decades and
    the < 11"/yr motions here). pmra is mu_alpha* (includes cos dec)."""
    dt = to_ep - from_ep
    dec2 = dec + pmdec * dt / 3.6e6
    ra2 = ra + pmra * dt / 3.6e6 / max(math.cos(math.radians((dec + dec2) / 2)), 1e-9)
    return ra2 % 360.0, dec2
