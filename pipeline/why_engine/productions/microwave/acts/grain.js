/* Act · grain: the continuous zoom from the bowl into one basmati grain (engine3d/food.js riceMacro). */
import { riceMacro } from '../../../engine3d/food.js';
export function buildGrain(THREE, renderer, B, O, LANG) {
  const scene = new THREE.Scene(); scene.background = new THREE.Color(0x5a3a18); scene.fog = new THREE.Fog(0x5a3a18, 26, 70);
  scene.add(new THREE.HemisphereLight(0xFFE7C8, 0x2a1a0c, .9));
  const key = new THREE.DirectionalLight(0xFFD9A8, 2.6); key.position.set(-6, 12, 10); scene.add(key);
  const rim = new THREE.DirectionalLight(0xFFB060, 1.6); rim.position.set(8, 4, -10); scene.add(rim);
  const M = riceMacro(THREE, scene, { seed: 4 });
  const cam = new THREE.PerspectiveCamera(36, 1080 / 1920, .05, 200);
  const sm = x => x <= 0 ? 0 : x >= 1 ? 1 : x * x * (3 - 2 * x);
  const t0 = B.zoom + .45, t1 = B.water + .35;
  const TX = { en: ['ONE GRAIN OF RICE', 'WATER INSIDE'], te: ['ఒక్క మెతుకు', 'లోపల నీరు'] }[LANG];
  O.chip('grain', TX[0]); O.chip('wat', TX[1]);
  const h = M.hero.position;
  function frame(t) {
    const k = sm((t - t0) / (t1 - t0));
    /* from above the rice bed, down onto the hero grain, then into its surface */
    const p0 = new THREE.Vector3(h.x + 2, h.y + 46, h.z + 9), p1 = new THREE.Vector3(h.x + 1.2, h.y + 7, h.z + 6), p2 = new THREE.Vector3(h.x + .2, h.y + 1.1, h.z + 1.0);
    const p = k < .7 ? p0.clone().lerp(p1, sm(k / .7)) : p1.clone().lerp(p2, sm((k - .7) / .3));
    cam.position.copy(p); cam.lookAt(h.x, h.y, h.z); M.update(t, { inner: sm((k - .55) / .45) });
    return cam;
  }
  function labels(t) {
    const pr = O.project(cam, M.hero.position.clone().add(new THREE.Vector3(0, .8, 0)));
    O.show('grain', 540, 300, t, B.grain - .05, B.water - .2, { anchor: pr });
    O.show('wat', 540, 300, t, B.water - .15, t1 + 1);
  }
  return { scene, frame, labels, cam: () => cam };
}
