// ---------- the sky seen from another system ----------
// Background: Hipparcos stars that could reach V <= SKY.limit from somewhere within SKY.obsMax pc (pipeline/sky.py).
// Foreground: the 10 pc census itself, so a neighbor is never drawn twice. Hipparcos stars that are points of the
// 10-20 pc layer carry the layer's position (SKY.shellPt); the layer's other points are drawn from its own V.
// Each star keeps its 3D position; the observer moves to the chosen system's primary and brightnesses follow the
// inverse-square law. Stars whose parallax is not used (d = 0) keep their Earth direction and brightness.
const SKY = D.sky;
const NB = SKY.stars.V.length;
const SKY_LIM = SKY.limit;
const M_V_SUN = D.meta.conventions.M_V_sun.value;
const skyNames = new Map(SKY.names);
const SKY_OBS = SKY.obsMax || 10;   // the background list is cut for observers within this distance (pc)
const skyPtOf = new Map(Object.entries(SKY.shellPt || {}).map(([j, k]) => [+j, k]));   // background star -> layer point
const skyPtDrawn = new Set(skyPtOf.values());
// the sky is offered from every 10 pc system, and from a layer system whose primary is within SKY_OBS
function skyAllowed(s) { return !!s && (!s.shell || Math.hypot(...OBJ.get(s.primary).xyz) <= SKY_OBS); }
// a layer point's name: the system's where it is the system's only point or holds the primary, else its members'
// (so a companion pair seen from its primary is not given the primary's name: Capella H and L)
function skyPtLabel(k) {
  const s = shellSys[SH.points.sys[k]], list = ptMembers[k];
  if (s.points.length === 1 || list.some(o => o.id === s.primary)) return s.name;
  return list.length <= 2 ? list.map(o => o.name).join(' + ') : `${list[0].name} + ${list.length - 1} more`;
}
const skyScene = new THREE.Scene();
const skyCam = new THREE.PerspectiveCamera(70, 1, 0.01, 10);
const skyLook = { yaw: 0, pitch: 0, fov: 70 };
const skyOpts = Object.assign({ figures: true, earth: false, names: true }, store.get('skyOpts', {}));
let skyDirty = true, skyEntries = [], skyInfo = null;
const galDisp = (x, y, z, out = new THREE.Vector3()) => out.set(x, z, -y);   // Galactic -> display (y up = Galactic north)

