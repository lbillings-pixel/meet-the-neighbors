// ---------- camera controls: orbit / pan / zoom by mouse, touch and keyboard; fly-to ----------
const HOME = { target: new THREE.Vector3(0, 0, 0), radius: 30, theta: 0.65, phi: 1.12 };
// distance at which the 10 pc sphere (plus the arrows) just fits the narrower field of view
function fitRadius() {
  const w = stage.clientWidth || 800, h = stage.clientHeight || 600;
  const v = camera.fov * Math.PI / 180, hf = 2 * Math.atan(Math.tan(v / 2) * w / h);
  return 11.2 / Math.sin(Math.min(v, hf) / 2);
}
const ctl = { target: HOME.target.clone(), radius: HOME.radius, theta: HOME.theta, phi: HOME.phi,
  vTheta: 0, vPhi: 0, flight: null, moved: true };
const R_MIN = 0.02, R_MAX = 120;   // (far enough to frame the 20 pc layer on a phone)

function applyCamera() {
  const sp = Math.sin(ctl.phi);
  camera.position.set(
    ctl.target.x + ctl.radius * sp * Math.sin(ctl.theta),
    ctl.target.y + ctl.radius * Math.cos(ctl.phi),
    ctl.target.z + ctl.radius * sp * Math.cos(ctl.theta));
  camera.up.set(0, 1, 0);
  camera.lookAt(ctl.target);
  camera.near = Math.max(0.0005, ctl.radius * 0.005);
  camera.far = ctl.radius + 120;
  camera.updateProjectionMatrix();
  camera.updateMatrixWorld();
  ctl.moved = true;
  requestRender();
}
const clampPhi = p => Math.min(Math.PI - 0.03, Math.max(0.03, p));
function rotate(dx, dy) { if (state.sky) return skyRotate(dx, dy); ctl.theta -= dx; ctl.phi = clampPhi(ctl.phi - dy); applyCamera(); }
function zoom(f) { if (state.sky) return skyZoom(f); ctl.radius = Math.min(R_MAX, Math.max(R_MIN, ctl.radius * f)); applyCamera(); }
function pan(dxPx, dyPx) {
  const H = stage.clientHeight || 600;
  if (state.sky) return skyRotate(dxPx * Math.PI / H, dyPx * Math.PI / H);
  const k = 2 * Math.tan(camera.fov * Math.PI / 360) * ctl.radius / H;
  _right.setFromMatrixColumn(camera.matrixWorld, 0);
  _up.setFromMatrixColumn(camera.matrixWorld, 1);
  ctl.target.addScaledVector(_right, -dxPx * k).addScaledVector(_up, dyPx * k);
  if (ctl.target.length() > 40) ctl.target.setLength(40);
  applyCamera();
}
const ease = t => t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2;
function flyTo(target, radius, opts = {}) {
  const to = { target: target.clone(), radius: Math.min(R_MAX, Math.max(R_MIN, radius)),
    theta: opts.theta ?? ctl.theta, phi: opts.phi ?? ctl.phi };
  ctl.vTheta = ctl.vPhi = 0;
  if (reduced()) { ctl.flight = null; Object.assign(ctl, { target: to.target, radius: to.radius, theta: to.theta, phi: to.phi }); applyCamera(); return; }
  let dTheta = to.theta - ctl.theta;
  dTheta = ((dTheta + Math.PI) % (2 * Math.PI) + 2 * Math.PI) % (2 * Math.PI) - Math.PI;
  const dist = ctl.target.distanceTo(to.target);
  ctl.flight = { t0: performance.now(), dur: opts.dur ?? Math.min(2200, 900 + 160 * Math.sqrt(dist) * 3),
    from: { target: ctl.target.clone(), lr: Math.log(ctl.radius), theta: ctl.theta, phi: ctl.phi },
    to: { target: to.target, lr: Math.log(to.radius), theta: ctl.theta + dTheta, phi: to.phi } };
}
function stepControls(now) {
  let active = false;
  if (ctl.flight) {
    const f = ctl.flight, t = Math.min(1, (now - f.t0) / f.dur), e = ease(t);
    ctl.target.lerpVectors(f.from.target, f.to.target, e);
    // rise a little mid-flight so long hops read as travel, not a cut
    const lift = Math.sin(Math.PI * e) * Math.min(1.2, f.from.target.distanceTo(f.to.target) / 12);
    ctl.radius = Math.exp(f.from.lr + (f.to.lr - f.from.lr) * e + lift);
    ctl.theta = f.from.theta + (f.to.theta - f.from.theta) * e;
    ctl.phi = f.from.phi + (f.to.phi - f.from.phi) * e;
    applyCamera();
    if (t >= 1) ctl.flight = null;
    active = true;
  } else if (Math.abs(ctl.vTheta) > 1e-5 || Math.abs(ctl.vPhi) > 1e-5) {
    rotate(ctl.vTheta, ctl.vPhi);
    ctl.vTheta *= 0.92; ctl.vPhi *= 0.92;
    active = true;
  }
  return active;
}
function goHome() { if (state.sky) return skyLookAt(skyInfo.sunDir); flyTo(HOME.target, homeRadius(), { theta: HOME.theta, phi: HOME.phi }); }

