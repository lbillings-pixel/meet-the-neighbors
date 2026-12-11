// ---------- the Orrery: one system's stars and planets, flat and animated, on its own canvas over the map ----------
// Two levels. Stars: as seen from Earth (north up, east left), each at its measured position relative to the
// primary, and where the Sixth Orbit Catalog (or a paper) gives an orbit that passes the pipeline's checks
// (pipeline/binaries.py), moving on it: those positions are real for the date shown. Planets: one star's
// planets seen face-on, each orbit drawn from its size and eccentricity, turned by its argument of periastron;
// where each planet is along its orbit is illustrative. Nothing here touches the 3D map's per-frame work.
const ORBITS = D.orbits || [];
const DEG = Math.PI / 180;
const YEAR_NOW = 2000 + (Date.now() - Date.UTC(2000, 0, 1, 12)) / (365.25 * 864e5);
const ORB_GRADE = { 1: 'definitive', 2: 'good', 3: 'reliable', 4: 'preliminary' };
const orrEl = $('#orrery'), orrCv = $('#orr-canvas'), orrCard = $('#orr-card'), orrCtx = orrCv.getContext('2d');
const orr = {
  sys: null, level: null, host: null, sel: null, hover: null,
  t: 0, rate: 1, playing: false, raf: 0, last: 0,
  view: { x: 0, y: 0, s: 1 }, anim: null, colors: {}, bodies: [], w: 0, h: 0, ox: 0, oy: 0,
};

const orbitsOf = sid => ORBITS.filter(o => o.system === sid);
const planetsOfObj = o => o.planets.map(id => PL.get(id));
// census members that are also planets (GJ 504 b is the census's e Vir Ab) are drawn as planets, not as stars
let PLANET_MEMBERS = null;
const planetMembers = () => PLANET_MEMBERS || (PLANET_MEMBERS = new Set([...PL.values()].filter(p => p.sameAs).map(p => p.sameAs)));
const orrStars = s => s.members.filter(id => !planetMembers().has(id));
const multiStar = s => orrStars(s).length > 1;
// something to draw: more than one star, or a planet with an orbit size
function orreryAllowed(s) {
  return !!s && (multiStar(s) || s.members.some(id => OBJ.get(id).planets.some(pid => PL.get(pid).a[0] != null)));
}

// Kepler's equation; returns the eccentric anomaly for mean anomaly M (radians)
function keplerE(M, e) {
  M = ((M % (2 * Math.PI)) + 2 * Math.PI) % (2 * Math.PI);
  let E = e < 0.8 ? M : Math.PI;
  for (let k = 0; k < 40; k++) {
    const d = (E - e * Math.sin(E) - M) / (1 - e * Math.cos(E));
    E -= d;
    if (Math.abs(d) < 1e-10) break;
  }
  return E;
}
// a binary orbit's (east, north) offset of the secondary from the primary side, in au, at Julian year t (Thiele-Innes)
function binaryOffset(o, t) {
  const E = keplerE(2 * Math.PI * (t - o.T0) / o.P, o.e);
  const x = Math.cos(E) - o.e, y = Math.sqrt(1 - o.e * o.e) * Math.sin(E);
  const w = o.omega * DEG, W = o.node * DEG, i = o.i * DEG, a = o.aAU;
  const A = a * (Math.cos(w) * Math.cos(W) - Math.sin(w) * Math.sin(W) * Math.cos(i));
  const B = a * (Math.cos(w) * Math.sin(W) + Math.sin(w) * Math.cos(W) * Math.cos(i));
  const F = a * (-Math.sin(w) * Math.cos(W) - Math.cos(w) * Math.sin(W) * Math.cos(i));
  const G = a * (-Math.sin(w) * Math.sin(W) + Math.cos(w) * Math.cos(W) * Math.cos(i));
  return [B * x + G * y, A * x + F * y];
}
// a planet's face-on position (au) at time t (days): focus at the star, periastron along angle omega
function planetXY(p, t) {
  const g = planetGeom(p);
  const E = keplerE(2 * Math.PI * t / g.P + g.phase, g.e);
  const x = g.a * (Math.cos(E) - g.e), y = g.a * Math.sqrt(1 - g.e * g.e) * Math.sin(E);
  return [x * Math.cos(g.w) - y * Math.sin(g.w), x * Math.sin(g.w) + y * Math.cos(g.w)];
}
const geomCache = new Map();
function planetGeom(p) {
  let g = geomCache.get(p.id);
  if (g) return g;
  const eKnown = p.ecc != null && p.eccLim !== 1 && p.eccLim !== -1;   // an upper limit is drawn as a circle
  let h = 0;
  for (const c of p.id) h = (h * 31 + c.charCodeAt(0)) >>> 0;
  g = { a: p.a[0], P: p.period[0], e: eKnown ? Math.min(p.ecc, 0.97) : 0, eKnown,
        w: eKnown && p.omega ? p.omega[0] * DEG : 0, wKnown: !!(eKnown && p.omega && p.ecc > 0),
        phase: (h % 3600) / 3600 * 2 * Math.PI };   // illustrative starting place, the same on every visit
  geomCache.set(p.id, g);
  return g;
}

