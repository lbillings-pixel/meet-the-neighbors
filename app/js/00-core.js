// Meet the Neighbors — core: data, formatting, color and size scales.
// All app/js files are concatenated (in name order) into one module by pipeline/build.py.
import * as THREE from 'three';

const D = JSON.parse(document.getElementById('neighborhood-data').textContent);
const OBJ = new Map(D.objects.map(o => [o.id, o]));
const SYS = new Map(D.systems.map(s => [s.id, s]));
const PL = new Map(D.planets.map(p => [p.id, p]));
const DR4 = D.dr4;
const PC_LY = D.meta.conventions.pc_to_ly.value;
const NAKED_V = D.meta.conventions.naked_eye_V.value;
const PC_PER_KYR = D.meta.motion.pcPerKyr;     // 1 km/s for 1000 years, in pc
const WINDOW_KYR = D.meta.motion.windowKyr;    // the time slider's range, ± thousand years
const BUILT_YEAR = +D.meta.built.slice(0, 4);
const motionQuery = matchMedia('(prefers-reduced-motion: reduce)');
const reduced = () => motionQuery.matches;

const $ = (s, el = document) => el.querySelector(s);
const $$ = (s, el = document) => [...el.querySelectorAll(s)];
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));

const store = {
  get(k, d) { try { const v = localStorage.getItem('mtn:' + k); return v == null ? d : JSON.parse(v); } catch { return d; } },
  set(k, v) { try { localStorage.setItem('mtn:' + k, JSON.stringify(v)); } catch { /* storage unavailable */ } },
};

// ---------- state shared by all modules ----------
const state = {
  unit: store.get('unit', 'ly'),          // 'ly' | 'pc'
  frame: store.get('frame', 'gal'),       // 'gal' | 'eq'
  filters: Object.assign({
    groups: { OK: true, M: true, L: true, T: true, Y: true, WD: true, BD: true },
    planets: 'any',        // any | some | confirmed
    naked: false,
    mult: 'any',           // any | single | multiple
    candidates: false,     // census candidates (Reylé "candidate" list)
    dr4: false,            // Gaia DR4 companion-signal layer
    pins: true, shells: true, labels: true,
    shell20: false,        // the 10–20 pc layer (47-shell.js)
  }, store.get('filters', {})),
  selected: null,          // system id
  hover: null,             // object id
  highlight: null,         // Set of object ids (tour)
  panel: null,             // 'system' | 'census' | 'filters' | 'tour' | 'about' | 'time'
  dark: true,
  t: 0,                    // time from now, thousand years (positions over time)
  sky: null,               // system id while showing the sky as seen from it
  orrery: null,            // system id while the Orrery (65-orrery.js) is open
};
const saveFilters = () => store.set('filters', state.filters);

// ---------- formatting ----------
const fmt = (v, d = 2) => v == null || !isFinite(v) ? '—' : (+v).toFixed(d);
function sig(v, n = 3) {
  if (v == null || !isFinite(v)) return '—';
  if (v === 0) return '0';
  const d = Math.max(0, n - 1 - Math.floor(Math.log10(Math.abs(v))));
  return (+v).toFixed(Math.min(d, 6));
}
function distText(pc, unit = state.unit, digits) {
  if (pc == null) return '—';
  const v = unit === 'ly' ? pc * PC_LY : pc;
  const d = digits ?? (v < 10 ? 2 : 1);
  return `${v.toFixed(d)} ${unit}`;
}
function distRange(o, unit = state.unit) {
  const { pc, lo, hi } = o.dist;
  if (lo == null || hi == null) return '';
  const k = unit === 'ly' ? PC_LY : 1;
  const e = (hi - lo) / 2 * k;
  if (e <= 0) return '';
  const d = Math.max(0, Math.min(4, 1 - Math.floor(Math.log10(e))));
  return `± ${e.toFixed(d)}`;
}
const lyOf = o => o.dist.pc * PC_LY;
// thousand years from now -> "27,800 years from now" / "27,800 years ago" / "now"
function yearsText(tk) {
  const y = Math.round(Math.abs(tk) * 1000 / 100) * 100;
  if (!y) return 'now';
  return `${y.toLocaleString('en-US')} years ${tk > 0 ? 'from now' : 'ago'}`;
}

