// ---------- the tour: seven stops, and an eighth for the 10–20 pc layer when it is in the data; every number in the text is read from the data ----------
const sysByCat = cat => D.systems.find(s => s.catalogName === cat || s.members.some(id => OBJ.get(id).catalogName === cat));
const objByCat = cat => D.objects.find(o => o.catalogName === cat);
const membersOf = s => s.members.map(id => OBJ.get(id));
const pmOf = o => o.astrometry.pmra != null ? Math.hypot(o.astrometry.pmra, o.astrometry.pmdec) / 1000 : 0;
const plural = (n, w, ws = w + 's') => `${n} ${n === 1 ? w : ws}`;
const NUM = ['no', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten'];
const word = n => NUM[n] ?? String(n);

const TOUR = [
  {
    title: 'Next door: α Centauri',
    sys: () => sysByCat('alf Cen A'),
    html() {
      const s = this.sys(), [A, B, P] = ['alf Cen A', 'alf Cen B', 'Proxima Cen'].map(objByCat);
      const nearest = D.objects.reduce((a, b) => a.dist.pc < b.dist.pc ? a : b);
      const ppl = P.planets.map(id => PL.get(id)), np = ppl.filter(p => p.status === 'confirmed').length, nd = ppl.length - np;
      return `<p>Three suns share the nearest address. ${esc(A.name)} and ${esc(B.name)} (types ${esc(A.sptype)} and ${esc(B.sptype)}) wheel around each other, `
        + `while ${esc(P.name)}, a small ${esc(P.sptype)} red dwarf, keeps to itself at ${distText(P.dist.pc)}${nearest.id === P.id ? ', the nearest star to the Sun that we know' : ''}.</p>`
        + `<p>The light you would see tonight left them ${lyOf(A).toFixed(1)} years ago. ${esc(P.name)} has ${plural(np, 'confirmed planet')}${nd ? `; ${nd === 1 ? 'one more claim is' : nd + ' more claims are'} shown as unconfirmed` : ''}.</p>`
        + `<p>From there, our Sun would be a V ${fmt(A.sunV, 1)} star in ${esc(A.sunConstellation)}.</p>`
        + `<p>Every system's card has buttons like these, near the top. <b>Orrery</b> shows the system up close, with ${esc(A.name)} and ${esc(B.name)} moving on their measured orbit; `
        + `<b>See its sky</b> shows the night sky from there. Each brings you back here.</p>` + actionRow(s, ['orrery', 'sky']);
    },
  },
  {
    title: "Barnard's Star, in a hurry",
    sys: () => sysByCat("Barnard's Star"),
    html() {
      const o = objByCat("Barnard's Star");
      const fastest = D.objects.filter(x => x.astrometry.pmra != null).reduce((a, b) => pmOf(a) > pmOf(b) ? a : b);
      const pm = pmOf(o);
      const pls = o.planets.map(id => PL.get(id));
      const nc = pls.filter(p => p.status === 'confirmed').length, nd = pls.filter(p => p.status === 'disputed').length;
      return `<p>A dim ${esc(o.sptype)} dwarf ${distText(o.dist.pc)} away. ${fastest.id === o.id ? 'No star in this map crosses our sky faster' : 'It crosses our sky quickly'}: `
        + `${pm.toFixed(2)}″ a year, about the width of the full Moon every ${Math.round(1800 / pm / 10) * 10} years.</p>`
        + `<p>It has ${word(nc)} confirmed small planet${nc === 1 ? '' : 's'}${nd ? `; ${nd === 1 ? 'an older claim is' : nd + ' older claims are'} marked disputed` : ''}. Open the card to see them drawn to scale, or the Orrery to watch them orbit.</p>`
        + (() => { const a = this.sys().motion?.approach; return a && a.t > 0 && a.t <= WINDOW_KYR ? `<p>It is also coming closer: ${yearsText(a.t)} it will pass ${approachText(a)} from the Sun. Press <b>Closest pass</b> to watch it come in. `
          + `A bar at the top of the map then shows the time on display; its <b>Back to now</b> button, or this one, returns to the present.</p>` + actionRow(this.sys(), ['time']) : ''; })();
    },
  },
  {
    title: 'Luhman 16: two failed stars',
    sys: () => sysByCat('Luhman 16 A'),
    html() {
      const s = this.sys(), m = membersOf(s);
      const bd = D.systems.filter(x => membersOf(x).every(o => ['L', 'T', 'Y', 'BD'].includes(o.group))).sort((a, b) => a.dist.pc - b.dist.pc)[0];
      return `<p>${bd.id === s.id ? 'The nearest brown dwarfs we know' : 'A pair of brown dwarfs'}: ${m.map(o => `${esc(o.name)} (${esc(o.sptype || 'type unknown')})`).join(' and ')}, ${distText(m[0].dist.pc)} away. `
        + 'Too small to sustain hydrogen fusion, they have been cooling since they formed.</p>'
        + `<p>Their temperatures here: ${m.map(o => o.teff ? `${o.teff.est ? '≈ ' : ''}${Math.round(o.teff.v)} K` : 'unknown').join(' and ')}. In this map, the colors of anything below about 2000 K are false colors.</p>`;
    },
  },
  {
    title: 'WISE 0855: the coldest neighbor',
    sys: () => sysByCat('WISEA J085510.74-071442.5'),
    html() {
      const s = this.sys(), o = membersOf(s)[0];
      const withT = D.objects.filter(x => x.teff && !x.teff.est);
      const coldest = withT.reduce((a, b) => a.teff.v < b.teff.v ? a : b);
      return `<p>A ${esc(o.sptype || 'Y')} dwarf ${distText(o.dist.pc)} away${coldest.id === o.id ? `, and the coldest object in this census with a measured temperature: about ${Math.round(o.teff.v)} K, or ${Math.round(o.teff.v - 273.15)} °C` : o.teff ? `, at about ${Math.round(o.teff.v)} K` : ''}.</p>`
        + `<p>It is invisible to the eye and ${o.ids.gaia_dr4 ? 'barely measured by Gaia' : 'too faint for Gaia'}; its distance comes from ${srcText(o.astrometry.src.plx)}.</p>`;
    },
  },
  {
    title: 'Sirius B and the white dwarfs',
    sys: () => sysByCat('alf CMa A'),
    highlight: () => new Set(D.objects.filter(o => o.group === 'WD').map(o => o.id)),
    radius: 9,
    html() {
      const B = objByCat('alf CMa B'), A = objByCat('alf CMa A');
      const wds = D.objects.filter(o => o.group === 'WD');
      const nearestWD = wds.reduce((a, b) => a.dist.pc < b.dist.pc ? a : b);
      const brightest = D.objects.filter(o => o.V != null).reduce((a, b) => a.V < b.V ? a : b);
      return `<p>${esc(A.name)}${brightest.id === A.id ? ', the brightest star in this map,' : ''} has a faint companion: ${esc(B.name)}, ${nearestWD.id === B.id ? 'the nearest' : 'a'} white dwarf, the exposed core of a star that has finished burning.</p>`
        + `<p>${wds.length} white dwarfs lie within 10 pc; they, or the systems that hold them, are ringed in this view. Most are too faint for the eye; what they share is a future that waits for the Sun too.</p>`
        + (() => { const o = D.orbits.find(x => x.system === this.sys().id && x.drawn);   // from the orbit catalog
          return o ? `<p>${esc(B.name)} circles ${esc(A.name)} every ${Math.round(o.P)} years; the Orrery shows that orbit as we see it from Earth.</p>` + actionRow(this.sys(), ['orrery']) : ''; })();
    },
  },
  {
    title: 'Crowded systems',
    sys: () => [...D.systems].sort((a, b) => b.planets.confirmed - a.planets.confirmed || a.dist.pc - b.dist.pc)[0],
    highlight() {
      const top = [...D.systems].sort((a, b) => b.planets.confirmed - a.planets.confirmed || a.dist.pc - b.dist.pc).slice(0, 5);
      return new Set(top.flatMap(s => s.members));
    },
    radius: 14,
    html() {
      const top = [...D.systems].sort((a, b) => b.planets.confirmed - a.planets.confirmed || a.dist.pc - b.dist.pc).slice(0, 5);
      const total = D.planets.filter(p => p.status === 'confirmed').length;
      const rv = D.planets.filter(p => p.status === 'confirmed' && p.method === 'Radial Velocity').length;
      return `<p>${total} confirmed planets orbit ${D.systems.filter(s => s.planets.confirmed).length} of the ${D.systems.length} systems here. The fullest:</p>`
        + `<ul class="srcs">${top.map(s => `<li><button type="button" class="link" data-go="${esc(s.id)}">${esc(s.name)}</button>: ${plural(s.planets.confirmed, 'confirmed planet')}${s.planets.candidate + s.planets.disputed ? `, plus ${s.planets.candidate + s.planets.disputed} unconfirmed` : ''}, ${distText(s.dist.pc)} <button type="button" class="link" data-orrery="${esc(s.id)}">Orrery</button></li>`).join('')}</ul>`
        + `<p>${rv} of the ${total} were found by the wobble they raise in their star's motion (radial velocity), not by seeing them.</p>`;
    },
  },
  {
    title: 'The neighbors you can see',
    sys: () => null,
    highlight: () => new Set(D.objects.filter(o => o.nakedEye).map(o => o.id)),
    html() {
      const n = D.systems.filter(s => s.nakedEye).length;
      const m = D.objects.filter(o => o.group === 'M').length;
      return `<p>Of ${D.systems.length} systems within 10 pc, only ${n} can be seen without a telescope: they are ringed now. `
        + `The rest are mostly red dwarfs (${m} of ${D.objects.length} objects here are M dwarfs), too faint for the eye even this close.</p>`
        + '<p>So the night sky is a poor guide to who lives nearby. Search for any of them, or open the census to see them all.</p>';
    },
  },
  ...(SH ? [{
    title: 'Out to 20 parsecs',
    sys: () => null,
    enter() { setLayer20(true); },   // the layer stays on after the tour; the button beside Overview turns it off
    highlight: () => null,
    html() {
      const nk = shellSys.filter(s => s.nakedEye).length, np = shellArchive() ? SH.planets.length : 0;
      return `<p>Double the distance and the volume grows eightfold. The 10–20 pc layer, now turned on, adds ${SH.count.objects.toLocaleString('en-US')} objects `
        + `in ${SH.count.systems.toLocaleString('en-US')} systems to the ${D.systems.length} systems within 10 pc. Its objects are the small, dim points; `
        + `at least ${nk} of these systems hold a star you could see without a telescope${np ? `, and ${np} planets and planet claims are known around them` : ''}.</p>`
        + `<p>This layer comes from one census (${SHELL_SRC}), with Gaia DR4 values where they are valid; unlike the inner 10 pc, it has not been checked against a second. `
        + 'Objects that may lie just beyond 20 pc are marked “?”. Tap any point to identify it, and use the Out to 20 pc button beside Overview to turn the layer on or off.</p>';
    },
  }] : []),
];
let tourIdx = -1;
// the stop to come back to when the sky view or the Orrery was opened from the tour
let tourReturn = -1;
function leaveTourFor() {
  if (state.panel === 'tour') { tourReturn = tourIdx; endTour(); } else tourReturn = -1;
}
function resumeTour() {
  if (tourReturn < 0) return false;
  tourIdx = tourReturn; tourReturn = -1;
  renderTour(); setHash('tour');
  return true;
}
function startTour() { stopPlay(); if (state.t) setTime(0); tourIdx = 0; renderTour(); setHash('tour'); }
function endTour() { tourIdx = -1; state.highlight = null; labelsDirty = true; requestRender(); }
function renderTour() {
  if (tourIdx < 0) return;
  const st = TOUR[tourIdx];
  const s = st.sys();
  if (st.enter) st.enter();
  state.highlight = st.highlight ? st.highlight() : s ? new Set(s.members) : null;
  state.selected = s ? s.id : null;
  labelsDirty = true;
  if (s) { const v = systemView(s); flyTo(v.target, st.radius ?? v.radius * 2.2); }
  else goHome();
  let h = `<p class="tour-step">Tour · ${tourIdx + 1} of ${TOUR.length}</p><h2>${esc(st.title)}</h2><div class="tour-text">${st.html()}</div>`;
  h += '<div class="tour-nav">';
  h += `<button type="button" id="t-prev" ${tourIdx === 0 ? 'disabled' : ''}>Back</button>`;
  h += tourIdx < TOUR.length - 1 ? '<button type="button" class="primary" id="t-next">Next</button>' : '<button type="button" class="primary" id="t-end">Finish</button>';
  if (s) h += `<button type="button" id="t-open" data-go="${esc(s.id)}">Open ${esc(s.name)}</button>`;
  h += '</div>';
  openPanel('tour', h, { focus: false });
  requestRender();
}
panelBody.addEventListener('click', e => {
  if (state.panel !== 'tour') return;
  if (['t-next', 't-prev', 't-end'].includes(e.target.id)) { stopPlay(); if (state.t) setTime(0); }   // each stop starts at the present
  if (e.target.id === 't-next') { tourIdx++; renderTour(); }
  else if (e.target.id === 't-prev') { tourIdx--; renderTour(); }
  else if (e.target.id === 't-end') { closePanel(); goHome(); }
}, true);