// ---------- star level: positions relative to the primary (au; x east, y north) ----------
function starOffsets(s, t) {
  const prim = OBJ.get(s.primary), d = prim.dist.pc, pa = prim.astrometry;
  const ep = pa.epoch;
  const at = o => {
    const a = o.astrometry;
    if (a.ra == null || a.dec == null) return null;
    const dt = ep - (a.epoch ?? ep);
    return [a.ra + (a.pmra || 0) / 3.6e6 * dt / Math.cos(a.dec * DEG), a.dec + (a.pmdec || 0) / 3.6e6 * dt];
  };
  const p0 = at(prim);
  const pos = new Map();
  for (const id of orrStars(s)) {
    const q = at(OBJ.get(id));
    if (q && p0) pos.set(id, [(q[0] - p0[0]) * Math.cos(p0[1] * DEG) * 3600 * d, (q[1] - p0[1]) * 3600 * d]);
  }
  // orbits: the secondary moves about its primary side (a mass-weighted barycenter when that side has several stars)
  const drawn = orbitsOf(s.id).filter(o => o.drawn);
  const moved = new Set();
  for (let pass = 0; pass < 3; pass++) for (const o of drawn) {
    if (o.a.some(id => !pos.has(id)) || moved.has(o.b[0])) continue;
    if (o.a.some(id => drawn.some(q => q.b.includes(id)) && !moved.has(id))) continue;   // inner pair first
    const c = sideCenter(o.a, pos);
    const off = binaryOffset(o, t);
    for (const id of o.b) pos.set(id, [c[0] + off[0], c[1] + off[1]]);
    o.b.forEach(id => moved.add(id));
  }
  return pos;
}
// members the census places at one spot (a close pair it does not separate), unless an orbit moves them apart
function sameSpot(s, pos) {
  const out = new Map(), d = orrStars(s).filter(id => pos.has(id));
  for (const id of d) {
    const g = d.filter(k => Math.hypot(pos.get(k)[0] - pos.get(id)[0], pos.get(k)[1] - pos.get(id)[1]) < 1e-6);
    if (g.length > 1) out.set(id, g);
  }
  return out;
}
function sideCenter(ids, pos) {
  if (ids.length === 1) return pos.get(ids[0]);
  const m = ids.map(id => (OBJ.get(id).mass || {}).v || 1), W = m.reduce((a, b) => a + b, 0);
  return [0, 1].map(k => ids.reduce((sum, id, j) => sum + pos.get(id)[k] * m[j], 0) / W);
}
function orbitPath(o, center) {
  const pts = [];
  for (let k = 0; k <= 180; k++) {
    const off = binaryOffset(o, o.T0 + o.P * k / 180);
    pts.push([center[0] + off[0], center[1] + off[1]]);
  }
  return pts;
}

// ---------- entering, leaving, levels ----------
function enterOrrery(sid, hostId = null, planetId = null) {
  const s = SYS.get(sid);
  if (!orreryAllowed(s)) return;
  if (state.sky) exitSky(false);
  leaveTourFor();
  $('#orr-back').textContent = tourReturn >= 0 ? 'Back to the tour' : 'Back to the map';
  if (typeof stopPlay === 'function') stopPlay();
  state.panel = null; panel.hidden = true;
  for (const b of $$('[data-panel]')) b.setAttribute('aria-pressed', 'false');
  ctl.flight = null; ctl.vTheta = ctl.vPhi = 0;
  setTip(null);
  state.orrery = sid; state.selected = sid;
  orr.sys = s; orr.level = null; orr.sel = null;
  stage.classList.add('orrmode');
  orrEl.hidden = false;
  orrColors();
  orrResize();
  const withPl = orrStars(s).filter(id => OBJ.get(id).planets.length);
  if (hostId && OBJ.has(hostId) && OBJ.get(hostId).planets.length) setLevel('planets', hostId, planetId);
  else if (!multiStar(s)) setLevel('planets', withPl[0], planetId);
  else setLevel('stars');
  orr.playing = !reduced();   // no autoplay with reduced motion; play is still one tap away
  orrLoop();
  $('#orr-title').focus({ preventScroll: true });
}
function exitOrrery(reopen = true) {
  const id = state.orrery;
  if (!id) return;
  state.orrery = null;
  orr.playing = false;
  cancelAnimationFrame(orr.raf); orr.raf = 0;
  orrEl.hidden = true;
  stage.classList.remove('orrmode');
  labelsDirty = true;
  if (!reopen) tourReturn = -1;
  else if (!resumeTour()) selectSystem(id, { fly: false });
  requestRender();
}
function setLevel(level, hostId = null, planetId = null) {
  const s = orr.sys;
  orr.level = level; orr.host = hostId ? OBJ.get(hostId) : null;
  orr.sel = planetId ? { kind: 'planet', id: planetId } : hostId && level === 'stars' ? { kind: 'star', id: hostId } : null;
  orr.hover = null;
  if (level === 'stars') { orr.t = YEAR_NOW; orr.rate = starRate(s); }
  else { orr.t = 0; orr.rate = planetRate(orr.host); }
  orrFit(false);
  setHash('orrery-' + s.id + (level === 'planets' && multiStar(s) ? '/' + hostId : ''));
  renderOrrCard();
  orrDraw();
}
// default speeds: the fastest drawn binary orbit takes 8 s; the innermost planet 5 s
function starRate(s) {
  const P = orbitsOf(s.id).filter(o => o.drawn).map(o => o.P);
  return P.length ? Math.min(...P) / 8 : 1;
}
function planetRate(host) {
  const P = planetsOfObj(host).filter(p => p.a[0] != null && p.period[0] != null).map(p => p.period[0]);
  return P.length ? Math.min(...P) / 5 : 1;
}

