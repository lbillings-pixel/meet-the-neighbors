// ---------- panels, system card, search, census, filters, about, legend ----------
const panel = $('#panel'), panelBody = $('#panel-body');

function openPanel(kind, html, opts = {}) {
  if (state.panel === 'tour' && kind !== 'tour') endTour();
  state.panel = kind;
  panelBody.innerHTML = html;
  panel.hidden = false;
  panel.classList.toggle('tall', !!opts.tall);
  panel.classList.toggle('short', !!opts.short);
  panelBody.scrollTop = 0;
  for (const b of $$('.tools [data-panel], .foot [data-panel]')) b.setAttribute('aria-pressed', String(b.dataset.panel === kind));
  if (opts.focus !== false) panel.focus?.();
  updateViewOffset();
}
function closePanel() {
  if (state.panel === 'tour') endTour();
  state.panel = null;
  panel.hidden = true;
  updateViewOffset();
  for (const b of $$('[data-panel]')) b.setAttribute('aria-pressed', 'false');
  if (state.selected) { state.selected = null; labelsDirty = true; requestRender(); }
  setHash('');
}
$('#panel-close').addEventListener('click', closePanel);
document.addEventListener('keydown', e => {
  if (e.key === 'Escape' && state.orrery && document.activeElement !== $('#q')) {   // planets -> the stars -> the map
    if (orr.level === 'planets' && multiStar(orr.sys)) setLevel('stars', orr.host.id); else exitOrrery();
  } else if (e.key === 'Escape' && !panel.hidden && document.activeElement !== $('#q')) closePanel();
  else if (e.key === 'Escape' && state.sky && document.activeElement !== $('#q')) exitSky();
  if (e.key === '/' && document.activeElement?.tagName !== 'INPUT') { e.preventDefault(); $('#q').focus(); }
});

// ---------- hash routing: plain #name only ----------
let ownHash = null;   // the hash this page set itself (its hashchange is ignored)
function setHash(id) {
  if (decodeURIComponent(location.hash.slice(1)) === id) return;
  ownHash = id;
  try { location.replace('#' + id); } catch { /* ignore */ }
}
function route() {
  const id = decodeURIComponent(location.hash.slice(1));
  if (ownHash !== null && id === ownHash) { ownHash = null; return; }
  ownHash = null;
  if (state.sky && id !== 'sky-' + state.sky) exitSky(false);
  if (state.orrery && !id.startsWith('orrery-' + state.orrery)) exitOrrery(false);
  if (!id) return;
  if (id.startsWith('orrery-')) {   // orrery-<system>[/<host>]
    const [sid, host] = id.slice(7).split('/');
    if (state.orrery === sid) { if (host && host !== (orr.host || {}).id) setLevel('planets', host); else if (!host && orr.level !== 'stars' && multiStar(orr.sys)) setLevel('stars'); return; }
    if (orreryAllowed(SYS.get(sid))) return enterOrrery(sid, host || null);
  }
  if (id.startsWith('sky-') && skyAllowed(SYS.get(id.slice(4)))) return enterSky(id.slice(4));
  if (id === 'time') return showTime();
  if (id === 'tour') return startTour();
  if (id === 'census') return showCensus();
  if (id === 'about') return showAbout();
  if (SYS.has(id)) return selectSystem(id, { fly: true });
  if (OBJ.has(id)) return selectSystem(OBJ.get(id).system, { object: id, fly: true });
  if (PL.has(id)) return selectSystem(PL.get(id).system, { planet: id, fly: true });
}
addEventListener('hashchange', route);

// ---------- selecting and flying ----------
function systemView(s) {
  if (s.shell) return shellView(s);
  const anchors = [...new Set(s.members.map(id => NODE.get(id).anchor))];
  const prim = NODE.get(s.primary).anchor;
  let spread = 0;
  for (const a of anchors) spread = Math.max(spread, a.base.distanceTo(prim.base));
  return { target: prim.base.clone(), radius: Math.max(s.n > 1 ? 0.55 : 0.8, spread * 3.2) };
}
function selectSystem(id, opts = {}) {
  const s = SYS.get(id);
  if (!s) return;
  if (s.shell) return selectShell(s, opts);
  // make sure the selected system is visible even if a filter hides it
  if (s.members.every(m => !NODE.get(m).shown)) {
    const o = OBJ.get(s.members[0]);
    if (o.census === 'candidate') state.filters.candidates = true;
    state.filters.groups[o.group] = true;
    Object.assign(state.filters, { planets: 'any', naked: false, mult: 'any' });
    saveFilters(); applyFilters();
  }
  state.selected = id;
  labelsDirty = true;
  if (opts.fly !== false) { const v = systemView(s); flyTo(v.target, opts.radius ?? v.radius); }
  if (!opts.keepPanel) openPanel('system', systemCard(s), { focus: false });
  setHash(opts.planet || (opts.object && opts.object !== s.id && s.n > 1 ? opts.object : s.id));
  if (opts.object || opts.planet) {
    const el = $(`[data-anchor="${CSS.escape(opts.planet || opts.object)}"]`, panelBody);
    if (el) setTimeout(() => el.scrollIntoView({ block: 'start', behavior: reduced() ? 'auto' : 'smooth' }), 60);
  }
  requestRender();
}

// ---------- the system card ----------
function raText(ra) { const h = ra / 15, hh = Math.floor(h), m = (h - hh) * 60, mm = Math.floor(m), ss = (m - mm) * 60; return `${hh}h ${String(mm).padStart(2, '0')}m ${ss.toFixed(1).padStart(4, '0')}s`; }
function decText(dec) { const s = dec < 0 ? '−' : '+', a = Math.abs(dec), d = Math.floor(a), m = (a - d) * 60, mm = Math.floor(m), ss = (m - mm) * 60; return `${s}${d}° ${String(mm).padStart(2, '0')}′ ${ss.toFixed(0).padStart(2, '0')}″`; }
const physText = (x, d, unit) => x ? `${x.est ? '≈ ' : ''}${sig(x.v, d)}${x.e ? ` ± ${sig(x.e, 2)}` : ''}${unit}` : 'unknown';
const physTitle = x => x ? `title="${esc(x.ref)}${x.est ? ' (estimate)' : ''}"` : '';
function badgesFor(objs) {
  const b = [];
  if (objs.some(o => o.census === 'candidate')) b.push('<span class="badge cand">Census candidate</span>');
  if (objs.some(o => o.flags.includes('on_edge'))) b.push('<span class="badge edge">On the edge of 10 pc</span>');
  if (objs.some(o => o.flags.includes('beyond_10pc'))) b.push('<span class="badge edge">Adopted distance beyond 10 pc</span>');
  if (objs.some(o => o.flags.includes('dr4_disagrees'))) b.push('<span class="badge edge">Gaia DR4 disagrees on distance</span>');
  if (objs.some(o => o.flags.includes('class_uncertain'))) b.push('<span class="badge cand">Class uncertain</span>');
  if (objs.some(o => o.flags.includes('addition'))) b.push('<span class="badge">Hand-added</span>');
  return b.join('');
}
const STATUS = { confirmed: ['conf', 'Confirmed'], candidate: ['cand', 'Candidate'], disputed: ['disp', 'Disputed'] };

