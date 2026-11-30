/* WHY? engine 3D · door screen vs wavelength (Three.js). Units: cm.
   doorScreen(THREE, scene, o) → { plate, update(t, s), at(name) }
     A perforated metal screen (plane x = 0; inside of the oven on −x, the room on +x) with ≈ 1 mm holes
     (o.hole 0.1 cm, o.pitch 0.16 cm), a 12.2 cm microwave (2.45 GHz) drawn to the same scale, and light waves.
     s: { wave: 0..1 continuous incoming microwave on the inside, waveT phase speed,
          packet: 0..1 a wave packet that travels in, meets the screen and is reflected back (packetU 0..1 progress),
          light: 0..1 short light waves passing out through the holes }
   Facts drawn: microwave wavelength ≈ 12 cm; door-screen holes ≈ 1 mm (HyperPhysics); visible light ≈ 0.0004–0.0007 mm.
   The screen reflects almost all of the microwave energy; it is not drawn leaking. Light waves are drawn far larger
   than their real size (still labelled with the real figure). */
export function doorScreen(THREE, scene, o = {}) {
  const hole = o.hole || .1, pitch = o.pitch || .16, T = pitch * Math.SQRT2, PW = 116 * T, PH = 80 * T, LAM = 12.2;   /* sizes are whole tiles so a hole sits at the centre */
  const g = new THREE.Group(); scene.add(g);
  const c = document.createElement('canvas'); c.width = c.height = 128; const x = c.getContext('2d'); x.fillStyle = '#fff'; x.fillRect(0, 0, 128, 128); x.fillStyle = '#000';
  const rr = 64 * hole / T; [[64, 64], [0, 0], [128, 0], [0, 128], [128, 128]].forEach(([a, b]) => { x.beginPath(); x.arc(a, b, rr, 0, 6.3); x.fill(); });
  const tex = new THREE.CanvasTexture(c); tex.wrapS = tex.wrapT = THREE.RepeatWrapping; tex.repeat.set(116, 80); tex.anisotropy = 16;
  const mat = new THREE.MeshStandardMaterial({ color: 0x3a3d42, metalness: .85, roughness: .35, alphaMap: tex, alphaTest: .5, side: THREE.DoubleSide });
  const plate = new THREE.Mesh(new THREE.PlaneGeometry(PW, PH), mat); plate.rotation.y = Math.PI / 2; g.add(plate);
  const frameM = new THREE.MeshStandardMaterial({ color: 0x111214, metalness: .5, roughness: .4 });
  [[0, PH / 2 + .6, 0, .5, 1.2, PW + 2.4], [0, -PH / 2 - .6, 0, .5, 1.2, PW + 2.4], [0, 0, PW / 2 + .6, .5, PH, 1.2], [0, 0, -PW / 2 - .6, .5, PH, 1.2]].forEach(([px, py, pz, w, h, d]) => { const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), frameM); m.position.set(px, py, pz); g.add(m); });
  /* microwave ribbon: a tube along a sine, rebuilt each frame (cheap at this size) */
  const wMat = new THREE.MeshStandardMaterial({ color: 0xFFB224, emissive: 0xFF9A10, emissiveIntensity: 1.1, roughness: .4 });
  const rMat = new THREE.MeshStandardMaterial({ color: 0xFFD27A, emissive: 0xFFB040, emissiveIntensity: .8, roughness: .4, transparent: true, opacity: .9 });
  let wMesh = null, rMesh = null;
  const tubeAlong = (pts, m, old) => { if (old) { old.geometry.dispose(); g.remove(old); } if (pts.length < 4) return null; const t = new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), pts.length * 2, .32, 8), m); g.add(t); return t; };
  /* light: small white-gold squiggles through a few holes near the centre */
  const lightGroup = new THREE.Group(); g.add(lightGroup);
  const lMat = new THREE.MeshBasicMaterial({ color: 0xFFF4D6, transparent: true, opacity: 0, blending: THREE.AdditiveBlending, depthWrite: false });
  const lights = []; for (let i = -1; i <= 1; i++) for (let j = -1; j <= 1; j++) {
    const pts = []; for (let k = 0; k <= 40; k++) { const u = k / 40; pts.push(new THREE.Vector3(u * .22 - .11, Math.sin(u * Math.PI * 14) * .007, 0)); }
    const m = new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 120, .0022, 5), lMat); m.userData = { y: i * pitch * 1.414 / 2 * ((i + j) % 2 === 0 ? 1 : 1), z: j * pitch * 1.414 / 2, ph: (i * 7 + j * 3) % 5 * .2 };
    /* align to hole centres of the staggered grid */
    m.userData.y = (i) * pitch / 1.414; m.userData.z = (j + ((i % 2 + 2) % 2) * .5) * pitch * 1.414; lightGroup.add(m); lights.push(m);
  }
  const holeOffset = new THREE.Vector3(0, 0, 0);
  function update(t, s) {
    /* continuous incoming wave on the inside, x from −3λ to the screen */
    const pts = [], rpts = [];
    if ((s.wave || 0) > .01) { const n = 160; for (let i = 0; i <= n; i++) { const xx = -3 * LAM + 3 * LAM * i / n; pts.push(new THREE.Vector3(xx - .2, 3.2 * s.wave * Math.sin(2 * Math.PI * (xx / LAM) - t * (s.waveT || 3)), 0)); } }
    if ((s.packet || 0) > .01) {
      const u = s.packetU || 0, front = -2.2 * LAM + 3.4 * LAM * u; const n = 180;
      for (let i = 0; i <= n; i++) {
        const xx = -3 * LAM + 3 * LAM * i / n;
        /* incident packet centred at `front` (until it reaches the screen), reflected packet mirrored about x = 0 */
        const ci = front, cr = -front; const envI = ci < 0 ? Math.exp(-(((xx - ci) / 5) ** 2)) : 0, envR = cr < 0 ? Math.exp(-(((xx - cr) / 5) ** 2)) : 0;
        const yI = 3.2 * envI * Math.sin(2 * Math.PI * (xx - ci) / LAM), yR = -3.2 * envR * Math.sin(2 * Math.PI * (xx - cr) / LAM);
        if (envI > .02) pts.push(new THREE.Vector3(xx - .2, yI * s.packet, 0)); if (envR > .02) rpts.push(new THREE.Vector3(xx - .2, yR * s.packet, 0));
      }
    }
    wMesh = tubeAlong(pts, wMat, wMesh); rMesh = tubeAlong(rpts, rMat, rMesh);
    lMat.opacity = s.light || 0; lightGroup.visible = (s.light || 0) > .01;
    lights.forEach(m => { const u = ((t * .5 + m.userData.ph) % 1); m.position.set(-.35 + u * .7, m.userData.y, m.userData.z); });
  }
  return { group: g, plate, update, LAM, pitch, hole, holeAt: (i = 0, j = 0) => new THREE.Vector3(.02, i * pitch / 1.414, (j + ((i % 2 + 2) % 2) * .5) * pitch * 1.414) };
}
