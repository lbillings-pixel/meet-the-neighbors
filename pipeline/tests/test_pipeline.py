"""Fast checks of the pipeline's pure functions and of the generated data.
Run: uv run pytest -q"""
import json
import math
from pathlib import Path

import pytest

from pipeline import additions, census, derive, kirkpatrick, names

ROOT = Path(__file__).resolve().parents[2]


def test_slugify_avoids_reserved_hashes():
    assert names.slugify("Settings") == "star-settings"
    assert names.slugify("comment-1") == "star-comment-1"
    assert names.slugify("α Centauri") == "alpha-centauri"
    assert names.slugify("Barnard's Star") == "barnards-star"


def test_search_keys_normalise_gliese():
    assert names.search_keys("Gliese 581", "Gl 876") == ["gj581", "gj876"]


def test_expand_designation():
    assert names.expand_designation("alf Cen A") == "α Centauri A"
    assert names.expand_designation("61 Cyg B") == "61 Cygni B"


def test_variable_star_names_are_aliases_not_display_names():
    assert census.is_variable_designation("CN Leo")
    assert census.is_variable_designation("V577 Mon A")
    assert not census.is_variable_designation("Lalande 21185")
    assert census.display_name("CN Leo", "Wolf 359") == "Wolf 359"


def test_kirkpatrick_sexagesimal_positions():
    ra, dec = kirkpatrick._sexagesimal("00 09 10.68518", "59 08 59.2120")   # beta Cas
    assert ra == pytest.approx(2.2945216, abs=1e-6) and dec == pytest.approx(59.1497811, abs=1e-6)
    ra, dec = kirkpatrick._sexagesimal("=03 57 23.675", "-00 30 00")         # spreadsheet '=', southern '-00'
    assert ra == pytest.approx(59.3486458, abs=1e-6) and dec == pytest.approx(-0.5, abs=1e-9)


def test_every_kirkpatrick_leaf_has_a_position():
    from pipeline.sources import simple
    leaves = kirkpatrick.leaves(simple.load_kirkpatrick())
    assert all(lf["ra"] is not None and lf["dec"] is not None for lf in leaves)
    sx = [lf for lf in leaves if lf["pos_from"] == "sexagesimal_j2000"]
    assert sx and all(lf["epoch"] == 2000.0 for lf in sx)


def test_habitable_zone_for_the_sun():
    inner, outer = derive.hz_au(5780, 1.0)       # Kopparapu et al. 2014: S_eff = 1.107 and 0.356 at 5780 K
    assert inner == pytest.approx(1 / math.sqrt(1.107))
    assert outer == pytest.approx(1 / math.sqrt(0.356))
    assert derive.hz_au(2000, 1e-4) is None        # outside 2600-7200 K: not defined


def test_additions_require_a_citation():
    entry = {"name": "Test object", "kind": "brown dwarf", "ra": 10.0, "dec": 10.0, "epoch": 2016.0,
             "plx": 120.0, "plx_err": 1.0, "added": "2027-01-01"}
    with pytest.raises(additions.AdditionError, match="citation"):
        additions.merge({}, {}, [entry])


def test_additions_merge_valid_entry():
    entry = {"name": "Test object", "kind": "brown dwarf", "ra": 10.0, "dec": 10.0, "epoch": 2016.0,
             "plx": 120.0, "plx_err": 1.0, "added": "2027-01-01", "citation": "2027ApJ...000L...1X"}
    objs, systems = {}, {}
    additions.merge(objs, systems, [entry])
    (o,) = objs.values()
    assert o["census"] == "addition" and o["astrometry"]["src"]["plx"] == "addition:2027ApJ...000L...1X"


@pytest.fixture(scope="module")
def data():
    p = ROOT / "data" / "neighborhood.json"
    if not p.exists():
        pytest.skip("run the pipeline first")
    return json.loads(p.read_text(encoding="utf-8"))


def test_famous_distances(data):
    by = {o["catalogName"]: o for o in data["objects"]}
    assert by["Proxima Cen"]["dist"]["pc"] == pytest.approx(1.30, abs=0.01)
    assert by["Barnard's Star"]["dist"]["pc"] == pytest.approx(1.83, abs=0.01)
    assert by["alf CMa A"]["dist"]["pc"] == pytest.approx(2.64, abs=0.02)


