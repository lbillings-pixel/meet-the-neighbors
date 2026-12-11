"""Download helpers. Every snapshot is written next to a `.meta.json` sidecar that records
where it came from (URL and/or ADQL), when, how many rows, and its SHA-256, so provenance
survives into data/neighborhood.json and a later run can tell how old each input is."""
from __future__ import annotations

import csv
import datetime as dt
import hashlib
import io
import json
import time
from pathlib import Path

import httpx

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw"
UA = {"User-Agent": "meet-the-neighbors-pipeline/0.1 (offline data build)"}

GAVO_TAP = "https://dc.zah.uni-heidelberg.de/tap/sync"
GAIA_TAP = "https://gea.esac.esa.int/tap-server/tap/sync"
EXO_TAP = "https://exoplanetarchive.ipac.caltech.edu/TAP/sync"

SYNC_ROW_CAP = 50_000  # Gaia archive sync limit, observed 2026-12-10


class FetchError(RuntimeError):
    pass


def _now() -> str:
    return dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat()


def write_snapshot(path: Path, text: str, *, source: str, url: str, query: str | None = None,
                   note: str | None = None) -> dict:
    path.parent.mkdir(parents=True, exist_ok=True)
    data = text.encode("utf-8")
    path.write_bytes(data)
    rows = max(0, text.count("\n") - 1) if path.suffix == ".csv" else None
    meta = {
        "source": source, "url": url, "query": query, "retrieved": _now(),
        "rows": rows, "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest(), "note": note,
    }
    path.with_suffix(path.suffix + ".meta.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")
    return meta


def read_meta(path: Path) -> dict:
    return json.loads(path.with_suffix(path.suffix + ".meta.json").read_text(encoding="utf-8"))


def _looks_like_error(text: str) -> str | None:
    head = text[:4000]
    if head.lstrip().startswith("<") and ("QUERY_STATUS" in head or "<html" in head.lower()):
        start = head.find('value="ERROR"')
        return head[start:start + 600] if start >= 0 else head[:600]
    return None


def tap_sync(endpoint: str, adql: str, *, timeout: float = 115, retries: int = 3,
             gaia_style: bool = True) -> str:
    """Run a synchronous TAP query and return CSV text. Raises FetchError on server errors
    (which TAP services return as a VOTable with HTTP 200 or 400)."""
    if endpoint == EXO_TAP:
        params = {"query": adql, "format": "csv"}
    else:
        params = {"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": adql}
    last = None
    for attempt in range(1, retries + 1):
        try:
            r = httpx.post(endpoint, data=params, headers=UA, timeout=timeout)
            err = _looks_like_error(r.text)
            if err is None and r.status_code == 200:
                return r.text
            last = f"HTTP {r.status_code}: {err or r.text[:300]}"
            if any(s in (err or "") for s in ("Unknown column", "Cannot parse", "invalid identifier", "unresolved identifier")):
                break  # a query bug: retrying won't help
        except httpx.HTTPError as e:  # timeouts, resets
            last = repr(e)
        time.sleep(3 * attempt)
    raise FetchError(f"TAP query failed after {retries} tries: {last}\nADQL: {adql[:400]}")


def http_get(url: str, *, timeout: float = 120) -> str:
    r = httpx.get(url, headers=UA, timeout=timeout, follow_redirects=True)
    if r.status_code != 200:
        raise FetchError(f"GET {url} -> HTTP {r.status_code}")
    return r.text


def parse_csv(text: str) -> list[dict]:
    return list(csv.DictReader(io.StringIO(text.lstrip("﻿"))))


def load_csv(path: Path) -> list[dict]:
    return parse_csv(path.read_text(encoding="utf-8"))
