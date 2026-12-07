/* Test D · the invisible workers (10 s), under the microscope: 0–4.4 bacteria eat dissolved dirt and clump into flocs (slime + cells)
   → 4.4–7.4 AIR ON: oxygen bubbles; ammonia (amber dots) becomes nitrate (blue dots) around one team → 7.4–10 AIR OFF: another team turns
   nitrate into nitrogen gas (tiny clear bubbles) that rises away. Questions: microscopic look, the two oxygen conditions, the nitrogen
   transformation. Simplified, illustrative (cells not to scale, colours are not real stains). */
import { THREE, setup, cl, sm, win, lerp, hash, chip, fonts, expose } from './world.js';
await fonts();
const { renderer, scene, camera } = setup({ exposure: 1.15, bg: '#0a1210', env: .3 });
scene.fog = new THREE.Fog('#0a1210', 20, 34);
const D = 10, ON = 4.4, OFF = 7.4;
/* dark-field background: a soft glowing plate far behind */
const bgTex = (() => { const c = document.createElement('canvas'); c.width = c.height = 512; const x = c.getContext('2d'); const g = x.createRadialGradient(256, 230, 20, 256, 256, 300); g.addColorStop(0, '#2b3a2f'); g.addColorStop(.6, '#142019'); g.addColorStop(1, '#070b09'); x.fillStyle = g; x.fillRect(0, 0, 512, 512);
  for (let i = 0; i < 1600; i++) { x.fillStyle = `rgba(200,190,150,${hash(i) * .08})`; x.beginPath(); x.arc(hash(i + .1) * 512, hash(i + .2) * 512, hash(i + .3) * 2.5, 0, 7); x.fill(); } const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; })();
