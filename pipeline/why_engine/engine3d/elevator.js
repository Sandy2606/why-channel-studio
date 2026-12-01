/* WHY? engine 3D · traction elevator in its shaft, documentary cutaway (Three.js). Units: metres. v1.
   elevatorRig(THREE, scene, o) → { group, update(t, s), car, cw, points, dims, floorY(n) }
     o: { floors: 8 (served floors, numbered from 1 at y = 0), fh: 3 (floor-to-floor height),
          passengers: [ { obj: person(), at: [x, z] in the car } ], landing: { 4: [ person objects in the corridor ] } }
     Layout (simplified, generic, not one manufacturer): concrete shaft (back and left walls kept; front and right cut
     away), steel T-rails for the car and the counterweight, the car (sling, roller guides, brushed-steel cabin with a
     see-through side, LED ceiling, button panel, door operator), counterweight behind the car, 5 steel ropes 1:1 over a
     grooved traction sheave in the machine room on top, gearless motor, drum brake with two arms, encoder disc and read
     head on the motor shaft, controller cabinet, travelling cable, a steel tape with one magnet per floor and the
     car's sensor head, landing doors and hall-call panels on every floor.
     s (state per frame):
       carY        car floor height (m)     sheaveAngle  traction sheave angle (rad) = rope travel / radius
       brake       0..1 brake arms closed     doors       { [floor]: 0..1 open }   carDoor 0..1 open
       sensor      0..1 sensor head glow       magnetLit   floor number whose magnet is flashing (or 0)
       calls       { car: [7], down: [4], up: [] }   lit buttons
       focus       { motor, sheave, encoder, brake, cw, ropes, tape, sensor, controller } 0..1 amber highlight
       cut         0..1 hide the right-side car wall glass and the near shaft wall (stronger cutaway)
       signal      0..1 progress of a request pulse from the car's button panel up the travelling cable to the controller
       encoderPulse 0..1 encoder read-head flash;  rim 0..1 amber outline light on the car  */
