/* WHY? engine 3D · stylised people (Three.js). Units: metres.
   person(THREE, o) → { group, update(t, s), head, hand }
     A clean, faceless "architectural" figure whose clothes match the person in the footage, so a viewer reads
     "that's Ravi" in a cutaway without an uncanny 3D face.
     o: { height: 1.75, skin: 0xB07A55, hair: 0x15110E, top: 0x9EC3E6 (shirt), bottom: 0x3A3D42 (trousers),
          shoes: 0x1B1B1D, bag: 0x1E2A44 (backpack, null for none), lanyard: true, female: false, bun: false,
          handbag: null, seed }
     s (per frame): { look: [yaw, pitch] head turn (rad), breathe: 0..1, arm: 0..1 right arm raised to a button,
                      walk: phase (rad) or null, sway: 0..1 }
   Origin at the feet, facing +z. */
export function person(THREE, o = {}) {
  const H = o.height || 1.75, k = H / 1.75;
  const g = new THREE.Group();
  const M = (c, p = {}) => new THREE.MeshStandardMaterial(Object.assign({ color: c, roughness: .62, metalness: 0 }, p));
  const skin = M(o.skin ?? 0xB07A55, { roughness: .55 }), hairM = M(o.hair ?? 0x15110E, { roughness: .8 }), topM = M(o.top ?? 0x9EC3E6, { roughness: .7 }), botM = M(o.bottom ?? 0x3A3D42, { roughness: .75 }), shoeM = M(o.shoes ?? 0x1B1B1D, { roughness: .4 });
  const cap = (r, len, m) => new THREE.Mesh(new THREE.CapsuleGeometry(r, len, 6, 14), m);
  const add = (m, x, y, z, par = g) => { m.position.set(x * k, y * k, z * k); par.add(m); return m; };
  /* legs (pivots at the hips) */
  const hipL = new THREE.Group(), hipR = new THREE.Group(); add(hipL, -.095, .92, 0); add(hipR, .095, .92, 0);
  const legGeo = o.female && o.skirt ? null : true;
  [hipL, hipR].forEach(h => { const leg = cap(.075 * k, .72 * k, botM); leg.position.y = -.43 * k; h.add(leg); const shoe = new THREE.Mesh(new THREE.BoxGeometry(.1 * k, .07 * k, .26 * k), shoeM); shoe.position.set(0, -.88 * k, .04 * k); h.add(shoe); });
  if (o.kurta) { const k2 = new THREE.Mesh(new THREE.CylinderGeometry(.2 * k, .27 * k, .55 * k, 20), topM); add(k2, 0, .78, 0); }
  /* torso: tapered, shirt colour, belt */
  const torso = new THREE.Mesh(new THREE.CylinderGeometry(.19 * k, .16 * k, .58 * k, 24), topM); torso.scale.z = .68; add(torso, 0, 1.22, 0);
  const chest = new THREE.Mesh(new THREE.SphereGeometry(.2 * k, 24, 14, 0, Math.PI * 2, 0, Math.PI / 2), topM); chest.scale.set(1, .45, .7); add(chest, 0, 1.48, 0);
  if (!o.kurta) { const belt = new THREE.Mesh(new THREE.CylinderGeometry(.163 * k, .163 * k, .04 * k, 24), M(0x141414, { roughness: .35 })); belt.scale.z = .68; add(belt, 0, .95, 0); const pelvis = new THREE.Mesh(new THREE.CylinderGeometry(.165 * k, .17 * k, .14 * k, 24), botM); pelvis.scale.z = .7; add(pelvis, 0, .89, 0); }
  const collar = new THREE.Mesh(new THREE.CylinderGeometry(.06 * k, .075 * k, .06 * k, 16), topM); add(collar, 0, 1.55, 0);
  /* head */
  const headG = new THREE.Group(); add(headG, 0, 1.6, 0);
  const neck = cap(.045 * k, .06 * k, skin); neck.position.y = .02 * k; headG.add(neck);
  const head = new THREE.Mesh(new THREE.SphereGeometry(.105 * k, 28, 20), skin); head.scale.set(.92, 1.12, 1); head.position.y = .15 * k; headG.add(head);
  const nose = new THREE.Mesh(new THREE.SphereGeometry(.018 * k, 10, 8), skin); nose.position.set(0, .14 * k, .1 * k); headG.add(nose);
  [-1, 1].forEach(sx => { const ear = new THREE.Mesh(new THREE.SphereGeometry(.022 * k, 10, 8), skin); ear.scale.set(.5, 1, .8); ear.position.set(sx * .095 * k, .15 * k, 0); headG.add(ear); });
  const hair = new THREE.Mesh(new THREE.SphereGeometry(.112 * k, 28, 16, 0, Math.PI * 2, 0, Math.PI * .55), hairM); hair.scale.set(.95, 1.05, 1.05); hair.position.set(0, .17 * k, -.008 * k); hair.rotation.x = -.18; headG.add(hair);
  if (o.bun) { const bun = new THREE.Mesh(new THREE.SphereGeometry(.05 * k, 14, 10), hairM); bun.position.set(0, .2 * k, -.11 * k); headG.add(bun); }
  if (o.beard) { const b = new THREE.Mesh(new THREE.SphereGeometry(.098 * k, 20, 12, Math.PI * .15, Math.PI * .7, Math.PI * .55, Math.PI * .3), hairM); b.scale.set(.95, 1.1, 1.02); b.position.y = .15 * k; headG.add(b); b.material = M(0x2a211b, { roughness: .9, transparent: true, opacity: .55 }); }
  /* arms (pivots at shoulders) */
  const shL = new THREE.Group(), shR = new THREE.Group(); add(shL, -.23, 1.46, 0); add(shR, .23, 1.46, 0);
  const mkArm = (sh) => { const up = cap(.052 * k, .24 * k, topM); up.position.y = -.15 * k; sh.add(up); const elbow = new THREE.Group(); elbow.position.y = -.3 * k; sh.add(elbow); const fore = cap(.045 * k, .22 * k, o.sleeve === 'short' ? skin : (o.rolled ? skin : topM)); fore.position.y = -.14 * k; elbow.add(fore); const hand = new THREE.Mesh(new THREE.SphereGeometry(.045 * k, 14, 10), skin); hand.scale.set(.8, 1.2, .6); hand.position.y = -.3 * k; elbow.add(hand); return { elbow, hand }; };
  const aL = mkArm(shL), aR = mkArm(shR); shL.rotation.z = -.08; shR.rotation.z = .08;
  /* backpack on both shoulders (or one strap) */
  if (o.bag) { const bm = M(o.bag, { roughness: .7 }); const bag = new THREE.Mesh(new THREE.BoxGeometry(.3 * k, .4 * k, .16 * k), bm); add(bag, 0, 1.24, -.19); const top = cap(.08 * k, .22 * k, bm); top.rotation.z = Math.PI / 2; add(top, 0, 1.44, -.19);
    [-1, 1].forEach(sx => { const st = new THREE.Mesh(new THREE.TorusGeometry(.16 * k, .014 * k, 6, 20, Math.PI), M(0x111827)); st.rotation.set(0, Math.PI / 2, 0); add(st, sx * .12, 1.32, -.04); }); }
  if (o.lanyard) { const ly = new THREE.Mesh(new THREE.TorusGeometry(.11 * k, .006 * k, 5, 24, Math.PI), M(0x1d4ed8)); ly.rotation.set(Math.PI, 0, 0); ly.position.set(0, 1.5 * k, .1 * k); ly.scale.set(1, 1.6, 1); g.add(ly); const card = new THREE.Mesh(new THREE.BoxGeometry(.055 * k, .08 * k, .006 * k), M(0xf5f5f5, { roughness: .3 })); add(card, 0, 1.3, .13); }
  if (o.handbag) { const hb = new THREE.Mesh(new THREE.BoxGeometry(.24 * k, .18 * k, .08 * k), M(o.handbag, { roughness: .45 })); hb.position.set(.05 * k, -.18 * k, 0); aL.elbow.add(hb); }
  g.traverse(m => { if (m.isMesh) { m.castShadow = false; } });
  function update(t, s = {}) {
    const br = (s.breathe ?? 1) * .006 * Math.sin(t * 1.6); torso.scale.x = 1 + br; chest.scale.x = 1 + br;
    const [yaw, pitch] = s.look || [0, 0]; headG.rotation.set(pitch, yaw, 0);
    const sw = (s.sway ?? 1) * .012 * Math.sin(t * .7); g.rotation.z = sw * .3;
    const ar = s.arm || 0; shR.rotation.set(-1.2 * ar, 0, .08 + .25 * ar); aR.elbow.rotation.x = -.9 * ar;
    if (s.walk != null) { const p = s.walk; hipL.rotation.x = .45 * Math.sin(p); hipR.rotation.x = -.45 * Math.sin(p); shL.rotation.x = -.35 * Math.sin(p); shR.rotation.x = .35 * Math.sin(p) - 1.2 * ar; }
    else { hipL.rotation.x = hipR.rotation.x = 0; shL.rotation.x = 0; }
  }
  update(0, {});
  return { group: g, update, head: headG, hand: aR.hand };
}