def test_no_planet_status_without_explanation(data):
    for p in data["planets"]:
        assert p["status"] in ("confirmed", "candidate", "disputed")
        if p["status"] != "confirmed":
            assert p["note"], p["name"]


def test_proxima_c_is_not_presented_as_settled(data):
    p = next(p for p in data["planets"] if p["name"] == "Proxima Cen c")
    assert p["status"] == "disputed"


def test_every_parallax_has_a_source(data):
    assert all(o["astrometry"]["src"]["plx"] for o in data["objects"])


# ---------- positions over time ----------
def test_velocity_matches_astropy():
    import astropy.units as u
    import numpy as np
    from astropy.coordinates import SkyCoord
    from pipeline import motion
    # Barnard's Star, values as adopted in this build
    ra, dec, plx, pmra, pmdec, rv = 269.4481674, 4.7437381, 546.9743, -801.954, 10368.15, -110.353
    c = SkyCoord(ra=ra * u.deg, dec=dec * u.deg, distance=(1000 / plx) * u.pc, pm_ra_cosdec=pmra * u.mas / u.yr,
                 pm_dec=pmdec * u.mas / u.yr, radial_velocity=rv * u.km / u.s, frame="icrs").galactic
    ref = c.velocity.d_xyz.to_value(u.km / u.s)
    ours = motion.velocity_gal(ra, dec, plx, pmra, pmdec, rv)
    assert np.allclose(ours, ref, atol=0.01)


def test_closest_approach_geometry():
    from pipeline import motion
    # a star 2 pc away along x, moving at 1 pc/kyr along y: never closer than 2 pc, at t = 0
    v = [0, 1 / motion.PC_PER_KYR, 0]
    t, d = motion.closest([2.0, 0, 0], v)
    assert abs(t) < 1e-9 and abs(d - 2.0) < 1e-9
    # heading straight at the Sun from 3 pc at 1 pc/kyr: closest (0 pc) after 3 kyr
    t, d = motion.closest([3.0, 0, 0], [-1 / motion.PC_PER_KYR, 0, 0])
    assert abs(t - 3.0) < 1e-9 and d < 1e-9


def test_rv_rule():
    from pipeline.dr4 import rv_rule
    assert rv_rule(None, None, 10.0, 0.5)[0]                    # nothing to compare: adopt
    assert not rv_rule(-1.97, 0.02, -1485.7, 0.2)[0]             # wildly different: keep the census value
    assert not rv_rule(7.4, 0.7, -258.8, 42.4)[0]                # too uncertain
    assert not rv_rule(-22.345, 0.006, -22.285, 0.065)[0]        # agrees but less precise: keep census
    assert rv_rule(-22.3, 0.5, -22.2, 0.06)[0]                   # agrees and more precise: adopt


def test_famous_approaches_in_built_data():
    """The built data reproduce the best-known close passes (straight-line model, this build's inputs)."""
    import json
    from pathlib import Path
    doc = json.loads((Path(__file__).resolve().parents[2] / "data" / "neighborhood.json").read_text(encoding="utf-8"))
    by = {s["id"]: s for s in doc["systems"]}
    a = by["alpha-centauri"]["motion"]["approach"]
    assert 25 < a["t"] < 31 and 0.85 < a["d"] < 1.05
    r = by["ross-248"]["motion"]["approach"]
    assert 33 < r["t"] < 40 and 0.8 < r["d"] < 1.05
    for s in doc["systems"]:   # no system moves faster than anything in the Galactic disc or halo plausibly can
        m = s.get("motion")
        assert m is None or sum(v * v for v in m["v"]) ** 0.5 < 700


# ---------- the sky from another star ----------
def test_sky_from_the_sun_is_our_sky_and_the_sun_matches_the_card():
    import json
    import math
    from pathlib import Path
    import numpy as np
    from pipeline import sky
    doc = json.loads((Path(__file__).resolve().parents[2] / "data" / "neighborhood.json").read_text(encoding="utf-8"))
    seen = sky.apparent(doc["sky"], [], np.zeros(3))
    st = doc["sky"]["stars"]
    for (name, v, _), v0 in zip(seen, st["V"]):
        assert abs(v - v0) < 1e-3   # unit vectors are stored to 5 decimals
    by = {o["id"]: o for o in doc["objects"]}
    for sid in ("alpha-centauri", "sirius", "tau-ceti"):
        prim = by[next(s for s in doc["systems"] if s["id"] == sid)["primary"]]
        d = math.dist(prim["xyz"], [0, 0, 0])
        assert abs(4.81 + 5 * math.log10(d / 10) - prim["sunV"]) < 0.02
    # no background star duplicates a census object
    hips = {o["ids"]["hip"].split()[-1] for o in doc["objects"] if o["ids"].get("hip")}
    assert not hips & {str(h) for h in st["hip"]}


