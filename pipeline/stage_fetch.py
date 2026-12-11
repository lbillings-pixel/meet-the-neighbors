"""Stage 1: fetch every source snapshot into data/raw (network)."""
from __future__ import annotations

from . import binaries, census, kirkpatrick
from .sources import gaia_dr4, simple, sky
from .sources.gaia_dr4 import DR4_EPOCH, propagate


def cone_targets(objects: dict) -> list[dict]:
    out = []
    for o in objects.values():
        if o["ids"]["gaia_edr3"]:
            continue
        a = o["astrometry"]
        if a["ra"] is None:
            continue
        ra, dec = propagate(a["ra"], a["dec"], a["pmra"] or 0, a["pmdec"] or 0, a["epoch"] or 2016.0, DR4_EPOCH)
        out.append({"key": o["key"], "ra": ra, "dec": dec})
    return out


def shell_targets() -> tuple[list[str], list[dict]]:
    """Gaia (E)DR3 ids and J2017.5 cone positions for Kirkpatrick et al. (2024) leaves at 50-100 mas
    (a superset of the 10-20 pc layer, whose membership is decided later in shell.py). A leaf with a
    DR2 id (DR2 ids are not DR3 ids) or none gets a cone."""
    ids, targets = [], []
    rows = simple.load_kirkpatrick()
    # rows for unresolved groups ('LP 362-29 BC') carry the Gaia id whose parallax their components
    # copy (Kirkpatrick marks those 'Gaia EDR3*'); shell.py follows it, so it is fetched too
    for r in rows:
        g = r["Gaia"].split()
        plx = census.f(r["Parallax (mas)"])
        if (r["#CompsOnThisRow"] or "1") != "1" and g and " ".join(g[:2]) in ("Gaia EDR3", "Gaia DR3") \
                and plx is not None and 50 <= plx < 100:
            ids.append(g[-1])
    for lf in kirkpatrick.leaves(rows):
        if lf["plx"] is None or not 50 <= lf["plx"] < 100:
            continue
        if lf["gaia"] and lf["gaia_release"] in ("Gaia EDR3", "Gaia DR3"):
            ids.append(lf["gaia"])
        elif lf["ra"] is not None:
            ra, dec = propagate(lf["ra"], lf["dec"], lf["pmra"] or 0, lf["pmdec"] or 0, lf["epoch"] or 2016.0, DR4_EPOCH)
            targets.append({"key": f"k24-{lf['row']}", "ra": ra, "dec": dec})
    return ids, targets


def fetch_shell(log=print) -> None:
    ids, targets = shell_targets()
    log(f"Gaia DR4, 10-20 pc layer: {len(ids)} DR3 ids, {len(targets)} cone targets (slow, ~10 min)")
    gaia_dr4.fetch_shell(ids, targets)
    log("fetched Gaia DR4 tables for the 10-20 pc layer")


def run(dr4: bool = True, log=print) -> None:
    for fn in (simple.fetch_reyle, simple.fetch_kirkpatrick, simple.fetch_exoplanets, simple.fetch_exoplanets_21pc, binaries.fetch_for_refresh,
               simple.fetch_mamajek):
        m = fn()
        log(f"fetched {m['source']}: {m['rows']} rows")
    sky.fetch(log=log)
    if dr4:
        objects, _, _ = census.build(simple.load_reyle())
        ids = [o["ids"]["gaia_edr3"] for o in objects.values() if o["ids"]["gaia_edr3"]]
        targets = cone_targets(objects)
        log(f"Gaia DR4: {len(ids)} census DR3 IDs, {len(targets)} cone searches (slow, ~5 min)")
        try:
            gaia_dr4.fetch(ids, targets)
            log("fetched Gaia DR4 census tables")
        except Exception as e:  # time-box: keep going with the previous DR4 snapshot, if any
            log(f"Gaia DR4 fetch failed ({e!r}); the previous DR4 snapshot (if any) will be used")
        try:
            fetch_shell(log)
        except Exception as e:
            log(f"Gaia DR4 fetch for the 10-20 pc layer failed ({e!r}); the previous snapshot (if any) will be used")


if __name__ == "__main__":
    import sys
    if "--not-redistributed" in sys.argv:   # the sources whose snapshots the public repository does not include
        print(simple.fetch_exoplanets())
        print(simple.fetch_exoplanets_21pc())
        print(binaries.fetch())
        print(simple.fetch_mamajek())
    elif "--orb6-only" in sys.argv:   # the Sixth Orbit Catalog (binary-star orbits for the Orrery)
        print(binaries.fetch())
    elif "--planets-only" in sys.argv:   # both NASA Exoplanet Archive snapshots (10 pc and 21 pc)
        print(simple.fetch_exoplanets())
        print(simple.fetch_exoplanets_21pc())
    elif "--planets-21pc-only" in sys.argv:
        print(simple.fetch_exoplanets_21pc())
    elif "--shell-dr4-only" in sys.argv:
        fetch_shell()
    elif "--dr4-only" in sys.argv:
        objects, _, _ = census.build(simple.load_reyle())
        gaia_dr4.fetch([o["ids"]["gaia_edr3"] for o in objects.values() if o["ids"]["gaia_edr3"]],
                       cone_targets(objects))
        print("done")
    else:
        run()
