// ---------- scene: renderer, stars, plane, shells, sphere, arrows ----------
const canvas = $('#sky');
const stage = $('#stage');
let renderer;
try {
  renderer = new THREE.WebGLRenderer({ canvas, antialias: true, powerPreference: 'high-performance' });
} catch (e) {
  $('#loading').textContent = 'This map needs WebGL, which is not available in this browser.';
  throw e;
}
renderer.setPixelRatio(Math.min(devicePixelRatio || 1, 2));
// Colors here are plain sRGB values written straight to the screen (no linear workflow).
THREE.ColorManagement.enabled = false;
renderer.outputColorSpace = THREE.LinearSRGBColorSpace;
const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(45, 1, 0.001, 500);
let needsRender = true;
const requestRender = () => { needsRender = true; };

// Galactic (x to the Galactic center, y toward rotation, z to the north Galactic pole), or ICRS,
// mapped to three.js (y up): display = (x, z, -y). Handedness is preserved.
const GAL2EQ = D.meta.galToIcrs;
function toDisplay(v, out = new THREE.Vector3()) {
  let [x, y, z] = v;
  if (state.frame === 'eq') {
    const m = GAL2EQ;
    [x, y, z] = [m[0][0] * x + m[0][1] * y + m[0][2] * z, m[1][0] * x + m[1][1] * y + m[1][2] * z, m[2][0] * x + m[2][1] * y + m[2][2] * z];
  }
  return out.set(x, z, -y);
}

// ---------- nodes: one per object; members within 60" of their system's primary share its position ----------
function angSepArcsec(a, b) {
  const r = Math.PI / 180, d1 = a.dec * r, d2 = b.dec * r;
  const h = Math.sin((d2 - d1) / 2) ** 2 + Math.cos(d1) * Math.cos(d2) * Math.sin((b.ra - a.ra) * r / 2) ** 2;
  return 2 * Math.asin(Math.min(1, Math.sqrt(h))) / r * 3600;
}
const nodes = D.objects.map((o, i) => ({ o, i, s: SYS.get(o.system), anchor: null, base: new THREE.Vector3(), pos: new THREE.Vector3(),
  shown: true, drawn: false, rep: false, color: teffRGB(teffOf(o)), size: sizeOf(o) }));
const NODE = new Map(nodes.map(n => [n.o.id, n]));
const clusters = new Map();   // anchor node -> member nodes
for (const s of D.systems) {
  const p = NODE.get(s.primary);
  for (const id of s.members) {
    const n = NODE.get(id);
    n.anchor = (n === p || angSepArcsec(n.o.astrometry, p.o.astrometry) < 60) ? p : n;
    if (!clusters.has(n.anchor)) clusters.set(n.anchor, []);
    clusters.get(n.anchor).push(n);
  }
}
for (const list of clusters.values()) list.sort((a, b) => (a.o.id === a.s.primary ? -1 : 0) - (b.o.id === b.s.primary ? -1 : 0) || a.o.name.localeCompare(b.o.name));
const isUncertain = o => o.census === 'candidate' || o.flags.includes('on_edge') || o.flags.includes('beyond_10pc') || o.flags.includes('edge_20pc');

// Position of an anchor at time state.t: today's position plus its system's velocity times t.
function xyzAt(o, t = state.t) {
  const m = SYS.get(o.system).motion, x = o.xyz;
  if (!t || !m) return x;
  const k = t * PC_PER_KYR;
  return [x[0] + m.v[0] * k, x[1] + m.v[1] * k, x[2] + m.v[2] * k];
}
function placeNodes() {
  for (const n of nodes) toDisplay(xyzAt(n.anchor.o), n.base);
  for (const n of nodes) n.pos.copy(n.base);
  placeShell();
}

