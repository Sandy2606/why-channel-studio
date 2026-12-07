/* Test B · coarse bar screen (7 s): sewage flows down a concrete channel toward an inclined rack of steel bars; bottles, a plastic
   bag and cloth are carried in and stop against the bars while the water passes through; a rake climbs the rack and lifts them
   onto a conveyor. Questions: mechanical action, clear separation of water and waste. Illustrative (not Nagole's machine). */
import { THREE, setup, concreteTex, waterTex, waterColor, steelMat, paintMat, cl, sm, win, lerp, hash, chip, fonts, expose } from './world.js';
await fonts();
const { renderer, scene, camera } = setup({ exposure: 1.05, bg: '#0b0c0e', env: .5 });
scene.fog = new THREE.Fog('#0b0c0e', 14, 40);
const D = 7;
/* channel: floor + two walls; flow along -x (left in the frame), bars at x = 0 inclined 70° */
const CW = 2.4, WY = .9;                                   // channel width, water level
const cMat = new THREE.MeshStandardMaterial({ map: concreteTex({ base: '#77716a', rep: [4, 1] }), roughness: .85 });
const floor = new THREE.Mesh(new THREE.BoxGeometry(24, .3, CW + 1.2), cMat); floor.position.set(0, -.15, 0); floor.receiveShadow = true; scene.add(floor);
for (const s of [-1, 1]) { const w = new THREE.Mesh(new THREE.BoxGeometry(24, 1.9, .5), cMat); w.position.set(0, .8, s * (CW / 2 + .25)); w.receiveShadow = w.castShadow = true; scene.add(w);
  const deck = new THREE.Mesh(new THREE.BoxGeometry(24, .15, 2.4), new THREE.MeshStandardMaterial({ map: concreteTex({ base: '#8a847b', rep: [5, 1], stain: false }), roughness: .9 })); deck.position.set(0, 1.78, s * (CW / 2 + 1.45)); deck.receiveShadow = true; scene.add(deck); }