// ---------- view: fit, zoom, pan ----------
function orrResize() {
  const r = orrEl.getBoundingClientRect(), dpr = Math.min(2, devicePixelRatio || 1);
  orr.w = r.width; orr.h = r.height;
  orrCv.width = Math.round(r.width * dpr); orrCv.height = Math.round(r.height * dpr);
  orrCv.style.width = r.width + 'px'; orrCv.style.height = r.height + 'px';
  orrCtx.setTransform(dpr, 0, 0, dpr, 0, 0);
  // the free area: left of the card on wide screens, above it on phones
  const c = orrCard.getBoundingClientRect(), wide = r.width > 900;
  const sheetTop = r.height * 0.54 - 8;
  orr.ox = wide ? (c.left - r.left) / 2 : r.width / 2;
  orr.oy = wide ? r.height / 2 : 60 + (sheetTop - 60) / 2;
  orr.bottom = wide ? r.height : sheetTop;
  orr.free = wide ? Math.min(c.left - r.left - 40, r.height - 120) : Math.min(r.width - 30, sheetTop - 100);
  if (state.orrery) orrDraw();
}
function extentOf(focusIds) {
  // radius (au) that holds the bodies (and their orbits) about the current view center
  let R = 0;
  if (orr.level === 'stars') {
    const s = orr.sys, pos = starOffsets(s, orr.t);
    const ids = focusIds || orrStars(s);
    for (const id of ids) { const p = pos.get(id); if (p) R = Math.max(R, Math.hypot(p[0] - orr.view.x, p[1] - orr.view.y)); }
    for (const o of orbitsOf(s.id).filter(o => o.drawn && (!focusIds || o.b.some(id => focusIds.includes(id)) || o.a.some(id => focusIds.includes(id))))) {
      const c = sideCenter(o.a, pos);
      if (c) R = Math.max(R, Math.hypot(c[0] - orr.view.x, c[1] - orr.view.y) + o.aAU * (1 + o.e));
    }
  } else {
    for (const p of planetsOfObj(orr.host)) if (p.a[0] != null) R = Math.max(R, p.a[0] * (1 + (planetGeom(p).e || 0)));
    const hz = D.hz[orr.host.id];
    if (hz && R) R = Math.max(R, Math.min(hz.outer, 3 * R));
  }
  return R || 1;
}
function orrFit(animate = true, focusIds = null, center = null) {
  const target = { x: center ? center[0] : 0, y: center ? center[1] : 0, s: 1 };
  const save = { ...orr.view };
  orr.view.x = target.x; orr.view.y = target.y;
  const R = extentOf(focusIds);
  orr.view = save;
  target.s = (orr.free / 2) / (R * 1.08);
  if (!animate || reduced()) { orr.view = target; orr.anim = null; }
  else orr.anim = { from: { ...orr.view }, to: target, t0: performance.now(), dur: 650 };
  orrDraw();
}
function focusStar(id) {
  const s = orr.sys, pos = starOffsets(s, orr.t);
  const o = orbitsOf(s.id).find(o => o.drawn && (o.b.includes(id) || o.a.includes(id)));
  if (o) {
    const c = sideCenter(o.a, pos);
    orrFit(true, [...o.a, ...o.b], c);
  } else {
    const p = pos.get(id);
    if (!p) return;
    let near = Infinity;
    for (const [k, q] of pos) if (k !== id) near = Math.min(near, Math.hypot(q[0] - p[0], q[1] - p[1]));
    const tgt = { x: p[0], y: p[1], s: (orr.free / 2) / ((isFinite(near) ? near : 1) * 1.3) };
    if (reduced()) orr.view = tgt; else orr.anim = { from: { ...orr.view }, to: tgt, t0: performance.now(), dur: 650 };
    orrDraw();
  }
}
const toScreen = (x, y) => [orr.ox + (orr.level === 'stars' ? -1 : 1) * (x - orr.view.x) * orr.view.s, orr.oy - (y - orr.view.y) * orr.view.s];
const fromScreen = (sx, sy) => [orr.view.x + (orr.level === 'stars' ? -1 : 1) * (sx - orr.ox) / orr.view.s, orr.view.y - (sy - orr.oy) / orr.view.s];
function orrZoom(f, sx = orr.ox, sy = orr.oy) {
  const [x, y] = fromScreen(sx, sy);
  orr.anim = null;
  orr.view.s *= f;
  const [x2, y2] = fromScreen(sx, sy);
  orr.view.x += x - x2; orr.view.y += y - y2;
  orrDraw();
}