// A reference string (bibcode, DOI, arXiv id, URL) -> link HTML. Unknown text stays text.
function refLink(r) {
  if (!r) return '';
  if (typeof r === 'object' && r.url) return `<a href="${esc(r.url)}" rel="noopener noreferrer">${esc(r.text || r.url)}</a>`;
  const s = String(r).trim();
  let m;
  if ((m = s.match(/^doi:\s*(10\.\S+)$/i)) || (m = s.match(/^(10\.\d{4,9}\/\S+)$/)))
    return `<a href="https://doi.org/${esc(m[1])}" rel="noopener noreferrer">doi:${esc(m[1])}</a>`;
  if ((m = s.match(/^arXiv:\s*(\d{4}\.\d{4,5})(v\d+)?$/i)))
    return `<a href="https://arxiv.org/abs/${esc(m[1])}" rel="noopener noreferrer">arXiv:${esc(m[1])}</a>`;
  if (/^\d{4}[A-Za-z&.][A-Za-z0-9&.]{13,14}[A-Z.]$/.test(s) && s.length === 19)
    return `<a href="https://ui.adsabs.harvard.edu/abs/${encodeURIComponent(s)}/abstract" rel="noopener noreferrer">${esc(s)}</a>`;
  if (/^https:\/\//.test(s)) return `<a href="${esc(s)}" rel="noopener noreferrer">${esc(s.replace(/^https:\/\//, ''))}</a>`;
  return esc(s);
}
// Provenance codes written by the pipeline -> readable text with links.
function srcText(src) {
  if (!src) return 'unknown';
  const [kind, ...rest] = String(src).split(':');
  const tail = rest.join(':');
  const NSD = { lin: 'linear model', acc: 'acceleration model', jrk: 'jerk model' };
  switch (kind) {
    case 'gaiadr4_nsd':
      return `Gaia DR4 nearest-stars table${NSD[tail] ? ', ' + NSD[tail] : tail ? ', ' + esc(tail) : ''} (${refLink('arXiv:2612.03619')})`;
    case 'gaiadr4_gaia_source': return 'Gaia DR4 main catalog, parallax bias-corrected';
    case 'gaiadr4_bright': return 'Gaia DR4 bright-star astrometry';
    case 'reyle2023': return `10 pc census (Reylé et al.), citing ${refLink(tail) || 'no reference'}`;
    case 'curated': return `curated override, ${refLink(tail)}`;
    case 'addition': return `hand-added, ${refLink(tail)}`;
    case 'nasa_exoplanet_archive': return 'NASA Exoplanet Archive (pscomppars)';
    default: return esc(src);
  }
}

// ---------- color: effective temperature -> sRGB ----------
// Blackbody-like colors for T >= 2000 K (approximation of the CIE blackbody locus, as
// used by planetarium software). Below ~2000 K, where light is mostly infrared and true
// color is meaningless to the eye, we continue with a false-color ramp (red -> magenta ->
// violet) chosen for contrast. The legend says so.
function bbRGB(t) {
  const x = t / 100;
  let r, g, b;
  if (x <= 66) { r = 255; g = 99.47 * Math.log(x) - 161.12; }
  else { r = 329.7 * Math.pow(x - 60, -0.1332); g = 288.12 * Math.pow(x - 60, -0.0755); }
  if (x >= 66) b = 255; else if (x <= 19) b = 0; else b = 138.52 * Math.log(x - 10) - 305.04;
  const c = v => Math.min(255, Math.max(0, v)) / 255;
  return [c(r), c(g), c(b)];
}
const COOL = [[300, [0.50, 0.42, 0.95]], [700, [0.66, 0.36, 0.88]], [1300, [0.86, 0.33, 0.62]], [2000, [0.98, 0.42, 0.30]]];
function teffRGB(t) {
  if (t >= 2400) {
    const c = bbRGB(Math.min(t, 40000));
    return c.map(v => 0.18 + 0.82 * v);   // lift the reds so M dwarfs stay readable on ink
  }
  if (t >= 2000) {               // blend into the ramp
    const a = bbRGB(2400).map(v => 0.18 + 0.82 * v), b = COOL[3][1], f = (t - 2000) / 400;
    return a.map((v, i) => b[i] + (v - b[i]) * f);
  }
  if (t <= COOL[0][0]) return COOL[0][1];
  for (let i = 1; i < COOL.length; i++) {
    if (t <= COOL[i][0]) {
      const [t0, c0] = COOL[i - 1], [t1, c1] = COOL[i], f = (t - t0) / (t1 - t0);
      return c0.map((v, k) => v + (c1[k] - v) * f);
    }
  }
  return COOL[3][1];
}
// Class-typical Teff, used only for color when an object has no temperature (shown as such).
const GROUP_TEFF = { OK: 5500, M: 3200, L: 1800, T: 1000, Y: 400, WD: 8000, BD: 1200 };
const GROUP_LABEL = { OK: 'O–K stars', M: 'M dwarfs', L: 'L dwarfs', T: 'T dwarfs', Y: 'Y dwarfs', WD: 'White dwarfs', BD: 'Brown dwarfs, type unknown' };
const GROUP_ORDER = ['OK', 'M', 'L', 'T', 'Y', 'WD', 'BD'];
const teffOf = o => (o.teff && o.teff.v) || GROUP_TEFF[o.group] || 3000;
const cssRGB = c => `rgb(${c.map(v => Math.round(v * 255)).join(',')})`;

// ---------- size: luminosity (log scale) ----------
// Objects without a luminosity are drawn hollow, at the median size of their class in this
// sample (or the smallest size if no member of the class has one). Nothing is invented.
const GROUP_LOGL = {};
for (const g of GROUP_ORDER) {
  const v = D.objects.filter(o => o.group === g && o.lum && o.lum.v > 0).map(o => Math.log10(o.lum.v)).sort((a, b) => a - b);
  GROUP_LOGL[g] = v.length ? v[Math.floor(v.length / 2)] : null;
}
const sizeFromLogL = l => Math.max(2.2, Math.min(13, 2.2 + 1.2 * (l + 7)));
const hasLum = o => !!(o.lum && o.lum.v > 0);
const sizeOf = o => hasLum(o) ? sizeFromLogL(Math.log10(o.lum.v))
  : GROUP_LOGL[o.group] != null ? sizeFromLogL(GROUP_LOGL[o.group]) : 2.2;
