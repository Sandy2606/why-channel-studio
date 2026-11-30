/* WHY? engine 3D · molecular world (Three.js), v2. Reusable for chemistry / physics explainers.
   Everything is a pure function of time, so renders are frame-exact and repeatable.

   waterField(THREE, scene, opts) → { group, hero, update(t, s), mols, heroAtoms() }
     opts: { box: [9, 15, 6] half-sizes, zc: -4, spacing: 3.0, jitter: .55, hero: [0, 0, 4], seed: 7, scale: 1.6 }
       Molecules fill a jittered lattice (a dense liquid with visible gaps); the hero molecule sits at `hero`.
       Instanced (one draw call per atom type), so hundreds of molecules stay fast.
     s (state per frame):
       fieldPhase  phase of the oscillating electric field (radians); field along world Y, E = cos(phase)
       fieldAmp    0..1, how strongly the field acts (0 = off)
       temp        0..1, thermal agitation (random rotation + translation grows with it)
       reveal      0..1, neighbours appear outward from the hero (0 = hero alone)
       energy      0..1, overall thermal glow (amber halo around molecules: energy in motion, NOT the atoms' colour)
       front       radius (Å-units) of the energy front spreading out from the hero (neighbours light up as it passes)
       heroSpin    extra slow turn of the hero alone (for the introduction)
   Colour convention (CPK): oxygen red, hydrogen white, always. Heat is shown by halos, particles and a thermometer.
   Science notes (keep them true when reusing):
     - Geometry: O–H 0.96 Å, H–O–H 104.5°; drawn at a fixed scale.
     - Partial charges: δ− on the oxygen side, δ+ on the hydrogen side; the molecule is neutral overall.
     - Response: each dipole is only partly pulled toward the field, with its own lag and amplitude, plus random thermal
       motion and jostling by neighbours. Molecules never rotate in sync and never make a full turn per cycle.
     - The real field flips 2.45 billion times a second, far too fast to show; on screen it is slowed down and the scene
       must carry a "simplified · slowed down" label. */