def test_k24_designations_expand():
    from pipeline import shell
    assert shell.display("alpha Gem ABCD") == "α Geminorum ABCD"
    assert shell.display("rho01 Cnc A") == "ρ¹ Cancri A"
    assert shell.display("upsilon And A") == "υ Andromedae A"
    assert shell._clean_common("NAME I Boo*", {"Bayer/Flamsteed": "* i Boo|* 44 Boo"}) is None
    assert shell._clean_common("Caph (A)") == "Caph"


def test_shell_layer_in_built_data(data):
    sh = data["shell"]
    S, O, P = sh["systems"], sh["objects"], sh["points"]
    assert sh["count"] == {"objects": len(O["name"]), "systems": len(S["name"]), "points": len(P["sys"])}
    # membership is by Kirkpatrick's parallax (a Gaia DR4 value may fall outside; see test_shell_dr4_in_built_data)
    ki = sh["dr4"]["cols"].index("k24Plx") if sh["dr4"]["rows"] else 0
    k24 = {int(k): v[ki] for k, v in sh["dr4"]["rows"].items() if len(v) > ki}
    assert all(50 <= (k24.get(i) or p) < 100 for i, p in enumerate(O["plx"]))
    ten = {o["id"] for o in data["objects"]} | {s["id"] for s in data["systems"]}
    assert not (set(S["id"]) | set(O["id"])) & ten          # deep links never collide with the 10 pc map's
    # names land on the right systems: parallaxes as in the Kirkpatrick snapshot (alpha Boo, beta Gem,
    # alpha Gem Aa, alpha Aur Aa rows), not an independent check of the distances
    for name, plx in (("Arcturus", 88.83), ("Pollux", 96.54), ("Castor", 64.12), ("Capella", 76.2)):
        k = S["primary"][S["name"].index(name)]
        assert O["plx"][k] == pytest.approx(plx, abs=0.02)
    # no Gaia radial velocity for white dwarfs (UPM J0812-3529, a DC, would otherwise pass at 0.11 pc)
    assert all(rv is None for rv, g in zip(O["rv"], O["group"]) if g == "WD")


def test_shell_giants_and_primaries(data):
    from pipeline.shell import not_dwarf
    assert [not_dwarf(t) for t in ("K0 III", "K3 IV", "K1 IIIb-IV", "F5II kF2II mF5II", "G2IV/V", "F8.5 IV-V", "M4.5 V", "M3", "DA4")] \
        == [True, True, True, True, False, False, False, False, False]
    sh = data["shell"]
    S, O, P = sh["systems"], sh["objects"], sh["points"]
    giant = sh["flagBits"]["giant_no_teff"]
    # the dwarf table is not used for giants: Arcturus (K0 III) gets no estimated Teff or luminosity
    k = S["primary"][S["name"].index("Arcturus")]
    assert O["teff"][k] is None and O["lum"][k] is None and O["flags"][k] & giant
    assert not any(f & giant and (t is not None or est) for f, t, est in zip(O["flags"], O["teff"], O["teffEst"]) if t is not None and est)
    # a white dwarf with photometry is not the primary beside unresolved stars that have none (CM Dra and EGGR 258)
    k = S["primary"][S["name"].index("CM Draconis")]
    assert O["group"][k] != "WD"
    # every point's main member belongs to it
    assert all(O["pt"][m] == i for i, m in enumerate(P["main"]))
    # the V a card shows (a member's, or Hipparcos's for several components together) agrees with naked-eye
    for j in range(len(S["name"])):
        vs = [v for v, sj in zip(O["V"], O["sys"]) if sj == j and v is not None] + [x for x in [S["jointV"][j]] if x is not None]
        assert bool(S["naked"][j]) == (bool(vs) and min(vs) <= 6.0), S["name"][j]