// ---------- drawing ----------
function orrColors() {
  const probe = document.createElement('span');
  orrEl.appendChild(probe);
  for (const k of ['ink', 'muted', 'faint', 'line', 'accent', 'ok', 'cand', 'bg']) {
    probe.style.color = `var(--${k})`;
    orr.colors[k] = getComputedStyle(probe).color;
  }
  probe.remove();
  orr.font = getComputedStyle(document.body).fontFamily || 'sans-serif';
}
function starColor(o) {
  const t = (o.teff && o.teff.v) || GROUP_TEFF[o.group] || 4000;
  const c = teffRGB(t).map(v => Math.round(v * 255));
  return `rgb(${c[0]},${c[1]},${c[2]})`;
}
function orrLoop() {
  cancelAnimationFrame(orr.raf);
  orr.last = performance.now();
  const step = now => {
    if (!state.orrery) return;
    const dt = Math.min(0.1, (now - orr.last) / 1000);
    orr.last = now;
    if (orr.playing) orr.t += dt * orr.rate;
    orrDraw(now);
    if (orr.playing || orr.anim) orr.raf = requestAnimationFrame(step);
    else orr.raf = 0;
  };
  orr.raf = requestAnimationFrame(step);
}
function orrKick() { if (!orr.raf && state.orrery) orrLoop(); }
function orrDraw(now = performance.now()) {
  if (!state.orrery || !orr.level) return;
  if (orr.anim) {
    const a = orr.anim, f = Math.min(1, (now - a.t0) / a.dur), e = f < 0.5 ? 2 * f * f : 1 - Math.pow(-2 * f + 2, 2) / 2;
    orr.view = { x: a.from.x + (a.to.x - a.from.x) * e, y: a.from.y + (a.to.y - a.from.y) * e,
                 s: Math.exp(Math.log(a.from.s) + (Math.log(a.to.s) - Math.log(a.from.s)) * e) };
    if (f >= 1) orr.anim = null;
    orrKick();
  }
  const g = orrCtx, C = orr.colors;
  g.clearRect(0, 0, orr.w, orr.h);
  orr.bodies = [];
  if (orr.level === 'stars') drawStars(g, C); else drawPlanets(g, C);
  drawScaleBar(g, C);
  const tl = $('#orr-time');
  if (tl) tl.textContent = orr.level === 'stars' ? (Math.abs(orr.t - YEAR_NOW) < 0.02 ? 'shown: today' : `shown: the year ${orr.t.toFixed(orr.rate < 2 ? 1 : 0)}`)
    : `${orr.t < 730 ? Math.round(orr.t) + ' days' : (orr.t / 365.25).toFixed(1) + ' years'} after the start`;
}
function dot(g, x, y, r, fill, stroke) {
  g.beginPath(); g.arc(x, y, r, 0, 2 * Math.PI);
  if (fill) { g.fillStyle = fill; g.fill(); }
  if (stroke) { g.strokeStyle = stroke; g.lineWidth = 1.5; g.stroke(); }
}
function label(g, text, x, y, color, bold) {
  g.font = `${bold ? 600 : 400} 12.5px ${orr.font}`;
  g.fillStyle = color; g.textBaseline = 'middle';
  g.fillText(text, x, y);
}
function drawStars(g, C) {
  const s = orr.sys, pos = starOffsets(s, orr.t);
  for (const o of orbitsOf(s.id).filter(o => o.drawn)) {
    const c = sideCenter(o.a, pos);
    if (!c) continue;
    const pts = orbitPath(o, c);
    const on = orr.sel && (o.b.includes(orr.sel.id) || o.a.includes(orr.sel.id));
    g.beginPath();
    pts.forEach(([x, y], k) => { const [X, Y] = toScreen(x, y); k ? g.lineTo(X, Y) : g.moveTo(X, Y); });
    g.strokeStyle = on ? C.accent : C.muted; g.globalAlpha = on ? 0.9 : 0.55; g.lineWidth = 1.2;
    if (o.grade >= 4) g.setLineDash([4, 4]);
    g.stroke(); g.setLineDash([]); g.globalAlpha = 1;
  }
  const placed = [], same = sameSpot(s, pos);
  for (const id of orrStars(s)) {
    const o = OBJ.get(id), p = pos.get(id);
    if (!p) continue;
    if (same.has(id) && same.get(id)[0] !== id) continue;   // drawn with the first of its group
    const [X, Y] = toScreen(p[0], p[1]);
    const r = id === s.primary ? 6 : 4.5;
    const sel = orr.sel && orr.sel.id === id, hov = orr.hover === id;
    dot(g, X, Y, r, starColor(o), sel ? C.accent : C.faint);   // an outline, so pale stars show on a light page
    if (o.planets.length) { g.globalAlpha = 0.7; dot(g, X, Y, r + 4, null, C.ok); g.globalAlpha = 1; }
    orr.bodies.push({ kind: 'star', id, x: X, y: Y, r: r + 6 });
    // a name unless it would sit on another one already placed
    if (!placed.some(q => Math.abs(q[0] - X) < 70 && Math.abs(q[1] - Y) < 15) || sel || hov) {
      label(g, (same.has(id) ? same.get(id).map(k => OBJ.get(k).name).join(' + ') : o.name) + (o.planets.length ? `  ·  ${o.planets.length} planet${o.planets.length > 1 ? 's' : ''}` : ''), X + r + 7, Y, sel ? C.accent : C.ink, sel || hov);
      placed.push([X, Y]);
    }
  }
  // compass: north up, east left (as on the sky)
  const x0 = 48, y0 = orr.bottom - 58;
  g.strokeStyle = C.faint; g.lineWidth = 1;
  g.beginPath(); g.moveTo(x0, y0); g.lineTo(x0, y0 - 24); g.moveTo(x0, y0); g.lineTo(x0 - 24, y0); g.stroke();
  label(g, 'N', x0 - 4, y0 - 32, C.faint);
  label(g, 'E', x0 - 38, y0, C.faint);
}
function drawPlanets(g, C) {
  const host = orr.host, pls = planetsOfObj(host);
  const [cx, cy] = toScreen(0, 0);
  const hz = D.hz[host.id];
  if (hz) {
    g.beginPath();
    g.arc(cx, cy, hz.outer * orr.view.s, 0, 2 * Math.PI); g.arc(cx, cy, hz.inner * orr.view.s, 0, 2 * Math.PI, true);
    g.fillStyle = C.ok; g.globalAlpha = 0.13; g.fill('evenodd'); g.globalAlpha = 1;
  }
  const placed = [];
  for (const p of pls) {
    if (p.a[0] == null) continue;
    const gm = planetGeom(p), sel = orr.sel && orr.sel.id === p.id, hov = orr.hover === p.id;
    const weak = p.status !== 'confirmed';
    const col = sel ? C.accent : p.status === 'disputed' ? C.accent : p.status === 'candidate' ? C.cand : C.ink;
    // the orbit
    g.beginPath();
    if (gm.P == null) g.arc(cx, cy, gm.a * orr.view.s, 0, 2 * Math.PI);
    else for (let k = 0; k <= 200; k++) {
      const E = 2 * Math.PI * k / 200;
      const x = gm.a * (Math.cos(E) - gm.e), y = gm.a * Math.sqrt(1 - gm.e * gm.e) * Math.sin(E);
      const [X, Y] = toScreen(x * Math.cos(gm.w) - y * Math.sin(gm.w), x * Math.sin(gm.w) + y * Math.cos(gm.w));
      k ? g.lineTo(X, Y) : g.moveTo(X, Y);
    }
    g.strokeStyle = col; g.globalAlpha = sel ? 0.95 : weak ? 0.5 : 0.42; g.lineWidth = sel ? 1.6 : 1.1;
    if (gm.P == null) g.setLineDash([1.5, 4]); else if (p.status === 'candidate') g.setLineDash([5, 4]); else if (p.status === 'disputed') g.setLineDash([2, 4]);
    g.stroke(); g.setLineDash([]); g.globalAlpha = 1;
    // the planet: a static mark at its separation when it has no period; too fast to follow -> no dot
    let X, Y;
    if (gm.P == null) [X, Y] = toScreen(gm.a * Math.cos(-0.6), gm.a * Math.sin(-0.6));
    else {
      if (orr.playing && gm.P / orr.rate < 1.2) continue;
      [X, Y] = toScreen(...planetXY(p, orr.t));
    }
    if (sel) { g.globalAlpha = 0.35; dot(g, X, Y, 10, null, C.accent); g.globalAlpha = 1; }
    if (weak) { dot(g, X, Y, 4.5, orr.colors.bg, col); g.globalAlpha = 0.6; dot(g, X, Y, 2, col); g.globalAlpha = 1; }
    else dot(g, X, Y, 4.5, col);
    orr.bodies.push({ kind: 'planet', id: p.id, x: X, y: Y, r: 14 });
    const txt = p.letter || p.name.split(' ').pop();
    if (sel || hov || !placed.some(q => Math.hypot(q[0] - X, q[1] - Y) < 22)) {
      label(g, sel || hov ? p.name : txt, X + 8, Y - 9, col, sel || hov);
      placed.push([X, Y]);
    }
  }
  dot(g, cx, cy, 7, starColor(host), C.faint);
  orr.bodies.push({ kind: 'star', id: host.id, x: cx, y: cy, r: 12 });
}
function drawScaleBar(g, C) {
  const target = 110 / orr.view.s;   // au in ~110 px
  const p10 = Math.pow(10, Math.floor(Math.log10(target)));
  const nice = [1, 2, 5, 10].map(m => m * p10).filter(v => v <= target).pop() || p10;
  const px = nice * orr.view.s, x0 = 20, y0 = orr.bottom - 20;
  g.strokeStyle = C.muted; g.lineWidth = 1.2;
  g.beginPath(); g.moveTo(x0, y0 - 4); g.lineTo(x0, y0); g.lineTo(x0 + px, y0); g.lineTo(x0 + px, y0 - 4); g.stroke();
  const v = nice >= 1000 ? `${(nice / 1000).toLocaleString('en-US')} thousand au` : `${nice >= 1 ? nice.toLocaleString('en-US') : nice.toPrecision(1)} au`;
  label(g, v, x0 + px + 8, y0 - 2, C.muted);
}

