/* Test A · pipe journey (7 s): down the building's stack → bend into the lane sewer → the lane pipe pours into a big trunk sewer
   → follow the trunk. Questions: depth, water movement, camera movement. Illustrative. */
import { THREE, setup, concreteTex, waterTex, waterColor, cl, sm, win, lerp, hash, chip, fonts, expose } from './world.js';
await fonts();
const { renderer, scene, camera } = setup({ exposure: 1.25, bg: '#050505', env: .12 });
scene.fog = new THREE.FogExp2('#060504', .085);
const D = 7;
/* ---- geometry ---- */
const laneCurve = new THREE.CatmullRomCurve3([new THREE.Vector3(0, 10, 0), new THREE.Vector3(0, 3, 0), new THREE.Vector3(0, .9, 0), new THREE.Vector3(0, .05, -.95), new THREE.Vector3(0, 0, -3), new THREE.Vector3(0, -.12, -9), new THREE.Vector3(0, -.25, -15.6)], false, 'centripetal');
const R1 = .62;
const pipeMat = new THREE.MeshStandardMaterial({ map: concreteTex({ base: '#4a453d', joints: 6, rep: [8, 1] }), roughness: .82, metalness: 0, side: THREE.BackSide });
const lane = new THREE.Mesh(new THREE.TubeGeometry(laneCurve, 400, R1, 48, false), pipeMat); scene.add(lane);
/* the lane pipe's mouth: a concrete collar where it breaks into the trunk */
const collar = new THREE.Mesh(new THREE.TorusGeometry(R1 + .05, .1, 12, 48), new THREE.MeshStandardMaterial({ color: '#4c463c', roughness: .9 }));
collar.position.copy(laneCurve.getPoint(1)); collar.lookAt(laneCurve.getPoint(.98)); scene.add(collar);
const R2 = 2.0, TX = -1.3, TY = -1.1;
const trunkMat = new THREE.MeshStandardMaterial({ map: concreteTex({ base: '#4d4840', joints: 12, rows: true, rep: [3, 6] }), roughness: .85, side: THREE.BackSide });
const trunk = new THREE.Mesh(new THREE.CylinderGeometry(R2, R2, 60, 64, 1, true), trunkMat); trunk.rotation.x = Math.PI / 2; trunk.position.set(TX, TY, -25); scene.add(trunk);
/* ---- water ---- */
const wt1 = waterTex({ rep: [1, 14], foam: .6 }), wt2 = waterTex({ rep: [26, 4], foam: .9 });
const wMat = (tex, c) => new THREE.MeshStandardMaterial({ color: c, roughness: .12, metalness: .2, map: tex, bumpMap: tex, bumpScale: .8, envMapIntensity: 3.5 });
/* lane water: a strip following the pipe floor (horizontal part only) */
const wl = R1 * .55, laneY = -R1 + .17;
function stripAlong(curve, a, b, yOff, half, segs = 200) {
  const g = new THREE.BufferGeometry(), pos = [], uv = [], idx = [];
  for (let i = 0; i <= segs; i++) { const u = lerp(a, b, i / segs), p = curve.getPoint(u); pos.push(-half, p.y + yOff, p.z, half, p.y + yOff, p.z); uv.push(0, i / segs, 1, i / segs); if (i) { const k = i * 2; idx.push(k - 2, k - 1, k, k - 1, k + 1, k); } }
  g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(idx); g.computeVertexNormals(); return g;
}
const laneWater = new THREE.Mesh(stripAlong(laneCurve, .22, 1, laneY, wl), wMat(wt1, waterColor(1))); scene.add(laneWater);
const trunkWater = new THREE.Mesh(new THREE.PlaneGeometry(60, 2 * Math.sqrt(R2 * R2 - 1.25 * 1.25)), wMat(wt2, waterColor(1)));
trunkWater.rotation.x = -Math.PI / 2; trunkWater.rotation.z = Math.PI / 2; trunkWater.position.set(TX, TY - 1.25, -25); scene.add(trunkWater);
/* falling water in the stack + the pour into the trunk: instanced streaks */
const NS = 260, streak = new THREE.InstancedMesh(new THREE.CapsuleGeometry(.006, .7, 2, 5), new THREE.MeshStandardMaterial({ color: '#8f8472', roughness: .15, transparent: true, opacity: .3, envMapIntensity: 2 }), NS); scene.add(streak);
const NP = 700, pour = new THREE.InstancedMesh(new THREE.SphereGeometry(.011, 6, 5), new THREE.MeshStandardMaterial({ color: '#8a7b62', roughness: .1, envMapIntensity: 2.5, transparent: true, opacity: .75 }), NP); scene.add(pour);
/* floating debris specks riding the flow */
const NF = 70, specks = new THREE.InstancedMesh(new THREE.DodecahedronGeometry(.03, 0), new THREE.MeshStandardMaterial({ color: '#2a2219', roughness: .9 }), NF); scene.add(specks);
/* ---- light: a lamp travelling with the camera + a faint cold fill from manholes ---- */
const lamp = new THREE.PointLight('#ffd9a8', 14, 18, 1.3); scene.add(lamp);
const fill = new THREE.HemisphereLight('#9fb4c8', '#1a140c', .25); scene.add(fill);
const shaft = new THREE.SpotLight('#cfe2ff', 60, 30, .35, .6, 1.2); shaft.position.set(TX, TY + 8, -30); shaft.target.position.set(TX, TY - 1.2, -30); scene.add(shaft, shaft.target);
const shaftBeam = new THREE.Mesh(new THREE.CylinderGeometry(.35, .9, 6, 24, 1, true), new THREE.MeshBasicMaterial({ color: '#bcd3ff', transparent: true, opacity: .035, depthWrite: false, side: THREE.DoubleSide }));
shaftBeam.position.set(TX, TY + 1.6, -30); scene.add(shaftBeam);
/* ---- camera path ---- */
const camCurve = new THREE.CatmullRomCurve3([new THREE.Vector3(0, 7.5, 0), new THREE.Vector3(0, 2.2, 0), new THREE.Vector3(0, .35, -.6), new THREE.Vector3(0, .2, -3), new THREE.Vector3(0, .05, -10), new THREE.Vector3(0, -.05, -15.0), new THREE.Vector3(0, -.12, -16.6), new THREE.Vector3(-.6, -.55, -19.5), new THREE.Vector3(-1.3, -.7, -25), new THREE.Vector3(-1.3, -.7, -36), new THREE.Vector3(-1.3, -.7, -44)], false, 'centripetal');
const ease = t => { const k = t / D; return k < .5 ? 2 * k * k * .5 + k * .5 : k; };
const chA = chip('TEST A · PIPE JOURNEY · ILLUSTRATIVE', { y: 150, size: 24 });
const chB = chip('LANE PIPE → TRUNK SEWER', { y: 1580, size: 30, color: '#FFB224', border: '#FFB224' });
const m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), v = new THREE.Vector3(), s = new THREE.Vector3(1, 1, 1);
function frame(t) {
  const u = cl(sm(t / D) * .85 + t / D * .15), p = camCurve.getPoint(u), ahead = camCurve.getPoint(Math.min(1, u + .012)).sub(p).normalize().add(p);
  camera.position.copy(p); camera.up.set(0, 1, 0);
  if (u < .12) { camera.up.set(0, 0, -1); }                     // looking down the stack
  camera.lookAt(ahead.x, ahead.y - (u < .5 ? .05 : .15), ahead.z); camera.fov = lerp(48, 58, win(t, 4.2, 5.6)); camera.updateProjectionMatrix();
  lamp.position.copy(camera.position).add(new THREE.Vector3(0, .15, 0)); lamp.intensity = lerp(10, 48, win(t, 3.6, 5.0)) * (1 + .06 * Math.sin(t * 9));
  wt1.offset.y = -t * 2.2; wt2.offset.x = t * .9;                 // water flows away from the camera
  /* stack streaks: falling */
  for (let i = 0; i < NS; i++) { const ph = (hash(i) + t * (1.6 + hash(i + 3))) % 1, a = hash(i + 7) * 6.283, r = R1 * (.45 + .45 * hash(i + 9));
    v.set(Math.cos(a) * r, 10 - ph * 10.5, Math.sin(a) * r * .6 - .15); q.identity(); m4.compose(v, q, s); streak.setMatrixAt(i, m4); }
  streak.instanceMatrix.needsUpdate = true;
  /* pour at the lane pipe's mouth */
  const mouth = laneCurve.getPoint(1);
  for (let i = 0; i < NP; i++) { const ph = (hash(i * 1.7) + t * 1.4) % 1, sx = (hash(i * 2.3) - .5) * .7;
    v.set(sx, mouth.y + laneY + .05 - 4.9 * (ph * .55) ** 2 * 1.0, mouth.z - .2 - ph * 1.2); q.identity(); const sc = .6 + hash(i) * .8; s.set(sc, sc * 2.4, sc); m4.compose(v, q, s); pour.setMatrixAt(i, m4); }
  s.set(1, 1, 1); pour.instanceMatrix.needsUpdate = true;
  /* specks: lane (along -z) then trunk (along -x) */
  for (let i = 0; i < NF; i++) { const lanePart = i < 30;
    if (lanePart) { const z = -((hash(i) * 15 + t * 2.4) % 15.3), x = (hash(i + 4) - .5) * wl * 1.6; v.set(x, laneY + laneCurve.getPoint(cl(-z / 15.6)).y + .02, z); }
    else { const z = -14 - ((hash(i) * 40 + t * 1.1) % 40), x = TX + (hash(i + 4) - .5) * 2.6; v.set(x, TY - 1.23, z); }
    q.setFromAxisAngle(new THREE.Vector3(0, 1, 0), hash(i) * 6 + t); m4.compose(v, q, s); specks.setMatrixAt(i, m4); }
  specks.instanceMatrix.needsUpdate = true;
  chA.set(1); chB.set(win(t, 4.6, 5.0) * (1 - win(t, 6.4, 6.8)));
  renderer.render(scene, camera);
}
expose(D, frame);
