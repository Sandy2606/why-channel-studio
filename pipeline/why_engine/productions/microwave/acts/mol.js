/* Act · mol: water molecules and the alternating field (engine3d/molecules.js). Information arrives step by step:
   one molecule → its δ+ / δ− sides → the electric field that keeps flipping → many molecules, each out of step →
   energy passed to neighbours → faster random motion, temperature up. Oxygen stays red and hydrogen white throughout;
   heat is shown by amber halos, rising sparks and a qualitative thermometer. Simplified model, slowed down. */
import { waterField, fieldLines } from '../../../engine3d/molecules.js';
export function buildMol(THREE, renderer, B, O, LANG) {
  const scene = new THREE.Scene(); scene.background = new THREE.Color(0x07090D); scene.fog = new THREE.FogExp2(0x07090D, .034);
  scene.add(new THREE.HemisphereLight(0xBFD8FF, 0x1A0E06, .7));
  const key = new THREE.DirectionalLight(0xFFF0DC, 2.4); key.position.set(6, 9, 12); scene.add(key);
  const rim = new THREE.DirectionalLight(0x6FA8FF, 1.3); rim.position.set(-8, -3, -6); scene.add(rim);
  const WF = waterField(THREE, scene, { box: [13, 21, 4.5], zc: -4, spacing: 3.7, jitter: .75, hero: [0, 0, 4], seed: 11, scale: 1.6 });
  const FL = fieldLines(THREE, scene, { cols: 9, spacing: 5.2, z: -16, h: 80 });
  /* rising sparks (energy in random motion) */
  const nS = 220, sp = new Float32Array(nS * 3), sd = []; let seed = 5; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
  for (let i = 0; i < nS; i++) sd.push([(rnd() - .5) * 30, (rnd() - .5) * 44, -14 + rnd() * 20, rnd() * 10, .6 + rnd() * 1.4]);
  const sg = new THREE.BufferGeometry(); sg.setAttribute('position', new THREE.BufferAttribute(sp, 3));
  const c = document.createElement('canvas'); c.width = c.height = 32; const x = c.getContext('2d'); const g = x.createRadialGradient(16, 16, 0, 16, 16, 16); g.addColorStop(0, 'rgba(255,220,140,1)'); g.addColorStop(.5, 'rgba(255,160,40,.4)'); g.addColorStop(1, 'rgba(255,120,0,0)'); x.fillStyle = g; x.fillRect(0, 0, 32, 32);
  const sparks = new THREE.Points(sg, new THREE.PointsMaterial({ size: .55, map: new THREE.CanvasTexture(c), transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, opacity: 0 })); scene.add(sparks);
  const cam = new THREE.PerspectiveCamera(36, 1080 / 1920, .1, 300);
  const sm = x => x <= 0 ? 0 : x >= 1 ? 1 : x * x * (3 - 2 * x), win = (t, a, b) => sm((t - a) / (b - a));
  const TX = {
    en: { sim: 'SIMPLIFIED MODEL · <b>SLOWED DOWN</b>', one: 'ONE WATER MOLECULE', field: 'ELECTRIC FIELD · <b>FLIPPING</b>', bil: '<b>2.45 BILLION</b> FLIPS / SECOND', sync: 'EACH ONE <b>OUT OF STEP</b>', pass: 'ENERGY PASSES TO <b>NEIGHBOURS</b>', rand: 'RANDOM MOTION <b>↑</b>', temp: 'TEMPERATURE <b>↑</b>', t: 'TEMP', heat: 'WAVES → <b>HEAT</b>' },
    te: { sim: 'సరళమైన మోడల్ · <b>నెమ్మదిగా</b>', one: 'ఒక నీటి అణువు', field: 'ఎలక్ట్రిక్ ఫీల్డ్ · <b>అటూ ఇటూ</b>', bil: 'సెకనుకి <b>245 కోట్ల</b> సార్లు', sync: 'ఒక్కోటి <b>ఒక్కోలా</b>', pass: 'శక్తి <b>పక్కవాటికి</b>', rand: 'కదలిక <b>↑</b>', temp: 'ఉష్ణోగ్రత <b>↑</b>', t: 'వేడి', heat: 'తరంగాలు → <b>వేడి</b>' }
  }[LANG];
  ['one', 'field', 'bil', 'sync', 'pass', 'rand', 'temp', 'heat'].forEach(k => O.chip('m_' + k, TX[k])); O.chip('m_sim', TX.sim, { small: true });
  const dl = (cls, txt) => O.big(cls, `<div style="font:900 84px 'Archivo Black',sans-serif;color:${cls === 'dNeg' ? '#8FC3FF' : '#FFB224'};width:132px;height:132px;border-radius:66px;background:rgba(8,10,14,.86);border:4px solid ${cls === 'dNeg' ? '#8FC3FF' : '#FFB224'};display:flex;align-items:center;justify-content:center;transform:translate(-50%,-50%)">${txt}</div>`);
  dl('dNeg', 'δ−'); dl('dPos1', 'δ+'); dl('dPos2', 'δ+');
  const arrow = id => O.big(id, `<svg width="150" height="620" viewBox="0 0 150 620" style="transform:translate(-50%,-50%)"><rect x="0" y="0" width="150" height="620" rx="34" fill="rgba(8,10,14,.82)" stroke="rgba(255,178,36,.6)" stroke-width="3"/><g id="${id}g" transform="translate(75 310)"><path d="M0 230 V-160" stroke="#FFB224" stroke-width="22" stroke-linecap="round"/><path d="M-52 -140 L0 -245 L52 -140 Z" fill="#FFB224"/></g><text x="75" y="596" text-anchor="middle" font-family="Archivo Black" font-size="40" fill="#F4F1EA">E</text></svg>`);
  arrow('aL'); arrow('aR');
  O.big('ring1', '<div style="width:170px;height:170px;border-radius:50%;border:5px dashed #FFB224;transform:translate(-50%,-50%)"></div>'); O.big('ring2', '<div style="width:170px;height:170px;border-radius:50%;border:5px dashed #FFB224;transform:translate(-50%,-50%)"></div>'); O.big('ring3', '<div style="width:170px;height:170px;border-radius:50%;border:5px dashed #FFB224;transform:translate(-50%,-50%)"></div>');
  O.big('thermo', `<div style="transform:translate(-50%,-50%);width:120px;display:flex;flex-direction:column;align-items:center;gap:14px"><div style="position:relative;width:54px;height:560px;border-radius:27px;background:rgba(8,10,14,.86);border:4px solid rgba(244,241,234,.75)"><i id="tfill" style="position:absolute;left:8px;right:8px;bottom:8px;height:10%;border-radius:19px;background:linear-gradient(#FFB224,#E0531C)"></i></div><div style="width:92px;height:92px;margin-top:-40px;border-radius:50%;background:#E0531C;border:4px solid rgba(244,241,234,.75)"></div><div style="font:${LANG === 'te' ? "900 40px 'WhyTelugu'" : "34px 'Archivo Black'"};color:#F4F1EA;background:rgba(8,10,14,.86);padding:6px 16px;border-radius:14px">${TX.t}</div></div>`);
  const near = WF.mols.slice(1).filter(m => m.d > 3 && m.d < 10 && Math.abs(m.p0.x) < 3.2 && m.p0.z > -2).sort((a, b) => a.p0.y - b.p0.y); const RING = [near[0], near[Math.floor(near.length / 2)], near[near.length - 1]];
  const T0 = B.water - .35, phase0 = B.field - .1, OMEGA = 2 * Math.PI * .42;
  const st = t => {
    const fieldAmp = win(t, B.field - .1, B.field + .8), phase = OMEGA * Math.max(0, t - phase0);
    const reveal = win(t, B.billion - .6, B.billion + 2.4);
    const temp = .1 + .22 * win(t, B.trying - .3, B.passing) + .6 * win(t, B.random - .2, B.temperature + 1.2);
    const front = t < B.passing - .2 ? -1 : (t - B.passing + .2) * 7.5;
    const energy = win(t, B.random - .4, B.temperature + 1.4);
    return { fieldAmp, fieldPhase: phase, reveal, temp, front, energy, heroSpin: .5 * Math.sin((t - T0) * .6) * (1 - fieldAmp) };
  };
  function frame(t) {
    const s = st(t); const E = WF.update(t, s); FL.update(E, s.fieldAmp * (1 - .5 * s.energy), 1.6 * Math.sin(s.fieldPhase));
    /* sparks rise with temperature */
    const kS = s.energy; sparks.material.opacity = kS; sd.forEach(([x0, y0, z0, ph, sp_], i) => { const y = ((y0 + 22 + (t * sp_ * 3 + ph) * (1 + 2 * kS)) % 44) - 22; sp.set([x0 + Math.sin(t * 1.7 + ph) * .6, y, z0], i * 3); }); sg.attributes.position.needsUpdate = true;
    /* camera: close on one molecule → back to reveal the liquid → settle; pull back at the end */
    const h = WF.hero.p0; const d = 13 + 2.5 * win(t, B.field - .3, B.field + 1.2) + 5 * win(t, B.billion - .4, B.billion + 2.6) - 1.5 * win(t, B.passing - .5, B.passing + 1.2) + 8 * win(t, B.heat - .2, B.heat + 1.6);
    const orb = .25 * Math.sin((t - T0) * .22) + .35 * win(t, B.billion, B.trying + 1);
    cam.position.set(h.x + Math.sin(orb) * d, h.y + .8 + .06 * d, h.z + Math.cos(orb) * d); cam.lookAt(h.x, h.y - .3, h.z - 1.5);
    return cam;
  }
  function labels(t) {
    const s = st(t);
    O.show('m_sim', 330, 170, t, T0 + .5, B.L7);
    O.show('m_one', 540, 330, t, T0 + .4, B.positive - .1);
    /* δ labels: offset outward from the hero's atoms, screen-space, large and backed */
    const pO = O.project(cam, WF.hero.o.position), p1 = O.project(cam, WF.hero.h1.position), p2 = O.project(cam, WF.hero.h2.position);
    const mid = [(p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2], nrm = (a, b) => { const l = Math.hypot(a, b) || 1; return [a / l, b / l]; };
    const dO = nrm(pO[0] - mid[0], pO[1] - mid[1]), d1 = nrm(p1[0] - pO[0], p1[1] - pO[1]), d2 = nrm(p2[0] - pO[0], p2[1] - pO[1]);
    const kp = win(t, B.positive - .1, B.positive + .3) * (1 - win(t, B.billion - .4, B.billion + .2)), kn = win(t, B.negative - .1, B.negative + .3) * (1 - win(t, B.billion - .4, B.billion + .2));
    const off = 150 * (1 - .35 * win(t, B.field - .3, B.field + 1.2));
    const cx_ = v => Math.max(250, Math.min(830, v)), cy_ = v => Math.max(480, Math.min(1250, v));
    O.place('dPos1', cx_(p1[0] + d1[0] * off), cy_(p1[1] + d1[1] * off), kp); O.place('dPos2', cx_(p2[0] + d2[0] * off), cy_(p2[1] + d2[1] * off), kp); O.place('dNeg', cx_(pO[0] + dO[0] * off * 1.3), cy_(pO[1] + dO[1] * off * 1.3), kn);
    /* field: big arrows that flip, plus the chip */
    const kf = s.fieldAmp, E = Math.cos(s.fieldPhase);
    const kR = kf * (1 - win(t, B.random - .6, B.random)); ['aL', 'aR'].forEach((id, i) => { const k = i === 0 ? kf : kR; O.place(id, i === 0 ? 100 : 980, 820, k, ''); const gEl = document.getElementById(id + 'g'); if (gEl) gEl.setAttribute('transform', `translate(75 310) scale(1 ${(E >= 0 ? 1 : -1) * (.35 + .65 * Math.abs(E))})`); });
    O.show('m_field', 540, 330, t, B.field, B.trying - .1);
    O.show('m_bil', 540, 1230, t, B.billion - .05, B.passing - .1);
    /* three molecules, each at its own angle */
    const kr = win(t, B.trying - .1, B.trying + .3) * (1 - win(t, B.passing - .1, B.passing + .2));
    RING.forEach((m, i) => { const p = O.project(cam, m.wp); O.place('ring' + (i + 1), p[0], p[1], kr * (p[1] > 380 && p[1] < 1300 ? 1 : 0)); });
    O.show('m_sync', 540, 330, t, B.trying - .05, B.passing - .1);
    O.show('m_pass', 540, 330, t, B.passing - .05, B.random - .1);
    O.show('m_rand', 540, 330, t, B.random - .05, B.temperature - .1);
    O.show('m_temp', 540, 330, t, B.temperature - .05, B.heat - .1);
    O.show('m_heat', 540, 330, t, B.heat - .05, B.L7);
    const kt = win(t, B.random - .3, B.random + .3); O.place('thermo', 975, 860, kt);
    const tf = document.getElementById('tfill'); if (tf) tf.style.height = (10 + 80 * win(t, B.random, B.heat + .5)) + '%';
  }
  return { scene, frame, labels, cam: () => cam };
}