def _k24_row(name, plx, ref, gaia="", comps="1", ra="10.0", dec="20.0"):
    return {"DefaultName": name, "#CompsOnThisRow": comps, "Gaia": gaia, "Parallax (mas)": plx, "Parallax_unc (mas)": "0.05",
            "PlxPMRef": ref, "RA (deg)": ra, "Dec (deg)": dec, "Epoch": "2016.0" if ra else "", "PMRA (mas/yr)": "100",
            "PMDec (mas/yr)": "-50", "GJ": "", "G (mag)": "9.0" if gaia else ""}


def _dr4_row(dr3, dr4, plx, ra=10.0, dec=20.0):
    return {"dr3_source_id": dr3, "dr4_source_id": dr4, "probable_match": "true", "source_id": dr4, "ra": str(ra), "dec": str(dec),
            "ref_epoch": "2017.5", "parallax": str(plx), "parallax_error": "0.02", "tentative_parallax_bias": "0",
            "pmra": "101", "pmra_error": "0.02", "pmdec": "-51", "pmdec_error": "0.02", "radial_velocity": "",
            "radial_velocity_error": "", "ruwe": "1.0", "unreliable_astrometry": "false", "phot_g_mean_mag": "9.0",
            "phot_bp_mean_mag": "", "phot_rp_mean_mag": ""}


def _shell_fixture():
    """An unresolved pair whose row carries the Gaia measurement its two components copy ('Gaia EDR3*'), and a
    single star whose DR4 parallax disagrees with the census by far more than 5 sigma and 5 %."""
    rows = [_k24_row("X AB", "60.0", "Gaia EDR3", "Gaia EDR3 111", comps="2"),
            _k24_row("--X A", "60.0", "Gaia EDR3*", ra="", dec=""), _k24_row("--X B", "60.0", "Gaia EDR3*", ra="", dec=""),
            _k24_row("Y", "70.0", "Gaia EDR3", "Gaia EDR3 222", ra="50.0", dec="-10.0")]
    leaves = [{"row": i, "system_row": 0 if i < 3 else 3, "name": rows[i]["DefaultName"].lstrip("-"), "PlxPMRef": rows[i]["PlxPMRef"],
               "plx": float(rows[i]["Parallax (mas)"]), "gaia": rows[i]["Gaia"].split()[-1] if rows[i]["Gaia"] else None,
               "gaia_release": "Gaia EDR3" if rows[i]["Gaia"] else None, "ids": {}} for i in (1, 2, 3)]
    objs = [{"key": f"k24-{lf['row']}", "leaf": k, "name_catalog": lf["name"], "sptype": {"value": "M3"},
             "phot": {"G": None if lf["row"] < 3 else 9.0, "V": None},
             "astrometry": {"ra": 10.0 if lf["row"] < 3 else 50.0, "dec": 20.0 if lf["row"] < 3 else -10.0, "epoch": 2016.0,
                            "plx": lf["plx"], "plx_err": 0.05, "pmra": 100.0, "pmdec": -50.0, "rv": None, "rv_err": None,
                            "ref": lf["PlxPMRef"]}} for k, lf in enumerate(leaves)]
    d4 = {"nsd": [], "nsd_gs": [], "cones": [], "retrieved": "test",
          "xm": [_dr4_row("111", "9111", 60.03), _dr4_row("222", "9222", 80.0, 50.0, -10.0)]}
    return rows, leaves, objs, d4


def test_shell_dr4_follows_the_measured_row_and_keeps_disagreements(tmp_path, monkeypatch):
    from pipeline import shell_dr4
    monkeypatch.setattr(shell_dr4, "REPORT", tmp_path / "shell_dr4.md")
    rows, leaves, objs, d4 = _shell_fixture()
    assert shell_dr4.donor(objs[0], leaves, rows, {0: objs[:2], 3: objs[2:]}) == ("row", 0)
    st = shell_dr4.apply(objs, leaves, rows, d4, claimed={})
    a, b, y = objs
    # the pair's components follow the row's adopted DR4 solution, position included (it was the same position)
    for o in (a, b):
        assert o["astrometry"]["plx"] == pytest.approx(60.03) and o["astrometry"]["epoch"] == 2017.5
        assert o["dr4_follow"]["name"] == "X AB" and o["history"][0]["plx"] == 60.0
        assert o["astrometry"]["src"]["plx"] == "gaiadr4_gaia_source"
    # 70 -> 80 mas is > 5 sigma and > 5 %: Kirkpatrick's value stays, the DR4 one is recorded with the reason
    assert y["astrometry"]["plx"] == 70.0 and not y["dr4"]["adopted"] and "needs review" in y["dr4"]["reason"]
    assert y["dr4"]["plx"] == pytest.approx(80.0) and not y["history"]
    assert st["followed"] == 2 and st["group_rows"] == 1