export function elevatorRig(THREE, scene, o = {}) {
  const NF = o.floors || 8, FH = o.fh || 3, g = new THREE.Group(); scene.add(g);
  const floorY = n => (n - 1) * FH, TOP = floorY(NF) + 3.6, PIT = -1.6, MR = TOP;   /* machine room floor */
  const std = (c, p = {}) => new THREE.MeshStandardMaterial(Object.assign({ color: c, roughness: .5, metalness: .3 }, p));
  const phys = (c, p = {}) => new THREE.MeshPhysicalMaterial(Object.assign({ color: c, roughness: .3, metalness: .6 }, p));
  const box = (w, h, d, m, x, y, z, par = g) => { const b = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m); b.position.set(x, y, z); par.add(b); return b; };
  const cyl = (rt, rb, h, m, x, y, z, rot, par = g, seg = 32) => { const c = new THREE.Mesh(new THREE.CylinderGeometry(rt, rb, h, seg), m); c.position.set(x, y, z); if (rot) c.rotation.set(...rot); par.add(c); return c; };
  /* textures */
  const tex = (w, h, draw, rep) => { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h); const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; if (rep) t.repeat.set(...rep); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; };
  let sd = 11; const rnd = () => (sd = (sd * 16807) % 2147483647) / 2147483647;
  const concrete = tex(512, 512, (x, w, h) => { x.fillStyle = '#86837d'; x.fillRect(0, 0, w, h); for (let i = 0; i < 9000; i++) { const v = 100 + rnd() * 70 | 0; x.fillStyle = `rgba(${v},${v - 3},${v - 8},${.25 + rnd() * .3})`; x.fillRect(rnd() * w, rnd() * h, 1 + rnd() * 3, 1 + rnd() * 3); } x.strokeStyle = 'rgba(60,58,54,.35)'; x.lineWidth = 2; for (let y = 0; y < h; y += 128) { x.beginPath(); x.moveTo(0, y); x.lineTo(w, y); x.stroke(); } for (let i = 0; i < 14; i++) { x.fillStyle = 'rgba(70,68,64,.5)'; x.beginPath(); x.arc(rnd() * w, rnd() * h, 3, 0, 6.3); x.fill(); } }, [2, 8]);
  const brushed = tex(256, 256, (x, w, h) => { x.fillStyle = '#b9bcc0'; x.fillRect(0, 0, w, h); for (let i = 0; i < 1400; i++) { const v = 160 + rnd() * 60 | 0; x.strokeStyle = `rgba(${v},${v},${v + 4},.35)`; x.beginPath(); const y = rnd() * h; x.moveTo(0, y); x.lineTo(w, y + rnd() * 2 - 1); x.stroke(); } });
  /* ---------- shaft ---------- */
  const SX0 = -1.15, SX1 = 1.15, SZ0 = -1.3, SZ1 = 1.0, SH = TOP - PIT;
  const wallM = std(0x8f8b84, { map: concrete, roughness: .92, metalness: 0 });
  const backW = box(SX1 - SX0 + .5, SH, .25, wallM, 0, PIT + SH / 2, SZ0 - .125);
  const leftW = box(.25, SH, SZ1 - SZ0 + .25, wallM, SX0 - .125, PIT + SH / 2, (SZ0 + SZ1) / 2);
  const rightWM = std(0x8f8b84, { map: concrete, roughness: .92, metalness: 0, transparent: true, opacity: 1 });
  const rightW = box(.25, SH, SZ1 - SZ0 + .25, rightWM, SX1 + .125, PIT + SH / 2, (SZ0 + SZ1) / 2);
  box(SX1 - SX0 + .5, .3, SZ1 - SZ0 + .5, wallM, 0, PIT - .15, (SZ0 + SZ1) / 2);
  /* floor numbers stencilled on the back wall */
  for (let n = 1; n <= NF; n++) { const t = tex(128, 128, (x, w, h) => { x.clearRect(0, 0, w, h); x.fillStyle = 'rgba(255,190,60,.92)'; x.font = '900 96px Archivo Black, sans-serif'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText(String(n), w / 2, h / 2 + 4); }); const m = new THREE.Mesh(new THREE.PlaneGeometry(.55, .55), new THREE.MeshBasicMaterial({ map: t, transparent: true, depthWrite: false })); m.position.set(-.75, floorY(n) + 1.6, SZ0 + .01); g.add(m); }
  /* landings: corridor slab section, door frame, landing doors, hall-call panel, warm corridor light */
  const slabM = std(0x6f6c67, { roughness: .9, metalness: 0 }), finishM = std(0xa8a39a, { roughness: .4, metalness: .05 }), frameM = phys(0xc9ccd0, { map: brushed, roughness: .28, metalness: .9 });
  const landings = {};
  for (let n = 1; n <= NF; n++) {
    const y = floorY(n), L = new THREE.Group(); g.add(L);
    box(4.2, .28, 2.2, slabM, -0.3, y - .14, SZ1 + 1.1, L); box(4.2, .02, 2.2, finishM, -0.3, y + .01, SZ1 + 1.1, L);
    box(.12, 2.25, .14, frameM, -.62, y + 1.125, SZ1 + .07, L); box(.12, 2.25, .14, frameM, .62, y + 1.125, SZ1 + .07, L); box(1.36, .14, .14, frameM, 0, y + 2.25, SZ1 + .07, L);
    const dl = box(.56, 2.1, .04, frameM, -.28, y + 1.05, SZ1 + .02, L), dr = box(.56, 2.1, .04, frameM, .28, y + 1.05, SZ1 + .02, L);
    box(1.4, .012, .18, std(0xe6e9ee, { roughness: .25, metalness: .8, emissive: 0x2a2d33 }), 0, y + .006, SZ1 + .09, L); box(1.4, .28, .01, std(0x3a3c40, { roughness: .6 }), 0, y - .14, SZ1 + .005, L);                               /* sill */
    const panel = box(.09, .22, .02, phys(0x222428, { roughness: .2 }), .86, y + 1.1, SZ1 + .16, L);
    const up = new THREE.Mesh(new THREE.CircleGeometry(.022, 16), new THREE.MeshBasicMaterial({ color: 0x3a3a3a })); up.position.set(.86, y + 1.15, SZ1 + .171); L.add(up);
    const dn = new THREE.Mesh(new THREE.CircleGeometry(.022, 16), new THREE.MeshBasicMaterial({ color: 0x3a3a3a })); dn.position.set(.86, y + 1.05, SZ1 + .171); L.add(dn);
    const lamp = box(3.2, .03, .05, new THREE.MeshBasicMaterial({ color: 0xffd9a0 }), -.3, y + 2.9, SZ1 + 2.0, L);
    landings[n] = { group: L, dl, dr, up, dn };
  }
  /* ---------- rails ---------- */
  const railM = std(0x5d6268, { roughness: .35, metalness: .85 });
  /* T-section guide rail: flange against the wall brackets, blade pointing at the guide shoes (local +z) */
  const tShape = new THREE.Shape([[-.062, 0], [.062, 0], [.062, .014], [.008, .014], [.008, .092], [-.008, .092], [-.008, .014], [-.062, .014]].map(([a, b]) => new THREE.Vector2(a, b)));
  const bracketM = std(0x3f444b, { roughness: .6, metalness: .6 });
  const rail = (x, z) => { const r = new THREE.Group(); r.position.set(x, PIT + SH / 2, z); g.add(r);
    const m = new THREE.Mesh(new THREE.ExtrudeGeometry(tShape, { depth: SH, bevelEnabled: false }), railM); m.rotation.x = Math.PI / 2; m.position.y = SH / 2; /* shape XY → X,Z after rotation */ r.add(m);
    for (let y = PIT + 1; y < TOP; y += 2.4) { box(.16, .1, .012, bracketM, 0, y - (PIT + SH / 2), -.006, r); box(.16, .1, .012, bracketM, 0, y - (PIT + SH / 2), -.1, r); box(.012, .1, .1, bracketM, -.074, y - (PIT + SH / 2), -.05, r); box(.012, .1, .1, bracketM, .074, y - (PIT + SH / 2), -.05, r); }
    return r; };
  /* car rails at the car's sides, counterweight rails behind */
  const CX0 = -.8, CX1 = .8, CZ0 = -.55, CZ1 = .75, CH = 2.35, CZC = (CZ0 + CZ1) / 2;
  rail(CX0 - .19, CZC).rotation.y = Math.PI / 2; rail(CX1 + .19, CZC).rotation.y = -Math.PI / 2;
  const CWZ = -.95, CWX0 = -.62, CWX1 = .42; rail(CWX0 - .13, CWZ).rotation.y = Math.PI / 2; rail(CWX1 + .13, CWZ).rotation.y = -Math.PI / 2;
  /* ---------- car ---------- */
  const car = new THREE.Group(); g.add(car);
  const slingM = std(0x2f3a4a, { roughness: .45, metalness: .6 });
  box(.1, CH + .55, .14, slingM, CX0 - .03, CH / 2 + .1, CZC, car); box(.1, CH + .55, .14, slingM, CX1 + .03, CH / 2 + .1, CZC, car);
  const crosshead = box(CX1 - CX0 + .26, .18, .16, slingM, 0, CH + .38, CZC, car); box(CX1 - CX0 + .26, .14, .16, slingM, 0, -.2, CZC, car);
  const wheelM = std(0x111111, { roughness: .7 }), hubM = std(0x9aa0a6, { metalness: .9, roughness: .3 });
  [[CX0 - .1, CH + .3], [CX1 + .1, CH + .3], [CX0 - .1, -.1], [CX1 + .1, -.1]].forEach(([x, y]) => { [-1, 1].forEach(sz => cyl(.05, .05, .03, wheelM, x, y, CZC + sz * .07, [0, 0, Math.PI / 2], car, 16)); cyl(.055, .055, .03, wheelM, x + (x < 0 ? .06 : -.06), y, CZC, [Math.PI / 2, 0, 0], car, 16); });
  const floorM = std(0x2b2a2c, { roughness: .4, metalness: .1 });
  box(CX1 - CX0, .08, CZ1 - CZ0, floorM, 0, -.04, CZC, car);
  const wallSteel = phys(0xb7bbc0, { map: brushed, roughness: .3, metalness: .85 });
  box(CX1 - CX0, CH, .03, wallSteel, 0, CH / 2, CZ0, car);                                /* back */
  box(.03, CH, CZ1 - CZ0, wallSteel, CX0, CH / 2, CZC, car);                              /* left */
  const glassM = new THREE.MeshPhysicalMaterial({ color: 0xcfe6ff, roughness: .05, metalness: 0, transparent: true, opacity: .14, depthWrite: false });
  const rightGlass = box(.02, CH, CZ1 - CZ0, glassM, CX1, CH / 2, CZC, car);              /* see-through side */
  const edgeM = phys(0xc9ccd0, { roughness: .25, metalness: .9 });
  [[CX1, CZ0], [CX1, CZ1]].forEach(([x, z]) => box(.04, CH, .04, edgeM, x, CH / 2, z, car)); box(.04, .04, CZ1 - CZ0, edgeM, CX1, CH, CZC, car); box(.04, .04, CZ1 - CZ0, edgeM, CX1, .02, CZC, car);
  /* front: car doors (closed) + return panel with buttons */
  const carDoorL = box(.42, 2.1, .03, wallSteel, -.21, 1.05, CZ1, car), carDoorR = box(.42, 2.1, .03, wallSteel, .21, 1.05, CZ1, car);
  box(.38, CH, .03, wallSteel, -.61, CH / 2, CZ1, car); const retR = box(.36, CH, .03, wallSteel, .62, CH / 2, CZ1, car);
  box(CX1 - CX0, CH - 2.1, .03, wallSteel, 0, 2.1 + (CH - 2.1) / 2, CZ1, car);
  const sillCar = box(1.0, .012, .2, std(0xFFB224, { roughness: .35, metalness: .6, emissive: 0x6a3d00 }), 0, .006, CZ1 + .11, car);   /* car sill (amber edge in macro shots) */
  const ceil = box(CX1 - CX0, .06, CZ1 - CZ0, std(0xf2f0ea, { roughness: .6 }), 0, CH, CZC, car);
  const led = box(CX1 - CX0 - .3, .006, CZ1 - CZ0 - .3, std(0xe9e6df, { roughness: .6 }), 0, CH - .033, CZC, car);
  const carLight = new THREE.PointLight(0xffe2b8, 6, 4, 1.6); carLight.position.set(0, CH - .3, CZC); car.add(carLight);
  /* cabin interior: stone floor, kick plates, handrail, mirror panel, LED ceiling strips */
  const floorT = tex(256, 256, (x, w, h) => { x.fillStyle = '#3a3836'; x.fillRect(0, 0, w, h); for (let i = 0; i < 2600; i++) { const v = 40 + rnd() * 50 | 0; x.fillStyle = `rgba(${v},${v - 2},${v - 4},.6)`; x.fillRect(rnd() * w, rnd() * h, 2, 2); } x.strokeStyle = 'rgba(15,15,15,.8)'; x.lineWidth = 3; x.strokeRect(0, 0, w, h); }, [2, 2]);
  box(CX1 - CX0 - .06, .004, CZ1 - CZ0 - .06, std(0x9a958f, { map: floorT, roughness: .25, metalness: .1 }), 0, .002, CZC, car);
  const kickM = phys(0x8d9197, { roughness: .4, metalness: .9 }); box(CX1 - CX0, .12, .006, kickM, 0, .06, CZ0 + .02, car); box(.006, .12, CZ1 - CZ0, kickM, CX0 + .02, .06, CZC, car);
  const railC = phys(0xd5d8dc, { roughness: .15, metalness: 1 }); cyl(.018, .018, CX1 - CX0 - .3, railC, 0, .92, CZ0 + .07, [0, 0, Math.PI / 2], car, 14);
  [-.5, .5].forEach(x => box(.02, .02, .06, railC, x, .92, CZ0 + .04, car));
  box(CX1 - CX0 - .3, .8, .004, new THREE.MeshPhysicalMaterial({ color: 0xdfe6ee, roughness: .02, metalness: 1 }), 0, 1.55, CZ0 + .017, car);
  [-.22, .22].forEach(x => box(.14, .008, CZ1 - CZ0 - .3, new THREE.MeshBasicMaterial({ color: 0xfff4e0 }), x, CH - .034, CZC, car));
  const btnPanel = box(.16, .5, .015, phys(0x1a1b1d, { roughness: .15 }), .6, 1.15, CZ1 - .03, car);
  const btn7 = new THREE.Mesh(new THREE.CircleGeometry(.018, 16), new THREE.MeshBasicMaterial({ color: 0x444444 })); btn7.position.set(.63, 1.3, CZ1 - .04); btn7.rotation.y = Math.PI; car.add(btn7);
  /* car top: door operator, balustrade, rope hitch, sensor head */
  box(1.1, .16, .22, std(0x30353c), 0, CH + .1, CZ1 - .12, car);
  const balM = std(0xe0b030, { roughness: .5, metalness: .3 });
  [[CX0 + .05, CZ0 + .05], [CX0 + .05, CZ1 - .3], [CX1 - .05, CZ0 + .05]].forEach(([x, z]) => box(.03, .7, .03, balM, x, CH + .4, z, car)); box(.03, .03, CZ1 - CZ0 - .35, balM, CX0 + .05, CH + .75, CZC - .12, car); box(CX1 - CX0 - .1, .03, .03, balM, 0, CH + .75, CZ0 + .05, car);
  const hitch = box(.36, .05, .12, std(0x5a5f66, { metalness: .8 }), 0, CH + .5, .1, car);
  const ROPEX = [-.12, -.06, 0, .06, .12];
  ROPEX.forEach(x => { cyl(.012, .012, .12, std(0xc8a24a, { metalness: .8 }), x, CH + .6, .1, null, car, 8); });
  const sensorM = std(0x1d232b, { roughness: .4, emissive: 0x000000 });
  const sensor = box(.08, .12, .08, sensorM, CX1 + .08, CH + .25, .6, car);
  const sensorLed = new THREE.Mesh(new THREE.SphereGeometry(.018, 10, 8), new THREE.MeshBasicMaterial({ color: 0x331a00 })); sensorLed.position.set(CX1 + .125, CH + .28, .6); car.add(sensorLed);
  /* passengers */
  (o.passengers || []).forEach(p => { p.obj.group.position.set(p.at[0], 0, p.at[1]); p.obj.group.rotation.y = p.rot || 0; car.add(p.obj.group); });
  /* ---------- counterweight ---------- */
  const cw = new THREE.Group(); g.add(cw);
  const cwFrame = std(0x3c4450, { metalness: .6, roughness: .45 }), cwPlate = std(0x55595f, { roughness: .6, metalness: .5 });
  box(.08, 2.6, .12, cwFrame, CWX0 - .02, 1.3, CWZ, cw); box(.08, 2.6, .12, cwFrame, CWX1 + .02, 1.3, CWZ, cw); box(CWX1 - CWX0 + .12, .12, .14, cwFrame, (CWX0 + CWX1) / 2, 2.6, CWZ, cw); box(CWX1 - CWX0 + .12, .12, .14, cwFrame, (CWX0 + CWX1) / 2, 0, CWZ, cw);
  for (let i = 0; i < 16; i++) box(CWX1 - CWX0 - .02, .12, .1, cwPlate, (CWX0 + CWX1) / 2, .14 + i * .145, CWZ, cw);
  const cwTopY = 2.7;
  /* ---------- machine room ---------- */
  const mr = new THREE.Group(); g.add(mr);
  box(5.2, .3, 3.6, slabM, -.2, MR - .15, -.2, mr); box(5.2, .02, 3.6, std(0x5d5f62, { roughness: .8 }), -.2, MR + .01, -.2, mr);
  box(.25, 3.0, 3.6, wallM, -2.8, MR + 1.5, -.2, mr); box(5.2, 3.0, .25, wallM, -.2, MR + 1.5, -2.0, mr);
  const SHY = MR + 1.15, SHZ = (.1 + CWZ) / 2, SHR = Math.abs(.1 - CWZ) / 2, SHX = 0;   /* sheave: ropes leave at z = .1 (car) and z = CWZ (cw) */
  const bedM = std(0x2b3036, { metalness: .5 }); box(1.9, .25, .9, bedM, .3, MR + .13, SHZ, mr);
  box(.12, SHY - MR - .2, .5, bedM, -.26, (SHY + MR) / 2 + .02, SHZ, mr); box(.16, SHY - MR - .2, .5, bedM, .3, (SHY + MR) / 2 + .02, SHZ, mr);
  const sheave = new THREE.Group(); sheave.position.set(SHX, SHY, SHZ); mr.add(sheave);
  const sheaveM = std(0x7b8087, { metalness: .9, roughness: .3, emissive: 0x000000 });
  cyl(SHR, SHR, .34, sheaveM, 0, 0, 0, [0, 0, Math.PI / 2], sheave, 48);
  ROPEX.forEach(x => { const gr = new THREE.Mesh(new THREE.TorusGeometry(SHR + .005, .012, 8, 64), std(0x3b3f45, { metalness: .9 })); gr.rotation.y = Math.PI / 2; gr.position.x = x; sheave.add(gr); });
  for (let i = 0; i < 6; i++) { const sp = box(.36, .06, SHR * 1.7, std(0x9aa0a6, { metalness: .9, roughness: .25 }), 0, 0, 0, sheave); sp.rotation.x = i * Math.PI / 6; }
  cyl(.06, .06, 1.6, hubM, .15, 0, 0, [0, 0, Math.PI / 2], sheave, 20);
  const motorM = std(0x34557a, { metalness: .55, roughness: .4, emissive: 0x000000 });
  const motor = cyl(.5, .5, .5, motorM, .62, SHY, SHZ, [0, 0, Math.PI / 2], mr, 48);
  for (let i = 0; i < 18; i++) { const f = box(.5, .04, .06, std(0x2a4462, { metalness: .6 }), .62, SHY, SHZ, mr); f.position.y = SHY + .5 * Math.cos(i / 18 * Math.PI * 2); f.position.z = SHZ + .5 * Math.sin(i / 18 * Math.PI * 2); f.rotation.x = i / 18 * Math.PI * 2; }
  /* brake: drum on the -x side with two arms that close on it */
  const brakeM = std(0xb33a2a, { roughness: .5, emissive: 0x000000 });
  cyl(.34, .34, .16, std(0x8a8f96, { metalness: .9, roughness: .3 }), -.48, SHY, SHZ, [0, 0, Math.PI / 2], mr, 40);
  const armA = new THREE.Group(), armB = new THREE.Group(); armA.position.set(-.48, MR + .3, SHZ - .46); armB.position.set(-.48, MR + .3, SHZ + .46); mr.add(armA, armB);
  [armA, armB].forEach((a, i) => { box(.12, SHY - MR + .1, .07, brakeM, 0, (SHY - MR) / 2, 0, a); box(.14, .28, .06, std(0x2a2a2a, { roughness: .9 }), 0, SHY - MR - .3, (i ? -1 : 1) * .05, a); });
  box(.18, .12, 1.1, brakeM, -.48, SHY + .45, SHZ, mr);
  /* encoder: slotted disc on the motor's outer shaft end, with a read head */
  const encG = new THREE.Group(); encG.position.set(.92, SHY, SHZ); mr.add(encG);
  cyl(.035, .035, .12, hubM, 0, 0, 0, [0, 0, Math.PI / 2], encG, 16);
  const slotT = tex(256, 256, (x, w, h) => { x.clearRect(0, 0, w, h); x.fillStyle = '#d9dde2'; x.beginPath(); x.arc(128, 128, 126, 0, 6.3); x.fill(); x.fillStyle = '#20242a'; for (let i = 0; i < 64; i++) { x.save(); x.translate(128, 128); x.rotate(i / 64 * Math.PI * 2); x.fillRect(96, -3, 26, 6); x.restore(); } x.fillStyle = '#7a8088'; x.beginPath(); x.arc(128, 128, 30, 0, 6.3); x.fill(); });
  const encDisc = new THREE.Mesh(new THREE.CircleGeometry(.16, 48), new THREE.MeshStandardMaterial({ map: slotT, transparent: true, metalness: .6, roughness: .3, side: THREE.DoubleSide, emissive: 0x000000 })); encDisc.rotation.y = Math.PI / 2; encDisc.position.x = .07; encG.add(encDisc);
  const encHeadM = std(0x1b1f25, { emissive: 0x000000 }); const encHead = box(.06, .1, .07, encHeadM, .07, .17, 0, encG);
  const encLed = new THREE.Mesh(new THREE.SphereGeometry(.014, 8, 6), new THREE.MeshBasicMaterial({ color: 0x331a00 })); encLed.position.set(.11, .2, .03); encG.add(encLed);
  /* controller cabinet + cable from the encoder */
  const ctrl = new THREE.Group(); ctrl.position.set(1.7, MR, -1.55); mr.add(ctrl);
  box(.8, 1.9, .45, std(0xd5d8dc, { roughness: .45, metalness: .3 }), 0, .95, 0, ctrl);
  const screenM = new THREE.MeshBasicMaterial({ color: 0x0b2a3a }); const screen = box(.5, .32, .01, screenM, 0, 1.45, .23, ctrl);
  const P = (x, y, z) => new THREE.Vector3(x, y, z);
  const encCable = new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3([P(.99, SHY + .17, SHZ), P(1.2, SHY + .4, SHZ), P(1.6, MR + .5, -1.0), P(1.7, MR + 1.2, -1.32)]), 60, .012, 6), std(0x111111));
  mr.add(encCable);
  const mrLight = new THREE.PointLight(0xfff0dd, 14, 9, 1.4); mrLight.position.set(0, MR + 2.6, 0); mr.add(mrLight);
  /* ---------- ropes (5 over the sheave, 1:1) ---------- */
  const ropeM = std(0x9ea3a9, { metalness: .9, roughness: .35, emissive: 0x000000 });
  const ropes = ROPEX.map(x => { const up = cyl(.009, .009, 1, ropeM, x, 0, .1, null, g, 8); const dn = cyl(.009, .009, 1, ropeM, x, 0, CWZ, null, g, 8); const arc = new THREE.Mesh(new THREE.TorusGeometry(SHR + .01, .009, 6, 40, Math.PI), ropeM); arc.rotation.set(0, Math.PI / 2, 0); arc.position.set(x, SHY, SHZ); g.add(arc); return { up, dn }; });
  const markM = new THREE.MeshBasicMaterial({ color: 0xffb224 });
  const marks = []; for (let i = 0; i < 18; i++) { const m = new THREE.Mesh(new THREE.CylinderGeometry(.014, .014, .04, 8), markM); g.add(m); marks.push(m); }
  /* ---------- travelling cable ---------- */
  const tcM = std(0x1a1c1f, { roughness: .8 }); let tcMesh = null; const FIXY = floorY(Math.ceil(NF / 2)) + 1.2;
  /* request pulse (button → controller) */
  const pulse = new THREE.Mesh(new THREE.SphereGeometry(.06, 14, 10), new THREE.MeshBasicMaterial({ color: 0xffc247, transparent: true, opacity: 0, blending: THREE.AdditiveBlending, depthWrite: false })); g.add(pulse);
  const pulseGlow = new THREE.PointLight(0xffb224, 0, 3, 1.5); g.add(pulseGlow);
  /* ---------- magnet tape + magnets ---------- */
  const TX = CX1 + .16, TZ = .6;
  const tapeM = std(0xaab0b7, { metalness: .9, roughness: .3, emissive: 0x000000 });
  box(.012, SH, .03, tapeM, TX, PIT + SH / 2, TZ);
  const magnets = {}; for (let n = 1; n <= NF; n++) { const mm = std(0xcc2a22, { roughness: .4, emissive: 0x000000 }); magnets[n] = box(.02, .14, .045, mm, TX - .012, floorY(n) + CH + .25, TZ); }
  /* landing passengers */
  Object.entries(o.landing || {}).forEach(([n, arr]) => arr.forEach((p, i) => { p.obj.group.position.set(p.at[0], floorY(+n), p.at[1]); p.obj.group.rotation.y = p.rot ?? Math.PI; g.add(p.obj.group); }));
  g.traverse(m => { if (!m.isMesh) return; const mt = m.material; const opaque = !mt.transparent && !mt.isMeshBasicMaterial; m.castShadow = opaque; m.receiveShadow = opaque; });
  [backW, leftW].forEach(w => { w.castShadow = false; });
  /* highlights */
  const focusMats = { motor: [motorM], sheave: [sheaveM], encoder: [encDisc.material, encHeadM], brake: [brakeM], cw: [cwPlate, cwFrame], ropes: [ropeM], tape: [tapeM], sensor: [sensorM] };
  let lastCarY = null;
  function update(t, s) {
    const y = s.carY ?? 0; car.position.y = y;
    const cwY = (TOP - 2.2) - (y - 0) - cwTopY + 1.0 - 0;            /* rope length constant: car up = cw down */
    cw.position.y = Math.max(PIT + .3, cwY);
    const carTop = y + CH + .62, cwTop = cw.position.y + cwTopY;
    ropes.forEach(({ up, dn }) => { const l1 = SHY - carTop; up.scale.y = l1; up.position.y = carTop + l1 / 2; const l2 = SHY - cwTop; dn.scale.y = l2; dn.position.y = cwTop + l2 / 2; });
    sheave.rotation.x = -(s.sheaveAngle ?? y / SHR);
    /* rope marks travel with the rope */
    /* rope marks are fixed points on the ropes (constant distance u from the car hitch), so they travel with the rope */
    const l1 = SHY - carTop, l2 = SHY - cwTop, Lr = l1 + Math.PI * SHR + l2;
    marks.forEach((m, i) => { const u = (i + .5) / marks.length * 26.5; const x = ROPEX[i % 5]; m.visible = u < Lr;
      if (u < l1) m.position.set(x, carTop + u, .1); else if (u < l1 + Math.PI * SHR) { const a = (u - l1) / SHR; m.position.set(x, SHY + SHR * Math.sin(a), SHZ + SHR * Math.cos(a)); m.rotation.x = a; } else { m.position.set(x, SHY - (u - l1 - Math.PI * SHR), CWZ); m.rotation.x = 0; } if (u < l1) m.rotation.x = 0; });
    /* travelling cable: from under the car down in a U, up to the fixing point on the back wall */
    if (lastCarY === null || Math.abs(lastCarY - y) > .004) { if (tcMesh) { tcMesh.geometry.dispose(); g.remove(tcMesh); } const low = Math.min(y, FIXY) - 1.2 - Math.abs(y - FIXY) * .08; tcMesh = new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3([P(-.55, y - .2, CZ0 + .1), P(-.6, (y + low) / 2, CZ0 - .05), P(-.62, low, CZ0 - .3), P(-.65, (FIXY + low) / 2, SZ0 + .12), P(-.7, FIXY, SZ0 + .05)]), 60, .025, 6), tcM); g.add(tcMesh); lastCarY = y; }
    /* brake arms */
    const b = s.brake ?? 1; armA.rotation.x = -.12 * (1 - b); armB.rotation.x = .12 * (1 - b);
    /* doors */
    Object.entries(landings).forEach(([n, L]) => { const k = (s.doors || {})[n] || 0; L.dl.position.x = -.28 - .5 * k; L.dr.position.x = .28 + .5 * k; L.up.material.color.setHex((s.calls?.up || []).includes(+n) ? 0xffb224 : 0x3a3a3a); L.dn.material.color.setHex((s.calls?.down || []).includes(+n) ? 0xffb224 : 0x3a3a3a); });
    const cd = s.carDoor || 0; carDoorL.position.x = -.21 - .4 * cd; carDoorR.position.x = .21 + .4 * cd;
    btn7.material.color.setHex((s.calls?.car || []).includes(7) ? 0xffb224 : 0x444444);
    /* sensor + magnets */
    const sg = s.sensor || 0; sensorM.emissive.setRGB(.5 * sg, .3 * sg, 0); sensorLed.material.color.setRGB(.2 + .8 * sg, .1 + .6 * sg, 0);
    Object.entries(magnets).forEach(([n, m]) => { const k = +n === s.magnetLit ? sg : 0; m.material.emissive.setRGB(.9 * k, .25 * k, 0); });
    const ep = s.encoderPulse || 0; encLed.material.color.setRGB(.2 + .8 * ep, .1 + .6 * ep, 0); encDisc.rotation.x = -(s.sheaveAngle ?? 0);
    /* request pulse along: button → down the travelling cable → up to the controller */
    const sig = s.signal || 0; pulse.material.opacity = sig > 0 && sig < 1 ? 1 : 0; pulseGlow.intensity = sig > 0 && sig < 1 ? 4 : 0;
    if (sig > 0 && sig < 1) { const pts = [P(.6, y + 1.2, CZ1 - .05), P(.2, y + .2, CZ0 + .1), P(-.55, y - .2, CZ0 + .1), P(-.7, FIXY, SZ0 + .05), P(-.9, MR - .2, SZ0 + .1), P(.9, MR + .3, -1.6), P(1.7, MR + 1.45, -1.32)]; const c = new THREE.CatmullRomCurve3(pts); const p = c.getPointAt(Math.min(1, sig)); pulse.position.copy(p); pulseGlow.position.copy(p); }
    screenM.color.setHex(sig >= 1 || (s.calls?.car || []).length ? 0x123b52 : 0x0b2a3a);
    rightWM.opacity = 1 - (s.cut ?? 1); rightW.visible = (s.cut ?? 1) < .99; glassM.opacity = .14 * (1 - .6 * (s.cut ?? 1));
    const F = s.focus || {}; for (const k in focusMats) { const f = F[k] || 0; focusMats[k].forEach(m => { if (!m.emissive) return; m.emissive.setRGB(.32 * f, .18 * f, .02 * f); }); }
  }
  return {
    group: g, car, cw, update, floorY, landings, magnets,
    points: { sheave: P(SHX, SHY, SHZ), motor: P(.62, SHY, SHZ), encoder: P(1.0, SHY, SHZ), brake: P(-.48, SHY + .3, SHZ), controller: P(1.7, MR + 1.45, -1.32), sensor: () => P(CX1 + .1, car.position.y + CH + .25, .6), cw: () => P(-.1, cw.position.y + 1.3, CWZ), ropes: () => P(0, (car.position.y + CH + SHY) / 2, .1), car: () => P(0, car.position.y + 1.2, CZC), btn: () => P(.63, car.position.y + 1.3, CZ1), magnet: n => P(TX, floorY(n) + CH + .25, TZ) },
    dims: { CH, CZC, CZ1, MR, SHY, TOP, PIT, TX, TZ, SZ1 }
  };
}
