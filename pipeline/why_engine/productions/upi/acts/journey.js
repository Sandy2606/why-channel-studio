/* Act · journey: the ₹15 payment request is the subject. One continuous ride with a single glowing ₹15 packet from
   Ravi's phone → the app's bank → the UPI switch (NPCI) → [UPI ID lookup] → Ravi's bank (PIN ✓, balance ✓, −₹15)
   → the switch → the seller's bank (+₹15) → confirmations back to the phone and the stall's speaker. Then the twist:
   the two banks still owe each other (IOU), NPCI nets thousands of IOUs, banks settle at the RBI. Then the scale.
   v3 (Dec 1): timer runs from the invitation to the soundbox callback (ILLUSTRATIVE · SLOWED DOWN); the twist contrasts the finished
   customer payment with the pending bank-to-bank settlement; a two-bank ₹15 / ₹10 → ₹5 netting example revealed word by word;
   hundreds of banks → NPCI nets → lit RBI settlement accounts; then the scale shot (NPCI Nov 2026 statistics). */
import { dataCity } from '../../../engine3d/network.js';

export function buildJourney(THREE, renderer, B, O, LANG, ui) {
  const scene = new THREE.Scene(); scene.background = new THREE.Color(0x05070c); scene.fog = new THREE.FogExp2(0x05070c, .011);
  scene.add(new THREE.HemisphereLight(0x6f8fc8, 0x0a0a10, .55));
  const moon = new THREE.DirectionalLight(0xa9c4ff, .6); moon.position.set(-30, 60, 40); scene.add(moon);
  const C = dataCity(THREE, scene, { seed: 11 }), V = (x, y, z) => new THREE.Vector3(x, y, z);
  const sm = x => x <= 0 ? 0 : x >= 1 ? 1 : x * x * (3 - 2 * x), win = (t, a, b) => sm((t - a) / (b - a)), lin = (t, a, b) => Math.max(0, Math.min(1, (t - a) / (b - a))), bump = (t, a, b, f = .3) => win(t, a - f, a) * (1 - win(t, b, b + f));
  /* ---------- the world ---------- */
  const PH = V(0, 1.6, 30), SPK = V(4.5, 1.2, 27.5);
  const A = C.tower({ x: -14, z: 8, h: 9, w: 3.4, color: 0x8FC3FF });            /* the app's bank */
  const H = C.hub({ x: 0, z: -20, r: 6 });                                         /* UPI switch · NPCI */
  const R = C.tower({ x: -14, z: -38, h: 14, w: 4.2, color: 0x6aa8ff });          /* Ravi's bank */
  const S = C.tower({ x: 14, z: -38, h: 12, w: 4.0, color: 0x7CE38B });           /* the seller's bank */
  const others = []; for (let i = 0; i < 16; i++) { const a = -Math.PI * .95 + i / 15 * Math.PI * 1.9, r = 30 + (i % 3) * 9; const x = Math.sin(a) * r, z = -20 - Math.cos(a) * r * .8; if (Math.hypot(x + 14, z + 38) < 8 || Math.hypot(x - 14, z + 38) < 8 || z > 6 || z < -46) continue; others.push(C.tower({ x, z, h: 6 + (i * 7 % 9), w: 2.6 + (i % 3) * .5, color: [0xa98bff, 0xff8fa3, 0x8fe3ff, 0xffd27a][i % 4], lit: .7 })); }
  /* phone on a "counter", and the stall speaker */
  const phone = new THREE.Group(); phone.position.copy(PH); scene.add(phone);
  const pc = document.createElement('canvas'); pc.width = 512; pc.height = 1024; const px = pc.getContext('2d');
  const FT = LANG === 'te' ? "'WhyTelugu'" : "'Archivo Black'";
  const drawPhone = (dots, ok) => { px.fillStyle = '#0d1118'; px.fillRect(0, 0, 512, 1024); px.fillStyle = '#F4F1EA'; px.font = `700 54px 'Space Mono', monospace`; px.textAlign = 'center'; px.fillText('₹ 15.00', 256, 300);
    px.font = `40px ${FT}`; px.fillStyle = '#9aa3b2'; px.fillText(LANG === 'te' ? 'UPI PIN' : 'ENTER UPI PIN', 256, 420);
    for (let i = 0; i < 4; i++) { px.beginPath(); px.arc(166 + i * 60, 500, 16, 0, 6.3); px.fillStyle = i < dots ? '#FFB224' : '#2a3140'; px.fill(); }
    if (ok) { px.fillStyle = '#21c45d'; px.beginPath(); px.arc(256, 700, 90, 0, 6.3); px.fill(); px.strokeStyle = '#fff'; px.lineWidth = 22; px.lineCap = 'round'; px.beginPath(); px.moveTo(214, 702); px.lineTo(246, 734); px.lineTo(302, 672); px.stroke(); } };
  drawPhone(4, false); const ptex = new THREE.CanvasTexture(pc); ptex.colorSpace = THREE.SRGBColorSpace;
  const body = new THREE.Mesh(new THREE.BoxGeometry(1.0, 2.0, .09), new THREE.MeshStandardMaterial({ color: 0x15181e, roughness: .3, metalness: .7 })); phone.add(body);
  const screen = new THREE.Mesh(new THREE.PlaneGeometry(.9, 1.85), new THREE.MeshBasicMaterial({ map: ptex })); screen.position.z = .047; phone.add(screen);
  phone.rotation.x = -.12;
  const spk = new THREE.Mesh(new THREE.BoxGeometry(.7, .55, .5), new THREE.MeshStandardMaterial({ color: 0x111317, roughness: .5 })); spk.position.copy(SPK); scene.add(spk);
  const spkRing = new THREE.Mesh(new THREE.TorusGeometry(.18, .03, 8, 32), new THREE.MeshBasicMaterial({ color: 0x7CE38B, transparent: true, opacity: 0 })); spkRing.position.copy(SPK).add(V(0, 0, .26)); scene.add(spkRing);
  /* RBI: a generic classical building (no logo) */
  const RB = V(0, 0, -100); const rbi = new THREE.Group(); rbi.position.copy(RB); scene.add(rbi);
  const stone = new THREE.MeshStandardMaterial({ color: 0xe6dcc4, roughness: .6, emissive: 0x3a3020, emissiveIntensity: .7 });
  const mkb = (w, h, d, x, y, z) => { const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), stone); m.position.set(x, y, z); rbi.add(m); return m; };
  mkb(26, 1.2, 12, 0, .6, 0); mkb(24, 1, 11, 0, 7.4, 0); mkb(24, 6.4, 8, 0, 4.4, -1.6);
  for (let i = 0; i < 10; i++) { const c = new THREE.Mesh(new THREE.CylinderGeometry(.42, .48, 6, 16), stone); c.position.set(-10.8 + i * 2.4, 4.2, 3.6); rbi.add(c); }
  const tri = new THREE.Shape(); tri.moveTo(-12.5, 0); tri.lineTo(12.5, 0); tri.lineTo(0, 3.6); tri.lineTo(-12.5, 0); const ped = new THREE.Mesh(new THREE.ExtrudeGeometry(tri, { depth: 9, bevelEnabled: false }), stone); ped.position.set(0, 7.9, -4.6); rbi.add(ped); rbi.scale.setScalar(.62);
  const rbiGlow = new THREE.PointLight(0xffd9a0, 0, 70, 1.2); rbiGlow.position.set(0, 12, 16); rbi.add(rbiGlow);
  const rbiKey = new THREE.SpotLight(0xfff0d0, 0, 120, .55, .5, 1); rbiKey.position.set(18, 30, 40); rbiKey.target.position.set(0, 4, 0); rbi.add(rbiKey); rbi.add(rbiKey.target);
  const rbiFill = new THREE.SpotLight(0xb8ccff, 0, 120, .6, .6, 1); rbiFill.position.set(-22, 18, 34); rbiFill.target.position.set(0, 4, 0); rbi.add(rbiFill); rbi.add(rbiFill.target);
  /* fibres */
  const f1 = C.fiber([PH.clone().add(V(0, 1.1, .2)), PH.clone().add(V(-.6, 2.4, .6)), V(-2.5, 4, 24), V(-9, 6, 16), A.mid.clone().add(V(0, 0, 1.8))]);
  const f2 = C.fiber([A.mid, V(-10, 7, -2), V(-4, 6, -12), H.centre]);
  const f3 = C.fiber([H.centre, V(-5, 7, -27), V(-9, 9, -34), R.mid.clone().add(V(2.2, 0, 0))]);
  const f5 = C.fiber([H.centre, V(5, 7, -27), V(9, 8, -34), S.mid.clone().add(V(-2.1, 0, 0))]);
  const f6 = C.fiber([H.centre, V(3, 5, -6), V(5, 3, 14), SPK.clone().add(V(0, .4, 0))], { color: 0x2e8a52 });
  const fibersOthers = others.map(o => C.fiber([H.centre, o.mid.clone().lerp(H.centre, .5).add(V(0, 6, 0)), o.mid], { opacity: .25, r: .04 }));
  const fRBI = [R, S, ...others.slice(0, 6)].map(o => C.fiber([o.top, o.top.clone().lerp(RB, .5).add(V(0, 10, 0)), RB.clone().add(V(0, 5.5, 3))], { color: 0xffd27a, opacity: 0, r: .1 }));
  /* the packet */
  const P = C.packet({ label: '₹15' });
  const conf = [C.packet({ label: '✓' }), C.packet({ label: '✓' })];
  /* IOU slips */
  const iouTex = (txt, sub) => { const c = document.createElement('canvas'); c.width = 512; c.height = 256; const x = c.getContext('2d'); x.fillStyle = '#f6efd9'; x.fillRect(0, 0, 512, 256); x.strokeStyle = '#c99a2e'; x.lineWidth = 10; x.strokeRect(5, 5, 502, 246);
    x.fillStyle = '#1a1206'; x.font = '900 86px "Archivo Black", sans-serif'; x.textAlign = 'center'; x.fillText(txt, 256, 118); x.font = `700 26px ${sub[1]}`; x.fillText(sub[0], 256, 196); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; };
  const iou = new THREE.Sprite(new THREE.SpriteMaterial({ map: iouTex('IOU ₹15', [LANG === 'te' ? 'రవి బ్యాంక్ → చాయ్‌వాలా బ్యాంక్' : "RAVI'S BANK → SELLER'S BANK", LANG === 'te' ? "'WhyTelugu'" : "'Space Mono', monospace"]), transparent: true, depthWrite: false })); iou.scale.set(10, 5, 1); scene.add(iou);
  const genTex = iouTex('IOU', ['₹ · · ·', "'Space Mono', monospace"]);
  /* the two-bank netting example: ₹15 R→S (upper arc), ₹10 S→R (lower arc), then one ₹5 R→S */
  const fA = C.fiber([R.top.clone().add(V(1, 1, 0)), V(0, 22, -38), S.top.clone().add(V(-1, 1, 0))], { color: 0xffb224, opacity: 0, r: .14 });
  const fB = C.fiber([S.mid.clone().add(V(-2.2, 0, 1)), V(0, 4, -36), R.mid.clone().add(V(2.4, 0, 1))], { color: 0x8FC3FF, opacity: 0, r: .14 });
  const tok = (txt, col) => { const c = document.createElement('canvas'); c.width = 256; c.height = 256; const x = c.getContext('2d'); x.fillStyle = col; x.beginPath(); x.arc(128, 128, 116, 0, 6.3); x.fill();
    x.fillStyle = '#10141c'; x.font = '900 92px "Archivo Black", sans-serif'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText(txt, 128, 136); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace;
    const sp = new THREE.Sprite(new THREE.SpriteMaterial({ map: t, transparent: true, depthWrite: false, opacity: 0 })); sp.scale.set(5.2, 5.2, 1); scene.add(sp); return sp; };
  const t15 = tok('₹15', '#FFB224'), t10 = tok('₹10', '#8FC3FF'), t5 = tok('₹5', '#FFB224');
  /* scale: many small payment requests everywhere */
  const allF = [f1, f2, f3, f5, ...fibersOthers];
  const swarm = []; for (let i = 0; i < 90; i++) { const sp = new THREE.Sprite(new THREE.SpriteMaterial({ map: C.glowTex, color: [0xffd27a, 0x8fe3ff, 0x7CE38B][i % 3], transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, opacity: 0 })); sp.scale.setScalar(2.6); scene.add(sp); swarm.push({ sp, f: allF[i % allF.length], ph: C.rnd(), sp_: .25 + C.rnd() * .5, dir: i % 2 }); }
  const slips = []; for (let i = 0; i < 160; i++) { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: genTex, transparent: true, depthWrite: false, opacity: 0 })); s.scale.set(1.6, .8, 1); scene.add(s); const pool = [R, S, A, ...others]; const src = pool[i % pool.length], dst = pool[(i * 7 + 3) % pool.length] === src ? pool[(i + 1) % pool.length] : pool[(i * 7 + 3) % pool.length]; slips.push({ s, src, dst, ph: C.rnd(), d: .3 + C.rnd() * .7 }); }
  /* ---------- timeline (beats) ---------- */
  const T = { end: B.box2, lens: B.L2, lift: B.L2 + 1.6, app: B.appbank + .3, sw: Math.max(B.npci, B.switch) + .2, toR: B.asks - .1, atR: Math.min(B.pinok, B.money) - .35, back: B.takes + .7, toS0: B.L6 - .1, atS: B.adds, rep: B.report, done: B.done };
  /* journey position of the packet (one continuous path) */
  const pathAt = t => {
    if (t < T.lift) return PH.clone().add(V(0, .2 + .9 * win(t, T.lens + .9, T.lift), .2));
    if (t < T.app) return f1.at(lin(t, T.lift, T.app));
    if (t < T.sw) return f2.at(lin(t, T.app, T.sw));
    if (t < T.toR) { const a = (t - T.sw) * 1.3; return H.centre.clone().add(V(Math.cos(a) * 2.2, 2.6 + .3 * Math.sin(a * 2), Math.sin(a) * 2.2)); }
    if (t < T.atR) return f3.at(win(t, T.toR, T.atR));
    if (t < T.back) return R.mid.clone().add(V(2.6, 0, 0));
    if (t < T.toS0) return f3.at(1 - win(t, T.back, T.toS0));
    if (t < T.atS) return f5.at(win(t, T.toS0, T.atS));
    return S.mid.clone().add(V(-2.5, 0, 0));
  };
  /* illustrative 2 s, mapped onto the journey (lens → done) */
  const timerVal = t => t < B.L2 || t > T.end + .6 ? null : 2 * lin(t, B.L2, T.end);
  const TX = { en: { app: "APP'S BANK", sw: 'UPI SWITCH · <b>NPCI</b>', ravi: "RAVI'S BANK", sell: "SELLER'S BANK", ravi2: "RAVI'S BANK", sell2: "SELLER'S BANK", enc: 'ENCRYPTED · <b>VERIFIED BY RAVI\'S BANK</b>', upi: 'UPI ID · <b>chaistall@yourbank</b>', found: "→ <b>SELLER'S BANK</b>",
      pin: 'PIN ✓', bal: 'BALANCE ✓', debit: "RAVI'S ACCOUNT · <b>−₹15</b> · INSTANT", credit: "SELLER'S ACCOUNT · <b>+₹15</b> · INSTANT", ok: 'BOTH BANKS: OK', phone: "RAVI'S PHONE ✓", spk: 'SPEAKER: "RECEIVED ₹15"', cust: 'RAVI → SELLER · <b>DONE ✓</b>', bank: 'BANK → BANK · <b>NOT YET</b>', ex: 'SIMPLIFIED EXAMPLE · HYPOTHETICAL AMOUNTS', many: 'EVERY BANK OWES AND IS OWED', acct: 'SETTLEMENT ACCOUNTS',
      r1: "RAVI'S BANK → SELLER'S BANK", r2: "SELLER'S BANK → RAVI'S BANK", only: 'ONLY THE DIFFERENCE IS SETTLED', ra: "RAVI'S BANK", sa: "SELLER'S BANK",
      st0: 'UPI · NOVEMBER 2026 · NPCI', st1: '24.715 BILLION PAYMENTS', st2: 'ABOUT 824 MILLION A DAY', st3: 'ABOUT 9,535 EVERY SECOND',
      diff: 'TWO DIFFERENT BANKS', owe: "RAVI'S BANK <b>OWES</b> SELLER'S BANK ₹15", sev: 'SEVERAL TIMES A DAY', net: 'NPCI <b>NETS</b> WHAT EACH BANK OWES', rbi: 'RESERVE BANK OF INDIA · <b>SETTLEMENT ACCOUNTS</b>', simp: 'SIMPLIFIED', slow: 'ILLUSTRATIVE · SLOWED DOWN', illus: 'ILLUSTRATIVE TIMING', cut: 'SIMPLIFIED · NOT REAL NETWORK' },
    te: { app: 'యాప్ బ్యాంక్', sw: 'UPI స్విచ్ · <b>NPCI</b>', ravi: 'రవి బ్యాంక్', sell: 'చాయ్‌వాలా బ్యాంక్', ravi2: 'రవి బ్యాంక్', sell2: 'చాయ్‌వాలా బ్యాంక్', enc: 'ఎన్‌క్రిప్ట్ · <b>రవి బ్యాంక్ వెరిఫై</b>', upi: 'UPI ID · <b>chaistall@yourbank</b>', found: '→ <b>చాయ్‌వాలా బ్యాంక్</b>',
      pin: 'PIN ✓', bal: 'బ్యాలెన్స్ ✓', debit: 'రవి అకౌంట్ · <b>−₹15</b> · వెంటనే', credit: 'చాయ్‌వాలా అకౌంట్ · <b>+₹15</b> · వెంటనే', ok: 'రెండు బ్యాంకులూ: ఓకే', phone: 'రవి ఫోన్ ✓', spk: 'స్పీకర్: "₹15 అందాయి"', cust: 'రవి → చాయ్‌వాలా · <b>అయిపోయింది ✓</b>', bank: 'బ్యాంక్ → బ్యాంక్ · <b>ఇంకా లేదు</b>', ex: 'సరళమైన ఉదాహరణ · ఊహాజనిత మొత్తాలు', many: 'ప్రతి బ్యాంక్ బాకీ ఉంటుంది, బాకీ రావాలి కూడా', acct: 'సెటిల్‌మెంట్ అకౌంట్లు',
      r1: 'రవి బ్యాంక్ → చాయ్‌వాలా బ్యాంక్', r2: 'చాయ్‌వాలా బ్యాంక్ → రవి బ్యాంక్', only: 'తేడా మాత్రమే సెటిల్ అవుతుంది', ra: 'రవి బ్యాంక్', sa: 'చాయ్‌వాలా బ్యాంక్',
      st0: 'UPI · నవంబర్ 2026 · NPCI', st1: '2,471.5 కోట్ల పేమెంట్లు', st2: 'రోజుకి దాదాపు 82.4 కోట్లు', st3: 'సెకనుకు దాదాపు 9,535',
      diff: 'రెండు వేర్వేరు బ్యాంకులు', owe: 'రవి బ్యాంక్ <b>బాకీ</b> · ₹15', sev: 'రోజుకి కొన్నిసార్లు', net: 'NPCI ఒక్కో బ్యాంక్ <b>మొత్తం</b> లెక్క', rbi: 'రిజర్వ్ బ్యాంక్ · <b>సెటిల్‌మెంట్ అకౌంట్లు</b>', simp: 'సరళంగా', slow: 'ఉదాహరణ · నెమ్మదిగా', illus: 'ఉదాహరణ టైమింగ్', cut: 'సరళంగా · నిజమైన నెట్‌వర్క్ కాదు' } }[LANG];
  ['app', 'sw', 'ravi', 'sell', 'ravi2', 'sell2', 'enc', 'upi', 'found', 'pin', 'bal', 'ok', 'phone', 'diff', 'owe', 'sev', 'net', 'rbi', 'cust', 'bank', 'many'].forEach(k => O.chip('j_' + k, TX[k], { small: !['sw', 'owe', 'net', 'rbi', 'diff', 'cust', 'bank'].includes(k), accent: ['pin', 'bal', 'phone', 'ok', 'cust'].includes(k) ? '#7CE38B' : k === 'bank' ? '#ff8a6a' : undefined }));
  ['debit', 'credit'].forEach(k => O.chip('j_' + k, TX[k], { accent: k === 'debit' ? '#ff8a6a' : '#7CE38B' }));
  ['simp', 'slow', 'cut', 'ex'].forEach(k => O.chip('j_' + k, TX[k], { small: true, accent: k === 'slow' ? '#8FC3FF' : k === 'ex' ? '#FFB224' : '#666' }));
  const card = `background:rgba(10,11,13,.9);border-radius:28px;box-shadow:0 0 0 3px rgba(255,178,36,.35) inset;color:#F4F1EA;white-space:nowrap`;
  const timer = O.big('j_timer', '', `${card};padding:16px 30px;font-family:'Space Mono',monospace;font-weight:700;font-size:58px;line-height:1.1;text-align:center`);
  const TF = LANG === 'te' ? "'WhyTelugu'" : "'Archivo Black'", tsz = LANG === 'te' ? 1.15 : 1;
  const ledger = O.big('j_ledger', '', `${card};padding:26px 34px;width:900px;box-sizing:border-box;font-family:${TF};color:#F4F1EA`);
  const row = (txt, amt, col, st) => `<div style="display:flex;justify-content:space-between;align-items:center;font-size:${30 * tsz}px;margin:8px 0;opacity:${st ? .38 : 1};${st ? 'text-decoration:line-through;' : ''}"><span>${txt}</span><span style="font-family:'Space Mono',monospace;font-weight:700;font-size:44px;color:${col}">${amt}</span></div>`;
  const acct = O.big('j_acct', '', `${card};padding:24px 34px;width:860px;box-sizing:border-box;font-family:${TF};color:#F4F1EA`);
  const stats = O.big('j_stats', `<div style="font-size:${24 * tsz}px;color:#9a9a9a;letter-spacing:1px">${TX.st0}</div><div style="font-size:${50 * tsz}px;margin-top:10px">${TX.st1}</div><div style="font-size:${34 * tsz}px;color:#FFB224;margin-top:8px">${TX.st2}</div><div style="font-size:${34 * tsz}px;color:#FFB224;margin-top:4px">${TX.st3}</div>`, `${card};padding:28px 38px;width:900px;box-sizing:border-box;font-family:${TF};text-align:center`);
  /* ---------- camera ---------- */
  const cam = new THREE.PerspectiveCamera(42, 1080 / 1920, .05, 900);
  const chase = (back = 4, up = 1.6, side = 1.2) => (t) => { const p = pathAt(t), q = pathAt(t + .25); const d = q.clone().sub(p); if (d.length() < 1e-3) d.set(0, 0, -1); d.normalize(); const sideV = V(-d.z, 0, d.x).normalize(); return [p.clone().sub(d.clone().multiplyScalar(back)).add(V(0, up, 0)).add(sideV.multiplyScalar(side)), p.clone().add(d.multiplyScalar(4))]; };
  const fixed = (pos, look) => () => [pos.clone(), look.clone()];
  /* shots: [t0, fn(t) → [pos, look], fov] — cuts between shots, motion inside */
  const SH = [
    [B.L2, (t) => { const k = win(t, B.L2, T.lift + .4); const q = win(t, T.lift - .3, T.lift + .5); return [PH.clone().add(V(.15 - 1.4 * k, .3 + 2.4 * k, 2.6 + 5.6 * k)).lerp(pathAt(t).add(V(2.5, 2.2, 7.5)), q), PH.clone().add(V(0, .2 + .9 * k, 0)).lerp(pathAt(t), q)]; }, 40],   /* phone → the packet lifts */
    [T.lift + .5, chase(7.5, 2.0, 1.4), 46],                                                         /* ride to the app's bank */
    [T.app - .2, chase(9, 3.2, 2.4), 48],                                                          /* ride to the switch */
    [T.sw - .3, (t) => { const a = .4 + (t - T.sw) * .05; return [H.centre.clone().add(V(Math.sin(a) * 22, 14, Math.cos(a) * 22)), H.centre.clone().add(V(0, -1, -6))]; }, 46],   /* the hub, wide */
    [B.where - .2, (t) => { const a = .2 + (t - B.where) * .06; return [H.centre.clone().add(V(Math.sin(a) * 34, 22, Math.cos(a) * 34)), H.centre.clone().add(V(0, 0, -12))]; }, 48],     /* lookup across all banks */
    [T.toR - .1, chase(9, 3.2, 2.2), 48],                                                            /* to Ravi's bank */
    [T.atR - .1, fixed(R.mid.clone().add(V(11, 3, 9)), R.mid.clone().add(V(1.5, 0, 0))), 42],        /* checks at Ravi's bank */
    [T.back - .1, chase(9, 3.2, -2.2), 48],                                                          /* back via the switch */
    [T.toS0 + .4, chase(9, 3.2, 2.2), 48],                                                           /* to the seller's bank */
    [T.atS - .1, fixed(S.mid.clone().add(V(-10, 3, 9)), S.mid.clone().add(V(-1.5, 0, 0))), 42],
    [T.rep - .2, (t) => { const k = win(t, T.rep, T.done); return [V(18, 46 - 10 * k, 20 + 26 * k), V(0, 2, -24 + 44 * k)]; }, 50],   /* confirmations back to the stall */
    [T.done - .4, (t) => { const k = win(t, T.done - .4, T.end - .3); return [PH.clone().add(V(.7 + .3 * k, .4, 3.4 - .4 * k)), PH.clone().add(V(0, .05, 0))]; }, 38],
    [T.end - .3, fixed(PH.clone().add(V(2.0, 1.0, 3.2)), SPK.clone().add(V(0, .2, 0))), 38],                                          /* toward the stall speaker (lens out) */
    [B.L8, (t) => { const k = win(t, B.L8, B.notyet); return [V(-8 + 8 * k, 24, 46 - 4 * k), V(0, 12, -38)]; }, 40],                                   /* the twist: two banks */
    [B.notyet - .2, (t) => { const k = win(t, B.notyet, B.owes); return [V(10 - 4 * k, 34, 38), V(0, 10, -38)]; }, 40],                           /* bank → bank: not yet */
    [B.owes - .3, (t) => { const k = win(t, B.owes - .3, B.L9); return [V(-4 + 6 * k, 18, 42 - 4 * k), V(0, 15, -38)]; }, 40],                     /* the IOU */
    [B.L9 - .1, (t) => { const k = win(t, B.L9, B.n15 + 1); return [V(-12 + 6 * k, 16, 42), V(0, 13, -38)]; }, 40],                                  /* example */
    [B.n15 + .9, (t) => { const k = win(t, B.n15 + .9, B.n10); return [V(-18 + 8 * k, 28, 38), V(0, 13, -38)]; }, 40],                              /* ₹15 rides over */
    [B.n10 - .2, (t) => { const k = win(t, B.n10, B.nboth); return [V(18 - 8 * k, 12, 40), V(0, 10, -38)]; }, 40],                                    /* ₹10 comes back */
    [B.nboth - .1, (t) => { const k = win(t, B.nboth, B.n5 + 1); return [V(0, 56 - 6 * k, 24 - 4 * k), V(0, 8, -38)]; }, 40],                       /* both / difference, overhead */
    [B.hundreds - .2, (t) => { const k = win(t, B.hundreds, B.several + .4); return [V(0, 46 + 14 * k, 16 + 20 * k), V(0, 0, -28)]; }, 52],                /* hundreds of banks */
    [B.several - .1, (t) => { const a = -.6 + (t - B.several) * .09; return [H.centre.clone().add(V(Math.sin(a) * 40, 26, Math.cos(a) * 40)), H.centre.clone().add(V(0, 2, -4))]; }, 48],
    [B.addup - .1, (t) => { const a = .9 + (t - B.addup) * .07; return [H.centre.clone().add(V(Math.sin(a) * 30, 14, Math.cos(a) * 30)), H.centre.clone().add(V(0, 4, 0))]; }, 48],
    [B.total - .1, (t) => { const k = win(t, B.total, B.rbi); return [V(8 - 4 * k, 24, -10 - 40 * k), V(0, 6, -60 - 40 * k)]; }, 46],                /* net amounts head to the RBI */
    [B.rbi - .3, (t) => { const k = win(t, B.rbi - .3, B.L9e + .5); return [RB.clone().add(V(8 - 6 * k, 9, 50 - 8 * k)), RB.clone().add(V(0, 4, 0))]; }, 42],   /* RBI, lit */
    [B.L10 - .1, (t) => { const a = .3 + (t - B.L10) * .04; return [V(Math.sin(a) * 70, 62, -20 + Math.cos(a) * 70), V(0, 0, -26)]; }, 52],              /* scale */
    [B.seconds - .1, (t) => { const k = win(t, B.seconds, B.next); return [V(-30 + 10 * k, 24 - 4 * k, 34 - 6 * k), V(0, 6, -20)]; }, 48]
  ].sort((a, b) => a[0] - b[0]);
  function shotAt(t) { let i = 0; while (i < SH.length - 1 && t >= SH[i + 1][0]) i++; return SH[i]; }
  function frame(t) {
    const [ , fn, fov] = shotAt(t); const [pos, look] = fn(t); cam.position.copy(pos); cam.lookAt(look); cam.fov = fov; cam.updateProjectionMatrix();
    H.update(t, .4 + .6 * (bump(t, T.sw - .5, T.toR + .5) + bump(t, T.back, T.atS) + bump(t, B.several, B.rbi)));
    /* packet */
    const pk = t < T.lift + .6 ? .4 * win(t, B.L2 + .4, B.L2 + .9) + .6 * win(t, T.lift - .3, T.lift + .6) : t < T.atS + .8 ? 1 : 1 - win(t, T.atS + .8, T.atS + 1.2);
    P.set(pathAt(t), pk, t, cam.position); P.lock(t < T.atR + .2 ? pk : t < T.back ? 1 : 0, t >= B.pinok);
    /* phone: PIN dots, then ✓ at done */
    const dots = t < B.L2 + .4 ? 4 : t < B.L2 + .9 ? 4 - Math.floor((t - B.L2 - .4) / .125) : 0, ok = t >= T.done;
    if (phone.userData.d !== dots || phone.userData.ok !== ok) { drawPhone(Math.max(0, dots), ok); ptex.needsUpdate = true; phone.userData.d = dots; phone.userData.ok = ok; }
    /* glows */
    A.setGlow(bump(t, T.app - .6, T.app + 1.2)); R.setGlow(bump(t, T.atR - .4, T.back + .3) + bump(t, B.L8, B.hundreds) * .7); S.setGlow(bump(t, B.sellerbank - .3, B.L4e) + bump(t, T.atS - .4, T.rep + .4) + bump(t, B.L8, B.hundreds) * .7);
    f1.setGlow(bump(t, T.lift, T.app + .2)); f2.setGlow(bump(t, T.app, T.sw + .3)); f3.setGlow(bump(t, T.toR, T.atR + .3) + bump(t, T.back, T.toS0) + bump(t, T.rep, T.rep + 1.2)); f5.setGlow(bump(t, T.toS0, T.atS + .3) + bump(t, T.rep, T.rep + 1.2)); f6.setGlow(bump(t, T.rep + 1, T.done + .5));
    const lk = bump(t, B.upiid, B.sellerbank + .2); fibersOthers.forEach((f, i) => f.setGlow(lk * (.5 + .5 * Math.sin(t * 8 + i * 1.7) ** 2)));
    others.forEach((o, i) => o.setGlow(lk * .35 * (Math.sin(t * 6 + i) > .6 ? 1 : 0)));
    /* confirmations: from both banks to the hub, then to the phone and the speaker */
    const c1 = lin(t, T.rep, T.rep + 1.3), c2 = lin(t, T.rep + 1.3, T.done);
    conf[0].set(c1 < 1 ? f5.at(1 - c1) : f1.at(1).lerp(PH, 0).clone(), 0, t); conf[1].set(c1 < 1 ? f3.at(1 - c1) : H.centre, 0, t);
    if (t > T.rep && t < T.done + .2) {
      if (c1 < 1) { conf[0].set(f5.at(1 - c1), .8, t, cam.position); conf[1].set(f3.at(1 - c1), .8, t, cam.position); }
      else { conf[0].set(f2.at(1 - c2 * .5).lerp(f1.at(1 - c2), c2 > .5 ? (c2 - .5) * 2 : 0), .8, t, cam.position); conf[1].set(f6.at(c2), .8, t, cam.position); }
    }
    phone.visible = spk.visible = t < T.end + 1;
    spkRing.material.opacity = t > T.done ? .9 * (1 - ((t - T.done) % .6) / .6) : 0; spkRing.scale.setScalar(1 + ((t - T.done) % .6) * 2);
    /* the twist: IOU between the two banks */
    const iK = win(t, B.owes - .5, B.owes + .1) * (1 - win(t, B.L9 - .2, B.L9 + .3));
    iou.material.opacity = iK; iou.scale.set(8, 4, 1); iou.position.copy(R.top.clone().lerp(S.top, .5).add(V(0, 7 + .3 * Math.sin(t * 2), 0)));
    fA.setGlow(win(t, B.owes - .3, B.owes + .3) * (1 - win(t, B.L9 - .2, B.L9)) * .8 + win(t, B.n15 - .1, B.n15 + .4) * (1 - .7 * win(t, B.nboth, B.nboth + .4)) + win(t, B.n5 - .1, B.n5 + .3) * (1 - win(t, B.hundreds, B.hundreds + .4)));
    fB.setGlow(win(t, B.n10 - .1, B.n10 + .4) * (1 - .7 * win(t, B.nboth, B.nboth + .4)) * (1 - win(t, B.n5 - .2, B.n5 + .2)));
    /* example tokens: ₹15 rides R→S, ₹10 rides S→R; at "both" they stall; at "five" one ₹5 rides R→S */
    const u15 = lin(t, B.n15, B.n15 + 2.4), u10 = lin(t, B.n10, B.n10 + 2.2);
    t15.material.opacity = win(t, B.n15 - .1, B.n15 + .2) * (1 - .65 * win(t, B.nboth, B.nboth + .4)) * (1 - win(t, B.ndiff + .2, B.n5));
    t15.position.copy(fA.at(.12 + .5 * sm(u15)).add(V(0, 2.4, 0)));
    t10.material.opacity = win(t, B.n10 - .1, B.n10 + .2) * (1 - .65 * win(t, B.nboth, B.nboth + .4)) * (1 - win(t, B.ndiff + .2, B.n5));
    t10.position.copy(fB.at(.12 + .5 * sm(u10)).add(V(0, -2.2, 0)));
    t5.material.opacity = win(t, B.n5 - .05, B.n5 + .25) * (1 - win(t, B.hundreds - .1, B.hundreds + .3)); t5.position.copy(fA.at(.1 + .8 * win(t, B.n5, B.n5 + 1.8)).add(V(0, 2.4, 0)));
    /* hundreds of banks owing each other → NPCI adds them up → net amounts to the RBI */
    slips.forEach(({ s, src, dst, ph, d }) => {
      const a0 = B.hundreds + ph * 1.2, k1 = ((t - a0) * (.45 + .3 * d)) % 1, live = t > a0 && t < B.addup + ph * .8;
      const k2 = lin(t, B.addup + ph * .8, B.addup + 1.4 + ph * .8), gone = win(t, B.total - .3, B.total + .4);
      let p, op = 0;
      if (live) { p = src.top.clone().lerp(dst.top, sm(k1)); p.y += Math.sin(k1 * Math.PI) * 7 * d; op = Math.min(1, (t - a0) * 3) * (1 - win(k1, .85, 1)) * (win(k1, 0, .12)); }
      else if (t >= B.addup + ph * .8) { p = src.top.clone().lerp(H.centre.clone().add(V(0, 3, 0)), sm(k2)); p.y += Math.sin(k2 * Math.PI) * 6 * d; op = (1 - gone) * Math.min(1, k2 * 6); }
      else p = src.top.clone();
      s.material.opacity = op; s.position.copy(p); });
    fRBI.forEach((f, i) => f.setGlow(win(t, B.total + i * .08, B.total + .5 + i * .08) * (1 - win(t, B.L9e + .3, B.L9e + .8))));
    const lit = win(t, B.total, B.rbi + .2); rbiGlow.intensity = 120 * lit; rbiKey.intensity = 450 * lit; rbiFill.intensity = 350 * lit; stone.emissiveIntensity = .7 + .9 * lit;
    /* scale: payment requests everywhere */
    const sw = win(t, B.L10 - .3, B.L10 + .6);
    swarm.forEach(({ sp, f, ph, sp_, dir }) => { const u = ((t * sp_ + ph) % 1); sp.material.opacity = sw * .9 * Math.sin(u * Math.PI); sp.position.copy(f.at(dir ? u : 1 - u)); });
    others.forEach((o, i) => { if (t > B.L10 - .3) o.setGlow(sw * (.3 + .4 * (Math.sin(t * 5 + i * 1.3) > .4 ? 1 : 0))); });
    if (t > B.L10 - .3) { A.setGlow(sw * .6); R.setGlow(sw * .6); S.setGlow(sw * .6); [f1, f2, f3, f5].forEach(f => f.setGlow(sw * .6)); }
    return cam;
  }
  function labels(t) {
    const pr = v => O.project(cam, v);
    O.show('j_cut', 330, 130, t, B.L2 + 1.6, B.next);
    
    O.show('j_enc', 540, 420, t, B.encrypted - .1, T.lift + .6, { anchor: pr(pathAt(t).add(V(.6, .55, 0))) });
    O.show('j_app', 540, 420, t, B.appbank - .3, T.app + 1.2, { anchor: pr(A.top) });
    O.show('j_sw', 540, 420, t, B.switch - .2, B.L4e, { anchor: pr(H.centre.clone().add(V(0, 4, 0))) });
    O.show('j_upi', 540, 540, t, B.upiid - .1, B.L4e, {});
    O.show('j_found', 540, 650, t, B.sellerbank - .1, B.L4e, { anchor: pr(S.top) });
    O.show('j_ravi', 540, 420, t, B.asks - .1, T.back, { anchor: pr(R.top) });
    O.show('j_pin', 300, 1050, t, B.pinok, T.back);
    O.show('j_bal', 760, 1050, t, B.money, T.back);
    O.show('j_debit', 540, 1160, t, B.takes - .1, T.back + .3);
    O.show('j_sell', 540, 420, t, B.L6 - .1, T.rep, { anchor: pr(S.top) });
    O.show('j_credit', 540, 1160, t, B.adds - .1, T.rep);
    O.show('j_ok', 540, 540, t, B.report - .1, T.done - .5);
    O.show('j_phone', 540, 430, t, B.done - .1, T.end, { anchor: pr(PH.clone().add(V(0, 1, 0))) });
    O.show('j_cust', 540, 420, t, B.L8, B.notyet - .1);
    O.show('j_ravi2', 280, 560, t, B.L8 + .2, B.owes - .3, { anchor: pr(R.top) });
    O.show('j_sell2', 800, 560, t, B.L8 + .4, B.owes - .3, { anchor: pr(S.top) });
    O.show('j_diff', 540, 1060, t, B.different - .1, B.notyet - .1);
    O.show('j_bank', 540, 420, t, B.notyet - .1, B.owes - .3);
    O.show('j_owe', 540, 420, t, B.owes - .2, B.L9 - .2);
    O.show('j_ex', 540, 300, t, B.L9 - .1, B.hundreds - .2);
    /* the ledger, revealed in sync with the narration */
    if (t > B.n15 - .2 && t < B.hundreds) {
      const st = t > B.nboth + .1, dif = t > B.ndiff - .05, five = t > B.n5 - .05;
      let h = row(TX.r1, '₹15', '#FFB224', st) + (t > B.n10 - .1 ? row(TX.r2, '₹10', '#8FC3FF', st) : '');
      if (dif) h += `<div style="border-top:2px solid rgba(255,255,255,.18);margin:14px 0 6px"></div><div style="display:flex;justify-content:space-between;align-items:center;font-size:${30 * tsz}px"><span>${TX.only}</span><span style="font-family:'Space Mono',monospace;font-weight:700;font-size:44px">${five ? '' : '₹15 − ₹10'}</span></div>`;
      if (five) h += `<div style="display:flex;justify-content:space-between;align-items:center;margin-top:6px"><span style="font-size:${30 * tsz}px">${TX.r1}</span><span style="font-family:'Space Mono',monospace;font-weight:700;font-size:72px;color:#FFB224">₹5</span></div>`;
      if (ledger.dataset.h !== h) { ledger.innerHTML = h; ledger.dataset.h = h; }
      O.place('j_ledger', 90, 780, win(t, B.n15 - .2, B.n15 + .1) * (1 - win(t, B.hundreds - .4, B.hundreds)));
    } else O.place('j_ledger', 0, 0, 0);
    O.show('j_many', 540, 420, t, B.hundreds, B.several - .1);
    O.show('j_sev', 540, 420, t, B.several, B.addup + .6);
    O.show('j_net', 540, 540, t, B.addup + .6, B.rbi - .3, { anchor: pr(H.centre.clone().add(V(0, 5, 0))) });
    O.show('j_rbi', 540, 420, t, B.rbi - .2, B.L9e + .2, { anchor: pr(RB.clone().add(V(0, 7, 0))) });
    if (t > B.rbi + .2 && t < B.L9e + .4) {
      const h = `<div style="font-size:${24 * tsz}px;color:#9a9a9a;margin-bottom:8px">${TX.acct} · ${TX.simp}</div>` + row(TX.ra, '−₹5', '#ff8a6a') + row(TX.sa, '+₹5', '#7CE38B');
      if (acct.dataset.h !== h) { acct.innerHTML = h; acct.dataset.h = h; }
      O.place('j_acct', 110, 1080, win(t, B.rbi + .2, B.rbi + .5) * (1 - win(t, B.L9e, B.L9e + .4)));
    } else O.place('j_acct', 0, 0, 0);
    if (t > B.every - .1 && t < B.next + .2) O.place('j_stats', 90, 330, win(t, B.every - .1, B.every + .3) * (1 - win(t, B.next - .2, B.next + .2))); else O.place('j_stats', 0, 0, 0);
    /* timer: from the invitation to the soundbox callback */
    const tv = timerVal(t);
    if (tv === null) { O.place('j_timer', 0, 0, 0); }
    else { timer.innerHTML = `⏱ ${tv.toFixed(2)} s<div style="font-family:${FT};font-size:${LANG === 'te' ? 24 : 20}px;color:#8FC3FF;margin-top:4px">${TX.slow}</div>`;
      O.place('j_timer', 1080 - 60 - timer.offsetWidth, 210, 1); }
  }
  return { scene, frame, labels, idle: () => {}, cam: () => cam, pathAt, T };
}