def test_shell_dr4_never_takes_a_10pc_source(tmp_path, monkeypatch):
    from pipeline import shell_dr4
    monkeypatch.setattr(shell_dr4, "REPORT", tmp_path / "shell_dr4.md")
    rows, leaves, objs, d4 = _shell_fixture()
    shell_dr4.apply(objs, leaves, rows, d4, claimed={"9111": "some 10 pc star"})
    a, b, y = objs
    for o in (a, b):     # the row's source belongs to the 10 pc map: nothing is followed, Kirkpatrick's values stay
        assert o["astrometry"]["plx"] == 60.0 and "dr4_follow" not in o and o["astrometry"]["src"]["plx"].startswith("k24:")


def test_shell_dr4_in_built_data(data):
    sh = data["shell"]
    O, d4 = sh["objects"], sh["dr4"]
    if not d4["applied"]:
        pytest.skip("built without the layer's DR4 snapshots")
    cols, codes = d4["cols"], d4["codes"]
    rows = {int(k): dict(zip(cols, v + [None] * (len(cols) - len(v)))) for k, v in d4["rows"].items()}
    for r in rows.values():   # the page's decoding (47-shell.js dr4Of)
        for c in ("plxSrc", "rvSrc", "why", "dr4Src"):
            r[c] = codes[r[c]] if r[c] is not None and r[c] >= 0 else None
    gaia = {i: next((x.split()[-1] for x in (ids or "").split("|") if x.startswith(("Gaia EDR3 ", "Gaia DR3 "))), None)
            for i, ids in enumerate(O["ids"])}
    for i, r in rows.items():
        r["id"] = None if r["id"] == 0 else r["id"] or gaia[i]
    for i, r in rows.items():
        if r["plxSrc"]:   # adopted or followed: Kirkpatrick's value is kept, and membership is by it
            assert r["k24Plx"] is not None and 50 <= r["k24Plx"] < 100
            assert r["dr4Plx"] is None and r["why"] is None
        else:
            assert r["k24Plx"] is None and O["plx"][i] is not None
    # membership is Kirkpatrick's: every object's census parallax is 50-100 mas
    assert all(50 <= (rows[i]["k24Plx"] if i in rows and rows[i]["k24Plx"] is not None else p) < 100 for i, p in enumerate(O["plx"]))
    # no DR4 source is used twice, nor one already used by the 10 pc map
    used = [r["id"] for r in rows.values() if r["id"] and r["plxSrc"] and not r["via"]]
    assert len(used) == len(set(used))
    ten = {o["ids"].get("gaia_dr4") for o in data["objects"]} - {None}
    assert not set(used) & ten
    # disagreements the rule kept the census value for reach the card (its Sources): the object's own parallax,
    # a disputed pair row's parallax for the members that copy it, and radial velocities
    for c in ("rvWhy", "donorWhy"):
        for r in rows.values():
            r[c] = codes[r[c]] if r[c] is not None and r[c] >= 0 else None
    dispute = lambda w: bool(w) and "needs review" in w
    by_name = {O["name"][i]: r for i, r in rows.items()}
    own = {O["name"][i] for i, r in rows.items() if dispute(r["why"])}
    rv = {O["name"][i] for i, r in rows.items() if dispute(r["rvWhy"])}
    donor = {O["name"][i]: r["donor"] for i, r in rows.items() if dispute(r["donorWhy"])}
    assert {"BD-17 3088", "2MASS J16334908-6808480"} <= own
    assert {"G 82-33"} <= rv and any("Pic" in n for n in rv)
    assert donor.get("HD 10307 A") == donor.get("HD 10307 B") == "HD 10307 AB"
    for r in rows.values():
        if r["donor"]:   # a member that copies a disputed measurement: it keeps the census value, DR4's is shown
            assert r["plxSrc"] is None and r["donorPlx"] is not None
        if r["dr4Rv"] is not None:
            assert r["rvWhy"] and r["rvWhy"].startswith("not adopted")
    assert by_name["BD-17 3088"]["dr4Plx"] is not None


