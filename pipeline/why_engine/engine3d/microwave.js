/* WHY? engine 3D · microwave oven cutaway (Three.js). Units: 1 = 1 cm.
   microwaveRig(THREE, scene) → { group, parts, points, update(t, s) }
     s: { side: 0..1   right-side casing turns to glass (0 = solid, 1 = see-through)
          current: 0..1 electricity pulses flowing plug → transformer → magnetron
          glow: 0..1    magnetron anode/antenna glow
          waves: 0..1   microwave packets travelling down the waveguide into the cavity
          bounce: 0..1  packets reflecting around the cooking chamber
          spin: radians turntable angle }
   Layout follows a typical countertop oven (simplified, not one specific model):
     cooking chamber on the left; on the right, behind the control panel, the high-voltage transformer
     and capacitor at the bottom, the magnetron (anode block with cooling fins between two ring magnets,
     filter box with terminals, antenna dome) bolted onto a rectangular waveguide that runs up the
     outside of the chamber's right wall and feeds it through a port covered by a mica plate. */
export function microwaveRig(THREE, scene) {
  const g = new THREE.Group(); scene.add(g);
  const M = (c, o = {}) => new THREE.MeshStandardMaterial(Object.assign({ color: c, roughness: .45, metalness: .3 }, o));
  const box = (w, h, d, m, x, y, z, par = g) => { const b = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m); b.position.set(x, y, z); par.add(b); return b; };
  const cyl = (rt, rb, h, m, x, y, z, rot, par = g, seg = 40) => { const c = new THREE.Mesh(new THREE.CylinderGeometry(rt, rb, h, seg), m); c.position.set(x, y, z); if (rot) c.rotation.set(...rot); par.add(c); return c; };
  const W = 50, H = 30, D = 40, CW = 33;                 /* outer size; chamber width */
  const steel = M(0x34383D, { roughness: .3, metalness: .7 }), steelIn = M(0xB9BEC4, { roughness: .5, metalness: .5 });
  const glassMat = new THREE.MeshPhysicalMaterial({ color: 0x9EC9FF, transparent: true, opacity: .1, roughness: .1, metalness: 0, depthWrite: false });
  /* outer casing: top, back, left, bottom stay; the right side is the one that turns to glass */
  const casing = new THREE.Group(); g.add(casing);
  box(W, .8, D, steel, 0, H / 2, 0, casing); box(W, .8, D, steel, 0, -H / 2, 0, casing); box(W, H, .8, steel, 0, 0, -D / 2, casing); box(.8, H, D, steel, -W / 2, 0, 0, casing);
  const sideMat = M(0x2A2D31, { roughness: .35, metalness: .6, transparent: true, opacity: 1 }); const side = box(.8, H, D, sideMat, W / 2, 0, 0, casing);
  const topMat = M(0x2A2D31, { roughness: .7, metalness: .3, transparent: true, opacity: 1 }); casing.children[0].material = topMat;
  /* front: door with dotted mesh window over the chamber, control panel on the right */
  const front = new THREE.Group(); g.add(front);
  const doorMat = M(0x141518, { roughness: .25, metalness: .4, transparent: true, opacity: 1 });
  box(CW + 2, H, .8, doorMat, -W / 2 + (CW + 2) / 2, 0, D / 2, front);
  const dc = document.createElement('canvas'); dc.width = dc.height = 64; const dx = dc.getContext('2d'); dx.fillStyle = '#0c0c0d'; dx.fillRect(0, 0, 64, 64); dx.fillStyle = '#ffb35a';
  for (let i = 0; i < 8; i++) for (let j = 0; j < 8; j++) { dx.beginPath(); dx.arc(4 + i * 8, 4 + j * 8, 2.2, 0, 6.3); dx.fill(); }
  const dt = new THREE.CanvasTexture(dc); dt.wrapS = dt.wrapT = THREE.RepeatWrapping; dt.repeat.set(26, 18); dt.anisotropy = 8;
  const winMat = new THREE.MeshStandardMaterial({ map: dt, emissiveMap: dt, emissive: 0xFFB060, emissiveIntensity: .5, roughness: .3 });
  box(CW - 6, H - 8, .3, winMat, -W / 2 + (CW + 2) / 2, 0, D / 2 + .45, front);
  box(W - CW - 2, H, .8, M(0x1C1E22, { transparent: true, opacity: 1 }), W / 2 - (W - CW - 2) / 2, 0, D / 2, front);
  /* chamber interior (visible through the glass side and window) */
  const cx = -W / 2 + CW / 2 + 1;
  const chamber = new THREE.Group(); g.add(chamber);
  box(CW - 1, .3, D - 3, steelIn, cx, -H / 2 + 1.5, 0, chamber); const ceilMat = M(0xB9BEC4, { roughness: .5, metalness: .5, transparent: true, opacity: 1 }); box(CW - 1, .3, D - 3, ceilMat, cx, H / 2 - 1.5, 0, chamber);
  box(CW - 1, H - 3, .3, steelIn, cx, 0, -D / 2 + 1.5, chamber); box(.3, H - 3, D - 3, steelIn, -W / 2 + 1.5, 0, 0, chamber);
  const inner = box(.3, H - 3, D - 3, M(0xB9BEC4, { roughness: .5, metalness: .5, transparent: true, opacity: .35 }), cx + CW / 2 - .5, 0, 0, chamber);
  const plate = cyl(13, 13, .5, new THREE.MeshPhysicalMaterial({ color: 0xDDE8F0, transparent: true, opacity: .45, roughness: .05 }), cx, -H / 2 + 2.4, 0, null, chamber, 64);
  const bowl = new THREE.Group(); bowl.position.set(cx, -H / 2 + 2.7, 0); chamber.add(bowl);
  const bw = new THREE.Mesh(new THREE.CylinderGeometry(7.5, 4.5, 5, 48, 1, true), M(0xF4F1EA, { roughness: .3, metalness: 0, side: THREE.DoubleSide })); bw.position.y = 2.5; bowl.add(bw);
  const rice = cyl(7.2, 7.2, .8, M(0xE7A04A, { roughness: .9, metalness: 0 }), 0, 4.4, 0, null, bowl); rice.scale.y = 1;
  const lamp = new THREE.PointLight(0xFFC070, 0, 60); lamp.position.set(cx, H / 2 - 4, 4); chamber.add(lamp);
  /* waveguide: rectangular duct up the outside of the chamber's right wall, feeding a mica-covered port near the top */
  const wgX = cx + CW / 2 + 1.6, wgMat = M(0x9EA4AA, { roughness: .4, metalness: .7, transparent: true, opacity: .55, depthWrite: false });
  box(3.2, 20, 9, wgMat, wgX, 1, 4, g);
  box(.2, 6, 7, M(0xC9A56A, { roughness: .6, metalness: 0 }), cx + CW / 2 - .2, 7, 4, g);           /* mica cover on the port */
  /* magnetron, bolted on the waveguide's outer face, antenna pointing into the duct */
  const mag = new THREE.Group(); mag.position.set(wgX + 6.2, -3, 4); mag.rotation.z = Math.PI / 2; g.add(mag);
  const copper = M(0xB8733A, { roughness: .35, metalness: .9, emissive: 0x000000 }), alu = M(0xC9CED3, { roughness: .35, metalness: .85 }), ferrite = M(0x3B3E42, { roughness: .7, metalness: .2 });
  const anode = cyl(2.6, 2.6, 4.4, copper, 0, 0, 0, null, mag);
  const fins = []; for (let i = 0; i < 9; i++) fins.push(box(9, .14, 9, alu, 0, -1.9 + i * .48, 0, mag));
  const torus = (y) => { const r = new THREE.Mesh(new THREE.TorusGeometry(2.9, .9, 16, 40), ferrite); r.rotation.x = Math.PI / 2; r.position.y = y; mag.add(r); return r; };
  torus(3.0); torus(-3.0);
  const antMat = M(0xD8DCE0, { roughness: .2, metalness: .9, emissive: 0x000000 });
  cyl(.9, .9, 2.6, antMat, 0, 5.0, 0, null, mag); const dome = new THREE.Mesh(new THREE.SphereGeometry(1.1, 24, 16, 0, Math.PI * 2, 0, Math.PI / 2), antMat); dome.position.y = 6.3; mag.add(dome);
  const fbox = box(3.8, 3, 3.8, M(0x8E949A, { roughness: .4, metalness: .7 }), 0, -5.6, 0, mag);
  /* transformer and capacitor at the bottom of the right compartment */
  const tf = new THREE.Group(); tf.position.set(W / 2 - 6.5, -H / 2 + 5.2, -6); g.add(tf);
  box(8, 7, 6, M(0x5A5F66, { roughness: .6, metalness: .5 }), 0, 0, 0, tf);
  [-1.8, 1.8].forEach(x => cyl(1.9, 1.9, 6.4, M(0xB06A2E, { roughness: .45, metalness: .8 }), x, 0, 0, [Math.PI / 2, 0, 0], tf));
  cyl(1.6, 1.6, 6, M(0x7C8288, { roughness: .4, metalness: .6 }), W / 2 - 6.5, -H / 2 + 3, 9, [0, 0, Math.PI / 2], g);
  /* wires and current: plug → transformer → capacitor → magnetron filter box */
  const P = (x, y, z) => new THREE.Vector3(x, y, z);
  const route = new THREE.CatmullRomCurve3([P(W / 2 + 6, -H / 2 + 2, -16), P(W / 2 - 2, -H / 2 + 3, -12), P(W / 2 - 6.5, -H / 2 + 8.8, -6), P(W / 2 - 4, -H / 2 + 6, 6), P(W / 2 - 4.5, -H / 2 + 4, 9), P(wgX + 11.8, -4, 4)]);
  const wire = new THREE.Mesh(new THREE.TubeGeometry(route, 160, .35, 10), M(0x1B1B1B, { roughness: .7, metalness: .1 })); g.add(wire);
  const pulseMat = new THREE.MeshBasicMaterial({ color: 0xFFB224, transparent: true, opacity: 0 });
  const pulses = []; for (let i = 0; i < 14; i++) { const p = new THREE.Mesh(new THREE.SphereGeometry(.55, 12, 10), pulseMat); g.add(p); pulses.push(p); }
  const glowLight = new THREE.PointLight(0xFFB224, 0, 30); glowLight.position.set(wgX + 3, -3, 4); g.add(glowLight);
  /* microwave packets: glowing arcs travelling from the antenna up the waveguide, through the port, into the chamber */
  const wavePath = new THREE.CatmullRomCurve3([P(wgX, -3, 4), P(wgX, 6, 4), P(wgX - 1, 8.5, 4), P(cx + CW / 2 - 2, 7, 4), P(cx + 4, 3, 2)]);
  const waveMat = new THREE.MeshBasicMaterial({ color: 0xFFB224, transparent: true, opacity: 0, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide });
  const packets = []; for (let i = 0; i < 8; i++) { const r = new THREE.Mesh(new THREE.TorusGeometry(2.2, .16, 8, 32, Math.PI), waveMat.clone()); g.add(r); packets.push(r); }
  /* bounce: packets reflecting between the chamber walls (simplified straight paths) */
  const bp = [P(cx + CW / 2 - 2, 7, 4), P(cx - 6, -6, 9), P(-W / 2 + 2, 4, -6), P(cx + 4, H / 2 - 3, -12), P(cx + CW / 2 - 2, -5, 10), P(cx - 10, H / 2 - 3, 8), P(-W / 2 + 2, -8, 2)];
  const bounceRoute = new THREE.CurvePath(); for (let i = 0; i < bp.length - 1; i++) bounceRoute.add(new THREE.LineCurve3(bp[i], bp[i + 1]));
  const bmat = new THREE.MeshBasicMaterial({ color: 0xFFB224, transparent: true, opacity: 0, depthWrite: false, blending: THREE.AdditiveBlending });
  const bounces = []; for (let i = 0; i < 16; i++) { const b = new THREE.Mesh(new THREE.SphereGeometry(.7, 12, 10), bmat.clone()); g.add(b); bounces.push(b); }
  const up = new THREE.Vector3(0, 1, 0);
  function update(t, s) {
    sideMat.opacity = 1 - .92 * s.side; topMat.opacity = 1 - .9 * Math.max(s.top || 0, 0); sideMat.depthWrite = s.side < .5; topMat.depthWrite = (s.top || 0) < .5; ceilMat.opacity = 1 - .9 * (s.top || 0); ceilMat.depthWrite = (s.top || 0) < .5;
    plate.rotation.y = s.spin || 0; bowl.rotation.y = s.spin || 0; lamp.intensity = 60 * (s.lamp ?? 1);
    pulseMat.opacity = s.current; pulses.forEach((p, i) => { const u = ((t * .45 + i / pulses.length) % 1); p.position.copy(route.getPointAt(u)); p.visible = s.current > .01; });
    copper.emissive.setRGB(.35 * s.glow, .18 * s.glow, .02 * s.glow); antMat.emissive.setRGB(.6 * s.glow, .35 * s.glow, .05 * s.glow); glowLight.intensity = 80 * s.glow;
    packets.forEach((r, i) => {
      const u = ((t * .38 + i / packets.length) % 1); const pt = wavePath.getPointAt(u), tan = wavePath.getTangentAt(u);
      r.position.copy(pt); r.quaternion.setFromUnitVectors(new THREE.Vector3(0, 0, 1), tan);
      r.material.opacity = s.waves * Math.sin(Math.PI * u) * .9; r.visible = s.waves > .01;
    });
    bounces.forEach((b, i) => { const u = ((t * .16 + i / bounces.length) % 1); b.position.copy(bounceRoute.getPointAt(u)); b.material.opacity = s.bounce * .8 * Math.min(1, Math.sin(Math.PI * u) * 3); b.visible = s.bounce > .01; });
  }
  return { group: g, update, points: { magnetron: mag, antenna: dome, waveguide: P(wgX, 3, 4), port: P(cx + CW / 2, 7, 4), bowl: P(cx, -H / 2 + 6, 0), transformer: tf } };
}