function systemCard(s) {
  const mem = s.members.map(id => OBJ.get(id));
  const prim = OBJ.get(s.primary);
  const other = state.unit === 'ly' ? 'pc' : 'ly';
  const ly = lyOf(prim);
  const brightest = mem.filter(o => o.V != null).sort((a, b) => a.V - b.V)[0];
  const aka = [s.catalogName !== s.name ? s.catalogName : null, ...(s.aliases || [])].filter((v, i, a) => v && a.indexOf(v) === i && v !== s.name);
  const pls = mem.flatMap(o => o.planets.map(id => PL.get(id)));
  const pc = s.planets;
  const plBadges = (pc.confirmed ? `<span class="badge conf">${pc.confirmed} confirmed planet${pc.confirmed > 1 ? 's' : ''}</span>` : '')
    + (pc.candidate ? `<span class="badge cand">${pc.candidate} candidate</span>` : '') + (pc.disputed ? `<span class="badge disp">${pc.disputed} disputed</span>` : '');
  let h = `<h2 id="card-title">${esc(s.name)}</h2>`;
  if (aka.length) h += `<p class="aka">also ${aka.map(esc).join(' · ')}</p>`;
  h += `<div class="badges">${s.n > 1 ? `<span class="badge">${s.n} components</span>` : ''}${plBadges}${badgesFor(mem)}</div>`;
  h += actionRow(s);
  h += `<p class="big">${distText(prim.dist.pc)} <small>${distRange(prim)} · ${distText(prim.dist.pc, other)}</small></p>`;
  if (ly >= 1) h += `<p>Light from here takes ${ly.toFixed(1)} years to reach us: what we see tonight left around ${BUILT_YEAR - Math.round(ly)}.</p>`;
  h += '<dl class="facts">';
  h += `<dt>In our sky</dt><dd>${esc(prim.constellation)}${brightest ? `, V = ${fmt(brightest.V, 1)}${brightest.Vsrc && brightest.Vsrc.startsWith('estimated') ? ' (estimated)' : ''}` : ''}: ${s.nakedEye ? 'visible to the naked eye' : brightest ? 'too faint for the naked eye' : 'no visual magnitude available'}</dd>`;
  h += `<dt>Position</dt><dd>${raText(prim.astrometry.ra)}, ${decText(prim.astrometry.dec)} <span class="aka">(ICRS, epoch ${prim.astrometry.epoch})</span></dd>`;
  h += `<dt>Galactic</dt><dd>l ${fmt(prim.lb[0], 1)}°, b ${fmt(prim.lb[1], 1)}°</dd>`;
  const pm = prim.astrometry.pmra != null ? Math.hypot(prim.astrometry.pmra, prim.astrometry.pmdec) / 1000 : null;
  if (pm != null) h += `<dt>Motion</dt><dd>${pm.toFixed(pm < 1 ? 3 : 2)}″ per year across the sky${prim.astrometry.rv != null ? `; ${prim.astrometry.rv > 0 ? 'receding' : 'approaching'} at ${Math.abs(prim.astrometry.rv).toFixed(1)} km/s` : ''}</dd>`;
  h += `<dt>Closest to us</dt><dd>${approachLine(s)}</dd>`;
  h += '</dl>';
  h += `<p class="sunline">From here, the Sun would be a <b>V = ${fmt(prim.sunV, 1)}</b> star in <b>${esc(prim.sunConstellation)}</b>: ${prim.sunV <= NAKED_V ? 'visible to the naked eye' : 'too faint for the naked eye'}.</p>`;

  h += `<h3>${s.n > 1 ? 'Components' : 'The object'}</h3>`;
  for (const o of mem) h += componentBlock(o, s.n > 1);

  h += planetSection(s, pls);
  const sig4 = DR4.filter(x => x.system === s.id);
  if (sig4.length) {
    h += `<details${state.filters.dr4 ? ' open' : ''}><summary>Gaia DR4 companion signals (${sig4.length}, unconfirmed)</summary><div class="prov">`;
    h += '<p>Signals in the Gaia DR4 non-single-star and exoplanet-candidate tables. They may be known companions, new companions or artifacts; none is counted as a planet here.</p>';
    for (const x of sig4) h += `<p><b>${esc(OBJ.get(x.host).name)}</b>: ${esc(x.kind)}${x.solution ? ` (${esc(x.solution)})` : ''}${x.period ? `, P = ${esc(sig(x.period, 3))} d` : ''}${x.gaia_id ? ` · ${esc(x.gaia_id)}` : ''}${x.known_system ? ` · Gaia notes known system ${esc(x.known_system)}` : ''}${x.spurious ? ' · <span class="badge disp">flagged spurious by Gaia</span>' : ''}</p>`;
    h += '</div></details>';
  }
  h += '<h3>Sources</h3>';
  for (const o of mem) h += provenance(o, s.n > 1);
  if (s.bibcode) h += `<p class="note">System reference in the census: ${refLink(s.bibcode)}</p>`;
  h += `<p class="note">Link to this system: add <code>#${esc(s.id)}</code> to the page address.</p>`;
  return h;
}

// The card's row of buttons for the other views of a system: the Orrery, its sky, its closest pass
const ICON = {
  orrery: '<svg viewBox="0 0 24 24" aria-hidden="true"><ellipse cx="12" cy="12" rx="10" ry="5" fill="none" stroke="currentColor" stroke-width="1.6"/><circle cx="12" cy="12" r="2.6" fill="currentColor"/><circle cx="20.6" cy="9.6" r="1.9" fill="currentColor"/></svg>',
  sky: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.5l2 6.6 7 .4-5.6 4.2 2 6.8L12 16.4l-5.4 4.1 2-6.8L3 9.5l7-.4z" fill="currentColor"/></svg>',
  time: '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="M12 7v5l3.5 2.5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>',
};
function actBtn(attr, icon, label, desc) {
  return `<button type="button" class="actbtn" ${attr}>${ICON[icon]}<span><b>${label}</b><small>${desc}</small></span></button>`;
}
function actionRow(s, only = ['orrery', 'sky', 'time']) {
  const b = [];
  if (only.includes('orrery') && orreryAllowed(s)) {
    const nSt = orrStars(s).length, nPl = s.members.reduce((n, id) => n + OBJ.get(id).planets.length, 0);
    const what = [nSt > 1 ? `its ${nSt} ${nSt === 2 ? 'stars' : 'components'}` : '', nPl ? `${nSt > 1 ? '' : 'its '}${plural(nPl, 'planet')}` : ''].filter(Boolean).join(' and ');
    b.push(actBtn(`data-orrery="${esc(s.id)}"`, 'orrery', 'Orrery', `${what}, in motion`));
  }
  if (only.includes('sky') && skyAllowed(s)) b.push(actBtn(`data-sky-from="${esc(s.id)}"`, 'sky', 'See its sky', 'the night sky from there'));
  const a = s.motion?.approach;
  if (only.includes('time') && a && SYS.get(s.id) === s && Math.abs(a.t) >= 0.05 && Math.abs(a.t) <= WINDOW_KYR)
    b.push(actBtn(`data-time-to="${esc(s.id)}"`, 'time', 'Closest pass', `${yearsText(a.t)}: watch it move`));
  return b.length ? `<div class="actions">${b.join('')}</div>` : '';
}
// a closest-approach button while its motion is shown: it becomes the way back
function timeToLabel(btn, on) {
  const lab = btn.querySelector('b') || btn;
  if (on) { btn.dataset.label = lab.textContent; btn.dataset.on = '1'; lab.textContent = 'Back to now'; }
  else { if (btn.dataset.label) lab.textContent = btn.dataset.label; delete btn.dataset.on; }
}

