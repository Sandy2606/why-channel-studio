/* WHY? engine · motion-control panel (HTML/SVG over a canvas; frame-exact). Reusable for elevators, trains, braking.
   motionPanel(root, o) → { set({ v, vmax, left, total, show, note, t }), el }
     A brand card with: a speedometer (needle + value), the distance left (big number), and a speed-vs-distance-left
     curve with a moving dot (the plan the controller follows: full speed, then a smooth fall to zero exactly at 0 m).
     o: { lang, x, y, w, unitV: 'm/s' | 'km/h', vScale (multiply v for display), labels: { speed, left, plan, note } ,
          curve: [[distanceLeft, speed], …] for the plan line }   */
export function motionPanel(root, o = {}) {
  const lang = o.lang || 'en', W = o.w || 960, Hh = o.h || 430, F = lang === 'te' ? "'WhyTelugu'" : "'Archivo Black'";
  const L = Object.assign({ speed: 'SPEED', left: 'DISTANCE LEFT', plan: 'SPEED PLAN', note: 'SIMPLIFIED' }, o.labels || {});
  const el = document.createElement('div');
  el.style.cssText = `position:absolute;left:${o.x ?? 60}px;top:${o.y ?? 150}px;width:${W}px;height:${Hh}px;opacity:0;border-radius:36px;background:rgba(10,11,13,.9);box-shadow:0 0 0 3px rgba(255,178,36,.35) inset;overflow:hidden`;
  const gx = 470, gy = 70, gw = 450, gh = 200, mono = "'Space Mono',monospace";
  el.innerHTML = `<svg width="${W}" height="${Hh}" viewBox="0 0 ${W} ${Hh}">
    <g transform="translate(200 215)">
      <path d="M-150 0 A150 150 0 0 1 150 0" fill="none" stroke="#2a2d33" stroke-width="22" stroke-linecap="round"/>
      <path id="mpArc" d="M-150 0 A150 150 0 0 1 150 0" fill="none" stroke="#FFB224" stroke-width="22" stroke-linecap="round" stroke-dasharray="0 999"/>
      <line id="mpNeedle" x1="0" y1="0" x2="-128" y2="0" stroke="#F4F1EA" stroke-width="8" stroke-linecap="round"/>
      <circle r="16" fill="#F4F1EA"/>
      <text id="mpV" x="0" y="72" text-anchor="middle" font-family="${mono}" font-weight="700" font-size="58" fill="#F4F1EA">0.0</text>
      <text x="0" y="112" text-anchor="middle" font-family="${F}" font-size="${lang === 'te' ? 30 : 26}" fill="#FFB224">${L.speed} · ${o.unitV || 'm/s'}</text>
    </g>
    <text x="${gx}" y="52" font-family="${F}" font-size="${lang === 'te' ? 30 : 26}" fill="#FFB224">${L.plan}</text>
    <line x1="${gx}" y1="${gy + gh}" x2="${gx + gw}" y2="${gy + gh}" stroke="#555" stroke-width="3"/><line x1="${gx}" y1="${gy}" x2="${gx}" y2="${gy + gh}" stroke="#555" stroke-width="3"/>
    <path id="mpCurve" fill="none" stroke="rgba(244,241,234,.45)" stroke-width="5" stroke-dasharray="10 8"/>
    <path id="mpDone" fill="none" stroke="#FFB224" stroke-width="7" stroke-linecap="round"/>
    <circle id="mpDot" r="13" fill="#FFB224" stroke="#0a0b0d" stroke-width="4"/>
    <text x="${gx + gw}" y="${gy + gh + 34}" text-anchor="end" font-family="${mono}" font-weight="700" font-size="24" fill="#999">0 m</text>
    <text id="mpLeft" x="${gx}" y="${Hh - 30}" font-family="${mono}" font-weight="700" font-size="64" fill="#F4F1EA">0.00 m</text>
    <text x="${gx}" y="${Hh - 92}" font-family="${F}" font-size="${lang === 'te' ? 28 : 24}" fill="#FFB224">${L.left}</text>
    <text x="${W - 30}" y="${Hh - 12}" text-anchor="end" font-family="${F}" font-size="${lang === 'te' ? 22 : 18}" fill="#8b8b8b">${L.note}</text>
  </svg>`;
  root.appendChild(el);
  const q = id => el.querySelector('#' + id);
  const total = o.total || 18, vmax = o.vmax || 1.6;
  const X = d => gx + gw * (1 - d / total), Y = v => gy + gh - gh * .92 * (v / vmax);
  if (o.curve) q('mpCurve').setAttribute('d', o.curve.map((p, i) => (i ? 'L' : 'M') + X(p[0]).toFixed(1) + ' ' + Y(p[1]).toFixed(1)).join(' '));
  function set(s) {
    el.style.opacity = s.show ?? 1; el.style.visibility = (s.show ?? 1) > 0 ? 'visible' : 'hidden'; if (!(s.show > 0)) return;
    const v = Math.max(0, s.v || 0), f = Math.min(1, v / vmax), ang = Math.PI * f;
    q('mpNeedle').setAttribute('x2', (-128 * Math.cos(ang)).toFixed(1)); q('mpNeedle').setAttribute('y2', (-128 * Math.sin(ang)).toFixed(1));
    q('mpArc').setAttribute('stroke-dasharray', `${(Math.PI * 150 * f).toFixed(1)} 999`);
    q('mpV').textContent = (v * (o.vScale || 1)).toFixed(o.vScale ? 1 : 2);
    q('mpLeft').textContent = Math.max(0, s.left).toFixed(s.left < 1 ? 3 : 2) + ' m';
    q('mpDot').setAttribute('cx', X(s.left).toFixed(1)); q('mpDot').setAttribute('cy', Y(v).toFixed(1));
    if (o.curve) { const done = o.curve.filter(p => p[0] >= s.left); done.push([s.left, v]); q('mpDone').setAttribute('d', done.map((p, i) => (i ? 'L' : 'M') + X(p[0]).toFixed(1) + ' ' + Y(p[1]).toFixed(1)).join(' ')); }
  }
  return { el, set };
}

