// Throwaway stress build: the 10-20 pc shell as dim points, and a timed test sequence.
// Appended to the page's one module script by tests/stress/build_stress.py, so it shares its scope.
{
  const T_START = performance.now();
  const SHELL_BYTES = +'__SHELL_BYTES__', PAGE_BYTES = +'__PAGE_BYTES__';
  let t = performance.now();
  const SH = JSON.parse(document.getElementById('shell-data').textContent);
  const shellParseMs = performance.now() - t;
  t = performance.now();
  JSON.parse(document.getElementById('neighborhood-data').textContent);
  const mainParseMs = performance.now() - t;
  const NS = SH.n;

  // ---------- timing: wrap the per-frame functions; sums per phase, divided by frames ----------
  const acc = {};
  const add = (k, ms) => { acc[k] = (acc[k] || 0) + ms; };
  const timed = (k, fn) => function (...a) { const t0 = performance.now(); try { return fn.apply(this, a); } finally { add(k, performance.now() - t0); } };
  updateStars = timed('updateStars', updateStars);
  updateLabels = timed('updateLabels', updateLabels);
  applyDeco = timed('applyDeco', applyDeco);      // includes writeDeco
  setTime = timed('setTime', setTime);            // placeNodes, pins, DR4, trails, and the shell
  { const r = renderer.render.bind(renderer); renderer.render = timed('render', r); }   // CPU side of the draw call only
  const raf0 = window.requestAnimationFrame.bind(window);
  // every rAF callback but ours: the page's whole frame loop
  window.requestAnimationFrame = cb => raf0(ts => { const t0 = performance.now(); try { cb(ts); } finally { add('frameJS', performance.now() - t0); } });

  // ---------- the shell as points ----------
  const sPos = new Float32Array(NS * 3), sCol = new Float32Array(NS * 3), sSize = new Float32Array(NS);
  for (let i = 0; i < NS; i++) {
    const c = teffRGB(SH.teff[i]);
    sCol.set(c, i * 3);
    const d = Math.hypot(SH.x[i], SH.y[i], SH.z[i]);
    const absG = SH.G[i] == null ? 14 : SH.G[i] - 5 * Math.log10(d / 10);
    sSize[i] = Math.max(1.6, Math.min(4.2, 4.2 - (absG - 2) * 0.2));
  }
  const gShell = new THREE.BufferGeometry();
  gShell.setAttribute('position', new THREE.BufferAttribute(sPos, 3));
  gShell.setAttribute('aColor', new THREE.BufferAttribute(sCol, 3));
  gShell.setAttribute('aSize', new THREE.BufferAttribute(sSize, 1));
  gShell.boundingSphere = new THREE.Sphere(new THREE.Vector3(), 1000);
  const shellMat = new THREE.ShaderMaterial({
    transparent: true, depthWrite: false, depthTest: false,
    uniforms: { uPx: starUniforms.uPx, uView: starUniforms.uView, uDark: starUniforms.uDark, uInk: starUniforms.uInk },
    vertexShader: `uniform float uPx; uniform float uView; attribute float aSize; attribute vec3 aColor; varying vec3 vC;
      void main(){ gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); gl_PointSize = (aSize * (0.4 + 0.6 * uView) + 1.0) * uPx; vC = aColor; }`,
    fragmentShader: `uniform float uDark; uniform vec3 uInk; varying vec3 vC;
      void main(){ float r = length(gl_PointCoord * 2.0 - 1.0); float a = 1.0 - smoothstep(0.55, 1.0, r); if (a < 0.02) discard;
        vec3 c = uDark > 0.5 ? vC : mix(vC * 0.75, uInk, 0.35); gl_FragColor = vec4(c, a * (uDark > 0.5 ? 0.5 : 0.65)); }`,
  });
  const shellPts = new THREE.Points(gShell, shellMat);
  shellPts.frustumCulled = false; shellPts.renderOrder = 6;
  scene.add(shellPts);
  const _v = new THREE.Vector3();
  function placeShell() {
    if (!shellPts.visible) return;   // moved again when shown
    const t0 = performance.now();
    const k = (state.t || 0) * PC_PER_KYR;
    for (let i = 0; i < NS; i++) {
      toDisplay([SH.x[i] + SH.vx[i] * k, SH.y[i] + SH.vy[i] * k, SH.z[i] + SH.vz[i] * k], _v);
      sPos[i * 3] = _v.x; sPos[i * 3 + 1] = _v.y; sPos[i * 3 + 2] = _v.z;
    }
    gShell.attributes.position.needsUpdate = true;
    add('placeShell', performance.now() - t0);
  }
  const _placeNodes = placeNodes;
  placeNodes = function () { _placeNodes(); placeShell(); };
  placeShell();
  requestRender();

  // stand-in for per-frame work over every shell object (as label scoring or picking would do if the
  // shell went through them): project every shell point to the screen
  let proxyOn = false;
  const _us = updateStars;
  updateStars = function () {
    _us();
    if (!proxyOn) return;
    const t0 = performance.now();
    let n = 0;
    for (let i = 0; i < NS; i++) {
      _v.set(sPos[i * 3], sPos[i * 3 + 1], sPos[i * 3 + 2]).project(camera);
      if (_v.z < 1 && Math.abs(_v.x) < 1 && Math.abs(_v.y) < 1) n++;
    }
    add('proxy', performance.now() - t0);
    return n;
  };

  // ---------- panel ----------
  const css = document.createElement('style');
  css.textContent = `#st-btn{position:fixed;right:8px;bottom:64px;z-index:9000;font:600 12px system-ui;padding:8px 10px;border-radius:8px;border:1px solid #f0c060;background:#2a2108;color:#f0c060}
#st-panel{position:fixed;left:6px;right:6px;top:6px;max-height:88vh;overflow:auto;z-index:9001;background:#0b0f18f2;color:#e8ecf4;border:1px solid #f0c060;border-radius:10px;padding:10px;font:12px system-ui;touch-action:pan-y}
#st-panel button{font:600 12px system-ui;padding:7px 9px;margin:0 6px 6px 0;border-radius:7px;border:1px solid #8892a6;background:#1a2133;color:#e8ecf4}
#st-panel pre{white-space:pre-wrap;word-break:break-word;font:11px/1.35 ui-monospace,Menlo,Consolas,monospace;margin:6px 0 0;user-select:text;-webkit-user-select:text}
#st-panel .warn{color:#f0c060;margin:0 0 8px}`;
  document.head.appendChild(css);
  const btn = document.createElement('button');
  btn.id = 'st-btn'; btn.type = 'button'; btn.textContent = 'Stress test';
  const panel = document.createElement('div');
  panel.id = 'st-panel'; panel.hidden = true;
  panel.innerHTML = `<p class="warn"><b>Test build, not for sharing.</b> The dim points are ${NS} objects between 10 and 20 pc from one unvetted census (Kirkpatrick et al. 2024), for timing only.</p>
<div><button type="button" id="st-run">Run test (about 45 s)</button><button type="button" id="st-shell">Shell: on</button><button type="button" id="st-frame">Frame 20 pc</button><button type="button" id="st-copy">Copy results</button><button type="button" id="st-close">Close</button></div>
<pre id="st-out"></pre>`;
  document.body.append(btn, panel);
  const out = panel.querySelector('#st-out');
  btn.addEventListener('click', () => { panel.hidden = !panel.hidden; });
  panel.querySelector('#st-close').addEventListener('click', () => { panel.hidden = true; });
  panel.querySelector('#st-copy').addEventListener('click', async e => {
    const b = e.currentTarget;
    try { await navigator.clipboard.writeText(out.textContent); b.textContent = 'Copied'; }
    catch { const r = document.createRange(); r.selectNodeContents(out); const sel = getSelection(); sel.removeAllRanges(); sel.addRange(r); b.textContent = 'Selected: copy it now'; }
    setTimeout(() => { b.textContent = 'Copy results'; }, 2500);
  });
  const setShell = on => { shellPts.visible = on; if (on) placeShell(); panel.querySelector('#st-shell').textContent = 'Shell: ' + (on ? 'on' : 'off'); requestRender(); };
  panel.querySelector('#st-shell').addEventListener('click', () => setShell(!shellPts.visible));
  const fit20 = () => fitRadius() * 21.2 / 11.2;
  panel.querySelector('#st-frame').addEventListener('click', () => { panel.hidden = true; flyTo(HOME.target, fit20(), { theta: HOME.theta, phi: HOME.phi }); });

  // ---------- load figures ----------
  let firstFrameMs = null;
  raf0(() => { firstFrameMs = performance.now(); });
  const framed = (() => { try { return window.top !== window; } catch { return true; } })();
  const nav = performance.getEntriesByType('navigation')[0];
  const info = () => [
    `UA: ${navigator.userAgent}`,
    `In a frame: ${framed ? 'yes' : 'no'} · DPR ${devicePixelRatio} (drawn at ${renderer.getPixelRatio()}) · map ${stage.clientWidth}x${stage.clientHeight} CSS px, canvas ${canvas.width}x${canvas.height} · view scale ${VIEW.toFixed(2)} · names cap ${labelBudget(stage.clientWidth, stage.clientHeight)}`,
    `Objects: ${nodes.length} in 10 pc + ${NS} shell points (${SH.systems.length} shell systems)`,
    `Page ${(PAGE_BYTES / 1048576).toFixed(2)} MB, of which shell data ${(SHELL_BYTES / 1024).toFixed(0)} KB (compact columns)`,
    `Load: page script done at ${T_START.toFixed(0)} ms after navigation start${nav && nav.domContentLoadedEventEnd ? `, DOMContentLoaded ${nav.domContentLoadedEventEnd.toFixed(0)} ms` : ''}${firstFrameMs ? `, first frame ${firstFrameMs.toFixed(0)} ms` : ''}`,
    `Parse: 10 pc data ${mainParseMs.toFixed(1)} ms, shell data ${shellParseMs.toFixed(1)} ms`,
  ].join('\n');

  // ---------- the test sequence ----------
  const PHASE_S = 4.5, SKIP_S = 0.5;
  const orbit = (k = 1) => (p, dt) => { ctl.theta += 0.7 * k * dt; ctl.phi = clampPhi(1.12 + 0.18 * Math.sin(p * 2)); applyCamera(); };
  const PHASES = [
    { key: 'orbit, shell off', shell: false, r: () => fitRadius(), step: orbit() },
    { key: 'orbit, shell on', shell: true, r: () => fitRadius(), step: orbit() },
    { key: 'orbit at 20 pc frame', shell: true, r: fit20, step: orbit() },
    { key: 'zoom sweep, shell on', shell: true, r: () => fitRadius(),
      step: (p, dt, base) => { ctl.radius = base * Math.exp(Math.log(0.25) * (0.5 - 0.5 * Math.cos(p * 2 * Math.PI / PHASE_S))); ctl.theta += 0.25 * dt; applyCamera(); } },
    { key: 'orbit, names off', shell: true, r: () => fitRadius(), names: false, step: orbit() },
    { key: 'time playing, shell off', shell: false, r: () => fitRadius(), time: true },
    { key: 'time playing, shell on', shell: true, r: () => fitRadius(), time: true },
    { key: 'orbit + per-object proxy', shell: true, r: () => fitRadius(), proxy: true, step: orbit() },
  ];
  let running = false;
  const pct = (a, q) => a.length ? a[Math.min(a.length - 1, Math.floor(q * a.length))] : NaN;
  function summarize(ph, iv, frames) {
    const s = [...iv].sort((a, b) => a - b);
    const per = k => (acc[k] || 0) / Math.max(1, frames);
    const secs = iv.reduce((a, b) => a + b, 0) / 1000;
    return { key: ph.key, frames, fps: iv.length / secs, med: pct(s, 0.5), p95: pct(s, 0.95), max: s[s.length - 1],
      over20: iv.filter(x => x > 20).length, over40: iv.filter(x => x > 40).length,
      js: per('frameJS'), jsMax: ph.jsMax, render: per('render'), stars: per('updateStars'), labels: per('updateLabels'),
      deco: per('applyDeco'), time: per('setTime'), shell: per('placeShell'), proxy: per('proxy') };
  }
  function report(rows, done) {
    const f = (x, d = 1) => Number.isFinite(x) ? x.toFixed(d) : '-';
    const lines = [info(), '', `${done ? 'Results' : 'Running…'} (each phase ${PHASE_S - SKIP_S} s measured; frame interval in ms; 60 Hz = 16.7 ms)`];
    for (const r of rows) {
      lines.push('', `${r.key}: ${f(r.fps, 0)} fps · interval median ${f(r.med)} p95 ${f(r.p95)} max ${f(r.max)} · >20 ms: ${r.over20}, >40 ms: ${r.over40}`,
        `  JS per frame ${f(r.js, 2)} (worst ${f(r.jsMax, 1)}): render call ${f(r.render, 2)}, stars ${f(r.stars, 2)}, labels ${f(r.labels, 2)}, rings/lines ${f(r.deco, 2)}`
        + (r.time ? `, setTime ${f(r.time, 2)} (incl. shell move)` : '') + (r.shell ? `, shell move ${f(r.shell, 2)}` : '') + (r.proxy ? `, proxy ${f(r.proxy, 2)}` : ''));
    }
    const ref = rows.find(r => r.key === 'orbit, shell off');
    if (ref && ref.med > 25) lines.push('', `NOTE: the reference phase ran at about ${f(1000 / ref.med, 0)} fps. Low Power Mode or an untouched frame can cap the page at 30 fps; turn Low Power Mode off and tap the map once, then run again.`);
    const orb = rows.find(r => r.key === 'orbit, shell on'), tm = rows.find(r => r.key === 'time playing, shell on');
    if (done && orb) {
      const k = (nodes.length + NS) / nodes.length;
      lines.push('', `Estimate, not measured: if all ${nodes.length + NS} objects went through today's per-object loops unchanged (x${k.toFixed(1)}), `
        + `stars + labels + rings/lines would take about ${f((orb.stars + orb.labels + orb.deco) * k, 1)} ms per frame while orbiting`
        + (tm ? ` and setTime about ${f(tm.time * k, 1)} ms while time plays` : '') + '. The plan limits labels and rings to the objects that can get them, so the real cost should be lower.');
    }
    out.textContent = lines.join('\n');
  }
  async function run() {
    if (running) return;
    running = true;
    const saved = { theta: ctl.theta, phi: ctl.phi, radius: ctl.radius, target: ctl.target.clone(), labels: state.filters.labels, shell: shellPts.visible, t: state.t };
    ctl.flight = null; ctl.vTheta = ctl.vPhi = 0;
    if (playing) stopPlay();
    const rows = [];
    report(rows, false);
    panel.hidden = true;
    for (const [i, ph] of PHASES.entries()) {
      btn.textContent = `Testing ${i + 1}/${PHASES.length}…`;
      ctl.target.set(0, 0, 0); ctl.theta = HOME.theta; ctl.phi = HOME.phi; ctl.radius = ph.r(); applyCamera();
      setShell(ph.shell);
      state.filters.labels = ph.names ?? true; labelsDirty = true;
      proxyOn = !!ph.proxy;
      if (ph.time) { setTime(-30); startPlay(); }
      const base = ctl.radius;
      await new Promise(resolve => {
        let t0 = null, last = null, measuring = false, jsMax = 0, prevJS = 0;
        const iv = [];
        const tick = ts => {
          if (t0 === null) { t0 = last = ts; raf0(tick); return; }
          const p = (ts - t0) / 1000, dt = (ts - last) / 1000;
          if (!measuring && p >= SKIP_S) { measuring = true; for (const k in acc) delete acc[k]; prevJS = 0; }
          else if (measuring) { iv.push(ts - last); const j = acc.frameJS || 0; jsMax = Math.max(jsMax, j - prevJS); prevJS = j; }
          last = ts;
          if (ph.step) ph.step(p, dt, base);
          if (p < PHASE_S) raf0(tick);
          else { ph.jsMax = jsMax; rows.push(summarize(ph, iv, iv.length)); resolve(); }
        };
        raf0(tick);
      });
      if (ph.time) stopPlay();
      report(rows, false);
    }
    proxyOn = false;
    setTime(saved.t);
    state.filters.labels = saved.labels; labelsDirty = true;
    setShell(saved.shell);
    Object.assign(ctl, { theta: saved.theta, phi: saved.phi, radius: saved.radius }); ctl.target.copy(saved.target); applyCamera();
    running = false;
    report(rows, true);
    btn.textContent = 'Stress test'; panel.hidden = false;
    window.__stress.last = rows;
  }
  panel.querySelector('#st-run').addEventListener('click', run);
  report([], false);
  out.textContent = info() + '\n\nTap "Run test" and keep your hands off the screen until it says Results. Then screenshot this panel (scroll for the rest).';
  window.__stress = { run, last: null, setShell, info };
}