// ---------- filters ----------
function systemPasses(s) {
  const f = state.filters;
  if (f.planets === 'some' && !(s.planets.confirmed + s.planets.candidate + s.planets.disputed)) return false;
  if (f.planets === 'confirmed' && !s.planets.confirmed) return false;
  if (f.naked && !s.nakedEye) return false;
  if (f.mult === 'single' && s.n !== 1) return false;
  if (f.mult === 'multiple' && s.n < 2) return false;
  return true;
}
function objectPasses(o) {
  const f = state.filters;
  if (!f.groups[o.group]) return false;
  if (o.census === 'candidate' && !f.candidates) return false;
  return systemPasses(SYS.get(o.system));
}
function applyFilters() {
  for (const n of nodes) n.shown = objectPasses(n.o);
  rebuildPins();
  rebuildDr4();
  shellApplyFilters();
  requestRender();
}

// ---------- star points ----------
const N = nodes.length;
const gStars = new THREE.BufferGeometry();
const aPos = new Float32Array(N * 3), aCol = new Float32Array(N * 3), aSize = new Float32Array(N), aAlpha = new Float32Array(N), aFlags = new Float32Array(N);
gStars.setAttribute('position', new THREE.BufferAttribute(aPos, 3));
gStars.setAttribute('aColor', new THREE.BufferAttribute(aCol, 3));
gStars.setAttribute('aSize', new THREE.BufferAttribute(aSize, 1));
gStars.setAttribute('aAlpha', new THREE.BufferAttribute(aAlpha, 1));
gStars.setAttribute('aFlags', new THREE.BufferAttribute(aFlags, 1));
const aDeco = new Float32Array(N).fill(1);   // 0..1: how much of its multiple-system ring a star shows (applyDeco)
gStars.setAttribute('aDeco', new THREE.BufferAttribute(aDeco, 1));
gStars.boundingSphere = new THREE.Sphere(new THREE.Vector3(), 1000);
const FLAG = { MULTI: 1, UNCERTAIN: 2, SELECTED: 4, HOVER: 8, HOLLOW: 16, HIGHLIGHT: 32 };
const starUniforms = { uPx: { value: renderer.getPixelRatio() }, uRef: { value: 14 }, uView: { value: 1 }, uDark: { value: 1 },
  uAccent: { value: new THREE.Color('#ff6f61') }, uInk: { value: new THREE.Color('#141a24') }, uCand: { value: new THREE.Color('#f0c060') } };
