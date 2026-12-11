// ---------- labels (HTML overlay, greedy de-cluttering), picking and hover ----------
const labelLayer = $('#labels');
const pool = [];
let labelsDirty = true;
const _p = new THREE.Vector3();
function project(v, W, H) {
  _p.copy(v).applyMatrix4(camera.matrixWorldInverse);
  if (_p.z > -camera.near) return null;            // behind the camera
  _p.applyMatrix4(camera.projectionMatrix);
  if (Math.abs(_p.x) > 1.05 || Math.abs(_p.y) > 1.05) return null;
  return { x: (_p.x + 1) / 2 * W, y: (1 - _p.y) / 2 * H, depth: -_p.z };
}
function labelEl(i) {
  while (pool.length <= i) { const d = document.createElement('div'); d.className = 'lbl'; labelLayer.appendChild(d); pool.push(d); }
  return pool[i];
}
// Label widths are measured with the same fonts the CSS uses (cache cleared when web fonts arrive).
const measureCtx = document.createElement('canvas').getContext('2d');
const widthCache = new Map();
const SERIF = 'Spectral, Georgia, "Times New Roman", serif', SANS = '"IBM Plex Sans", system-ui, -apple-system, "Segoe UI", Roboto, sans-serif';
const smallLabels = matchMedia('(max-width: 600px)');   // the CSS uses smaller map labels below 600 px
const smallLabelsOn = () => smallLabels.matches && !state.sky;   // (not in the sky view)
function labelFont(cls) {
  const s = smallLabelsOn();
  const bold = cls.includes('sel') ? '600 ' : '';
  if (cls.includes('sun')) return `italic ${s ? 13.5 : 15}px ${SERIF}`;
  if (cls.includes('guide')) return `italic ${s ? 11 : 11.5}px ${SERIF}`;
  if (cls.includes('sys')) return `${bold}${s ? 12.5 : 14}px ${SERIF}`;
  return `${bold}${s ? 11.5 : 12.5}px ${SANS}`;
}
function textWidth(t, cls) {
  const k = (smallLabelsOn() ? 's|' : '') + cls + '|' + t;
  let w = widthCache.get(k);
  if (w == null) {
    measureCtx.font = labelFont(cls);
    w = measureCtx.measureText(t + (cls.includes('unc') ? ' ?' : '')).width + 3;
    widthCache.set(k, w);
  }
  return w;
}
if (document.fonts) document.fonts.addEventListener('loadingdone', () => { widthCache.clear(); labelsDirty = true; requestRender(); });

// A cluster that holds the system's primary carries the system's name; a wide companion
// drawn on its own (Proxima) carries its own name.
function clusterLabel(anchor, shownList) {
  const s = anchor.s;
  if (anchor.o.id === s.primary && shownList.includes(anchor)) return s.name;
  return shownList.length > 1 ? s.name : shownList[0].o.name;
}
const gNames = () => state.frame === 'eq'
  ? ['0h', '2h', '4h', '6h', '8h', '10h', '12h', '14h', '16h', '18h', '20h', '22h']
  : ['l = 0°', '30°', '60°', '90°', '120°', '150°', '180°', '210°', '240°', '270°', '300°', '330°'];

