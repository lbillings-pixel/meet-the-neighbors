// ---------- positions over time: slider, play, readout, closest approaches ----------
const chip = $('#timechip');
let playing = false, lastPlay = 0, playClock = 0;   // playClock: unrounded time while playing, since setTime rounds to 0.1 kyr
                                                     // and one frame's step at 120 Hz or more is under 0.05 kyr
const PLAY_RATE = 6;   // thousand years per second

function setTime(tk, opts = {}) {
  if (!opts.tween) tween = null;   // any other change of time ends a "Show it" in progress
  state.t = Math.max(-WINDOW_KYR, Math.min(WINDOW_KYR, Math.round(tk * 10) / 10));
  placeNodes(); rebuildPins(); rebuildDr4(); rebuildTrails();
  labelsDirty = true;
  if (opts.follow && state.selected) {           // keep a selected system centered while time moves
    const v = systemView(SYS.get(state.selected));
    ctl.target.copy(v.target); applyCamera();
  }
  requestRender();
  updateTimeUI();
}
function nowStats() {
  let near = null, inside = 0, total = 0;
  for (const s of D.systems) {
    if (!s.members.some(id => NODE.get(id).shown)) continue;
    total++;
    const d = NODE.get(s.primary).anchor.base.length();
    if (d <= 10) inside++;
    if (!near || d < near.d) near = { s, d };
  }
  if (shellOn()) for (const j of shellShown) {   // the 10–20 pc layer, while it is on
    const s = shellSys[j];
    total++;
    const d = Math.hypot(...xyzAt(OBJ.get(s.primary)));
    if (d <= 10) inside++;
    if (!near || d < near.d) near = { s, d };
  }
  return { near, inside, total };
}
function updateTimeUI() {
  const away = state.t !== 0;
  const show = away && !state.sky;
  if (show && chip.hidden) { chip.classList.remove('pop'); void chip.offsetWidth; chip.classList.add('pop'); }   // draw the eye when it appears
  chip.hidden = !show;
  if (away) $('#timechip-label').textContent = `Stars as they ${state.t > 0 ? 'will be' : 'were'} ${yearsText(state.t)}`;
  else if (!tween) for (const b of $$('[data-time-to][data-on]')) timeToLabel(b, false);   // back at the present
  if (state.panel !== 'time') return;
  const st = nowStats();
  $('#t-label').textContent = state.t ? yearsText(state.t)[0].toUpperCase() + yearsText(state.t).slice(1) : 'Now';
  const r = $('#t-range'); if (+r.value !== state.t) r.value = state.t;
  $('#t-stats').innerHTML = st.near
    ? `Nearest to the Sun: <button type="button" class="link" data-go="${esc(st.near.s.id)}">${esc(st.near.s.name)}</button>, ${distText(st.near.d)}. `
      + `${st.inside} of the ${st.total} systems shown are inside 10 pc${state.t ? ' at this time' : ''}.`
    : 'No systems shown: check the filters.';
  $('#t-play').textContent = playing ? 'Pause' : 'Play';
  $('#t-play').setAttribute('aria-pressed', String(playing));
}
// "Show it": play the motion from the current time to t (a closest approach) over a few seconds, framing the
// Sun and the visitor; with reduced motion, go straight there
let tween = null;
function timeTo(t, s) {
  stopPlay();
  const v = systemView(s);   // now: the approaching visitor is farther than it will be, so this frames both
  flyTo(new THREE.Vector3(), Math.max(4, v.target.length() * 2.6), {});
  if (reduced()) return setTime(t);
  // the motion starts once the camera has arrived, so it is not lost in the camera's own movement
  tween = { from: state.t, to: t, t0: performance.now() + (ctl.flight ? ctl.flight.dur + 200 : 0), dur: Math.max(1500, Math.min(5000, Math.abs(t - state.t) / 3.5 * 1000)) };
  requestRender();
}
function stepTime(now) {
  if (tween) {
    if (now < tween.t0) return true;
    const f = Math.min(1, (now - tween.t0) / tween.dur), e = f < 0.5 ? 2 * f * f : 1 - Math.pow(-2 * f + 2, 2) / 2;
    const tw = tween;
    if (f >= 1) tween = null;
    setTime(tw.from + (tw.to - tw.from) * e, { tween: true });
    return true;
  }
  if (!playing) return false;
  const dt = Math.min(0.1, (now - lastPlay) / 1000);
  lastPlay = now;
  playClock += dt * PLAY_RATE;
  const t = playClock;
  if (t >= WINDOW_KYR) { setTime(WINDOW_KYR, { follow: true }); stopPlay(); return true; }
  setTime(t, { follow: true });
  return true;
}
function startPlay() {
  if (state.t >= WINDOW_KYR) setTime(-WINDOW_KYR);
  playing = true; lastPlay = performance.now(); playClock = state.t;
  updateTimeUI(); requestRender();
}
function stopPlay() { playing = false; tween = null; updateTimeUI(); }

