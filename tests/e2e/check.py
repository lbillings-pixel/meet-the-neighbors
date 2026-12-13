"""Headless check of dist/index.html.

- layouts at 390 / 720 / 1440 px, dark and light, with screenshots in tests/e2e/out/
- no console errors, no horizontal overflow, labels never overlap
- search finds names and catalog IDs; keyboard, touch, reduced motion, deep-link load
- the sky from another star and positions over time: open, read, drag, keyboard, play, jump, return
- the page also works inside a sandboxed iframe (as on claude.ai)
- labels never sit under an open panel or Key (hidden there, they would still count toward the cap)
- rings (multiple systems, and the dashed ring of uncertain objects) and lines to the plane are kept for
  named systems at the overview and come back up close, at every size; hovering brings them back; they
  fade in and out, at once with reduced motion, and the page stops drawing once a fade ends
- the Key never runs off the map or over the reset button
- on a phone, a pinch outside the map never zooms the whole page (the map could not undo it),
  while panels still scroll, the time slider still drags and a pinch on the map zooms the map
- every network request goes to an allowed host (cdnjs, Google Fonts)

  uv run --no-sync --with playwright==1.66.0 python tests/e2e/check.py
  (first time: uv run --no-sync --with playwright==1.66.0 python -m playwright install chromium)
"""
from __future__ import annotations

import base64
import functools
import http.server
import json
import math
import shutil
import sys
import tempfile
import threading
from pathlib import Path
from urllib.parse import urlparse

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent / "out"
ALLOWED = {"cdnjs.cloudflare.com", "fonts.googleapis.com", "fonts.gstatic.com"}
SIZES = [("phone", 390, 844), ("pane", 720, 900), ("desktop", 1440, 900)]
IGNORE = ("GL Driver Message", "glBlitFramebuffer")   # SwiftShader noise from taking screenshots

OVERLAPS_JS = """() => {
  const r = [...document.querySelectorAll('.lbl')].filter(e => e.style.display !== 'none').map(e => [e.textContent, e.getBoundingClientRect()]);
  const hit = (a, b) => a.left < b.right - 1 && a.right > b.left + 1 && a.top < b.bottom - 1 && a.bottom > b.top + 1;
  const out = [];
  for (let i = 0; i < r.length; i++) for (let j = i + 1; j < r.length; j++)
    if (hit(r[i][1], r[j][1])) out.push(r[i][0] + ' / ' + r[j][0]);
  // a label under an open panel or Key is hidden there, yet would still count toward the label cap
  for (const sel of ['#panel', '#legend']) {
    const el = document.querySelector(sel);
    if (!el || !el.offsetParent) continue;
    const b = el.getBoundingClientRect();
    for (const [t, a] of r) if (hit(a, b)) out.push(t + ' under ' + sel);
  }
  return out;
}"""
SEARCHES = {   # query -> system id expected first
    "alpha centauri": "alpha-centauri", "Gliese 581": "gj-581", "GJ 699": "barnards-star", "HD 10700": "tau-ceti",
    "HIP 70890": "alpha-centauri", "2MASS J14294291-6240465": "alpha-centauri", "WISE 0855": "wise-0855-0714",
    "5853498713190525696": "alpha-centauri", "luhman 16": "luhman-16", "proxima b": "alpha-centauri",
}


def serve(directory: Path):
    h = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(directory))
    h.log_message = lambda *a: None
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), h)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv, f"http://127.0.0.1:{srv.server_address[1]}/"


def watch(page, errs, requests):
    page.on("console", lambda m: errs.append(f"console.{m.type}: {m.text}")
            if m.type in ("error", "warning") and not any(s in m.text for s in IGNORE) else None)
    page.on("pageerror", lambda e: errs.append(f"pageerror: {e}"))
    page.on("request", lambda r: requests.add(r.url))


def ready(page_or_frame):
    page_or_frame.wait_for_function("window.__mtn !== undefined", timeout=30000)


def settle(p):
    """Wait until any fade of rings and lines has finished (p: a page or frame running the app)."""
    p.wait_for_function("window.__mtn.deco().settled", timeout=5000)


def shot(page, name):
    """A screenshot in tests/e2e/out/, once fades have finished in the app (on this page or in a frame of it)."""
    for f in page.frames:
        if f.evaluate("window.__mtn !== undefined && !window.__mtn.state.orrery"):   # the map does not draw under the Orrery
            settle(f)
    page.screenshot(path=str(OUT / name))


def deco(p):
    settle(p)
    return p.evaluate("__mtn.deco()")


def idle(p):
    """Whether the page stops drawing soon after the last change: no frame drawn in half a second, within 1.5 s."""
    for _ in range(3):
        f0 = p.evaluate("__mtn.frames()")
        p.wait_for_timeout(500)
        if p.evaluate("__mtn.frames()") == f0:
            return True
    return False


# an uncertain object (dashed ring) more than 16 px from any other point or label, well inside the map
UNCERTAIN_JS = """() => {
  const m = window.__mtn, s = document.querySelector('#stage').getBoundingClientRect();
  const labels = [...document.querySelectorAll('.lbl')].filter(e => e.style.display !== 'none').map(e => e.getBoundingClientRect());
  const pts = m.nodes.filter(n => n.drawn).map(n => [n, m.screenOf(n.o.id)]).filter(([, p]) => p);
  const room = (n, p) => Math.min(...pts.filter(([k]) => k !== n).map(([, q]) => Math.hypot(q.x - p.x, q.y - p.y)),
    ...labels.map(r => Math.hypot(Math.max(r.left - p.x, 0, p.x - r.right), Math.max(r.top - p.y, 0, p.y - r.bottom))));
  const ok = pts.filter(([n, p]) => (m.aFlags[n.i] & 2) && p.x > s.left + 40 && p.x < s.right - 40 && p.y > s.top + 40 && p.y < s.bottom - 40)
    .map(([n, p]) => ({ id: n.o.id, x: p.x, y: p.y, room: room(n, p) })).filter(o => o.room > 16).sort((a, b) => b.room - a.room);
  return ok[0] || null;
}"""

# device pixels of the dashed-ring color (--cand) 4-9 CSS px from the middle of a screenshot clip (its ring, not its dot)
RING_JS = """async ([b64, dpr]) => {
  const e = document.createElement('i'); e.style.color = 'var(--cand)'; document.body.append(e);
  const [r, g, b] = getComputedStyle(e).color.match(/[0-9.]+/g).map(Number); e.remove();
  const img = new Image(); img.src = 'data:image/png;base64,' + b64; await img.decode();
  const c = document.createElement('canvas'); c.width = img.width; c.height = img.height;
  const x = c.getContext('2d'); x.drawImage(img, 0, 0);
  const d = x.getImageData(0, 0, c.width, c.height).data; let n = 0;
  for (let y = 0; y < c.height; y++) for (let k = 0; k < c.width; k++) {
    const rr = Math.hypot(k + 0.5 - c.width / 2, y + 0.5 - c.height / 2) / dpr, i = (y * c.width + k) * 4;
    if (rr >= 4 && rr <= 9 && Math.abs(d[i] - r) + Math.abs(d[i + 1] - g) + Math.abs(d[i + 2] - b) < 60) n++;
  }
  return n;
}"""


