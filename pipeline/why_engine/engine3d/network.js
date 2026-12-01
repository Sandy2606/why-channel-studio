/* WHY? engine 3D · hidden-systems network kit (Three.js). Reusable for payments, maps traffic, the internet, logistics. v1.
   A night "data city" where institutions are glass towers and hubs, linked by glowing fibre; a hero packet travels the fibre
   and the camera rides with it. Units: metres-ish (a tower is ~6–14 tall).
   dataCity(THREE, scene, o) → { group, tower(o), hub(o), fiber(points, o), packet(o), glowTex, rnd }
     tower({ x, z, h, w, color, lit }) → { group, top: Vector3, base: Vector3, setGlow(k) }      glass tower with lit floors
     hub({ x, z, r, color })            → { group, centre: Vector3, update(t, k) }                 ringed switch (spins)
     fiber(points, { color, r, opacity }) → { curve, mesh, setGlow(k), at(u) → Vector3, length }   glowing cable on a curve
     packet({ label: '₹15', color })    → { group, set(pos, k, t), lock(k), tick(k) }             the hero: token + halo + trail
   Everything is built from code (no external assets) and keeps materials simple so software renders stay fast. */
export function dataCity(THREE, scene, o = {}) {
  const g = new THREE.Group(); scene.add(g);
  let sd = o.seed || 7; const rnd = () => (sd = (sd * 16807) % 2147483647) / 2147483647;
  const glowTex = (() => { const c = document.createElement('canvas'); c.width = c.height = 128; const x = c.getContext('2d'); const gr = x.createRadialGradient(64, 64, 0, 64, 64, 64); gr.addColorStop(0, 'rgba(255,255,255,1)'); gr.addColorStop(.25, 'rgba(255,255,255,.45)'); gr.addColorStop(1, 'rgba(255,255,255,0)'); x.fillStyle = gr; x.fillRect(0, 0, 128, 128); return new THREE.CanvasTexture(c); })();
  /* ground: dark plate with a faint grid and soft light pools */
  const gc = document.createElement('canvas'); gc.width = gc.height = 1024; const gx = gc.getContext('2d'); gx.fillStyle = '#06080d'; gx.fillRect(0, 0, 1024, 1024);
  gx.strokeStyle = 'rgba(90,120,170,.10)'; gx.lineWidth = 2; for (let i = 0; i <= 1024; i += 32) { gx.beginPath(); gx.moveTo(i, 0); gx.lineTo(i, 1024); gx.stroke(); gx.beginPath(); gx.moveTo(0, i); gx.lineTo(1024, i); gx.stroke(); }
  const gt = new THREE.CanvasTexture(gc); gt.wrapS = gt.wrapT = THREE.RepeatWrapping; gt.repeat.set(8, 8); gt.colorSpace = THREE.SRGBColorSpace; gt.anisotropy = 8;
  const ground = new THREE.Mesh(new THREE.PlaneGeometry(600, 600), new THREE.MeshStandardMaterial({ map: gt, roughness: .85, metalness: .2, color: 0xffffff })); ground.rotation.x = -Math.PI / 2; g.add(ground);
  /* tower facade texture */
  const facade = (tint) => { const c = document.createElement('canvas'); c.width = 256; c.height = 512; const x = c.getContext('2d'); x.fillStyle = '#0b1220'; x.fillRect(0, 0, 256, 512);
    for (let j = 0; j < 32; j++) for (let i = 0; i < 8; i++) { const r = rnd(); if (r < .5) { x.fillStyle = r < .12 ? tint : r < .35 ? '#cfe0ff' : '#ffe3b3'; x.globalAlpha = .35 + rnd() * .55; x.fillRect(i * 32 + 3, j * 16 + 3, 26, 9); } }
    x.globalAlpha = 1; x.fillStyle = 'rgba(160,190,230,.25)'; for (let i = 0; i <= 8; i++) x.fillRect(i * 32, 0, 2, 512);
    const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; };
  function tower(p = {}) {
    const h = p.h || 10, w = p.w || 3.2, col = new THREE.Color(p.color ?? 0x5d86c9); const tg = new THREE.Group(); tg.position.set(p.x || 0, 0, p.z || 0); g.add(tg);
    const ft = facade('#' + col.getHexString());
    const m = new THREE.MeshStandardMaterial({ map: ft, emissiveMap: ft, emissive: 0xffffff, emissiveIntensity: .75 * (p.lit ?? 1), color: 0x22304a, roughness: .2, metalness: .7 });
    const body = new THREE.Mesh(new THREE.BoxGeometry(w, h, w), m); body.position.y = h / 2; tg.add(body);
    const cap = new THREE.Mesh(new THREE.BoxGeometry(w * 1.04, .25, w * 1.04), new THREE.MeshStandardMaterial({ color: col, emissive: col, emissiveIntensity: .6, roughness: .4 })); cap.position.y = h + .12; tg.add(cap);
    const ring = new THREE.Mesh(new THREE.TorusGeometry(w * .95, .06, 8, 48), new THREE.MeshBasicMaterial({ color: col, transparent: true, opacity: 0 })); ring.rotation.x = Math.PI / 2; ring.position.y = .08; tg.add(ring);
    const halo = new THREE.Sprite(new THREE.SpriteMaterial({ map: glowTex, color: col, blending: THREE.AdditiveBlending, depthWrite: false, transparent: true, opacity: 0 })); halo.scale.set(w * 4, w * 4, 1); halo.position.y = h + .6; tg.add(halo);
    return { group: tg, top: new THREE.Vector3(p.x || 0, h + .3, p.z || 0), base: new THREE.Vector3(p.x || 0, .4, p.z || 0), mid: new THREE.Vector3(p.x || 0, h * .55, p.z || 0), h, w,
      setGlow(k) { halo.material.opacity = .9 * k; ring.material.opacity = k; cap.material.emissiveIntensity = .6 + 1.4 * k; m.emissiveIntensity = .75 * (p.lit ?? 1) * (1 + .6 * k); } };
  }
  function hub(p = {}) {
    const col = new THREE.Color(p.color ?? 0xffb224), r = p.r || 5; const hg = new THREE.Group(); hg.position.set(p.x || 0, 0, p.z || 0); g.add(hg);
    const base = new THREE.Mesh(new THREE.CylinderGeometry(r * .9, r, 1.2, 64), new THREE.MeshStandardMaterial({ color: 0x141a24, roughness: .3, metalness: .8 })); base.position.y = .6; hg.add(base);
    const core = new THREE.Mesh(new THREE.CylinderGeometry(r * .35, r * .45, 4.5, 48), new THREE.MeshStandardMaterial({ color: 0x1b2433, emissive: col, emissiveIntensity: .12, roughness: .25, metalness: .8 })); core.position.y = 3.4; hg.add(core);
    const rings = [0, 1, 2].map(i => { const t = new THREE.Mesh(new THREE.TorusGeometry(r * (.6 + i * .18), .09, 10, 96), new THREE.MeshBasicMaterial({ color: col, transparent: true, opacity: .85 })); t.position.y = 2.2 + i * 1.3; t.rotation.x = Math.PI / 2; hg.add(t); return t; });
    const halo = new THREE.Sprite(new THREE.SpriteMaterial({ map: glowTex, color: col, blending: THREE.AdditiveBlending, depthWrite: false, transparent: true, opacity: .5 })); halo.scale.set(r * 5, r * 5, 1); halo.position.y = 3.5; hg.add(halo);
    const light = new THREE.PointLight(col, 10, r * 5, 1.6); light.position.y = 6; hg.add(light);
    return { group: hg, centre: new THREE.Vector3(p.x || 0, 3.4, p.z || 0), r,
      update(t, k = 1) { rings.forEach((m, i) => { m.rotation.z = t * (.4 + i * .25) * (i % 2 ? -1 : 1); m.material.opacity = .45 + .45 * k; }); halo.material.opacity = .15 + .25 * k; core.material.emissiveIntensity = .08 + .22 * k; } };
  }
  function fiber(points, p = {}) {
    const curve = new THREE.CatmullRomCurve3(points.map(v => v.clone ? v.clone() : new THREE.Vector3(...v)), false, 'centripetal');
    const col = new THREE.Color(p.color ?? 0x4f7fd0);
    const mat = new THREE.MeshBasicMaterial({ color: col, transparent: true, opacity: p.opacity ?? .55, blending: THREE.AdditiveBlending, depthWrite: false });
    const mesh = new THREE.Mesh(new THREE.TubeGeometry(curve, Math.max(40, points.length * 30), p.r || .06, 8, false), mat); g.add(mesh);
    return { curve, mesh, length: curve.getLength(), at: u => curve.getPointAt(Math.min(1, Math.max(0, u))), tangent: u => curve.getTangentAt(Math.min(1, Math.max(0, u))),
      setGlow(k) { mat.opacity = (p.opacity ?? .55) * (1 - k) + k * .95; mat.color.copy(col).lerp(new THREE.Color(0xffd27a), k * .8); } };
  }
  function packet(p = {}) {
    const pg = new THREE.Group(); g.add(pg);
    const c = document.createElement('canvas'); c.width = c.height = 256; const x = c.getContext('2d');
    const draw = (lock) => { x.clearRect(0, 0, 256, 256); x.fillStyle = '#FFB224'; x.beginPath(); x.arc(128, 128, 120, 0, 6.3); x.fill(); x.strokeStyle = '#fff1cf'; x.lineWidth = 10; x.stroke();
      x.fillStyle = '#1a1206'; x.font = '900 92px "Archivo Black", sans-serif'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText(p.label || '₹15', 128, 136); };
    draw(); const tex = new THREE.CanvasTexture(c); tex.colorSpace = THREE.SRGBColorSpace;
    const disc = new THREE.Mesh(new THREE.CylinderGeometry(.55, .55, .12, 48), [new THREE.MeshStandardMaterial({ color: 0xe8a21a, metalness: .8, roughness: .3, emissive: 0x6a3d00 }), new THREE.MeshBasicMaterial({ map: tex }), new THREE.MeshBasicMaterial({ map: tex })]);
    disc.rotation.x = Math.PI / 2; pg.add(disc);
    const halo = new THREE.Sprite(new THREE.SpriteMaterial({ map: glowTex, color: 0xffb224, blending: THREE.AdditiveBlending, depthWrite: false, transparent: true, opacity: .9 })); halo.scale.set(2.4, 2.4, 1); pg.add(halo);
    const light = new THREE.PointLight(0xffb224, 12, 9, 1.6); pg.add(light);
    /* lock badge (PIN encrypted) */
    const lc = document.createElement('canvas'); lc.width = lc.height = 128; const lx = lc.getContext('2d');
    const drawLock = (open) => { lx.clearRect(0, 0, 128, 128); lx.fillStyle = '#0d1016'; lx.beginPath(); lx.arc(64, 64, 60, 0, 6.3); lx.fill(); lx.strokeStyle = open ? '#7CE38B' : '#8FC3FF'; lx.lineWidth = 8; lx.stroke();
      lx.strokeStyle = open ? '#7CE38B' : '#8FC3FF'; lx.lineWidth = 9; lx.beginPath(); if (open) lx.arc(52, 52, 16, Math.PI, 2 * Math.PI); else lx.arc(64, 52, 16, Math.PI, 2 * Math.PI); lx.stroke(); lx.fillStyle = open ? '#7CE38B' : '#8FC3FF'; lx.fillRect(42, 52, 44, 34); };
    drawLock(false); const lt = new THREE.CanvasTexture(lc);
    const lock = new THREE.Sprite(new THREE.SpriteMaterial({ map: lt, transparent: true, depthWrite: false })); lock.scale.set(.75, .75, 1); lock.position.set(.6, .55, 0); pg.add(lock);
    let lockOpen = false;
    /* trail: fading sprites behind the packet */
    const N = 22, trail = []; for (let i = 0; i < N; i++) { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: glowTex, color: 0xffb224, blending: THREE.AdditiveBlending, depthWrite: false, transparent: true, opacity: 0 })); g.add(s); trail.push(s); }
    const hist = [];
    return { group: pg, disc,
      set(pos, k = 1, t = 0, face) { pg.position.copy(pos); pg.visible = k > .01; pg.scale.setScalar(Math.max(.001, k)); if (face) { disc.lookAt(face); disc.rotateX(Math.PI / 2); disc.rotateY(Math.PI / 2); }
        hist.unshift(pos.clone()); if (hist.length > N * 2) hist.pop();
        trail.forEach((s, i) => { const h = hist[i * 2]; if (!h || k < .05) { s.material.opacity = 0; return; } s.position.copy(h); const f = 1 - i / N; s.material.opacity = .55 * f * k; s.scale.setScalar(1.6 * f * k + .1); }); },
      resetTrail() { hist.length = 0; },
      lock(k, open) { lock.visible = k > .01; lock.material.opacity = k; if (open !== lockOpen) { lockOpen = open; drawLock(open); lt.needsUpdate = true; } } };
  }
  return { group: g, tower, hub, fiber, packet, glowTex, rnd, ground };
}