const plate = new THREE.Mesh(new THREE.PlaneGeometry(40, 70), new THREE.MeshBasicMaterial({ map: bgTex, fog: false })); plate.position.z = -14; scene.add(plate);
/* flocs: three clumps; team A (nitrifiers, AIR ON) in floc 0, team B (denitrifiers, AIR OFF) in floc 2 */
const FL = [new THREE.Vector3(-1.5, 2.4, 0), new THREE.Vector3(1.8, .3, -1), new THREE.Vector3(-.6, -2.6, .3)];
const slimeMat = new THREE.MeshPhysicalMaterial({ color: '#8a6a3e', roughness: .35, transmission: .4, thickness: 1, transparent: true, opacity: .32, depthWrite: false });
const slime = FL.map(c => { const m = new THREE.Mesh(new THREE.IcosahedronGeometry(1, 3), slimeMat); { const p = m.geometry.attributes.position; for (let i = 0; i < p.count; i++) { const v = new THREE.Vector3().fromBufferAttribute(p, i); v.multiplyScalar(1 + (hash(i * 1.3 + c.x) - .5) * .5); p.setXYZ(i, v.x, v.y, v.z); } m.geometry.computeVertexNormals(); } m.position.copy(c); scene.add(m); return m; });
/* bacteria: rods + cocci, instanced, translucent with a bright rim */
const NB = 220;
const rodG = new THREE.CapsuleGeometry(.09, .32, 6, 12), cocG = new THREE.SphereGeometry(.11, 14, 10);
const bMat = (c) => new THREE.MeshPhysicalMaterial({ color: c, roughness: .25, transmission: .35, thickness: .3, emissive: c, emissiveIntensity: .25, sheen: 1, sheenColor: new THREE.Color('#fff4d8') });
const rods = new THREE.InstancedMesh(rodG, bMat('#d9b77a'), NB), cocci = new THREE.InstancedMesh(cocG, bMat('#c9a36b'), NB); scene.add(rods, cocci);
const B = []; for (let i = 0; i < NB * 2; i++) { const f = i % 3; B.push({ f, home: FL[f].clone().add(new THREE.Vector3().setFromSphericalCoords(1.05 * Math.cbrt(hash(i)) * (1 + .35 * Math.sin(i * 1.7)), Math.acos(2 * hash(i + .4) - 1), hash(i + .8) * 6.283)), start: new THREE.Vector3((hash(i + 1) - .5) * 9, (hash(i + 2) - .5) * 15, (hash(i + 3) - .5) * 4), ph: hash(i + 5) * 6.28, rot: new THREE.Euler(hash(i + 6) * 6, hash(i + 7) * 6, hash(i + 8) * 6) }); }
/* dissolved dirt: irregular brown bits that drift to a bacterium and vanish (eaten) */
const ND = 420, dirt = new THREE.InstancedMesh(new THREE.DodecahedronGeometry(.06, 0), new THREE.MeshStandardMaterial({ color: '#5b4a34', roughness: .9 }), ND); scene.add(dirt);
/* ammonia → nitrate dots (team A) and nitrate → N2 bubbles (team B) */
const NN = 200, dots = new THREE.InstancedMesh(new THREE.SphereGeometry(.045, 8, 6), new THREE.MeshBasicMaterial({ color: '#ffffff' }), NN); scene.add(dots);
const n2 = new THREE.InstancedMesh(new THREE.SphereGeometry(.05, 10, 8), new THREE.MeshPhysicalMaterial({ color: '#eaf6ff', roughness: .02, transmission: .8, thickness: .1, transparent: true, opacity: .75 }), NN); scene.add(n2);
/* oxygen bubbles (big, AIR ON) */
const NO = 70, oxy = new THREE.InstancedMesh(new THREE.SphereGeometry(.28, 16, 12), new THREE.MeshPhysicalMaterial({ color: '#dff3ff', roughness: .02, transmission: .9, thickness: .2, transparent: true, opacity: .5 }), NO); scene.add(oxy);
/* lights: dark-field glow from the edges */
scene.add(new THREE.HemisphereLight('#cfe7da', '#20160c', .8));
const l1 = new THREE.PointLight('#ffe2b0', 30, 20); l1.position.set(4, 5, 5); scene.add(l1);
const l2 = new THREE.PointLight('#9ad7ff', 18, 20); l2.position.set(-5, -4, 4); scene.add(l2);
/* microscope ring (DOM) */
const ring = document.createElement('div'); Object.assign(ring.style, { position: 'absolute', inset: 0, background: 'radial-gradient(circle at 50% 46%, rgba(0,0,0,0) 455px, rgba(0,0,0,.92) 470px)' }); document.getElementById('ui').appendChild(ring);
const ringEdge = document.createElement('div'); Object.assign(ringEdge.style, { position: 'absolute', left: '75px', top: '418px', width: '930px', height: '930px', borderRadius: '50%', border: '6px solid rgba(255,178,36,.55)', boxSizing: 'border-box' }); document.getElementById('ui').appendChild(ringEdge);
const ch0 = chip('TEST D · BACTERIA · SIMPLIFIED · ILLUSTRATIVE', { y: 150, size: 22 });
const chE = chip('BACTERIA EAT THE DIRT → FLAKES', { y: 1520, size: 30, color: '#FFB224', border: '#FFB224' });
const chOn = chip('AIR ON · AMMONIA → NITRATE', { y: 1520, size: 30, color: '#9cd3ff', border: '#9cd3ff' });
const chOff = chip('AIR OFF · NITRATE → NITROGEN GAS', { y: 1520, size: 30, color: '#d9f2ff', border: '#d9f2ff' });
const chAir = chip('THE SAME GAS AS MOST OF OUR AIR', { y: 1610, size: 24 });
const lblA = chip('TEAM 1', { size: 22, color: '#9cd3ff', border: '#9cd3ff' }), lblB = chip('TEAM 2', { size: 22, color: '#d9f2ff', border: '#d9f2ff' });
const m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), v = new THREE.Vector3(), sc = new THREE.Vector3(), e = new THREE.Euler();
const AMM = new THREE.Color('#ffb224'), NIT = new THREE.Color('#5fb4ff');
function screen(p) { const w = p.clone().project(camera); return [(w.x + 1) / 2 * 1080, (1 - w.y) / 2 * 1920]; }
function frame(t) {
  camera.position.set(lerp(.4, 0, t / D), lerp(.2, -.1, t / D), lerp(27, 22.5, sm(t / D))); camera.lookAt(0, 0, 0); camera.fov = 44; camera.updateProjectionMatrix();
  const gather = win(t, .4, 3.8);
  for (let k = 0; k < 3; k++) slime[k].scale.setScalar(lerp(.2, 1.15, win(t, 1.2, 4.2)) * (1 + .03 * Math.sin(t * 2 + k)));
  /* bacteria */
  for (let i = 0; i < NB * 2; i++) { const b = B[i], wig = .06 * Math.sin(t * 3 + b.ph);
    v.copy(b.start).lerp(b.home, sm(cl(gather * 1.1 - hash(i) * .1))); v.x += wig; v.y += .05 * Math.cos(t * 2.3 + b.ph);
    e.set(b.rot.x + t * .4 * (1 - gather), b.rot.y + t * .3, b.rot.z); q.setFromEuler(e);
    m4.compose(v, q, sc.set(1, 1, 1)); (i < NB ? rods : cocci).setMatrixAt(i % NB, m4); }
  rods.instanceMatrix.needsUpdate = cocci.instanceMatrix.needsUpdate = true;
  /* dirt: each piece is eaten at its own moment between .6 and 4.2 s */
  for (let i = 0; i < ND; i++) { const te = .6 + hash(i * 3.1) * 3.6, tgt = B[(i * 7) % (NB * 2)], p0 = new THREE.Vector3((hash(i) - .5) * 10, (hash(i + .3) - .5) * 16, (hash(i + .6) - .5) * 4);
    const k = win(t, te - 1.2, te), s = 1 - win(t, te - .15, te); v.copy(p0).lerp(tgt.start.clone().lerp(tgt.home, sm(cl(gather))), k);
    m4.compose(v, q.setFromEuler(e.set(hash(i) * 6 + t, hash(i + 1) * 6, 0)), sc.set(s, s, s)); dirt.setMatrixAt(i, m4); }
  dirt.instanceMatrix.needsUpdate = true;
  /* ammonia dots around team 1 (floc 0) turn into nitrate while air is on; nitrate travels to team 2 (floc 2) and leaves as N2 after OFF */
  for (let i = 0; i < NN; i++) {
    const a = FL[0].clone().add(new THREE.Vector3(Math.cos(i * 2.4) * (1.3 + hash(i) * .8), Math.sin(i * 2.4) * (1.3 + hash(i) * .8), (hash(i + 2) - .5) * 1.4));
    const bp = FL[2].clone().add(new THREE.Vector3(Math.cos(i * 1.7) * (1.2 + hash(i + 3) * .7), Math.sin(i * 1.7) * (1.2 + hash(i + 3) * .7), (hash(i + 4) - .5) * 1.2));
    const appear = win(t, ON - .6, ON), conv = win(t, ON + .3 + hash(i) * 1.8, ON + .6 + hash(i) * 1.8), travel = win(t, OFF - .2 + hash(i + 5) * .6, OFF + .9 + hash(i + 5) * .6);
    const gasT = OFF + 1.0 + hash(i + 6) * 1.2, gas = win(t, gasT, gasT + .25);
    v.copy(a).lerp(bp, sm(travel)); v.x += .05 * Math.sin(t * 4 + i); const s = appear * (1 - gas);
    dots.setColorAt(i, AMM.clone().lerp(NIT, conv)); m4.compose(v, q.identity(), sc.set(s, s, s)); dots.setMatrixAt(i, m4);
    const rise = Math.max(0, t - gasT); const g = gas * (1 - win(t, gasT + 1.6, gasT + 2.0));
    m4.compose(new THREE.Vector3(bp.x + Math.sin(rise * 5 + i) * .1, bp.y + rise * 3.4, bp.z), q, sc.set(g, g, g)); n2.setMatrixAt(i, m4); }
  dots.instanceMatrix.needsUpdate = n2.instanceMatrix.needsUpdate = true; if (dots.instanceColor) dots.instanceColor.needsUpdate = true;
  /* oxygen bubbles only while the air is on */
  for (let i = 0; i < NO; i++) { const per = 2.4, born = ON - .4 + hash(i) * per + Math.floor((t - ON + .4 - hash(i) * per) / per) * per, age = t - born, alive = age >= 0 && born < OFF && born >= ON - .5;
    if (!alive) { m4.makeScale(0, 0, 0); oxy.setMatrixAt(i, m4); continue; }
    m4.compose(v.set((hash(i + 1) - .5) * 8, -9 + age * 7.5, (hash(i + 2) - .5) * 3), q.identity(), sc.set(.7 + hash(i) * .8, .7 + hash(i) * .8, .7 + hash(i) * .8)); oxy.setMatrixAt(i, m4); }
  oxy.instanceMatrix.needsUpdate = true;
  ch0.set(1); chE.set(win(t, .6, 1) * (1 - win(t, ON - .4, ON - .1))); chOn.set(win(t, ON, ON + .3) * (1 - win(t, OFF - .3, OFF))); chOff.set(win(t, OFF, OFF + .3)); chAir.set(win(t, OFF + 1.4, OFF + 1.8));
  const [ax, ay] = screen(FL[0].clone().add(new THREE.Vector3(0, 1.9, 0))), [bx, by] = screen(FL[2].clone().add(new THREE.Vector3(0, -1.9, 0)));
  lblA.set(win(t, ON + .2, ON + .5) * (1 - win(t, OFF + .4, OFF + .7)), ax, ay); lblB.set(win(t, OFF + .2, OFF + .5), bx, by);
  renderer.render(scene, camera);
}
expose(D, frame);