def test_shell_planets_in_built_data(data):
    sh = data["shell"]
    if sh["planets"] is None:
        pytest.skip("built without the 21 pc archive snapshot")
    O, S = sh["objects"], sh["systems"]
    oi = {x: i for i, x in enumerate(O["id"])}
    ten_ids = {o["id"] for o in data["objects"]} | {s["id"] for s in data["systems"]} | {p["id"] for p in data["planets"]}
    ids = [p["id"] for p in sh["planets"]]
    assert len(ids) == len(set(ids)) and not set(ids) & ten_ids and not set(ids) & (set(O["id"]) | set(S["id"]))
    ten_names = {names.search_keys(p["name"])[0] for p in data["planets"]}
    for p in sh["planets"]:
        assert p["host"] in oi and p["system"] == S["id"][O["sys"][oi[p["host"]]]]
        assert p["status"] in ("confirmed", "disputed") and names.search_keys(p["name"])[0] not in ten_names
        if p.get("sameAs"):   # an imaged planet the census also lists: another member of the same system
            assert p["sameAs"] != p["host"] and O["sys"][oi[p["sameAs"]]] == O["sys"][oi[p["host"]]]
    by = {p["name"]: p for p in sh["planets"]}
    # found through the census's row for an unresolved group (gamma Cep AB carries the Gaia id and the planet count)
    assert by["gam Cep b"]["host"] == "gamma-cephei-a" and "first listed" in by["gam Cep b"]["note"]
    # GJ 504 b is the census's e Vir Ab, so it orbits e Vir Aa, with no hedge
    assert by["GJ 504 b"]["sameAs"] == "e-vir-ab" and by["GJ 504 b"]["host"] == "e-vir-aa" and not by["GJ 504 b"]["note"]
    # the census counts planets on group rows too (gamma Cep AB: 1), which 1.2.0 missed
    assert S["kPlanets"][S["id"].index("errai")] == 1


def test_sky_from_the_layer_in_built_data(data):
    """Each star has one place: Hipparcos stars that are layer points sit at the layer's position, the page skips those
    points, and no point drawn from the layer's own V repeats a Hipparcos star (same direction, similar V)."""
    import numpy as np
    from pipeline import sky
    sk, sh = data["sky"], data["shell"]
    assert sk["obsMax"] >= 20.0
    S, O, P = sh["systems"], sh["objects"], sh["points"]
    pts = sky.layer_points(sh)
    as_pt = {int(j): k for j, k in sk["shellPt"].items()}
    st = sk["stars"]
    for j, k in as_pt.items():   # the background star stands where the layer puts the point
        u = np.array([st["x"][j], st["y"][j], st["z"][j]]) * st["d"][j]
        assert np.linalg.norm(u - pts[k]["xyz"]) < 0.01
    arct = S["primary"][S["id"].index("arcturus")]
    assert O["pt"][arct] in as_pt.values()
    U = np.array([st["x"], st["y"], st["z"]]).T
    V = np.array(st["V"])
    drawn = set(as_pt.values())
    for k, q in enumerate(pts):
        if k in drawn or not q["V"]:
            continue
        u = q["xyz"] / q["dE"]
        v = -2.5 * np.log10(sum(10 ** (-0.4 * x) for x in q["V"]))
        close = (U @ u > np.cos(np.radians(1.5 / 60))) & (np.abs(V - v) <= 1.0)
        # a companion of the same system may sit that close (L 758-107 by HIP 59406)
        other = [j for j in np.where(close)[0] if j not in as_pt or pts[as_pt[j]]["sys"] != q["sys"]]
        assert not other, (q["label"], [st["hip"][j] for j in other])
    # from Arcturus: Muphrid (eta Boo), about 1 pc away, is the brightest star; Arcturus itself is not seen
    i = O["pt"][arct]
    seen = sorted(sky.apparent(sk, data["objects"], pts[i]["xyz"], shell=sh, skip_pts={i}), key=lambda t: t[1])
    assert seen[0][0] == "Muphrid" and seen[0][1] < -2
    assert all(n != "Arcturus" for n, _, _ in seen)
    # systems beyond the list's reach are the only ones refused
    far = [S["name"][j] for j in range(len(S["name"])) if pts[O["pt"][S["primary"][j]]]["dE"] > sk["obsMax"]]
    assert far == ["UPM J1051-5052"]
