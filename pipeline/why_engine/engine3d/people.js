/* WHY? engine 3D · stylised people (Three.js). Units: metres. v2.
   person(THREE, o) → { group, update(t, s), head, hand, ghost(k) }
     A clean "architectural" figure whose clothes match the person in the footage, so a viewer reads "that's Ravi" in a
     cutaway. v2: sculpted lathe torso (shoulders, chest, waist), tapered limbs with knees and elbows, mitten hands,
     rounded shoes, a shaped head with jaw, hair, ears and quiet facial features (brows, eyes, nose, mouth).
     o: { height: 1.75, skin: 0xB07A55, hair: 0x15110E, top: 0x9EC3E6 (shirt), bottom: 0x3A3D42 (trousers),
          shoes: 0x1B1B1D, bag: 0x1E2A44 (backpack, null for none), lanyard: true, kurta: false, bun: false,
          handbag: null, beard: false, rolled: false }
     s (per frame): { look: [yaw, pitch], breathe: 0..1, arm: 0..1 right arm raised to a button,
                      walk: phase (rad) or null, sway: 0..1 }
     ghost(k): 0 = solid figure, 1 = a pale translucent silhouette (keeps the person in frame while machinery is the
               subject of the shot).
   Origin at the feet, facing +z. For hero close-ups prefer a licensed rigged human model (see playbook notes). */
