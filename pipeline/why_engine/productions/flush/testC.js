/* Test C · one SBR tank, cut open (10 s): 0–3.6 AIR ON (bubbles boil up, brown flocs churn) → 3.6 the blowers stop: silence, the
   surface calms → 4–7.8 flocs sink into a sludge blanket, a clearer layer grows on top → 7.8–10 the decanter lowers and draws the clear
   top layer away (the water level drops). Questions: believable settling and a clearer layer. Simplified, illustrative. */
import { THREE, setup, concreteTex, waterTex, waterColor, steelMat, paintMat, cl, sm, win, lerp, hash, chip, fonts, expose } from './world.js';
await fonts();
const { renderer, scene, camera } = setup({ exposure: 1.1, bg: '#0b0c0e', env: .55 });
const D = 10, AIR_OFF = 3.6, DEC0 = 7.8;
/* tank: L (x) 8 × depth (y) 5 × width (z) 3; front wall cut away */
const L = 8, HT = 5, WD = 3, WL0 = 4.4;                 // water level at start
const cMat = new THREE.MeshStandardMaterial({ map: concreteTex({ base: '#8a847a', rep: [3, 2] }), roughness: .88 });
const cut = new THREE.MeshStandardMaterial({ color: '#a39d92', roughness: .95 });
const back = new THREE.Mesh(new THREE.BoxGeometry(L + .8, HT + .4, .4), new THREE.MeshStandardMaterial({ map: concreteTex({ base: '#8e9698', rep: [3, 2], stain: false }), roughness: .85 })); back.position.set(0, HT / 2, -WD / 2 - .2); scene.add(back);
const flo = new THREE.Mesh(new THREE.BoxGeometry(L + .8, .4, WD + .8), cMat); flo.position.set(0, -.2, 0); scene.add(flo);
for (const s of [-1, 1]) { const e = new THREE.Mesh(new THREE.BoxGeometry(.4, HT + .4, WD + .8), cMat); e.position.set(s * (L / 2 + .2), HT / 2, 0); scene.add(e); }
/* cut faces (the section lines a viewer reads as "cut open") */
const lip = new THREE.Mesh(new THREE.BoxGeometry(L + .8, .4, .05), cut); lip.position.set(0, -.2, WD / 2 + .4); scene.add(lip);
for (const s of [-1, 1]) { const f = new THREE.Mesh(new THREE.BoxGeometry(.4, HT + .4, .05), cut); f.position.set(s * (L / 2 + .2), HT / 2, WD / 2 + .4); scene.add(f); }
/* diffuser grid on the floor */
const dMat = paintMat('#3d4a55', .5);
for (let i = 0; i < 9; i++) { const d = new THREE.Mesh(new THREE.CylinderGeometry(.09, .09, WD - .3, 12), dMat); d.rotation.x = Math.PI / 2; d.position.set(-L / 2 + .5 + i * (L - 1) / 8, .1, 0); scene.add(d); }
/* water body: a lower murky volume (sludge zone, shrinks to the blanket) and an upper zone that clears; the top surface */
const murky = new THREE.Mesh(new THREE.BoxGeometry(L - .02, 1, WD - .02), new THREE.MeshStandardMaterial({ color: waterColor(3), transparent: true, opacity: .78, roughness: .6, depthWrite: false }));
const clear = new THREE.Mesh(new THREE.BoxGeometry(L - .02, 1, WD - .02), new THREE.MeshStandardMaterial({ color: waterColor(4), transparent: true, opacity: .32, roughness: .2, depthWrite: false }));
scene.add(murky, clear);
const wt = waterTex({ rep: [4, 2], foam: 1 });
const surf = new THREE.Mesh(new THREE.PlaneGeometry(L - .02, WD - .02, 80, 30), new THREE.MeshStandardMaterial({ color: waterColor(3), roughness: .25, metalness: .05, map: wt, bumpMap: wt, bumpScale: 1, envMapIntensity: 1.6, transparent: true, opacity: .92 }));
surf.rotation.x = -Math.PI / 2; scene.add(surf);
const sp = surf.geometry.attributes.position, sp0 = Float32Array.from(sp.array);
/* the sludge blanket on the floor */
const blanket = new THREE.Mesh(new THREE.BoxGeometry(L - .02, 1, WD - .02), new THREE.MeshStandardMaterial({ map: concreteTex({ base: '#4d3722', rep: [6, 1] }), roughness: 1 })); scene.add(blanket);
/* flocs */
const NFL = 1400, flocG = new THREE.IcosahedronGeometry(.05, 0);
const flocs = new THREE.InstancedMesh(flocG, new THREE.MeshStandardMaterial({ color: '#6b4a2b', roughness: .95 }), NFL); scene.add(flocs);
const fl = []; for (let i = 0; i < NFL; i++) fl.push({ x: (hash(i) - .5) * (L - .4), z: (hash(i + .5) - .5) * (WD - .4) * .9 + .1, y0: .3 + hash(i + .9) * (WL0 - .5), sp: .55 + hash(i + 1.3) * .9, ph: hash(i + 2.1) * 6.28, s: .6 + hash(i + 3.3) * 1.3 });
/* bubbles */
const NBU = 900, bubbles = new THREE.InstancedMesh(new THREE.SphereGeometry(.045, 8, 6), new THREE.MeshStandardMaterial({ color: '#e9f1f2', roughness: .05, metalness: 0, transparent: true, opacity: .7, envMapIntensity: 2 }), NBU); scene.add(bubbles);
/* decanter: a floating trough on two arms, lowered from a gantry */
const dec = new THREE.Group(); scene.add(dec);
const trough = new THREE.Mesh(new THREE.BoxGeometry(L - 1.2, .22, .35), steelMat('#9aa3a8', .35)); dec.add(trough);
for (const s of [-1, 1]) { const arm = new THREE.Mesh(new THREE.CylinderGeometry(.06, .06, 2.2, 10), steelMat('#7c858b', .4)); arm.position.set(s * (L / 2 - .9), 1.1, 0); dec.add(arm); }
const gantry = new THREE.Mesh(new THREE.BoxGeometry(L + 1, .25, .5), paintMat('#2f5f8a', .5)); gantry.position.set(0, HT + .9, 0); scene.add(gantry);
/* clear water leaving through the trough: streaks along +x */
const NSX = 80, draw = new THREE.InstancedMesh(new THREE.CapsuleGeometry(.012, .25, 2, 5), new THREE.MeshStandardMaterial({ color: '#cfe0dc', transparent: true, opacity: .7 }), NSX); scene.add(draw);
/* lights */
const key = new THREE.DirectionalLight('#fff3e2', 2.0); key.position.set(5, 9, 8); scene.add(key);
scene.add(new THREE.HemisphereLight('#c9d6e0', '#2a241c', .7));
const rim = new THREE.PointLight('#9cc7ff', 6, 20); rim.position.set(-5, 3, 4); scene.add(rim);
const ch0 = chip('TEST C · ONE TANK · SIMPLIFIED · ILLUSTRATIVE', { y: 150, size: 22 });
const chOn = chip('AIR ON', { y: 1520, size: 36, color: '#9cd3ff', border: '#9cd3ff' });
const chOff = chip('AIR OFF · SETTLING', { y: 1520, size: 36, color: '#FFB224', border: '#FFB224' });
const chDr = chip('CLEARER WATER DRAWN OFF', { y: 1520, size: 36, color: '#8fe3c4', border: '#8fe3c4' });
const m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), v = new THREE.Vector3(), sc = new THREE.Vector3();
function frame(t) {
  const air = 1 - win(t, AIR_OFF, AIR_OFF + .5);            // blowers spin down quickly
  const settle = win(t, AIR_OFF + .3, DEC0 - .2);           // 0 → 1
  const drawK = win(t, DEC0 + .7, D);                       // decant
  const WL = WL0 - drawK * 1.1;                             // the water level drops while drawing
  const blanketH = lerp(.05, 1.15, settle);
  const sludgeTop = lerp(WL, blanketH + .15, settle);       // top of the murky zone falls to the blanket
  /* camera: slight drift, slight push during settling */
  camera.position.set(lerp(-1.6, -.9, t / D), lerp(3.5, 3.1, t / D), lerp(12.5, 11.3, win(t, 3, 9))); camera.lookAt(lerp(-1.4, -.8, t / D), lerp(2.5, 2.2, t / D), 0); camera.fov = 28; camera.updateProjectionMatrix();
  /* volumes */
  murky.scale.y = Math.max(.01, sludgeTop - blanketH); murky.position.y = (sludgeTop + blanketH) / 2; murky.material.opacity = lerp(.8, .6, settle);
  clear.scale.y = Math.max(.01, WL - sludgeTop); clear.position.y = (WL + sludgeTop) / 2; clear.visible = WL - sludgeTop > .02;
  blanket.scale.y = blanketH; blanket.position.y = blanketH / 2;
  surf.position.y = WL; surf.material.color.copy(waterColor(lerp(3, 3.9, settle)));
  for (let i = 0; i < sp.count; i++) { const x = sp0[i * 3], y = sp0[i * 3 + 1]; sp.setZ(i, air * (.07 * Math.sin(x * 3 + t * 9) * Math.cos(y * 4 - t * 7) + .05 * Math.sin(x * 9 - t * 13)) + (1 - air) * .006 * Math.sin(x * 2 + t)); }
  sp.needsUpdate = true; surf.geometry.computeVertexNormals(); wt.offset.set(t * .3 * air, t * .2 * air);
  /* flocs: churn with the air, then sink at their own speed, compacting into the blanket */
  for (let i = 0; i < NFL; i++) { const f = fl[i];
    const churnY = f.y0 + Math.sin(t * 1.7 * f.sp + f.ph) * .6 * air, churnX = f.x + Math.sin(t * 1.3 + f.ph * 2) * .25 * air;
    const sinkT = cl((t - AIR_OFF - .2) * f.sp / 3.4);
    const yLand = .08 + hash(i + 7.7) * Math.max(.05, blanketH - .1);
    let y = lerp(cl(churnY, .15, WL0 - .15), yLand, sm(sinkT)); y = Math.min(y, WL - .08);
    v.set(churnX, y, f.z); q.setFromEuler(new THREE.Euler(t * f.sp * air + f.ph, f.ph, 0)); const s = f.s * lerp(1, 1.25, settle); sc.set(s, s * .8, s);
    m4.compose(v, q, sc); flocs.setMatrixAt(i, m4); }
  flocs.instanceMatrix.needsUpdate = true;
  /* bubbles: rise from the diffusers; when the air stops none are released, the last ones finish rising */
  for (let i = 0; i < NBU; i++) { const per = .9 + hash(i) * .6, born = Math.floor((t - hash(i + 1) * per) / per) * per + hash(i + 1) * per, age = t - born;
    const alive = born < AIR_OFF && born >= -per && age >= 0; const yy = .15 + age * (3.2 + hash(i + 2) * 1.5);
    if (!alive || yy > WL) { m4.makeScale(0, 0, 0); bubbles.setMatrixAt(i, m4); continue; }
    const col = Math.floor(hash(i + 3) * 9); v.set(-L / 2 + .5 + col * (L - 1) / 8 + Math.sin(age * 6 + i) * .12, yy, (hash(i + 4) - .5) * (WD - .5)); const s = .6 + age * .5;
    m4.compose(v, q.identity(), sc.set(s, s, s)); bubbles.setMatrixAt(i, m4); }
  bubbles.instanceMatrix.needsUpdate = true;
  /* decanter */
  const dk = win(t, DEC0, DEC0 + .8); dec.position.set(0, lerp(HT + 2.2, WL + .02, dk) - (drawK * 0), .2);
  for (let i = 0; i < NSX; i++) { const ph = (hash(i) + t * 1.4) % 1; v.set(lerp(-L / 2 + .8, L / 2 - .8, ph), dec.position.y + .05, .2 + (hash(i + 3) - .5) * .25);
    m4.compose(v, q.setFromAxisAngle(new THREE.Vector3(0, 0, 1), Math.PI / 2), sc.set(1, 1, 1)); if (drawK <= .02) m4.makeScale(0, 0, 0); draw.setMatrixAt(i, m4); }
  draw.instanceMatrix.needsUpdate = true;
  ch0.set(1); chOn.set(win(t, .3, .7) * (1 - win(t, AIR_OFF - .2, AIR_OFF + .1))); chOff.set(win(t, AIR_OFF + .2, AIR_OFF + .6) * (1 - win(t, DEC0 + .3, DEC0 + .6))); chDr.set(win(t, DEC0 + .6, DEC0 + 1));
  renderer.render(scene, camera);
}
expose(D, frame);