// "0.96 pc in 27,800 years (0.93–0.99 pc)", or why there is no answer
function approachLine(s) {
  const m = s.motion;
  if (!m) return 'unknown: no measured motion';
  if (!m.rv) return 'unknown: no measured radial velocity, so only its motion across the sky is known';
  const a = m.approach;
  const when = Math.abs(a.t) < 0.05 ? 'about now' : yearsText(a.t);
  let h;
  if (Math.abs(a.t) > WINDOW_KYR) h = `${approachText(a)}, ${when}: too far off for straight-line motion to be reliable`;
  else h = `${approachText(a)}, ${when} <button type="button" class="link" data-time-to="${esc(s.id)}">show</button>`;
  if (m.accel) h += `<br><span class="est">Gaia sees ${m.pmNote ? 'this star accelerating; its long-baseline Hipparcos–Gaia motion is used' : 'this star accelerating, so part of its measured motion is orbital and its long-term path is less certain'}.</span>`;
  return h;
}

function componentBlock(o, multi) {
  const t = o.teff, flags = badgesFor([o]);
  let h = `<div class="comp" data-anchor="${esc(o.id)}"><div class="comp-h"><b>${esc(o.name)}</b><span>${o.sptype ? esc(o.sptype) : 'type unknown'} · ${esc(GROUP_LABEL[o.group])}${o.groupFromCategory ? ' (from census category)' : ''}</span></div>`;
  h += '<div class="kv">';
  if (multi) h += `<span>distance <b>${distText(o.dist.pc)}</b> ${distRange(o)}</span>`;
  h += `<span ${physTitle(t)}>T<sub>eff</sub> <b>${physText(t, 3, ' K')}</b></span>`;
  h += `<span ${physTitle(o.mass)}>mass <b>${physText(o.mass, 2, ' M☉')}</b></span>`;
  h += `<span ${physTitle(o.lum)}>luminosity <b>${o.lum ? (o.lum.est ? '≈ ' : '') + sig(o.lum.v, 2) + ' L☉' : 'unknown'}</b></span>`;
  if (o.radius) h += `<span ${physTitle(o.radius)}>radius <b>${physText(o.radius, 2, ' R☉')}</b></span>`;
  h += `<span>V <b>${o.V != null ? fmt(o.V, 2) : 'unknown'}</b>${o.V != null && o.Vsrc && o.Vsrc.startsWith('estimated') ? ' <span class="est">est.</span>' : ''}</span>`;
  h += '</div>';
  if (flags) h += `<div class="badges">${flags}</div>`;
  if (o.comment) h += `<p class="note">Note from the 10 pc census (2023): ${esc(o.comment)}</p>`;
  for (const n of o.notes || []) h += `<p class="note">${esc(n.text)} ${refLink(n.ref)}</p>`;
  return h + '</div>';
}

// the card's planet list, grouped by host, each host with its orbit schematic (also used by the 10–20 pc layer's card)
function planetSection(s, pls) {
  if (!pls.length) return '';
  let h = '<h3>Planets</h3>';
  const byHost = new Map();
  for (const p of pls) { if (!byHost.has(p.host)) byHost.set(p.host, []); byHost.get(p.host).push(p); }
  for (const [host, list] of byHost) {
    list.sort((a, b) => (a.a[0] ?? 1e9) - (b.a[0] ?? 1e9));
    const ho = OBJ.get(host);
    if (byHost.size > 1 || s.n > 1) h += `<h4>Around ${esc(ho.name)}</h4>`;
    h += orbitSVG(ho, list);
    for (const p of list) h += planetBlock(p);
  }
  return h;
}
function planetBlock(p) {
  const [cls, word] = STATUS[p.status];
  let h = `<div class="planet" data-anchor="${esc(p.id)}"><div class="comp-h"><b>${esc(p.name)}</b><span class="badge ${cls}">${word}</span></div><div class="kv">`;
  const a = p.a[0], P = p.period[0], m = p.mass[0];
  h += p.aDerived   // the archive gives no orbit size: worked out from the period and the star's mass (Kepler's third law)
    ? `<span>orbit <b>≈ ${sig(a, 2)} AU</b> <span class="est">from its period and the star's mass</span></span>`
    : a != null && P == null ? `<span>separation <b>${sig(a, 3)} AU</b> <span class="est">no orbit known</span></span>`
    : `<span>orbit <b>${a != null ? sig(a, 3) + ' AU' : 'unknown'}</b></span>`;
  if (P != null) h += `<span>period <b>${P < 1000 ? sig(P, 3) + ' d' : sig(P / 365.25, 3) + ' yr'}</b></span>`;
  if (m != null) h += p.massKind === 'M-R relationship'   // the archive's estimate from the radius, not a measurement
    ? `<span>mass <b>≈ ${sig(m, 2)} M⊕</b> <span class="est">estimated from its radius, not measured</span></span>`
    : `<span>${p.massKind === 'Msini' ? 'minimum mass' : 'mass'} <b>${sig(m, 3)} M⊕</b>${p.mass[1] == null && p.mass[2] == null ? ` <span class="est">${p.rangesInNote ? 'range in the note below' : 'no uncertainty given'}</span>` : ''}</span>`;
  if (p.radius != null && p.radiusMeasured) h += `<span>radius <b>${sig(p.radius, 3)} R⊕</b></span>`;
  if (p.year) h += `<span>${esc(p.method || '')} ${p.year}</span>`;
  h += '</div>';
  if (p.orbitNote) h += `<p class="note">${esc(p.orbitNote)}</p>`;
  if (p.note) h += `<p class="note">${esc(p.note)}${p.asOf ? ` <span class="est">(status as of ${esc(p.asOf)})</span>` : ''}</p>`;
  if (p.sameAs && OBJ.has(p.sameAs)) h += `<p class="note">The census lists this planet as a member of the system too: ${esc(OBJ.get(p.sameAs).name)}, among the components above.</p>`;
  const seen = [(p.discRef || {}).text, (p.aRef || {}).text];
  const refs = [p.discRef ? 'discovery ' + refLink(p.discRef) : '', p.aRef && p.aRef.text !== (p.discRef || {}).text ? (P == null ? 'separation ' : 'orbit ') + refLink(p.aRef) : '',
    m != null && p.massRef && !seen.includes(p.massRef.text) ? 'mass ' + refLink(p.massRef) : '', ...(p.refs || []).map(refLink)].filter(Boolean);
  if (refs.length) h += `<p class="note">${refs.join(' · ')}</p>`;
  return h + '</div>';
}