def ring_pixels(page, at):
    png = page.screenshot(clip={"x": at["x"] - 14, "y": at["y"] - 14, "width": 28, "height": 28})
    return page.evaluate(RING_JS, [base64.b64encode(png).decode(), page.evaluate("devicePixelRatio")])


# click a checkbox that is off; then the most systems seen mid-fade in any frame over the next second
# (-1: the box was already on, or the page does not report fades)
FADE_JS = """async sel => {
  const el = document.querySelector(sel); if (el.checked || typeof __mtn.deco().fading !== 'number') return -1;
  let most = 0; const t0 = performance.now(); el.click();
  await new Promise(done => (function rec() { most = Math.max(most, __mtn.deco().fading); performance.now() - t0 < 1000 ? requestAnimationFrame(rec) : done(); })());
  return most;
}"""

KEY_FIT_JS = """() => {
  const k = document.querySelector('#legend').getBoundingClientRect(), s = document.querySelector('#stage').getBoundingClientRect(), b = document.querySelector('#legend-body');
  return { top: Math.round(k.top - s.top), bottom: Math.round(s.bottom - k.bottom), open: !b.hidden, scrolls: b.scrollHeight > b.clientHeight + 1,
           fits: k.top >= s.top + 48 && k.bottom <= s.bottom };
}"""


def touch(cdp, kind, pts):
    cdp.send("Input.dispatchTouchEvent", {"type": kind, "touchPoints": [{"x": x, "y": y, "id": i} for i, (x, y) in enumerate(pts)]})


def two_finger(page, cdp, a, b, amount):
    """Two fingers from a and b, moving apart (amount > 0, px) or together (< 0) along the line between them."""
    (ax, ay), (bx, by) = a, b
    n = max(1e-6, ((bx - ax) ** 2 + (by - ay) ** 2) ** 0.5)
    ux, uy = (bx - ax) / n, (by - ay) / n
    touch(cdp, "touchStart", [a, b])
    for k in range(1, 13):
        d = amount * k / 24
        touch(cdp, "touchMove", [(ax - ux * d, ay - uy * d), (bx + ux * d, by + uy * d)])
    touch(cdp, "touchEnd", [])
    page.wait_for_timeout(400)


def page_pinch(page, cdp, x, y):
    """A spread that would zoom the whole page: two fingers start 40 px apart around (x, y); one stays, the other
    moves toward the far side of the screen, ending about 200 px away. (A smaller one, 24 px apart ending 114 px
    apart, did not zoom even 1.1.1's page in Chromium, so a check using it could never fail.)"""
    w = page.viewport_size["width"]
    s = 1 if x <= w / 2 else -1
    a, b = (x - 20 * s, y), (x + 20 * s, y)
    travel = min(200, w - 10 - b[0] if s > 0 else b[0] - 10)
    touch(cdp, "touchStart", [a, b])
    for k in range(1, 13):
        touch(cdp, "touchMove", [a, (b[0] + s * travel * k / 12, y)])
    touch(cdp, "touchEnd", [])
    page.wait_for_timeout(400)


