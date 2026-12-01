/* Act · shaft: the documentary cutaway of Ravi's ordinary office lift, floor 1 → 7 (18 m), lines 2–8.
   One continuous trip on a jerk-limited S-curve (engine3d/motion.js) played through a time warp so the narration fits;
   the ropes, sheave, encoder, counterweight and car all move from the same car height every frame.
   Slowed down for viewing until the final approach; from the start of braking to the stop it plays in real time. */
import { elevatorRig } from '../../../engine3d/elevator.js';
import { person } from '../../../engine3d/people.js';
import { sCurve, warp } from '../../../engine3d/motion.js';
import { motionPanel, levelGauge } from '../../../engine3d/panels.js';
import { RoomEnvironment } from '../../../engine3d/vendor/addons/RoomEnvironment.js';

export function buildShaft(THREE, renderer, B, O, LANG, ui) {
  const scene = new THREE.Scene(); scene.background = new THREE.Color(0x0c0e12); scene.fog = new THREE.Fog(0x0c0e12, 30, 90);
  const pm = new THREE.PMREMGenerator(renderer); scene.environment = pm.fromScene(new RoomEnvironment(), .04).texture; scene.environmentIntensity = .55;
  scene.add(new THREE.HemisphereLight(0xb8c6dc, 0x1a1712, .55));
  const key = new THREE.DirectionalLight(0xfff1de, 1.5); key.position.set(9, 34, 14); scene.add(key);
  const rim = new THREE.DirectionalLight(0x8fb4ff, .7); rim.position.set(-8, 10, -12); scene.add(rim);
  for (let y = 1.5; y < 26; y += 4.5) { const l = new THREE.PointLight(0xffe2bc, 3.2, 7, 1.6); l.position.set(-.9, y, -.6); scene.add(l); }
  const ravi = person(THREE, { top: 0x86AEDB, bottom: 0x2E3036, bag: 0x1E2A44, lanyard: true, hair: 0x15110E, skin: 0xA8714C, seed: 2 });
  const woman = person(THREE, { height: 1.62, top: 0xB8455E, bottom: 0x2B2B33, kurta: true, bun: true, hair: 0x120E0C, skin: 0x9C6A48, handbag: 0x6B4A2E, seed: 5 });
  const R = elevatorRig(THREE, scene, { passengers: [{ obj: ravi, at: [-.28, .28], rot: .25 }], landing: { 4: [{ obj: woman, at: [.62, 1.0 + .75], rot: Math.PI }] } });
  const D = R.dims, FY = R.floorY;
  /* the trip: 18 m, 1.6 m/s, 0.8 m/s², jerk 1 m/s³ (typical office lift values, illustrative) */
  const P = sCurve({ dist: 18, vmax: 1.6, amax: .8, jerk: 1.0 });
  const t0 = B.L2 - 2.5;                                   /* the doors close in the footage; the car starts */
  const reqA = Math.min(B.request, B.computer) - .3, reqB = Math.max(B.request, B.computer) + .35;
  const tw = warp([[t0, 0], [B.correct, P.tauAtS(6)], [B.down, P.tauAtS(9)], [B.slows - .3, P.decelStartT], [B.brake, P.T]]);
  const trip = t => P.at(tw(t));
  const curve = []; for (let i = 0; i <= 100; i++) { const r = P.at(P.T * i / 100); curve.push([18 - r.s, r.v]); }
  const sm = x => x <= 0 ? 0 : x >= 1 ? 1 : x * x * (3 - 2 * x), win = (t, a, b) => sm((t - a) / (b - a)), bump = (t, a, b, f = .3) => win(t, a - f, a) * (1 - win(t, b, b + f));
  const V = (x, y, z) => new THREE.Vector3(x, y, z);
  const TX = {
    en: { cut: 'CUTAWAY · SIMPLIFIED', slow: 'SLOWED DOWN', real: 'REAL SPEED', req: 'REQUEST → <b>CONTROLLER</b>', call7: 'CALL: FLOOR <b>7</b> ▲', motor: 'MOTOR', sheave: 'WHEEL', ropes: 'STEEL ROPES',
      cw: 'COUNTERWEIGHT · <b>HELPS BALANCE</b>', enc: 'ENCODER · <b>COUNTS TURNS</b>', drift: 'ROPES STRETCH · <b>COUNT DRIFTS</b>', mag: 'MAGNET · <b>CHECKPOINT</b>', fixed: 'POSITION CORRECTED ✓',
      call4: 'FLOOR <b>4</b> ▼ · WAITS', up: 'RAVI GOING UP ▲', brake: 'BRAKE <b>HOLDS</b>', gone: 'TRAVELLED', panel: { speed: 'SPEED', left: 'DISTANCE LEFT', plan: 'SPEED PLAN', note: 'SIMPLIFIED' }, gauge: { title: 'LEVELLING', car: 'CAR FLOOR', floor: 'FLOOR 7', ok: 'LEVEL', band: '± 1 CM' } },
    te: { cut: 'లోపలి చిత్రం · సరళంగా', slow: 'నెమ్మదిగా చూపిస్తున్నాం', real: 'నిజ వేగం', req: 'రిక్వెస్ట్ → <b>కంట్రోలర్</b>', call7: 'కాల్: <b>7వ</b> అంతస్తు ▲', motor: 'మోటార్', sheave: 'చక్రం', ropes: 'ఉక్కు తాళ్లు',
      cw: 'కౌంటర్‌వెయిట్ · <b>బ్యాలెన్స్‌కి సాయం</b>', enc: 'ఎన్‌కోడర్ · <b>తిరుగుళ్ల లెక్క</b>', drift: 'తాళ్లు సాగుతాయి · <b>లెక్క తప్పుతుంది</b>', mag: 'మ్యాగ్నెట్ · <b>చెక్‌పాయింట్</b>', fixed: 'స్థానం సరిచేసింది ✓',
      call4: '<b>4వ</b> అంతస్తు ▼ · ఆగాలి', up: 'రవి పైకి వెళ్తున్నాడు ▲', brake: 'బ్రేక్ <b>పట్టుకుంది</b>', gone: 'వెళ్లిన దూరం', panel: { speed: 'వేగం', left: 'మిగిలిన దూరం', plan: 'వేగ ప్రణాళిక', note: 'సరళంగా' }, gauge: { title: 'లెవలింగ్', car: 'లిఫ్ట్ నేల', floor: '7వ అంతస్తు', ok: 'సమానం', band: '± 1 సెం.మీ' } }
  }[LANG];
  ['cut', 'slow', 'real'].forEach(k => O.chip('sh_' + k, TX[k], { small: true, accent: k === 'real' ? '#7CE38B' : undefined }));
  ['req', 'call7', 'motor', 'sheave', 'ropes', 'cw', 'enc', 'drift', 'mag', 'fixed', 'call4', 'up', 'brake'].forEach(k => O.chip('sh_' + k, TX[k], { small: ['req', 'call7', 'call4', 'up', 'fixed'].includes(k) }));
  const dist = O.big('sh_dist', '', `font-family:'Space Mono',monospace;font-weight:700;color:#F4F1EA;background:rgba(10,11,13,.9);border-radius:28px;padding:18px 34px;box-shadow:0 0 0 3px rgba(255,178,36,.35) inset;font-size:54px;white-space:nowrap`);
  const panel = motionPanel(ui, { lang: LANG, x: 60, y: 190, w: 960, h: 430, total: 18, vmax: 1.6, curve, labels: TX.panel });
  const gauge = levelGauge(ui, { lang: LANG, x: 60, y: 640, w: 960, h: 330, labels: TX.gauge });
  const cam = new THREE.PerspectiveCamera(40, 1080 / 1920, .05, 400);
  const carY = () => R.car.position.y, cwY = () => R.cw.position.y;
  /* camera keys: [time, position(), target(), fov, cut]; position/target may follow the car or the counterweight */
  const C = (x, y, z) => () => V(x, carY() + y, z), A = (x, y, z) => () => V(x, y, z), W = (x, y, z) => () => V(x, cwY() + y, z);
  const MR = D.MR, SHY = D.SHY, SHZ = R.points.sheave.z, F7 = FY(7), F4 = FY(4);
  const K = [
    [B.L2, C(2.6, 1.6, 1.3), C(-.3, 1.25, .25), 42],                       /* = the footage at the lens: Ravi in the cabin */
    [B.L2 + 1.7, C(4.0, 2.0, 2.0), C(-.1, 1.25, .2), 40],                 /* out through the glass side: the car in its shaft */
    [reqA, C(6.2, 2.6, 3.0), C(0, 1.6, 0), 38],
    [reqB, A(6.6, MR + 1.4, 3.6), A(.9, MR + 1.1, -.8), 40],                 /* rise with the request to the controller */
    [B.motor + .2, A(3.6, MR + 1.7, 2.7), A(.35, SHY - .05, SHZ), 36],     /* machine room: motor, wheel */
    [B.ropes - .2, A(3.0, MR + .2, 2.6), A(0, MR - 2.6, -.35), 38],         /* down the ropes */
    [B.cw + .4, W(2.6, 1.9, 1.7), W(-.1, 1.1, -.95), 38],                   /* the counterweight going down */
    [B.L4 - .4, C(3.4, 1.8, 2.0), C(0, 1.4, 0), 40],
    [B.encoder - .1, A(1.95, SHY + .35, 1.0), A(.95, SHY + .02, SHZ), 32],  /* encoder close-up */
    [B.far + .3, A(2.6, SHY + .7, 1.9), A(.6, SHY, SHZ), 36],
    [B.stretch - .2, C(3.0, 3.6, 2.4), C(0, 3.6, 0), 40],                   /* ropes over the car */
    [B.magnets - .1, C(2.1, 2.9, 1.7), C(.9, 2.6, .6), 34],                 /* sensor head and the tape */
    [B.correct + .6, C(2.4, 2.8, 2.0), C(.9, 2.4, .6), 36],
    [B.floor4 - .2, A(4.6, F4 + 1.7, 5.4), A(.1, F4 + 1.1, 1.4), 40],      /* floor 4 corridor */
    [B.wait + .4, A(4.8, F4 + 2.6, 5.6), A(0, F4 + 2.0, .8), 42],
    [B.L7, C(4.4, 1.6, 1.8), C(0, 1.0, .45), 42],
    [B.left - .2, A(4.6, F7 + 1.0, 1.8), A(0, F7 + .55, .45), 42],           /* waiting at floor 7: the car rises into frame and stops */
    [B.brake - .15, A(4.3, F7 + .95, 1.7), A(0, F7 + .5, .45), 42],
    [B.brake - .1, A(-2.55, SHY + .3, SHZ + 1.1), A(-.48, SHY + .45, SHZ), 36, 1],   /* cut: the brake closes on the drum */
    [B.level - .6, A(-2.45, SHY + .3, SHZ + 1.0), A(-.48, SHY + .45, SHZ), 36],
    [B.level - .5, A(3.4, F7 + 1.05, 1.75), A(0, F7 + .95, .45), 40, 1],     /* cut: car sill level with floor 7 */
    [B.L8e - .4, A(3.0, F7 + 1.05, 1.9), A(0, F7 + .95, .5), 40],
    [B.L9, A(.15, F7 + 1.55, 4.3), A(0, F7 + 1.3, 0), 42]                   /* = the footage at the lens out: corridor, doors open */
  ];
  function camAt(t) {
    let i = 0; while (i < K.length - 2 && t > K[i + 1][0]) i++;
    const [ta, pa, aa, fa] = K[i], [tb, pb, ab, fb, cut] = K[i + 1];
    const k = cut ? (t >= tb ? 1 : 0) : sm((t - ta) / (tb - ta));
    cam.position.copy(pa().lerp(pb(), k)); cam.lookAt(aa().lerp(ab(), k)); cam.fov = fa + (fb - fa) * k; cam.updateProjectionMatrix();
  }
  const st = { focus: {}, calls: { car: [], down: [], up: [] }, doors: {}, cut: 1 };
  function frame(t) {
    const r = trip(t), y = r.s;
    st.carY = y; st.sheaveAngle = y / (Math.abs(.1 - (-.95)) / 2);
    st.brake = t < t0 - .2 ? 1 : t < B.brake - .15 ? 1 - win(t, t0 - .3, t0) : win(t, B.brake - .15, B.brake + .15);
    st.signal = t < reqA ? 0 : t > reqB ? 1 : (t - reqA) / (reqB - reqA);
    st.calls.car = t > reqB - .1 && t < B.brake + .4 ? [7] : [];
    st.calls.down = t > B.down ? [4] : [];
    /* sensor head lights up while it passes a floor magnet */
    let near = 0, nf = 0; for (let n = 1; n <= 8; n++) { const d = Math.abs(y - FY(n)); const g = Math.max(0, 1 - d / .18); if (g > near) { near = g; nf = n; } }
    st.sensor = near * (t > B.L4 ? 1 : .4); st.magnetLit = nf;
    st.encoderPulse = (Math.sin(st.sheaveAngle * 40) > .4 ? 1 : .15) * win(t, B.encoder - .2, B.encoder + .2) * (r.v > .02 ? 1 : 0);
    st.focus = { motor: bump(t, B.motor, B.wheel - .1), sheave: bump(t, B.wheel, B.ropes - .1), ropes: bump(t, B.ropes, B.cw - .1) + bump(t, B.stretch, B.drift + .8),
      cw: bump(t, B.cw, B.L3e), encoder: bump(t, B.encoder, B.far + 1), tape: bump(t, B.magnets, B.correct + .8), sensor: bump(t, B.magnets, B.correct + .8), brake: bump(t, B.brake - .1, B.level - .6) };
    const open = win(t, B.L8e - .1, B.L9 - .1); st.doors = { 7: open }; st.carDoor = open;
    R.update(t, st);
    ravi.update(t, { breathe: 1, look: t > B.near && t < B.brake ? [0, -.12] : [.12 * Math.sin(t * .3), -.04], arm: 0, sway: .3 });
    woman.update(t, { breathe: 1, arm: bump(t, B.down - .3, B.down + .7, .25), look: [0, t > B.up ? -.2 : 0] });
    camAt(t);
    return cam;
  }
  function labels(t) {
    const pr = v => O.project(cam, v);
    O.show('sh_cut', 300, 120, t, B.L2 + 1.0, B.L9 - .3);
    const slowOn = t < B.slows - .3, realOn = t >= B.slows - .3 && t < B.brake + .3;
    O.show('sh_slow', 790, 120, t, B.L2 + 1.0, B.slows - .3); O.show('sh_real', 820, 120, t, B.slows - .3, B.brake + .5);
    const ctl = pr(R.points.controller), btn = pr(R.points.btn());
    O.show('sh_req', 540, 360, t, reqA + .1, reqB + .2, { anchor: t < reqA + (reqB - reqA) * .5 ? btn : ctl });
    O.show('sh_call7', 540, 470, t, reqB - .1, B.L3 + .6, { anchor: ctl });
    const mo = pr(R.points.motor), sh = pr(R.points.sheave), ro = pr(R.points.ropes()), cw = pr(R.points.cw()), en = pr(R.points.encoder), se = pr(R.points.sensor()), br = pr(R.points.brake);
    O.show('sh_motor', mo[0] + 40, mo[1] - 360, t, B.motor, B.wheel + .7, { anchor: mo });
    O.show('sh_sheave', sh[0] - 60, sh[1] + 330, t, B.wheel, B.ropes, { anchor: sh });
    O.show('sh_ropes', 540, 300, t, B.ropes, B.cw, { anchor: ro });
    O.show('sh_cw', 540, 300, t, B.cw, B.L3e, { anchor: cw });
    O.show('sh_enc', 540, 300, t, B.encoder, B.far + .2, { anchor: en });
    const g = trip(t).s; dist.innerHTML = `<span style="font-family:${LANG === 'te' ? "'WhyTelugu'" : "'Archivo Black'"};font-size:${LANG === 'te' ? 34 : 30}px;color:#FFB224;margin-right:22px">${TX.gone}</span>${g.toFixed(2)} m`;
    O.place('sh_dist', 540 - dist.offsetWidth / 2, 1150, bump(t, B.turns, B.L4e, .3));
    O.show('sh_drift', 540, 300, t, B.stretch, B.magnets - .1, { anchor: ro });
    O.show('sh_mag', se[0] - 80, se[1] - 330, t, B.magnets, B.correct, { anchor: se });
    O.show('sh_fixed', 540, 360, t, B.correct, B.L5e + .1, { anchor: se });
    const wm = pr(V(.62, FY(4) + 1.2, 1.75)), hb = pr(V(.86, FY(4) + 1.05, 1.17)), cr = pr(R.points.car());
    O.show('sh_call4', 540, 330, t, B.down, B.L6e + .1, { anchor: hb });
    O.show('sh_up', 540, 1120, t, B.up, B.L6e + .1, { anchor: cr });
    O.show('sh_brake', 540, 1040, t, B.brake, B.level - .6, { anchor: br });
    const r = trip(t);
    panel.set({ show: bump(t, B.L7 + .2, B.L8e - .2, .35), v: r.v, left: 18 - r.s });
    const mm = (r.s - 18) * 1000 + 2 * win(t, B.brake - .25, B.brake + .1);
    gauge.set({ show: bump(t, B.brake - 1.4, B.L8e - .2, .35), mm, ok: win(t, B.level - .1, B.level + .3) });
  }
  return { scene, frame, labels, idle: () => { panel.set({ show: 0 }); gauge.set({ show: 0 }); }, cam: () => cam, rig: R, trip, P };
}
