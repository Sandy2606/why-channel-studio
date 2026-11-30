/* WHY? engine 3D · molecular world (Three.js). Reusable for chemistry / physics explainers.
   Everything is a pure function of time, so renders are frame-exact and repeatable.

   waterField(THREE, scene, opts) → { group, hero, update(t, s), dipoleOf(i) }
     opts: { n: 60, box: [9, 16, 8], zc: -6, spacing: 3.1, hero: [0, 0, 4], seed: 7 }
       molecules fill a box (half-sizes) centred at z = zc; the hero molecule sits alone at `hero`, nearer the camera
     s (state per frame):
       fieldPhase  phase of the oscillating electric field (radians); field direction = sign(cos)
       fieldAmp    0..1, how strongly the field acts (0 = off)
       temp        0..1, thermal agitation (random rotation + translation grows with it)
       warm        0..1, colour warming of the molecules (energy now in thermal motion)
   Science notes (keep them true when reusing):
     - Geometry: O–H 0.96 Å, H–O–H 104.5°; drawn at a fixed scale (1 unit ≈ 1 Å).
     - Partial charges: δ− on the oxygen side, δ+ on the hydrogen side; the molecule is neutral overall.
     - Response: each dipole is only partly pulled toward the field, with its own lag and amplitude,
       plus random thermal motion. Molecules never rotate in sync and never make a full turn per cycle.
     - The field's real frequency (2.45 GHz) is far too fast to show; on screen it is slowed down,
       and the scene must carry a "simplified · slowed down" label. */