function approaches() {
  return D.systems.concat(shellOn() ? [...shellShown].map(j => shellSys[j]) : [])
    .filter(s => s.motion && s.motion.approach && Math.abs(s.motion.approach.t) <= WINDOW_KYR)
    .sort((a, b) => a.motion.approach.d - b.motion.approach.d);
}
// "0.96 pc (0.93–0.99)" in the current unit; the range only when it is not negligible
function approachText(a) {
  const k = state.unit === 'ly' ? PC_LY : 1, u = state.unit;
  const d = a.d * k, lo = a.dLo * k, hi = a.dHi * k;
  const dig = d < 10 ? 2 : 1;
  const rng = (hi - lo) / d > 0.02 ? ` (${lo.toFixed(dig)}–${hi.toFixed(dig)})` : '';
  return `${d.toFixed(dig)} ${u}${rng}`;
}

function showTime() {
  const m = D.meta.motion;
  const list = approaches();
  let h = '<h2>The neighborhood over time</h2>';
  h += `<p class="headline" id="t-label" aria-live="polite">Now</p>`;
  h += `<div class="timebar"><button type="button" id="t-play" aria-pressed="false">Play</button>`
    + `<input id="t-range" type="range" min="${-WINDOW_KYR}" max="${WINDOW_KYR}" step="0.5" value="${state.t}" aria-label="Thousands of years from now">`
    + `<button type="button" id="t-now">Now</button></div>`;
  h += `<div class="ticks"><span>${(WINDOW_KYR * 1000).toLocaleString('en-US')} years ago</span><span>now</span><span>${(WINDOW_KYR * 1000).toLocaleString('en-US')} years ahead</span></div>`;
  h += '<p id="t-stats"></p>';
  h += `<p>Each system moves in a straight line at its measured velocity relative to the Sun (from its parallax, proper motion and radial velocity); the faint lines are their tracks from today. `
    + `${m.sky_motion_only} systems${shellOn() ? ' within 10 pc' : ''} have no measured radial velocity, so only their motion across the sky is known: they are drawn faded once you leave the present. `
    + `Systems outside the 10 pc sphere at the chosen time are drawn faint.</p>`;
  h += shellOn() ? `<p class="note">With the 10–20 pc layer on, systems now between 10 and 20 pc that move inside 10 pc are shown too; stars now beyond 20 pc are not. `
    : `<p class="note">Only today's neighbors are on this map. Stars now farther than 10 pc that will move inside it are not (turn on the 10–20 pc layer under Filters for those now within 20 pc), so away from the present the sphere looks emptier than it will really be. `
    + `Straight-line motion is a good approximation over this span; the Galaxy's pull and orbits within systems are ignored.</p>`;
  h += `<h3>Closest approaches to the Sun</h3><p class="note">Within ±${(WINDOW_KYR * 1000).toLocaleString('en-US')} years, for the ${m.with_rv} systems within 10 pc with a measured radial velocity${shellOn() ? ', and systems in the 10–20 pc layer that come inside 10 pc' : ''}. Ranges cover the measurement uncertainties (16–84 %).</p>`;
  h += `<ul class="syslist">${list.slice(0, 15).map(s => `<li><button type="button" data-approach="${esc(s.id)}"><span>${esc(s.name)}${s.motion.accel && !s.motion.pmNote ? ' <span class="est" title="Gaia sees this star accelerating: part of its measured motion is orbital">*</span>' : ''}<br><span class="est">${yearsText(s.motion.approach.t)}</span></span><span class="d">${approachText(s.motion.approach)}</span></button></li>`).join('')}</ul>`;
  if (list.some(s => s.motion.accel && !s.motion.pmNote)) h += '<p class="note">* Gaia DR4 sees this star accelerating, so part of its measured motion is orbital and its long-term path is less certain (the range includes the spread between Gaia\'s motion models).</p>';
  openPanel('time', h, { short: true });
  setHash('time');
  updateTimeUI();
}
panelBody.addEventListener('input', e => {
  if (e.target.id !== 't-range') return;
  const v = +e.target.value;   // read first: stopping playback refreshes the slider
  stopPlay(); setTime(v, { follow: true });
});
panelBody.addEventListener('click', e => {
  if (e.target.id === 't-play') return playing ? stopPlay() : startPlay();
  if (e.target.id === 't-now') { stopPlay(); return setTime(0, { follow: true }); }
  const b = e.target.closest('[data-approach]');
  if (b) {
    const s = SYS.get(b.dataset.approach);
    state.selected = s.id; labelsDirty = true;
    timeTo(s.motion.approach.t, s);
  }
});
$('#timechip-now').addEventListener('click', () => { stopPlay(); setTime(0); });
$('#timechip-label').addEventListener('click', () => showTime());
