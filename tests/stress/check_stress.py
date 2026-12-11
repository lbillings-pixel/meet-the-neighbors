"""Headless check of the stress build: runs the test sequence and prints the results.

  uv run --no-sync --with playwright==1.66.0 python tests/stress/check_stress.py [chromium|webkit]
"""
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

OUT = Path(__file__).parent / "out"
PAGE = (OUT / "index.html").resolve().as_uri()
engine = sys.argv[1] if len(sys.argv) > 1 else "chromium"
sys.stdout.reconfigure(encoding="utf-8")

with sync_playwright() as p:
    b = getattr(p, engine).launch()
    opts = {"viewport": {"width": 390, "height": 844}, "device_scale_factor": 3, "has_touch": True}
    if engine == "chromium":
        opts["is_mobile"] = True
    pg = b.new_page(**opts)
    errors = []
    pg.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
    pg.on("pageerror", lambda e: errors.append(str(e)))
    pg.goto(PAGE)
    pg.wait_for_function("window.__stress && window.__mtn", timeout=60000)
    state = "({labels: __mtn.state.filters.labels, t: __mtn.state.t, r: +__mtn.ctl.radius.toFixed(3)})"
    before = pg.evaluate(state)
    pg.click("#st-btn")
    pg.click("#st-run")
    pg.wait_for_function("window.__stress.last", timeout=180000, polling=1000)
    after = pg.evaluate(state)
    pg.screenshot(path=str(OUT / f"results-{engine}.png"))
    print(pg.inner_text("#st-out"))
    pg.click("#st-close")
    pg.wait_for_timeout(1500)
    f0 = pg.evaluate("__mtn.frames()")
    pg.wait_for_timeout(1500)
    f1 = pg.evaluate("__mtn.frames()")
    pg.screenshot(path=str(OUT / f"map-{engine}.png"))
    print("\nrestored:", before == after, before, after)
    print("quiet after test:", f0 == f1, f0, f1)
    print("console errors:", errors or "none")
    b.close()