// stars: background + one point per census cluster + one per layer point + the Sun
const NSKY = NB + clusters.size + NP + 1;
const sPos = new Float32Array(NSKY * 3), sCol = new Float32Array(NSKY * 3), sMag = new Float32Array(NSKY).fill(99), sRing = new Float32Array(NSKY);
const gSky = new THREE.BufferGeometry();
gSky.setAttribute('position', new THREE.BufferAttribute(sPos, 3));
gSky.setAttribute('aColor', new THREE.BufferAttribute(sCol, 3));
gSky.setAttribute('aMag', new THREE.BufferAttribute(sMag, 1));
gSky.setAttribute('aRing', new THREE.BufferAttribute(sRing, 1));
gSky.boundingSphere = new THREE.Sphere(new THREE.Vector3(), 2);
const skyStarMat = new THREE.ShaderMaterial({
  transparent: true, depthWrite: false, depthTest: false,
  uniforms: { uPx: { value: renderer.getPixelRatio() }, uLim: { value: SKY_LIM }, uAccent: { value: new THREE.Color('#ff6f61') } },
  vertexShader: `
    uniform float uPx; uniform float uLim;
    attribute vec3 aColor; attribute float aMag; attribute float aRing;
    varying vec3 vC; varying float vA; varying float vS; varying float vR; varying float vT;
    void main() {
      gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0);
      float b = uLim - aMag;                       // magnitudes brighter than the limit
      float s = clamp(1.5 + b * 1.15, 1.5, 11.0);   // drawn diameter, CSS px
      vA = clamp(0.3 + b * 0.5, 0.0, 1.0);
      float t = s * 3.0 + (aRing > 0.5 ? 30.0 : 4.0);
      gl_PointSize = t * uPx;
      vC = aColor; vS = s; vR = aRing; vT = t;
      if (aMag > uLim) gl_Position = vec4(2.0, 2.0, 2.0, 1.0);
    }`,
  fragmentShader: `
    uniform vec3 uAccent;
    varying vec3 vC; varying float vA; varying float vS; varying float vR; varying float vT;
    void main() {
      float r = length(gl_PointCoord * 2.0 - 1.0) * vT * 0.5;
      float R = vS * 0.5;
      float core = 1.0 - smoothstep(R - 0.6, R + 0.6, r);
      float glow = 0.3 * exp(-pow(r / (R * 1.7 + 0.8), 2.0));
      float a = max(core, glow) * vA;
      vec3 c = vC;
      if (vR > 0.5) { float m = 1.0 - smoothstep(0.6, 1.6, abs(r - (R + 9.0))); c = mix(c, uAccent, m / max(a + m, 1e-3)); a = max(a, m); }
      if (a < 0.01) discard;
      gl_FragColor = vec4(c, a);
    }`,
});
const skyStars = new THREE.Points(gSky, skyStarMat);
skyStars.frustumCulled = false; skyStars.renderOrder = 5;
skyScene.add(skyStars);
const skyLineMat = (hex, o) => new THREE.LineBasicMaterial({ color: hex, transparent: true, opacity: o, depthWrite: false, depthTest: false });
const figHereMat = skyLineMat(0x8fb1e8, 0.5), figEarthMat = skyLineMat(0xff8a7a, 0.42), planeMat = skyLineMat(0xc8d4ea, 0.16);
let figHere = null, figEarth = null;
{ // the Galactic plane, for orientation
  const a = [];
  for (let i = 0; i < 360; i += 2) { const t1 = i * Math.PI / 180, t2 = (i + 2) * Math.PI / 180; a.push(Math.cos(t1), 0, -Math.sin(t1), Math.cos(t2), 0, -Math.sin(t2)); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(a, 3));
  const l = new THREE.LineSegments(g, planeMat); l.frustumCulled = false; skyScene.add(l);
}

// 3D position (pc, Galactic) of a figure vertex or background star, or null if only its direction is known
function bgPos(j) {
  const pt = skyPtOf.get(j);
  if (pt != null) return [SH.points.x[pt], SH.points.y[pt], SH.points.z[pt]];   // a layer star: the layer's position
  const d = SKY.stars.d[j];
  return d ? [SKY.stars.x[j] * d, SKY.stars.y[j] * d, SKY.stars.z[j] * d] : null;
}
function dirFrom(P, pos, unitIfFar, out = new THREE.Vector3()) {
  if (!pos) return galDisp(unitIfFar[0], unitIfFar[1], unitIfFar[2], out);
  return galDisp(pos[0] - P[0], pos[1] - P[1], pos[2] - P[2], out).normalize();
}
function vertexDir(v, P, out) {
  if (typeof v === 'string') return dirFrom(P, OBJ.get(v).xyz, null, out);
  return dirFrom(P, bgPos(v), [SKY.stars.x[v], SKY.stars.y[v], SKY.stars.z[v]], out);
}
function figureGeometry(P) {
  const a = [], A = new THREE.Vector3(), B = new THREE.Vector3(), p = new THREE.Vector3(), q = new THREE.Vector3();
  const centroids = [];
  for (const f of SKY.figures) {
    const c = new THREE.Vector3();
    let n = 0;
    for (const seg of f.lines) {
      for (let i = 0; i + 1 < seg.length; i++) {
        vertexDir(seg[i], P, A); vertexDir(seg[i + 1], P, B);
        const steps = Math.max(1, Math.ceil(A.angleTo(B) / (2 * Math.PI / 180)));   // short pieces of the great circle
        for (let k = 0; k < steps; k++) {
          p.lerpVectors(A, B, k / steps).normalize(); q.lerpVectors(A, B, (k + 1) / steps).normalize();
          a.push(p.x, p.y, p.z, q.x, q.y, q.z);
        }
      }
      for (const v of seg) { c.add(vertexDir(v, P, p)); n++; }
    }
    if (n) centroids.push({ name: f.name, dir: c.normalize() });
  }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(a, 3));
  return { g, centroids };
}

