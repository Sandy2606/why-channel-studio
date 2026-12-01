/* Act · tower: the speed hook. A night supertall (stylised, not a model of the real building) with an elevator capsule
   racing up 440 m; the facts stay on screen: Guangzhou CTF Finance Centre (Hitachi): 75.6 km/h up, 36 km/h down,
   440 m in about 42 s; "a different elevator, not Ravi's". Units: 10 m = 1. */
import { motionPanel } from '../../../engine3d/panels.js';
import { sCurve, warp } from '../../../engine3d/motion.js';
export function buildTower(THREE, renderer, B, O, LANG, ui) {
  const scene = new THREE.Scene(); scene.background = new THREE.Color(0x060b18); scene.fog = new THREE.FogExp2(0x060b18, .006);
  scene.add(new THREE.HemisphereLight(0x5a78b0, 0x0a0a12, .5));
  const moon = new THREE.DirectionalLight(0x9fb8ff, .8); moon.position.set(-40, 80, 30); scene.add(moon);
  let sd = 3; const rnd = () => (sd = (sd * 16807) % 2147483647) / 2147483647;
  const winTex = (w, h, cols, rows, lit) => { const c = document.createElement('canvas'); c.width = w; c.height = h; const x = c.getContext('2d'); x.fillStyle = '#0d1424'; x.fillRect(0, 0, w, h); const cw = w / cols, ch = h / rows; for (let i = 0; i < cols; i++) for (let j = 0; j < rows; j++) { const r = rnd(); if (r < lit) { x.fillStyle = r < lit * .25 ? '#9fc4ff' : r < lit * .7 ? '#ffd9a0' : '#ffe9c8'; x.globalAlpha = .55 + rnd() * .45; x.fillRect(i * cw + 1, j * ch + 1, cw - 2, ch - 2); } } x.globalAlpha = 1; x.fillStyle = 'rgba(160,190,230,.25)'; for (let i = 0; i <= cols; i += 4) x.fillRect(i * cw, 0, 1, h); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; };
  /* the supertall: 53 units (530 m), tapering, rounded-square plan */
  const tower = new THREE.Group(); scene.add(tower);
  const tt = winTex(512, 2048, 48, 220, .42);
  const shaftMat = new THREE.MeshStandardMaterial({ map: tt, emissiveMap: tt, emissive: 0xffffff, emissiveIntensity: .9, roughness: .25, metalness: .6, color: 0x2a3550 });
  const body = new THREE.Mesh(new THREE.CylinderGeometry(3.0, 4.4, 53, 4, 1, false), shaftMat); body.rotation.y = Math.PI / 4; body.position.y = 26.5; tower.add(body);
  const crown = new THREE.Mesh(new THREE.CylinderGeometry(2.2, 3.0, 4, 4), new THREE.MeshStandardMaterial({ color: 0xdfe8ff, emissive: 0x6f88c0, emissiveIntensity: .6, roughness: .3 })); crown.rotation.y = Math.PI / 4; crown.position.y = 55; tower.add(crown);
  /* the express elevator: a glowing capsule in a light slot on the facade, with a trail */
  const slot = new THREE.Mesh(new THREE.BoxGeometry(.18, 44, .05), new THREE.MeshBasicMaterial({ color: 0x1b2a48 })); slot.position.set(0, 22 + 1, 3.0); tower.add(slot);
  const capsule = new THREE.Mesh(new THREE.BoxGeometry(.55, .85, .14), new THREE.MeshBasicMaterial({ color: 0xffe2a0 })); tower.add(capsule);
  const glow = new THREE.PointLight(0xffb224, 30, 14, 1.5); tower.add(glow);
  const hc = document.createElement('canvas'); hc.width = hc.height = 128; const hx = hc.getContext('2d'); const hg = hx.createRadialGradient(64, 64, 2, 64, 64, 64); hg.addColorStop(0, 'rgba(255,220,150,1)'); hg.addColorStop(.25, 'rgba(255,170,40,.6)'); hg.addColorStop(1, 'rgba(255,140,0,0)'); hx.fillStyle = hg; hx.fillRect(0, 0, 128, 128);
  const halo = new THREE.Sprite(new THREE.SpriteMaterial({ map: new THREE.CanvasTexture(hc), blending: THREE.AdditiveBlending, depthWrite: false, transparent: true })); halo.scale.set(4, 4, 1); tower.add(halo);
  const trailC = document.createElement('canvas'); trailC.width = 4; trailC.height = 256; const tx = trailC.getContext('2d'); const gr = tx.createLinearGradient(0, 0, 0, 256); gr.addColorStop(0, 'rgba(255,190,80,.95)'); gr.addColorStop(1, 'rgba(255,140,0,0)'); tx.fillStyle = gr; tx.fillRect(0, 0, 4, 256);
  const trail = new THREE.Mesh(new THREE.PlaneGeometry(.42, 1), new THREE.MeshBasicMaterial({ map: new THREE.CanvasTexture(trailC), transparent: true, blending: THREE.AdditiveBlending, depthWrite: false })); tower.add(trail);
  /* city: low blocks and street lights */
  const bt = winTex(256, 512, 16, 40, .3);
  const blockMat = new THREE.MeshStandardMaterial({ map: bt, emissiveMap: bt, emissive: 0xffffff, emissiveIntensity: .7, roughness: .5, color: 0x1a2236 });
  for (let i = 0; i < 70; i++) { const h = 3 + rnd() * 14, w = 1.5 + rnd() * 2.5; const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, w), blockMat); const a = rnd() * 6.28, r = 9 + rnd() * 60; m.position.set(Math.cos(a) * r, h / 2, Math.sin(a) * r); scene.add(m); }
  const ground = new THREE.Mesh(new THREE.PlaneGeometry(400, 400), new THREE.MeshStandardMaterial({ color: 0x0a0d16, roughness: .9 })); ground.rotation.x = -Math.PI / 2; scene.add(ground);
  const np = 1600, pp = new Float32Array(np * 3); for (let i = 0; i < np; i++) { const a = rnd() * 6.28, r = 6 + Math.pow(rnd(), .6) * 150; pp.set([Math.cos(a) * r, .05, Math.sin(a) * r], i * 3); }
  const pg = new THREE.BufferGeometry(); pg.setAttribute('position', new THREE.BufferAttribute(pp, 3));
  scene.add(new THREE.Points(pg, new THREE.PointsMaterial({ color: 0xffc070, size: .35, sizeAttenuation: true, transparent: true, opacity: .8 })));
  const cam = new THREE.PerspectiveCamera(42, 1080 / 1920, .1, 900);
  const sm = x => x <= 0 ? 0 : x >= 1 ? 1 : x * x * (3 - 2 * x), win = (t, a, b) => sm((t - a) / (b - a));
  const T0 = B.china - .15, T1 = B.yet + .1;
  /* the real trip, 440 m up at a rated 21 m/s (75.6 km/h); its clock is compressed on screen (the 42 s is said, not shown) */
  const P = sCurve({ dist: 440, vmax: 21, amax: 1.1, jerk: .8, dt: .005 }), Th = (P.T + 0) / 2, tw = warp([[T0, 0], [B.speed + .1, P.decelStartT - .35], [B.highway + .7, P.decelStartT], [T1 - .15, P.T]]);
  const curve = []; for (let i = 0; i <= 80; i++) { const r = P.at(P.T * i / 80); curve.push([440 - r.s, r.v]); }
  /* the capsule climbs 440 m (44 units) — shown fast, the clock on screen is real-time-honest: 42 s is said, not shown */
  const TX = { en: { name: 'GUANGZHOU CTF FINANCE CENTRE · CHINA', diff: 'A DIFFERENT ELEVATOR · <b>NOT RAVI\'S</b>', facts: 'DOWN 36 KM/H · <b>440 M IN ≈ 42 S</b>', car: '≈ A CAR ON A <b>HIGHWAY</b>', src: 'SOURCE: HITACHI (2019)' },
    te: { name: 'గ్వాంగ్‌జౌ CTF ఫైనాన్స్ సెంటర్ · చైనా', diff: 'ఇది వేరే లిఫ్ట్ · <b>రవిది కాదు</b>', facts: 'కిందకి 36 కి.మీ/గం · <b>440 మీ ≈ 42 సె</b>', car: '≈ హైవే మీద <b>కారు వేగం</b>', src: 'SOURCE: HITACHI (2019)' } }[LANG];
  O.chip('tw_name', TX.name, { small: true }); O.chip('tw_diff', TX.diff, { small: true, accent: '#8FC3FF' }); O.chip('tw_facts', TX.facts, { small: true }); O.chip('tw_car', TX.car); O.chip('tw_src', TX.src, { small: true, accent: '#666' });
  const gauge = motionPanel(ui, { lang: LANG, x: 60, y: 860, w: 960, h: 430, unitV: 'km/h', vScale: 3.6, vmax: 21, total: 440, curve, labels: { speed: LANG === 'te' ? 'వేగం' : 'SPEED', left: LANG === 'te' ? 'మిగిలిన దూరం' : 'TO GO', plan: LANG === 'te' ? 'పైకి 440 మీ' : '440 M UP', note: LANG === 'te' ? 'తయారీదారు రేటెడ్ వేగం' : 'MANUFACTURER RATED SPEED' } });
  /* car-on-a-highway icon */
  O.big('tw_carIcon', `<svg width="300" height="120" viewBox="0 0 300 120" style="transform:translate(-50%,-50%)"><rect x="0" y="86" width="300" height="8" rx="4" fill="#3a3f48"/><g fill="none" stroke="#F4F1EA" stroke-width="7" stroke-linejoin="round"><path d="M40 78 L60 44 Q66 34 80 34 L170 34 Q186 34 196 46 L222 70 L262 74 Q276 76 276 86 L276 90 L30 90 Q24 90 24 84 L24 80 Q24 78 40 78Z"/></g><circle cx="78" cy="92" r="16" fill="#FFB224"/><circle cx="226" cy="92" r="16" fill="#FFB224"/><g stroke="#FFB224" stroke-width="6" stroke-linecap="round"><line x1="-30" y1="50" x2="10" y2="50"/><line x1="-50" y1="66" x2="6" y2="66"/></g></svg>`);
  function frame(t) {
    const r = P.at(tw(t)), k = r.s / 440;
    const y = 1 + 44 * k;
    capsule.position.set(0, y, 3.04); glow.position.set(0, y, 3.5); halo.position.set(0, y, 3.3); trail.scale.y = 1 + 9 * r.v / 21; trail.position.set(0, y - trail.scale.y / 2 - .25, 3.03);
    const ck = win(t, T0, T1);
    cam.position.set(26 - 10 * ck, 10 + 30 * sm(ck), 62 - 26 * ck); cam.lookAt(0, 22 + 22 * sm(k), 0);
    return cam;
  }
  function labels(t) {
    O.show('tw_name', 540, 170, t, B.china, T1);
    O.show('tw_diff', 540, 260, t, B.china + .4, T1);
    const r = P.at(tw(t));
    gauge.set({ show: win(t, B.speed - .9, B.speed - .5) * (1 - win(t, T1 - .3, T1)), v: r.v, left: 440 - r.s });
    O.show('tw_facts', 540, 770, t, B.speed + .6, T1);
    O.show('tw_car', 540, 640, t, B.highway - .1, T1);
    O.place('tw_carIcon', 540, 530, win(t, B.highway - .1, B.highway + .3) * (1 - win(t, T1 - .3, T1)));
    O.show('tw_src', 820, 1340, t, B.speed + .6, T1);
  }
  return { scene, frame, labels, idle: () => gauge.set({ show: 0 }), cam: () => cam };
}
