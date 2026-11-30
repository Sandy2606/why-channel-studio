/* Act · mesh: the door screen against the wavelength (engine3d/meshwave.js). Same scale for the microwave and the holes:
   a 12 cm wave → holes ≈ 1 mm → the wave is reflected back → light waves (≈ 0.0005 mm, drawn far larger) pass through. */
import { doorScreen } from '../../../engine3d/meshwave.js';
export function buildMesh(THREE, renderer, B, O, LANG) {
  const scene = new THREE.Scene(); scene.background = new THREE.Color(0x07080A); scene.fog = new THREE.Fog(0x0A0B0D, 60, 160);
  scene.add(new THREE.HemisphereLight(0xFFE7C8, 0x101214, .6));
  const key = new THREE.DirectionalLight(0xFFE2C0, 2.2); key.position.set(30, 30, 40); scene.add(key);
  const inside = new THREE.PointLight(0xFFB060, 900, 120, 1.4); inside.position.set(-25, 6, 4); scene.add(inside);
  const rim = new THREE.DirectionalLight(0x8DB6FF, 1.0); rim.position.set(20, -10, -30); scene.add(rim);
  /* warm inside glow backdrop on the −x side */
  const gc = document.createElement('canvas'); gc.width = gc.height = 256; const gx = gc.getContext('2d'); const gr = gx.createRadialGradient(128, 128, 0, 128, 128, 128); gr.addColorStop(0, 'rgba(255,170,70,.28)'); gr.addColorStop(1, 'rgba(255,120,30,0)'); gx.fillStyle = gr; gx.fillRect(0, 0, 256, 256);
  const glow = new THREE.Mesh(new THREE.PlaneGeometry(90, 90), new THREE.MeshBasicMaterial({ map: new THREE.CanvasTexture(gc), transparent: true, depthWrite: false, fog: false })); glow.position.set(-30, 0, -30); scene.add(glow);
  const S = doorScreen(THREE, scene, {});
  const cam = new THREE.PerspectiveCamera(34, 1080 / 1920, .005, 400);
  const sm = x => x <= 0 ? 0 : x >= 1 ? 1 : x * x * (3 - 2 * x), win = (t, a, b) => sm((t - a) / (b - a));
  const V = (x, y, z) => new THREE.Vector3(x, y, z);
  const TX = {
    en: { sim: 'SIMPLIFIED · <b>LIGHT NOT TO SCALE</b>', scr: 'DOOR <b>SCREEN</b>', lam: 'MICROWAVE ≈ <b>12 CM</b>', hole: 'HOLES ≈ <b>1 MM</b>', back: 'REFLECTED <b>BACK INSIDE</b>', light: 'LIGHT ≈ <b>0.0005 MM</b> · PASSES' },
    te: { sim: 'సరళంగా · <b>వెలుతురు స్కేల్ కాదు</b>', scr: 'డోర్ <b>జాలీ</b>', lam: 'మైక్రోవేవ్ ≈ <b>12 సెం.మీ</b>', hole: 'రంధ్రాలు ≈ <b>1 మి.మీ</b>', back: '<b>లోపలికే</b> తిరిగి', light: 'వెలుతురు ≈ <b>0.0005 మి.మీ</b> · బయటికి' }
  }[LANG];
  O.chip('w_sim', TX.sim, { small: true }); O.chip('w_scr', TX.scr);
  O.chip('w_lam', TX.lam); O.chip('w_hole', TX.hole); O.chip('w_back', TX.back); O.chip('w_light', TX.light);
  O.big('w_br', '<svg id="wbr" width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;left:0;top:0;overflow:visible"><path id="wbrp" fill="none" stroke="#F4F1EA" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></svg>');
  /* camera keys [t, pos, target] */
  const K = [
    [B.wave12 - .1, V(30, 5, 44), V(-11, 0, 0)],
    [B.cm + 1.2, V(32, 6, 40), V(-10, 0, 0)],
    [B.holes - .1, V(26, 4, 30), V(-6, 0, 0)],
    [B.holes + 1.0, V(1.0, .25, 1.05), V(0, .02, .05)],          /* to the screen face: the holes */
    [B.block - .2, V(1.0, .25, 1.05), V(0, .02, .05)],
    [B.block + .9, V(8, 4, 44), V(-12, 0, 0)],                    /* back out: the wave meets the screen and returns */
    [B.light - .2, V(8, 4, 44), V(-12, 0, 0)],
    [B.light + 1.0, V(.75, .22, .62), V(0, .03, .05)],           /* close: light through the holes */
    [B.L9e + 1, V(.7, .21, .58), V(0, .03, .05)]
  ];
  const camAt = t => { let i = 0; while (i < K.length - 2 && t > K[i + 1][0]) i++; const [t0, p0, a0] = K[i], [t1, p1, a1] = K[i + 1]; const k = sm((t - t0) / (t1 - t0)); return [p0.clone().lerp(p1, k), a0.clone().lerp(a1, k)]; };
  function frame(t) {
    const wave = win(t, B.wave12 - .1, B.wave12 + .4) * (1 - win(t, B.block - .6, B.block - .1));
    const packet = win(t, B.block - .3, B.block) * (1 - win(t, B.light - .1, B.light + .3)), packetU = Math.min(1, (t - B.block + .2) / 2.0);
    const light = win(t, B.light + .2, B.light + .7);
    S.update(t, { wave, waveT: 3, packet, packetU, light });
    const [p, a] = camAt(t); cam.position.copy(p); cam.lookAt(a); return cam;
  }
  function labels(t) {
    const pr = v => O.project(cam, v), end = B.L9e + .6;
    O.show('w_sim', 360, 170, t, B.wave12 + .2, end);
    const wide = (t < B.holes + .4) || (t > B.block + .5 && t < B.light + .3);
    const ps = pr(V(0, -5, -6)); O.show('w_scr', 640, 1220, t, B.wave12 + .3, B.cm - .1, { anchor: ps });
    /* bracket over one wavelength, then over one hole */
    const path = document.getElementById('wbrp'); let kb = 0;
    if (t < B.holes + .2) {
      const a = pr(V(-2 * S.LAM + S.LAM / 4 - .2, 4.6, 0)), b = pr(V(-S.LAM + S.LAM / 4 - .2, 4.6, 0)); kb = win(t, B.cm - .2, B.cm + .3) * (1 - win(t, B.holes - .1, B.holes + .2));
      path.setAttribute('d', `M${a[0]} ${a[1] + 26} V${a[1]} H${b[0]} V${b[1] + 26}`); O.show('w_lam', (a[0] + b[0]) / 2, a[1] - 110, t, B.cm - .1, B.holes + .1);
    } else if (t < B.block + .3) {
      const h = S.holeAt(0, 0), a = pr(V(.03, h.y + S.hole / 2 + .006, h.z - S.hole / 2)), b = pr(V(.03, h.y + S.hole / 2 + .006, h.z + S.hole / 2)); kb = win(t, B.holes + .7, B.holes + 1.0) * (1 - win(t, B.block, B.block + .3));
      path.setAttribute('d', `M${a[0]} ${a[1] + 20} V${a[1]} H${b[0]} V${b[1] + 20}`); O.show('w_hole', 540, 420, t, B.holes + .6, B.block + .2, { anchor: [(a[0] + b[0]) / 2, a[1] - 6] });
    }
    O.place('w_br', 0, 0, kb);
    O.show('w_back', 540, 420, t, B.block + .7, B.light + .1);
    O.show('w_light', 540, 420, t, B.light + .6, end);
  }
  return { scene, frame, labels, cam: () => cam };
}
