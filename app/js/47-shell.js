// ---------- the 10–20 pc layer: context around the vetted 10 pc map, from one census ----------
// Kirkpatrick et al. (2024) objects with parallaxes of 50–100 mas, in systems that have no member in the
// 10 pc census (pipeline/shell.py). Off by default. Drawn as small dim points with no rings or lines (the
// selection gets them); named only when selected, hovered or naked-eye, or when a filter leaves few. Shell
// objects are kept out of `nodes` and `clusters`, so the per-frame loops of the 10 pc map do not grow.
const SH = D.shell || null;
const shellOn = () => !!(SH && state.filters.shell20);
const shellSys = [], shellObj = [];
const SHELL_SRC = 'Kirkpatrick et al. 2024';
const shellSameAs = new Map();   // object id -> ids of archive planets that are the same object (curated)
if (SH) {
  const O = SH.objects, S = SH.systems, P = SH.points, R = SH.refs, B = SH.flagBits;
  const refOf = i => (i != null && i >= 0 ? R[i] : null);
  const refText = i => { const r = refOf(i); return r ? (r[1] ? { text: r[0], url: r[1] } : r[0]) : null; };
  const phys = (k, i) => O[k][i] == null ? null : { v: O[k][i], e: O[k + 'Err'][i], ref: (refOf(O[k + 'Ref'][i]) || ['unknown'])[0], est: !!O[k + 'Est'][i] };
  for (let j = 0; j < S.name.length; j++) {
    shellSys.push({ id: S.id[j], name: S.name[j], catalogName: S.cat[j] || S.name[j], aliases: [], shell: true, members: [], points: [],
      primary: null, n: S.n[j], planets: { confirmed: 0, candidate: 0, disputed: 0 }, kPlanets: S.kPlanets[j], nakedEye: !!S.naked[j], jointV: S.jointV[j],
      motion: S.v[j] ? { v: S.v[j], rv: !!S.rv[j], approach: S.approach[j], accel: !!(S.accel && S.accel[j]), pmNote: (SH.pmNotes || {})[j] ?? null } : null,
      dist: null, j });
  }
  for (let k = 0; k < P.sys.length; k++) shellSys[P.sys[k]].points.push(k);
  // Gaia DR4 (pipeline/shell_dr4.py), sparse by object index: which values it replaced and which it did not, and why
  // (rows are trimmed of trailing nulls; codes index dr4.codes, -1 = none; id null = the object's own Gaia (E)DR3 id, 0 = none)
  const D4C = (SH.dr4 && SH.dr4.cols) || [], D4R = (SH.dr4 && SH.dr4.rows) || {}, D4K = (SH.dr4 && SH.dr4.codes) || [];
  const CODED = new Set(['plxSrc', 'rvSrc', 'why', 'dr4Src', 'rvWhy', 'dr4RvSrc', 'donorWhy', 'donorSrc']);
  const dr4Of = (i, ids) => {
    const r = D4R[i];
    if (!r) return null;
    const d = Object.fromEntries(D4C.map((c, k) => [c, CODED.has(c) ? (r[k] != null && r[k] >= 0 ? D4K[r[k]] : null) : r[k] ?? null]));
    const own = ids.find(x => /^Gaia (E?DR3) /.test(x));
    d.id = d.id === 0 ? null : d.id || (own ? own.split(' ').pop() : null);
    d.posDr4 = !!d.posDr4;
    return d;
  };
  for (let i = 0; i < O.name.length; i++) {
    const s = shellSys[O.sys[i]], plx = O.plx[i], e = O.plxErr[i], fb = O.flags[i];
    const flags = Object.keys(B).filter(k => fb & B[k]);
    const pt = O.pt[i], xyz = [P.x[pt], P.y[pt], P.z[pt]];
    const r = Math.hypot(...xyz);
    const o = { id: O.id[i], system: s.id, shell: true, i, pt, name: O.name[i], catalogName: O.cat[i] || O.name[i], designation: O.name[i],
      census: 'shell', flags, group: O.group[i], groupFromCategory: !!O.groupFromCategory[i],
      sptype: O.sp[i], sptypeRef: refText(O.spRef[i]), spCombined: O.spCombined[i],
      teff: phys('teff', i), mass: phys('mass', i), lum: phys('lum', i), radius: null,
      dist: { pc: 1000 / plx, lo: e ? 1000 / (plx + e) : null, hi: e && plx > e ? 1000 / (plx - e) : null },
      xyz, lb: [((Math.atan2(xyz[1], xyz[0]) * 180 / Math.PI) + 360) % 360, Math.asin(xyz[2] / r) * 180 / Math.PI],
      astrometry: { ra: O.ra[i], dec: O.dec[i], epoch: O.epoch[i] ?? 2016.0, plx, plxErr: e, pmra: O.pmra[i], pmdec: O.pmdec[i],
                    rv: O.rv[i], rvErr: O.rvErr[i], ref: refText(O.astRef[i]) },
      V: O.V[i], Vsrc: (refOf(O.Vsrc[i]) || [null])[0], G: O.G[i], constellation: O.con[i], sunConstellation: O.sunCon[i],
      ids: O.ids[i] ? O.ids[i].split('|') : [], planets: [], notes: [], dr4: dr4Of(i, O.ids[i] ? O.ids[i].split('|') : []) };
    o.sunV = 4.81 + 5 * Math.log10(o.dist.pc / 10);   // M_V of the Sun as in derive.py (Willmer 2018)
    s.members.push(o.id);
    shellObj.push(o);
    OBJ.set(o.id, o);
  }
  // planets from the NASA Exoplanet Archive (pipeline/shell_planets.py), in the 10 pc map's shape; null if not fetched
  for (const p of SH.planets || []) {
    PL.set(p.id, { ...p, shell: true });
    OBJ.get(p.host).planets.push(p.id);
    shellSys[O.sys[OBJ.get(p.host).i]].planets[p.status]++;
  }
  Object.assign(D.hz, SH.hz || {});
  for (const p of SH.planets || []) if (p.sameAs) shellSameAs.set(p.sameAs, [...(shellSameAs.get(p.sameAs) || []), p.id]);
  for (const s of shellSys) {
    const p = shellObj[S.primary[s.j]];
    s.primary = p.id;
    s.dist = { pc: p.dist.pc, ly: p.dist.pc * PC_LY };
    SYS.set(s.id, s);
  }
}
const shellArchive = () => !!(SH && SH.planets);
// planets for filters and names: the archive's where fetched, else the census's own count
const shellPlanetN = s => shellArchive() ? s.planets.confirmed + s.planets.candidate + s.planets.disputed : s.kPlanets;
const shellUncertain = o => o.flags.includes('edge_20pc') || o.flags.includes('dr4_inside_10pc');
// function declarations: 40-ui.js (earlier in the bundle) calls these
function shellDr4() { return !!(SH && SH.dr4 && SH.dr4.applied); }
// Gaia DR4 disagreements the rule kept the census value for (shell_dr4: "needs review"); told only under the card's Sources
function isDispute(why) { return !!why && why.includes('needs review'); }
function dr4Disputed(o) {
  const d = o.dr4;
  return !!d && ((d.dr4Plx != null && isDispute(d.why)) || (d.donor != null && d.donorPlx != null) || (d.dr4Rv != null && isDispute(d.rvWhy) && o.astrometry.rv != null));
}
function plxCaveat(o, p, e, src, donor) {
  const x = o.astrometry, dp = p - x.plx, n = Math.abs(dp) / Math.hypot(e || 0, x.plxErr || 0);
  return `<p><b>Gaia DR4 disagrees on the parallax.</b> ${donor ? `The value above is ${SHELL_SRC}'s measurement for ${esc(donor)}, which they also use for this object. Gaia DR4 gives ${esc(donor)}` : 'It gives'} ${fmt(p, 3)} ± ${fmt(e, 3)} mas (${srcText(src)}), ${fmt(Math.abs(100 * dp / x.plx), 1)} % ${dp > 0 ? 'more' : 'less'} than the value above${isFinite(n) ? `: a difference of ${n.toFixed(0)}σ, far more than the two stated errors allow` : ''}. Taken at face value it would put ${donor ? 'this object' : esc(o.name)} at ${distText(1000 / p)} instead of ${distText(o.dist.pc)}${p < 50 && x.plx >= 50 ? ', beyond 20 pc, outside this layer' : p >= 100 ? ', inside 10 pc' : ''}. This map keeps ${SHELL_SRC}'s value, as its rule does for any difference over 5σ and 5 %. Neither value has been checked further here. A gap this large can come from orbital motion in an unresolved binary, which a single-star solution does not model, or from an error in either measurement.</p>`;
}
// the one phrase every place that introduces the layer uses for where its values come from
function shellValuesText() {
  return shellDr4()
    ? `one census (Kirkpatrick et al. 2024), not cross-checked against a second; parallaxes and motions updated from Gaia DR4 where it gives a valid solution at least as precise`
    : `one census (Kirkpatrick et al. 2024), with its values as published there: not cross-checked against a second census or updated from Gaia DR4`;
}

// ---------- drawing: one point per position (members within 60″ share one) ----------
const NP = SH ? SH.points.sys.length : 0;
const spPos = new Float32Array(NP * 3), spCol = new Float32Array(NP * 3), spSize = new Float32Array(NP), spAlpha = new Float32Array(NP);
const spPrim = SH ? Int32Array.from(SH.points.main) : new Int32Array(0);   // the member that stands for each point
const ptMembers = Array.from({ length: NP }, () => []);
for (const o of shellObj) ptMembers[o.pt].push(o);
// as on the 10 pc map: no temperature -> the class's typical color (gray with no class either); no luminosity
// -> the class's median size in the 10 pc sample (drawn hollow when selected or hovered)
const shellLumSize = (lum, g) => lum > 0 ? sizeFromLogL(Math.log10(lum)) : g && GROUP_LOGL[g] != null ? sizeFromLogL(GROUP_LOGL[g]) : 2.2;
if (SH) {
  const P = SH.points;
  for (let k = 0; k < NP; k++) {
    const g = SH.objects.group[spPrim[k]];
    spCol.set(P.teff[k] ? teffRGB(P.teff[k]) : g ? teffRGB(GROUP_TEFF[g]) : [0.6, 0.62, 0.66], k * 3);
    spSize[k] = Math.max(1.7, Math.min(5.5, 0.55 * shellLumSize(P.lum[k], g)));
  }
}
const gShell = new THREE.BufferGeometry();
gShell.setAttribute('position', new THREE.BufferAttribute(spPos, 3));
gShell.setAttribute('aColor', new THREE.BufferAttribute(spCol, 3));
gShell.setAttribute('aSize', new THREE.BufferAttribute(spSize, 1));
gShell.setAttribute('aAlpha', new THREE.BufferAttribute(spAlpha, 1));
gShell.boundingSphere = new THREE.Sphere(new THREE.Vector3(), 1000);
const shellMat = new THREE.ShaderMaterial({
  transparent: true, depthWrite: false, depthTest: false,
  uniforms: { uPx: starUniforms.uPx, uView: starUniforms.uView, uDark: starUniforms.uDark, uInk: starUniforms.uInk },
  vertexShader: `uniform float uPx; uniform float uView; attribute float aSize; attribute vec3 aColor; attribute float aAlpha; varying vec3 vC; varying float vA;
    void main(){ gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); gl_PointSize = (aSize * (0.4 + 0.6 * uView) + 1.0) * uPx;
      vC = aColor; vA = aAlpha; if (aAlpha <= 0.0) gl_Position = vec4(2.0, 2.0, 2.0, 1.0); }`,
  fragmentShader: `uniform float uDark; uniform vec3 uInk; varying vec3 vC; varying float vA;
    void main(){ float r = length(gl_PointCoord * 2.0 - 1.0); float a = 1.0 - smoothstep(0.55, 1.0, r); if (a * vA < 0.02) discard;
      vec3 c = uDark > 0.5 ? vC : mix(vC * 0.75, uInk, 0.35); gl_FragColor = vec4(c, a * vA * (uDark > 0.5 ? 0.5 : 0.62)); }`,
});
const shellPts = new THREE.Points(gShell, shellMat);
shellPts.frustumCulled = false; shellPts.renderOrder = 6; shellPts.visible = false;
scene.add(shellPts);

// which points and systems pass the filters (members pass like 10 pc objects; an object without a class
// passes only while every class is shown)
let shellShown = new Set();   // system indexes
const shellPassObj = o => {
  const f = state.filters, s = SYS.get(o.system);
  if (o.group ? !f.groups[o.group] : !GROUP_ORDER.every(g => f.groups[g])) return false;
  // without the archive's planets, the census's counts are not vetted against its statuses: no layer system is "confirmed"
  if (f.planets === 'confirmed' && !(shellArchive() && s.planets.confirmed)) return false;
  if (f.planets === 'some' && !shellPlanetN(s)) return false;
  if (f.naked && !s.nakedEye) return false;
  if (f.mult === 'single' && s.n !== 1) return false;
  if (f.mult === 'multiple' && s.n < 2) return false;
  return true;
};
const spPass = new Uint8Array(NP);
// the "Out to 20 pc" button beside Overview: the same switch as Filters → Beyond 10 pc
function syncLayerButton() {
  const b = $('#layer20');
  if (!b) return;
  b.hidden = !SH;
  b.setAttribute('aria-pressed', String(shellOn()));
}
function setLayer20(on) {
  if (!SH || state.filters.shell20 === on) return;
  state.filters.shell20 = on;
  if (!on && SYS.get(state.selected)?.shell) closePanel();
  saveFilters(); applyLayerVisibility(); applyFilters();
  labelsDirty = true;
  shellToggled();
  if (state.panel === 'filters') showFilters();
}
function shellApplyFilters() {
  syncLayerButton();
  if (!SH) return;
  shellPts.visible = true;   // off, the layer is a faint backdrop (shellAlpha): no names, no picking
  spPass.fill(0);
  shellShown = new Set();
  for (const o of shellObj) if (shellPassObj(o)) { spPass[o.pt] = 1; if (shellOn()) shellShown.add(SH.objects.sys[o.i]); }
  shellAlpha();
}
// While the layer is off, its points (those that pass the filters) are drawn as a faint backdrop, except the
// systems with a naked-eye star, drawn as when it is on. Away from now: faint outside 20 pc, fainter still where
// only the motion across the sky is known.
const SHELL_HINT = 0.2;
function shellAlpha() {
  const on = shellOn();
  for (let k = 0; k < NP; k++) {
    let a = on ? spPass[k] : spPass[k] * (shellSys[SH.points.sys[k]].nakedEye ? 1 : SHELL_HINT);
    if (a && state.t) {
      const s = shellSys[SH.points.sys[k]];
      if (Math.hypot(spPos[k * 3], spPos[k * 3 + 1], spPos[k * 3 + 2]) > 20) a *= 0.3;
      if (!s.motion || !s.motion.rv) a *= 0.5;
    }
    spAlpha[k] = a;
  }
  gShell.attributes.aAlpha.needsUpdate = true;
  requestRender();
}
const _sv = new THREE.Vector3();
function placeShell() {
  if (!SH) return;
  const P = SH.points, k0 = (state.t || 0) * PC_PER_KYR;
  for (let k = 0; k < NP; k++) {
    const m = shellSys[P.sys[k]].motion;
    const kt = m ? k0 : 0, v = m ? m.v : [0, 0, 0];
    toDisplay([P.x[k] + v[0] * kt, P.y[k] + v[1] * kt, P.z[k] + v[2] * kt], _sv);
    spPos[k * 3] = _sv.x; spPos[k * 3 + 1] = _sv.y; spPos[k * 3 + 2] = _sv.z;
  }
  gShell.attributes.position.needsUpdate = true;
  if (state.t || shellFaded) { shellFaded = !!state.t; shellAlpha(); }
}
let shellFaded = false;
const shellPointPos = (k, out = new THREE.Vector3()) => out.set(spPos[k * 3], spPos[k * 3 + 1], spPos[k * 3 + 2]);

// the selected or hovered shell system, drawn on top with the 10 pc map's marker (rings, dashed ring for the
// edge of 20 pc), and the selection's line to the plane
const OV = 24;
const ovPos = new Float32Array(OV * 3), ovCol = new Float32Array(OV * 3), ovSize = new Float32Array(OV), ovAlpha = new Float32Array(OV),
  ovFlags = new Float32Array(OV), ovDeco = new Float32Array(OV).fill(1);
const gOv = new THREE.BufferGeometry();
for (const [k, a, n] of [['position', ovPos, 3], ['aColor', ovCol, 3], ['aSize', ovSize, 1], ['aAlpha', ovAlpha, 1], ['aFlags', ovFlags, 1], ['aDeco', ovDeco, 1]])
  gOv.setAttribute(k, new THREE.BufferAttribute(a, n));
gOv.boundingSphere = new THREE.Sphere(new THREE.Vector3(), 1000);
const shellOverlay = new THREE.Points(gOv, starMat);
shellOverlay.frustumCulled = false; shellOverlay.renderOrder = 10;
scene.add(shellOverlay);
const gOvLine = new THREE.BufferGeometry();
gOvLine.setAttribute('position', new THREE.BufferAttribute(new Float32Array(6 * 8), 3));
const shellLine = new THREE.LineSegments(gOvLine, lineMat(0.45));
shellLine.frustumCulled = false;
scene.add(shellLine);
function updateShellOverlay() {
  let n = 0, nl = 0;
  const sel = SYS.get(state.selected), hov = OBJ.get(state.hover);
  const lp = gOvLine.attributes.position.array;
  const put = (k, fl) => {
    if (n >= OV) return;
    const members = ptMembers[k];
    const lumv = SH.points.lum[k] || 0;
    ovPos.set(spPos.subarray(k * 3, k * 3 + 3), n * 3);
    ovCol.set(spCol.subarray(k * 3, k * 3 + 3), n * 3);
    ovSize[n] = shellLumSize(lumv, shellObj[spPrim[k]].group);
    ovAlpha[n] = 1;
    ovFlags[n] = fl | (members.length > 1 ? FLAG.MULTI : 0) | (members.some(shellUncertain) ? FLAG.UNCERTAIN : 0) | (lumv > 0 ? 0 : FLAG.HOLLOW);
    n++;
  };
  if (sel && sel.shell && shellOn()) for (const k of sel.points) {
    put(k, FLAG.SELECTED);
    if (state.filters.pins && nl < 8) {
      const x = spPos[k * 3], y = spPos[k * 3 + 1], z = spPos[k * 3 + 2];
      lp.set([x, y, z, x, 0, z], nl * 6); nl++;
    }
  }
  if (hov && hov.shell && shellOn() && !(sel && sel.id === hov.system)) put(hov.pt, FLAG.HOVER);
  for (let i = n; i < OV; i++) ovAlpha[i] = 0;
  for (const k of ['position', 'aColor', 'aSize', 'aAlpha', 'aFlags']) gOv.attributes[k].needsUpdate = true;
  gOvLine.setDrawRange(0, nl * 2);
  gOvLine.attributes.position.needsUpdate = true;
  shellOverlay.visible = n > 0; shellLine.visible = nl > 0;
}

// ---------- Overview: the whole 20 pc while the layer is on ----------
let shellTarget = null;   // where the view was last centered on a system of the layer
const homeRadius = () => shellOn() ? fitRadius() * 21.4 / 11.2 : fitRadius();
function shellToggled() {
  shellApplyFilters(); placeShell();
  labelsDirty = true;
  renderLegend();
  // from Overview, reframe for the new extent; turning the layer off while looking at one of its stars
  // (now gone) also returns to Overview
  if (!state.selected && !ctl.flight) {
    const far = ctl.radius > 0.7 * fitRadius();
    const lost = !shellOn() && (ctl.target.length() > 10 || (shellTarget && ctl.target.distanceTo(shellTarget) < 0.05));
    if (lost) goHome();
    else if (far) flyTo(HOME.target, homeRadius(), { theta: ctl.theta, phi: ctl.phi });
  }
  requestRender();
}

// ---------- picking, names ----------
function shellAt(x, y) {
  if (!shellOn()) return null;
  const W = stage.clientWidth, H = stage.clientHeight;
  let best = -1, bestD = 11;
  for (let k = 0; k < NP; k++) {
    if (!spAlpha[k]) continue;
    const p = project(shellPointPos(k, _sv), W, H);
    if (!p) continue;
    const d = Math.hypot(p.x - x, p.y - y);
    if (d < bestD) { best = k; bestD = d; }
  }
  if (best < 0) return null;
  const o = shellObj[spPrim[best]];
  return { o, s: SYS.get(o.system), pos: shellPointPos(best), size: spSize[best], shell: true };
}
// candidates for updateLabels: the selection, the hovered system, naked-eye systems and, when a filter leaves
// few, every shown system. Scored like 10 pc systems, so they share the label cap.
function shellLabels(add, off) {
  if (!shellOn()) return;
  const sel = state.selected, hov = OBJ.get(state.hover);
  const few = shellShown.size <= 300 && shellShown.size < shellSys.length;
  for (const j of shellShown) {
    const s = shellSys[j];
    const isSel = sel === s.id, isHov = hov && hov.system === s.id;
    const pp = OBJ.get(s.primary).pt;
    const k = spPass[pp] ? pp : s.points.find(q => spPass[q]);
    if (k == null) continue;
    const pos = shellPointPos(k);
    const near = 600 * Math.max(0, 1 - camera.position.distanceTo(pos) / 3);   // as for 10 pc systems: zoomed in close
    if (!isSel && !isHov && (!state.filters.labels || !(s.nakedEye || few || near > 0))) continue;
    let pri = 300 - s.dist.pc * 22 + (s.nakedEye ? 160 : 0) + (shellPlanetN(s) ? 70 : 0) + near + Math.min(80, 30 * (s.n - 1));
    if (isSel) pri += 9e6;
    if (isHov) pri += 8e6;
    const unc = s.members.some(id => shellUncertain(OBJ.get(id)));
    add(pos, s.name, 'sys shl' + (isSel ? ' sel' : '') + (unc ? ' unc' : ''), pri, off(pos, spSize[k] * 1.8, isSel), 'star', null, false);
  }
}

// ---------- selecting, the card ----------
function shellView(s) {
  const prim = OBJ.get(s.primary);
  const t = shellPointPos(prim.pt);
  let spread = 0;
  for (const k of s.points) spread = Math.max(spread, shellPointPos(k, _sv).distanceTo(t));
  return { target: t.clone(), radius: Math.max(s.n > 1 ? 0.7 : 0.9, spread * 3.2) };
}
function selectShell(s, opts = {}) {
  if (!state.filters.shell20) { state.filters.shell20 = true; saveFilters(); shellApplyFilters(); placeShell(); renderLegend(); }
  if (!s.members.some(id => shellPassObj(OBJ.get(id)))) {
    for (const id of s.members) { const g = OBJ.get(id).group; if (g) state.filters.groups[g] = true; else for (const q of GROUP_ORDER) state.filters.groups[q] = true; }
    Object.assign(state.filters, { planets: 'any', naked: false, mult: 'any' });
    saveFilters(); applyFilters();
  }
  state.selected = s.id;
  labelsDirty = true;
  if (opts.fly !== false) { const v = shellView(s); flyTo(v.target, opts.radius ?? v.radius); shellTarget = v.target.clone(); }
  if (!opts.keepPanel) openPanel('system', shellCard(s), { focus: false });
  setHash(opts.planet || (opts.object && opts.object !== s.id && s.n > 1 ? opts.object : s.id));
  if (opts.object || opts.planet) {
    const el = $(`[data-anchor="${CSS.escape(opts.planet || opts.object)}"]`, panelBody);
    if (el) setTimeout(() => el.scrollIntoView({ block: 'start', behavior: reduced() ? 'auto' : 'smooth' }), 60);
  }
  requestRender();
}
const shellRef = r => r ? (typeof r === 'object' ? refLink(r) : esc(r)) : 'no reference';
function shellApproachLine(s) {
  const m = s.motion;
  if (!m) return 'unknown: no motion is known';
  if (!m.rv) return 'unknown: no usable radial velocity is known, so only its motion across the sky is';
  const a = m.approach;
  const acc = m.accel ? `<br><span class="est">Gaia sees ${m.pmNote ? 'this star accelerating; its long-baseline Hipparcos–Gaia motion is used' : 'this star accelerating, so part of its measured motion is orbital and its long-term path is less certain'}.</span>` : '';
  if (!a) return `it stays beyond 10 pc over the ±${(WINDOW_KYR * 1000).toLocaleString('en-US')} years this map covers${acc}`;
  const when = Math.abs(a.t) < 0.05 ? 'about now' : yearsText(a.t);
  return (Math.abs(a.t) > WINDOW_KYR
    ? `${approachText(a)}, ${when}; it comes inside 10 pc within ±${(WINDOW_KYR * 1000).toLocaleString('en-US')} years <button type="button" class="link" data-time-to="${esc(s.id)}">show</button>`
    : `${approachText(a)}, ${when} <button type="button" class="link" data-time-to="${esc(s.id)}">show</button>`) + acc;
}
function shellCard(s) {
  const mem = s.members.map(id => OBJ.get(id));
  const prim = OBJ.get(s.primary);
  const other = state.unit === 'ly' ? 'pc' : 'ly';
  const ly = lyOf(prim);
  const brightest = mem.filter(o => o.V != null).sort((a, b) => a.V - b.V)[0];
  const aka = s.catalogName !== s.name ? [s.catalogName] : [];
  let h = `<h2 id="card-title">${esc(s.name)}</h2>`;
  if (aka.length) h += `<p class="aka">also ${aka.map(esc).join(' · ')}</p>`;
  h += `<div class="badges"><span class="badge shellb">10–20 pc layer</span>${s.n > 1 ? `<span class="badge">${s.n} components</span>` : ''}`
    + (mem.some(o => o.flags.includes('edge_20pc')) ? '<span class="badge edge">On the edge of 20 pc</span>' : '')
    + (mem.some(o => o.flags.includes('dr4_inside_10pc')) ? '<span class="badge edge">Gaia DR4 puts it inside 10 pc</span>' : '')
    + (shellArchive()
      ? (s.planets.confirmed ? `<span class="badge conf">${s.planets.confirmed} confirmed planet${s.planets.confirmed > 1 ? 's' : ''}</span>` : '')
        + (s.planets.disputed ? `<span class="badge disp">${s.planets.disputed} disputed</span>` : '')
      : s.kPlanets ? `<span class="badge">${s.kPlanets} planet${s.kPlanets > 1 ? 's' : ''} (per ${SHELL_SRC})</span>` : '') + '</div>';
  h += actionRow(s);
  h += `<p class="big">${distText(prim.dist.pc)} <small>${distRange(prim)} · ${distText(prim.dist.pc, other)}</small></p>`;
  const nD4 = mem.filter(o => o.dr4 && o.dr4.plxSrc).length;
  h += `<p class="note shellnote">Beyond the vetted 10 pc map: this system comes from ${shellValuesText()}.`
    + (shellDr4() ? (nD4 ? ` Here ${nD4 === mem.length ? (mem.length > 1 ? 'every member has' : 'it has') : `${nD4} of ${mem.length} members ${nD4 > 1 ? 'have' : 'has'}`} Gaia DR4 values; both they and the census's are given under Sources.`
      : ` Gaia DR4 gives no adopted values here${mem.length > 1 ? ' for any member' : ''}; Sources says why.`) : '') + '</p>';
  if (ly >= 1) h += `<p>Light from here takes ${ly.toFixed(1)} years to reach us: what we see tonight left around ${BUILT_YEAR - Math.round(ly)}.</p>`;
  h += '<dl class="facts">';
  const joint = s.jointV != null && (!brightest || s.jointV < brightest.V);   // Hipparcos measured the light of several components together
  const vText = joint ? `, V = ${fmt(s.jointV, 1)} (Hipparcos, combined light)`
    : brightest ? `, V = ${fmt(brightest.V, 1)}${brightest.Vsrc && brightest.Vsrc.startsWith('estimated') ? ' (estimated)' : ''}${s.n > 1 ? ` (${esc(brightest.name)})` : ''}` : '';
  h += `<dt>In our sky</dt><dd>${esc(prim.constellation)}${vText}: ${s.nakedEye ? 'visible to the naked eye' : brightest || joint ? 'too faint for the naked eye' : 'no visual magnitude available'}</dd>`;
  h += `<dt>Position</dt><dd>${raText(prim.astrometry.ra)}, ${decText(prim.astrometry.dec)} <span class="aka">(ICRS, epoch ${prim.astrometry.epoch})</span></dd>`;
  h += `<dt>Galactic</dt><dd>l ${fmt(prim.lb[0], 1)}°, b ${fmt(prim.lb[1], 1)}°</dd>`;
  const a = prim.astrometry, pm = a.pmra != null ? Math.hypot(a.pmra, a.pmdec) / 1000 : null;
  if (pm != null) h += `<dt>Motion</dt><dd>${pm.toFixed(pm < 1 ? 3 : 2)}″ per year across the sky${a.rv != null ? `; ${a.rv > 0 ? 'receding' : 'approaching'} at ${Math.abs(a.rv).toFixed(1)} km/s` : ''}</dd>`;
  h += `<dt>Closest to us</dt><dd>${shellApproachLine(s)}</dd>`;
  h += '</dl>';
  h += `<p class="sunline">From here, the Sun would be a <b>V = ${fmt(prim.sunV, 1)}</b> star in <b>${esc(prim.sunConstellation)}</b>: ${prim.sunV <= NAKED_V ? 'visible to the naked eye' : 'too faint for the naked eye'}. ${skyAllowed(s) ? '' : `<span class="est">The sky from here is not drawn: its star list is cut for observers within ${SKY_OBS} pc of the Sun.</span>`}</p>`;
  h += `<h3>${s.n > 1 ? 'Components' : 'The object'}</h3>`;
  for (const o of mem) {
    const type = o.sptype ? esc(o.sptype) : o.spCombined ? `type unknown <span class="est">(combined light here: ${esc(o.spCombined)})</span>` : 'type unknown';
    h += `<div class="comp" data-anchor="${esc(o.id)}"><div class="comp-h"><b>${esc(o.name)}${shellUncertain(o) ? ' ?' : ''}</b><span>${type} · ${esc(o.group ? GROUP_LABEL[o.group] : 'class unknown')}</span></div><div class="kv">`;
    if (s.n > 1) h += `<span>distance <b>${distText(o.dist.pc)}</b> ${distRange(o)}</span>`;
    h += `<span ${physTitle(o.teff)}>T<sub>eff</sub> <b>${physText(o.teff, 3, ' K')}</b></span>`;
    h += `<span ${physTitle(o.mass)}>mass <b>${physText(o.mass, 2, ' M☉')}</b></span>`;
    h += `<span ${physTitle(o.lum)}>luminosity <b>${o.lum ? (o.lum.est ? '≈ ' : '') + sig(o.lum.v, 2) + ' L☉' : 'unknown'}</b></span>`;
    h += `<span>V <b>${o.V != null ? fmt(o.V, 2) : 'unknown'}</b>${o.V != null && o.Vsrc && o.Vsrc.startsWith('estimated') ? ' <span class="est">est.</span>' : ''}</span>`;
    h += '</div>';
    for (const pid of shellSameAs.get(o.id) || []) h += `<p class="est">The NASA Exoplanet Archive lists this object as the planet ${esc(PL.get(pid).name)} (below).</p>`;
    if (o.flags.includes('giant_no_teff')) h += `<p class="est">Temperature and luminosity unknown here: the census gives none, and the table used to estimate them from the spectral type is for dwarf stars, not for a ${/III|II|I(?![IV])/.test(o.sptype) ? 'giant' : 'subgiant'} like this one.</p>`;
    if (o.flags.includes('edge_20pc')) {
      h += '<div class="badges"><span class="badge edge">On the edge of 20 pc</span></div>';
      const d = o.dr4, other = d && d.dr4Plx != null && (d.dr4Plx < 50) !== (o.astrometry.plx < 50);
      if (o.astrometry.plx < 50) h += `<p class="est">Gaia DR4 puts it beyond 20 pc (${distText(o.dist.pc)}). It stays in this layer, whose members are the census's: ${SHELL_SRC} give ${fmt(d.k24Plx, 2)} mas.</p>`;
      else if (other) h += `<p class="est">Gaia DR4 (not adopted) would put it beyond 20 pc: ${fmt(d.dr4Plx, 2)} mas.</p>`;
    }
    if (o.flags.includes('dr4_inside_10pc')) h += `<p class="est">Gaia DR4 gives a parallax of ${fmt(o.dr4 && o.dr4.dr4Plx != null ? o.dr4.dr4Plx : o.astrometry.plx, 2)} mas, which would put it inside 10 pc. It is not in the 10 pc census and stays in this layer; the pipeline lists it for review.</p>`;
    h += '</div>';
  }
  if (shellArchive()) {
    const pls = mem.flatMap(o => o.planets.map(id => PL.get(id))), n = pls.length;
    h += planetSection(s, pls);
    if (s.kPlanets !== n) h += `<p class="note">${SHELL_SRC} count ${s.kPlanets || 'no'} planet${s.kPlanets === 1 ? '' : 's'} here; the NASA Exoplanet Archive, as retrieved ${esc((SH.planetsRetrieved || '').slice(0, 10))}, lists ${n || 'none'}${n ? ' (above)' : ''}.</p>`;
  }
  h += '<h3>Sources</h3>';
  for (const o of mem) {
    const x = o.astrometry;
    const d = o.dr4;
    h += `<details><summary>${s.n > 1 ? esc(o.name) + ': ' : ''}where these numbers come from${dr4Disputed(o) ? ', and where Gaia DR4 disagrees' : ''}</summary><div class="prov">`;
    if (d && d.plxSrc) {
      h += `<p>Parallax ${fmt(x.plx, 3)} ± ${fmt(x.plxErr, 3)} mas and proper motion: ${srcText(d.plxSrc)}${d.via ? `, measured for ${esc(d.via)}, whose measurement ${SHELL_SRC} also use for this one` : ''}${d.id && !d.via ? `, source ${esc(d.id)}` : ''}. ${SHELL_SRC} give ${fmt(d.k24Plx, 3)}${d.k24PlxErr != null ? ' ± ' + fmt(d.k24PlxErr, 3) : ''} mas, from ${shellRef(x.ref)}.</p>`;
      h += `<p>Position: ${d.posDr4 ? 'Gaia DR4, epoch J2017.5' : `as given by ${SHELL_SRC}`}.</p>`;
    } else {
      h += `<p>Parallax ${fmt(x.plx, 3)} ± ${fmt(x.plxErr, 3)} mas and proper motion: as given by ${SHELL_SRC}, from ${shellRef(x.ref)}${o.flags.includes('plx_from_companion') ? ' (measured for another member of the system and used for this one)' : ''}.</p>`;
      if (d && d.dr4Plx != null && isDispute(d.why)) h += plxCaveat(o, d.dr4Plx, d.dr4PlxErr, d.dr4Src, null);
      else if (d && d.dr4Plx != null) h += `<p>Gaia DR4 also gives ${fmt(d.dr4Plx, 3)} ± ${fmt(d.dr4PlxErr, 3)} mas (${srcText(d.dr4Src)}), ${esc(d.why)}.</p>`;
      else if (shellDr4() && !(d && d.donor)) h += `<p>Gaia DR4: ${d && d.id ? `source ${esc(d.id)} has no usable solution` : 'no source matched to this object'}.</p>`;
      if (d && d.donor && d.donorPlx != null) h += plxCaveat(o, d.donorPlx, d.donorPlxErr, d.donorSrc, d.donor);
    }
    h += `<p>Radial velocity: ${x.rv != null ? `${fmt(x.rv, 2)}${x.rvErr != null ? ' ± ' + fmt(x.rvErr, 2) : ''} km/s, ${d && d.rvSrc ? (d.rvSrc === 'gaiadr4_gaia_source' ? 'Gaia DR4 main catalog' : srcText(d.rvSrc)) : `Gaia, as given by ${SHELL_SRC}`}` : 'unknown, or not used (see the pipeline\'s shell report)'}</p>`;
    if (d && d.dr4Rv != null && isDispute(d.rvWhy) && x.rv != null) {
      const dv = d.dr4Rv - x.rv, n = Math.abs(dv) / Math.hypot(d.dr4RvErr || 0, x.rvErr || 0);
      h += `<p><b>Gaia DR4 disagrees on the radial velocity.</b> It gives ${fmt(d.dr4Rv, 2)} ± ${fmt(d.dr4RvErr, 2)} km/s (${d.dr4RvSrc === 'gaiadr4_gaia_source' ? 'Gaia DR4 main catalog' : srcText(d.dr4RvSrc)}), ${dv > 0 ? '+' : ''}${fmt(dv, 1)} km/s from the value above${isFinite(n) ? `: a difference of ${n.toFixed(0)}σ, far more than the two stated errors allow` : ''}. This map keeps the value above, as its rule does for any difference over 5σ and 2 km/s, so the star's path in the time view uses it. Neither value has been checked further here. A difference like this can come from orbital motion in a binary, or from a spectrum that is hard to measure.</p>`;
    } else if (d && d.dr4Rv != null) h += `<p>Gaia DR4 also gives a radial velocity of ${fmt(d.dr4Rv, 2)} ± ${fmt(d.dr4RvErr, 2)} km/s, ${esc(d.rvWhy)}.</p>`;
    h += `<p>Spectral type ${esc(o.sptype || 'unknown')}: ${o.sptype ? shellRef(o.sptypeRef) : '—'}</p>`;
    for (const [k, lab] of [['teff', 'Teff'], ['mass', 'Mass'], ['lum', 'Luminosity']]) if (o[k]) h += `<p>${lab}: ${esc(o[k].ref)}${o[k].est ? ' (estimate)' : ''}</p>`;
    if (o.V != null) h += `<p>V magnitude: ${esc(o.Vsrc)}</p>`;
    if (o.flags.includes('pos_sexagesimal_j2000')) h += `<p>Position: from the table's sexagesimal columns (J2000.0).</p>`;
    h += `<p>Identifiers: ${o.ids.length ? o.ids.map(esc).join(' · ') : '—'}</p></div></details>`;
  }
  h += `<p class="note">Census: ${refLink('2024ApJS..271...55K')} (${SHELL_SRC}). Link to this system: add <code>#${esc(s.id)}</code> to the page address.</p>`;
  return h;
}

