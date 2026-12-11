"""Bake app/ + data/neighborhood.json into one self-contained dist/index.html.

  uv run python -m pipeline.build

The template app/index.html has three markers: <!--STYLE-->, <!--DATA--> and <!--SCRIPT-->.
Scripts in app/js/ are concatenated in file-name order into one module script (they share one
scope; only 00-*.js imports three.js). The build refuses output that would break the hosting
rules: other hosts than the allowed CDNs in src/href attributes, network APIs, browser dialogs.
"""
from __future__ import annotations

import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
APP = ROOT / "app"
DATA = ROOT / "data" / "neighborhood.json"
OUT = ROOT / "dist" / "index.html"
THUMB = "thumb.png"   # the artifact's gallery and link-preview image (app/thumb.png), published beside the page
ALLOWED_LOAD_HOSTS = ("cdnjs.cloudflare.com", "fonts.googleapis.com", "fonts.gstatic.com")
FORBIDDEN_JS = [r"\bfetch\s*\(", r"XMLHttpRequest", r"WebSocket", r"\balert\s*\(", r"\bconfirm\s*\(",
                r"\bprompt\s*\(", r"window\.open", r"\bdownload\s*=", r"sendBeacon", r"EventSource"]
MAX_BYTES = 16 * 1024 * 1024


class BuildError(RuntimeError):
    pass


def run() -> str:
    tpl = (APP / "index.html").read_text(encoding="utf-8")
    css = (APP / "style.css").read_text(encoding="utf-8")
    js_files = sorted((APP / "js").glob("*.js"))
    js = "\n".join(f"// ---- {p.name} ----\n{p.read_text(encoding='utf-8')}" for p in js_files)
    for pat in FORBIDDEN_JS:
        m = re.search(pat, js)
        if m:
            raise BuildError(f"forbidden API in app/js: {m.group(0)!r}")
    data = json.loads(DATA.read_text(encoding="utf-8"))
    blob = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    blob = blob.replace("<", "\\u003c").replace(">", "\\u003e").replace("&", "\\u0026")
    for marker in ("<!--STYLE-->", "<!--DATA-->", "<!--SCRIPT-->"):
        if tpl.count(marker) != 1:
            raise BuildError(f"template must contain {marker} exactly once")
    if "</script" in js.lower():
        raise BuildError("app/js must not contain a closing script tag")
    html = (tpl.replace("<!--STYLE-->", f"<style>\n{css}\n</style>")
               .replace("<!--DATA-->", f'<script id="neighborhood-data" type="application/json">{blob}</script>')
               .replace("<!--SCRIPT-->", f'<script type="module">\n{js}\n</script>'))
    # every src= / <link href= must be inline, data:, or an allowed CDN
    for m in re.finditer(r'<(script|link)\b[^>]*?\b(?:src|href)="([^"]+)"', html):
        url = m.group(2)
        if url.startswith("data:") or (url == THUMB and 'rel="artifact-thumbnail"' in m.group(0)):
            continue
        host = re.match(r"https://([^/]+)(?:/|$)", url)
        if not host or host.group(1) not in ALLOWED_LOAD_HOSTS:
            raise BuildError(f"disallowed resource: {url}")
    for m in re.finditer(r'"(https://[^"]+)"', re.search(r'<script type="importmap">(.*?)</script>', html, re.S).group(1)):
        if not m.group(1).startswith("https://cdnjs.cloudflare.com/ajax/libs/three.js/"):
            raise BuildError(f"import map entry not on cdnjs: {m.group(1)}")
    if not re.search(r'<meta name="claude:search" content="[^"]{40,600}">', html):
        raise BuildError("missing <meta name=\"claude:search\">")
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(html, encoding="utf-8")
    if THUMB in html:
        shutil.copyfile(APP / THUMB, OUT.parent / THUMB)
    n = OUT.stat().st_size
    if n > MAX_BYTES:
        raise BuildError(f"dist/index.html is {n} bytes (> 16 MiB)")
    return f"{OUT.relative_to(ROOT)} ({n / 1024:.0f} KB, {len(js_files)} scripts)"


if __name__ == "__main__":
    try:
        print(run())
    except BuildError as e:
        print("BUILD FAILED:", e, file=sys.stderr)
        sys.exit(1)