const starMat = new THREE.ShaderMaterial({
  uniforms: starUniforms, transparent: true, depthWrite: false, depthTest: false,
  vertexShader: `
    uniform float uPx; uniform float uRef; uniform float uView;
    attribute float aSize; attribute vec3 aColor; attribute float aAlpha; attribute float aFlags; attribute float aDeco;
    varying vec3 vColor; varying float vAlpha; varying float vFlags; varying float vS; varying float vT; varying float vDeco;
    void main() {
      vec4 mv = modelViewMatrix * vec4(position, 1.0);
      gl_Position = projectionMatrix * mv;
      float d = max(-mv.z, 1e-4);
      float s = aSize * clamp(uRef / d, 0.62, 2.4) * (0.4 + 0.6 * uView);   // markerK(): smaller dots on small screens
      if (mod(floor(aFlags / 16.0), 2.0) > 0.5) s = max(s, 5.0);
      float t = s + 26.0;
      gl_PointSize = t * uPx;
      vColor = aColor; vAlpha = aAlpha; vFlags = aFlags; vS = s; vT = t; vDeco = aDeco;
      if (aAlpha <= 0.0) gl_Position = vec4(2.0, 2.0, 2.0, 1.0);
    }`,
  fragmentShader: `
    uniform float uDark; uniform vec3 uAccent; uniform vec3 uInk; uniform vec3 uCand; uniform float uView;
    varying vec3 vColor; varying float vAlpha; varying float vFlags; varying float vS; varying float vT; varying float vDeco;
    bool bit(float f, float b) { return mod(floor(floor(f + 0.5) / b + 0.001), 2.0) > 0.5; }   // varyings are not exact: round first
    float ring(float r, float R, float w) { return 1.0 - smoothstep(w * 0.5, w * 0.5 + 0.9, abs(r - R)); }
    void main() {
      vec2 p = gl_PointCoord * 2.0 - 1.0;
      float r = length(p) * vT * 0.5;           // distance from center in CSS px
      float R = vS * 0.5;
      vec3 col = uDark > 0.5 ? vColor : vColor * 0.78;
      float core = 1.0 - smoothstep(R - 0.7, R + 0.7, r);
      if (bit(vFlags, 16.0)) core *= smoothstep(R - 2.2, R - 1.2, r);   // hollow: luminosity unknown
      float a = core;
      vec3 c = col;
      if (uDark < 0.5) { float rim = smoothstep(R - 1.6, R - 0.6, r) * core; c = mix(c, uInk, rim * 0.75); }
      if (uDark > 0.5) { float halo = 0.22 * (0.55 + 0.45 * uView) * exp(-pow(max(r - R, 0.0) / (R * 0.8 + 1.5 * uView), 2.0)) * step(R, r) * (1.0 - smoothstep(vT * 0.5 - 6.0, vT * 0.5, r)); a = max(a, halo); }
      float R2 = R + 4.0 * uView;   // rings sit closer to the dot on small screens
      if (bit(vFlags, 1.0)) {   // multiple system: only when named, selected or close (vDeco: applyDeco)
        float m = ring(r, R2, 0.8) * 0.55 * vDeco; c = mix(c, uDark > 0.5 ? vec3(0.85) : uInk, m / max(a + m, 1e-3)); a = max(a, m); R2 += 3.5 * uView * vDeco; }
      if (bit(vFlags, 2.0)) {
        float ang = atan(p.y, p.x);
        float dash = step(0.5, fract(ang / 6.2831853 * 12.0));
        float m = ring(r, max(R2, 4.6), 1.0) * dash * vDeco;   // never so small that the dashes run together
        c = mix(c, uCand, m / max(a + m, 1e-3)); a = max(a, m);
      }
      if (bit(vFlags, 32.0)) { float m = ring(r, R + 9.0 * max(uView, 0.75), 1.2) * 0.8; c = mix(c, uDark > 0.5 ? vec3(1.0) : uInk, m / max(a + m, 1e-3)); a = max(a, m); }
      if (bit(vFlags, 4.0) || bit(vFlags, 8.0)) { float m = ring(r, R + 10.5 * max(uView, 0.75), 1.6); c = mix(c, uAccent, m / max(a + m, 1e-3)); a = max(a, m); }
      a *= vAlpha;
      if (a < 0.01) discard;
      gl_FragColor = vec4(c, a);
    }`,
});
const stars = new THREE.Points(gStars, starMat);
stars.renderOrder = 10;
stars.frustumCulled = false;
scene.add(stars);

// Sun at the origin
const gSun = new THREE.BufferGeometry();
gSun.setAttribute('position', new THREE.BufferAttribute(new Float32Array([0, 0, 0]), 3));
gSun.setAttribute('aColor', new THREE.BufferAttribute(new Float32Array(teffRGB(5772)), 3));
gSun.setAttribute('aSize', new THREE.BufferAttribute(new Float32Array([sizeFromLogL(0)]), 1));
gSun.setAttribute('aAlpha', new THREE.BufferAttribute(new Float32Array([1]), 1));
gSun.setAttribute('aFlags', new THREE.BufferAttribute(new Float32Array([0]), 1));
gSun.setAttribute('aDeco', new THREE.BufferAttribute(new Float32Array([1]), 1));
const sunPoint = new THREE.Points(gSun, starMat);
sunPoint.renderOrder = 11;
sunPoint.frustumCulled = false;
scene.add(sunPoint);