export function waterField(THREE, scene, opts = {}) {
  const n = opts.n || 60, B = opts.box || [9, 16, 8], ZC = opts.zc ?? -6, SP = opts.spacing || 3.1, HP = opts.hero || [0, 0, 4]; let seed = opts.seed || 7;
  const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
  const group = new THREE.Group(); scene.add(group);
  const OH = 0.96, ANG = 104.5 * Math.PI / 180;
  const matO = new THREE.MeshStandardMaterial({ color: 0xC8643C, roughness: .35, metalness: .05, emissive: 0x000000 });
  const matH = new THREE.MeshStandardMaterial({ color: 0xF4F1EA, roughness: .3, metalness: 0, emissive: 0x000000 });
  const gO = new THREE.SphereGeometry(0.5, 32, 24), gH = new THREE.SphereGeometry(0.3, 24, 18), gB = new THREE.CylinderGeometry(.09, .09, OH, 12);
  const matB = new THREE.MeshStandardMaterial({ color: 0xBFB8AA, roughness: .5 });
  const mols = [];
  for (let i = 0; i < n; i++) {
    const m = new THREE.Group();
    const o = new THREE.Mesh(gO, matO.clone()); m.add(o);
    const h1 = new THREE.Mesh(gH, matH.clone()), h2 = new THREE.Mesh(gH, matH.clone());
    /* the dipole points from the O (δ−) toward the H pair (δ+), along +Y in the molecule frame */
    h1.position.set(Math.sin(ANG / 2) * OH, Math.cos(ANG / 2) * OH, 0);
    h2.position.set(-Math.sin(ANG / 2) * OH, Math.cos(ANG / 2) * OH, 0); m.add(h1, h2);
    [h1, h2].forEach(h => { const b = new THREE.Mesh(gB, matB); b.position.copy(h.position).multiplyScalar(.5); b.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), h.position.clone().normalize()); m.add(b); });
    m.scale.setScalar(1.6);
    /* rejection-sample positions in a sphere, keeping a minimum spacing like a liquid */
    let p; const hv = new THREE.Vector3(...HP);
    if (i === 0) p = hv.clone();
    else for (let k = 0; k < 60; k++) {
      p = new THREE.Vector3((rnd() * 2 - 1) * B[0], (rnd() * 2 - 1) * B[1], ZC + (rnd() * 2 - 1) * B[2]);
      if (mols.every(q => q.p0.distanceTo(p) > SP) && p.distanceTo(hv) > 5) break;
    }
    const base = new THREE.Euler(rnd() * 6.28, rnd() * 6.28, rnd() * 6.28);
    mols.push({ m, o, h1, h2, p0: p, base, lag: .35 + rnd() * 1.1, amp: .25 + rnd() * .55, f: [rnd() * 3 + 1.3, rnd() * 3 + 1.1, rnd() * 3 + .9], ph: [rnd() * 6.28, rnd() * 6.28, rnd() * 6.28], tr: [rnd() * 6.28, rnd() * 6.28, rnd() * 6.28] });
    group.add(m);
  }
  /* the hero molecule: the one nearest the camera axis, used for δ+/δ− labels */
  const hero = mols[0];
  const qBase = new THREE.Quaternion(), qAlign = new THREE.Quaternion(), qNoise = new THREE.Quaternion(), up = new THREE.Vector3(0, 1, 0), tmp = new THREE.Vector3();
  const cool = new THREE.Color(0xC8643C), hot = new THREE.Color(0xFFB224), coolH = new THREE.Color(0xF4F1EA), hotH = new THREE.Color(0xFFE2A8);
  function update(t, s) {
    const E = Math.cos(s.fieldPhase);            /* field along world Y: +1 up, −1 down */
    mols.forEach((q, i) => {
      /* lagged, partial response: each molecule sees the field a little late and only part-way */
      const Ei = Math.cos(s.fieldPhase - q.lag) * s.fieldAmp * q.amp;
      qBase.setFromEuler(q.base);
      tmp.set(0, Ei >= 0 ? 1 : -1, 0); qAlign.setFromUnitVectors(up, tmp);
      const pull = Math.min(.85, Math.abs(Ei));  /* never a perfect alignment */
      const qq = qBase.clone().slerp(qAlign, pull);
      const a = .08 + s.temp * .9;               /* thermal rotation noise */
      qNoise.setFromEuler(new THREE.Euler(a * Math.sin(t * q.f[0] + q.ph[0]), a * Math.sin(t * q.f[1] + q.ph[1]), a * Math.sin(t * q.f[2] + q.ph[2])));
      q.m.quaternion.copy(qq.multiply(qNoise));
      const j = .04 + s.temp * .32;              /* thermal translation jitter */
      q.m.position.set(q.p0.x + j * Math.sin(t * (q.f[1] + 1.7) + q.tr[0]), q.p0.y + j * Math.sin(t * (q.f[2] + 1.3) + q.tr[1]), q.p0.z + j * Math.sin(t * (q.f[0] + 1.1) + q.tr[2]));
      const w = Math.min(1, s.warm * (0.6 + 0.4 * Math.sin(i * 1.7 + t * .8) ** 2));
      q.o.material.color.copy(cool).lerp(hot, w * .55); q.o.material.emissive.setRGB(.25 * w, .12 * w, 0);
      [q.h1, q.h2].forEach(h => { h.material.color.copy(coolH).lerp(hotH, w * .6); h.material.emissive.setRGB(.18 * w, .1 * w, .02 * w); });
    });
    return E;
  }
  return { group, hero, update, mols };
}

/* fieldArrows(THREE, scene, opts) → { group, update(E) }: translucent arrows showing the field direction.
   E in −1..1; the arrows flip and fade with it. Always labelled as a slowed-down, simplified field. */
export function fieldArrows(THREE, scene, opts = {}) {
  const group = new THREE.Group(); scene.add(group);
  const mat = new THREE.MeshBasicMaterial({ color: 0xFFB224, transparent: true, opacity: .25, depthWrite: false });
  const cols = opts.cols || 5, rows = opts.rows || 3, sp = opts.spacing || 4.2, z = opts.z || -9;
  const arrows = [];
  for (let c = 0; c < cols; c++) for (let r = 0; r < rows; r++) {
    const a = new THREE.Group();
    const shaft = new THREE.Mesh(new THREE.CylinderGeometry(.07, .07, 2.4, 10), mat); a.add(shaft);
    const head = new THREE.Mesh(new THREE.ConeGeometry(.28, .6, 16), mat); head.position.y = 1.5; a.add(head);
    a.position.set((c - (cols - 1) / 2) * sp, (r - (rows - 1) / 2) * sp * 1.6, z); group.add(a); arrows.push(a);
  }
  function update(E) {
    arrows.forEach(a => { a.scale.y = Math.max(.05, Math.abs(E)); a.rotation.z = E >= 0 ? 0 : Math.PI; });
    mat.opacity = .08 + .3 * Math.abs(E);
  }
  return { group, update };
}
