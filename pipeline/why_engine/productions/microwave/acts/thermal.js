/* Act · thermal: the same bowl cut in half, with a simplified heat map on the cut face (engine3d/food.js heatMat).
   Outer layers warm first, the thick centre lags, and the warming is patchy: one bite hot, the next still cold.
   Qualitative only: no temperatures are shown. */
import { kitchenStudio, contactShadow } from '../../../engine3d/studio.js';
import { biryaniBowl } from '../../../engine3d/food.js';
export function buildThermal(THREE, renderer, B, O, LANG) {
  const scene = new THREE.Scene();
  const ks = kitchenStudio(THREE, scene, renderer, { bg: 'media/kitchen_bg.jpg', counterY: 0, backdropZ: 0, bgTint: 0xd8d0c4, envI: .5, backdropR: 200 }); ks.backdrop.rotation.y = 2.0; ks.backdrop.position.y -= 40;
  const bowl = biryaniBowl(THREE, { cut: true, grains: 2000, seed: 9 }); scene.add(bowl.group);
  const sh = contactShadow(THREE, 24, 24, .7); sh.position.y = .02; scene.add(sh);
  const cam = new THREE.PerspectiveCamera(30, 1080 / 1920, .5, 900);
  const sm = x => x <= 0 ? 0 : x >= 1 ? 1 : x * x * (3 - 2 * x), win = (t, a, b) => sm((t - a) / (b - a));
  const TX = {
    en: { map: 'HEAT MAP · <b>SIMPLIFIED</b>', outer: 'OUTER LAYERS: <b>FASTER</b>', centre: 'THICK CENTRE: <b>SLOWER</b>', hot: 'THIS BITE: <b>HOT</b>', cold: 'NEXT BITE: <b>STILL COLD</b>', cool: 'COLD', warm: 'HOT' },
    te: { map: 'వేడి మ్యాప్ · <b>సరళంగా</b>', outer: 'బయటి పొరలు: <b>త్వరగా</b>', centre: 'మధ్య భాగం: <b>నెమ్మదిగా</b>', hot: 'ఈ ముద్ద: <b>వేడి</b>', cold: 'పక్క ముద్ద: <b>చల్లగా</b>', cool: 'చల్లగా', warm: 'వేడి' }
  }[LANG];
  O.chip('t_map', TX.map, { small: true }); O.chip('t_outer', TX.outer); O.chip('t_centre', TX.centre, { accent: '#8FC3FF' }); O.chip('t_hot', TX.hot); O.chip('t_cold', TX.cold, { accent: '#8FC3FF' });
  const ring = (id, col) => O.big(id, `<div style="width:120px;height:120px;border-radius:50%;border:7px solid ${col};box-shadow:0 0 0 4px rgba(0,0,0,.55);transform:translate(-50%,-50%)"></div>`);
  ring('t_r1', '#FFB224'); ring('t_r2', '#8FC3FF');
  const fnt = LANG === 'te' ? "900 34px 'WhyTelugu'" : "28px 'Archivo Black'";
  O.big('t_leg', `<div style="transform:translate(-50%,-50%);display:flex;align-items:center;gap:18px;background:rgba(12,12,12,.9);padding:16px 26px;border-radius:20px;font:${fnt};color:#F4F1EA"><span>${TX.cool}</span><i style="display:block;width:380px;height:26px;border-radius:13px;background:linear-gradient(90deg,#1A479E,#4D9EDB,#F5E5BD,#FFB224,#EB4D1A)"></i><span>${TX.warm}</span></div>`);
  /* section-face points (bowl local: face is the plane x = 0, the shape's x axis → world −z after the turn) */
  const ri = 7.05, P = (r, y) => new THREE.Vector3(.05, y, -r);
  const outerPt = P(5.7, 3.4), centrePt = P(.4, 2.6), hotPt = P(-5.4, 4.3), coldPt = P(1.0, 2.4);
  function frame(t) {
    const heat = .06 + .42 * win(t, B.even - .3, B.centre + .4) + .3 * win(t, B.centre + .4, B.L8 - .2);
    bowl.update(t, { heat });
    const k = win(t, B.L7 - 1.2, B.L8);
    const d = 50 - 6 * k;
    cam.position.set(d * Math.cos(.5 - .16 * k), 17 - 3 * k, -d * Math.sin(.5 - .16 * k)); cam.lookAt(0, 1.2, 0);
    return cam;
  }
  function labels(t) {
    const pr = v => O.project(cam, v);
    O.show('t_map', 300, 170, t, B.L7 - .3, B.L8 - .1);
    O.place('t_leg', 540, 1265, win(t, B.even - .2, B.even + .3) * (1 - win(t, B.L8 - .4, B.L8 - .1)));
    const o = pr(outerPt), c = pr(centrePt), h = pr(hotPt), cc = pr(coldPt);
    O.show('t_outer', 540, 400, t, B.outer, B.burns - .2, { anchor: o });
    O.show('t_centre', 540, 1150, t, B.centre, B.burns - .2, { anchor: c });
    const k1 = win(t, B.burns - .1, B.burns + .3) * (1 - win(t, B.L8 - .4, B.L8 - .1)), k2 = win(t, B.cold - .1, B.cold + .3) * (1 - win(t, B.L8 - .4, B.L8 - .1));
    O.place('t_r1', h[0], h[1], k1); O.place('t_r2', cc[0], cc[1], k2);
    O.show('t_hot', 540, 400, t, B.burns, B.L8 - .1, { anchor: [h[0], h[1] - 60] });
    O.show('t_cold', 540, 1150, t, B.cold, B.L8 - .1, { anchor: [cc[0], cc[1] + 60] });
  }
  return { scene, frame, labels, cam: () => cam };
}