// ---------- search: built on the first search, not at load (it is most of this layer's start-up time) ----------
let shellIndexed = !SH;
function shellIndex() {
  shellIndexed = true;
  for (const s of shellSys) for (const k of new Set([norm(s.name), norm(s.catalogName), ...s.catalogName.split(' & ').map(norm)]))
    INDEX.push({ k, type: 'system', id: s.id, label: s.name, sys: s.id, shell: true });
  for (const p of SH.planets || []) {
    const host = OBJ.get(p.host), letter = p.name.split(' ').pop(), keys = new Set([norm(p.name)]);
    if (/^[a-z]$/.test(letter)) { keys.add(norm(host.name + ' ' + letter)); keys.add(norm(SYS.get(p.system).name + ' ' + letter)); }
    for (const k of keys) INDEX.push({ k, type: 'planet', id: p.id, label: p.name, sys: p.system, status: p.status, shell: true });
  }
  for (const o of shellObj) {
    const s = SYS.get(o.system), multi = s.n > 1;
    for (const k of new Set([norm(o.name), norm(o.catalogName), ...o.ids.map(norm)]))
      INDEX.push({ k, type: multi ? 'object' : 'system', id: multi ? o.id : s.id, label: multi ? o.name : s.name, sys: s.id, shell: true });
  }
}