// pointer input
const pointers = new Map();
let gesture = null;   // {mode, x0, y0, t0, moved, last, pinch}
canvas.addEventListener('contextmenu', e => e.preventDefault());
canvas.addEventListener('pointerdown', e => {
  canvas.setPointerCapture(e.pointerId);
  pointers.set(e.pointerId, { x: e.clientX, y: e.clientY });
  ctl.flight = null; ctl.vTheta = ctl.vPhi = 0;
  hideHint();
  if (pointers.size === 1) {
    gesture = { mode: (e.button === 2 || e.shiftKey || e.ctrlKey || e.metaKey) ? 'pan' : 'rotate', x0: e.clientX, y0: e.clientY,
      t0: performance.now(), moved: 0, last: { x: e.clientX, y: e.clientY, t: performance.now() } };
  } else if (pointers.size === 2) {
    const [a, b] = [...pointers.values()];
    gesture = { mode: 'pinch', moved: 99, d: Math.hypot(a.x - b.x, a.y - b.y), mx: (a.x + b.x) / 2, my: (a.y + b.y) / 2 };
  }
});
canvas.addEventListener('pointermove', e => {
  const p = pointers.get(e.pointerId);
  if (!p) { if (e.pointerType === 'mouse') queueHover(e); return; }
  const dx = e.clientX - p.x, dy = e.clientY - p.y;
  p.x = e.clientX; p.y = e.clientY;
  if (!gesture) return;
  if (gesture.mode === 'pinch' && pointers.size >= 2) {
    const [a, b] = [...pointers.values()];
    const d = Math.hypot(a.x - b.x, a.y - b.y), mx = (a.x + b.x) / 2, my = (a.y + b.y) / 2;
    if (gesture.d > 0 && d > 0) zoom(gesture.d / d);
    pan(mx - gesture.mx, my - gesture.my);
    gesture.d = d; gesture.mx = mx; gesture.my = my;
    return;
  }
  gesture.moved += Math.abs(dx) + Math.abs(dy);
  if (gesture.mode === 'pan') pan(dx, dy);
  else {
    const H = stage.clientHeight || 600, k = Math.PI / H;
    rotate(dx * k, dy * k);
    const now = performance.now(), dt = Math.max(1, now - gesture.last.t);
    gesture.vx = dx * k * 16 / dt; gesture.vy = dy * k * 16 / dt; gesture.last.t = now;
  }
  setTip(null);
});
function endPointer(e) {
  if (!pointers.has(e.pointerId)) return;
  pointers.delete(e.pointerId);
  if (!gesture) return;
  if (gesture.mode !== 'pinch' && pointers.size === 0) {
    const quick = performance.now() - gesture.t0 < 700;
    if (gesture.moved < 7 && quick) {
      const r = canvas.getBoundingClientRect();
      onPick(e.clientX - r.left, e.clientY - r.top);
    } else if (gesture.mode === 'rotate' && !reduced() && performance.now() - gesture.last.t < 60) {
      ctl.vTheta = gesture.vx || 0; ctl.vPhi = gesture.vy || 0;
    }
    gesture = null;
  } else if (pointers.size === 0) gesture = null;
  else if (pointers.size === 1) {       // pinch -> one finger left: continue as rotate
    const [p] = [...pointers.values()];
    gesture = { mode: 'rotate', x0: p.x, y0: p.y, t0: 0, moved: 99, last: { t: performance.now() } };
  }
}
canvas.addEventListener('pointerup', endPointer);
canvas.addEventListener('pointercancel', endPointer);
// leaving the map ends a hover like moving off a star: its name, ring and line give way at the next placement
canvas.addEventListener('pointerleave', e => { if (e.pointerType === 'mouse' && !pointers.size) { state.hover = null; setTip(null); labelsDirty = true; requestRender(); } });
canvas.addEventListener('wheel', e => {
  e.preventDefault();
  ctl.flight = null;
  const dy = e.deltaMode === 1 ? e.deltaY * 33 : e.deltaMode === 2 ? e.deltaY * 400 : e.deltaY;
  zoom(Math.exp(Math.max(-1, Math.min(1, dy * 0.0016))));
  hideHint();
}, { passive: false });

// keyboard: on the canvas, and globally when no text field has focus
function onKey(e) {
  const t = e.target;
  if (t && (t.tagName === 'INPUT' || t.tagName === 'TEXTAREA' || t.isContentEditable)) return;
  if (e.altKey || e.metaKey || e.ctrlKey) return;
  const step = 0.07;
  let used = true;
  if (e.key !== '0') ctl.flight = null;
  switch (e.key) {
    case 'ArrowLeft': e.shiftKey ? pan(40, 0) : rotate(-step, 0); break;
    case 'ArrowRight': e.shiftKey ? pan(-40, 0) : rotate(step, 0); break;
    case 'ArrowUp': e.shiftKey ? pan(0, 40) : rotate(0, -step); break;
    case 'ArrowDown': e.shiftKey ? pan(0, -40) : rotate(0, step); break;
    case '+': case '=': zoom(0.85); break;
    case '-': case '_': zoom(1 / 0.85); break;
    case '0': goHome(); break;
    case '/': $('#q').focus(); break;
    default: used = false;
  }
  if (used) { e.preventDefault(); hideHint(); }
}
canvas.addEventListener('keydown', onKey);
let hintTimer = setTimeout(hideHint, 9000);
function hideHint() { clearTimeout(hintTimer); $('#hint').classList.add('gone'); }
