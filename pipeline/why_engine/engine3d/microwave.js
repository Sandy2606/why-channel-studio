/* WHY? engine 3D · countertop microwave oven, documentary cutaway (Three.js). Units: 1 = 1 cm. v2.
   microwaveRig(THREE, scene, o) → { group, update(t, s), points, parts, bowl }
     o: { bowl: biryaniBowl result to sit on the turntable (optional) }
     s (state per frame, all 0..1 unless noted):
       side     right-side casing → glass (reveals the component bay)
       top      top casing and cavity ceiling → glass (look down into the chamber)
       door     door glass/mesh fades so the chamber reads clearly from the front
       current  electricity pulses: plug → transformer → capacitor → magnetron
       glow     magnetron anode / antenna glow
       waves    microwave wave trains: antenna → up the waveguide → through the port
       bounce   wave trains reflecting around the cooking chamber and passing through the food
       wgGlass  waveguide walls see-through (shows the waves inside the duct)
       focus    { name: 0..1 } amber highlight on a part (magnetron, waveguide, transformer, port)
       spin     turntable angle (radians)   lamp: interior lamp level   fan: fan angle (radians)
   Layout (typical countertop oven, simplified, not one specific model): black body 50×30×40; door with dotted metal mesh
   window on the left, touch panel on the right. Cooking chamber on the left; the bay behind the panel holds the magnetron
   (filter box, cooling fins between ring magnets, antenna dome) bolted onto a rectangular aluminium waveguide that runs up
   the chamber's outer right wall and feeds it through a port behind a mica cover; the cooling fan behind it; the
   high-voltage transformer, capacitor and diode at the bottom; the control board behind the panel.
   The real wave inside the waveguide is a 12 cm standing/travelling field; wave trains here are a visual simplification. */