// Per-frame: positions (cluster expansion near the camera), flags, alpha.
const EXPAND_DIST = 1.4;   // pc: clusters closer than this to the camera fan out
const _v = new THREE.Vector3(), _right = new THREE.Vector3(), _up = new THREE.Vector3();
const expanded = new Set();
function updateStars() {
  const H = stage.clientHeight || 600;
  const pxToWorldAt1 = 2 * Math.tan(camera.fov * Math.PI / 360) / H;
  _right.setFromMatrixColumn(camera.matrixWorld, 0);
  _up.setFromMatrixColumn(camera.matrixWorld, 1);
  const sel = state.selected, hov = state.hover, hl = state.highlight;
  expanded.clear();
  for (const n of nodes) { n.drawn = false; n.rep = false; }
  for (const [anchor, list] of clusters) {
    const shown = list.filter(n => n.shown);
    if (!shown.length) {           // ghost of a filtered-out system, for context
      const n = list[0]; n.pos.copy(n.base); n.rep = true;
      continue;
    }
    const d = camera.position.distanceTo(anchor.base);
    if (shown.length > 1 && d < EXPAND_DIST) {
      expanded.add(anchor);
      const rad = d * pxToWorldAt1 * Math.min(34, 18 + 4 * shown.length);
      shown.forEach((n, k) => {
        const th = Math.PI / 2 + 2 * Math.PI * k / shown.length;
        n.pos.copy(anchor.base).addScaledVector(_right, Math.cos(th) * rad).addScaledVector(_up, Math.sin(th) * rad);
        n.drawn = true;
      });
    } else {
      const rep = shown[0];
      rep.pos.copy(anchor.base); rep.drawn = true; rep.rep = true;
      rep.multi = shown.length > 1;
    }
  }
  for (const n of nodes) {
    const i = n.i, o = n.o;
    aPos[i * 3] = n.pos.x; aPos[i * 3 + 1] = n.pos.y; aPos[i * 3 + 2] = n.pos.z;
    aCol[i * 3] = n.color[0]; aCol[i * 3 + 1] = n.color[1]; aCol[i * 3 + 2] = n.color[2];
    aSize[i] = n.size;
    let fl = 0;
    if (n.drawn) {
      if (n.rep && n.multi && !expanded.has(n.anchor)) fl |= FLAG.MULTI;
      if (isUncertain(o)) fl |= FLAG.UNCERTAIN;
      if (sel && o.system === sel) fl |= FLAG.SELECTED;
      if (hov === o.id) fl |= FLAG.HOVER;
      if (!hasLum(o)) fl |= FLAG.HOLLOW;
      // a collapsed representative stands for every shown member of its cluster
      const lit = hl && (hl.has(o.id) || (n.rep && clusters.get(n.anchor).some(m => m.shown && hl.has(m.o.id))));
      if (lit) fl |= FLAG.HIGHLIGHT;
      let al = hl && !lit ? 0.45 : 1;
      if (state.t) {   // away from now: faint if outside 10 pc, fainter still if only sky motion is known
        if (n.anchor.base.length() > 10) al *= 0.3;
        const m = n.s.motion;
        if (!m || !m.rv) al *= 0.5;
      }
      aAlpha[i] = al;
    } else {
      aAlpha[i] = n.rep ? 0.13 : 0;   // ghost for filtered-out systems
    }
    aFlags[i] = fl;
  }
  for (const k of ['position', 'aColor', 'aSize', 'aAlpha', 'aFlags']) gStars.attributes[k].needsUpdate = true;
  updateShellOverlay();
}

// ---------- guides: pins, plane shells, sphere, longitude ticks, arrows ----------
const guide = new THREE.Group();
scene.add(guide);
const lineMat = (o, vertexColors = false) => new THREE.LineBasicMaterial({ color: 0xc8d4ea, transparent: true, opacity: o, depthWrite: false, vertexColors });
const mats = { pinUp: lineMat(0.30, true), pinDown: lineMat(0.16, true),   // pins: per-vertex alpha (applyDeco)
  shell: lineMat(0.20), edge: lineMat(0.42), tick: lineMat(0.35), arrow: lineMat(0.6) };
let pinsUp, pinsDown, shells, ticks, arrows;
const footMat = new THREE.ShaderMaterial({ transparent: true, depthWrite: false,
  uniforms: { uPx: { value: renderer.getPixelRatio() }, uCol: { value: new THREE.Color(0xc8d4ea) }, uA: { value: 0.45 } },
  vertexShader: `uniform float uPx; attribute float aA; varying float vA; void main(){ vA = aA; gl_Position = projectionMatrix * modelViewMatrix * vec4(position,1.); gl_PointSize = 3.0 * uPx; }`,
  fragmentShader: `uniform vec3 uCol; uniform float uA; varying float vA; void main(){ float r = length(gl_PointCoord * 2.0 - 1.0); if (r > 1.0 || vA <= 0.0) discard; gl_FragColor = vec4(uCol, uA * (1.0 - smoothstep(0.6, 1.0, r)) * vA); }` });