// To-scale, face-on orbit schematic: the star at the left edge, each orbit a circle about it
// (clipped to the box, so only the visible arc shows), the habitable zone as a shaded ring.
let orbitSeq = 0;
function orbitSVG(host, list) {
  const drawn = list.filter(p => p.a[0] != null);
  const hz = D.hz[host.id];
  if (!drawn.length) return '<p class="note">Orbits unknown: no schematic.</p>';
  const amaxP = Math.max(...drawn.map(p => p.a[0]));
  const amax = Math.max(amaxP, hz ? Math.min(hz.outer, 4 * amaxP) : 0);
  const W = 360, H = 130, x0 = 14, cy = H - 22, top = 6;
  const sx = (W - x0 - 26) / (amax * 1.06);
  const R = a => a * sx;
  const id = 'oc' + (++orbitSeq);
  let g = `<defs><clipPath id="${id}"><rect x="0" y="${top}" width="${W}" height="${cy - top}"/></clipPath></defs><g clip-path="url(#${id})">`;
  if (hz) {
    const ri = R(hz.inner), ro = R(hz.outer);
    g += `<path fill-rule="evenodd" fill="var(--ok)" fill-opacity=".16" d="M${x0 - ro} ${cy} a${ro} ${ro} 0 1 0 ${2 * ro} 0 a${ro} ${ro} 0 1 0 ${-2 * ro} 0 Z M${x0 - ri} ${cy} a${ri} ${ri} 0 1 0 ${2 * ri} 0 a${ri} ${ri} 0 1 0 ${-2 * ri} 0 Z"/>`;
  }
  const dots = [];
  drawn.forEach((p, k) => {
    const r = R(p.a[0]);
    const dash = p.status === 'candidate' ? ' stroke-dasharray="3 3"' : p.status === 'disputed' ? ' stroke-dasharray="1 3"' : '';
    const col = p.status === 'disputed' ? 'var(--accent)' : 'var(--ink)';
    g += `<circle cx="${x0}" cy="${cy}" r="${r.toFixed(2)}" fill="none" stroke="${col}" stroke-opacity=".45"${dash}/>`;
    // the visible part of this circle runs from angle 0 (on the axis) up to thMax
    const thMax = Math.asin(Math.min(1, (cy - top - 8) / Math.max(r, 1e-6)));
    const th = thMax * [0.55, 0.3, 0.8][k % 3];
    dots.push({ p, x: x0 + r * Math.cos(th), y: cy - r * Math.sin(th), col });
  });
  g += '</g>';
  for (const d of dots) {
    g += `<circle cx="${d.x.toFixed(1)}" cy="${d.y.toFixed(1)}" r="3.2" fill="${d.p.status === 'confirmed' ? 'var(--ink)' : 'var(--bg)'}" stroke="${d.col}"/>`;
    const letter = d.p.name.startsWith(host.name) ? d.p.name.slice(host.name.length).trim() : d.p.name.split(' ').pop();
    if (letter && letter.length < 4) g += `<text x="${(d.x + 5).toFixed(1)}" y="${(d.y - 5).toFixed(1)}">${esc(letter)}</text>`;
  }
  const nice = [0.01, 0.02, 0.05, 0.1, 0.2, 0.5, 1, 2, 5, 10, 20, 50].filter(v => v <= amax * 0.6).pop() || amax;
  g += `<line x1="${x0}" y1="${H - 6}" x2="${(x0 + R(nice)).toFixed(1)}" y2="${H - 6}" stroke="var(--muted)"/><text x="${(x0 + R(nice) + 4).toFixed(1)}" y="${H - 3}">${nice} AU</text>`;
  if (hz) g += `<text x="${W - 4}" y="${H - 3}" text-anchor="end">shaded: habitable zone${hz.est ? ' (estimated)' : ''}</text>`;
  g += `<circle cx="${x0}" cy="${cy}" r="4.5" fill="${cssRGB(teffRGB(teffOf(host)))}" stroke="var(--ink)" stroke-width=".6"/>`;
  const missing = list.length - drawn.length;
  return `<svg class="orbit" viewBox="0 0 ${W} ${H}" role="img" aria-label="Orbits of the planets of ${esc(host.name)}, to scale${hz ? ', with the habitable zone' : ''}">${g}</svg>`
    + `<p class="note">To scale, seen face-on, each orbit drawn as a circle at its semi-major axis${drawn.some(p => p.period[0] == null) ? ` (for ${drawn.filter(p => p.period[0] == null).map(p => esc(p.name)).join(', ')}: its separation from the star, as no orbit is known)` : ''}.${hz ? ' Habitable zone: Kopparapu et al. (2014), conservative limits.' : ''}${missing ? ` ${missing} not drawn (orbit unknown).` : ''}</p>`;
}

function provenance(o, multi) {
  const a = o.astrometry;
  let h = `<details><summary>${multi ? esc(o.name) + ': ' : ''}where these numbers come from</summary><div class="prov">`;
  h += `<p>Parallax ${fmt(a.plx, 3)} ± ${fmt(a.plxErr, 3)} mas: ${srcText(a.src.plx)}</p>`;
  if (a.pmra != null) h += `<p>Proper motion ${fmt(a.pmra, 1)}, ${fmt(a.pmdec, 1)} mas/yr: ${srcText(a.src.pm)}</p>`;
  h += `<p>Radial velocity: ${a.rv != null ? `${fmt(a.rv, 2)}${a.rvErr != null ? ' ± ' + fmt(a.rvErr, 2) : ''} km/s, ${srcText(a.src.rv)}` : 'unknown'}</p>`;
  h += `<p>Spectral type ${esc(o.sptype || 'unknown')}: ${refLink(o.sptypeRef) || 'no reference'}</p>`;
  for (const [k, lab] of [['teff', 'Teff'], ['mass', 'Mass'], ['radius', 'Radius'], ['lum', 'Luminosity']])
    if (o[k]) h += `<p>${lab}: ${esc(o[k].ref)}${o[k].est ? ' (estimate)' : ''}</p>`;
  if (o.V != null) h += `<p>V magnitude: ${esc(o.Vsrc)}</p>`;
  for (const x of o.history || []) h += `<p>Replaced: parallax ${fmt(x.plx, 3)} ± ${fmt(x.plx_err, 3)} mas from ${srcText(x.src)}</p>`;
  if (o.rvAlt) h += `<p>Gaia DR4 gives a radial velocity of ${fmt(o.rvAlt.rv, 2)} ± ${fmt(o.rvAlt.rv_err, 2)} km/s (${srcText(o.rvAlt.src)}), ${esc(o.rvAlt.reason)}.</p>`;
  if (o.dr4Alt) h += `<p>Gaia DR4 also gives ${fmt(o.dr4Alt.plx, 3)} ± ${fmt(o.dr4Alt.plx_err, 3)} mas (${srcText(o.dr4Alt.src)}), ${esc(o.dr4Alt.reason)}.</p>`;
  if (o.k24) h += `<p>Cross-check: Kirkpatrick et al. 2024 list it as “${esc(o.k24.name)}”${o.k24.plx ? `, parallax ${fmt(o.k24.plx, 2)} mas (${esc(o.k24.plxRef || '')})` : ''}.</p>`;
  else h += '<p>Cross-check: no match in Kirkpatrick et al. 2024 (see census_diff report).</p>';
  const ids = Object.entries(o.ids).filter(([k]) => k !== 'reyle' && k !== 'common').map(([k, v]) => `${k.replace('gaia_', 'Gaia ').replace('edr3', 'EDR3').replace('dr2', 'DR2').replace('dr4', 'DR4').replace('simbad', 'SIMBAD').replace(/^(gj|hd|hip)$/, '')}${/^(gj|hd|hip)$/.test(k) ? '' : ' '}${esc(v)}`.trim());
  h += `<p>Identifiers: ${ids.join(' · ')}</p></div></details>`;
  return h;
}

panelBody.addEventListener('click', e => {
  const go = e.target.closest('[data-go]');
  if (go) selectSystem(go.dataset.go, { fly: true });
  const sky = e.target.closest('[data-sky-from]');
  if (sky) enterSky(sky.dataset.skyFrom);
  const orb = e.target.closest('[data-orrery]');
  if (orb) enterOrrery(orb.dataset.orrery);
  const tt = e.target.closest('[data-time-to]');
  if (tt) {
    if (tt.dataset.on) { stopPlay(); setTime(0, { follow: true }); return; }
    timeTo(SYS.get(tt.dataset.timeTo).motion.approach.t, SYS.get(tt.dataset.timeTo));
    timeToLabel(tt, true);
  }
});

