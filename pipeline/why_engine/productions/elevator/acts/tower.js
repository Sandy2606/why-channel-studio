/* Act · tower: the speed hook (line 1). A record-class express elevator (Guangzhou CTF Finance Centre, Hitachi):
   rated 75.6 km/h = 21 m/s up. Everything moves at REAL speed: the cabin climbs 21 m every second and the cars on the
   highway below drive at the same 21 m/s, so the comparison is seen, not just said. Units: 1 = 10 m.
   Shots: S1 wide night tower, the lit cabin already racing up its glass shaft · S2 tracking alongside the cabin,
   floors rushing past, 75.6 KM/H dominant · S3 pull-out: the cabin and a car on the highway at the same speed.
   Simplified: the shaft is drawn on the facade so the cabin can be seen (in the real tower it is inside). */
export function buildTower(THREE, renderer, B, O, LANG, ui) {
  const scene = new THREE.Scene(); scene.background = new THREE.Color(0x050914); scene.fog = new THREE.FogExp2(0x050914, .0085);
  scene.add(new THREE.HemisphereLight(0x5a78b0, 0x0a0a12, .45));
  const moon = new THREE.DirectionalLight(0x9fb8ff, .7); moon.position.set(-40, 80, 30); scene.add(moon);
  let sd = 3; const rnd = () => (sd = (sd * 16807) % 2147483647) / 2147483647;
  const FL = .45;                                                                   /* floor-to-floor 4.5 m */
  /* facade texture: 8 floors × 16 bays per tile, lit offices, mullions */
  const facade = (() => { const c = document.createElement('canvas'); c.width = 512; c.height = 512; const x = c.getContext('2d'); x.fillStyle = '#0c1322'; x.fillRect(0, 0, 512, 512);
    for (let j = 0; j < 8; j++) for (let i = 0; i < 32; i++) { const r = rnd(); const y0 = j * 64, x0 = i * 16;
      x.fillStyle = r < .55 ? (r < .14 ? '#a9c8ff' : r < .4 ? '#ffd9a2' : '#fff0d0') : '#121c30'; x.globalAlpha = r < .55 ? .55 + rnd() * .45 : 1; x.fillRect(x0 + 1, y0 + 8, 14, 50); x.globalAlpha = 1;
      if (r < .55 && rnd() < .5) { x.fillStyle = 'rgba(20,24,34,.55)'; x.fillRect(x0 + 2 + rnd() * 8, y0 + 30, 4, 28); } }
    x.fillStyle = '#2b3550'; for (let j = 0; j < 8; j++) x.fillRect(0, j * 64, 512, 7); x.fillStyle = 'rgba(150,175,215,.35)'; for (let i = 0; i <= 32; i++) x.fillRect(i * 16, 0, 1, 512);
    const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; })();
  const faceMat = (w, h) => { const t = facade.clone(); t.needsUpdate = true; t.repeat.set(w / 6, h / (8 * FL)); return new THREE.MeshStandardMaterial({ map: t, emissiveMap: t, emissive: 0xffffff, emissiveIntensity: .85, roughness: .22, metalness: .65, color: 0x33405e }); };
  const tower = new THREE.Group(); scene.add(tower);
  const tier = (w, y0, y1) => { const m = new THREE.Mesh(new THREE.BoxGeometry(w, y1 - y0, w), faceMat(w, y1 - y0)); m.position.y = (y0 + y1) / 2; tower.add(m); return m; };
  tier(6, 0, 45); tier(5.2, 45, 50); tier(4.2, 50, 53);
  const crown = new THREE.Mesh(new THREE.CylinderGeometry(1.2, 2.1, 2.2, 4), new THREE.MeshStandardMaterial({ color: 0xdfe8ff, emissive: 0x7f98d0, emissiveIntensity: .7, roughness: .3 })); crown.rotation.y = Math.PI / 4; crown.position.y = 54.1; tower.add(crown);
  /* floor-edge slabs and fins on the front face: they are what you see rushing past */
  const slabM = new THREE.MeshStandardMaterial({ color: 0x9fb0cc, emissive: 0x3a4a68, emissiveIntensity: .8, roughness: .4, metalness: .6 });
  const NS = Math.floor(45 / FL); const slabs = new THREE.InstancedMesh(new THREE.BoxGeometry(6.04, .025, .06), slabM, NS); const mm = new THREE.Matrix4();
  for (let i = 0; i < NS; i++) { mm.makeTranslation(0, i * FL, 3.0); slabs.setMatrixAt(i, mm); } tower.add(slabs);
  const finM = new THREE.MeshStandardMaterial({ color: 0x6c7a94, roughness: .3, metalness: .85 });
  const fins = new THREE.InstancedMesh(new THREE.BoxGeometry(.03, 45, .12), finM, 20);
  for (let i = 0; i < 20; i++) { const x = -2.85 + i * .3; mm.makeTranslation(Math.abs(x) < .45 ? 9e3 : x, 22.5, 3.04); fins.setMatrixAt(i, mm); } tower.add(fins);
  /* the express shaft: a glass slot in the front face, rails, and the lit cabin */
  const slot = new THREE.Mesh(new THREE.BoxGeometry(.72, 45, .1), new THREE.MeshStandardMaterial({ color: 0x0a1020, roughness: .9 })); slot.position.set(0, 22.5, 2.97); tower.add(slot);
  const railM = new THREE.MeshStandardMaterial({ color: 0x8aa0c0, emissive: 0x24324c, roughness: .3, metalness: .9 });
  [-.24, .24].forEach(x => { const r = new THREE.Mesh(new THREE.BoxGeometry(.02, 45, .02), railM); r.position.set(x, 22.5, 3.03); tower.add(r); });
  const glass = new THREE.Mesh(new THREE.PlaneGeometry(.74, 45), new THREE.MeshPhysicalMaterial({ color: 0x9fc4ff, roughness: .05, metalness: .1, transparent: true, opacity: .16, depthWrite: false })); glass.position.set(0, 22.5, 3.09); tower.add(glass);
  const cab = new THREE.Group(); tower.add(cab);
  const cabShell = new THREE.Mesh(new THREE.BoxGeometry(.42, .36, .08), new THREE.MeshStandardMaterial({ color: 0xc9ced6, roughness: .25, metalness: .9 })); cab.add(cabShell);
  const cabIn = new THREE.Mesh(new THREE.PlaneGeometry(.36, .3), new THREE.MeshBasicMaterial({ color: 0xffe6b8 })); cabIn.position.z = .041; cab.add(cabIn);
  const pm = new THREE.MeshBasicMaterial({ color: 0x2a2018 });
  [[-.09, .17], [.02, .18], [.11, .16]].forEach(([x, h]) => { const p = new THREE.Mesh(new THREE.CapsuleGeometry(.022, h - .05, 4, 8), pm); p.position.set(x, -.15 + h / 2, .043); cab.add(p); const hd = new THREE.Mesh(new THREE.CircleGeometry(.022, 12), pm); hd.position.set(x, -.15 + h + .01, .043); cab.add(hd); });
  const cabLight = new THREE.PointLight(0xffc370, 6, 3, 1.6); cabLight.position.z = .4; cab.add(cabLight);
  const hc = document.createElement('canvas'); hc.width = hc.height = 128; const hx = hc.getContext('2d'); const hg = hx.createRadialGradient(64, 64, 2, 64, 64, 64); hg.addColorStop(0, 'rgba(255,220,150,.9)'); hg.addColorStop(.3, 'rgba(255,170,40,.35)'); hg.addColorStop(1, 'rgba(255,140,0,0)'); hx.fillStyle = hg; hx.fillRect(0, 0, 128, 128);
  const glowTex = new THREE.CanvasTexture(hc);
  const halo = new THREE.Sprite(new THREE.SpriteMaterial({ map: glowTex, blending: THREE.AdditiveBlending, depthWrite: false, transparent: true, opacity: .8 })); halo.scale.set(1.6, 1.6, 1); halo.position.z = .1; cab.add(halo);
  const trail = new THREE.Mesh(new THREE.PlaneGeometry(.3, 4), new THREE.MeshBasicMaterial({ map: (() => { const c = document.createElement('canvas'); c.width = 4; c.height = 256; const x = c.getContext('2d'); const g = x.createLinearGradient(0, 0, 0, 256); g.addColorStop(0, 'rgba(255,200,110,.85)'); g.addColorStop(1, 'rgba(255,140,0,0)'); x.fillStyle = g; x.fillRect(0, 0, 4, 256); return new THREE.CanvasTexture(c); })(), transparent: true, blending: THREE.AdditiveBlending, depthWrite: false })); trail.position.set(0, -2.2, .06); cab.add(trail);
  /* city and the highway (cars at the same 21 m/s) */
  const blockT = (() => { const c = document.createElement('canvas'); c.width = 128; c.height = 256; const x = c.getContext('2d'); x.fillStyle = '#0d1424'; x.fillRect(0, 0, 128, 256); for (let i = 0; i < 8; i++) for (let j = 0; j < 24; j++) if (rnd() < .32) { x.fillStyle = rnd() < .3 ? '#9fc4ff' : '#ffd9a0'; x.globalAlpha = .5 + rnd() * .5; x.fillRect(i * 16 + 2, j * 10 + 2, 12, 6); } const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; })();
  const blockMat = new THREE.MeshStandardMaterial({ map: blockT, emissiveMap: blockT, emissive: 0xffffff, emissiveIntensity: .7, roughness: .5, color: 0x1a2236 });
  for (let i = 0; i < 90; i++) { const h = 2 + rnd() * 16, w = 1.5 + rnd() * 3; const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, w), blockMat); const a = rnd() * 6.28, r = 7 + rnd() * 70; const p = [Math.cos(a) * r, Math.sin(a) * r]; if (p[1] > 4 && p[0] > -12 && p[0] < 34) continue; m.position.set(p[0], h / 2, p[1]); scene.add(m); }
  const ground = new THREE.Mesh(new THREE.PlaneGeometry(500, 500), new THREE.MeshStandardMaterial({ color: 0x080b14, roughness: .95 })); ground.rotation.x = -Math.PI / 2; scene.add(ground);
  const road = new THREE.Mesh(new THREE.PlaneGeometry(400, 1.2), new THREE.MeshStandardMaterial({ color: 0x1a1d24, roughness: .8 })); road.rotation.x = -Math.PI / 2; road.position.set(0, .02, 6.5); scene.add(road);
  const lane = new THREE.Mesh(new THREE.PlaneGeometry(400, .03), new THREE.MeshBasicMaterial({ color: 0x6b6450 })); lane.rotation.x = -Math.PI / 2; lane.position.set(0, .03, 6.5); scene.add(lane);
  for (let i = -40; i < 40; i++) { const l = new THREE.Mesh(new THREE.SphereGeometry(.05, 6, 4), new THREE.MeshBasicMaterial({ color: 0xffb860 })); l.position.set(i * 2.5, .9, 7.2); scene.add(l); }
  const cars = []; const carBody = new THREE.MeshStandardMaterial({ color: 0x9aa3b0, metalness: .8, roughness: .3 });
  const trailMat = new THREE.MeshBasicMaterial({ map: glowTex, color: 0xff3a2a, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false });
  for (let i = 0; i < 5; i++) { const c = new THREE.Group(); const b = new THREE.Mesh(new THREE.BoxGeometry(.6, .2, .26), carBody); b.position.y = .1; c.add(b); const tl = new THREE.Mesh(new THREE.PlaneGeometry(2.4, .3), trailMat); tl.position.set(-1.4, .12, 0); tl.rotation.x = -.6; c.add(tl); const hl = new THREE.Mesh(new THREE.SphereGeometry(.035, 8, 6), new THREE.MeshBasicMaterial({ color: 0xfff4d8 })); hl.position.set(.23, .1, .06); c.add(hl); c.position.set(0, 0, 6.2 + (i % 2) * .55); scene.add(c); cars.push({ c, x0: -14 - i * 4.5 }); }
  const cam = new THREE.PerspectiveCamera(42, 1080 / 1920, .05, 900);
  const sm = x => x <= 0 ? 0 : x >= 1 ? 1 : x * x * (3 - 2 * x), win = (t, a, b) => sm((t - a) / (b - a)), lerp = (a, b, k) => a + (b - a) * k;
  const T0 = B.china - .15, T1 = B.yet, S2 = B.china + 1.45, S3 = B.highway - .35;
  const V = 2.1;                                                                     /* 21 m/s in scene units */
  const cabY = t => 4.2 + V * (t - T0);                                              /* already at speed when we arrive */
  const TX = { en: { name: 'GUANGZHOU CTF FINANCE CENTRE · CHINA', diff: 'A DIFFERENT ELEVATOR · <b>NOT RAVI\'S</b>', up: 'UP · RATED TOP SPEED', real: 'REAL SPEED', facts: 'DOWN 36 KM/H · <b>440 M IN ≈ 42 S</b>', car: '≈ A CAR ON A <b>HIGHWAY</b>', src: 'SOURCE: HITACHI · SIMPLIFIED', kmh: 'KM/H' },
    te: { name: 'గ్వాంగ్‌జౌ CTF ఫైనాన్స్ సెంటర్ · చైనా', diff: 'ఇది వేరే లిఫ్ట్ · <b>రవిది కాదు</b>', up: 'పైకి · గరిష్ఠ రేటెడ్ వేగం', real: 'నిజ వేగం', facts: 'కిందకి 36 కి.మీ/గం · <b>440 మీ ≈ 42 సె</b>', car: 'హైవే మీద <b>కారు వేగం</b>', src: 'SOURCE: HITACHI · సరళంగా', kmh: 'కి.మీ/గం' } }[LANG];
  O.chip('tw_name', TX.name, { small: true }); O.chip('tw_diff', TX.diff, { small: true, accent: '#8FC3FF' }); O.chip('tw_real', TX.real, { small: true, accent: '#7CE38B' }); O.chip('tw_facts', TX.facts, { small: true }); O.chip('tw_car', TX.car); O.chip('tw_src', TX.src, { small: true, accent: '#666' });
  const FT = LANG === 'te' ? "'WhyTelugu'" : "'Archivo Black'";
  O.big('tw_big', `<div style="transform:translate(-50%,-50%);text-align:center;white-space:nowrap"><div style="font-family:'Space Mono',monospace;font-weight:700;font-size:250px;line-height:.9;color:#FFB224;text-shadow:0 6px 30px rgba(0,0,0,.8)">75.6</div><div style="font-family:${FT};font-size:${LANG === 'te' ? 76 : 70}px;color:#F4F1EA;text-shadow:0 4px 20px rgba(0,0,0,.9);margin-top:6px">${TX.kmh}</div><div style="font-family:${FT};font-size:${LANG === 'te' ? 34 : 30}px;color:#F4F1EA;opacity:.85;margin-top:14px;text-shadow:0 3px 14px rgba(0,0,0,.9)">${TX.up}</div></div>`);
  O.big('tw_carIcon', `<svg width="360" height="130" viewBox="-60 0 360 130" style="transform:translate(-50%,-50%)"><rect x="-60" y="96" width="360" height="8" rx="4" fill="#3a3f48"/><g fill="rgba(20,22,28,.85)" stroke="#F4F1EA" stroke-width="7" stroke-linejoin="round"><path d="M40 84 L60 50 Q66 40 80 40 L170 40 Q186 40 196 52 L222 76 L262 80 Q276 82 276 92 L276 96 L30 96 Q24 96 24 90 L24 86 Q24 84 40 84Z"/></g><circle cx="78" cy="98" r="16" fill="#FFB224"/><circle cx="226" cy="98" r="16" fill="#FFB224"/><g stroke="#FFB224" stroke-width="6" stroke-linecap="round"><line x1="-50" y1="56" x2="10" y2="56"/><line x1="-30" y1="72" x2="14" y2="72"/></g></svg>`);
  function frame(t) {
    const y = cabY(t); cab.position.set(0, y, 3.08); trail.visible = t < S2 || t >= S3;
    cars.forEach(({ c, x0 }) => { c.position.x = x0 + V * (t - T0); });
    if (t < S2) {                                                                    /* S1: low wide, slow rise */
      const k = win(t, T0, S2); cam.fov = 40; cam.position.set(lerp(22, 18, k), lerp(3, 7, k), lerp(46, 40, k)); cam.lookAt(0, lerp(17, 19, k), 0);
    } else if (t < S3) {                                                             /* S2: track the cabin, floors rush past */
      const k = win(t, S2, S3), a = lerp(-.55, -.15, k); cam.fov = 44;
      cam.position.set(Math.sin(a) * 2.6, y - .55 + .2 * k, 3.1 + Math.cos(a) * 2.6); cam.lookAt(0, y + .35, 3.0);
    } else {                                                                         /* S3: pull back, the cabin streaks up the face */
      const k = win(t, S3 - .1, T1); cam.fov = 40; cam.position.set(lerp(4.5, 6.5, k), y - lerp(.6, 1.2, k), lerp(11, 14, k)); cam.lookAt(0, y + lerp(1.4, 2.0, k), 3);
    }
    cam.updateProjectionMatrix();
    return cam;
  }
  function labels(t) {
    O.show('tw_name', 540, 170, t, B.china, S2 + .2);
    O.show('tw_diff', 540, 260, t, B.china + .35, S2 + .2);
    const bk = win(t, B.speed - .25, B.speed + .1);
    O.place('tw_big', 540, t > S3 ? 470 : 560, win(t, B.speed - .25, B.speed + .05) * (1 - win(t, T1 - .25, T1)), `scale(${.9 + .1 * bk})`);
    O.show('tw_real', 540, 170, t, S2 + .1, T1);
    O.place('tw_carIcon', 540 + 60 * Math.sin((t - B.highway) * 2), 880, win(t, B.highway - .15, B.highway + .2) * (1 - win(t, T1 - .25, T1)));
    O.show('tw_car', 540, 1000, t, B.highway - .15, T1);
    O.show('tw_facts', 540, 1110, t, S3, T1);
    O.show('tw_src', 540, 1200, t, S3, T1);
  }
  return { scene, frame, labels, idle: () => {}, cam: () => cam };
}
