"""Checks that must pass before the page is built. Writes pipeline/reports/validation.md and
returns a list of failures (empty = OK)."""
from __future__ import annotations

import math
import re
from pathlib import Path

REPORT = Path(__file__).resolve().parent / "reports" / "validation.md"

# Famous neighbors: (Reylé name, reference distance in pc or None, reference). When the reference is
# None, Kirkpatrick et al. 2024's parallax for the matched component is used (an independent
# literature compilation), so the check compares two catalogs rather than our memory.
FAMOUS = [
    ("Proxima Cen", 1.30, "brief: ≈ 1.30 pc"),
    ("alf Cen A", None, "Kirkpatrick+2024"),
    ("Barnard's Star", None, "Kirkpatrick+2024"),
    ("Luhman 16 A", None, "Kirkpatrick+2024"),
    ("WISEA J085510.74-071442.5", None, "Kirkpatrick+2024"),
    ("Wolf 359", None, "Kirkpatrick+2024"),
    ("HD 95735", None, "Kirkpatrick+2024"),
    ("alf CMa A", None, "Kirkpatrick+2024"),
    ("alf CMa B", None, "Kirkpatrick+2024"),
    ("eps Eri", None, "Kirkpatrick+2024"),
    ("tau Cet", None, "Kirkpatrick+2024"),
    ("61 Cyg A", None, "Kirkpatrick+2024"),
    ("alf CMi A", None, "Kirkpatrick+2024"),
    ("eps Ind A", None, "Kirkpatrick+2024"),
    ("Ross 128", None, "Kirkpatrick+2024"),
    ("Teegarden's Star", None, "Kirkpatrick+2024"),
    ("alf Lyr", None, "Kirkpatrick+2024"),
    ("alf Aql", None, "Kirkpatrick+2024"),
]
TOL = 0.02  # 2 %
SLUG = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
KNOWN_FLAGS = {"candidate", "class_uncertain", "distance_estimated", "on_edge", "beyond_10pc", "dr4_disagrees", "addition"}


