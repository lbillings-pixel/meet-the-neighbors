"""Reylé (census) vs Kirkpatrick 2024 (<= 10 pc): report every disagreement, resolve none."""
from __future__ import annotations

import math
from pathlib import Path

from . import spectra

REPORT = Path(__file__).resolve().parent / "reports" / "census_diff.md"


def _d(plx):
    return 1000.0 / plx if plx else None


def run(objects: dict, systems: dict, reyle_planets: list[dict], k_leaves: list[dict],
        matches: dict, meta: dict) -> dict:
    k_near = {i for i, l in enumerate(k_leaves) if l["plx"] and l["plx"] >= 100}
    matched_k = {i for i, _ in matches.values()}
    accepted = [o for o in objects.values() if o["census"] == "accepted"]
    cands = [o for o in objects.values() if o["census"] == "candidate"]

    only_reyle = [o for o in accepted if o["key"] not in matches]
    reyle_matched_far = [(o, k_leaves[matches[o["key"]][0]]) for o in accepted if o["key"] in matches
                         and matches[o["key"]][0] not in k_near]
    only_k = [k_leaves[i] for i in sorted(k_near - matched_k)]
    cand_in_k = [(o, k_leaves[matches[o["key"]][0]]) for o in cands if o["key"] in matches]

    dist_dis, sp_dis = [], []
    for o in objects.values():
        if o["key"] not in matches:
            continue
        l = k_leaves[matches[o["key"]][0]]
        a = o["astrometry"]
        if a["plx"] and l["plx"]:
            e = math.hypot(a["plx_err"] or 0, l["plx_err"] or 0)
            diff = a["plx"] - l["plx"]
            rel = abs(diff) / a["plx"]
            if rel > 0.02 or (e > 0 and abs(diff) > 3 * e and rel > 0.002):
                dist_dis.append((o, l, diff, e, rel))
        gr, _, _ = spectra.parse(o["sptype"]["value"], o["kind"])
        gk, _, _ = spectra.parse(l["sptype"])
        nr, nk = spectra.numeric(o["sptype"]["value"]), spectra.numeric(l["sptype"])
        if (gr and gk and gr != gk) or (nr is not None and nk is not None and abs(nr - nk) > 1.0):
            sp_dis.append((o, l))

    # planets per system (K24 #Planets is per component)
    pl_dis = []
    for s in systems.values():
        rp = sum(1 for p in reyle_planets if p["system"] == s["key"])
        kp = sum(k_leaves[matches[m][0]]["n_planets"] for m in s["members"] if m in matches)
        if rp != kp:
            pl_dis.append((s, rp, kp))

    methods = {}
    for _, m in matches.values():
        methods[m] = methods.get(m, 0) + 1

    L = ["# Census diff: Reylé et al. (10 pc sample v2) vs Kirkpatrick et al. (2024) ≤ 10 pc",
         "", f"Generated {meta['built']}. Reylé retrieved {meta['reyle_retrieved']}; Kirkpatrick retrieved "
         f"{meta['k24_retrieved']}.", "",
         "**Nothing in this report is resolved automatically.** The app uses the Reylé census as the "
         "membership list; disagreements are surfaced here (and, where they concern distance, as "
         "flags in the app). Explicit, cited overrides go in `pipeline/curated/astrometry_overrides.yaml`.",
         "", "## Summary", "",
         f"- Reylé accepted objects (stars, brown dwarfs, white dwarfs; planets excluded): {len(accepted)}",
         f"- Reylé candidates: {len(cands)}",
         f"- Kirkpatrick component rows with parallax ≥ 100 mas (own or inherited from a parent row): {len(k_near)}",
         f"- Matched Reylé→Kirkpatrick: {len(matches)} (by method: "
         + ", ".join(f"{k} {v}" for k, v in sorted(methods.items())) + ")",
         f"- Reylé accepted, no Kirkpatrick counterpart: {len(only_reyle)}",
         f"- Reylé accepted, matched but Kirkpatrick parallax < 100 mas: {len(reyle_matched_far)}",
         f"- Kirkpatrick ≤ 10 pc, no Reylé counterpart: {len(only_k)}",
         f"- Reylé candidates that Kirkpatrick lists (any distance): {len(cand_in_k)}",
         f"- Distance disagreements (>2 %, or >3σ and >0.2 %): {len(dist_dis)}",
         f"- Spectral-type disagreements (different class, or >1 subtype): {len(sp_dis)}",
         f"- Systems whose planet counts differ: {len(pl_dis)}", ""]

    def tab(head, rows):
        L.append("| " + " | ".join(head) + " |")
        L.append("|" + "---|" * len(head))
        L.extend("| " + " | ".join(str(c).replace("|", "/") for c in r) + " |" for r in rows)
        L.append("")

    so = [(o, k_leaves[i]) for o in objects.values() for k, (i, m) in [(o["key"], matches.get(o["key"], (None, None)))]
          if m == "system_order"]
    L += ["## Tentative pairings (same system, components paired by order)", "",
          "The two catalogs label these components differently (e.g. A/B vs Aa/Ab) or resolve the "
          "system differently. They were paired only because both sides list the same number of "
          "otherwise-unmatched components at the same position. Check before relying on them.", ""]
    tab(["Reylé", "Kirkpatrick", "Kirkpatrick system"], [(o["name_catalog"], l["name"], l["system_name"]) for o, l in so])
    L += ["## In Reylé (accepted) but not found in Kirkpatrick", "",
          "Usually an unresolved close companion that Kirkpatrick lists as one row, a planetary-mass or "
          "brown-dwarf companion Kirkpatrick treats differently, or a naming mismatch the matcher could not bridge.", ""]
    tab(["Reylé #", "object", "class", "parallax (mas)", "comment"],
        [(o["reyle_nb_obj"], o["name_catalog"], o["reyle_cat"], f"{o['astrometry']['plx']:.2f}",
          (o["comment"] or "")[:90]) for o in only_reyle])
    L += ["## In Reylé (accepted) but Kirkpatrick's parallax puts it beyond 10 pc", ""]
    tab(["object", "Reylé plx", "Kirkpatrick plx", "Kirkpatrick ref"],
        [(o["name_catalog"], f"{o['astrometry']['plx']:.3f}", f"{l['plx']:.3f}", l["PlxPMRef"])
         for o, l in reyle_matched_far])
    L += ["## In Kirkpatrick (≤ 10 pc) but not in the Reylé census", "",
          "Candidates for `data/additions.yaml` after review: none are added automatically.", ""]
    tab(["Kirkpatrick name", "system", "parallax (mas)", "±", "ref", "spectral type", "inherited fields"],
        [(l["name"], l["system_name"], f"{l['plx']:.3f}", l["plx_err"] or "", l["PlxPMRef"], l["sptype"] or "",
          ",".join(l["inherited"]) or "-") for l in only_k])
    L += ["## Reylé candidates that Kirkpatrick lists", ""]
    tab(["object", "Reylé plx", "Kirkpatrick plx", "Kirkpatrick ≤ 10 pc?"],
        [(o["name_catalog"], f"{o['astrometry']['plx']:.2f}", f"{l['plx']:.2f}" if l["plx"] else "none",
          "yes" if l["plx"] and l["plx"] >= 100 else "no") for o, l in cand_in_k])
    L += ["## Distance disagreements", "",
          "Δ = Reylé − Kirkpatrick parallax. σ combines both quoted errors (blank errors count as 0).", ""]
    tab(["object", "Reylé plx", "ref", "Kirkpatrick plx", "ref", "Δ (mas)", "Δ/σ", "Δ %"],
        [(o["name_catalog"], f"{o['astrometry']['plx']:.3f}", o["astrometry"]["src"]["plx"].split(":", 1)[1],
          f"{l['plx']:.3f}", l["PlxPMRef"], f"{d:+.3f}", f"{abs(d) / e:.1f}" if e else "∞", f"{100 * r:.2f}")
         for o, l, d, e, r in sorted(dist_dis, key=lambda t: -t[4])])
    L += ["## Spectral-type disagreements", ""]
    tab(["object", "Reylé", "ref", "Kirkpatrick", "ref"],
        [(o["name_catalog"], o["sptype"]["value"], o["sptype"]["ref"] or "", l["sptype"], l["sptype_ref"] or "")
         for o, l in sp_dis])
    L += ["## Planet counts per system", "",
          "Reylé lists confirmed planets as of early 2023; Kirkpatrick's `#Planets` is per component. "
          "The app takes planets from the NASA Exoplanet Archive plus curated literature (see `planet_status.md`).", ""]
    tab(["system", "Reylé planets", "Kirkpatrick #Planets"],
        [(s["reyle_name"], rp, kp) for s, rp, kp in pl_dis])
    REPORT.write_text("\n".join(L), encoding="utf-8")
    return {"only_reyle": len(only_reyle), "only_k": len(only_k), "dist": len(dist_dis),
            "sp": len(sp_dis), "matched": len(matches), "far": len(reyle_matched_far)}