// ---------- search ----------
const GREEK = { α: 'alpha', β: 'beta', γ: 'gamma', δ: 'delta', ε: 'epsilon', ζ: 'zeta', η: 'eta', θ: 'theta', ι: 'iota', κ: 'kappa', λ: 'lambda', μ: 'mu', ν: 'nu', ξ: 'xi', ο: 'omicron', π: 'pi', ρ: 'rho', σ: 'sigma', τ: 'tau', υ: 'upsilon', φ: 'phi', χ: 'chi', ψ: 'psi', ω: 'omega' };
function norm(q) {
  let s = q.replace(/[α-ω]/g, c => (GREEK[c] || c) + ' ').replace(/[¹²³]/g, c => ({ '¹': '1', '²': '2', '³': '3' }[c])).replace(/−/g, '-');
  s = s.normalize('NFKD').replace(/[^\x00-\x7f]/g, '').toLowerCase().trim();
  s = s.replace(/^(gliese|gl)\s*/, 'gj');
  return s.replace(/[^a-z0-9+\-]/g, '').replace(/-/g, '');
}
const INDEX = [];
for (const s of D.systems) for (const k of s.keys) INDEX.push({ k, type: 'system', id: s.id, label: s.name, sys: s.id });
for (const o of D.objects) {
  const s = SYS.get(o.system);
  for (const k of o.keys) INDEX.push({ k, type: s.n > 1 ? 'object' : 'system', id: s.n > 1 ? o.id : s.id, label: s.n > 1 ? o.name : s.name, sys: s.id });
  for (const k of [norm(o.name), norm(o.designation)]) INDEX.push({ k, type: s.n > 1 ? 'object' : 'system', id: s.n > 1 ? o.id : s.id, label: s.n > 1 ? o.name : s.name, sys: s.id });
}
for (const p of D.planets) {
  const host = OBJ.get(p.host), letter = p.name.split(' ').pop();
  const keys = new Set([norm(p.name)]);
  if (/^[a-z]$/.test(letter)) {   // "Proxima Centauri b", "Proxima b", "α Centauri ... b"
    keys.add(norm(host.name + ' ' + letter)); keys.add(norm(host.name.split(' ')[0] + ' ' + letter));
    keys.add(norm(SYS.get(p.system).name + ' ' + letter));
  }
  for (const k of keys) INDEX.push({ k, type: 'planet', id: p.id, label: p.name, sys: p.system, status: p.status });
}
function search(q) {
  const n = norm(q);
  if (!n) return [];
  if (!shellIndexed) shellIndex();
  const alpha = n.match(/^[a-z+]+/)?.[0] || '', digits = n.slice(alpha.length).replace(/[^0-9]/g, '');
  const best = new Map();
  for (const e of INDEX) {
    let sc = 0;
    if (e.k === n) sc = 100;
    else if (e.k.startsWith(n)) sc = 80 - Math.min(20, e.k.length - n.length) / 2;
    else if (alpha && digits.length >= 2 && e.k.startsWith(alpha) && e.k.includes(digits)) sc = 55;
    else if (n.length >= 3 && e.k.includes(n)) sc = 40;
    if (!sc) continue;
    if (e.type === 'system') sc += 3;
    if (e.shell && sc < 100) sc -= shellOn() ? 5 : 30;   // the 10 pc map first, unless the name is exact
    const key = e.type + ':' + e.id;
    if (!best.has(key) || best.get(key).sc < sc) best.set(key, { ...e, sc });
  }
  return [...best.values()].sort((a, b) => b.sc - a.sc || SYS.get(a.sys).dist.pc - SYS.get(b.sys).dist.pc).slice(0, 8);
}
const qEl = $('#q'), resEl = $('#results');
let results = [], cursor = -1;
function renderResults() {
  if (!qEl.value.trim()) { resEl.hidden = true; qEl.setAttribute('aria-expanded', 'false'); return; }
  resEl.innerHTML = results.length ? results.map((r, i) => {
    const s = SYS.get(r.sys);
    const meta = (r.type === 'planet' ? `planet · ${r.status}` : r.type === 'object' ? `in ${s.name} · ${distText(OBJ.get(r.id).dist.pc)}` : distText(s.dist.pc)) + (r.shell ? ' · 10–20 pc layer' : '');
    return `<li role="option" id="res-${i}" data-i="${i}" aria-selected="${i === cursor}"><span class="r-name">${esc(r.label)}</span><span class="r-meta">${esc(meta)}</span></li>`;
  }).join('') : `<li class="r-empty">Nothing within ${SH ? 20 : 10} pc by that name.</li>`;
  resEl.hidden = false;
  qEl.setAttribute('aria-expanded', 'true');
  if (cursor >= 0) qEl.setAttribute('aria-activedescendant', 'res-' + cursor); else qEl.removeAttribute('aria-activedescendant');
}
function choose(r) {
  if (!r) return;
  resEl.hidden = true; qEl.setAttribute('aria-expanded', 'false');
  qEl.blur();
  if (state.sky && skyAllowed(SYS.get(r.sys))) return enterSky(r.sys);   // in the sky view, search moves the observer
  if (state.sky) exitSky(false);
  if (state.orrery) exitOrrery(false);
  if (r.type === 'planet') selectSystem(r.sys, { planet: r.id, fly: true });
  else if (r.type === 'object') selectSystem(r.sys, { object: r.id, fly: true });
  else selectSystem(r.id, { fly: true });
}
qEl.addEventListener('input', () => { results = search(qEl.value); cursor = results.length ? 0 : -1; renderResults(); });
qEl.addEventListener('keydown', e => {
  if (e.key === 'ArrowDown') { cursor = Math.min(results.length - 1, cursor + 1); renderResults(); e.preventDefault(); }
  else if (e.key === 'ArrowUp') { cursor = Math.max(0, cursor - 1); renderResults(); e.preventDefault(); }
  else if (e.key === 'Escape') { qEl.value = ''; renderResults(); }
});
$('#search-form').addEventListener('submit', e => { e.preventDefault(); choose(results[Math.max(0, cursor)]); });
resEl.addEventListener('pointerdown', e => { const li = e.target.closest('[data-i]'); if (li) { e.preventDefault(); choose(results[+li.dataset.i]); } });
qEl.addEventListener('blur', () => setTimeout(() => { resEl.hidden = true; }, 150));
qEl.addEventListener('focus', () => { if (qEl.value.trim()) renderResults(); });