function computeSky(sysId) {
  const s = SYS.get(sysId), prim = OBJ.get(s.primary), P = prim.xyz;
  const own = s.shell ? null : NODE.get(s.primary).anchor, ownPt = s.shell ? prim.pt : -1;
  const entries = [];
  const left = [];
  const v = new THREE.Vector3();
  const st = SKY.stars;
  for (let j = 0; j < NB; j++) {
    const d = st.d[j], pt = skyPtOf.get(j);
    sMag[j] = 99; sRing[j] = 0;
    if (pt === ownPt) continue;   // the observer's own star
    let mag = st.V[j], dist = null;
    if (d) {
      const q = bgPos(j), px = q[0] - P[0], py = q[1] - P[1], pz = q[2] - P[2];
      dist = Math.hypot(px, py, pz);
      if (dist < 0.01) { left.push(pt != null ? skyPtLabel(pt) : skyNames.get(j) || `HIP ${st.hip[j]}`); continue; }
      mag += 5 * Math.log10(dist / Math.hypot(...q));
      galDisp(px / dist, py / dist, pz / dist, v);
    } else galDisp(st.x[j], st.y[j], st.z[j], v);
    sPos.set([v.x, v.y, v.z], j * 3);
    sCol.set(st.t[j] ? teffRGB(st.t[j]) : [0.9, 0.9, 0.9], j * 3);
    sMag[j] = mag;
    if (mag > SKY_LIM) continue;
    const e = { i: j, kind: 'star', name: skyNames.get(j) || (pt != null ? skyPtLabel(pt) : `HIP ${st.hip[j]}`), named: skyNames.has(j), mag, dist,
      earth: { mag: st.V[j], dir: galDisp(st.x[j], st.y[j], st.z[j]) }, dir: v.clone() };
    if (pt != null) { e.layer = true; e.sys = shellSys[SH.points.sys[pt]].id; e.own = e.sys === s.id; }
    entries.push(e);
  }
  // census: one point per cluster (members sharing a position), light summed
  let k = NB;
  for (const [anchor, list] of clusters) {
    const i = k++;
    sMag[i] = 99; sRing[i] = 0;
    if (anchor === own) { for (const n of list) if (n.o.id !== s.primary) left.push(n.o.name); continue; }
    const x = anchor.o.xyz, px = x[0] - P[0], py = x[1] - P[1], pz = x[2] - P[2];
    const dist = Math.hypot(px, py, pz);
    if (dist < 0.01) { for (const n of list) left.push(n.o.name); continue; }   // closer than ~2000 au: not placeable
    const lit = list.filter(n => n.o.MV != null);
    if (!lit.length) continue;
    const flux = lit.reduce((f, n) => f + Math.pow(10, -0.4 * (n.o.MV + 5 * Math.log10(dist / 10))), 0);
    const mag = -2.5 * Math.log10(flux);
    galDisp(px / dist, py / dist, pz / dist, v);
    const brightest = lit.reduce((a, b) => (a.o.MV <= b.o.MV ? a : b));
    sPos.set([v.x, v.y, v.z], i * 3); sCol.set(teffRGB(teffOf(brightest.o)), i * 3); sMag[i] = mag;
    const earthD = Math.hypot(...x);
    const earthMag = -2.5 * Math.log10(lit.reduce((f, n) => f + Math.pow(10, -0.4 * (n.o.MV + 5 * Math.log10(earthD / 10))), 0));
    if (mag <= SKY_LIM) entries.push({ i, kind: 'nb', name: clusterLabel(anchor, list), sys: anchor.s.id, own: anchor.s.id === s.id, mag, dist,
      earth: { mag: earthMag, dir: galDisp(x[0] / earthD, x[1] / earthD, x[2] / earthD) }, dir: v.clone() });
  }
  // the 10-20 pc layer: points that are not Hipparcos stars above, from the members' V (light summed); members with
  // no V are not drawn
  for (let q = 0; q < NP; q++) {
    const i = k++;
    sMag[i] = 99; sRing[i] = 0;
    const list = ptMembers[q];
    if (q === ownPt) { for (const o of list) if (o.id !== s.primary) left.push(o.name); continue; }
    if (skyPtDrawn.has(q)) continue;
    const x = list[0].xyz, px = x[0] - P[0], py = x[1] - P[1], pz = x[2] - P[2];
    const dist = Math.hypot(px, py, pz);
    const lit = list.filter(o => o.V != null);
    if (!lit.length) continue;
    if (dist < 0.01) { left.push(skyPtLabel(q)); continue; }
    const earthD = Math.hypot(...x);
    const mag = -2.5 * Math.log10(lit.reduce((f, o) => f + Math.pow(10, -0.4 * (o.V + 5 * Math.log10(dist / earthD))), 0));
    galDisp(px / dist, py / dist, pz / dist, v);
    sPos.set([v.x, v.y, v.z], i * 3); sCol.set(spCol.subarray(q * 3, q * 3 + 3), i * 3); sMag[i] = mag;
    const sys = shellSys[SH.points.sys[q]].id;
    if (mag <= SKY_LIM) entries.push({ i, kind: 'nb', layer: true, name: skyPtLabel(q), sys, own: sys === s.id, mag, dist,
      earth: { mag: -2.5 * Math.log10(lit.reduce((f, o) => f + Math.pow(10, -0.4 * o.V), 0)), dir: galDisp(x[0] / earthD, x[1] / earthD, x[2] / earthD) },
      dir: v.clone() });
  }
  // the Sun
  const sd = Math.hypot(...P), si = NSKY - 1;
  galDisp(-P[0] / sd, -P[1] / sd, -P[2] / sd, v);
  sPos.set([v.x, v.y, v.z], si * 3); sCol.set(teffRGB(5772), si * 3);
  sMag[si] = M_V_SUN + 5 * Math.log10(sd / 10); sRing[si] = 1;
  entries.push({ i: si, kind: 'sun', name: 'Sun', mag: sMag[si], dist: sd, dir: v.clone() });
  for (const key of ['position', 'aColor', 'aMag', 'aRing']) gSky.attributes[key].needsUpdate = true;

  // figures from here and (for comparison) from Earth
  for (const f of [figHere, figEarth]) if (f) { skyScene.remove(f); f.geometry.dispose(); }
  const here = figureGeometry(P), earth = figureGeometry([0, 0, 0]);
  figHere = new THREE.LineSegments(here.g, figHereMat); figEarth = new THREE.LineSegments(earth.g, figEarthMat);
  for (const f of [figHere, figEarth]) { f.frustumCulled = false; skyScene.add(f); }
  applySkyOpts();

  // facts for the card: computed here, from the same numbers that are drawn
  const bright = entries.filter(e => e.kind !== 'sun').sort((a, b) => a.mag - b.mag);
  const moved = entries.filter(e => e.kind !== 'sun' && e.mag <= 2.5 && (e.dist || e.kind === 'nb'))
    .map(e => ({ e, ang: e.dir.angleTo(e.earth.dir) * 180 / Math.PI })).sort((a, b) => b.ang - a.ang)[0];
  skyEntries = entries;
  skyInfo = { s, prim, centroids: here.centroids, sunDir: v.clone(), bright: bright.slice(0, 4), moved, left,
    own: entries.filter(e => e.own) };
}
function applySkyOpts() {
  if (figHere) figHere.visible = skyOpts.figures;
  if (figEarth) figEarth.visible = skyOpts.earth;
  skyDirty = true; requestRender();
}

