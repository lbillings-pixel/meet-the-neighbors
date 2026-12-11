"""The four sources that are a single table or file: Reylé 10 pc sample (GAVO), Kirkpatrick
2024 20 pc census (NASA Exoplanet Archive contributed data), NASA Exoplanet Archive
pscomppars, and Mamajek's dwarf-star color/Teff/BC table."""
from __future__ import annotations

from ..fetch import (EXO_TAP, GAVO_TAP, RAW, http_get, load_csv, tap_sync, write_snapshot)

# --- Reylé et al. 10 pc sample, version 2 -------------------------------------------------
REYLE = RAW / "reyle" / "tenpc_main.csv"
REYLE_ADQL = "SELECT * FROM tenpc.main"
REYLE_CITE = {
    "id": "reyle2023",
    "title": "The 10 parsec sample in the Gaia era (first update, version 2)",
    "authors": "Reylé C., Jardine K., Fouqué P., Caballero J. A., Smart R. L., Sozzetti A.",
    "ref": "2021A&A...650A.201R; update arXiv:2302.02810",
    "doi": "10.5281/zenodo.7669746",
    "url": "https://dc.zah.uni-heidelberg.de/10pcsample/q/cone/info",
}


def fetch_reyle():
    return write_snapshot(REYLE, tap_sync(GAVO_TAP, REYLE_ADQL), source="reyle2023",
                          url=GAVO_TAP, query=REYLE_ADQL)


def load_reyle():
    return load_csv(REYLE)


# --- Kirkpatrick et al. 2024 20 pc census --------------------------------------------------
K24_BASE = "https://exoplanetarchive.ipac.caltech.edu/data/Contributed/20pcCensus/"
K24_FILES = [
    "Kirkpatrick2024_20pcCensus_Table4_Parameters.csv",
    "Kirkpatrick2024_20pcCensus_Table4_Parameters_GeneralNotes_References.csv",
    "Kirkpatrick2024_20pcCensus_Table4_Parameters_Astrometry_References.csv",
    "Kirkpatrick2024_20pcCensus_Table4_Parameters_Masses_References.csv",
    "Kirkpatrick2024_20pcCensus_Table4_Parameters_SpectralTypes_References.csv",
]
K24 = RAW / "kirkpatrick" / K24_FILES[0]
K24_CITE = {
    "id": "kirkpatrick2024",
    "title": "The Initial Mass Function Based on the Full-sky 20 pc Census of ~3600 Stars and Brown Dwarfs",
    "authors": "Kirkpatrick J. D. et al.",
    "ref": "2024ApJS..271...55K",
    "doi": "10.3847/1538-4365/ad24e2",
    "url": "https://exoplanetarchive.ipac.caltech.edu/docs/20pcCensus.html",
}


def fetch_kirkpatrick():
    metas = []
    for f in K24_FILES:
        metas.append(write_snapshot(RAW / "kirkpatrick" / f, http_get(K24_BASE + f),
                                    source="kirkpatrick2024", url=K24_BASE + f))
    return metas[0]


def load_kirkpatrick():
    return load_csv(K24)


# --- NASA Exoplanet Archive, Planetary Systems Composite Parameters ------------------------
EXO = RAW / "exoplanets" / "pscomppars_near.csv"
EXO_COLS = [
    "pl_name", "hostname", "pl_letter", "sy_dist", "sy_plx", "sy_snum", "sy_pnum", "pl_controv_flag",
    "discoverymethod", "disc_year", "disc_refname", "disc_pubdate",
    "pl_orbper", "pl_orbpererr1", "pl_orbpererr2", "pl_orbper_reflink",
    "pl_orbsmax", "pl_orbsmaxerr1", "pl_orbsmaxerr2", "pl_orbsmax_reflink",
    "pl_orbeccen", "pl_orbeccenerr1", "pl_orbeccenerr2", "pl_orbeccenlim", "pl_orbeccen_reflink",
    "pl_orbincl", "pl_orbinclerr1", "pl_orbinclerr2", "pl_orbincl_reflink",
    "pl_orblper", "pl_orblpererr1", "pl_orblpererr2", "pl_orblperlim", "pl_orblper_reflink", "tran_flag",
    "pl_bmasse", "pl_bmasseerr1", "pl_bmasseerr2", "pl_bmassprov", "pl_bmasse_reflink",
    "pl_rade", "pl_radeerr1", "pl_radeerr2", "pl_rade_reflink", "pl_eqt", "pl_insol",
    "st_teff", "st_teff_reflink", "st_lum", "st_lum_reflink", "st_mass", "st_rad",
    "gaia_dr3_id", "hip_name", "hd_name", "hd_name", "tic_id", "ra", "dec",
]
EXO_ADQL = ("SELECT " + ", ".join(dict.fromkeys(EXO_COLS)) +
            " FROM pscomppars WHERE sy_dist <= 10.6 ORDER BY sy_dist, pl_name")