// ---------- the card ----------
function orrYears(P) { return P < 2 ? `${sig(P * 365.25, 3)} days` : P < 1e4 ? `${sig(P, 3)} years` : `${Math.round(P).toLocaleString('en-US')} years`; }
const errText = x => x > 0 && x < 1e-4 ? x.toExponential(1).replace('e-', ' × 10⁻').replace(/\d+$/, d => [...d].map(c => '⁰¹²³⁴⁵⁶⁷⁸⁹'[c]).join('')) : sig(x, 2);
function orrPm(v, lo, hi, n = 2) {   // value with its upper/lower uncertainties, where given
  if (lo == null && hi == null) return `${sig(v, n + 1)}`;
  const a = Math.abs(lo ?? hi), b = Math.abs(hi ?? lo);
  // tiny uncertainties: enough digits that the value is not rounded far coarser than its error
  const digits = Math.max(n + 1, Math.min(9, Math.ceil(Math.log10(Math.abs(v) / Math.max(a, b, 1e-12))) + 1));
  const val = sig(v, digits);
  return Math.abs(a - b) / Math.max(a, b) < 0.1 ? `${val} ± ${errText(a)}` : `${val} <span class="pm">+${errText(a)} / −${errText(b)}</span>`;
}
function orbitText(o, me) {
  const other = (o.b.includes(me) ? o.a : o.b).map(id => OBJ.get(id).name).join(' and ');
  let h = `<div class="orr-orbit"><p><b>${o.b.includes(me) ? 'Orbit around' : 'Orbited by'} ${esc(other)}</b></p><div class="kv">`;
  h += `<span>period <b>${orrYears(o.P)}</b></span><span>semi-major axis <b>${o.aAU >= 1000 ? Math.round(o.aAU).toLocaleString('en-US') : sig(o.aAU, 3)} au</b></span><span>eccentricity <b>${sig(o.e, 2)}</b></span>`;
  if (o.drawn) h += `<span>inclination <b>${fmt(o.i, 1)}°</b> to the sky</span>`;
  if (o.grade) h += `<span>grade <b>${o.grade}</b> (${ORB_GRADE[o.grade]})</span>`;
  h += '</div>';
  if (o.drawn && o.basis) h += `<p class="note">${esc(OBJ.get(o.b[0]).name)} follows the published orbit, which agrees with the census's ${esc(o.basis)} for these stars${{ miss: "; the census's positions for the two do not match it, and it is drawn because the catalog grades it " + ORB_GRADE[o.grade],
    same: ' (the census gives the two one position, which cannot test it)', none: ' (the census has no position for one of them)' }[o.pos] || ''}.</p>`;
  if (!o.drawn) h += `<p class="note">Not drawn: its angles do not reproduce ${esc(OBJ.get(o.b[0]).name)}'s measured position in this view's frame (north up, east left), so where it sits along that orbit is not shown.</p>`;
  if (o.note) h += `<p class="note">${esc(o.note)}</p>`;
  h += `<p class="note">${o.src === 'orb6' ? 'Sixth Catalog of Orbits of Visual Binary Stars (USNO), from ' : ''}${o.ref ? `${esc(o.ref.text)}, ${refLink(o.ref.bibcode)}` : ''}</p>`;
  return h + '</div>';
}
function backToList() {
  return `<p class="orr-crumb"><button type="button" class="link" data-orr-clear="1">${orr.level === 'stars' ? 'All components' : 'All planets'}</button></p>`;
}
function starDetails(o) {
  let h = backToList() + `<h3>${esc(o.name)}</h3><div class="kv">`;
  if (o.sptype) h += `<span>type <b>${esc(o.sptype)}</b></span>`;
  if (o.mass && o.mass.v) h += `<span>mass <b>${sig(o.mass.v, 2)} M☉</b>${o.mass.est ? ' <span class="est">estimated</span>' : ''}</span>`;
  if (o.teff && o.teff.v) h += `<span>temperature <b>${Math.round(o.teff.v / 10) * 10} K</b>${o.teff.est ? ' <span class="est">estimated</span>' : ''}</span>`;
  if (o.V != null) h += `<span>V <b>${fmt(o.V, 2)}</b></span>`;
  h += '</div>';
  if (o.planets.length) h += `<p class="tour-nav"><button type="button" data-orr-host="${esc(o.id)}">Its planets (${o.planets.length})</button></p>`;
  // its own orbit, and orbits around it alone (an orbit around a pair is told with the star that moves on it)
  for (const ob of orbitsOf(orr.sys.id).filter(x => x.b.includes(o.id) || (x.a.length === 1 && x.a[0] === o.id))) h += orbitText(ob, o.id);
  const moving = orbitsOf(orr.sys.id).some(x => x.drawn && (x.b.includes(o.id) || x.a.includes(o.id)));
  const twin = sameSpot(orr.sys, starOffsets(orr.sys, orr.t)).get(o.id);
  if (twin) h += `<p class="note">Our sources give it the same position as ${twin.filter(k => k !== o.id).map(k => esc(OBJ.get(k).name)).join(' and ')}: so the two are drawn as one point.</p>`;
  else if (!moving && o.id !== orr.sys.primary) h += '<p class="note">No orbit in our sources: shown at its measured position, not moving.</p>';
  return h;
}
function planetDetails(p) {
  const [cls, word] = STATUS[p.status];
  const gm = planetGeom(p);
  let h = backToList() + `<h3>${esc(p.name)} <span class="badge ${cls}">${word}</span></h3><div class="kv">`;
  const m = p.mass[0];
  if (m != null) h += p.massKind === 'M-R relationship'
    ? `<span>mass <b>≈ ${sig(m, 2)} M⊕</b> <span class="est">estimated from its radius</span></span>`
    : `<span>${p.massKind === 'Msini' ? 'minimum mass' : 'mass'} <b>${orrPm(m, p.mass[1], p.mass[2])} M⊕</b>${m > 100 ? ` <span class="est">≈ ${sig(m / 317.83, 2)} Jupiter masses</span>` : ''}</span>`;
  if (p.radiusMeasured && p.radius != null) h += `<span>radius <b>${orrPm(p.radius, ...(p.radiusErr || []))} R⊕</b></span>`;
  if (p.radiusMeasured && p.radius && m != null && p.massKind === 'Mass')
    h += `<span>density <b>≈ ${sig(5.514 * m / Math.pow(p.radius, 3), 2)} g/cm³</b> <span class="est">from the mass and radius</span></span>`;
  if (p.period[0] != null) h += `<span>period <b>${p.period[0] < 1000 ? orrPm(p.period[0], p.period[1], p.period[2], 3) + ' days' : sig(p.period[0] / 365.25, 3) + ' years'}</b></span>`;
  if (p.a[0] != null) h += p.aDerived ? `<span>semi-major axis <b>≈ ${sig(p.a[0], 2)} au</b> <span class="est">from its period and the star's mass</span></span>`
    : `<span>${p.period[0] == null ? 'separation' : 'semi-major axis'} <b>${orrPm(p.a[0], p.a[1], p.a[2])} au</b></span>`;
  const noErr = p.rangesInNote ? 'range in the note below' : 'no uncertainty given';
  if (p.ecc != null && p.eccFixed) h += `<span>eccentricity <b>${sig(p.ecc, 2)}</b> <span class="est">assumed, not measured</span></span>`;
  else if (p.ecc != null) h += p.eccLim === 1 ? `<span>eccentricity <b>&lt; ${sig(p.ecc, 2)}</b> <span class="est">upper limit; drawn as a circle</span></span>`
    : p.eccLim === -1 ? `<span>eccentricity <b>&gt; ${sig(p.ecc, 2)}</b> <span class="est">lower limit; drawn as a circle</span></span>`
    : `<span>eccentricity <b>${p.eccErr ? orrPm(p.ecc, ...p.eccErr) : sig(p.ecc, 2)}</b>${p.eccErr ? '' : ` <span class="est">${noErr}</span>`}</span>`;
  else if (p.period[0] != null) h += '<span>eccentricity <b>not given</b> <span class="est">drawn as a circle</span></span>';
  if (p.incl) h += `<span>inclination <b>${orrPm(p.incl[0], p.incl[1], p.incl[2])}°</b> <span class="est">to our line of sight: 90° is edge-on</span></span>`;
  if (gm.wKnown) h += `<span>argument of periastron <b>${fmt(p.omega[0], 0)}°</b></span>`;
  h += '</div>';
  if (p.a[0] != null && p.period[0] == null) h += '<p class="note">No orbital period measured: the dotted circle shows its separation from the star, not an orbit.</p>';
  if (p.orbitNote) h += `<p class="note">${esc(p.orbitNote)}</p>`;
  if (p.note) h += `<p class="note">${esc(p.note)}</p>`;
  const refs = [p.discRef && 'discovery ' + refLink(p.discRef), p.aRef && (p.period[0] == null ? 'separation ' : 'orbit ') + refLink(p.aRef), p.eccRef && p.eccRef.text !== (p.aRef || {}).text && 'eccentricity ' + refLink(p.eccRef),
    p.massRef && 'mass ' + refLink(p.massRef), p.radiusMeasured && p.radiusRef && 'radius ' + refLink(p.radiusRef), p.incl && p.inclRef && 'inclination ' + refLink(p.inclRef),
    ...(p.refs || []).map(refLink)].filter(Boolean);
  if (refs.length) h += `<p class="note">${[...new Set(refs)].join(' · ')}</p>`;
  return h;
}
function renderOrrCard() {
  const s = orr.sys, multi = multiStar(s);
  let h = `<h2 id="orr-title" tabindex="-1">${esc(s.name)}</h2>`;
  if (multi && orr.level === 'planets') h += `<p class="orr-crumb"><button type="button" class="link" data-orr-level="stars">All ${orrStars(s).length} components</button> › planets of ${esc(orr.host.name)}</p>`;
  else h += `<p class="aka">${orr.level === 'stars' ? `its ${orrStars(s).length} components, as seen from Earth` : `planets of ${esc(orr.host.name)}, seen from above their orbits`}</p>`;
  h += `<div class="orr-ctl"><button type="button" id="orr-play" aria-pressed="${orr.playing}">${orr.playing ? 'Pause' : 'Play'}</button>`
    + '<button type="button" id="orr-slow">Slower</button><button type="button" id="orr-fast">Faster</button>'
    + '<button type="button" id="orr-out" aria-label="Zoom out">−</button><button type="button" id="orr-in" aria-label="Zoom in">+</button>'
    + `<button type="button" id="orr-fit">Fit</button></div><p class="orr-rate"><span id="orr-rate">${rateText()}</span> · <span id="orr-time"></span></p>`;
  h += '<div id="orr-sel" aria-live="polite">' + selHTML() + '</div>';
  h += aboutHTML();
  orrCard.innerHTML = h;
  orrDraw();
}
function rateText() {
  return orr.level === 'stars' ? `1 second = ${orrYears(orr.rate)}` : `1 second = ${orr.rate < 365.25 * 2 ? sig(orr.rate, 2) + ' days' : sig(orr.rate / 365.25, 2) + ' years'}`;
}
function selHTML() {
  const s = orr.sys;
  if (orr.sel && orr.sel.kind === 'planet') return planetDetails(PL.get(orr.sel.id));
  if (orr.sel && orr.sel.kind === 'star' && orr.level === 'stars') return starDetails(OBJ.get(orr.sel.id));
  if (orr.level === 'stars') {
    let h = '<p class="note">Select a star (here or in the drawing) for its details and orbits.</p><ul class="orr-list">';
    for (const id of orrStars(s)) { const o = OBJ.get(id); h += `<li><button type="button" class="link" data-orr-star="${esc(id)}">${esc(o.name)}</button>${o.planets.length ? ` <span class="est">${o.planets.length} planet${o.planets.length > 1 ? 's' : ''}</span>` : ''}</li>`; }
    return h + '</ul>';
  }
  const pls = planetsOfObj(orr.host);
  let h = '<p class="note">Select a planet (here or in the drawing) for its details.</p><ul class="orr-list">';
  for (const p of pls) {
    const [cls, word] = STATUS[p.status];
    h += `<li><button type="button" class="link" data-orr-planet="${esc(p.id)}">${esc(p.name)}</button>${p.status !== 'confirmed' ? ` <span class="badge ${cls}">${word}</span>` : ''}${p.a[0] == null ? ' <span class="est">no orbit in our sources: not drawn</span>' : ''}</li>`;
  }
  return h + '</ul>';
}
function aboutHTML() {
  if (orr.level === 'stars') return '<details class="orr-about"><summary>About this view</summary>'
    + '<p>The stars as seen from Earth: north up, east left, at their measured positions relative to the system\'s primary, drawn to scale in au. '
    + 'Where the Sixth Catalog of Orbits of Visual Binary Stars gives an orbit that agrees with the census\'s positions or masses for the two stars, the star follows that published orbit '
    + 'for the date shown, as the orbit is seen from Earth (tilted, not face-on); preliminary orbits are dashed. Other stars stay where they were measured. '
    + 'Star sizes are not to scale. A green ring marks a star with planets.</p></details>';
  return '<details class="orr-about"><summary>About this view</summary>'
    + '<p>The orbits seen from above, to scale in au; the star and planets are not to scale. Each orbit is drawn from its semi-major axis and eccentricity '
    + '(a circle where the eccentricity is not known, or only a limit), turned by its argument of periastron where that is given, measured from a direction '
    + 'taken as the same for every planet: the planets\' true relative orientations are not known, and some papers give the angle for the star\'s orbit rather '
    + 'than the planet\'s (a half-turn). Where each planet is along its orbit is illustrative; their relative speeds are real. Candidate orbits are dashed, disputed ones dotted. '
    + 'Planets too fast to follow at the chosen speed are left as their orbits. Shaded: the habitable zone (Kopparapu et al. 2014).</p></details>';
}