// ---------- view: look around from the observer ----------
function applySkyCamera() {
  const cp = Math.cos(skyLook.pitch);
  skyCam.position.set(0, 0, 0);
  skyCam.up.set(0, 1, 0);
  skyCam.lookAt(cp * Math.sin(skyLook.yaw), Math.sin(skyLook.pitch), cp * Math.cos(skyLook.yaw));
  skyCam.fov = skyLook.fov;
  skyCam.updateProjectionMatrix();
  skyCam.updateMatrixWorld();
}
function skyLookAt(dir) { ctl.vTheta = ctl.vPhi = 0; skyLook.yaw = Math.atan2(dir.x, dir.z); skyLook.pitch = Math.asin(Math.max(-1, Math.min(1, dir.y))); skyDirty = true; requestRender(); }
// dragging moves the sky with the pointer: angles arrive as the map's (pixels * pi / height)
function skyRotate(dTheta, dPhi) {
  const k = skyLook.fov / 180;
  skyLook.yaw += dTheta * k;
  skyLook.pitch = Math.max(-1.55, Math.min(1.55, skyLook.pitch + dPhi * k));
  skyDirty = true; requestRender();
}
function skyZoom(f) { skyLook.fov = Math.max(12, Math.min(110, skyLook.fov * f)); skyDirty = true; requestRender(); }
function skyResize() {
  const w = stage.clientWidth, h = stage.clientHeight;
  if (w && h) { skyCam.aspect = w / h; skyCam.updateProjectionMatrix(); }
  skyDirty = true;
}
const _sp = new THREE.Vector3();
function skyProject(dir, W, H) {
  _sp.copy(dir).applyMatrix4(skyCam.matrixWorldInverse);
  if (_sp.z > -1e-3) return null;
  _sp.applyMatrix4(skyCam.projectionMatrix);
  if (Math.abs(_sp.x) > 1.02 || Math.abs(_sp.y) > 1.02) return null;
  return { x: (_sp.x + 1) / 2 * W, y: (1 - _sp.y) / 2 * H };
}