def run(doc: dict, objects: dict, leaves, matches, meta) -> list[str]:
    fails, L = [], ["# Validation", "", f"Generated {meta['built']}.", ""]
    by_cat = {o["name_catalog"]: o for o in objects.values()}

    L += ["## Famous neighbors: our distance vs the literature", "",
          f"Tolerance {TOL:.0%}. Reference: Kirkpatrick et al. 2024 parallax for the matched component unless noted.", "",
          "| object | our distance (pc) | ± | our parallax source | reference (pc) | reference | Δ | result |",
          "|---|---|---|---|---|---|---|---|"]
    for name, ref_pc, ref in FAMOUS:
        o = by_cat.get(name)
        if o is None:
            fails.append(f"famous neighbor {name!r} missing from census")
            L.append(f"| {name} | – | | | | | | **MISSING** |")
            continue
        d = o["derived"]["dist_pc"]
        if ref_pc is None:
            m = matches.get(o["key"])
            plx = leaves[m[0]]["plx"] if m else None
            ref_pc = 1000 / plx if plx else None
            ref = f"Kirkpatrick+2024 ({leaves[m[0]]['PlxPMRef']})" if m else "no Kirkpatrick match"
        if ref_pc is None:
            L.append(f"| {o['name']} | {d:.4f} | | {o['astrometry']['src']['plx']} | – | {ref} | | not checked |")
            continue
        rel = (d - ref_pc) / ref_pc
        ok = abs(rel) <= TOL
        if not ok:
            fails.append(f"{name}: {d:.4f} pc vs {ref_pc:.4f} pc ({rel:+.1%})")
        lo, hi = o["derived"]["dist_pc_lo"], o["derived"]["dist_pc_hi"]
        pm = f"{(hi - lo) / 2:.4f}" if lo and hi else ""
        L.append(f"| {o['name']} | {d:.4f} | {pm} | {o['astrometry']['src']['plx']} | {ref_pc:.4f} | {ref} | "
                 f"{rel:+.2%} | {'ok' if ok else '**FAIL**'} |")
    L.append("")

    # integrity
    ids = [x["id"] for x in doc["objects"]] + [s["id"] for s in doc["systems"]]
    obj_ids = [x["id"] for x in doc["objects"]]
    sys_ids = [s["id"] for s in doc["systems"]]
    # a single-member system shares its id with its one object (both deep-link to the same thing)
    clash = (set(obj_ids) & set(sys_ids)) - {s["id"] for s in doc["systems"] if s["n"] == 1}
    if len(set(obj_ids)) != len(obj_ids) or len(set(sys_ids)) != len(sys_ids) or clash:
        fails.append("duplicate ids")
    bad = [i for i in ids if not SLUG.match(i) or i in ("settings", "sidebar", "customize", "upgrade", "downloads")
           or i.startswith("comment-")]
    if bad:
        fails.append(f"invalid deep-link ids: {bad[:5]}")
    for x in doc["objects"]:
        if not all(isinstance(v, (int, float)) and math.isfinite(v) for v in x["xyz"]):
            fails.append(f"{x['id']}: non-finite position")
        if not x["astrometry"]["src"].get("plx"):
            fails.append(f"{x['id']}: parallax without a source")
        if set(x["flags"]) - KNOWN_FLAGS:
            fails.append(f"{x['id']}: unknown flags {set(x['flags']) - KNOWN_FLAGS}")
        if x["group"] is None:
            fails.append(f"{x['id']}: no class group (sptype {x['sptype']!r}, kind {x['kind']})")
    # deep links: "sky-<system>" opens the sky from that system; "time" opens the time panel
    for i in ids:
        if i.startswith("sky-") or i in ("time", "tour", "census", "about"):
            fails.append(f"id {i!r} collides with a reserved deep link")
    for x in doc["objects"]:
        rv = x["astrometry"]["rv"]
        if rv is not None and abs(rv) > 600:
            fails.append(f"{x['id']}: implausible radial velocity {rv} km/s (above the Galactic escape speed)")
    for s in doc["systems"]:
        m = s.get("motion")
        if m is None:
            continue
        if not all(math.isfinite(v) for v in m["v"]) or math.hypot(*m["v"]) > 700:
            fails.append(f"{s['id']}: implausible space velocity {m['v']}")
    sky = doc.get("sky")
    if sky:
        n = len(sky["stars"]["V"])
        if any(len(v) != n for v in sky["stars"].values()):
            fails.append("sky: star columns differ in length")
        for f in sky["figures"]:
            for seg in f["lines"]:
                for v in seg:
                    if not ((isinstance(v, int) and 0 <= v < n) or (isinstance(v, str) and v in obj_ids)):
                        fails.append(f"sky figure {f['id']}: bad vertex {v!r}")
    hosts = {x["id"] for x in doc["objects"]}
    for p in doc["planets"]:
        if p["host"] not in hosts:
            fails.append(f"planet {p['id']} host missing")
        if p["status"] not in ("confirmed", "candidate", "disputed"):
            fails.append(f"planet {p['id']} bad status")
        if p["status"] != "confirmed" and not (p.get("note")):
            fails.append(f"planet {p['id']} is {p['status']} without a note")

    # count reconciliation
    n_acc = sum(1 for o in objects.values() if o["census"] == "accepted")
    n_cand = sum(1 for o in objects.values() if o["census"] == "candidate")
    n_add = sum(1 for o in objects.values() if o["census"] == "addition")
    expect_acc, expect_cand = 456, 21  # Reylé v2: 541 accepted rows - 85 planets; 21 candidates
    L += ["## Counts", "",
          f"- Census accepted objects (stars, brown dwarfs, white dwarfs): {n_acc} (Reylé v2: 541 rows − 85 planets = {expect_acc})",
          f"- Census candidates: {n_cand} (Reylé v2: {expect_cand})",
          f"- Hand additions: {n_add}",
          f"- Objects in the JSON: {len(doc['objects'])} = {n_acc} + {n_cand} + {n_add}",
          f"- Systems: {len(doc['systems'])}",
          f"- Planets: {len(doc['planets'])} "
          f"({', '.join(f'{s} {sum(1 for p in doc['planets'] if p['status'] == s)}' for s in ('confirmed', 'candidate', 'disputed'))})",
          f"- Accepted objects flagged beyond 10 pc by the adopted parallax: "
          f"{sum(1 for o in objects.values() if o['census'] == 'accepted' and 'beyond_10pc' in o['flags'])}",
          f"- Objects flagged on the edge: {sum(1 for o in objects.values() if 'on_edge' in o['flags'])}", ""]
    if n_acc != expect_acc or n_cand != expect_cand:
        L.append("**Census totals differ from Reylé v2.** If the census was updated upstream, update the expected counts here.")
        fails.append(f"census totals {n_acc}/{n_cand} != {expect_acc}/{expect_cand}")
    if len(doc["objects"]) != n_acc + n_cand + n_add:
        fails.append("object count does not reconcile")

    L += ["## Result", "", "PASS" if not fails else "FAIL\n\n" + "\n".join(f"- {f}" for f in fails), ""]
    REPORT.write_text("\n".join(L), encoding="utf-8")
    return fails