// ---------- census panel (live counts under the current filters) ----------
function visibleSets() {
  const objs = D.objects.filter(objectPasses);
  const sys = D.systems.filter(s => s.members.some(id => objectPasses(OBJ.get(id))));
  return { objs, sys };
}
const bar = (label, n, max, color) => `<div class="row"><span>${label}</span><span class="bar-o"><span class="bar-i" style="width:${max ? (100 * n / max).toFixed(1) : 0}%${color ? ';background:' + color : ''}"></span></span><span class="n">${n}</span></div>`;
function showCensus() {
  const { objs, sys } = visibleSets();
  const all = D.objects;
  const filtered = objs.length !== all.filter(o => o.census !== 'candidate').length || state.filters.candidates;
  const byG = GROUP_ORDER.map(g => [g, objs.filter(o => o.group === g).length]);
  const maxG = Math.max(...byG.map(x => x[1]));
  const mult = [['Single', sys.filter(s => s.n === 1).length], ['Double', sys.filter(s => s.n === 2).length], ['Triple or more', sys.filter(s => s.n >= 3).length]];
  const pls = D.planets.filter(p => sys.some(s => s.id === p.system));
  const plc = ['confirmed', 'candidate', 'disputed'].map(k => [k, pls.filter(p => p.status === k).length]);
  const nAcc = all.filter(o => o.census === 'accepted').length, nCand = all.filter(o => o.census === 'candidate').length, nAdd = all.filter(o => o.census === 'addition').length;
  const srcN = k => all.filter(o => (o.astrometry.src.plx || '').startsWith(k)).length;
  let h = `<h2>The census</h2><p class="headline">${objs.length} stars, white dwarfs and brown dwarfs in ${sys.length} systems within 10 pc${filtered ? ' <span class="est">(current filters)</span>' : ''}</p>`;
  if (SH) h += `<p class="note">The counts below are for the inner 10 pc. The 10–20 pc layer adds ${SH.count.objects.toLocaleString('en-US')} objects in ${SH.count.systems.toLocaleString('en-US')} systems${shellArchive() ? ` and ${SH.planets.length} planets and planet claims` : ''}, from one census (see About).</p>`;
  h += `<div class="rows">${byG.map(([g, n]) => bar(`<span class="sw" style="display:inline-block;width:9px;height:9px;border-radius:50%;margin-right:6px;background:${cssRGB(teffRGB(GROUP_TEFF[g]))}"></span>${g === 'BD' ? 'Brown dwarfs, no type' : GROUP_LABEL[g]}`, n, maxG, cssRGB(teffRGB(GROUP_TEFF[g])))).join('')}</div>`;
  h += `<h3>Systems</h3><div class="rows">${mult.map(([l, n]) => bar(l, n, sys.length)).join('')}</div>`;
  h += `<p>${sys.filter(s => s.nakedEye).length} of these systems can be seen with the naked eye (V ≤ ${NAKED_V}).</p>`;
  h += `<h3>Planets</h3><div class="rows">${plc.map(([k, n]) => bar(STATUS[k][1], n, Math.max(...plc.map(x => x[1])))).join('')}</div>`;
  h += `<p>${sys.filter(s => s.planets.confirmed).length} systems have at least one confirmed planet. Candidates and disputed claims are labeled as such everywhere.</p>`;
  h += `<h3>How sure is this?</h3>`;
  h += `<p>${all.filter(o => o.flags.includes('on_edge')).length} objects are <b>on the edge</b>: consistent with 10 pc only within their uncertainties, or with a distance that is only an estimate. Their names end in “?”, and they carry a dashed ring wherever the map draws rings (see the Key).</p>`;
  h += `<p>${nCand} <b>census candidates</b> are ${state.filters.candidates ? 'shown' : 'hidden; turn them on under Filters'}. ${all.filter(o => o.flags.includes('class_uncertain')).length} objects have an uncertain class.</p>`;
  h += `<h3>Where the numbers come from</h3>`;
  h += `<p>The object list is the 10 parsec sample of Reylé et al. (version 2): ${nAcc} accepted objects and ${nCand} candidates, all included here${nAdd ? `, plus ${nAdd} hand-added` : ''}. It was checked object by object against Kirkpatrick et al. (2024).</p>`;
  h += `<p>Distances: ${srcN('gaiadr4_nsd')} from the Gaia DR4 nearest-stars table, ${srcN('gaiadr4_gaia_source') + srcN('gaiadr4_bright')} from the main Gaia DR4 catalog, ${srcN('reyle2023')} as given by the census (other catalogs), ${srcN('curated')} from curated overrides. ${all.filter(o => o.history.length).length} census values were replaced; the old values are kept in each object's sources.</p>`;
  h += `<h3>All systems${filtered ? ' (filtered)' : ''}, nearest first</h3><ul class="syslist">${sys.map(s => `<li><button type="button" data-go="${esc(s.id)}"><span>${esc(s.name)}${s.n > 1 ? ` <span class="est">×${s.n}</span>` : ''}</span><span class="d">${distText(s.dist.pc)}</span></button></li>`).join('')}</ul>`;
  openPanel('census', h, { tall: true });
  setHash('census');
}

// ---------- filters ----------
function showFilters() {
  const f = state.filters;
  const { objs, sys } = visibleSets();
  const counts = Object.fromEntries(GROUP_ORDER.map(g => [g, D.objects.filter(o => o.group === g && (f.candidates || o.census !== 'candidate')).length]));
  const radio = (name, val, label) => `<label class="opt"><input type="radio" name="${name}" value="${val}" ${f[name] === val ? 'checked' : ''}> ${label}</label>`;
  const check = (key, label, note = '') => `<label class="opt"><input type="checkbox" data-f="${key}" ${f[key] ? 'checked' : ''}> <span>${label}${note ? `<small>${note}</small>` : ''}</span></label>`;
  let h = `<h2>Filters</h2><p class="headline" id="f-count">${filterCount()}</p>`;
  h += '<fieldset><legend>Class</legend>' + GROUP_ORDER.map(g => `<label class="opt"><input type="checkbox" data-g="${g}" ${f.groups[g] ? 'checked' : ''}><span class="sw" style="background:${cssRGB(teffRGB(GROUP_TEFF[g]))}"></span>${GROUP_LABEL[g]} <small>${counts[g]}</small></label>`).join('') + '</fieldset>';
  h += '<fieldset><legend>Planets</legend>' + radio('planets', 'any', 'All systems') + radio('planets', 'some', 'Systems with any planet, including candidates and disputed') + radio('planets', 'confirmed', 'Systems with a confirmed planet') + '</fieldset>';
  h += '<fieldset><legend>Multiplicity</legend>' + radio('mult', 'any', 'All') + radio('mult', 'single', 'Single objects') + radio('mult', 'multiple', 'Multiple systems') + '</fieldset>';
  h += '<fieldset><legend>Visibility</legend>' + check('naked', 'Only systems visible to the naked eye', `V ≤ ${NAKED_V}`) + '</fieldset>';
  h += '<fieldset><legend>Uncertain objects</legend>' + check('candidates', 'Census candidates', `${D.objects.filter(o => o.census === 'candidate').length} objects, not yet confirmed within 10 pc`)
    + check('dr4', 'Gaia DR4 candidate signals', `${dr4Systems.size} systems; unconfirmed companions and planets`) + '</fieldset>';
  if (SH) h += '<fieldset><legend>Beyond 10 pc</legend>' + check('shell20', '10–20 pc layer', `${SH.count.objects} objects in ${SH.count.systems} systems from ${shellValuesText()}: context around the 10 pc map`) + '</fieldset>';
  h += '<fieldset><legend>Map</legend>' + check('pins', 'Lines to the plane') + check('shells', 'Distance rings') + check('labels', 'Names')
    + `<label class="opt"><input type="radio" name="frame" value="gal" ${state.frame === 'gal' ? 'checked' : ''}> Galactic plane flat</label><label class="opt"><input type="radio" name="frame" value="eq" ${state.frame === 'eq' ? 'checked' : ''}> Celestial equator flat</label></fieldset>`;
  h += '<p class="tour-nav"><button type="button" id="f-reset">Reset filters</button></p>';
  openPanel('filters', h);
}
panelBody.addEventListener('change', e => {
  if (state.panel !== 'filters') return;
  const t = e.target, f = state.filters;
  if (t.dataset.g) f.groups[t.dataset.g] = t.checked;
  else if (t.dataset.f) { f[t.dataset.f] = t.checked; if (t.dataset.f === 'shell20') { if (!t.checked && SYS.get(state.selected)?.shell) closePanel(); setTimeout(shellToggled); } }
  else if (t.name === 'frame') { state.frame = t.value; store.set('frame', state.frame); rebuildFrame(); }
  else if (t.name) f[t.name] = t.value;
  saveFilters();
  applyLayerVisibility();
  applyFilters();
  $('#f-count').textContent = filterCount();
  labelsDirty = true;
  renderLegend();
});
panelBody.addEventListener('click', e => {
  if (e.target.id !== 'f-reset') return;
  state.filters = { groups: { OK: true, M: true, L: true, T: true, Y: true, WD: true, BD: true }, planets: 'any', naked: false, mult: 'any', candidates: false, dr4: false, pins: true, shells: true, labels: true, shell20: state.filters.shell20 };
  saveFilters(); applyLayerVisibility(); applyFilters(); showFilters(); renderLegend();
});
function filterCount() {
  const { objs, sys } = visibleSets();
  let t = `Showing ${objs.length} objects in ${sys.length} systems`;
  if (shellOn()) t += `, plus ${shellObj.filter(shellPassObj).length} objects in ${shellShown.size} systems in the 10–20 pc layer`;
  return t;
}
function applyLayerVisibility() {
  const f = state.filters;
  if (pinsUp) pinsUp.visible = pinsDown.visible = f.pins;
  if (shells) shells.visible = f.shells;
  if (dr4Points) dr4Points.visible = f.dr4;
  requestRender();
}