// ---------- labels: same greedy placement as the map ----------
function updateSkyLabels() {
  const W = stage.clientWidth, H = stage.clientHeight;
  const maxN = W < 600 ? 14 : 28;
  const cand = [];
  const radius = m => Math.max(1.5, Math.min(11, 1.5 + (SKY_LIM - m) * 1.15)) / 2;
  for (const e of skyEntries) {
    if (e.kind === 'sun') cand.push({ dir: e.dir, text: 'Sun', cls: 'sun skysun', pri: 1e7, dx: radius(e.mag) + 13 });
    else if (!skyOpts.names) continue;
    else if ((e.kind === 'nb' || (e.layer && !e.named)) && (e.mag <= 4 || e.own)) cand.push({ dir: e.dir, text: e.name, cls: 'sys', pri: 6e6 - e.mag * 1e4, dx: radius(e.mag) + 6 });
    else if (e.kind === 'star' && e.named && e.mag <= 2.0) cand.push({ dir: e.dir, text: e.name, cls: '', pri: 5e6 - e.mag * 1e4, dx: radius(e.mag) + 6 });
  }
  if (skyOpts.figures && skyOpts.names) for (const c of skyInfo.centroids) cand.push({ dir: c.dir, text: c.name, cls: 'guide', pri: 1e5, dx: -20, fig: true });
  cand.sort((a, b) => b.pri - a.pri);
  // keep labels clear of the controls that float over the sky
  const sr = stage.getBoundingClientRect();
  const placed = ['#sky-back', '#skycard'].map(sel => $(sel).getBoundingClientRect())
    .map(r => ({ x: r.left - sr.left - 4, y: r.top - sr.top - 4, w: r.width + 8, h: r.height + 8 }));
  let k = 0, n = 0;
  for (const c of cand) {
    if (!c.fig && n >= maxN && c.pri < 1e7) continue;
    const p = skyProject(c.dir, W, H);
    if (!p) continue;
    const w = textWidth(c.text, c.cls), h = 16, y0 = p.y - h / 2;
    const spots = c.fig ? [[p.x - w / 2, y0]] : [[p.x + c.dx, y0], [p.x - c.dx - w, y0], [p.x - w / 2, y0 - c.dx - 4], [p.x - w / 2, y0 + c.dx + 4]];
    let r = null;
    for (const [x, y] of spots) {
      const t = { x, y, w, h };
      if (x < 2 || x + w > W - 2 || y < 2 || y + h > H - 2) continue;
      if (placed.some(q => t.x < q.x + q.w && t.x + t.w > q.x && t.y < q.y + q.h && t.y + t.h > q.y)) continue;
      r = t; break;
    }
    if (!r) continue;
    placed.push(r);
    const el = labelEl(k++);
    if (el.textContent !== c.text) el.textContent = c.text;
    const cls = 'lbl ' + c.cls;
    if (el.className !== cls) el.className = cls;
    el.style.transform = `translate(${r.x.toFixed(1)}px, ${r.y.toFixed(1)}px)`;
    el.style.display = '';
    if (!c.fig) n++;
  }
  for (let i = k; i < pool.length; i++) pool[i].style.display = 'none';
}