export function microwaveRig(THREE, scene, o = {}) {
  const g = new THREE.Group(); scene.add(g);
  const std = (c, p = {}) => new THREE.MeshStandardMaterial(Object.assign({ color: c, roughness: .45, metalness: .3 }, p));
  const phys = (c, p = {}) => new THREE.MeshPhysicalMaterial(Object.assign({ color: c, roughness: .3, metalness: .2 }, p));
  const add = (m, x, y, z, par = g) => { m.position.set(x, y, z); par.add(m); return m; };
  const box = (w, h, d, m, x, y, z, par = g) => add(new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m), x, y, z, par);
  const cyl = (rt, rb, h, m, x, y, z, rot, par = g, seg = 32) => { const c = add(new THREE.Mesh(new THREE.CylinderGeometry(rt, rb, h, seg), m), x, y, z, par); if (rot) c.rotation.set(...rot); return c; };
  /* rounded slab: a rounded rectangle (w × h) extruded by d along z, centred */
  const slab = (w, h, d, r, m, x, y, z, par = g) => {
    const s = new THREE.Shape(), a = w / 2, b = h / 2; s.moveTo(-a + r, -b); s.lineTo(a - r, -b); s.quadraticCurveTo(a, -b, a, -b + r); s.lineTo(a, b - r); s.quadraticCurveTo(a, b, a - r, b); s.lineTo(-a + r, b); s.quadraticCurveTo(-a, b, -a, b - r); s.lineTo(-a, -b + r); s.quadraticCurveTo(-a, -b, -a + r, -b);
    const geo = new THREE.ExtrudeGeometry(s, { depth: d, bevelEnabled: true, bevelThickness: .18, bevelSize: .18, bevelSegments: 2, curveSegments: 6 }); geo.translate(0, 0, -d / 2);
    return add(new THREE.Mesh(geo, m), x, y, z, par);
  };
  const W = 50, H = 30, D = 40, X0 = -W / 2, X1 = W / 2, Y0 = -H / 2, Y1 = H / 2, Z0 = -D / 2, Z1 = D / 2;
  const CX0 = X0 + 1.2, CX1 = 8.2, CY0 = Y0 + 1.6, CY1 = Y1 - 1.6, CZ0 = Z0 + 1.6, CZ1 = Z1 - 1.4;   /* cavity */
  const cx = (CX0 + CX1) / 2, cz = (CZ0 + CZ1) / 2;

  /* ---------- body: satin black shell, each panel separate so it can turn to glass ---------- */
  const shell = () => phys(0x141518, { roughness: .32, metalness: .55, clearcoat: .7, clearcoatRoughness: .25, transparent: true, opacity: 1 });
  const mTop = shell(), mSide = shell(), mBack = shell(), mLeft = shell();
  const topP = slab(W, D, .7, 1.4, mTop, 0, Y1 - .35, 0); topP.rotation.x = Math.PI / 2;
  const sideP = slab(D, H, .7, 1.4, mSide, X1 - .35, 0, 0); sideP.rotation.y = Math.PI / 2;
  const leftP = slab(D, H, .7, 1.4, mLeft, X0 + .35, 0, 0); leftP.rotation.y = Math.PI / 2;
  slab(W, H, .7, 1.4, mBack, 0, 0, Z0 + .35);
  box(W - 1, .8, D - 1, std(0x101012, { roughness: .8 }), 0, Y0 + .4, 0);
  [[X0 + 4, Z0 + 4], [X1 - 4, Z0 + 4], [X0 + 4, Z1 - 4], [X1 - 4, Z1 - 4]].forEach(([x, z]) => cyl(1.3, 1.5, .9, std(0x0b0b0b, { roughness: .9 }), x, Y0 - .3, z));
  /* side vents (slots near the fan) */
  const ventM = std(0x050505, { roughness: .9, transparent: true, opacity: 1 }); const vents = new THREE.Group(); g.add(vents);
  for (let i = 0; i < 9; i++) for (let j = 0; j < 3; j++) box(.2, .5, 3.2, ventM, X1 + .02, 4 - i * 1.1, -14 + j * 3.8, vents);

  /* ---------- front: glossy black door with dotted-mesh window, black glass touch panel ---------- */
  const front = new THREE.Group(); g.add(front);
  const doorW = CX1 - X0 + .8, doorX = X0 + doorW / 2;
  const mDoor = phys(0x0c0d0f, { roughness: .08, metalness: .2, clearcoat: 1, clearcoatRoughness: .05, transparent: true, opacity: 1 });
  /* door frame as four bars around the window opening */
  const winW = doorW - 8, winH = H - 9, winX = doorX - .6;
  box(doorW, (H - winH) / 2, .9, mDoor, doorX, Y1 - (H - winH) / 4, Z1 + .45, front); box(doorW, (H - winH) / 2, .9, mDoor, doorX, Y0 + (H - winH) / 4, Z1 + .45, front);
  box((doorW - winW) / 2 - .6, winH, .9, mDoor, X0 + ((doorW - winW) / 2 - .6) / 2, 0, Z1 + .45, front); box((doorW - winW) / 2 + .6, winH, .9, mDoor, CX1 + .8 - ((doorW - winW) / 2 + .6) / 2, 0, Z1 + .45, front);
  /* mesh: perforated metal (alpha map = the holes) behind a tinted glass pane */
  const mc = document.createElement('canvas'); mc.width = mc.height = 64; const mx = mc.getContext('2d'); mx.fillStyle = '#fff'; mx.fillRect(0, 0, 64, 64); mx.fillStyle = '#000';
  for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) { mx.beginPath(); mx.arc(8 + i * 16 + (j % 2) * 8, 8 + j * 16, 6.2, 0, 6.3); mx.fill(); }
  const holes = new THREE.CanvasTexture(mc); holes.wrapS = holes.wrapT = THREE.RepeatWrapping; holes.repeat.set(winW / .62, winH / .62); holes.anisotropy = 16;
  const mMesh = std(0x0b0b0c, { roughness: .75, metalness: .3, alphaMap: holes, transparent: true, opacity: 1, side: THREE.DoubleSide, depthWrite: false });
  const meshP = add(new THREE.Mesh(new THREE.PlaneGeometry(winW, winH), mMesh), winX, 0, Z1 + .2, front);
  const mPane = phys(0x2a2016, { roughness: .04, metalness: 0, transparent: true, opacity: .22, clearcoat: 1, depthWrite: false });
  add(new THREE.Mesh(new THREE.PlaneGeometry(winW, winH), mPane), winX, 0, Z1 + .85, front);
  /* panel */
  const mPanel = phys(0x0a0a0c, { roughness: .1, metalness: .1, clearcoat: 1, clearcoatRoughness: .06, transparent: true, opacity: 1 });
  const panelGroup = new THREE.Group(); front.add(panelGroup);
  const panX = (CX1 + .8 + X1) / 2, panW = X1 - CX1 - .8;
  slab(panW - .3, H - .3, .9, 1.2, mPanel, panX, 0, Z1 + .4, panelGroup);
  const disp = box(panW - 5, 2.2, .1, new THREE.MeshBasicMaterial({ color: 0x2a1a06 }), panX, 9.5, Z1 + .9, panelGroup);
  const digits = new THREE.MeshBasicMaterial({ color: 0xFFB224, transparent: true, opacity: 0 });
  for (let i = 0; i < 4; i++) box(1.1, 1.6, .05, digits, panX - 3.3 + i * 2.2 + (i > 1 ? .6 : 0), 9.5, Z1 + .97, panelGroup);
  const keyM = new THREE.MeshBasicMaterial({ color: 0x2d2f33 });
  for (let r = 0; r < 4; r++) for (let c = 0; c < 3; c++) { const k = new THREE.Mesh(new THREE.CircleGeometry(.75, 20), keyM); k.position.set(panX - 3.4 + c * 3.4, 4.2 - r * 3.2, Z1 + .92); panelGroup.add(k); }

  /* ---------- cooking chamber ---------- */
  const chamber = new THREE.Group(); g.add(chamber);
  const mWall = std(0x5A5E63, { roughness: .5, metalness: .6 });
  const mCeil = std(0x5A5E63, { roughness: .5, metalness: .6, transparent: true, opacity: 1 });
  box(CX1 - CX0, .3, CZ1 - CZ0, mWall, cx, CY0, cz, chamber);
  const ceil = box(CX1 - CX0, .3, CZ1 - CZ0, mCeil, cx, CY1, cz, chamber);
  box(CX1 - CX0, CY1 - CY0, .3, mWall, cx, 0, CZ0, chamber);
  box(.3, CY1 - CY0, CZ1 - CZ0, mWall, CX0, 0, cz, chamber);
  const mRight = std(0x5A5E63, { roughness: .5, metalness: .6, transparent: true, opacity: 1 });
  box(.3, CY1 - CY0, CZ1 - CZ0, mRight, CX1, 0, cz, chamber);
  /* light-vent perforation on the left wall and the lamp cover at the back right of the ceiling */
  const pv = std(0x2a2b2d, { roughness: .9 }); for (let i = 0; i < 6; i++) for (let j = 0; j < 8; j++) { const d = new THREE.Mesh(new THREE.CircleGeometry(.22, 10), pv); d.rotation.y = Math.PI / 2; d.position.set(CX0 + .17, 6 - i * .8, -6 + j * .8); chamber.add(d); }
  const lampCover = box(3, .2, 3, new THREE.MeshBasicMaterial({ color: 0xFFE0A8, transparent: true, opacity: 1 }), CX1 - 4, CY1 - .2, CZ0 + 5, chamber);
  const lamp = new THREE.PointLight(0xFFC27A, 0, 70, 1.6); lamp.position.set(CX1 - 5, CY1 - 3, CZ0 + 8); chamber.add(lamp);
  const lamp2 = new THREE.PointLight(0xFFB060, 0, 50, 1.6); lamp2.position.set(cx - 6, CY1 - 6, cz + 6); chamber.add(lamp2);
  /* port on the right wall behind a mica cover */
  const portY = 7.5, portZ = 2.5;
  const mica = box(.25, 6, 7.5, std(0xB89A62, { roughness: .7, metalness: 0, emissive: 0x000000 }), CX1 - .25, portY, portZ, chamber);
  /* turntable: glass plate on a roller ring and coupler */
  const tt = new THREE.Group(); tt.position.set(cx, CY0 + .2, cz); chamber.add(tt);
  cyl(.8, .8, .9, std(0x222222), 0, .45, 0, null, tt); const ring = new THREE.Mesh(new THREE.TorusGeometry(8.5, .25, 8, 48), std(0x333333)); ring.rotation.x = Math.PI / 2; ring.position.y = .6; tt.add(ring);
  const plate = cyl(13.2, 13, .45, phys(0xE8F2F8, { roughness: .02, metalness: 0, transparent: true, opacity: .32, clearcoat: 1, depthWrite: false }), 0, 1.25, 0, null, tt, 72);
  const plateRim = new THREE.Mesh(new THREE.TorusGeometry(13.1, .3, 10, 72), phys(0xE8F2F8, { roughness: .02, transparent: true, opacity: .5 })); plateRim.rotation.x = Math.PI / 2; plateRim.position.y = 1.5; tt.add(plateRim);
  const carrier = new THREE.Group(); carrier.position.y = 1.5; tt.add(carrier);
  let bowl = null; if (o.bowl) { bowl = o.bowl; bowl.group.position.set(2.2, 0, 0); carrier.add(bowl.group); }

  /* ---------- waveguide: rectangular aluminium duct up the chamber's outer right wall, turning in through the port ---------- */
  const wgX0 = CX1 + .2, wgW = 4.2, wgY0 = -6, wgY1 = portY + 3.4, wgZ0 = portZ - 4.6, wgZ1 = portZ + 4.6;
  const mWG = std(0xC7CCD1, { roughness: .32, metalness: .85, transparent: true, opacity: 1, side: THREE.DoubleSide });
  const wg = new THREE.Group(); g.add(wg);
  const wgx = wgX0 + wgW / 2, wgh = wgY1 - wgY0, wgy = (wgY0 + wgY1) / 2;
  box(wgW, wgh, .2, mWG, wgx, wgy, wgZ0, wg); box(wgW, wgh, .2, mWG, wgx, wgy, wgZ1, wg); box(.2, wgh, wgZ1 - wgZ0, mWG, wgX0 + wgW, wgy, portZ, wg);
  box(wgW, .2, wgZ1 - wgZ0, mWG, wgx, wgY1, portZ, wg); box(wgW, .2, wgZ1 - wgZ0, mWG, wgx, wgY0, portZ, wg);
  [[wgZ0 - .6, wgY0 + 1], [wgZ1 + .6, wgY0 + 1], [wgZ0 - .6, wgY1 - 1], [wgZ1 + .6, wgY1 - 1]].forEach(([z, y]) => cyl(.35, .35, .5, std(0x9aa0a6, { metalness: .9 }), wgX0 + .3, y, z, [0, 0, Math.PI / 2], wg));
  /* ---------- magnetron on the duct's outer face, axis along +x ---------- */
  const mag = new THREE.Group(); mag.position.set(wgX0 + wgW, -1.5, portZ); g.add(mag);
  const alu = std(0xD6DADE, { roughness: .28, metalness: .9 }), copper = std(0xB8733A, { roughness: .32, metalness: .9, emissive: 0x000000 }), ferrite = std(0x2f3134, { roughness: .75, metalness: .2 }), steelM = std(0x8f959b, { roughness: .35, metalness: .85 });
  box(.35, 9.6, 9.6, steelM, .18, 0, 0, mag);                                             /* mounting flange */
  [[3.9, 3.9], [-3.9, 3.9], [3.9, -3.9], [-3.9, -3.9]].forEach(([y, z]) => cyl(.32, .32, .5, std(0x333333), .3, y, z, [0, 0, Math.PI / 2], mag));
  const ring1 = new THREE.Mesh(new THREE.TorusGeometry(2.7, .85, 14, 36), ferrite); ring1.rotation.y = Math.PI / 2; ring1.position.x = 1.1; mag.add(ring1);
  const anode = cyl(2.3, 2.3, 4.6, copper, 3.3, 0, 0, [0, 0, Math.PI / 2], mag);
  const fins = []; for (let i = 0; i < 10; i++) fins.push(box(.12, 8.6, 8.6, alu, 1.6 + i * .42, 0, 0, mag));
  const ring2 = new THREE.Mesh(new THREE.TorusGeometry(2.7, .85, 14, 36), ferrite); ring2.rotation.y = Math.PI / 2; ring2.position.x = 6.3; mag.add(ring2);
  const fbox = box(3.2, 5.2, 5.2, steelM, 8.6, 0, 0, mag);                                  /* filter box */
  cyl(.75, .75, 1.1, std(0xE9E4D6, { roughness: .6 }), 10.7, 1.2, 0, [0, 0, Math.PI / 2], mag); cyl(.75, .75, 1.1, std(0xE9E4D6, { roughness: .6 }), 10.7, -1.2, 0, [0, 0, Math.PI / 2], mag);
  const antMat = std(0xDADDE0, { roughness: .2, metalness: .95, emissive: 0x000000 });
  cyl(1.05, 1.05, 1.6, antMat, -.6, 0, 0, [0, 0, Math.PI / 2], mag);                       /* antenna: inside the duct */
  const dome = new THREE.Mesh(new THREE.SphereGeometry(1.15, 24, 14, 0, Math.PI * 2, 0, Math.PI / 2), antMat); dome.rotation.z = Math.PI / 2; dome.position.x = -1.4; mag.add(dome);
  /* cooling fan behind the magnetron */
  const fan = new THREE.Group(); fan.position.set(wgX0 + wgW + 4.2, -2, -12.5); g.add(fan);
  const shroud = new THREE.Mesh(new THREE.TorusGeometry(5.1, .35, 8, 40), std(0x1d1e20, { roughness: .7 })); fan.add(shroud);
  const blades = new THREE.Group(); fan.add(blades); cyl(1.1, 1.1, 1.2, std(0x1d1e20), 0, 0, 0, [Math.PI / 2, 0, 0], blades);
  for (let i = 0; i < 5; i++) { const b = new THREE.Mesh(new THREE.BoxGeometry(4.2, 1.7, .12), std(0x2a2c2f, { roughness: .6 })); b.position.set(2.6 * Math.cos(i * 1.2566), 2.6 * Math.sin(i * 1.2566), 0); b.rotation.set(.35, 0, i * 1.2566); blades.add(b); }
  /* high-voltage transformer (laminated core + copper windings), capacitor, diode */
  const tf = new THREE.Group(); tf.position.set(17.5, Y0 + 5.2, 10.5); g.add(tf);
  const lam = document.createElement('canvas'); lam.width = 8; lam.height = 128; const lx = lam.getContext('2d'); for (let i = 0; i < 128; i += 4) { lx.fillStyle = '#4c5156'; lx.fillRect(0, i, 8, 3); lx.fillStyle = '#2a2d31'; lx.fillRect(0, i + 3, 8, 1); }
  const lamT = new THREE.CanvasTexture(lam); const core = std(0x8a9096, { roughness: .45, metalness: .7, map: lamT });
  box(9.6, 7.6, 6.6, core, 0, 0, 0, tf);
  const wind = std(0xC8742E, { roughness: .35, metalness: .9 }); [-2.4, 2.4].forEach(x => slab(3.2, 5.4, 7.4, .9, wind, x, .2, 0, tf));
  box(9.8, .5, 7.2, std(0x34373b), 0, -3.9, 0, tf);
  const cap = new THREE.Group(); cap.position.set(18.5, Y0 + 2.6, -5.5); g.add(cap);
  const capC = cyl(2.1, 2.1, 7.5, std(0xB9BEC3, { roughness: .3, metalness: .9 }), 0, 0, 0, [Math.PI / 2, 0, 0], cap); capC.scale.x = 1.35;
  cyl(.4, .4, .8, std(0xE9E4D6), -.8, 0, 4.1, [Math.PI / 2, 0, 0], cap); cyl(.4, .4, .8, std(0xE9E4D6), .8, 0, 4.1, [Math.PI / 2, 0, 0], cap);
  cyl(.35, .35, 2.2, std(0x111111), 22.2, Y0 + 2.2, -1.2, [0, 0, Math.PI / 2]);
  /* control board behind the panel */
  const pcbMat = std(0x1F5A3A, { roughness: .6, metalness: .1, transparent: true, opacity: 1 }); const pcb = box(13, 11, .25, pcbMat, panX, 6, Z1 - 1.6);
  const chipM = std(0x111214, { roughness: .5 }); const pcbG = new THREE.Group(); g.add(pcbG); pcbG.add(pcb); [[-3, 8], [2, 9], [3.5, 4], [-2.5, 3.5]].forEach(([x, y]) => box(2.2, 1.6, .5, chipM, panX + x, y, Z1 - 1.9, pcbG));
  /* wiring harness: plug → transformer primary, transformer secondary → capacitor → magnetron filter box; fan lead */
  const P = (x, y, z) => new THREE.Vector3(x, y, z);
  const routeMain = new THREE.CatmullRomCurve3([P(X1 - 6, Y0 + 2, Z0 - 14), P(X1 - 5, Y0 + 2.2, Z0 + 1), P(X1 - 3.5, Y0 + 2.5, 2), P(X1 - 2.2, Y0 + 6, 9), P(21.5, Y0 + 6.5, 10.5)]);
  const routeHV = new THREE.CatmullRomCurve3([P(14, Y0 + 7.5, 10.5), P(13.2, Y0 + 5, 4), P(15.5, Y0 + 3.2, -1.5), P(17.8, Y0 + 2.6, -1.6), P(17, Y0 + 6, 0), P(wgX0 + wgW + 11.3, -.6, portZ)]);
  const routeFan = new THREE.CatmullRomCurve3([P(X1 - 2.2, 4, 6), P(X1 - 2.6, 2, -4), P(wgX0 + wgW + 4.2, -2, -11.5)]);
  const tube = (c, r, m) => { const t = new THREE.Mesh(new THREE.TubeGeometry(c, 140, r, 8), m); g.add(t); return t; };
  tube(routeMain, .32, std(0x111111, { roughness: .6 })); const hvWire = tube(routeHV, .26, std(0xA51E1E, { roughness: .5 })); tube(routeFan, .2, std(0xE7E2D5, { roughness: .6 }));
  tube(new THREE.CatmullRomCurve3([P(X1 - 6, Y0 + 2, Z0 - 14), P(X1 - 6, Y0 + 2, Z0 - 40)]), .45, std(0x0d0d0d, { roughness: .7 }));      /* power cord */
  const pulseMat = new THREE.MeshBasicMaterial({ color: 0xFFC247, transparent: true, opacity: 0, blending: THREE.AdditiveBlending, depthWrite: false });
  const pulses = []; for (let i = 0; i < 22; i++) { const p = new THREE.Mesh(new THREE.SphereGeometry(.5, 12, 8), pulseMat); g.add(p); pulses.push(p); }
  const glowLight = new THREE.PointLight(0xFFB224, 0, 40, 1.5); glowLight.position.set(wgX0 + wgW + 3, -1.5, portZ); g.add(glowLight);
  /* ---------- wave trains (points with an additive glow sprite) ---------- */
  const spr = document.createElement('canvas'); spr.width = spr.height = 64; const sx = spr.getContext('2d'); const sg = sx.createRadialGradient(32, 32, 0, 32, 32, 32); sg.addColorStop(0, 'rgba(255,230,170,1)'); sg.addColorStop(.35, 'rgba(255,178,36,.55)'); sg.addColorStop(1, 'rgba(255,140,0,0)'); sx.fillStyle = sg; sx.fillRect(0, 0, 64, 64);
  const sprite = new THREE.CanvasTexture(spr);
  const train = (curve, n, amp, cycles, size) => {
    const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.BufferAttribute(new Float32Array(n * 3), 3)); geo.setAttribute('color', new THREE.BufferAttribute(new Float32Array(n * 3), 3));
    const mat = new THREE.PointsMaterial({ size, map: sprite, vertexColors: true, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, sizeAttenuation: true });
    const pts = new THREE.Points(geo, mat); g.add(pts); const L = curve.getLength();
    const nrm = new THREE.Vector3(), tan = new THREE.Vector3(), pt = new THREE.Vector3(), up = new THREE.Vector3(0, 1, 0), side = new THREE.Vector3();
    return {
      pts, update(t, k, speed = .6, phase = 0) {
        pts.visible = k > .01; if (!pts.visible) return; const P_ = geo.attributes.position.array, C = geo.attributes.color.array;
        for (let i = 0; i < n; i++) {
          const u = i / (n - 1); curve.getPointAt(u, pt); curve.getTangentAt(u, tan);
          side.crossVectors(tan, up); if (side.lengthSq() < .01) side.set(0, 0, 1); side.normalize();
          const head = ((t * speed + phase) % 1.4) - .2;                   /* a moving envelope: the wave travels along the path */
          const env = Math.max(0, 1 - Math.abs(u - head) / .35) * k;
          const w = Math.sin((u * cycles - t * 2.2) * Math.PI * 2) * amp;
          P_[i * 3] = pt.x + side.x * w; P_[i * 3 + 1] = pt.y + side.y * w + (side.y === 0 ? 0 : 0); P_[i * 3 + 2] = pt.z + side.z * w;
          C[i * 3] = env; C[i * 3 + 1] = env * .7; C[i * 3 + 2] = env * .16;
        }
        geo.attributes.position.needsUpdate = true; geo.attributes.color.needsUpdate = true;
      }
    };
  };
  const ant = P(wgX0 + wgW - 1.4, -1.5, portZ);
  const pathWG = new THREE.CatmullRomCurve3([ant, P(wgx, -1, portZ), P(wgx, 4, portZ), P(wgx, portY + 1, portZ), P(wgx - 1.2, portY + 1.2, portZ), P(CX1 - .3, portY, portZ), P(CX1 - 5, portY - 1, portZ)]);
  const wgTrains = [train(pathWG, 240, 1.25, 6.5, 2.6), train(pathWG, 240, 1.25, 6.5, 2.6)];
  const B = (x, y, z) => P(x, y, z), bw = [CX0 + .6, CX1 - .6], by = [CY0 + .6, CY1 - .6], bz = [CZ0 + .6, CZ1 - .6];
  const bounceDefs = [
    [B(CX1 - .5, portY, portZ), B(cx - 2, by[0] + 6, cz + 2), B(bw[0], 3, cz - 6), B(cx + 3, by[1], bz[0]), B(bw[1], -2, bz[1] - 3), B(cx - 8, by[1] - 1, cz + 7)],
    [B(CX1 - .5, portY - 1, portZ - 2), B(cx + 4, by[1], cz + 9), B(bw[0], -3, bz[1] - 4), B(cx, by[0] + 5, cz - 1), B(bw[1], 8, bz[0] + 3), B(cx - 6, by[0] + 4, bz[0])],
    [B(CX1 - .5, portY + 1, portZ + 2), B(bw[0], 9, cz + 3), B(cx + 2, by[0] + 5.5, cz), B(bw[1], 3, bz[1] - 2), B(cx - 4, by[1], bz[0] + 2), B(bw[0], -6, cz + 8)]];
  const bounceTrains = bounceDefs.map(d => { const c = new THREE.CurvePath(); for (let i = 0; i < d.length - 1; i++) c.add(new THREE.LineCurve3(d[i], d[i + 1])); return train(c, 420, 1.0, 26, 2.2); });
  /* highlight shell for focused parts */
  const focusMat = (m) => m.emissive ? m : null;
  const focusTargets = { magnetron: [alu, copper, steelM], waveguide: [mWG], transformer: [core, wind], port: [mica.material] };
  function update(t, s) {
    const side = s.side || 0, top = s.top || 0, door = s.door || 0;
    mSide.opacity = 1 - .94 * side; mSide.depthWrite = side < .5; ventM.opacity = 1 - side; vents.visible = side < .98;
    mTop.opacity = 1 - .94 * top; mTop.depthWrite = top < .5; mCeil.opacity = 1 - .92 * top; mCeil.depthWrite = top < .5; lampCover.material.opacity = 1 - .8 * top;
    mRight.opacity = 1 - .75 * (s.rightWall || 0); mRight.depthWrite = (s.rightWall || 0) < .5;
    mMesh.opacity = 1 - .85 * door; mPane.opacity = .22 * (1 - door); mDoor.opacity = 1 - .7 * door; mDoor.depthWrite = door < .5;
    const fp = s.panel || 0; mPanel.opacity = 1 - .92 * fp; mPanel.depthWrite = fp < .5; pcbMat.opacity = 1 - .85 * fp; pcbMat.depthWrite = fp < .5; disp.visible = fp < .9; panelGroup.children.forEach(c => { if (c.material !== mPanel) c.visible = fp < .3; }); pcbG.visible = fp < .6;
    mWG.opacity = 1 - .7 * (s.wgGlass || 0); mWG.depthWrite = (s.wgGlass || 0) < .5;
    tt.rotation.y = s.spin || 0; blades.rotation.z = s.fan || 0;
    const lv = s.lamp ?? 1; lamp.intensity = 700 * lv; lamp2.intensity = 260 * lv; digits.opacity = s.digits ?? lv;
    pulseMat.opacity = s.current || 0;
    const routes = [routeMain, routeHV]; pulses.forEach((p, i) => { const r = routes[i % 2]; const u = ((t * .55 + i / pulses.length * 2) % 1); p.position.copy(r.getPointAt(u)); p.visible = (s.current || 0) > .01; });
    const gl = s.glow || 0; copper.emissive.setRGB(.45 * gl, .22 * gl, .03 * gl); antMat.emissive.setRGB(.9 * gl, .55 * gl, .1 * gl); glowLight.intensity = 400 * gl;
    wgTrains[0].update(t, s.waves || 0, .55, 0); wgTrains[1].update(t, s.waves || 0, .55, .7);
    bounceTrains.forEach((b, i) => b.update(t, s.bounce || 0, .32, i * .45));
    if (bowl) bowl.update(t, { glow: s.foodGlow || 0 });
    const F = s.focus || {}; for (const k in focusTargets) { const f = F[k] || 0; focusTargets[k].forEach(m => { if (m === copper) return; m.emissive = m.emissive || new THREE.Color(); m.emissive.setRGB(.5 * f, .3 * f, .03 * f); }); }
    mica.material.emissive.setRGB(.6 * (F.port || 0) + .5 * (s.bounce || 0) * .3, .35 * (F.port || 0), 0);
  }
  return {
    group: g, update, bowl,
    points: { magnetron: mag, antenna: dome, transformer: tf, capacitor: cap, fan, port: P(CX1, portY, portZ), waveguide: P(wgx, 2, wgZ1), bowl: P(cx + 2.2, CY0 + 6, cz), plug: P(X1 - 6, Y0 + 2, Z0 - 6), window: P(winX, 0, Z1), carrier, cavity: P(cx, 0, cz) },
    dims: { W, H, D, cx, cz, CY0, CY1, CX0, CX1, CZ0, CZ1, winX, winW, winH, portY, portZ }
  };
}