let pinSets = { up: [], dn: [], feet: [] };   // the system behind each line and foot, in drawing order (applyDeco)
function rebuildPins() {
  if (pinsUp) {   // (the feet's geometry too: rebuilt on every frame while time plays)
    guide.remove(pinsUp, pinsDown); pinsUp.geometry.dispose(); pinsDown.geometry.dispose(); pinsUp.children[0].geometry.dispose();
  }
  const up = [], dn = [], feet = [], aUp = [], aDn = [], aFeet = [];
  for (const [anchor, list] of clusters) {
    if (!list.some(n => n.shown)) continue;
    const p = anchor.base, isUp = p.y >= 0;
    (isUp ? up : dn).push(p.x, p.y, p.z, p.x, 0, p.z);
    (isUp ? aUp : aDn).push(anchor);
    feet.push(p.x, 0, p.z); aFeet.push(anchor);
  }
  // per-vertex RGBA: white (the material sets the color) and the system's current share of its line (applyDeco)
  const rgba = anchors => { const a = new Float32Array(anchors.length * 8).fill(1); anchors.forEach((an, k) => { a[k * 8 + 3] = a[k * 8 + 7] = an.deco ?? 1; }); return a; };
  const mk = (a, anchors, m) => { const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(a, 3)); g.setAttribute('color', new THREE.BufferAttribute(rgba(anchors), 4)); const l = new THREE.LineSegments(g, m); l.frustumCulled = false; return l; };
  pinsUp = mk(up, aUp, mats.pinUp); pinsDown = mk(dn, aDn, mats.pinDown);
  const gf = new THREE.BufferGeometry(); gf.setAttribute('position', new THREE.Float32BufferAttribute(feet, 3));
  gf.setAttribute('aA', new THREE.BufferAttribute(new Float32Array(aFeet.map(an => an.deco ?? 1)), 1));
  pinsUp.add(new THREE.Points(gf, footMat));
  pinSets = { up: aUp, dn: aDn, feet: aFeet };
  guide.add(pinsUp, pinsDown);
  pinsUp.visible = pinsDown.visible = state.filters.pins;
}

// ---------- rings and plane lines ----------
// Rings (for multiple systems and for uncertain objects) and lines down to the plane are drawn only for
// systems that are named on screen (or would be, with names off), selected, hovered or highlighted, for
// census candidates while that filter shows them, and for systems close to the camera. "Close" grows with
// the camera's distance from the Sun (decoReach), so zooming in from Overview brings them back for the
// front of the sphere first.
const DECO_MIN = 6;             // pc: the reach never shrinks below this, for close-ups
let namedAnchors = new Set();   // systems named by the last label placement (or, with names off, that would be)
// [full, none]: camera distances within which a system keeps its rings and line fully, and beyond which not at
// all. At Overview the reach stops just short of the nearest point of the sphere on any screen (the camera is
// fitRadius() from the Sun there, so that point is fitRadius() - 10 pc away), leaving only named systems.
function decoReach() {
  const fit = fitRadius();
  const share = Math.max(0.3, 1 - 10 / fit - 0.05);
  const far = Math.max(DECO_MIN, share * camera.position.length());
  return [0.8 * far, far];
}
// Changes fade over DECO_FADE ms (at once with reduced motion). A system's strength: anchor.decoT is where it is
// heading, anchor.deco what is drawn; a system seen for the first time starts at its target, so nothing fades in
// at load.
const DECO_FADE = 300;
let decoLast = 0, decoFading = false;
// Every rendered frame, not only when labels move: pins are rebuilt and flags rewritten without a label update.
// Returns whether a fade is still under way, so that the frame loop draws the next frame too.
function applyDeco(now) {
  const sel = state.selected, hov = state.hover, hl = state.highlight, cam = camera.position;
  const cand = state.filters.candidates;   // shown on request: keep them marked
  const [near, far] = decoReach();
  // this frame's share of a fade: the time since the last frame, capped so that a fade starting after a pause
  // is still seen
  const step = motionQuery.matches ? 1 : Math.min(Math.max(now - decoLast, 0), 50) / DECO_FADE;
  decoLast = now;
  let changed = false, fading = false;
  for (const [anchor, list] of clusters) {
    let k = 1;
    if (!namedAnchors.has(anchor) && anchor.o.system !== sel
        && !list.some(m => m.o.id === hov || (hl && hl.has(m.o.id)) || (cand && m.o.census === 'candidate')))
      k = 1 - THREE.MathUtils.smoothstep(cam.distanceTo(anchor.base), near, far);
    anchor.decoT = k;
    const d = anchor.deco;
    const v = d === undefined || Math.abs(k - d) <= step ? k : d + Math.sign(k - d) * step;
    if (v !== d) { anchor.deco = v; changed = true; }
    if (v !== k) fading = true;
  }
  decoFading = fading;
  if (changed) writeDeco();
  return fading;
}
function writeDeco() {
  for (const n of nodes) aDeco[n.i] = n.anchor.deco;
  gStars.attributes.aDeco.needsUpdate = true;
  if (!pinsUp) return;
  const lines = (obj, anchors) => { const c = obj.geometry.attributes.color; anchors.forEach((an, k) => { c.array[k * 8 + 3] = c.array[k * 8 + 7] = an.deco; }); c.needsUpdate = true; };
  lines(pinsUp, pinSets.up); lines(pinsDown, pinSets.dn);
  const f = pinsUp.children[0].geometry.attributes.aA;
  pinSets.feet.forEach((an, k) => { f.array[k] = an.deco; }); f.needsUpdate = true;
}