// star labels at once: 42 in a desktop window; below 900 px, in proportion to the map's area
const labelBudget = (W, H) => W >= 900 ? 42 : Math.round(Math.max(8, Math.min(26, 46 * W * H / (1440 * 787))));
function updateLabels() {
  const W = stage.clientWidth, H = stage.clientHeight;
  const maxN = labelBudget(W, H);
  const cand = [], named = new Set();
  const add = (pos, text, cls, pri, dx = 9, kind = 'guide', anchor = null, ghost = false) => cand.push({ pos, text, cls, pri, dx, kind, anchor, ghost });
  // label offset clears the drawn point and its rings (same scale as the shader)
  const off = (n, size, ringed) => { const d = camera.position.distanceTo(n); return 5 + size * markerK() * Math.min(2.4, Math.max(0.62, 14 / Math.max(d, 1e-4))) / 2 + (ringed ? 8 * VIEW : 0); };
  add(new THREE.Vector3(), 'Sun', 'sun', 1e7, off(new THREE.Vector3(), sizeFromLogL(0), false));
  if (state.filters.shells) {
    const t = -1.95;   // place shell numbers on one radius, away from the Galactic-center arrow
    for (const r of shellRadii()) add(new THREE.Vector3(r * Math.cos(t), 0, -r * Math.sin(t)), state.unit === 'ly' ? `${Math.round(r * PC_LY)} ly` : `${r} pc`, 'guide', 6e5, 3);
    add(new THREE.Vector3(10 * Math.cos(t + 0.16), 0, -10 * Math.sin(t + 0.16)), state.unit === 'ly' ? '10 pc = 32.6 ly' : '10 pc', 'guide', 6.1e5, 3);
    gNames().forEach((txt, k) => { if (k % 3 === 0) { const a = k / 12 * Math.PI * 2; add(new THREE.Vector3(11.3 * Math.cos(a), 0, -11.3 * Math.sin(a)), txt, 'guide', 5e5, -10); } });
  }
  add(arrowAnchors.gc, 'toward the Galactic center', 'guide', 7e5, -60);
  add(arrowAnchors.apex, "the Sun's motion", 'guide', 7e5, -40);

  const sel = state.selected, hl = state.highlight;
  // with names off, still work out which systems would be named, to pick those that keep their rings and
  // plane lines (applyDeco in 10-scene.js): those names are placed but not shown
  const ghosts = !state.filters.labels;
  if (state.filters.labels || sel || hl || ghosts) {
    for (const [anchor, list] of clusters) {
      const shownList = list.filter(n => n.drawn);
      if (!shownList.length) continue;
      const camD = camera.position.distanceTo(anchor.base);
      const near = 600 * Math.max(0, 1 - camD / 3);
      const score = n => {
        const o = n.o, s = n.s;
        let p = 300 - o.dist.pc * 22 + (s.nakedEye ? 160 : 0) + (s.planets.confirmed ? 70 : 0) + near + Math.min(80, 30 * (s.n - 1));
        if (sel === s.id) p += 9e6;
        if (state.hover === o.id) p += 8e6;
        if (hl && (hl.has(o.id) || (n.rep && list.some(m => m.shown && hl.has(m.o.id))))) p += 5e6;
        return p;
      };
      const unc = n => isUncertain(n.o) || n.o.flags.includes('class_uncertain');
      if (expanded.has(anchor)) {
        for (const n of shownList) {
          const sl = sel === n.s.id;
          const show = state.filters.labels || sl || (hl && hl.has(n.o.id));
          if (!show && !ghosts) continue;
          add(n.pos, n.o.name, (sl ? 'sel' : '') + (unc(n) ? ' unc' : ''), score(n), off(n.pos, n.size, sl || isUncertain(n.o)), 'star', anchor, !show);
        }
      } else {
        const n = shownList[0];
        const sl = sel === n.s.id;
        const show = state.filters.labels || sl || (hl && shownList.some(m => hl.has(m.o.id)));
        if (!show && !ghosts) continue;
        add(n.pos, clusterLabel(anchor, list.filter(m => m.shown)), 'sys' + (sl ? ' sel' : '') + (unc(n) ? ' unc' : ''), score(n), off(n.pos, n.size, sl || n.multi || isUncertain(n.o)), 'star', anchor, !show);
      }
    }
  }
  shellLabels(add, off);
  cand.sort((a, b) => b.pri - a.pri);
  // keep labels clear of the controls that float over the map, and out from under an open panel or
  // Key: a label there would be hidden, yet still count toward the cap
  const sr = stage.getBoundingClientRect();
  const placed = ['#mapbtns', '#timechip', '#legend', '#panel'].map(sel => $(sel)).filter(el => el && el.offsetParent)
    .map(el => el.getBoundingClientRect()).map(r => ({ x: r.left - sr.left - 3, y: r.top - sr.top - 3, w: r.width + 6, h: r.height + 6 }));
  let k = 0, stars = 0;
  for (const c of cand) {
    const isStar = c.kind === 'star';
    if (isStar && stars >= maxN && c.pri < 5e6) continue;
    const p = project(c.pos, W, H);
    if (!p) continue;
    const w = textWidth(c.text, c.cls), h = 16, y0 = p.y - h / 2;
    // try right of the point, then (for stars) left, above and below it
    const spots = c.kind === 'star'
      ? [[p.x + c.dx, y0], [p.x - c.dx - w, y0], [p.x - w / 2, y0 - c.dx - 4], [p.x - w / 2, y0 + c.dx + 4]]
      : [[p.x + c.dx, y0]];
    let r = null;
    for (const [x, y] of spots) {
      const t = { x, y, w, h };
      if (x < 2 || x + w > W - 2 || y < 2 || y + h > H - 2) continue;
      if (placed.some(q => t.x < q.x + q.w && t.x + t.w > q.x && t.y < q.y + q.h && t.y + t.h > q.y)) continue;
      r = t; break;
    }
    if (!r) continue;
    const { x, y } = r;
    placed.push(r);
    if (c.anchor) named.add(c.anchor);
    if (isStar) stars++;
    if (c.ghost) continue;   // placed only to pick the systems that keep their rings and lines
    const el = labelEl(k++);
    if (el.textContent !== c.text) el.textContent = c.text;
    const cls = 'lbl ' + c.cls;
    if (el.className !== cls) el.className = cls;
    el.style.transform = `translate(${x.toFixed(1)}px, ${y.toFixed(1)}px)`;
    el.style.display = '';
  }
  for (let i = k; i < pool.length; i++) pool[i].style.display = 'none';
  namedAnchors = named;
}