// ---------- picking ----------
function skyEntryAt(x, y) {
  const W = stage.clientWidth, H = stage.clientHeight;
  let best = null, bestS = Infinity;
  for (const e of skyEntries) {
    const p = skyProject(e.dir, W, H);
    if (!p) continue;
    const d = Math.hypot(p.x - x, p.y - y);
    const sc = d + e.mag * 1.5;      // prefer the brighter of two neighbors
    if (d < 16 && sc < bestS) { best = e; bestS = sc; }
  }
  return best;
}
function skyTip(e, x, y) {
  if (!e) { tip.hidden = true; return; }
  const dist = e.dist != null ? `${distText(e.dist)} away` : 'far away (its parallax is not used)';
  const vtxt = m => (m < 0 ? '−' : '') + Math.abs(m).toFixed(1);
  let h = `<b>${esc(e.name)}</b>${e.layer ? ' <span class="est">10–20 pc layer</span>' : ''}<br>V ${vtxt(e.mag)} from here · ${dist}`;
  if (e.earth) h += `<br><span class="est">from Earth: V ${vtxt(e.earth.mag)}</span>`;
  tip.innerHTML = h; tip.hidden = false;
  tip.style.left = Math.min(stage.clientWidth - 270, x + 14) + 'px';
  tip.style.top = (y + 14) + 'px';
}
function skyPick(x, y) { skyTip(skyEntryAt(x, y), x, y); }

