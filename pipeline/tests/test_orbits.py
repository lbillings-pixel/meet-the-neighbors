"""Orbit data for the Orrery: planet orbit fields and binary-star orbits (pipeline/planets.py, pipeline/binaries.py)."""
import json
import math
from pathlib import Path

import pytest

from pipeline import binaries, planets

ROOT = Path(__file__).resolve().parents[2]


def _row(**kw):
    r = {"pl_orbeccen": "0.2", "pl_orbeccenerr1": "0.05", "pl_orbeccenerr2": "-0.04", "pl_orbeccenlim": "0",
         "pl_orbeccen_reflink": "", "pl_orbincl": "", "pl_orbinclerr1": "", "pl_orbinclerr2": "", "pl_orbincl_reflink": "",
         "pl_orblper": "45", "pl_orblpererr1": "", "pl_orblpererr2": "", "pl_orblperlim": "0", "pl_orblper_reflink": "",
         "pl_rade": "1.1", "pl_radeerr1": "0.1", "pl_radeerr2": "-0.1", "tran_flag": "1",
         "pl_rade_reflink": "<a refstr=X_ET_AL_2020 href=https://ui.adsabs.harvard.edu/abs/2020X target=ref>X et al. 2020</a>"}
    r.update(kw)
    return r


def test_radius_measured_needs_a_transit_and_a_published_value():
    assert planets.orbit_extras(_row())["radius_measured"]
    assert not planets.orbit_extras(_row(tran_flag="0"))["radius_measured"]          # imaged / RV: model radius
    calc = "<a refstr=CALCULATED_VALUE href=/docs/pscp_calc.html target=_blank>Calculated Value</a>"
    assert not planets.orbit_extras(_row(pl_rade_reflink=calc))["radius_measured"]   # the archive's M-R estimate


def test_eccentricity_limit_and_periastron_limit():
    x = planets.orbit_extras(_row(pl_orbeccenlim="1", pl_orblperlim="1"))
    assert x["ecc_lim"] == 1 and x["omega"] == [None, None, None]
    assert planets.orbit_extras(_row())["omega"][0] == 45


def test_derive_a_only_fills_missing_and_marks_it():
    p = {"a_au": [None, None, None], "period_d": [365.25, None, None]}
    planets.derive_a(p, 1.0)
    assert p["a_derived"] and p["a_au"][0] == pytest.approx(1.0)
    q = {"a_au": [0.5, None, None], "period_d": [365.25, None, None]}
    planets.derive_a(q, 1.0)
    assert not q.get("a_derived") and q["a_au"][0] == 0.5


def test_pack_orbit_leaves_out_empty_fields():
    r = lambda x, n: x
    assert planets.pack_orbit({"ecc_err": [None, None], "incl": [None] * 3, "omega": [None] * 3}, r) == {}
    p = {**planets.orbit_extras(_row()), "a_derived": True}
    out = planets.pack_orbit(p, r)
    assert out["radiusMeasured"] and out["aDerived"] and out["omega"][0] == 45 and "incl" not in out


def test_orb6_components():
    assert binaries.components("RHD   1AB") == ("A", "B")
    assert binaries.components("MCY   1Aa,Ab") == ("Aa", "Ab")
    assert binaries.components("XYZ   1AB,C") == ("AB", "C")
    assert binaries.components("KUI  41") == ("A", "B")


def test_sky_position_circular_face_on():
    # face-on circular orbit, node 0, omega 0: at periastron the secondary is due north at a
    el = {"P": 10.0, "T0": 2000.0, "e": 0.0, "a": 2.0, "i": 0.0, "node": 0.0, "omega": 0.0}
    e, n = binaries.sky_position(el, 2000.0)
    assert (e, n) == pytest.approx((0.0, 2.0), abs=1e-9)
    e, n = binaries.sky_position(el, 2002.5)           # a quarter period later, a quarter turn (to the east)
    assert math.hypot(e, n) == pytest.approx(2.0) and e == pytest.approx(2.0, abs=1e-9)


def test_kepler_mass():
    assert binaries.kepler_mass(1.0, 1.0) == pytest.approx(1.0)


def test_binary_orbits_in_the_page_data():
    doc = json.loads((ROOT / "data" / "neighborhood.json").read_text(encoding="utf-8"))
    orb = {(o["system"], tuple(o["a"]), tuple(o["b"])): o for o in doc["orbits"]}
    ab = orb[("alpha-centauri", ("rigil-kentaurus",), ("toliman",))]
    assert ab["drawn"] and 79 < ab["P"] < 81 and ab["src"] == "orb6"
    # Proxima: the paper's orbit is listed but not drawn (its angles miss Proxima's position)
    prox = orb[("alpha-centauri", ("rigil-kentaurus", "toliman"), ("proxima-centauri",))]
    assert not prox["drawn"] and prox["ref"]["bibcode"] == "2017A&A...598L...7K"
    # every drawn catalog orbit reproduced the catalog's own ephemeris, and says what it was checked against
    assert all(o["basis"] in ("positions and masses", "positions", "masses") and o["chk"] for o in doc["orbits"] if o["drawn"])
    # Sirius: a good orbit drawn although the census's positions for A and B miss it; p Eri: A and B look swapped, left out
    assert any(o["system"] == "sirius" and o["drawn"] and o["pos"] == "miss" for o in doc["orbits"])
    assert not any(o["system"] == "p-eri" for o in doc["orbits"])
    # no van de Kamp orbits for Barnard's Star (grade 9 in the catalog)
    assert not any(o["system"] == "barnards-star" for o in doc["orbits"])
    ids = {o["id"] for o in doc["objects"]} | set(doc["shell"]["objects"]["id"])
    assert all(x in ids for o in doc["orbits"] for x in o["a"] + o["b"])


