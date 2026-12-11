"""Spectral-type parsing: class group (for color/filters) and a numeric subtype (for diffs)."""
from __future__ import annotations

import re

GROUPS = ("OK", "M", "L", "T", "Y", "WD")  # "OK" = O through K; within 10 pc only A-K occur
_SP = re.compile(r"(?:^|[^a-zA-Z])(?:sd|esd|usd)?([OBAFGKMLTY])\s*(\d+(?:\.\d+)?)?")


def parse(sptype: str | None, kind: str | None = None):
    """Returns (group, letter, subtype float or None). Group falls back to the object kind."""
    s = (sptype or "").strip()
    if s.startswith("D") or (kind == "white dwarf" and not s):
        return "WD", "D", None
    m = _SP.search(" " + s.lstrip(">~<"))
    if m:
        letter = m.group(1)
        sub = float(m.group(2)) if m.group(2) else None
        group = "OK" if letter in "OBAFGK" else letter
        return group, letter, sub
    if kind == "white dwarf":
        return "WD", "D", None
    return None, None, None


ORDER = "OBAFGKMLTY"


def numeric(sptype: str | None):
    """Single number for comparing types: index(letter)*10 + subtype (M5.5 -> 65.5)."""
    g, letter, sub = parse(sptype)
    if letter is None or letter == "D" or sub is None:
        return None
    return ORDER.index(letter) * 10 + sub