// ---------- input ----------
orrCard.addEventListener('click', e => {
  const b = e.target.closest('button');
  if (!b) return;
  if (b.id === 'orr-play') { orr.playing = !orr.playing; b.textContent = orr.playing ? 'Pause' : 'Play'; b.setAttribute('aria-pressed', String(orr.playing)); orrLoop(); }
  else if (b.id === 'orr-slow' || b.id === 'orr-fast') { orr.rate *= b.id === 'orr-fast' ? 4 : 0.25; $('#orr-rate').textContent = rateText(); orrDraw(); }
  else if (b.id === 'orr-fit') orrFit(true);
  else if (b.id === 'orr-in' || b.id === 'orr-out') orrZoom(b.id === 'orr-in' ? 1.6 : 1 / 1.6);
  else if (b.dataset.orrLevel === 'stars') setLevel('stars', orr.host && orr.host.id);
  else if (b.dataset.orrHost) setLevel('planets', b.dataset.orrHost);
  else if (b.dataset.orrStar) { orrSelect({ kind: 'star', id: b.dataset.orrStar }); focusStar(b.dataset.orrStar); }
  else if (b.dataset.orrPlanet) orrSelect({ kind: 'planet', id: b.dataset.orrPlanet });
  else if (b.dataset.orrClear) { orrSelect(null); if (orr.level === 'stars') orrFit(true); }
});
function orrSelect(sel) {
  orr.sel = sel;
  if (sel && sel.kind === 'planet') {
    const p = PL.get(sel.id), gm = p.a[0] != null ? planetGeom(p) : null;
    if (gm && gm.a * (1 + gm.e) * orr.view.s < 40) {
      const tgt = { x: 0, y: 0, s: (orr.free / 2) / (gm.a * (1 + gm.e) * 1.4) };
      if (reduced()) orr.view = tgt; else { orr.anim = { from: { ...orr.view }, to: tgt, t0: performance.now(), dur: 650 }; orrKick(); }
    }
  }
  $('#orr-sel').innerHTML = selHTML();
  orrDraw();
}
function bodyAt(x, y) {
  let best = null, bd = Infinity;
  for (const b of orr.bodies) { const d = Math.hypot(b.x - x, b.y - y); if (d < b.r && d < bd) { best = b; bd = d; } }
  return best;
}
{
  const pts = new Map();
  let downAt = null, pinch = null;
  const rel = e => { const r = orrCv.getBoundingClientRect(); return [e.clientX - r.left, e.clientY - r.top]; };
  orrCv.addEventListener('pointerdown', e => {
    orrCv.setPointerCapture(e.pointerId);
    pts.set(e.pointerId, rel(e));
    downAt = pts.size === 1 ? { p: rel(e), moved: false } : null;
    if (pts.size === 2) { const [a, b] = [...pts.values()]; pinch = { d: Math.hypot(a[0] - b[0], a[1] - b[1]) }; }
  });
  orrCv.addEventListener('pointermove', e => {
    const p = rel(e);
    if (!pts.has(e.pointerId)) {   // hover: a name and a pointer cursor
      const b = bodyAt(...p), id = b ? b.id : null;
      if (id !== orr.hover) { orr.hover = id; orrCv.style.cursor = b ? 'pointer' : 'grab'; orrDraw(); }
      return;
    }
    const prev = pts.get(e.pointerId);
    pts.set(e.pointerId, p);
    orr.anim = null;
    if (pts.size === 2 && pinch) {
      const [a, b] = [...pts.values()], d = Math.hypot(a[0] - b[0], a[1] - b[1]);
      orrZoom(d / pinch.d, (a[0] + b[0]) / 2, (a[1] + b[1]) / 2);
      pinch.d = d;
      return;
    }
    if (downAt && Math.hypot(p[0] - downAt.p[0], p[1] - downAt.p[1]) > 5) downAt.moved = true;
    if (downAt && downAt.moved) {
      orr.view.x -= (orr.level === 'stars' ? -1 : 1) * (p[0] - prev[0]) / orr.view.s;
      orr.view.y += (p[1] - prev[1]) / orr.view.s;
      orrDraw();
    }
  });
  const up = e => {
    pts.delete(e.pointerId);
    if (pts.size < 2) pinch = null;
    if (downAt && !downAt.moved && e.type === 'pointerup') {
      const b = bodyAt(...rel(e));
      if (b && b.kind === 'planet') orrSelect({ kind: 'planet', id: b.id });
      else if (b && b.kind === 'star' && orr.level === 'stars') {
        if (orr.sel && orr.sel.id === b.id && OBJ.get(b.id).planets.length) setLevel('planets', b.id);   // a second tap opens its planets
        else orrSelect({ kind: 'star', id: b.id });
      } else if (b && b.kind === 'star' && multiStar(orr.sys)) setLevel('stars', b.id);
      else if (!b && orr.sel) orrSelect(null);
    }
    downAt = null;
  };
  orrCv.addEventListener('pointerup', up);
  orrCv.addEventListener('pointercancel', up);
  orrCv.addEventListener('wheel', e => { e.preventDefault(); orrZoom(Math.exp(-e.deltaY * 0.0015), ...rel(e)); }, { passive: false });
}
$('#orr-back').addEventListener('click', () => exitOrrery());
// the card's button (40-ui.js systemCard, 47-shell.js shellCard): systems with more than one star or with planets