def test_parse_ephem_and_our_arithmetic_agree_for_alpha_cen():
    text = ("Sixth Catalog of Orbits of Visual Binary Stars: Ephemerides\n\n"
            "WDS        Name            Grade  Reference   Theta   Rho\n"
            "                                                  2025.0           2026.0           2027.0           2028.0           2029.0\n"
            "14396-6050 RHD   1AB         2    Ake2021       9.2   8.737     11.9   9.294     14.3   9.765     16.5  10.121     18.6  10.329        \n")
    eph = binaries.parse_ephem(text)
    e = eph[("14396-6050", "RHD 1AB", "Ake2021")]
    assert e[1] == (2026.0, 11.9, 9.294)
    row = next(r for r in binaries.parse_orb6(binaries.ORB6.read_text(encoding="utf-8")) if r["ref"] == "Ake2021" and r["wds"] == "14396-6050")
    ok, why = binaries.ephem_ok(row, e)
    assert ok, why


def test_swapped_components_are_left_out():
    el = {"P": 100.0, "T0": 2000.0, "e": 0.0, "a": 5.0, "i": 0.0, "node": 0.0, "omega": 0.0}
    t = 2000.0
    A = [{"plx": 100.0, "mass": None, "ra": 10.0, "dec": 0.0, "epoch": t, "pmra": 0, "pmdec": 0}]
    B = [{"plx": 100.0, "mass": None, "ra": 10.0, "dec": -5.0 / 3600, "epoch": t, "pmra": 0, "pmdec": 0}]   # 5" south
    ok, why, _ = binaries.check(el, A, B)   # the orbit puts B 5" north at T0
    assert not ok and "swapped" in why


def test_orbits_from_papers():
    def pl(name, **kw):
        return {"name": name, "src": "curated", "a_au": [None] * 3, "period_d": [None] * 3, "mass_earth": [None] * 3, **kw}
    ref = {"text": "X et al., Table 1", "url": None}
    ps = [pl("A b"), pl("B b"), pl("C b", a_au=[1.0, None, None], src="archive")]
    done = planets.apply_orbits(ps, [
        {"name": "A b", "ref": ref, "period": [10.0, 0.1, -0.1], "a": [0.1, None, None], "ecc": 0.0, "ecc_fixed": True,
         "mass": [5.0, 1.0, -1.0], "note": "n", "as_of": "2026-12-11"},
        {"name": "B b", "ref": ref, "sep": 2.0, "note": "seen once", "as_of": "2026-12-11"}])
    a, b = done
    assert a["period_d"] == [10.0, 0.1, -0.1] and a["mass_kind"] == "Msini" and a["ecc_fixed"] and a["period_ref"] == ref
    assert b["a_au"][0] == 2.0 and b["period_d"][0] is None   # a separation: no period, so the page draws no orbit
    assert planets.pack_orbit(a, lambda x, n=0: x)["eccFixed"] and planets.pack_orbit(b, lambda x, n=0: x)["orbitNote"] == "seen once"
    with pytest.raises(ValueError, match="already has an orbit"):
        planets.apply_orbits(ps, [{"name": "C b", "ref": ref, "sep": 1.0, "as_of": "x"}])
    with pytest.raises(ValueError, match="no planet named"):
        planets.apply_orbits(ps, [{"name": "D b", "ref": ref, "sep": 1.0, "as_of": "x"}])


def test_page_has_the_papers_orbits():
    doc = json.loads((ROOT / "data" / "neighborhood.json").read_text(encoding="utf-8"))
    P = {p["name"]: p for p in doc["planets"]}
    e = P["tau Cet e"]
    assert e["status"] == "candidate" and e["period"][0] == 162.87 and e["rangesInNote"] and "Feng" in e["periodRef"]["text"]
    s1 = P['α Centauri A "S1"']
    assert s1["a"][0] == 2.0 and s1["period"][0] is None
    assert P["GJ 832 c"]["status"] == "disputed" and P["GJ 832 c"]["period"][0] == 35.68
    assert P["HD 20794 c"]["eccFixed"] and P["GJ 22 B companion"]["period"][0] == 5478.75 and P["GJ 22 B companion"]["mass"][0] is None
    assert P["Proxima Cen c"]["status"] == "disputed" and P["Proxima Cen c"]["period"] == [1900, 96, -82] and P["Proxima Cen c"]["eccFixed"]
