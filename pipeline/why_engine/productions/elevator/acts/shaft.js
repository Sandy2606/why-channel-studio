/* Act · shaft: the documentary cutaway of Ravi's ordinary office lift, floor 1 → 7 (18 m), lines 2–10. v2.
   ONE position model drives everything: the car height s(t) comes from a jerk-limited S-curve (engine3d/motion.js);
   the ropes, sheave, encoder, counterweight, speedometer, distance-left counter and levelling gauge are all derived
   from s(t) in the same frame, so speed × time = distance and "distance left 0.000 m" = "0.0 mm" at the stop.
   Time: slowed down for viewing until the deceleration starts; from then to the stop it plays in REAL time.
   Windows: trip (L2 → L8e) · re-level gauge (line 9, over clip B) · montage "counting, checking, correcting"
   (a labelled replay of the trip) · recap (line 10 ending). */
import { elevatorRig } from '../../../engine3d/elevator.js';
import { person } from '../../../engine3d/people.js';
import { sCurve, warp } from '../../../engine3d/motion.js';
import { motionPanel, levelGauge } from '../../../engine3d/panels.js';
import { RoomEnvironment } from '../../../engine3d/vendor/addons/RoomEnvironment.js';

export function buildShaft(THREE, renderer, B, O, LANG, ui) {
  const scene = new THREE.Scene(); scene.background = new THREE.Color(0x0c0e12); scene.fog = new THREE.Fog(0x0c0e12, 30, 90);
  const pm = new THREE.PMREMGenerator(renderer); scene.environment = pm.fromScene(new RoomEnvironment(), .04).texture; scene.environmentIntensity = .55;
  scene.add(new THREE.HemisphereLight(0xb8c6dc, 0x1a1712, .5));
  const key = new THREE.DirectionalLight(0xfff1de, 1.7); key.position.set(9, 34, 14); scene.add(key); scene.add(key.target);
  renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  key.castShadow = true; key.shadow.mapSize.set(2048, 2048); Object.assign(key.shadow.camera, { left: -4, right: 4, top: 4, bottom: -4, near: .5, far: 40 }); key.shadow.bias = -.0004; key.shadow.normalBias = .02;
  const rim = new THREE.DirectionalLight(0x8fb4ff, .7); rim.position.set(-8, 10, -12); scene.add(rim);
  for (let y = 1.5; y < 26; y += 4.5) { const l = new THREE.PointLight(0xffe2bc, 3.2, 7, 1.6); l.position.set(-.9, y, -.6); scene.add(l); }
  const ravi = person(THREE, { top: 0x86AEDB, bottom: 0x2E3036, bag: 0x1E2A44, lanyard: true, hair: 0x15110E, skin: 0xA8714C });
  const woman = person(THREE, { height: 1.62, top: 0xB8455E, bottom: 0x2B2B33, kurta: true, bun: true, hair: 0x120E0C, skin: 0x9C6A48, handbag: 0x6B4A2E });
  const col1 = person(THREE, { top: 0xE8E4DA, bottom: 0x23252B, hair: 0x18120E, skin: 0x8E5E40 }), col2 = person(THREE, { height: 1.66, top: 0x5A6B4E, bottom: 0x2A2A30, hair: 0x100C0A, skin: 0xB07A55, bun: true });
  const R = elevatorRig(THREE, scene, { passengers: [{ obj: ravi, at: [-.28, .28], rot: .25 }, { obj: col1, at: [-.35, -.1], rot: 0 }, { obj: col2, at: [.3, 0], rot: -.1 }],
    landing: { 4: [{ obj: woman, at: [.62, 1.0 + .75], rot: Math.PI }] } });
  const D = R.dims, FY = R.floorY, V = (x, y, z) => new THREE.Vector3(x, y, z);
  const sm = x => x <= 0 ? 0 : x >= 1 ? 1 : x * x * (3 - 2 * x), win = (t, a, b) => sm((t - a) / (b - a)), bump = (t, a, b, f = .3) => win(t, a - f, a) * (1 - win(t, b, b + f));
  /* ---------- the one position model ---------- */
  const P = sCurve({ dist: 18, vmax: 1.6, amax: .8, jerk: 1.0 });                 /* typical office-lift values, illustrative */
  const t0 = B.L2 - 2.5;                                                           /* the doors close in the footage; the car starts */
  const STOP = B.brake - .15, DS = STOP - (P.T - P.decelStartT);                    /* real time from the start of braking */
  const tw = warp([[t0, 0], [B.correct, P.tauAtS(6)], [B.up, P.tauAtS(9)], [DS - 1.5, P.decelStartT - 1.5], [DS, P.decelStartT]]);
  const tau = t => t >= DS ? Math.min(P.T, P.decelStartT + (t - DS)) : Math.max(0, tw(t));
  const M0 = B.counting - .1, M1 = B.button - .1, M3 = (M1 - M0) / 3;               /* montage thirds */
  const REC = B.calc - .1;
  /* re-level: two people step in, ropes stretch (−6 mm, illustrative), the drive lifts the car back to level */
  /* timed to clip B (same rule as the edit): Ravi steps out (clip 0–4 s, ×1.6 if the gap is short), the first colleague steps in at clip 4.6 s */
  const RB1 = (M0 - B.L8e) < 10 ? 1.6 : 1.0, DIP = B.L8e + 4 / RB1 + .6, LIFT = DIP + 1.1;
  const relevelMm = t => t < B.L9 - .3 ? 0 : -6 * win(t, DIP, DIP + .7) * (1 - win(t, LIFT, LIFT + 1.0));
  function carState(t) {
    if (t >= M0 && t < M1) {                                                       /* montage: labelled replay */
      const i = Math.min(2, Math.floor((t - M0) / M3)), f = (t - M0 - i * M3) / M3;
      const fr = [[.1, .45], [.25, .4], [.93, 1]][i]; const r = P.at(P.T * (fr[0] + (fr[1] - fr[0]) * f)); return { s: r.s, v: r.v, replay: 1, seg: i };
    }
    if (t >= M1) return { s: 18, v: 0 };
    if (t >= B.L9 - .3) return { s: 18 + relevelMm(t) / 1000, v: 0 };
    const r = P.at(tau(t)); return { s: r.s, v: r.v };
  }
  const curve = []; for (let i = 0; i <= 100; i++) { const r = P.at(P.T * i / 100); curve.push([18 - r.s, r.v]); }
  const TX = {
    en: { cut: 'CUTAWAY · SIMPLIFIED', slow: 'SLOWED DOWN', real: 'REAL SPEED', replay: 'REPLAY', req: 'REQUEST → <b>CONTROLLER</b>', call7: 'CALL: FLOOR <b>7</b> ▲', motor: 'MOTOR', sheave: 'WHEEL', ropes: 'STEEL ROPES',
      cw: 'COUNTERWEIGHT · <b>HELPS BALANCE</b>', enc: 'ENCODER · <b>COUNTS TURNS</b>', drift: 'ROPES STRETCH · <b>COUNT DRIFTS</b>', mag: 'MAGNET · <b>CHECKPOINT</b>', fixed: 'POSITION CORRECTED ✓',
      brake: 'BRAKE <b>HOLDS</b>', motorSlow: 'MOTOR <b>SLOWS SMOOTHLY</b>', arrive: 'FLOOR <b>7</b> · DOORS OPEN', gone: 'TRAVELLED', count: 'ENCODER COUNT', actual: 'ACTUAL', exag: 'DRIFT EXAGGERATED',
      calls: 'CALLS', c7: '▲ 7 · RAVI · <b>SERVING NOW</b>', c4: '▼ 4 · <b>WAITS FOR THE WAY BACK</b>', passing: 'GOING UP ▲ · PASSES FLOOR 4',
      m: ['COUNTING', 'CHECKING', 'CORRECTING'], recap: 'FLOOR 1 → 7 · 18 M · <b>LEVEL ✓</b>',
      panel: { speed: 'SPEED', left: 'DISTANCE TO FLOOR 7', plan: 'SPEED PLAN', note: 'SIMPLIFIED' },
      gauge: { title: 'LEVELLING · MAGNIFIED', car: 'CAR FLOOR', floor: 'FLOOR 7', ok: 'LEVEL', band: '± 1 CM', oor: 'OUT OF RANGE' }, gauge2: { title: 'RE-LEVELLING', car: 'CAR FLOOR', floor: 'FLOOR 7', ok: 'LEVEL AGAIN', band: '± 1 CM', oor: 'OUT OF RANGE' }, note: 'ILLUSTRATIVE · SCALE EXAGGERATED' },
    te: { cut: 'లోపలి చిత్రం · సరళంగా', slow: 'నెమ్మదిగా చూపిస్తున్నాం', real: 'నిజ వేగం', replay: 'రీప్లే', req: 'రిక్వెస్ట్ → <b>కంట్రోలర్</b>', call7: 'కాల్: <b>7వ</b> అంతస్తు ▲', motor: 'మోటార్', sheave: 'చక్రం', ropes: 'ఉక్కు తాళ్లు',
      cw: 'కౌంటర్‌వెయిట్ · <b>బ్యాలెన్స్‌కి సాయం</b>', enc: 'ఎన్‌కోడర్ · <b>తిరుగుళ్ల లెక్క</b>', drift: 'తాళ్లు సాగుతాయి · <b>లెక్క తప్పుతుంది</b>', mag: 'మ్యాగ్నెట్ · <b>చెక్‌పాయింట్</b>', fixed: 'స్థానం సరిచేసింది ✓',
      brake: 'బ్రేక్ <b>పట్టుకుంది</b>', motorSlow: 'మోటార్ <b>నెమ్మదిస్తోంది</b>', arrive: '<b>7వ</b> అంతస్తు చేరింది', gone: 'వెళ్లిన దూరం', count: 'ఎన్‌కోడర్ లెక్క', actual: 'నిజ స్థానం', exag: 'తేడా పెద్దగా చూపించాం',
      calls: 'కాల్స్', c7: '▲ 7 · రవి · <b>ఇప్పుడు</b>', c4: '▼ 4 · <b>తిరిగొచ్చేదాకా ఆగాలి</b>', passing: 'పైకి ▲ · 4వ అంతస్తు దాటుతోంది',
      m: ['లెక్కిస్తోంది', 'సరిచూస్తోంది', 'సరిచేస్తోంది'], recap: '1 → 7వ అంతస్తు · 18 మీ · <b>సమానం ✓</b>',
      panel: { speed: 'వేగం', left: '7వ అంతస్తుకి దూరం', plan: 'వేగ ప్రణాళిక', note: 'సరళంగా' },
      gauge: { title: 'లెవలింగ్ · పెద్దగా', car: 'లిఫ్ట్ నేల', floor: '7వ అంతస్తు', ok: 'సమానం', band: '± 1 సెం.మీ', oor: 'పరిధి బయట' }, gauge2: { title: 'రీ-లెవలింగ్', car: 'లిఫ్ట్ నేల', floor: '7వ అంతస్తు', ok: 'మళ్లీ సమానం', band: '± 1 సెం.మీ', oor: 'పరిధి బయట' }, note: 'ఉదాహరణ · స్కేల్ పెద్దగా' }
  }[LANG];
  ['cut', 'slow', 'real', 'replay'].forEach(k => O.chip('sh_' + k, TX[k], { small: true, accent: k === 'real' ? '#7CE38B' : k === 'replay' ? '#8FC3FF' : undefined }));
  ['req', 'call7', 'motor', 'sheave', 'ropes', 'cw', 'enc', 'drift', 'mag', 'fixed', 'brake', 'motorSlow', 'arrive', 'passing', 'recap'].forEach(k => O.chip('sh_' + k, TX[k], { small: ['req', 'call7', 'fixed', 'passing'].includes(k) }));
  TX.m.forEach((m, i) => O.chip('sh_m' + i, m));
  const FT = LANG === 'te' ? "'WhyTelugu'" : "'Archivo Black'", card = `background:rgba(10,11,13,.9);border-radius:28px;box-shadow:0 0 0 3px rgba(255,178,36,.35) inset;color:#F4F1EA;white-space:nowrap`;
  const dist = O.big('sh_dist', '', `font-family:'Space Mono',monospace;font-weight:700;${card};padding:18px 34px;font-size:54px`);
  const drift = O.big('sh_count', '', `${card};padding:22px 34px;font-family:'Space Mono',monospace;font-weight:700;font-size:44px;line-height:1.35`);
  const calls = O.big('sh_calls', '', `${card};padding:24px 36px;font-family:${FT};font-size:${LANG === 'te' ? 40 : 36}px;line-height:1.55`);
  const panel = motionPanel(ui, { lang: LANG, x: 60, y: 190, w: 960, h: 430, total: 18, vmax: 1.6, curve, labels: TX.panel });
  const gauge = levelGauge(ui, { lang: LANG, x: 60, y: 640, w: 960, h: 330, labels: TX.gauge, note: TX.note, range: 50 });
  const gauge2 = levelGauge(ui, { lang: LANG, x: 60, y: 640, w: 960, h: 330, labels: TX.gauge2, note: TX.note, range: 50 });
  const cam = new THREE.PerspectiveCamera(40, 1080 / 1920, .02, 400);
  const carY = () => R.car.position.y, cwY = () => R.cw.position.y;
  const C = (x, y, z) => () => V(x, carY() + y, z), A = (x, y, z) => () => V(x, y, z), W = (x, y, z) => () => V(x, cwY() + y, z);
  const MR = D.MR, SHY = D.SHY, SHZ = R.points.sheave.z, F7 = FY(7), F4 = FY(4);
  const reqA = Math.min(B.request, B.computer) - .3, reqB = Math.max(B.request, B.computer) + .35;
  const MAC = [A(1.25, F7 + .03, .98), A(.3, F7 + .03, .98), 20];               /* macro, side-on along the door gap: car sill vs landing sill */               /* macro: car sill against the landing sill */
  const K = [
    [B.L2, C(2.6, 1.6, 1.3), C(-.3, 1.25, .25), 42],                                 /* = footage at the lens: Ravi */
    [B.L2 + 1.7, C(4.0, 2.0, 2.0), C(-.1, 1.25, .2), 40],
    [reqA, C(6.2, 2.6, 3.0), C(0, 1.6, 0), 38],
    [reqB, A(6.6, MR + 1.4, 3.6), A(.9, MR + 1.1, -.8), 40],
    [B.motor + .2, A(3.6, MR + 1.7, 2.7), A(.35, SHY - .05, SHZ), 36],
    [B.ropes - .2, A(3.0, MR + .2, 2.6), A(0, MR - 2.6, -.35), 38],
    [B.cw + .4, W(2.6, 1.9, 1.7), W(-.1, 1.1, -.95), 38],
    [B.L4 - .4, C(3.4, 1.8, 2.0), C(0, 1.4, 0), 40],
    [B.encoder - .1, A(1.95, SHY + .35, 1.0), A(.95, SHY + .02, SHZ), 32, 1],
    [B.turns - .3, A(2.6, SHY + .7, 1.9), A(.6, SHY, SHZ), 36],
    [B.far - .4, C(4.6, 1.4, 2.6), C(0, 1.3, .2), 40, 1],
    [B.stretch - .2, C(3.0, 3.6, 2.4), C(0, 3.6, 0), 40],
    [B.magnets - .1, C(2.1, 2.9, 1.7), C(.9, 2.6, .6), 34],
    [B.correct + .6, C(2.4, 2.8, 2.0), C(.9, 2.4, .6), 36],
    [B.L6, A(4.6, F4 + 1.7, 5.4), A(.1, F4 + 1.1, 1.4), 40, 1],                     /* floor 4: the woman */
    [B.down - .5, A(1.75, F4 + 1.35, 3.1), A(.75, F4 + 1.1, 1.25), 34],             /* her hand on ▼ */
    [B.up - .8, A(3.9, F4 + 1.3, 2.3), A(0, F4 + 1.3, .5), 40, 1],                   /* Ravi's car passes floor 4, going up */
    [B.up + 1.3, A(3.9, F4 + 1.7, 2.3), A(0, F4 + 1.7, .5), 40],
    [B.wait - .3, A(2.8, F4 + 1.5, 4.6), A(.5, F4 + 1.2, 1.6), 38, 1],               /* she waits */
    [B.L7, C(4.4, 1.6, 1.8), C(0, 1.0, .45), 42, 1],                                 /* wide: approaching floor 7 */
    [DS - 1.6, A(4.6, F7 + 1.0, 1.8), A(0, F7 + .55, .45), 42],
    [DS - .1, A(2.6, SHY + .6, 2.2), A(.4, SHY, SHZ), 36, 1],                        /* motor slowing smoothly */
    [STOP - 1.7, A(2.3, SHY + .5, 1.9), A(.4, SHY, SHZ), 34],
    [STOP - 1.6, ...MAC, 1],                                                          /* magnified: the last millimetres */
    [STOP + .1, A(1.18, F7 + .03, .98), MAC[1], 19],
    [B.brake - .05, A(-2.55, SHY + .3, SHZ + 1.1), A(-.48, SHY + .45, SHZ), 36, 1], /* the brake secures the car */
    [B.L8e - 1.25, A(-2.4, SHY + .3, SHZ + 1.0), A(-.48, SHY + .45, SHZ), 36],
    [B.L8e - 1.2, A(.15, F7 + 1.55, 4.3), A(0, F7 + 1.3, 0), 42, 1],                 /* doors open on Ravi: lens out to clip B */
    [B.L8e, A(.15, F7 + 1.5, 4.0), A(0, F7 + 1.3, 0), 42],
    [B.L8e + .6, ...MAC, 1],                                                         /* (re-level gauge window, after the lens) */
    [B.L9e + .3, ...MAC],
    [M0, A(1.95, SHY + .35, 1.0), A(.95, SHY + .02, SHZ), 32, 1],                   /* montage 1: counting */
    [M0 + M3 - .01, A(1.8, SHY + .3, .9), A(.95, SHY + .02, SHZ), 30],
    [M0 + M3, C(2.1, 2.9, 1.7), C(.9, 2.6, .6), 34, 1],                              /* montage 2: checking */
    [M0 + 2 * M3 - .01, C(2.0, 2.85, 1.6), C(.9, 2.6, .6), 33],
    [M0 + 2 * M3, ...MAC, 1],                                                        /* montage 3: correcting */
    [M1, A(1.18, F7 + .03, .98), MAC[1], 19],
    [REC, A(12, F7 + 3, 1.5), A(0, F7 + 2.4, -.3), 45, 1],                          /* recap: the whole machine */
    [REC + 12, A(10.5, F7 + 2.6, 4.0), A(0, F7 + 2.2, -.3), 44]
  ].sort((a, b) => a[0] - b[0]);
  let tgt = V(0, 0, 0);
  function camAt(t) {
    let i = 0; while (i < K.length - 2 && t > K[i + 1][0]) i++;
    const [ta, pa, aa, fa] = K[i], [tb, pb, ab, fb, cut] = K[i + 1];
    const k = cut ? (t >= tb ? 1 : 0) : sm((t - ta) / (tb - ta));
    cam.position.copy(pa().lerp(pb(), k)); tgt = aa().lerp(ab(), k); cam.lookAt(tgt); cam.fov = fa + (fb - fa) * k; cam.updateProjectionMatrix();
    key.target.position.copy(tgt); key.position.copy(tgt).add(V(5, 9, 6)); key.target.updateMatrixWorld();
  }
  const st = { focus: {}, calls: { car: [], down: [], up: [] }, doors: {}, cut: 1 };
  const SHR = Math.abs(.1 - (-.95)) / 2;
  function frame(t) {
    const cs = carState(t), y = cs.s;
    st.carY = y; st.sheaveAngle = y / SHR;
    const moving = cs.replay || (t > t0 - .3 && t < STOP + .05);
    st.brake = moving ? 0 : t < t0 ? 1 : win(t, B.brake - .1, B.brake + .2);
    st.signal = t < reqA ? 0 : t > reqB ? 1 : (t - reqA) / (reqB - reqA);
    st.calls.car = t > reqB - .1 && t < STOP + .3 ? [7] : [];
    st.calls.down = t > B.down && t < B.L9 ? [4] : [];
    let near = 0, nf = 0; for (let n = 1; n <= 8; n++) { const d = Math.abs(y - FY(n)); const g = Math.max(0, 1 - d / .18); if (g > near) { near = g; nf = n; } }
    st.sensor = near * (t > B.L4 ? 1 : .4); st.magnetLit = nf;
    st.encoderPulse = (Math.sin(st.sheaveAngle * 40) > .4 ? 1 : .15) * (bump(t, B.encoder - .2, B.far + .5) + (cs.seg === 0 ? 1 : 0)) * (cs.v > .02 ? 1 : 0);
    st.focus = { motor: bump(t, B.motor, B.wheel - .1) + bump(t, DS - .1, STOP - 1.6), sheave: bump(t, B.wheel, B.ropes - .1), ropes: bump(t, B.ropes, B.cw - .1) + bump(t, B.stretch, B.drift + .8),
      cw: bump(t, B.cw, B.L3e), encoder: bump(t, B.encoder, B.far + 1) + (cs.seg === 0 ? 1 : 0), tape: bump(t, B.magnets, B.correct + .8) + (cs.seg === 1 ? 1 : 0), sensor: bump(t, B.magnets, B.correct + .8) + (cs.seg === 1 ? 1 : 0), brake: bump(t, B.brake - .1, B.L8e - 1.3) };
    const open = win(t, B.L8e - 1.15, B.L8e - .25) * (1 - win(t, M0 - 1.2, M0 - .2)); st.doors = { 7: open }; st.carDoor = open;
    R.update(t, st);
    const raviIn = t < B.L8e + .6, colIn = t >= B.L8e + .6 && !(t >= M0 && t < M1);
    ravi.group.visible = raviIn || (t >= M0 && t < M1); col1.group.visible = col2.group.visible = colIn;
    const mech = bump(t, reqB, B.L4 - .4, .2) + bump(t, B.stretch - .2, B.correct + 1, .2) + (t >= M0 && t < M1 ? 1 : 0) + (t >= REC ? .6 : 0);
    ravi.update(t, { breathe: 1, look: t > B.L7 && t < STOP ? [0, -.12] : [.12 * Math.sin(t * .3), -.04], arm: 0, sway: .3, ghost: Math.min(1, mech) * .85 });
    col1.update(t + 1, { breathe: 1, look: [.2, 0], ghost: t >= REC ? .5 : 0 }); col2.update(t + 2, { breathe: 1, look: [-.2, 0], ghost: t >= REC ? .5 : 0 });
    woman.update(t, { breathe: 1, arm: bump(t, B.down - .35, B.down + .8, .25), look: [t > B.up - .5 && t < B.wait ? -.5 : 0, t > B.wait ? -.25 : 0] });
    camAt(t);
    return cam;
  }
  function labels(t) {
    const pr = v => O.project(cam, v), cs = carState(t);
    const tripOn = t < B.L8e - 1.2;
    O.show('sh_cut', 300, 120, t, B.L2 + 1.0, B.L8e - 1.25);
    O.show('sh_slow', 790, 120, t, B.L2 + 1.0, DS); O.show('sh_real', 820, 120, t, DS, STOP + .3);
    O.show('sh_replay', 820, 120, t, M0, M1);
    const ctl = pr(R.points.controller), btn = pr(R.points.btn());
    O.show('sh_req', 540, 360, t, reqA + .1, reqB + .2, { anchor: t < reqA + (reqB - reqA) * .5 ? btn : ctl });
    O.show('sh_call7', 540, 470, t, reqB - .1, B.L3 + .6, { anchor: ctl });
    const mo = pr(R.points.motor), sh = pr(R.points.sheave), ro = pr(R.points.ropes()), cw = pr(R.points.cw()), en = pr(R.points.encoder), se = pr(R.points.sensor()), br = pr(R.points.brake);
    O.show('sh_motor', mo[0] + 40, mo[1] - 360, t, B.motor, B.wheel + .7, { anchor: mo });
    O.show('sh_sheave', sh[0] - 60, sh[1] + 330, t, B.wheel, B.ropes, { anchor: sh });
    O.show('sh_ropes', 540, 300, t, B.ropes, B.cw, { anchor: ro });
    O.show('sh_cw', 540, 300, t, B.cw, B.L3e, { anchor: cw });
    O.show('sh_enc', 540, 300, t, B.encoder, B.turns - .3, { anchor: en });
    dist.innerHTML = `<span style="font-family:${FT};font-size:${LANG === 'te' ? 34 : 30}px;color:#FFB224;margin-right:22px">${TX.gone}</span>${cs.s.toFixed(2)} m`;
    O.place('sh_dist', 540 - dist.offsetWidth / 2, 1120, bump(t, B.turns - .2, B.L4e, .3));
    O.show('sh_drift', 540, 300, t, B.stretch, B.magnets - .1, { anchor: ro });
    /* exaggerated drift: the count falls behind the true position until the magnet checkpoint resets it */
    const corrected = t >= B.correct, cnt = corrected ? cs.s : cs.s * (1 - .03 * win(t, B.stretch, B.drift + .8)), err = cnt - cs.s;
    drift.innerHTML = `<div><span style="font-family:${FT};font-size:${LANG === 'te' ? 30 : 26}px;color:#FFB224;display:inline-block;width:${LANG === 'te' ? 330 : 300}px">${TX.count}</span>${cnt.toFixed(2)} m</div><div><span style="font-family:${FT};font-size:${LANG === 'te' ? 30 : 26}px;color:#8FC3FF;display:inline-block;width:${LANG === 'te' ? 330 : 300}px">${TX.actual}</span>${cs.s.toFixed(2)} m</div><div style="font-size:30px;color:${corrected ? '#7CE38B' : '#ff8a6a'}">${corrected ? '✓ 0.00 m' : 'Δ ' + err.toFixed(2) + ' m'}<span style="font-family:${FT};font-size:20px;color:#8b8b8b;margin-left:24px">${TX.exag}</span></div>`;
    O.place('sh_count', 540 - drift.offsetWidth / 2, 1000, bump(t, B.drift - .2, B.correct + 1.2, .3));
    O.show('sh_mag', se[0] - 80, se[1] - 330, t, B.magnets, B.correct, { anchor: se });
    O.show('sh_fixed', 540, 360, t, B.correct, B.L5e + .1, { anchor: se });
    const cr = pr(R.points.car());
    calls.innerHTML = `<div style="color:#FFB224;font-size:.8em;margin-bottom:6px">${TX.calls}</div><div>${TX.c7}</div><div style="opacity:${t > B.down ? 1 : .25}">${TX.c4}</div>`;
    O.place('sh_calls', 540 - calls.offsetWidth / 2, 180, bump(t, B.down - .1, B.L6e, .3));
    O.show('sh_passing', 540, 1180, t, B.up - .6, B.wait - .35, { anchor: cr });
    O.show('sh_motorSlow', 540, 1120, t, DS, STOP - 1.65, { anchor: mo });
    O.show('sh_brake', 540, 1120, t, B.brake, B.L8e - 1.25, { anchor: br });
    O.show('sh_arrive', 540, 300, t, B.L8e - 1.0, B.L8e + .3);
    TX.m.forEach((m, i) => O.show('sh_m' + i, 540, 1180, t, M0 + i * M3 + .05, M0 + (i + 1) * M3 - .05));
    O.show('sh_recap', 540, 1150, t, REC + .4, REC + 30);
    panel.set({ show: bump(t, B.L7 + .2, B.L8e - 1.3, .35) + (t >= REC ? win(t, REC + .2, REC + .6) : 0), v: tripOn ? cs.v : 0, left: tripOn ? 18 - cs.s : 0 });
    const mm = (cs.s - 18) * 1000;
    gauge.set({ show: bump(t, STOP - 1.6, B.L8e - 1.3, .25) + (cs.seg === 2 ? 1 : 0), mm, ok: cs.seg === 2 ? win(t, M1 - .5, M1 - .3) : win(t, STOP, STOP + .25) });
    gauge2.set({ show: bump(t, Math.max(B.L9 - .2, B.L8e + .6), B.L9e + .2, .25), mm: relevelMm(t), ok: win(t, LIFT + 1.0, LIFT + 1.2) });
  }
  return { scene, frame, labels, idle: () => { panel.set({ show: 0 }); gauge.set({ show: 0 }); gauge2.set({ show: 0 }); }, cam: () => cam, rig: R, P, carState, STOP, DS };
}