// ---------- about / sources / citation ----------
function showAbout() {
  const m = D.meta;
  let h = '<h2>About this map</h2>';
  h += '<p class="byline">Made by Lee Billings</p>';
  h += `<p>The known stars, white dwarfs and brown dwarfs out to 20 parsecs (65.2 light-years) from the Sun, and their known planets, at their measured positions. The inner 10 parsecs (32.6 light-years) is the vetted map, checked against two censuses${SH ? '; the 10–20 pc layer comes from one census and is drawn faint, without names, until you turn it on (the Out to 20 pc button beside Overview, or Filters)' : ''}. Nothing here is an artist's impression: color and size are encodings, explained in the key.</p>`;
  h += `<p><b>Data as of ${esc(m.dataAsOf)}.</b> Catalogs were retrieved on ${esc([...new Set(Object.values(m.retrieved).map(v => v.slice(0, 10)))].sort().join(' and '))} (UTC).</p>`;
  h += '<h3>Sources</h3><ol class="srcs">' + m.sources.map(s => `<li>${esc(s.authors)}, <i>${esc(s.title)}</i>. ${refLink(s.ref.split(';')[0].split(' (')[0])}${s.ref.includes(' (') ? ' ' + esc(s.ref.slice(s.ref.indexOf(' ('))) : ''}${s.doi && !s.ref.includes(s.doi) ? ' · ' + refLink('doi:' + s.doi) : ''}${s.url ? ` · <a href="${esc(s.url)}" rel="noopener noreferrer">site</a>` : ''}</li>`).join('') + '</ol>';
  h += '<h3>Method in brief</h3>';
  h += '<p>The object list is the 10 pc census of Reylé et al., cross-checked against Kirkpatrick et al. (2024); every disagreement is written to a report rather than silently resolved. Parallaxes and motions are updated from Gaia DR4 where it gives a valid solution at least as precise as the census value; the census values are kept and shown. Planets come from the NASA Exoplanet Archive, with disputed and candidate claims labeled and explained.</p>';
  if (SH) h += `<p>The 10–20 pc layer (faint by default; turn it on with the Out to 20 pc button beside Overview, or under Filters) adds the ${SH.count.objects.toLocaleString('en-US')} objects in ${SH.count.systems.toLocaleString('en-US')} systems that Kirkpatrick et al. (2024) place at parallaxes of 50 to 100 mas, in systems with no member in the 10 pc map. It comes from ${shellValuesText()}${shellDr4() ? ` (the same rule as inside 10 pc; Kirkpatrick et al.'s values are kept and shown)` : ''}.${shellDr4() ? ` Where Gaia DR4 disagrees with the census by more than its stated errors allow (${shellObj.filter(dr4Disputed).length} objects), the census value is kept, and the Sources section of the object's card gives both values and what each would mean.` : ''} Visual magnitudes are Hipparcos values where the star has one. Objects whose parallax is within 2σ of 50 mas are marked as on the edge of 20 pc; objects the census lists without a measured parallax are left out, since placing them would need a distance it does not give. ${shellArchive() ? `Its planets are the NASA Exoplanet Archive's (${SH.planets.length} around ${new Set(SH.planets.map(p => p.host)).size} stars), matched to the census by identifier, with the archive's controversial flag as “disputed”; where the census's own count differs, the card gives both.` : "Planet counts there are the census's own, not the NASA Exoplanet Archive's."}</p>`;
  h += '<ul class="srcs">' + Object.values(m.conventions).filter(c => c.note).map(c => `<li>${esc(c.note)}${c.ref ? ' ' + refLink(c.ref) : ''}</li>`).join('') + '</ul>';
  if (m.overrides.length) h += '<p>Curated overrides: ' + m.overrides.map(o => `${esc(o.match.join(', '))}: ${esc(o.reason)} ${refLink(o.ref)}`).join(' ') + '</p>';
  h += `<p><b>The sky from another star</b> uses ${SKY.stars.V.length.toLocaleString('en-US')} Hipparcos stars (every Hipparcos star that could reach V ${SKY_LIM} from somewhere within ${SKY_OBS} pc of the Sun), each moved to where it would appear, plus this census for the neighbors${SH ? ' and Kirkpatrick et al. (2024) for the 10–20 pc layer. It is offered from every system within ' + SKY_OBS + " pc. Stars Hipparcos did not observe are drawn only where a census has them, so from the layer's systems some faint stars just beyond 20 pc that could appear are missing" : ''}. Constellation figures: d3-celestial by Olaf Frohn (BSD license, below).</p>`;
  h += `<p><b>Positions over time</b>: ${esc(D.meta.motion.note)} Gaia DR4 radial velocities replace the census values only when they agree with them or are more precise; disagreements are listed in a report.</p>`;
  h += '<h3>How to cite</h3>';
  h += `<p>The Orrery (the button on the card of a system with planets or more than one component) draws one system flat and in motion. Its stars are shown as seen from Earth, at their measured positions; ${D.orbits.filter(o => o.drawn).length} pairs move on orbits from the Sixth Catalog of Orbits of Visual Binary Stars (U.S. Naval Observatory), kept only where an orbit agrees with the census's positions or masses for the two stars and this page's computation reproduces the catalog's own predictions; those stars follow the published orbit for the date shown. Planets are drawn face-on from the NASA Exoplanet Archive's orbit sizes and eccentricities; where each planet is along its orbit is illustrative.</p>`;
  h += `<p class="cite">Lee Billings, <i>Meet the Neighbors: the known universe, out to 20 parsecs</i> (data as of ${esc(m.dataAsOf)}). Data: Reylé et al. 2021, A&amp;A 650, A201 (10 pc sample, v2); Kirkpatrick et al. 2024, ApJS 271, 55; Gaia Collaboration, Gaia DR4 (2026); ESA 1997, The Hipparcos and Tycho Catalogues (ESA SP-1200), and van Leeuwen 2007, A&amp;A 474, 653; NASA Exoplanet Archive, doi:10.26133/NEA13, and Christiansen et al. 2025, PSJ 6, 186; Sixth Catalog of Orbits of Visual Binary Stars (Matson et al., U.S. Naval Observatory).</p>`;
  h += '<p>Please cite the catalogs above for any scientific use; this map adds no measurements of its own.</p>';
  h += '<h3 id="license">Credits and license</h3>';
  h += '<p>Made by Lee Billings. The code is released under the MIT License, and the text and design under <a href="https://creativecommons.org/licenses/by/4.0/" rel="noopener noreferrer">CC BY 4.0</a> (credit: Lee Billings, <i>Meet the Neighbors</i>).</p>';
  h += '<p>The catalog data are not relicensed: they keep their providers\' terms. Gaia data: credit ESA, Gaia DPAC. Hipparcos data: credit ESA. ESA distributes both under <a href="https://creativecommons.org/licenses/by-nc/3.0/igo/" rel="noopener noreferrer">CC BY-NC 3.0 IGO</a>. The 10 pc sample of Reylé et al. is CC BY 4.0. Planet data come from the NASA Exoplanet Archive, which is operated by the California Institute of Technology under contract with NASA under the Exoplanet Exploration Program. Constellation figures: d3-celestial, © Olaf Frohn, BSD license (below).</p>';
  h += '<p>Because ESA licenses the Gaia and Hipparcos data for non-commercial use, this page and its dataset as a whole can be reused for non-commercial purposes, with credit to this map and to its sources. ESA\'s terms require a request for authorization before any commercial use.</p>';
  h += `<details><summary>d3-celestial license</summary><pre class="lic">${esc(SKY.license)}</pre></details>`;
  h += '<h3>Controls</h3><p>Drag to orbit; right-drag, Shift-drag or two fingers to pan; scroll or pinch to zoom. With the map focused: arrow keys orbit, Shift + arrows pan, + and − zoom, 0 returns to the overview. / jumps to search, Esc closes this panel.</p>';
  openPanel('about', h, { tall: true });
  setHash('about');
}

// ---------- legend ----------
function renderLegend() {
  const temps = [300, 500, 800, 1300, 2000, 2600, 3200, 4000, 5000, 6000, 8000, 10000];
  const span = Math.log(10000) - Math.log(300);
  const stops = temps.map(t => `${cssRGB(teffRGB(t))} ${((Math.log(t) - Math.log(300)) / span * 100).toFixed(1)}%`).join(',');
  const sym = (inner) => `<svg class="key-sym" viewBox="0 0 18 18">${inner}</svg>`;
  let h = `<div>Color: surface temperature</div><div class="ramp" style="background:linear-gradient(90deg,${stops})"></div>`;
  h += '<div class="ramp-ticks"><span>300 K</span><span>1000</span><span>3000</span><span>10 000 K</span></div>';
  h += '<p>Below about 2000 K (brown dwarfs) the colors are false: such objects shine mostly in the infrared.</p>';
  h += `<p>Size: luminosity, on a log scale</p><div class="sizes">${[[-5, '10⁻⁵'], [-2, '0.01'], [0, '1'], [1.5, '30 L☉']].map(([l, t]) => { const z = (sizeFromLogL(l) * markerK()).toFixed(1); return `<span><i style="width:${z}px;height:${z}px"></i> ${t}</span>`; }).join('')}</div>`;
  h += `<div class="key-row">${sym('<circle cx="9" cy="9" r="3" fill="currentColor"/><circle cx="9" cy="9" r="7" fill="none" stroke="currentColor" stroke-width="1"/>')} multiple system: zoom in to separate</div>`;
  h += `<div class="key-row">${sym('<circle cx="9" cy="9" r="3" fill="currentColor"/><circle cx="9" cy="9" r="7" fill="none" stroke="var(--cand)" stroke-width="1.2" stroke-dasharray="2.2 2.2"/>')} uncertain: a candidate, or on the edge of 10 pc</div>`;
  h += `<div class="key-row">${sym('<circle cx="9" cy="9" r="4.5" fill="none" stroke="currentColor" stroke-width="1.4"/>')} hollow: luminosity not known (drawn at its class's median)</div>`;
  if (state.filters.dr4) h += `<div class="key-row">${sym(`<path d="M9 1.5 16.5 9 9 16.5 1.5 9Z" fill="none" stroke="${state.dark ? '#4fd1c5' : '#0f766e'}" stroke-width="1.3"/>`)} Gaia DR4 candidate signal (unconfirmed)</div>`;
  h += '<p>Components closer than 60″ to their primary are fanned out around it when you zoom in: that spread is for legibility, not their true separation.</p>';
  h += `<p>Lines drop systems to the ${state.frame === 'eq' ? 'celestial equator' : 'Galactic plane'}: brighter above, fainter below. Rings every ${state.unit === 'ly' ? '5 ly' : '2 pc'}; the outer one is 10 pc.</p>`;
  h += '<p>To keep the map readable, the rings around multiple systems and uncertain objects, and the lines to the plane, are drawn only for systems that are named (or would be, with names off), selected or highlighted, and for systems you zoom in close to. Census candidates keep theirs while that filter shows them. Uncertain names end in “?”.</p>';
  if (shellOn()) h += `<div class="key-row">${sym('<circle cx="9" cy="9" r="2" fill="currentColor" opacity="0.55"/>')} 10–20 pc layer: one census (Kirkpatrick et al. 2024), not cross-checked${shellDr4() ? '; Gaia DR4 where valid' : ''}. Small dim points. Naked-eye systems and those you zoom in close to are named where there is room, after the 10 pc names; tap one to identify it. Only the selected system gets rings and a line; “?” marks the edge of 20 pc.</div>`;
  else if (SH) h += `<div class="key-row">${sym('<circle cx="9" cy="9" r="2" fill="currentColor" opacity="0.25"/>')} Faint points: the 10–20 pc layer, dimmed while it is off (systems with a naked-eye star at full strength). One census (Kirkpatrick et al. 2024), not cross-checked. “Out to 20 pc” shows it in full, with names and cards.</div>`;
  $('#legend-body').innerHTML = h;
}
$('#legend-toggle').addEventListener('click', () => {
  const b = $('#legend-body'), open = b.hidden;
  b.hidden = !open;
  $('#legend-toggle').setAttribute('aria-expanded', String(open));
  store.set('legend', open);
});

// ---------- toolbar ----------
for (const b of $$('[data-panel]')) b.addEventListener('click', () => {
  const k = b.dataset.panel;
  if (state.sky) exitSky(false);
  if (state.orrery) exitOrrery(false);
  if (state.panel === k) return closePanel();
  if (state.selected) { state.selected = null; labelsDirty = true; requestRender(); }
  ({ census: showCensus, filters: showFilters, about: showAbout, tour: startTour, time: showTime })[k]();
});
function setUnit(u) {
  state.unit = u; store.set('unit', u);
  $('#u-ly').setAttribute('aria-pressed', String(u === 'ly'));
  $('#u-pc').setAttribute('aria-pressed', String(u === 'pc'));
  rebuildShells(); renderLegend(); labelsDirty = true;
  if (state.panel === 'system' && state.selected) { const s = SYS.get(state.selected); openPanel('system', s.shell ? shellCard(s) : systemCard(s), { focus: false }); }
  else if (state.panel === 'census') showCensus();
  else if (state.panel === 'tour') renderTour();
  else if (state.panel === 'time') showTime();
  if (state.sky) skyCard.innerHTML = skyCardHTML();
  requestRender();
}
$('#u-ly').addEventListener('click', () => setUnit('ly'));
$('#u-pc').addEventListener('click', () => setUnit('pc'));
$('#reset').addEventListener('click', () => { goHome(); });
$('#layer20').addEventListener('click', () => setLayer20(!state.filters.shell20));