const circle = (r, seg = 256) => { const a = []; for (let i = 0; i <= seg; i++) { const t = i / seg * Math.PI * 2; a.push(r * Math.cos(t), 0, -r * Math.sin(t)); } return a; };
const shellRadii = () => state.unit === 'ly' ? [5, 10, 15, 20, 25, 30].map(v => v / PC_LY) : [2, 4, 6, 8];
function rebuildShells() {
  if (shells) { guide.remove(shells); shells.traverse(o => o.geometry && o.geometry.dispose()); }
  shells = new THREE.Group();
  for (const r of shellRadii()) {
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(circle(r), 3));
    shells.add(new THREE.Line(g, mats.shell));
  }
  const ge = new THREE.BufferGeometry(); ge.setAttribute('position', new THREE.Float32BufferAttribute(circle(10), 3));
  shells.add(new THREE.Line(ge, mats.edge));
  shells.visible = state.filters.shells;
  guide.add(shells);
}
function rebuildTicks() {
  if (ticks) { guide.remove(ticks); ticks.geometry.dispose(); }
  const a = [];
  for (let k = 0; k < 24; k++) {
    const t = k / 24 * Math.PI * 2, c = Math.cos(t), s = -Math.sin(t), r1 = k % 6 === 0 ? 10.7 : 10.3;
    a.push(10 * c, 0, 10 * s, r1 * c, 0, r1 * s);
  }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(a, 3));
  ticks = new THREE.LineSegments(g, mats.tick);
  guide.add(ticks);
}
// The 10 pc sphere: a faint rim-lit shell.
const sphereMat = new THREE.ShaderMaterial({
  transparent: true, depthWrite: false, uniforms: { uCol: { value: new THREE.Color(0xc8d4ea) }, uA: { value: 0.10 } },
  vertexShader: `varying float vF; void main(){ vec4 mv = modelViewMatrix * vec4(position,1.); vec3 n = normalize(normalMatrix * normal); vF = 1.0 - abs(dot(n, normalize(-mv.xyz))); gl_Position = projectionMatrix * mv; }`,
  fragmentShader: `uniform vec3 uCol; uniform float uA; varying float vF; void main(){ gl_FragColor = vec4(uCol, uA * pow(vF, 3.0)); }`,
});
const sphere = new THREE.Mesh(new THREE.SphereGeometry(10, 96, 48), sphereMat);
sphere.renderOrder = 1;
scene.add(sphere);

