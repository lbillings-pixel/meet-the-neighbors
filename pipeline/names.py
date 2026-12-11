"""Display names, search aliases and deep-link slugs. Pure string handling: no science here."""
from __future__ import annotations

import re
import unicodedata

GREEK = {
    "alf": "α", "bet": "β", "gam": "γ", "del": "δ", "eps": "ε", "zet": "ζ", "eta": "η", "tet": "θ",
    "iot": "ι", "kap": "κ", "lam": "λ", "mu.": "μ", "mu": "μ", "nu.": "ν", "nu": "ν", "ksi": "ξ",
    "xi": "ξ", "omi": "ο", "pi.": "π", "pi": "π", "rho": "ρ", "sig": "σ", "tau": "τ", "ups": "υ",
    "phi": "φ", "chi": "χ", "psi": "ψ", "ome": "ω",
}
GREEK_WORD = {
    "α": "Alpha", "β": "Beta", "γ": "Gamma", "δ": "Delta", "ε": "Epsilon", "ζ": "Zeta", "η": "Eta",
    "θ": "Theta", "ι": "Iota", "κ": "Kappa", "λ": "Lambda", "μ": "Mu", "ν": "Nu", "ξ": "Xi",
    "ο": "Omicron", "π": "Pi", "ρ": "Rho", "σ": "Sigma", "τ": "Tau", "υ": "Upsilon", "φ": "Phi",
    "χ": "Chi", "ψ": "Psi", "ω": "Omega",
}
# IAU constellation abbreviation -> genitive (used in Bayer/Flamsteed designations).
GENITIVE = {
    "And": "Andromedae", "Ant": "Antliae", "Aps": "Apodis", "Aqr": "Aquarii", "Aql": "Aquilae",
    "Ara": "Arae", "Ari": "Arietis", "Aur": "Aurigae", "Boo": "Boötis", "Cae": "Caeli",
    "Cam": "Camelopardalis", "Cnc": "Cancri", "CVn": "Canum Venaticorum", "CMa": "Canis Majoris",
    "CMi": "Canis Minoris", "Cap": "Capricorni", "Car": "Carinae", "Cas": "Cassiopeiae",
    "Cen": "Centauri", "Cep": "Cephei", "Cet": "Ceti", "Cha": "Chamaeleontis", "Cir": "Circini",
    "Col": "Columbae", "Com": "Comae Berenices", "CrA": "Coronae Australis", "CrB": "Coronae Borealis",
    "Crv": "Corvi", "Crt": "Crateris", "Cru": "Crucis", "Cyg": "Cygni", "Del": "Delphini",
    "Dor": "Doradus", "Dra": "Draconis", "Equ": "Equulei", "Eri": "Eridani", "For": "Fornacis",
    "Gem": "Geminorum", "Gru": "Gruis", "Her": "Herculis", "Hor": "Horologii", "Hya": "Hydrae",
    "Hyi": "Hydri", "Ind": "Indi", "Lac": "Lacertae", "Leo": "Leonis", "LMi": "Leonis Minoris",
    "Lep": "Leporis", "Lib": "Librae", "Lup": "Lupi", "Lyn": "Lyncis", "Lyr": "Lyrae",
    "Men": "Mensae", "Mic": "Microscopii", "Mon": "Monocerotis", "Mus": "Muscae", "Nor": "Normae",
    "Oct": "Octantis", "Oph": "Ophiuchi", "Ori": "Orionis", "Pav": "Pavonis", "Peg": "Pegasi",
    "Per": "Persei", "Phe": "Phoenicis", "Pic": "Pictoris", "Psc": "Piscium", "PsA": "Piscis Austrini",
    "Pup": "Puppis", "Pyx": "Pyxidis", "Ret": "Reticuli", "Sge": "Sagittae", "Sgr": "Sagittarii",
    "Sco": "Scorpii", "Scl": "Sculptoris", "Sct": "Scuti", "Ser": "Serpentis", "Sex": "Sextantis",
    "Tau": "Tauri", "Tel": "Telescopii", "Tri": "Trianguli", "TrA": "Trianguli Australis",
    "Tuc": "Tucanae", "UMa": "Ursae Majoris", "UMi": "Ursae Minoris", "Vel": "Velorum",
    "Vir": "Virginis", "Vol": "Volantis", "Vul": "Vulpeculae",
}
_BAYER = re.compile(r"^(?P<g>[a-z]{2,3}\.?)(?P<n>0?\d)?\s+(?P<c>[A-Z][A-Za-z]{1,2})(?P<rest>.*)$")
_FLAM = re.compile(r"^(?P<n>\d{1,3})\s+(?P<c>[A-Z][A-Za-z]{1,2})(?P<rest>.*)$")
_VAR = re.compile(r"^(?P<v>[A-Z]{1,2})\s+(?P<c>[A-Z][A-Za-z]{1,2})(?P<rest>.*)$")


def expand_designation(name: str) -> str:
    """'alf Cen A' -> 'α Centauri A'; '61 Cyg B' -> '61 Cygni B'; 'YZ Cet' -> 'YZ Ceti'.
    Anything else is returned unchanged."""
    name = name.strip()
    m = _BAYER.match(name)
    if m and m["g"] in GREEK and m["c"] in GENITIVE:
        sup = {"1": "¹", "2": "²", "3": "³"}.get((m["n"] or "").lstrip("0"), "")
        return f"{GREEK[m['g']]}{sup} {GENITIVE[m['c']]}{m['rest']}"
    for rx in (_FLAM, _VAR):
        m = rx.match(name)
        if m and m["c"] in GENITIVE:
            head = m["n"] if rx is _FLAM else m["v"]
            return f"{head} {GENITIVE[m['c']]}{m['rest']}"
    return name


def ascii_fold(s: str) -> str:
    for g, w in GREEK_WORD.items():
        s = s.replace(g, w + " ")
    s = s.replace("¹", "1").replace("²", "2").replace("³", "3").replace("′", "'").replace("−", "-")
    return unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()


RESERVED_HASHES = {"settings", "sidebar", "customize", "upgrade", "downloads"}


def slugify(s: str) -> str:
    s = ascii_fold(s).lower().replace("'", "")
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    s = re.sub(r"-{2,}", "-", s)
    if s in RESERVED_HASHES or s.startswith("comment-") or not s:
        s = "star-" + s
    return s


def search_keys(*names: str) -> list[str]:
    """Normalized alias strings the browser matches against (it applies the same normalization
    to the query): lowercase ASCII, no spaces/punctuation, 'gliese'/'gl' -> 'gj'."""
    out = []
    for n in names:
        if not n:
            continue
        k = ascii_fold(str(n)).lower()
        k = re.sub(r"^(gliese|gl)\s*", "gj", k)
        k = re.sub(r"[^a-z0-9+\-]", "", k).replace("-", "")
        if k and k not in out:
            out.append(k)
    return out