export function person(THREE, o = {}) {
  const H = o.height || 1.75, k = H / 1.75;
  const g = new THREE.Group();
  const mats = [];
  const M = (c, p = {}) => { const m = new THREE.MeshStandardMaterial(Object.assign({ color: c, roughness: .62, metalness: 0 }, p)); m.userData.c0 = new THREE.Color(c); mats.push(m); return m; };
  const skin = M(o.skin ?? 0xB07A55, { roughness: .5 }), hairM = M(o.hair ?? 0x15110E, { roughness: .75 }), topM = M(o.top ?? 0x9EC3E6, { roughness: .78 }),
    botM = M(o.bottom ?? 0x3A3D42, { roughness: .8 }), shoeM = M(o.shoes ?? 0x1B1B1D, { roughness: .35, metalness: .1 }), featM = M(0x2a1d16, { roughness: .6 });
  const add = (m, x, y, z, par = g) => { m.position.set(x * k, y * k, z * k); par.add(m); return m; };
  const lathe = (pts, m, seg = 28) => new THREE.Mesh(new THREE.LatheGeometry(pts.map(([r, y]) => new THREE.Vector2(r * k, y * k)), seg), m);
  const taper = (r0, r1, len, m) => { const c = new THREE.Mesh(new THREE.CapsuleGeometry((r0 + r1) / 2 * k, len * k, 6, 16), m); const p = c.geometry.attributes.position; for (let i = 0; i < p.count; i++) { const y = p.getY(i) / (len * k + (r0 + r1) * k); const s = (r0 + (r1 - r0) * (.5 - y)) / ((r0 + r1) / 2); p.setX(i, p.getX(i) * s); p.setZ(i, p.getZ(i) * s); } c.geometry.computeVertexNormals(); return c; };
  /* legs: thigh + shin with a knee, rounded shoe */
  const hipL = new THREE.Group(), hipR = new THREE.Group(); add(hipL, -.092, .93, 0); add(hipR, .092, .93, 0);
  [hipL, hipR].forEach(h => { const th = taper(.083, .062, .36, botM); th.position.y = -.22 * k; h.add(th); const knee = new THREE.Group(); knee.position.y = -.45 * k; h.add(knee); const sh = taper(.058, .046, .34, botM); sh.position.y = -.2 * k; knee.add(sh);
    const shoe = new THREE.Mesh(new THREE.SphereGeometry(.07 * k, 18, 12), shoeM); shoe.scale.set(.75, .5, 1.75); shoe.position.set(0, -.44 * k, .045 * k); knee.add(shoe); const sole = new THREE.Mesh(new THREE.BoxGeometry(.1 * k, .018 * k, .25 * k), M(0x0c0c0c)); sole.position.set(0, -.465 * k, .045 * k); knee.add(sole); h.userData.knee = knee; });
  /* torso: one sculpted lathe (hips → waist → chest → shoulders), flattened front-to-back */
  const torso = lathe(o.kurta ? [[.0, .5], [.23, .5], [.2, .78], [.16, .98], [.185, 1.2], [.2, 1.38], [.17, 1.48], [.08, 1.55], [0, 1.56]]
    : [[0, .93], [.158, .93], [.155, 1.02], [.172, 1.2], [.19, 1.35], [.185, 1.43], [.13, 1.5], [0, 1.52]], topM);
  torso.scale.z = .64; g.add(torso);
  if (!o.kurta) { const pelvis = lathe([[0, .76], [.15, .76], [.172, .84], [.168, .95], [0, .95]], botM); pelvis.scale.z = .78; g.add(pelvis); }
  if (!o.kurta) { const belt = new THREE.Mesh(new THREE.CylinderGeometry(.168 * k, .168 * k, .035 * k, 28), M(0x151515, { roughness: .3, metalness: .3 })); belt.scale.z = .62; add(belt, 0, .945, 0);
    const placket = new THREE.Mesh(new THREE.BoxGeometry(.018 * k, .5 * k, .004 * k), M(new THREE.Color(o.top ?? 0x9EC3E6).multiplyScalar(.85).getHex())); add(placket, 0, 1.2, .116); }
  const collar = lathe([[.07, 1.48], [.074, 1.51], [.058, 1.545], [.0, 1.545]], topM, 20); collar.scale.z = .9; g.add(collar);
  /* head: skull + jaw, neck, ears, hair, features */
  const headG = new THREE.Group(); add(headG, 0, 1.47, 0);
  const neck = taper(.05, .048, .06, skin); neck.position.y = .04 * k; headG.add(neck);
  const skull = new THREE.Mesh(new THREE.SphereGeometry(.1 * k, 32, 24), skin); skull.scale.set(.88, 1.06, 1); skull.position.set(0, .2 * k, -.005 * k); headG.add(skull);
  const jaw = new THREE.Mesh(new THREE.SphereGeometry(.082 * k, 28, 18), skin); jaw.scale.set(.9, .95, .95); jaw.position.set(0, .15 * k, .015 * k); headG.add(jaw);
  const nose = new THREE.Mesh(new THREE.ConeGeometry(.016 * k, .045 * k, 10), skin); nose.rotation.x = Math.PI / 2 - .3; nose.position.set(0, .185 * k, .098 * k); headG.add(nose);
  [-1, 1].forEach(sx => { const ear = new THREE.Mesh(new THREE.SphereGeometry(.022 * k, 12, 8), skin); ear.scale.set(.45, 1, .75); ear.position.set(sx * .09 * k, .19 * k, -.005 * k); headG.add(ear);
    const eye = new THREE.Mesh(new THREE.SphereGeometry(.011 * k, 10, 8), featM); eye.scale.set(1.3, .8, .5); eye.position.set(sx * .033 * k, .205 * k, .088 * k); headG.add(eye);
    const brow = new THREE.Mesh(new THREE.CapsuleGeometry(.005 * k, .026 * k, 3, 6), hairM); brow.rotation.z = Math.PI / 2 + sx * .12; brow.position.set(sx * .034 * k, .228 * k, .09 * k); headG.add(brow); });
  const mouth = new THREE.Mesh(new THREE.CapsuleGeometry(.004 * k, .024 * k, 3, 6), M(0x7a3f32, { roughness: .6 })); mouth.rotation.z = Math.PI / 2; mouth.position.set(0, .135 * k, .088 * k); headG.add(mouth);
  const hair = new THREE.Mesh(new THREE.SphereGeometry(.106 * k, 32, 18, 0, Math.PI * 2, 0, Math.PI * .5), hairM); hair.scale.set(.92, 1.0, 1.06); hair.position.set(0, .215 * k, -.012 * k); hair.rotation.x = -.22; headG.add(hair);
  const quiff = new THREE.Mesh(new THREE.SphereGeometry(.05 * k, 16, 10), hairM); quiff.scale.set(1.5, .55, 1); quiff.position.set(0, .29 * k, .045 * k); headG.add(quiff);
  if (o.bun) { const bun = new THREE.Mesh(new THREE.SphereGeometry(.048 * k, 16, 12), hairM); bun.position.set(0, .23 * k, -.11 * k); headG.add(bun); const back = new THREE.Mesh(new THREE.SphereGeometry(.1 * k, 24, 14), hairM); back.scale.set(.95, 1.05, .9); back.position.set(0, .19 * k, -.03 * k); headG.add(back); }
  if (o.beard) { const b = new THREE.Mesh(new THREE.SphereGeometry(.084 * k, 20, 12, Math.PI * .15, Math.PI * .7, Math.PI * .55, Math.PI * .3), M(0x2a211b, { roughness: .9, transparent: true, opacity: .6 })); b.position.set(0, .15 * k, .016 * k); headG.add(b); }
  /* arms: tapered upper + forearm with an elbow, mitten hands */
  const shL = new THREE.Group(), shR = new THREE.Group(); add(shL, -.205, 1.41, 0); add(shR, .205, 1.41, 0);
  const mkArm = (sh, side) => { const cap = new THREE.Mesh(new THREE.SphereGeometry(.058 * k, 16, 12), topM); sh.add(cap); const up = taper(.055, .045, .22, topM); up.position.y = -.15 * k; sh.add(up); const elbow = new THREE.Group(); elbow.position.y = -.29 * k; sh.add(elbow);
    const fore = taper(.044, .034, .2, o.rolled ? skin : topM); fore.position.y = -.13 * k; elbow.add(fore); if (!o.rolled && !o.kurta) { const cuff = new THREE.Mesh(new THREE.CylinderGeometry(.037 * k, .037 * k, .03 * k, 14), topM); cuff.position.y = -.25 * k; elbow.add(cuff); }
    const hand = new THREE.Mesh(new THREE.SphereGeometry(.042 * k, 16, 12), skin); hand.scale.set(.62, 1.25, .95); hand.position.y = -.3 * k; elbow.add(hand); const thumb = new THREE.Mesh(new THREE.CapsuleGeometry(.012 * k, .03 * k, 3, 6), skin); thumb.position.set(side * -.012 * k, -.285 * k, .03 * k); thumb.rotation.x = .5; elbow.add(thumb); return { elbow, hand }; };
  const aL = mkArm(shL, -1), aR = mkArm(shR, 1); shL.rotation.z = -.07; shR.rotation.z = .07;
  if (o.bag) { const bm = M(o.bag, { roughness: .72 }); const bag = new THREE.Mesh(new THREE.CapsuleGeometry(.13 * k, .2 * k, 6, 14), bm); bag.scale.set(1.05, 1, .55); add(bag, 0, 1.2, -.18);
    const pocket = new THREE.Mesh(new THREE.CapsuleGeometry(.09 * k, .06 * k, 5, 10), M(new THREE.Color(o.bag).multiplyScalar(.8).getHex(), { roughness: .8 })); pocket.scale.set(1, 1, .4); add(pocket, 0, 1.1, -.255);
    [-1, 1].forEach(sx => { const st = new THREE.Mesh(new THREE.TorusGeometry(.17 * k, .013 * k, 6, 24, Math.PI * .95), M(0x111827)); st.rotation.set(0, Math.PI / 2, 0); st.scale.set(1, 1.2, .9); add(st, sx * .11, 1.27, -.03); }); }
  if (o.lanyard) { const ly = new THREE.Mesh(new THREE.TorusGeometry(.1 * k, .006 * k, 5, 24, Math.PI), M(0x1d4ed8)); ly.rotation.set(Math.PI, 0, 0); ly.position.set(0, 1.49 * k, .085 * k); ly.scale.set(.9, 1.7, 1); g.add(ly); const card = new THREE.Mesh(new THREE.BoxGeometry(.055 * k, .08 * k, .006 * k), M(0xf5f5f5, { roughness: .3 })); add(card, 0, 1.28, .118); }
  if (o.handbag) { const hb = new THREE.Mesh(new THREE.BoxGeometry(.24 * k, .18 * k, .08 * k), M(o.handbag, { roughness: .45 })); hb.position.set(.05 * k, -.18 * k, 0); aL.elbow.add(hb); }
  g.traverse(m => { if (m.isMesh) { m.castShadow = true; m.receiveShadow = false; } });
  const ghostC = new THREE.Color(0xBFD7F2); let gk = -1;
  function ghost(kk) { if (kk === gk) return; gk = kk; mats.forEach(m => { m.color.copy(m.userData.c0).lerp(ghostC, kk * .8); m.transparent = kk > .001; m.opacity = 1 - .72 * kk; m.depthWrite = kk < .5; m.emissive.copy(ghostC).multiplyScalar(.35 * kk); m.needsUpdate = true; }); g.traverse(m => { if (m.isMesh) m.castShadow = kk < .5; }); }
  function update(t, s = {}) {
    const br = (s.breathe ?? 1) * .006 * Math.sin(t * 1.6); torso.scale.x = 1 + br;
    const [yaw, pitch] = s.look || [0, 0]; headG.rotation.set(pitch, yaw, 0);
    const sw = (s.sway ?? 1) * .012 * Math.sin(t * .7); g.rotation.z = sw * .3;
    const ar = s.arm || 0; shR.rotation.set(-1.15 * ar, 0, .07 + .2 * ar); aR.elbow.rotation.x = -1.0 * ar; aL.elbow.rotation.x = -.12;
    if (s.walk != null) { const p = s.walk; hipL.rotation.x = .42 * Math.sin(p); hipR.rotation.x = -.42 * Math.sin(p); hipL.userData.knee.rotation.x = .5 * Math.max(0, -Math.sin(p)); hipR.userData.knee.rotation.x = .5 * Math.max(0, Math.sin(p)); shL.rotation.x = -.32 * Math.sin(p); shR.rotation.x = .32 * Math.sin(p) - 1.15 * ar; }
    else { hipL.rotation.x = hipR.rotation.x = 0; hipL.userData.knee.rotation.x = hipR.userData.knee.rotation.x = 0; shL.rotation.x = 0; }
    if (s.ghost != null) ghost(s.ghost);
  }
  update(0, {});
  return { group: g, update, ghost, head: headG, hand: aR.hand };
}
