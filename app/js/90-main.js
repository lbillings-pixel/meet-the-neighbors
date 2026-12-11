// ---------- start ----------
{
  const nCand = D.objects.filter(o => o.census === 'candidate').length;
  $('#asof').innerHTML = `Data as of ${esc(D.meta.dataAsOf)}<span class="counts"> · within 10 pc: ${D.objects.length - nCand} objects + ${nCand} candidates in ${D.systems.length} systems, ${D.planets.length} planets and planet claims${SH ? ` · 10–20 pc: ${SH.count.objects.toLocaleString('en-US')} more objects` : ''}</span>`;
  $('#u-ly').setAttribute('aria-pressed', String(state.unit === 'ly'));
  $('#u-pc').setAttribute('aria-pressed', String(state.unit === 'pc'));
  const legendOpen = store.get('legend', innerWidth >= 900);
  $('#legend-body').hidden = !legendOpen;
  $('#legend-toggle').setAttribute('aria-expanded', String(legendOpen));

  document.documentElement.dataset.mode = store.get('mode', 'dark') === 'light' ? 'light' : 'dark';
  syncModeButton();
  $('#theme').addEventListener('click', () => setMode(detectDark() ? 'light' : 'dark'));
  applyTheme();
  placeNodes();
  rebuildShells();
  rebuildTicks();
  rebuildArrows();
  applyFilters();
  applyLayerVisibility();
  renderLegend();
  resize();
  ctl.radius = homeRadius();
  applyCamera();

  new ResizeObserver(() => { resize(); skyResize(); if (state.orrery) orrResize(); labelsDirty = true; }).observe(stage);
  // labels stay out from under an open panel or Key: place them again when either opens, closes or resizes
  const relabel = new ResizeObserver(() => { labelsDirty = true; requestRender(); });
  relabel.observe($('#panel')); relabel.observe($('#legend'));
  new MutationObserver(() => { syncModeButton(); applyTheme(); renderLegend(); if (state.orrery) { orrColors(); orrDraw(); } }).observe(document.documentElement, { attributes: true, attributeFilter: ['data-mode'] });
  motionQuery.addEventListener('change', () => { ctl.vTheta = ctl.vPhi = 0; });

  let framesDrawn = 0, quiet = false;   // for tests: the page draws only while something changes
  function frame(now) {
    const moving = stepControls(now);
    const timeMoving = stepTime(now);
    quiet = !(needsRender || moving || timeMoving) || !!state.orrery;   // the Orrery covers the map: no map frames under it
    if (!quiet) {
      let fading = false;
      if (state.sky) renderSky();
      else {
        updateStars();
        if (labelsDirty || ctl.moved) { updateLabels(); labelsDirty = false; ctl.moved = false; }
        fading = applyDeco(now);
        renderer.render(scene, camera);
      }
      needsRender = fading;   // a fade of rings and lines under way: draw the next frame too
      framesDrawn++;
    }
    requestAnimationFrame(frame);
  }
  requestAnimationFrame(frame);
  $('#loading').remove();
  route();
  // for tests and the console: screen position (page px) of an object's drawn point
  const screenOf = id => { const n = NODE.get(id); const r = canvas.getBoundingClientRect(); const p = n && n.drawn && project(n.pos, stage.clientWidth, stage.clientHeight); return p ? { x: r.left + p.x, y: r.top + p.y } : null; };
  const skyScreenOf = name => { const e = skyEntries.find(x => x.name === name); const r = canvas.getBoundingClientRect(); const p = e && skyProject(e.dir, stage.clientWidth, stage.clientHeight); return p ? { x: r.left + p.x, y: r.top + p.y, mag: e.mag } : null; };
  window.__mtn = { D, state, ctl, nodes, selectSystem, search, flyTo, aFlags, nodeAt, screenOf, fitRadius,
    setTime, nowStats, enterSky, exitSky, enterOrrery, exitOrrery, orr, orbitsOf, starOffsets, binaryOffset, skyLook, skyScreenOf, skyEntries: () => skyEntries,
    viewScale: () => VIEW, labelBudget: () => labelBudget(stage.clientWidth, stage.clientHeight),
    // rings and plane lines, as drawn: how many systems show them (any, at least half), how many only for being
    // close, and how many are still fading
    deco: () => {
      const out = { named: namedAnchors.size, systems: 0, decorated: 0, half: 0, near: 0, fading: 0, settled: false,
                    reach: decoReach().map(v => +v.toFixed(2)) };
      for (const [a, list] of clusters) {
        if (!list.some(n => n.shown)) continue;
        out.systems++;
        const k = a.deco ?? 1;
        if (k !== (a.decoT ?? k)) out.fading++;
        if (k >= 0.5) out.half++;
        if (k > 0.001) { out.decorated++; if (!namedAnchors.has(a) && a.o.system !== state.selected) out.near++; }
      }
      // settled: the last pass of the frame loop found nothing to draw, and nothing waits for the next one
      out.settled = !!state.sky || (quiet && !needsRender && !hoverEv && !decoFading && !out.fading);
      return out;
    },
    decoOf: id => { const n = NODE.get(id); return n ? { shown: n.anchor.deco ?? 1, target: n.anchor.decoT ?? 1 } : null; },
    frames: () => framesDrawn, requestRender,
    shell: { on: shellOn, shown: () => shellShown.size, systems: shellSys, at: shellAt, home: homeRadius,
             pointScreen: id => { const o = OBJ.get(id); const r = canvas.getBoundingClientRect(); const p = o && o.shell && project(shellPointPos(o.pt), stage.clientWidth, stage.clientHeight); return p ? { x: r.left + p.x, y: r.top + p.y } : null; } } };
}