export function waterField(THREE, scene, opts = {}) {
  const Bx = opts.box || [9, 15, 6], ZC = opts.zc ?? -4, SP = opts.spacing || 3.0, JT = opts.jitter ?? .55, HP = opts.hero || [0, 0, 4], SC = opts.scale || 1.6; let seed = opts.seed || 7;
  const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
  const group = new THREE.Group(); scene.add(group);
  const OH = 0.96, ANG = 104.5 * Math.PI / 180;
  const hL = new THREE.Vector3(Math.sin(ANG / 2) * OH, Math.cos(ANG / 2) * OH, 0), hR = new THREE.Vector3(-Math.sin(ANG / 2) * OH, Math.cos(ANG / 2) * OH, 0);
  /* lattice positions, hero first */
  const hv = new THREE.Vector3(...HP), pos = [hv.clone()];
  for (let x = -Bx[0]; x <= Bx[0]; x += SP) for (let y = -Bx[1]; y <= Bx[1]; y += SP) for (let z = -Bx[2]; z <= Bx[2]; z += SP) {
    const p = new THREE.Vector3(x + (rnd() - .5) * 2 * JT, y + (rnd() - .5) * 2 * JT, ZC + z + (rnd() - .5) * 2 * JT);
    if (p.distanceTo(hv) < SP * .95) continue; pos.push(p);
  }
  const n = pos.length;
  const matO = new THREE.MeshStandardMaterial({ color: 0xD92B22, roughness: .32, metalness: .05 });
  const matH = new THREE.MeshStandardMaterial({ color: 0xF4F4F2, roughness: .3, metalness: 0 });
  const matB = new THREE.MeshStandardMaterial({ color: 0xC9C4BA, roughness: .45 });
  const gO = new THREE.SphereGeometry(.5, 28, 20), gH = new THREE.SphereGeometry(.3, 20, 14), gB = new THREE.CylinderGeometry(.09, .09, OH, 10);
  const iO = new THREE.InstancedMesh(gO, matO, n), iH = new THREE.InstancedMesh(gH, matH, n * 2), iB = new THREE.InstancedMesh(gB, matB, n * 2);
  [iO, iH, iB].forEach(m => { m.instanceMatrix.setUsage(THREE.DynamicDrawUsage); group.add(m); });
  /* halos: additive amber glow per molecule (thermal energy), drawn as points */
  const sc = document.createElement('canvas'); sc.width = sc.height = 64; const sx = sc.getContext('2d'); const sg = sx.createRadialGradient(32, 32, 0, 32, 32, 32);
  sg.addColorStop(0, 'rgba(255,200,90,.9)'); sg.addColorStop(.45, 'rgba(255,150,30,.35)'); sg.addColorStop(1, 'rgba(255,120,0,0)'); sx.fillStyle = sg; sx.fillRect(0, 0, 64, 64);
  const hg = new THREE.BufferGeometry(); hg.setAttribute('position', new THREE.BufferAttribute(new Float32Array(n * 3), 3)); hg.setAttribute('color', new THREE.BufferAttribute(new Float32Array(n * 3), 3));
  const halos = new THREE.Points(hg, new THREE.PointsMaterial({ size: 7.5 * SC / 1.6, depthTest: false, map: new THREE.CanvasTexture(sc), vertexColors: true, transparent: false, depthWrite: false, blending: THREE.AdditiveBlending, sizeAttenuation: true }));
  halos.renderOrder = -1;   /* drawn first: the glow sits around and behind the atoms, never tinting them */
  group.add(halos);
  const mols = pos.map((p, i) => ({ p0: p, d: p.distanceTo(hv), base: new THREE.Euler(rnd() * 6.28, rnd() * 6.28, rnd() * 6.28), lag: .35 + rnd() * 1.2, amp: .3 + rnd() * .6,
    f: [rnd() * 3 + 1.3, rnd() * 3 + 1.1, rnd() * 3 + .9], ph: [rnd() * 6.28, rnd() * 6.28, rnd() * 6.28], tr: [rnd() * 6.28, rnd() * 6.28, rnd() * 6.28], q: new THREE.Quaternion(), wp: new THREE.Vector3(), e: 0 }));
  mols[0].base.set(0, 0, .35); mols[0].amp = .85; mols[0].lag = .5;
  /* hero atom handles (world positions are updated every frame) */
  const hero = { o: new THREE.Object3D(), h1: new THREE.Object3D(), h2: new THREE.Object3D(), p0: hv, mol: mols[0] }; group.add(hero.o, hero.h1, hero.h2);
  const qAlign = new THREE.Quaternion(), qNoise = new THREE.Quaternion(), up = new THREE.Vector3(0, 1, 0), tmp = new THREE.Vector3(), M = new THREE.Matrix4(), Ma = new THREE.Matrix4(), S1 = new THREE.Vector3(), V0 = new THREE.Vector3(), Qb = new THREE.Quaternion(), Eu = new THREE.Euler();
  const sm = x => x <= 0 ? 0 : x >= 1 ? 1 : x * x * (3 - 2 * x);
  function update(t, s) {
    const amp = s.fieldAmp || 0, temp = s.temp || 0, reveal = s.reveal ?? 1, front = s.front ?? -1, energy = s.energy || 0;
    const HPa = hg.attributes.position.array, HC = hg.attributes.color.array; const Rmax = Math.max(...[Bx[0], Bx[1]]) * 1.5;
    mols.forEach((q, i) => {
      const vis = i === 0 ? 1 : sm((reveal * (Rmax + 6) - q.d) / 5);
      const Ei = Math.cos((s.fieldPhase || 0) - q.lag) * amp * q.amp;
      Qb.setFromEuler(q.base); if (i === 0 && s.heroSpin) { Eu.set(0, s.heroSpin, 0); Qb.premultiply(qNoise.setFromEuler(Eu)); }
      tmp.set(0, Ei >= 0 ? 1 : -1, 0); qAlign.setFromUnitVectors(up, tmp);
      const pull = Math.min(.85, Math.abs(Ei));
      q.q.copy(Qb).slerp(qAlign, pull);
      const a = .07 + temp * .95; Eu.set(a * Math.sin(t * q.f[0] + q.ph[0]), a * Math.sin(t * q.f[1] + q.ph[1]), a * Math.sin(t * q.f[2] + q.ph[2])); qNoise.setFromEuler(Eu); q.q.multiply(qNoise);
      const j = (.04 + temp * .45) * (i === 0 ? .6 : 1);
      q.wp.set(q.p0.x + j * Math.sin(t * (q.f[1] + 1.7) + q.tr[0]), q.p0.y + j * Math.sin(t * (q.f[2] + 1.3) + q.tr[1]), q.p0.z + j * Math.sin(t * (q.f[0] + 1.1) + q.tr[2]));
      const scl = SC * vis; S1.set(scl, scl, scl); M.compose(q.wp, q.q, S1); iO.setMatrixAt(i, M);
      [hL, hR].forEach((h, k) => {
        V0.copy(h).applyQuaternion(q.q).multiplyScalar(scl).add(q.wp); Ma.compose(V0, q.q, S1); iH.setMatrixAt(i * 2 + k, Ma);
        V0.copy(h).multiplyScalar(.5).applyQuaternion(q.q).multiplyScalar(scl).add(q.wp); tmp.copy(h).normalize().applyQuaternion(q.q); Qb.setFromUnitVectors(up, tmp); Ma.compose(V0, Qb, S1); iB.setMatrixAt(i * 2 + k, Ma);
      });
      /* thermal glow: global energy plus the spreading front from the hero */
      const fe = front < 0 ? 0 : sm((front - q.d) / 4) * .9;
      const e = vis * Math.min(1, energy * (.55 + .45 * Math.sin(i * 2.1 + t * 1.3) ** 2) + fe * (1 - energy * .5));
      q.e = e; HPa.set([q.wp.x, q.wp.y, q.wp.z], i * 3); HC.set([e * .95, e * .55, e * .12], i * 3);
      if (i === 0) { hero.o.position.copy(q.wp); hero.h1.position.copy(hL).applyQuaternion(q.q).multiplyScalar(scl).add(q.wp); hero.h2.position.copy(hR).applyQuaternion(q.q).multiplyScalar(scl).add(q.wp); }
    });
    iO.instanceMatrix.needsUpdate = iH.instanceMatrix.needsUpdate = iB.instanceMatrix.needsUpdate = true; hg.attributes.position.needsUpdate = hg.attributes.color.needsUpdate = true;
    return Math.cos(s.fieldPhase || 0) * amp;
  }
  return { group, hero, update, mols, count: n };
}