const GC_DIR = [1, 0, 0];
const APEX_DIR = D.meta.apex.unit;
const arrowAnchors = {};
function rebuildArrows() {
  if (arrows) { guide.remove(arrows); arrows.geometry.dispose(); }
  const a = [];
  for (const [key, v] of [['gc', GC_DIR], ['apex', APEX_DIR]]) {
    const d = toDisplay(v).normalize();
    const p0 = d.clone().multiplyScalar(10.9), p1 = d.clone().multiplyScalar(13.2);
    const side = new THREE.Vector3().crossVectors(d, Math.abs(d.y) > 0.9 ? new THREE.Vector3(1, 0, 0) : new THREE.Vector3(0, 1, 0)).normalize();
    const back = p1.clone().addScaledVector(d, -0.55);
    a.push(...p0.toArray(), ...p1.toArray(),
      ...p1.toArray(), ...back.clone().addScaledVector(side, 0.28).toArray(),
      ...p1.toArray(), ...back.clone().addScaledVector(side, -0.28).toArray());
    arrowAnchors[key] = d.clone().multiplyScalar(13.7);
  }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(a, 3));
  arrows = new THREE.LineSegments(g, mats.arrow);
  guide.add(arrows);
}

// ---------- Gaia DR4 candidate layer (off by default) ----------
const dr4Mat = new THREE.ShaderMaterial({
  transparent: true, depthWrite: false, depthTest: false,
  uniforms: { uPx: { value: renderer.getPixelRatio() }, uCol: { value: new THREE.Color('#4fd1c5') } },
  vertexShader: `uniform float uPx; void main(){ gl_Position = projectionMatrix * modelViewMatrix * vec4(position,1.); gl_PointSize = 30.0 * uPx; }`,
  fragmentShader: `uniform vec3 uCol; void main(){ vec2 p = abs(gl_PointCoord * 2.0 - 1.0); float d = (p.x + p.y) * 15.0; float m = 1.0 - smoothstep(0.6, 1.5, abs(d - 12.5)); if (m < 0.02) discard; gl_FragColor = vec4(uCol, m * 0.95); }`,
});
let dr4Points;
const dr4Systems = new Set(DR4.map(x => x.system));
function rebuildDr4() {
  if (dr4Points) { scene.remove(dr4Points); dr4Points.geometry.dispose(); }
  const a = [];
  for (const sid of dr4Systems) {
    const s = SYS.get(sid);
    const n = NODE.get(s.primary);
    if (!SYS.get(sid).members.some(id => NODE.get(id).shown)) continue;
    a.push(n.anchor.base.x, n.anchor.base.y, n.anchor.base.z);
  }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(a, 3));
  dr4Points = new THREE.Points(g, dr4Mat);
  dr4Points.frustumCulled = false;
  dr4Points.renderOrder = 12;
  dr4Points.visible = state.filters.dr4;
  scene.add(dr4Points);
}

// Tracks: where each shown system was at t = 0, to where it is at state.t.
let trails;
mats.trail = lineMat(0.55);
function rebuildTrails() {
  if (trails) { guide.remove(trails); trails.geometry.dispose(); trails = null; }
  if (!state.t) return;
  const a = [], p0 = new THREE.Vector3();
  for (const [anchor, list] of clusters) {
    if (!list.some(n => n.shown)) continue;
    toDisplay(anchor.o.xyz, p0);
    a.push(p0.x, p0.y, p0.z, anchor.base.x, anchor.base.y, anchor.base.z);
  }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(a, 3));
  trails = new THREE.LineSegments(g, mats.trail);
  trails.frustumCulled = false;
  guide.add(trails);
}
function rebuildFrame() { placeNodes(); rebuildPins(); rebuildArrows(); rebuildDr4(); rebuildTrails(); requestRender(); }