/* levelGauge(root, o) → { set({ mm, show, ok }), el }
   Close-up gauge of the car sill against the floor sill, ±20 mm scale with the ±10 mm band shaded ("about a centimetre").
   mm: car sill height relative to the floor (positive = car too high). Exaggerated geometry, true numbers. */
export function levelGauge(root, o = {}) {
  const lang = o.lang || 'en', W = o.w || 960, Hh = o.h || 330, F = lang === 'te' ? "'WhyTelugu'" : "'Archivo Black'", mono = "'Space Mono',monospace";
  const L = Object.assign({ title: 'LEVELLING', car: 'CAR FLOOR', floor: 'FLOOR', ok: 'LEVEL', band: '± 1 CM', oor: 'OUT OF RANGE' }, o.labels || {}), R = o.range || 30;
  const el = document.createElement('div');
  el.style.cssText = `position:absolute;left:${o.x ?? 60}px;top:${o.y ?? 150}px;width:${W}px;height:${Hh}px;opacity:0;border-radius:36px;background:rgba(10,11,13,.9);box-shadow:0 0 0 3px rgba(255,178,36,.35) inset;overflow:hidden`;
  const cy = 175, px = 140 / (o.range || 30);  /* px per mm: the full range fits the card */
  el.innerHTML = `<svg width="${W}" height="${Hh}" viewBox="0 0 ${W} ${Hh}">
    <text x="40" y="58" font-family="${F}" font-size="${lang === 'te' ? 32 : 28}" fill="#FFB224">${L.title}</text>
    <rect x="40" y="${cy - 10 * px}" width="${W - 300}" height="${20 * px}" fill="rgba(255,178,36,.12)"/>
    <text x="${40 + (W - 300) / 2 + 12}" y="${cy - 10 * px - 8}" font-family="${mono}, ${F}" font-weight="700" font-size="22" fill="#FFB224">${L.band}</text>
    <rect x="40" y="${cy}" width="${(W - 300) / 2}" height="70" fill="#6f6c67"/><rect x="40" y="${cy - 6}" width="${(W - 300) / 2}" height="6" fill="#c9ccd0"/>
    <text x="56" y="${cy + 46}" font-family="${F}" font-size="${lang === 'te' ? 26 : 22}" fill="#F4F1EA">${L.floor}</text>
    <g id="lgCar"><rect x="${40 + (W - 300) / 2}" y="${cy}" width="${(W - 300) / 2}" height="70" fill="#2b2a2c"/><rect x="${40 + (W - 300) / 2}" y="${cy - 6}" width="${(W - 300) / 2}" height="6" fill="#FFB224"/>
      <text x="${40 + (W - 300) / 2 + 16}" y="${cy + 46}" font-family="${F}" font-size="${lang === 'te' ? 26 : 22}" fill="#F4F1EA">${L.car}</text></g>
    <line x1="40" y1="${cy - 3}" x2="${W - 260}" y2="${cy - 3}" stroke="rgba(244,241,234,.5)" stroke-width="2" stroke-dasharray="8 6"/>
    <text id="lgMm" x="${W - 40}" y="${cy + 12}" text-anchor="end" font-family="${mono}, ${F}" font-weight="700" font-size="64" fill="#F4F1EA">0 mm</text>
    <text id="lgOk" x="${W - 40}" y="${cy + 70}" text-anchor="end" font-family="${F}" font-size="${lang === 'te' ? 34 : 30}" fill="#7CE38B" opacity="0">✓ ${L.ok}</text>
    <text x="${W - 30}" y="${Hh - 16}" text-anchor="end" font-family="${F}" font-size="${lang === 'te' ? 22 : 18}" fill="#8b8b8b">${o.note || 'SIMPLIFIED · SCALE EXAGGERATED'}</text>
  </svg>`;
  root.appendChild(el);
  const q = id => el.querySelector('#' + id);
  function set(s) {
    el.style.opacity = s.show ?? 1; el.style.visibility = (s.show ?? 1) > 0 ? 'visible' : 'hidden'; if (!(s.show > 0)) return;
    const raw = s.mm || 0, out = Math.abs(raw) > R, mm = Math.max(-R, Math.min(R, raw));
    const dy = -mm * px; q('lgCar').querySelectorAll('rect,text').forEach(e => { if (e.dataset.y0 === undefined) e.dataset.y0 = e.getAttribute('y'); e.setAttribute('y', (+e.dataset.y0 + dy).toFixed(1)); });
    const mmT = q('lgMm'); mmT.setAttribute('font-size', out ? (lang === 'te' ? 40 : 36) : 64); mmT.setAttribute('fill', out ? '#9a9a9a' : '#F4F1EA');
    mmT.textContent = out ? (raw < 0 ? '▼ ' : '▲ ') + L.oor : (Math.abs(mm) < .05 ? '' : mm > 0 ? '+' : '−') + Math.abs(mm).toFixed(1) + ' mm';
    q('lgCar').setAttribute('opacity', out ? .35 : 1);
    q('lgOk').setAttribute('opacity', s.ok ?? 0);
  }
  return { el, set };
}