// ---------- enter / leave ----------
const skyUI = $('#skyui'), skyCard = $('#skycard');
function skyCardHTML() {
  const { s, prim, bright, moved, left, own } = skyInfo;
  const vtxt = m => (m < 0 ? '−' : '') + Math.abs(m).toFixed(1);
  let h = `<h2>The sky from ${esc(s.name)}</h2>`;
  h += `<p>From ${distText(prim.dist.pc)} away, our Sun is a <b>V = ${fmt(prim.sunV, 1)}</b> star in <b>${esc(prim.sunConstellation)}</b>${prim.sunV <= NAKED_V ? '' : ', too faint for the naked eye'}, circled in red.</p>`;
  h += '<details class="skymore"><summary>More about this sky</summary>';
  h += `<p>Brightest here: ${bright.map(e => `${esc(e.name)} (V ${vtxt(e.mag)})`).join(', ')}.</p>`;
  if (moved && moved.ang >= 2) h += `<p>${esc(moved.e.name)} has shifted ${Math.round(moved.ang)}° from where we see it from Earth.</p>`;
  for (const e of own) h += `<p>${esc(e.name)}, in this system, shines at V ${vtxt(e.mag)}.</p>`;
  if (left.length) h += `<p class="note">Not drawn: ${left.map(esc).join(', ')}, too close to ${esc(prim.name)} to place on this sky.</p>`;
  if (s.shell) h += `<p class="note">${esc(s.name)} is in the 10–20 pc layer: its place comes from ${shellValuesText()}.</p>`;
  h += `<p class="note">Stars to V ${SKY_LIM} (a very dark sky) from Hipparcos, each moved to where it would appear from here; ${SKY.stars.d.filter(d => !d).length} distant stars with uncertain parallaxes keep their Earth positions. The neighbors come from this census${SH ? ` and, from 10 to 20 pc, from Kirkpatrick et al. (2024), whose objects with no visual magnitude are not drawn` : ''}. Stars Hipparcos did not observe are not drawn unless a census has them${s.shell ? ': from here that leaves out some faint stars just beyond 20 pc that could appear in this sky' : ''}. Figures from d3-celestial (O. Frohn), joined between the same stars. The faint straight line is the Galactic plane.</p>`;
  h += '</details>';
  h += '<div class="skyopts">'
    + `<label><input type="checkbox" data-sky="figures" ${skyOpts.figures ? 'checked' : ''}> Constellations, from here</label>`
    + `<label><input type="checkbox" data-sky="earth" ${skyOpts.earth ? 'checked' : ''}> <span class="earthkey"></span>as seen from Earth</label>`
    + `<label><input type="checkbox" data-sky="names" ${skyOpts.names ? 'checked' : ''}> Names</label></div>`;
  h += '<p class="tour-nav"><button type="button" id="sky-sun">Look at the Sun</button></p>';
  return h;
}
function enterSky(id) {
  const s = SYS.get(id);
  if (!skyAllowed(s)) return;   // (the sky's star list is cut for observers within SKY_OBS)
  leaveTourFor();
  $('#sky-back').textContent = tourReturn >= 0 ? 'Back to the tour' : 'Back to the map';
  if (typeof stopPlay === 'function') stopPlay();
  if (state.t) setTime(0);                 // the sky is drawn for today
  state.panel = null; panel.hidden = true;
  for (const b of $$('[data-panel]')) b.setAttribute('aria-pressed', 'false');
  ctl.flight = null; ctl.vTheta = ctl.vPhi = 0;
  state.sky = id; state.selected = id;
  computeSky(id);
  stage.classList.add('skymode');
  skyUI.hidden = false;
  skyCard.innerHTML = skyCardHTML();
  chip.hidden = true;
  renderer.setClearColor(0x03050b, 1);
  skyResize();
  skyLook.fov = stage.clientWidth < 600 ? 80 : 70;
  skyLookAt(skyInfo.sunDir);
  setTip(null);
  setHash('sky-' + id);
  skyDirty = true; requestRender();
}
function exitSky(reopen = true) {
  const id = state.sky;
  if (!id) return;
  state.sky = null;
  stage.classList.remove('skymode');
  skyUI.hidden = true;
  setTip(null);
  applyTheme();
  updateViewOffset();
  labelsDirty = true;
  updateTimeUI();
  if (!reopen) tourReturn = -1;
  else if (!resumeTour()) selectSystem(id, { fly: false });
  requestRender();
}
$('#sky-back').addEventListener('click', () => exitSky());
skyCard.addEventListener('change', e => {
  const k = e.target.dataset.sky;
  if (!k) return;
  skyOpts[k] = e.target.checked; store.set('skyOpts', skyOpts);
  applySkyOpts();
});
skyCard.addEventListener('click', e => { if (e.target.id === 'sky-sun') skyLookAt(skyInfo.sunDir); });
function renderSky() {
  applySkyCamera();
  if (skyDirty) { updateSkyLabels(); skyDirty = false; }
  renderer.render(skyScene, skyCam);
}