// ---------- picking ----------
function nodeAt(x, y) {
  const W = stage.clientWidth, H = stage.clientHeight;
  let best = null, bestD = Infinity;
  for (const n of nodes) {
    if (!n.drawn) continue;
    const p = project(n.pos, W, H);
    if (!p) continue;
    const d = Math.hypot(p.x - x, p.y - y);
    const lim = Math.max(15, n.size * 0.8 + 8);
    if (d < lim && d - n.size * 0.3 < bestD) { best = n; bestD = d - n.size * 0.3; }
  }
  return best || shellAt(x, y);
}
function onPick(x, y) {
  if (state.sky) return skyPick(x, y);
  const n = nodeAt(x, y);
  if (n) selectSystem(n.s.id, { object: n.o.id, fly: true });
}
const tip = $('#tip');
function setTip(n, x, y) {
  if (!n) { tip.hidden = true; return; }
  const o = n.o;
  const extra = [o.sptype ? esc(o.sptype) : (GROUP_LABEL[o.group] || 'class unknown'), o.census === 'candidate' ? 'census candidate' : '',
    o.shell ? (shellUncertain(o) ? '10–20 pc layer, on the edge of 20 pc' : '10–20 pc layer') : isUncertain(o) && o.census !== 'candidate' ? 'on the edge of 10 pc' : ''].filter(Boolean).join(' · ');
  tip.innerHTML = `<b>${esc(o.name)}</b><br>${distText(o.dist.pc)} · ${extra}`;
  tip.hidden = false;
  const W = stage.clientWidth;
  tip.style.left = Math.min(W - 270, x + 14) + 'px';
  tip.style.top = (y + 14) + 'px';
}
let hoverEv = null;
function queueHover(e) {
  if (!hoverEv) requestAnimationFrame(() => {
    const r = canvas.getBoundingClientRect(), x = hoverEv.clientX - r.left, y = hoverEv.clientY - r.top;
    hoverEv = null;
    if (state.sky) { skyTip(skyEntryAt(x, y), x, y); canvas.style.cursor = ''; return; }
    const n = nodeAt(x, y);
    const id = n ? n.o.id : null;
    if (id !== state.hover) { state.hover = id; labelsDirty = true; requestRender(); }
    canvas.style.cursor = n ? 'pointer' : '';
    setTip(n, x, y);
  });
  hoverEv = e;
}