# The 10-20 pc layer's planets: a separate snapshot, so the 10 pc map's planet input does not change when it is
# refreshed. 21 pc leaves room for the archive's distances to differ from the census's near 20 pc.
EXO21 = RAW / "exoplanets" / "pscomppars_21pc.csv"
EXO21_ADQL = ("SELECT " + ", ".join(dict.fromkeys(EXO_COLS)) +
              " FROM pscomppars WHERE sy_dist <= 21 ORDER BY sy_dist, pl_name")
EXO_CITE = {
    "id": "nasa_exoplanet_archive",
    "title": "NASA Exoplanet Archive, Planetary Systems Composite Parameters (pscomppars)",
    "authors": "NASA Exoplanet Science Institute",
    "ref": "doi:10.26133/NEA13",
    "doi": "10.26133/NEA13",
    "url": "https://exoplanetarchive.ipac.caltech.edu/",
}
# The archive asks users to cite its own paper as well (docs/acknowledge.html, read 2026-12-10;
# bibliographic details from the Crossref record of the DOI).
EXO_PAPER_CITE = {
    "id": "christiansen2025",
    "title": "The NASA Exoplanet Archive and Exoplanet Follow-up Observing Program: Data, Tools, and Usage",
    "authors": "Christiansen J. L. et al. (2025)",
    "ref": "PSJ 6, 186",
    "doi": "10.3847/PSJ/ade3c2",
}


def fetch_exoplanets():
    return write_snapshot(EXO, tap_sync(EXO_TAP, EXO_ADQL), source="nasa_exoplanet_archive",
                          url=EXO_TAP, query=EXO_ADQL)


def load_exoplanets():
    return load_csv(EXO)


def fetch_exoplanets_21pc():
    return write_snapshot(EXO21, tap_sync(EXO_TAP, EXO21_ADQL), source="nasa_exoplanet_archive",
                          url=EXO_TAP, query=EXO21_ADQL)


def load_exoplanets_21pc():
    return load_csv(EXO21) if EXO21.exists() else None


# --- Mamajek dwarf table (Pecaut & Mamajek 2013, updated) ----------------------------------
MAMAJEK_URL = "https://www.pas.rochester.edu/~emamajek/EEM_dwarf_UBVIJHK_colors_Teff.txt"
MAMAJEK = RAW / "mamajek" / "EEM_dwarf_UBVIJHK_colors_Teff.txt"
MAMAJEK_CITE = {
    "id": "mamajek2022",
    "title": "A Modern Mean Dwarf Stellar Color and Effective Temperature Sequence (version 2022.04.16)",
    "authors": "Pecaut M. J. & Mamajek E. E. (2013), table maintained by E. Mamajek",
    "ref": "2013ApJS..208....9P",
    "doi": "10.1088/0067-0049/208/1/9",
    "url": MAMAJEK_URL,
}


def fetch_mamajek():
    return write_snapshot(MAMAJEK, http_get(MAMAJEK_URL), source="mamajek2022", url=MAMAJEK_URL)


def load_mamajek() -> list[dict]:
    """Parse the main dwarf table: first header line starting '#SpT' to the next '#SpT' line.
    Returns rows with float values (None for '...')."""
    lines = MAMAJEK.read_text(encoding="utf-8").splitlines()
    out, cols, on = [], None, False
    for ln in lines:
        if ln.startswith("#SpT"):
            if on:
                break
            cols, on = ln.lstrip("#").split(), True
            continue
        if not on or not ln.strip() or ln.startswith("#"):
            continue
        parts = ln.split()
        if len(parts) < len(cols) - 1:
            continue
        row = {}
        for c, v in zip(cols, parts):
            try:
                row[c] = float(v)
            except ValueError:
                row[c] = v if c == "SpT" else None
        out.append(row)
    return out