/* fieldLines(THREE, scene, opts) → { group, update(E, k, S) }  S: chevron offset, pass C·sin(fieldPhase) so they swing with the field
   Vertical field lines across the scene with chevrons that flow in the field's direction (E > 0 up, E < 0 down) and
   brighten with |E|. Reads as "an electric field that keeps flipping". opts: { cols: 7, spacing: 4.2, z: -12, h: 60 } */
export function fieldLines(THREE, scene, opts = {}) {
  const group = new THREE.Group(); scene.add(group);
  const cols = opts.cols || 7, sp = opts.spacing || 4.2, z = opts.z ?? -12, h = opts.h || 60;
  const mat = new THREE.ShaderMaterial({
    uniforms: { uE: { value: 0 }, uK: { value: 0 }, uS: { value: 0 } }, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending,
    vertexShader: 'varying vec2 vU; void main(){ vU = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position,1.); }',
    fragmentShader: `uniform float uE, uK, uS; varying vec2 vU;
      void main(){
        float x = abs(vU.x - .5) * 2.;
        float y = vU.y * 22. - uS;                                   /* chevrons move with the field */
        float f = fract(y);
        float chev = smoothstep(.12, 0., abs(f - .5 - x * .35 * sign(uE + 1e-4) * -1.)) ;
        float core = smoothstep(.22, 0., x);
        float a = uK * (core * (.25 + .55 * abs(uE)) + chev * smoothstep(1., .2, x) * .9 * abs(uE));
        a *= smoothstep(0., .12, vU.y) * smoothstep(1., .88, vU.y);
        gl_FragColor = vec4(vec3(1., .72, .18) * a, a);
      }` });
  const lines = []; for (let c = 0; c < cols; c++) { const m = new THREE.Mesh(new THREE.PlaneGeometry(1.4, h), mat); m.position.set((c - (cols - 1) / 2) * sp, 0, z); group.add(m); lines.push(m); }
  return { group, lines, update(E, k, S) { mat.uniforms.uE.value = E; mat.uniforms.uK.value = k; mat.uniforms.uS.value = S; group.visible = k > .01; } };
}