def center(frame, sel):
    return frame.evaluate("s => { const r = document.querySelector(s).getBoundingClientRect(); "
                          "return [r.left + r.width / 2, r.top + r.height / 2]; }", sel)


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    site = Path(tempfile.mkdtemp())
    shutil.copy(ROOT / "dist" / "index.html", site / "index.html")
    (site / "wrap.html").write_text('<!DOCTYPE html><title>wrap</title><iframe id="f" sandbox="allow-scripts" '
                                    'src="index.html" style="width:720px;height:860px;border:0"></iframe>', encoding="utf-8")
    (site / "wrap-phone.html").write_text('<!DOCTYPE html><meta name="viewport" content="width=device-width, initial-scale=1">'
                                          '<title>wrap</title><body style="margin:0"><iframe id="f" sandbox="allow-scripts" '
                                          'src="index.html" style="width:100vw;height:100vh;border:0;display:block"></iframe>',
                                          encoding="utf-8")
    srv, base = serve(site)
    url = base + "index.html"
    problems, requests = [], set()

    def check_labels(page, tag):
        ov = page.evaluate(OVERLAPS_JS)
        if ov:
            problems.append(f"{tag}: overlapping labels: {ov[:4]}")

    def touch_checks(ctx, page, tag):
        """Phone: a pinch outside the map must not zoom the whole page; panels still scroll, the time
        slider still drags and a pinch on the map still zooms the map."""
        cdp = ctx.new_cdp_session(page)
        page.evaluate("__mtn.setTime(0); document.querySelector('#panel-close').click()")
        page.wait_for_timeout(300)
        spots = [("title", "h1"), ("footer", ".foot"), ("Overview button", "#reset"), ("Key button", "#legend-toggle"),
                 ("open card", "#panel-body")]
        for what, sel in spots:
            if what == "open card":   # last, so that the sheet does not cover the buttons
                page.evaluate("location.hash = 'alpha-centauri'"); page.wait_for_timeout(2600)
            page_pinch(page, cdp, *center(page, sel))
            s = page.evaluate("visualViewport.scale")
            if abs(s - 1) > 1e-3:
                problems.append(f"{tag}: a pinch on the {what} zoomed the whole page ({s:.2f}x)")
                return
        page.click("#btn-about"); page.wait_for_timeout(300)
        x, y = center(page, "#panel-body")
        top0 = page.evaluate("document.querySelector('#panel-body').scrollTop")
        touch(cdp, "touchStart", [(x, y + 60)])
        for k in range(1, 11):
            touch(cdp, "touchMove", [(x, y + 60 - 16 * k)])
        touch(cdp, "touchEnd", []); page.wait_for_timeout(400)
        if page.evaluate("document.querySelector('#panel-body').scrollTop") <= top0:
            problems.append(f"{tag}: a panel no longer scrolls by touch")
        page.click("#btn-time"); page.wait_for_timeout(300)
        bx = page.locator("#t-range").bounding_box()
        x0, y0 = bx["x"] + bx["width"] / 2, bx["y"] + bx["height"] / 2   # the thumb sits mid-track at 0
        v0 = page.evaluate("+document.querySelector('#t-range').value")
        touch(cdp, "touchStart", [(x0, y0)])
        for k in range(1, 11):
            touch(cdp, "touchMove", [(x0 + 8 * k, y0)])
        touch(cdp, "touchEnd", []); page.wait_for_timeout(300)
        if page.evaluate("+document.querySelector('#t-range').value") == v0:
            problems.append(f"{tag}: the time slider no longer drags by touch")
        page.evaluate("__mtn.setTime(0)")
        page.click("#panel-close"); page.wait_for_timeout(300)
        r0 = page.evaluate("__mtn.ctl.radius")
        x, y = center(page, "#sky")
        two_finger(page, cdp, (x - 30, y), (x + 30, y), 120)
        if not page.evaluate("__mtn.ctl.radius") < r0 * 0.8:
            problems.append(f"{tag}: a pinch on the map did not zoom the map")

    def shell_checks(page, tag, w, dc0):
        """The 10-20 pc layer: on, Overview frames 20 pc, a card, a tap; off again leaves the 10 pc map as it was."""
        page.click("[data-panel=filters]"); page.wait_for_timeout(300)
        page.check("input[data-f=shell20]"); page.wait_for_timeout(2700)
        page.click("#panel-close"); settle(page)
        st = page.evaluate("({ on: __mtn.shell.on(), shown: __mtn.shell.shown(), r: __mtn.ctl.radius, home: __mtn.shell.home(), fit: __mtn.fitRadius() })")
        if not (st["on"] and st["shown"] > 2000 and abs(st["r"] - st["home"]) < 0.05 and st["home"] > 1.8 * st["fit"]):
            problems.append(f"{tag}: 10-20 pc layer: not on, or Overview does not frame 20 pc ({st})")
        shot(page, f"{tag}-s1-shell-overview.png")
        check_labels(page, tag + " shell overview")
        sw = page.evaluate("document.documentElement.scrollWidth")
        if sw > w + 1:
            problems.append(f"{tag}: shell: horizontal overflow {sw}px")
        if not idle(page):
            problems.append(f"{tag}: shell overview: the page keeps drawing with nothing changing")
        page.evaluate("location.hash = 'arcturus'"); page.wait_for_timeout(2700)
        body = page.inner_text("#panel-body") if page.is_visible("#panel") else ""
        if "Arcturus" not in body or "10–20 pc layer" not in body or "Kirkpatrick" not in body or not page.query_selector("#panel-body [data-sky-from]"):
            problems.append(f"{tag}: shell: the Arcturus card is missing, unlabeled or does not offer the sky view")
        shot(page, f"{tag}-s2-arcturus.png")
        check_labels(page, tag + " shell arcturus")
        # the sky from a star of the layer: opens on the Sun, Arcturus itself not drawn, every star placed
        if page.query_selector("#panel-body [data-sky-from]"):
            page.click("#panel-body [data-sky-from]"); page.wait_for_timeout(1500)
            sk = page.evaluate("""(() => { const e = __mtn.skyEntries();
                return { sky: __mtn.state.sky, n: e.length, bad: e.filter(x => !isFinite(x.mag) || !isFinite(x.dir.x)).length,
                         self: e.filter(x => x.name === 'Arcturus').length, muphrid: (e.find(x => x.name === 'Muphrid') || {}).mag }; })()""")
            sun = page.evaluate("__mtn.skyScreenOf('Sun')")
            box = page.locator("#sky").bounding_box()
            card = page.evaluate("document.querySelector('#skycard').textContent")   # the layer note is under "More about this sky"
            if sk["sky"] != "arcturus" or sk["bad"] or sk["self"] or sk["n"] < 8000 or not (sk["muphrid"] is not None and sk["muphrid"] < -2) \
                    or not sun or abs(sun["x"] - (box["x"] + box["width"] / 2)) > 3 or "10–20 pc layer" not in card:
                problems.append(f"{tag}: shell: the sky from Arcturus is wrong ({sk}, Sun at {sun}, card {card[:80]!r})")
            shot(page, f"{tag}-s3-sky-arcturus.png")
            check_labels(page, tag + " shell sky arcturus")
            page.focus("#sky"); page.keyboard.press("Escape"); page.wait_for_timeout(1500)
            if page.evaluate("__mtn.state.sky") is not None or page.evaluate("__mtn.state.selected") != "arcturus":
                problems.append(f"{tag}: shell: Escape did not return from the sky to the Arcturus card")
        page.evaluate("location.hash = 'sky-upm-j1051-5052'"); page.wait_for_timeout(800)
        if page.evaluate("__mtn.state.sky") is not None:
            problems.append(f"{tag}: shell: the sky opened from UPM J1051-5052, beyond the star list's 20.5 pc")
        # a Gaia DR4 disagreement is told under Sources (collapsed), not on the card's face
        page.evaluate("location.hash = 'hd-10307-ab'"); page.wait_for_timeout(1500)
        face = page.inner_text("#panel-body") if page.is_visible("#panel") else ""
        full = page.evaluate("document.querySelector('#panel-body').textContent")
        if "Gaia DR4 disagrees on the parallax" in face or full.count("Gaia DR4 disagrees on the parallax") != 2 or "85.625" not in full:
            problems.append(f"{tag}: shell: the HD 10307 AB card does not tell the DR4 disagreement under Sources")
        page.evaluate("location.hash = 'arcturus'"); page.wait_for_timeout(2700)   # the state the checks below expect
        # a tap on a shell point selects its system (a point clear of the panel and of any 10 pc star)
        pt = page.evaluate("""(() => { const H = innerHeight, panel = document.querySelector('#panel').getBoundingClientRect();
            for (const s of __mtn.shell.systems) { if (s.id === 'arcturus') continue;
              const p = __mtn.shell.pointScreen(s.primary); if (!p || p.y < 120 || p.y > H - 80 || p.x < 20 || p.x > innerWidth - 20) continue;
              if (p.x > panel.left - 20 && p.x < panel.right + 20 && p.y > panel.top - 20 && p.y < panel.bottom + 20) continue;
              if (document.elementFromPoint(p.x, p.y) !== document.querySelector('#sky')) continue;   // not under a name
              const r = canvas_rect(); const hit = __mtn.nodeAt(p.x - r.left, p.y - r.top); if (hit && hit.shell && hit.s.id === s.id) return { id: s.id, ...p }; }
            return null;
            function canvas_rect() { return document.querySelector('#sky').getBoundingClientRect(); } })()""")
        if not pt:
            problems.append(f"{tag}: shell: no shell point clear of the others to tap")
        else:
            page.mouse.click(pt["x"], pt["y"]); page.wait_for_timeout(2700)
            if page.evaluate("__mtn.state.selected") != pt["id"]:
                problems.append(f"{tag}: shell: tapping {pt['id']} did not select it ({page.evaluate('__mtn.state.selected')})")
        page.evaluate("location.hash = ''"); page.click("#panel-close")
        page.click("[data-panel=filters]"); page.wait_for_timeout(300)
        page.uncheck("input[data-f=shell20]"); page.wait_for_timeout(2700)
        page.click("#panel-close"); settle(page)
        dc = deco(page)
        if page.evaluate("__mtn.shell.on()") or abs(page.evaluate("__mtn.ctl.radius - __mtn.fitRadius()")) > 0.05 \
                or (dc["named"], dc["decorated"], dc["near"]) != (dc0["named"], dc0["decorated"], dc0["near"]):
            problems.append(f"{tag}: turning the 10-20 pc layer off did not restore the 10 pc Overview ({dc} vs {dc0})")

    def sky_and_time(page, tag, name, scheme):
        # the sky from another star: deep link, facts, labels, look-around, back to the card
        page.evaluate("location.hash = 'sky-alpha-centauri'")
        page.wait_for_timeout(1200)
        if not page.evaluate("__mtn.state.sky === 'alpha-centauri'"):
            problems.append(f"{tag}: #sky-alpha-centauri did not open the sky view")
            return
        card = page.inner_text("#skycard")
        if "Cassiopeia" not in card or "α Centauri" not in card:
            problems.append(f"{tag}: sky card text unexpected: {card[:120]!r}")
        shot(page, f"{tag}-13-sky-alpha-centauri.png")
        check_labels(page, tag + " sky")
        sw = page.evaluate("document.documentElement.scrollWidth")
        if sw > page.viewport_size["width"] + 1:
            problems.append(f"{tag}: horizontal overflow in the sky view")
        sun = page.evaluate("__mtn.skyScreenOf('Sun')")
        box = page.locator("#sky").bounding_box()
        if not sun or abs(sun["x"] - (box["x"] + box["width"] / 2)) > 3 or abs(sun["y"] - (box["y"] + box["height"] / 2)) > 3:
            problems.append(f"{tag}: the sky view does not open looking at the Sun ({sun})")
        if name != "phone":
            # dragging moves the sky with the pointer
            cx, cy = box["x"] + box["width"] / 2, box["y"] + box["height"] / 2
            page.mouse.move(cx, cy); page.mouse.down(); page.mouse.move(cx + 80, cy + 40, steps=6)
            page.wait_for_timeout(150); page.mouse.up()   # a pause before release: no fling
            page.wait_for_timeout(200)
            s2 = page.evaluate("__mtn.skyScreenOf('Sun')")
            if not s2 or abs(s2["x"] - sun["x"] - 80) > 12 or abs(s2["y"] - sun["y"] - 40) > 12:
                problems.append(f"{tag}: sky drag does not follow the pointer ({sun} -> {s2})")
            page.focus("#sky"); page.keyboard.press("0"); page.wait_for_timeout(200)
            s3 = page.evaluate("__mtn.skyScreenOf('Sun')")
            if not s3 or abs(s3["x"] - sun["x"]) > 3:
                problems.append(f"{tag}: '0' in the sky view does not look back at the Sun")
        if scheme == "dark":
            page.evaluate("document.querySelector('.skymore').open = true")
            page.check("input[data-sky=earth]"); page.wait_for_timeout(300)
            shot(page, f"{tag}-14-sky-earth-figures.png")
            check_labels(page, tag + " sky with Earth figures")
            page.uncheck("input[data-sky=earth]")
            page.evaluate("__mtn.enterSky('sirius')"); page.wait_for_timeout(600)
            if "Sirius" not in page.inner_text("#skycard"):
                problems.append(f"{tag}: moving the observer to Sirius failed")
            shot(page, f"{tag}-15-sky-sirius.png")
        page.focus("#sky"); page.keyboard.press("Escape"); page.wait_for_timeout(1500)
        if page.evaluate("__mtn.state.sky") is not None or not page.is_visible("#panel"):
            problems.append(f"{tag}: Escape did not return from the sky to the system card")
        # positions over time
        page.click("#btn-time"); page.wait_for_timeout(400)
        page.evaluate("(() => { const r = document.querySelector('#t-range'); r.value = 27.8; r.dispatchEvent(new Event('input', {bubbles: true})); })()")
        page.wait_for_timeout(600)
        stats = page.inner_text("#t-stats")
        if "α Centauri" not in stats:
            problems.append(f"{tag}: at +27,800 years the nearest system is not α Centauri: {stats!r}")
        if not page.is_visible("#timechip"):
            problems.append(f"{tag}: time chip not shown away from now")
        shot(page, f"{tag}-16-time-27800.png")
        check_labels(page, tag + " time")
        sw = page.evaluate("document.documentElement.scrollWidth")
        if sw > page.viewport_size["width"] + 1:
            problems.append(f"{tag}: horizontal overflow in the time panel")
        if scheme == "dark":
            page.click("#t-play"); page.wait_for_timeout(700); page.click("#t-play")
            if not page.evaluate("__mtn.state.t > 27.8"):
                problems.append(f"{tag}: Play did not advance time")
            page.locator("[data-approach]").first.click()   # the camera moves, then the motion plays to the approach
            try:
                page.wait_for_function("Math.abs(__mtn.state.t - __mtn.D.systems.find(s => s.id === __mtn.state.selected)?.motion?.approach?.t) < 0.06", timeout=12000)
            except Exception:
                pass
            t, sel = page.evaluate("[__mtn.state.t, __mtn.state.selected]")
            want = page.evaluate("__mtn.D.systems.find(s => s.id === __mtn.state.selected)?.motion?.approach?.t")
            if want is None or abs(t - want) > 0.06:
                problems.append(f"{tag}: closest-approach button did not set the time ({t} vs {want})")
            shot(page, f"{tag}-17-time-approach.png")
        page.click("#timechip-now"); page.wait_for_timeout(300)
        if page.evaluate("__mtn.state.t") != 0 or page.is_visible("#timechip"):
            problems.append(f"{tag}: 'Now' did not return to the present")
        if not idle(page):
            problems.append(f"{tag}: the page kept drawing after Play and Now")
        if scheme == "dark":
            # the card's closest-approach line and the tour's sky button
            page.evaluate("location.hash = 'barnards-star'"); page.wait_for_timeout(2600)
            pos = "__mtn.nodes.find(n => n.s.id === 'barnards-star').pos.toArray()"
            p0 = page.evaluate(pos)
            page.click(".actions [data-time-to]")   # the card's Closest pass button
            ts = []
            for _ in range(16):
                page.wait_for_timeout(400); ts.append(page.evaluate("__mtn.state.t"))
            if not any(0.3 < x < 9.4 for x in ts) or abs(ts[-1] - 9.7) > 0.5:   # it plays, from now to the approach
                problems.append(f"{tag}: Barnard's Star 'Closest pass' did not play the motion to its approach: {ts}")
            if math.dist(p0, page.evaluate(pos)) < 0.5:
                problems.append(f"{tag}: Barnard's Star did not move on the map")
            if page.inner_text(".actions [data-time-to] b") != "Back to now" or not page.is_visible("#timechip-now"):
                problems.append(f"{tag}: after 'Closest pass', no 'Back to now' on the button and the banner")
            shot(page, f"{tag}-18-closest-pass.png")
            page.click(".actions [data-time-to]"); page.wait_for_timeout(300)
            if page.evaluate("__mtn.state.t") != 0 or page.inner_text(".actions [data-time-to] b") != "Closest pass":
                problems.append(f"{tag}: the card's 'Back to now' did not return to the present")
            # the tour: its buttons open the sky and the Orrery and come back to the same stop
            page.click("#btn-tour"); page.wait_for_timeout(600)
            page.click("#panel-body [data-sky-from]"); page.wait_for_timeout(800)
            if page.evaluate("__mtn.state.sky") != "alpha-centauri" or page.inner_text("#sky-back") != "Back to the tour":
                problems.append(f"{tag}: tour stop 1 'See its sky' failed")
            page.click("#sky-back"); page.wait_for_timeout(600)
            if page.evaluate("[__mtn.state.panel, location.hash]") != ["tour", "#tour"] or "1 of" not in page.inner_text("#panel-body .tour-step"):
                problems.append(f"{tag}: leaving the sky did not return to tour stop 1")
            page.click("#panel-body [data-orrery]"); page.wait_for_timeout(800)
            if page.evaluate("__mtn.state.orrery") != "alpha-centauri":
                problems.append(f"{tag}: tour stop 1 'Orrery' failed")
            page.keyboard.press("Escape"); page.wait_for_timeout(600)
            if page.evaluate("[__mtn.state.panel, __mtn.state.orrery]") != ["tour", None] or "1 of" not in page.inner_text("#panel-body .tour-step"):
                problems.append(f"{tag}: Escape from the Orrery did not return to tour stop 1")
            page.click("#t-next"); page.wait_for_timeout(2600)
            page.click("#panel-body [data-time-to]")
            try:
                page.wait_for_function("__mtn.state.t > 9.6", timeout=12000)
            except Exception:
                problems.append(f"{tag}: tour stop 2 'Closest pass' did not reach the approach")
            page.click("#t-next"); page.wait_for_timeout(400)
            if page.evaluate("__mtn.state.t") != 0 or page.is_visible("#timechip"):
                problems.append(f"{tag}: the next tour stop did not return to the present")
            page.click("#panel-close"); page.wait_for_timeout(300)
        page.evaluate("location.hash = ''")

    def orrery_checks(page, tag, name, scheme):
        # the Orrery: from a card, stars (alpha Cen: a catalog orbit, and Proxima's paper orbit told but not drawn),
        # one star's planets, picking on the canvas, Escape back up, and the map paused underneath
        page.evaluate("location.hash = 'alpha-centauri'"); page.wait_for_timeout(2600)
        if not page.query_selector("#panel-body [data-orrery]"):
            problems.append(f"{tag}: alpha Cen card has no Orrery button"); return
        page.click("#panel-body [data-orrery]"); page.wait_for_timeout(900)
        st = page.evaluate("[__mtn.state.orrery, location.hash, __mtn.orr.level, __mtn.orr.playing]")
        if st != ["alpha-centauri", "#orrery-alpha-centauri", "stars", True]:
            problems.append(f"{tag}: Orrery did not open on alpha Cen's stars, playing: {st}")
        if not idle(page):
            problems.append(f"{tag}: the 3D map kept drawing under the Orrery")
        if page.evaluate("document.documentElement.scrollWidth") > page.viewport_size["width"] + 1:
            problems.append(f"{tag}: horizontal overflow in the Orrery")
        shot(page, f"{tag}-16-orrery-stars.png")
        if scheme == "light":
            page.keyboard.press("Escape"); page.wait_for_timeout(400)
            return
        page.click("#orr-play"); page.wait_for_timeout(100)   # pause, so the canvas can be clicked on a body
        page.click("[data-orr-star=toliman]"); page.wait_for_timeout(900)
        txt = page.inner_text("#orr-sel")
        if "79.8 years" not in txt or "Akeson" not in txt or "grade 2" not in txt:
            problems.append(f"{tag}: Toliman's orbit details unexpected: {txt[:200]!r}")
        shot(page, f"{tag}-17-orrery-toliman.png")
        page.click("[data-orr-clear]"); page.click("[data-orr-star=proxima-centauri]"); page.wait_for_timeout(700)
        txt = page.inner_text("#orr-sel")
        if "Kervella" not in txt or "Not drawn" not in txt:
            problems.append(f"{tag}: Proxima's orbit (told, not drawn) missing: {txt[:200]!r}")
        page.click("[data-orr-host=proxima-centauri]"); page.wait_for_timeout(700)
        if page.evaluate("[__mtn.orr.level, location.hash]") != ["planets", "#orrery-alpha-centauri/proxima-centauri"]:
            problems.append(f"{tag}: 'Its planets' did not open Proxima's planets")
        page.click("#orr-play") if page.evaluate("__mtn.orr.playing") else None
        b = page.evaluate("""(() => { const r = document.querySelector('#orr-canvas').getBoundingClientRect();
            const b = __mtn.orr.bodies.find(x => x.kind === 'planet'); return b && { id: b.id, x: r.left + b.x, y: r.top + b.y }; })()""")
        if not b:
            problems.append(f"{tag}: no planet drawn for Proxima")
        else:
            (page.touchscreen.tap if name == "phone" else page.mouse.click)(b["x"], b["y"]); page.wait_for_timeout(400)
            if page.evaluate("(__mtn.orr.sel || {}).id") != b["id"]:
                problems.append(f"{tag}: {'tap' if name == 'phone' else 'click'} on a planet in the Orrery did not select it")
            elif "M⊕" not in page.inner_text("#orr-sel"):
                problems.append(f"{tag}: planet details lack a mass")
        shot(page, f"{tag}-18-orrery-proxima-planets.png")
        page.keyboard.press("Escape"); page.wait_for_timeout(400)
        if page.evaluate("__mtn.orr.level") != "stars":
            problems.append(f"{tag}: Escape did not go from the planets up to the stars")
        page.keyboard.press("Escape"); page.wait_for_timeout(600)
        if page.evaluate("[__mtn.state.orrery, __mtn.orr.raf]") != [None, 0] or "α Centauri" not in page.inner_text("#panel-body"):
            problems.append(f"{tag}: Escape did not close the Orrery back to alpha Cen's card, or its animation kept running")
        # the layer: 55 Cnc's planets (a measured radius, a density), and an imaged planet with no period (GJ 504 b)
        page.evaluate("location.hash = 'orrery-copernicus/rho-1-cancri-a'"); page.wait_for_timeout(900)
        e = page.evaluate("__mtn.D.shell.planets.find(p => p.name === '55 Cnc e').id")
        page.click(f"[data-orr-planet='{e}']"); page.wait_for_timeout(300)
        txt = page.inner_text("#orr-sel")
        if "radius" not in txt or "density" not in txt:
            problems.append(f"{tag}: 55 Cnc e lacks its measured radius or density: {txt[:200]!r}")
        shot(page, f"{tag}-19-orrery-55cnc.png")
        page.evaluate("location.hash = 'orrery-e-vir/e-vir-aa'"); page.wait_for_timeout(900)
        page.click("[data-orr-planet]"); page.wait_for_timeout(300)
        if "separation 43.5 au" not in page.inner_text("#orr-sel") or "No orbital period" not in page.inner_text("#orr-sel"):
            problems.append(f"{tag}: GJ 504 b should show a separation, not an orbit")
        # the page's own orbit arithmetic against the pipeline's (which matched the catalog's ephemerides)
        worst = page.evaluate("""Math.max(...__mtn.D.orbits.filter(o => o.drawn).map(o => {
            const [e, n] = __mtn.binaryOffset(o, o.chk[0]); return Math.hypot(e - o.chk[1], n - o.chk[2]) / o.aAU; }))""")
        if not worst < 1e-4:
            problems.append(f"{tag}: the page's binary-orbit positions differ from the pipeline's (worst {worst})")
        # an eccentricity upper limit, an orbit size worked out from the period, a disputed planet's dotted orbit
        for hsh, pid, want in (("orrery-upm-j0726-3033", "toi-6716-b", "upper limit"), ("orrery-cd-45-5378", "gj-367-c", "from its period"),
                               ("orrery-tau-ceti", "tau-cet-f", "Disputed"), ("orrery-tau-ceti", "tau-cet-e", "Feng et al. 2017"),
                               ("orrery-alpha-centauri/rigil-kentaurus", "alpha-centauri-a-s1", "separation 2.00 au")):
            page.evaluate("location.hash = ''"); page.wait_for_timeout(300)   # a fresh Orrery each time, its planet list showing
            page.evaluate(f"location.hash = '{hsh}'"); page.wait_for_timeout(700)
            page.click(f"[data-orr-planet='{pid}']"); page.wait_for_timeout(300)
            if want not in page.inner_text("#orr-sel"):
                problems.append(f"{tag}: Orrery details for {pid} lack {want!r}")
        shot(page, f"{tag}-20-orrery-disputed.png")
        page.evaluate("location.hash = ''"); page.wait_for_timeout(400)
        if page.evaluate("__mtn.state.orrery") is not None:
            problems.append(f"{tag}: leaving the Orrery's hash did not close it")

    with sync_playwright() as pw:
        browser = pw.chromium.launch(args=["--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"])
        for scheme in ("dark", "light"):
            for name, w, h in SIZES:
                ctx = browser.new_context(viewport={"width": w, "height": h}, color_scheme=scheme,
                                          device_scale_factor=2 if name == "phone" else 1,
                                          is_mobile=name == "phone", has_touch=name == "phone")
                if scheme == "light":   # the page is dark whatever the device prefers; light is the visitor's choice, remembered
                    ctx.add_init_script("try { localStorage.setItem('mtn:mode', '\"light\"') } catch (e) {}")
                page = ctx.new_page()
                errs = []
                watch(page, errs, requests)
                page.goto(url, wait_until="networkidle")
                ready(page)
                page.wait_for_timeout(700)
                tag = f"{name}-{w}-{scheme}"
                mode = page.evaluate("""(() => ({ mode: document.documentElement.dataset.mode, dark: __mtn.state.dark,
                    bg: getComputedStyle(document.body).backgroundColor, label: document.querySelector('#theme').getAttribute('aria-label') }))()""")
                want = {"dark": ("dark", True, "rgb(7, 10, 18)", "Switch to light mode"), "light": ("light", False, "rgb(243, 244, 241)", "Switch to dark mode")}[scheme]
                if (mode["mode"], mode["dark"], mode["bg"], mode["label"]) != want:
                    problems.append(f"{tag}: wrong mode on load: {mode}")
                tb = page.locator("#theme").bounding_box()
                if not tb or tb["x"] < 0 or tb["x"] + tb["width"] > w + 0.5 or tb["width"] < 40 or tb["height"] < 40:
                    problems.append(f"{tag}: the light/dark switch is missing, too small or off screen: {tb}")
                shot(page, f"{tag}-0-overview.png")
                check_labels(page, tag + " overview")
                sw = page.evaluate("document.documentElement.scrollWidth")
                if sw > w + 1:
                    problems.append(f"{tag}: horizontal overflow {sw}px > {w}px")
                cr = page.evaluate("""(() => { const e = document.querySelector('.foot .credit'); if (!e || !e.offsetParent) return null;
                    const r = e.getBoundingClientRect(); return { t: e.innerText, l: r.left, r: r.right, b: r.bottom }; })()""")
                if not cr or "Lee Billings" not in cr["t"] or cr["l"] < 0 or cr["r"] > w + 0.5 or cr["b"] > h + 0.5:
                    problems.append(f"{tag}: the credit line is missing or off screen: {cr}")
                vs, lb = page.evaluate("[__mtn.viewScale(), __mtn.labelBudget()]")
                if name == "desktop" and (vs != 1 or lb != 42):
                    problems.append(f"{tag}: the desktop drawing changed (view scale {vs}, label budget {lb})")
                if name == "phone" and not (vs < 0.7 and lb <= 12):
                    problems.append(f"{tag}: phone view not scaled down (view scale {vs}, label budget {lb})")
                dc = deco(page)
                if not (0 < dc["decorated"] <= dc["named"] + 1 and not dc["near"]):
                    problems.append(f"{tag}: overview: rings and lines not limited to named systems ({dc})")
                if not idle(page):
                    problems.append(f"{tag}: overview: the page keeps drawing with nothing changing")
                u = page.evaluate(UNCERTAIN_JS)
                if not u:
                    problems.append(f"{tag}: overview: no uncertain object clear of the others, to check its ring")
                else:
                    if ring_pixels(page, u) > 2:
                        problems.append(f"{tag}: overview: an unnamed uncertain object kept its dashed ring ({u['id']})")
                    if name != "phone":   # hovering brings it back
                        page.mouse.move(u["x"], u["y"])
                        if not page.evaluate(f"__mtn.state.hover === {json.dumps(u['id'])}"):
                            problems.append(f"{tag}: could not hover {u['id']}")
                        settle(page)
                        if ring_pixels(page, u) < 8:
                            problems.append(f"{tag}: hovering {u['id']} did not bring back its dashed ring")
                        if not idle(page):
                            problems.append(f"{tag}: the page kept drawing after a hover")
                        page.mouse.move(2, 2)
                shell_checks(page, tag, w, dc)
                if name == "desktop" and scheme == "dark":   # a short window: the Key scrolls instead
                    page.set_viewport_size({"width": w, "height": 560}); page.wait_for_timeout(500)
                    k = page.evaluate(KEY_FIT_JS)
                    if not (k["open"] and k["fits"] and k["scrolls"]):
                        problems.append(f"{tag} at 1440x560: the Key runs off the map or over the reset button ({k})")
                    page.set_viewport_size({"width": w, "height": h}); page.wait_for_timeout(500)
                page.evaluate("location.hash = 'alpha-centauri'")
                page.wait_for_timeout(2600)
                shot(page, f"{tag}-1-alpha-centauri.png")
                check_labels(page, tag + " alpha-centauri")
                if not page.is_visible("#panel") or "α Centauri" not in page.inner_text("#panel-body"):
                    problems.append(f"{tag}: alpha-centauri card did not open")
                if not deco(page)["near"]:
                    problems.append(f"{tag}: up close, no unnamed system near the camera got its ring and line back")
                if scheme == "dark":
                    page.evaluate("document.querySelector('.orbit')?.scrollIntoView()")
                    page.wait_for_timeout(200)
                    shot(page, f"{tag}-2-card-orbits.png")
                    page.click("#panel-close")
                    page.fill("#q", "luhman")
                    page.wait_for_timeout(150)
                    shot(page, f"{tag}-3-search.png")
                    page.keyboard.press("Enter")
                    page.wait_for_timeout(2600)
                    shot(page, f"{tag}-4-luhman.png")
                    check_labels(page, tag + " luhman")
                    for sid in ("epsilon-eridani", "gj-876", "barnards-star"):
                        page.evaluate(f"location.hash = '{sid}'")
                        page.wait_for_timeout(2600)
                        page.evaluate("document.querySelector('.orbit')?.scrollIntoView()")
                        page.wait_for_timeout(200)
                        shot(page, f"{tag}-5-{sid}-orbits.png")
                    page.click("#btn-census")
                    page.wait_for_timeout(400)
                    shot(page, f"{tag}-6-census.png")
                    page.click("#btn-filters")
                    page.wait_for_timeout(300)
                    page.check("input[data-f=dr4]")
                    settle(page)
                    if page.evaluate(FADE_JS, "input[data-f=candidates]") <= 0:   # their rings and lines come in
                        problems.append(f"{tag}: rings and lines did not fade in for census candidates")
                    if not idle(page):
                        problems.append(f"{tag}: the page kept drawing after a fade")
                    shot(page, f"{tag}-7-filters.png")
                    page.click("#f-reset")
                    page.click("#btn-tour")
                    page.wait_for_timeout(2600)
                    shot(page, f"{tag}-8-tour1.png")
                    for i in range(4):
                        page.click("#t-next")
                        page.wait_for_timeout(2400)
                    shot(page, f"{tag}-9-tour5.png")
                    check_labels(page, tag + " tour5")
                    page.click("#t-next"); page.wait_for_timeout(2400)
                    page.click("#t-next"); page.wait_for_timeout(2400)
                    shot(page, f"{tag}-10-tour7.png")
                    # stop 8: the 10–20 pc layer, turned on; the button beside Overview shows it and turns it off again
                    page.click("#t-next"); page.wait_for_timeout(2400)
                    shot(page, f"{tag}-10b-tour8.png")
                    check_labels(page, tag + " tour8")
                    st8 = page.evaluate("""(() => ({ on: __mtn.state.filters.shell20, pressed: document.querySelector('#layer20').getAttribute('aria-pressed'),
                        step: document.querySelector('.tour-step').textContent, end: !!document.querySelector('#t-end') }))()""")
                    if st8 != {"on": True, "pressed": "true", "step": "Tour · 8 of 8", "end": True}:
                        problems.append(f"{tag}: tour stop 8 did not turn the 20 pc layer on: {st8}")
                    page.click("#t-end"); page.wait_for_timeout(300)
                    page.click("#layer20"); page.wait_for_timeout(1500)
                    if page.evaluate("[__mtn.state.filters.shell20, document.querySelector('#layer20').getAttribute('aria-pressed')]") != [False, "false"]:
                        problems.append(f"{tag}: the Out to 20 pc button did not turn the layer off")
                    page.click("#u-pc"); page.wait_for_timeout(300)
                    page.click("#btn-about"); page.wait_for_timeout(300)
                    shot(page, f"{tag}-11-about-pc.png")
                    about = page.inner_text("#panel-body")
                    for need in ("Made by Lee Billings", "Lee Billings, Meet the Neighbors", "CC BY-NC 3.0 IGO", "MIT License"):
                        if need not in about:
                            problems.append(f"{tag}: About panel lacks '{need}'")
                    page.evaluate("document.getElementById('license')?.scrollIntoView()")
                    page.wait_for_timeout(200)
                    shot(page, f"{tag}-11b-about-license.png")
                    page.click("#u-ly")
                    page.click("#panel-close")
                    page.wait_for_timeout(2600)
                    # pointer: drag-orbit and wheel
                    box = page.locator("#sky").bounding_box()
                    cx, cy = box["x"] + box["width"] / 2, box["y"] + box["height"] / 2
                    if name != "phone":
                        page.mouse.move(cx, cy); page.mouse.down(); page.mouse.move(cx + 120, cy + 40, steps=8); page.mouse.up()
                        page.mouse.wheel(0, -600); page.wait_for_timeout(500)
                        shot(page, f"{tag}-12-orbited.png")
                    # keyboard: arrows orbit, + zooms, 0 returns to the overview
                    page.focus("#sky")
                    t0, r0 = page.evaluate("[__mtn.ctl.theta, __mtn.ctl.radius]")
                    page.keyboard.press("ArrowLeft"); page.keyboard.press("+")
                    t1, r1 = page.evaluate("[__mtn.ctl.theta, __mtn.ctl.radius]")
                    if not (t1 != t0 and r1 < r0):
                        problems.append(f"{tag}: keyboard orbit/zoom had no effect")
                    page.keyboard.press("0"); page.wait_for_timeout(2600)
                    r2, fit = page.evaluate("[__mtn.ctl.radius, __mtn.fitRadius()]")
                    if abs(r2 - fit) > 0.05 * fit:
                        problems.append(f"{tag}: '0' did not return to the overview ({r2:.1f} vs {fit:.1f})")
                    # tap (touch) or click on a star opens its card
                    page.evaluate("__mtn.selectSystem('barnards-star', {fly: true})")
                    page.wait_for_timeout(2600)
                    page.click("#panel-close"); page.wait_for_timeout(300)
                    pos = page.evaluate("__mtn.screenOf('barnards-star')")
                    if pos:
                        (page.touchscreen.tap if name == "phone" else page.mouse.click)(pos["x"], pos["y"])
                        page.wait_for_timeout(500)
                        if "Barnard" not in (page.inner_text("#panel-body") if page.is_visible("#panel") else ""):
                            problems.append(f"{tag}: {'tap' if name == 'phone' else 'click'} on Barnard's Star did not open it")
                    else:
                        problems.append(f"{tag}: Barnard's Star not on screen after fly-to")
                    if name == "desktop":
                        for q, want in SEARCHES.items():
                            got = page.evaluate("q => (__mtn.search(q)[0] || {}).sys", q)
                            if got != want:
                                problems.append(f"search {q!r}: got {got!r}, want {want!r}")
                sky_and_time(page, tag, name, scheme)
                orrery_checks(page, tag, name, scheme)
                if name == "phone" and scheme == "dark":
                    touch_checks(ctx, page, tag)
                for e in errs:
                    problems.append(f"{tag}: {e}")
                ctx.close()

        # first load straight onto a deep link, with reduced motion (and a device that prefers light: the page is still dark)
        ctx = browser.new_context(viewport={"width": 720, "height": 900}, reduced_motion="reduce", color_scheme="light")
        page = ctx.new_page(); errs = []; watch(page, errs, requests)
        page.goto(url + "#barnards-star", wait_until="networkidle"); ready(page); page.wait_for_timeout(500)
        if page.evaluate("document.documentElement.dataset.mode") != "dark" or not page.evaluate("__mtn.state.dark"):
            problems.append("a device that prefers light: the page did not open dark")
        # the switch: light, then dark again; the choice is remembered on reload
        page.click("#theme"); page.wait_for_timeout(200)
        lt = page.evaluate("""(() => ({ mode: document.documentElement.dataset.mode, dark: __mtn.state.dark,
            bg: getComputedStyle(document.body).backgroundColor, label: document.querySelector('#theme').getAttribute('aria-label') }))()""")
        if lt != {"mode": "light", "dark": False, "bg": "rgb(243, 244, 241)", "label": "Switch to dark mode"}:
            problems.append(f"the light/dark switch did not go light: {lt}")
        shot(page, "mode-switched-light.png")
        page.reload(wait_until="networkidle"); ready(page); page.wait_for_timeout(500)
        if page.evaluate("document.documentElement.dataset.mode") != "light":
            problems.append("the light choice was not remembered on reload")
        page.click("#theme"); page.wait_for_timeout(200)
        if page.evaluate("document.documentElement.dataset.mode") != "dark" or not page.evaluate("__mtn.state.dark"):
            problems.append("the light/dark switch did not go back to dark")
        page.reload(wait_until="networkidle"); ready(page); page.wait_for_timeout(500)   # a fresh deep-link load, dark again
        if not page.is_visible("#panel") or "Barnard" not in page.inner_text("#panel-body"):
            problems.append("deep-link load #barnards-star: card not open")
        page.click(".actions [data-time-to]"); page.wait_for_timeout(300)   # with reduced motion: straight to the approach
        if abs(page.evaluate("__mtn.state.t") - 9.7) > 0.5:
            problems.append("reduced motion: 'Closest pass' did not go straight to the approach")
        page.click("#timechip-now"); page.wait_for_timeout(200)
        page.evaluate("__mtn.selectSystem('sirius', {fly: true})")
        if page.evaluate("__mtn.ctl.flight") is not None:
            problems.append("reduced motion: fly-to still animates")
        page.evaluate("location.hash = 'orrery-alpha-centauri'"); page.wait_for_timeout(600)
        if page.evaluate("[__mtn.state.orrery, __mtn.orr.playing]") != ["alpha-centauri", False]:
            problems.append("reduced motion: the Orrery should open paused")
        page.keyboard.press("Escape"); page.wait_for_timeout(300)
        page.click("#btn-filters"); page.wait_for_timeout(300)
        if page.evaluate(FADE_JS, "input[data-f=candidates]") != 0:
            problems.append("reduced motion: rings and lines faded instead of switching at once")
        page.click("#f-reset"); page.evaluate("__mtn.selectSystem('sirius', {fly: true})")
        shot(page, "reduced-motion-deeplink.png")
        problems += [f"reduced-motion: {e}" for e in errs]
        ctx.close()

        # a 240 Hz display (one virtual clock for frame times and performance.now): a frame's step is under the
        # 0.1 kyr that setTime rounds to, and Play must still advance (it stood still at 144 Hz and up before 1.4.1)
        ctx = browser.new_context(viewport={"width": 1280, "height": 800})
        ctx.add_init_script("""(() => { const raf = window.requestAnimationFrame.bind(window), real = performance.now.bind(performance); let v = null;
            performance.now = () => v ?? real();
            window.requestAnimationFrame = cb => raf(() => { v = (v ?? real()) + 1000 / 240; cb(v); }); })()""")
        page = ctx.new_page(); errs = []; watch(page, errs, requests)
        page.goto(url, wait_until="networkidle"); ready(page)
        page.click("#btn-time"); page.wait_for_timeout(400)
        page.click("#t-play"); page.wait_for_timeout(1500); page.click("#t-play")
        if not page.evaluate("__mtn.state.t > 0.5"):
            problems.append(f"240 Hz: Play did not advance time (t = {page.evaluate('__mtn.state.t')})")
        problems += [f"240 Hz: {e}" for e in errs]
        ctx.close()

        # inside a sandboxed iframe (scripts only; no same-origin, no popups, storage throws)
        ctx = browser.new_context(viewport={"width": 760, "height": 900})
        page = ctx.new_page(); errs = []; watch(page, errs, requests)
        page.goto(base + "wrap.html", wait_until="networkidle")
        frame = page.frame_locator("#f")
        fr = next(f for f in page.frames if f.url.endswith("index.html"))
        ready(fr)
        fr.evaluate("location.hash = 'alpha-centauri'"); page.wait_for_timeout(2600)
        if "α Centauri" not in frame.locator("#panel-body").inner_text():
            problems.append("sandboxed iframe: card did not open")
        frame.locator("#btn-filters").click(); frame.locator("input[data-f=dr4]").check(); page.wait_for_timeout(300)
        shot(page, "sandboxed-iframe.png")
        fr.evaluate("location.hash = 'sky-tau-ceti'"); page.wait_for_timeout(1200)
        if fr.evaluate("__mtn.state.sky") != "tau-ceti":
            problems.append("sandboxed iframe: sky view did not open")
        shot(page, "sandboxed-iframe-sky.png")
        problems += [f"sandboxed iframe: {e}" for e in errs]
        ctx.close()

        # phone-sized, inside a sandboxed frame: a pinch outside the map must not zoom the outer page
        ctx = browser.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2, is_mobile=True, has_touch=True)
        page = ctx.new_page(); errs = []; watch(page, errs, requests)
        page.goto(base + "wrap-phone.html", wait_until="networkidle"); fr = page.frames[1]; ready(fr)
        page.wait_for_timeout(500)
        cdp = ctx.new_cdp_session(page)
        for what, sel in (("title", "h1"), ("footer", ".foot"), ("Overview button", "#reset")):
            page_pinch(page, cdp, *center(fr, sel))   # the frame fills the page: its coordinates are the page's
            s = page.evaluate("visualViewport.scale")
            if abs(s - 1) > 1e-3:
                problems.append(f"sandboxed iframe (phone): a pinch on the {what} zoomed the page ({s:.2f}x)")
                break
        problems += [f"sandboxed iframe (phone): {e}" for e in errs]
        ctx.close()
        browser.close()
    srv.shutdown()

    bad = sorted(u for u in requests if not u.startswith("data:") and urlparse(u).hostname not in ALLOWED | {"127.0.0.1"})
    problems += [f"request to a non-allowed host: {u}" for u in bad]
    hosts = sorted({urlparse(u).hostname for u in requests if not u.startswith("data:")})
    (OUT / "requests.json").write_text(json.dumps(sorted(requests), indent=1), encoding="utf-8")
    print("hosts contacted:", hosts)
    print("screenshots:", len(list(OUT.glob("*.png"))))
    if problems:
        print("PROBLEMS:\n  " + "\n  ".join(problems))
        return 1
    print("OK: no console errors, no overflow, no overlapping labels, search/keyboard/touch/deep links/"
          "reduced motion/sandboxed iframe work, no disallowed requests")
    return 0


if __name__ == "__main__":
    sys.exit(main())