const wt = waterTex({ rep: [6, 2], foam: .8 });
const waterUp = new THREE.Mesh(new THREE.PlaneGeometry(12, CW), new THREE.MeshStandardMaterial({ color: waterColor(1), roughness: .34, metalness: .05, map: wt, bumpMap: wt, bumpScale: .7, envMapIntensity: 1.4 }));
waterUp.rotation.x = -Math.PI / 2; waterUp.position.set(6, WY, 0); scene.add(waterUp);
const wt2 = waterTex({ rep: [6, 2], foam: .4 });
const waterDn = new THREE.Mesh(new THREE.PlaneGeometry(12, CW), new THREE.MeshStandardMaterial({ color: waterColor(1.6), roughness: .3, metalness: .05, map: wt2, bumpMap: wt2, bumpScale: .5, envMapIntensity: 1.4 }));
waterDn.rotation.x = -Math.PI / 2; waterDn.position.set(-6, WY - .05, 0); scene.add(waterDn);
/* the rack: bars inclined toward downstream; incline vector along the bars */
const INC = THREE.MathUtils.degToRad(70), up = new THREE.Vector3(-Math.cos(INC), Math.sin(INC), 0), BL = 3.4;
const rack = new THREE.Group(); scene.add(rack);
const NB = 15, barMat = steelMat('#7d8388', .38);
for (let i = 0; i < NB; i++) { const z = lerp(-CW / 2 + .1, CW / 2 - .1, i / (NB - 1)); const b = new THREE.Mesh(new THREE.BoxGeometry(.05, BL, .035), barMat); b.position.copy(up.clone().multiplyScalar(BL / 2)).add(new THREE.Vector3(0, 0, z)); b.rotation.z = -(Math.PI / 2 - INC); b.castShadow = true; rack.add(b); }
for (const k of [.15, .95]) { const cb = new THREE.Mesh(new THREE.BoxGeometry(.12, .12, CW + .3), steelMat('#5d646a', .5)); cb.position.copy(up.clone().multiplyScalar(BL * k)); rack.add(cb); }
/* frame + drive at the top, conveyor beside it */
const topP = up.clone().multiplyScalar(BL);
const frameM = paintMat('#2f5f8a', .5);
for (const s of [-1, 1]) { const post = new THREE.Mesh(new THREE.BoxGeometry(.18, BL + .6, .18), frameM); post.position.copy(up.clone().multiplyScalar(BL / 2 + .2)).add(new THREE.Vector3(0, 0, s * (CW / 2 + .15))); post.rotation.z = -(Math.PI / 2 - INC); post.castShadow = true; scene.add(post); }
const head = new THREE.Mesh(new THREE.BoxGeometry(.7, .55, CW + .7), frameM); head.position.copy(topP).add(new THREE.Vector3(-.1, .5, 0)); head.castShadow = true; scene.add(head);
const conv = new THREE.Group(); scene.add(conv);
const belt = new THREE.Mesh(new THREE.BoxGeometry(.9, .08, 5.5), new THREE.MeshStandardMaterial({ color: '#1c1d1f', roughness: .7 })); conv.add(belt);
for (const s of [-1, 1]) { const rail = new THREE.Mesh(new THREE.BoxGeometry(.12, .25, 5.5), frameM); rail.position.x = s * .5; conv.add(rail); }
conv.position.copy(topP).add(new THREE.Vector3(-1.05, -.25, 1.2)); scene.add(conv);
/* rake: a horizontal beam with tines that reach between the bars */
const rake = new THREE.Group(); scene.add(rake);
const rb = new THREE.Mesh(new THREE.BoxGeometry(.16, .16, CW), steelMat('#c08a2c', .4)); rake.add(rb);
for (let i = 0; i < NB - 1; i++) { const z = lerp(-CW / 2 + .1, CW / 2 - .1, (i + .5) / (NB - 1)); const tine = new THREE.Mesh(new THREE.BoxGeometry(.32, .05, .035), steelMat('#c08a2c', .4)); tine.position.set(.2, -.05, z); rake.add(tine); }
rake.rotation.z = -(Math.PI / 2 - INC);
/* debris: bottles, a bag, cloth, wipes (simple but readable shapes) */
const debris = [];
function addDeb(geo, mat, z, t0) { const m = new THREE.Mesh(geo, mat); m.castShadow = true; scene.add(m); debris.push({ m, z, t0, rx: hash(z * 9) * 6, ry: hash(z * 3) * 6 }); }
const bottleG = new THREE.CapsuleGeometry(.1, .35, 6, 12); bottleG.rotateZ(Math.PI / 2);
addDeb(bottleG, new THREE.MeshPhysicalMaterial({ color: '#9fd0c7', roughness: .1, transmission: .5, thickness: .1, transparent: true, opacity: .85 }), -.6, .0);
addDeb(bottleG, new THREE.MeshPhysicalMaterial({ color: '#d7dde0', roughness: .1, transmission: .5, thickness: .1, transparent: true, opacity: .85 }), .5, .7);
const bagG = new THREE.SphereGeometry(.24, 12, 8); bagG.scale(1, .35, 1.4); addDeb(bagG, new THREE.MeshStandardMaterial({ color: '#2f6fb5', roughness: .5 }), .05, .35);
const clothG = new THREE.PlaneGeometry(.55, .4, 6, 6); { const p = clothG.attributes.position; for (let i = 0; i < p.count; i++) p.setZ(i, (hash(i) - .5) * .08); clothG.computeVertexNormals(); }
addDeb(clothG, new THREE.MeshStandardMaterial({ color: '#8b4a3c', roughness: .95, side: THREE.DoubleSide }), -.15, 1.1);
const wipeG = new THREE.PlaneGeometry(.3, .22, 4, 4); wipeG.rotateX(-Math.PI / 2); { const p = wipeG.attributes.position; for (let i = 0; i < p.count; i++) p.setY(i, (hash(i * 2) - .5) * .05); wipeG.computeVertexNormals(); } for (const [z, t0] of [[.85, .2], [-.95, .9], [.3, 1.4]]) addDeb(wipeG, new THREE.MeshStandardMaterial({ color: '#eeeae0', roughness: .95, side: THREE.DoubleSide }), z, t0);
const cupG = new THREE.CylinderGeometry(.09, .06, .18, 12); addDeb(cupG, new THREE.MeshStandardMaterial({ color: '#e1d6b0', roughness: .6 }), -.4, 1.6);
/* passing water through the bars: small streak particles */
const NS = 120, streaks = new THREE.InstancedMesh(new THREE.CapsuleGeometry(.008, .18, 2, 5), new THREE.MeshStandardMaterial({ color: '#d9cfb8', roughness: .2, transparent: true, opacity: .25 }), NS); scene.add(streaks);
/* light */
const sun = new THREE.DirectionalLight('#fff1dc', 2.4); sun.position.set(4, 10, 6); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); Object.assign(sun.shadow.camera, { left: -8, right: 8, top: 8, bottom: -8 }); scene.add(sun);
scene.add(new THREE.HemisphereLight('#b9c7d6', '#2a241c', .6));
const chA = chip('TEST B · COARSE BAR SCREEN · ILLUSTRATIVE', { y: 150, size: 24 });
const chB = chip('WATER PASSES · WASTE STOPS', { y: 1560, size: 30, color: '#FFB224', border: '#FFB224' });
const chC = chip('RAKE LIFTS IT OUT', { y: 1560, size: 30, color: '#FFB224', border: '#FFB224' });
const RK0 = 3.1, RK1 = 5.6;                                // rake climbs between RK0 and RK1
const m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), v = new THREE.Vector3(), s1 = new THREE.Vector3(1, 1, 1);
function rakePos(t) { const k = win(t, RK0, RK1); return up.clone().multiplyScalar(lerp(.12, BL + .05, k)).add(new THREE.Vector3(.05, 0, 0)); }
function frame(t) {
  /* camera: three-quarter view from upstream, slow push, tilts up with the rake */
  const k = t / D;
  camera.position.set(lerp(3.4, 2.9, k), lerp(3.0, 3.5, win(t, 3, 6)), lerp(1.25, .95, k)); camera.lookAt(lerp(.3, 0, k), lerp(1.05, 2.3, win(t, 3, 6)), lerp(-.15, -.05, k)); camera.fov = 56; camera.updateProjectionMatrix();
  wt.offset.x = t * .55; wt2.offset.x = t * .8;
  const rp = rakePos(t); rake.position.copy(rp); rake.visible = t > RK0 - .4; rake.position.add(up.clone().multiplyScalar(-(1 - win(t, RK0 - .4, RK0)) * .5));
  for (const d of debris) {
    /* float in from upstream, stop against the bars at the water line, then ride the rake when it passes, then drop on the belt */
    const arrive = d.t0 + 1.8, xIn = lerp(6.5, .32, win(t, d.t0, arrive)) + (t < arrive ? 0 : 0);
    let p = new THREE.Vector3(xIn, WY + .04 + Math.sin(t * 2 + d.z) * .02, d.z + Math.sin(t + d.rx) * .04 * (1 - win(t, d.t0, arrive)));
    const rh = rp.y, hit = WY - .05;
    if (t > RK0 && rh > hit) { const ride = up.clone().multiplyScalar(lerp(.12, BL + .05, win(t, RK0, RK1))).add(new THREE.Vector3(.32, .12, d.z)); if (ride.y > p.y) p = ride; }
    if (t > RK1) { const f = win(t, RK1, RK1 + .45), top = up.clone().multiplyScalar(BL + .05).add(new THREE.Vector3(.32, .12, d.z)), drop = conv.position.clone().add(new THREE.Vector3(.0, .1, d.z * .3 - .4 + (t - RK1 - .45) * .6 * (t > RK1 + .45))); p = top.lerp(drop, f); p.y += Math.sin(f * Math.PI) * .25; }
    d.m.position.copy(p); d.m.rotation.set((d.rx + (t < arrive ? t * .8 : 0)) * (d.m.geometry === wipeG ? .08 : 1), d.ry + (t < arrive ? t * .5 : 0), 0); d.m.visible = t > d.t0 - .05;
  }
  for (let i = 0; i < NS; i++) { const ph = (hash(i) + t * (1.1 + hash(i + 2) * .6)) % 1, z = (hash(i + 5) - .5) * (CW - .2);
    v.set(lerp(2.5, -3.5, ph), WY - .02 - (ph > .55 ? (ph - .55) * .2 : 0), z); q.setFromAxisAngle(new THREE.Vector3(0, 0, 1), Math.PI / 2); m4.compose(v, q, s1); streaks.setMatrixAt(i, m4); }
  streaks.instanceMatrix.needsUpdate = true;
  chA.set(1); chB.set(win(t, 1.6, 2.0) * (1 - win(t, 2.9, 3.2))); chC.set(win(t, 3.3, 3.7) * (1 - win(t, 6.4, 6.8)));
  renderer.render(scene, camera);
}
expose(D, frame);