// ---------- theme ----------
// Dark by default, whatever the device or host prefers; the header's switch chooses light, remembered where storage works
function detectDark() { return document.documentElement.dataset.mode !== 'light'; }
function setMode(mode) {
  document.documentElement.dataset.mode = mode;   // the observer in 90-main.js redraws
  store.set('mode', mode);
}
function syncModeButton() {
  const light = !detectDark(), b = $('#theme');
  if (!b) return;
  b.setAttribute('aria-label', light ? 'Switch to dark mode' : 'Switch to light mode');
  b.title = light ? 'Dark mode' : 'Light mode';
}
function applyTheme() {
  state.dark = detectDark();
  const bg = getComputedStyle(document.body).backgroundColor;
  renderer.setClearColor(new THREE.Color(bg.startsWith('rgb') ? bg : (state.dark ? '#070a12' : '#f3f4f1')), 1);
  const line = state.dark ? 0xc8d4ea : 0x1c2533;
  for (const m of Object.values(mats)) m.color.setHex(line);
  footMat.uniforms.uCol.value.setHex(line);
  applyLineAlpha();
  sphereMat.uniforms.uCol.value.setHex(line); sphereMat.uniforms.uA.value = state.dark ? 0.10 : 0.08;
  starUniforms.uDark.value = state.dark ? 1 : 0;
  const probe = document.createElement('span'); document.body.appendChild(probe);
  probe.style.color = 'var(--accent)'; starUniforms.uAccent.value.set(getComputedStyle(probe).color);
  probe.style.color = 'var(--cand)'; starUniforms.uCand.value.set(getComputedStyle(probe).color);
  probe.style.color = 'var(--ink)'; starUniforms.uInk.value.set(getComputedStyle(probe).color);
  probe.remove();
  dr4Mat.uniforms.uCol.value.set(state.dark ? '#4fd1c5' : '#0f766e');
  mats.trail.color.set(state.dark ? '#f0c060' : '#8a5a00');   // tracks over time: the amber of --cand, not the pins' ink
  if (state.sky) renderer.setClearColor(0x03050b, 1);   // the sky view is always night
  requestRender();
}

// ---------- view scale ----------
// On a narrow screen the 10 pc sphere is drawn at about half the size it has in a desktop window,
// so markers at desktop sizes would make it four times as crowded. Below 900 px the dots, their
// rings and halos, the plane lines and the label budget follow the sphere's on-screen size
// (pixels per parsec at the overview, relative to 32 in a desktop window). Desktop is unchanged.
let VIEW = 1;
const markerK = () => 0.4 + 0.6 * VIEW;   // dot diameters; the Key's size samples use it too
function applyLineAlpha() {
  const k = 0.55 + 0.45 * VIEW;
  mats.pinUp.opacity = (state.dark ? 0.30 : 0.34) * k;
  mats.pinDown.opacity = (state.dark ? 0.15 : 0.17) * k;
  footMat.uniforms.uA.value = 0.45 * k;
}
function updateViewScale() {
  const w = stage.clientWidth, h = stage.clientHeight;
  const ppp = h / (2 * Math.tan(camera.fov * Math.PI / 360) * fitRadius());
  const v = w >= 900 ? 1 : Math.max(0.5, Math.min(1, ppp / 32));
  if (Math.abs(v - VIEW) < 0.005) return false;
  VIEW = v; starUniforms.uView.value = v;
  applyLineAlpha();
  return true;
}

function resize() {
  const w = stage.clientWidth, h = stage.clientHeight;
  if (!w || !h) return;
  renderer.setSize(w, h, false);
  camera.aspect = w / h;
  if (updateViewScale()) { renderLegend(); labelsDirty = true; }
  updateViewOffset();
}
// While a panel covers part of the map, shift the projection so the camera's target is centered
// in the part that is still visible (right panel on wide screens, bottom sheet on narrow ones).
function updateViewOffset() {
  const w = stage.clientWidth, h = stage.clientHeight;
  const p = $('#panel');
  let dx = 0, dy = 0;
  if (p && !p.hidden) {
    if (w > 900) dx = (p.offsetWidth + 12) / 2;
    else dy = Math.min(h * 0.6, p.offsetHeight) / 2;
  }
  if (dx || dy) camera.setViewOffset(w, h, dx, dy, w, h); else camera.clearViewOffset();
  camera.updateProjectionMatrix();
  labelsDirty = true;
  requestRender();
}
