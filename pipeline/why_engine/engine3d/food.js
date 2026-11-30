/* WHY? engine 3D · food props. Units: cm.
   biryaniBowl(THREE, o) → { group, bowl, grains, heat, update(t, s), surfaceY }
     A white ceramic bowl (lathe, glossy glaze) filled with biryani: instanced basmati grains (white, saffron, yellow),
     fried-onion flakes, a glazed chicken piece and a mint leaf, matching the hero bowl in the WHY? microwave footage.
     o: { r: 7.5 rim radius, h: 6 depth, grains: 2200, seed: 5, cut: false }
       cut: true → the bowl is sliced in half (−x side kept) and the cut face shows a heat map (see heatMat).
     s.heat: 0..1 drives the heat map; s.glow: 0..1 warm emissive on the food (energy absorbed, not a colour of the food).
   heatMat(THREE) → ShaderMaterial for a cross-section: temperature that rises fastest in the outer layers and slowest in a
     thick centre, with patchy, non-uniform spots (a simplified, qualitative map; no temperatures are implied). */
export function heatMat(THREE) {
  return new THREE.ShaderMaterial({
    uniforms: { uT: { value: 0 }, uR: { value: 7 }, uTop: { value: 4.6 }, uBot: { value: .6 }, uSeed: { value: 3.1 } },
    vertexShader: `varying vec3 vP; void main(){ vP = position; gl_Position = projectionMatrix * modelViewMatrix * vec4(position,1.0); }`,
    fragmentShader: `
      uniform float uT, uR, uTop, uBot, uSeed; varying vec3 vP;
      float h(vec2 p){ return fract(sin(dot(p, vec2(127.1,311.7))+uSeed)*43758.5453); }
      float n(vec2 p){ vec2 i=floor(p), f=fract(p); f=f*f*(3.-2.*f); return mix(mix(h(i),h(i+vec2(1,0)),f.x), mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x), f.y); }
      vec3 ramp(float x){
        vec3 c0=vec3(.10,.28,.62), c1=vec3(.30,.62,.86), c2=vec3(.96,.90,.74), c3=vec3(1.0,.70,.14), c4=vec3(.92,.30,.10);
        x=clamp(x,0.,1.); return x<.25?mix(c0,c1,x/.25):x<.5?mix(c1,c2,(x-.25)/.25):x<.75?mix(c2,c3,(x-.5)/.25):mix(c3,c4,(x-.75)/.25); }
      void main(){
        float r = length(vP.xz), y = vP.y;
        /* distance in from the nearest outer surface: top of the food, or the bowl wall/base */
        float wall = uR * (0.62 + 0.38 * clamp((y - uBot) / (uTop - uBot), 0., 1.)) - r;
        float d = min(uTop - y, wall); d = max(d, 0.);
        float pen = 0.35 + 3.8 * uT;                         /* how deep heating has reached */
        float T = uT * (0.25 + 0.95 * exp(-d / pen));       /* outer layers ahead, thick centre behind */
        T += (n(vP.xy * 1.7) - .5) * .22 * uT + (n(vP.xy * 4.3 + 7.) - .5) * .10 * uT;   /* uneven, patchy */
        gl_FragColor = vec4(ramp(T * 1.05), 1.0);
        #include <colorspace_fragment>
      }`
  });
}

export function biryaniBowl(THREE, o = {}) {
  const R = o.r ?? 7.5, Hh = o.h ?? 6, N = o.grains ?? 2200, cut = !!o.cut; let seed = o.seed ?? 5;
  const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
  const g = new THREE.Group();
  const phiStart = cut ? Math.PI : 0, phiLen = cut ? Math.PI : Math.PI * 2;
  /* bowl: a thick-walled lathe profile with a foot ring */
  const prof = []; const ri = R - .45;
  [[0, .0], [3.2, 0], [3.3, .45], [3.6, .5], [R * .62, .9], [R * .86, 2.6], [R, Hh], [R + .05, Hh + .08], [ri, Hh + .02], [ri * .86, 2.9], [ri * .6, 1.25], [0, 1.05]]
    .forEach(([x, y]) => prof.push(new THREE.Vector2(x, y)));
  const glaze = new THREE.MeshPhysicalMaterial({ color: 0xF6F3EC, roughness: .22, metalness: 0, clearcoat: 1, clearcoatRoughness: .12, side: THREE.DoubleSide });
  const bowl = new THREE.Mesh(new THREE.LatheGeometry(prof, 72, phiStart, phiLen), glaze); g.add(bowl);
  /* food mound */
  const top = Hh - .5, base = 1.1;
  const surfY = (r) => top + 1.6 * Math.max(0, 1 - (r / (ri * .95)) ** 2) - .2;
  const foodProf = []; for (let i = 0; i <= 16; i++) { const r = ri * .97 * (1 - i / 16); foodProf.push(new THREE.Vector2(r, surfY(r))); }
  foodProf.unshift(new THREE.Vector2(ri * .6, base + .1)); foodProf.unshift(new THREE.Vector2(0, base + .05));
  const foodBody = new THREE.Mesh(new THREE.LatheGeometry(foodProf.slice().reverse().map(v => v), 64, phiStart, phiLen), new THREE.MeshStandardMaterial({ color: 0xE9C27A, roughness: .85, side: THREE.DoubleSide }));
  g.add(foodBody);
  /* instanced basmati grains on the surface */
  const geo = new THREE.CapsuleGeometry(.085, .62, 3, 8); geo.rotateZ(Math.PI / 2);
  const gm = new THREE.MeshStandardMaterial({ roughness: .5, metalness: 0, emissive: 0x000000 });
  const grains = new THREE.InstancedMesh(geo, gm, N); const M4 = new THREE.Matrix4(), Q = new THREE.Quaternion(), E = new THREE.Euler(), P = new THREE.Vector3(), S = new THREE.Vector3(1, 1, 1);
  const cW = new THREE.Color(0xF7F1E2), cS = new THREE.Color(0xF08A1C), cY = new THREE.Color(0xF4C445), cC = new THREE.Color(0xE8DCC0);
  let k = 0;
  for (let i = 0; i < N * 3 && k < N; i++) {
    const r = ri * .95 * Math.sqrt(rnd()), a = rnd() * Math.PI * 2;
    if (cut && Math.cos(a) > -0.02) continue;          /* keep the −x half */
    const y = surfY(r) + (rnd() - .5) * .14;
    P.set(Math.cos(a) * r, y, Math.sin(a) * r); E.set((rnd() - .5) * .6, rnd() * 6.28, (rnd() - .5) * .5); Q.setFromEuler(E);
    S.set(.85 + rnd() * .35, 1, 1); M4.compose(P, Q, S); grains.setMatrixAt(k, M4);
    const u = rnd(); grains.setColorAt(k, u < .62 ? cW : u < .72 ? cC : u < .9 ? cS : cY); k++;
  }
  grains.count = k; grains.instanceMatrix.needsUpdate = true; g.add(grains);
  /* fried onion flakes */
  const on = new THREE.InstancedMesh(new THREE.BoxGeometry(.5, .06, .18), new THREE.MeshStandardMaterial({ color: 0x6B3712, roughness: .7 }), 60); let kn = 0;
  for (let i = 0; i < 200 && kn < 60; i++) { const r = ri * .9 * Math.sqrt(rnd()), a = rnd() * 6.28; if (cut && Math.cos(a) > -0.05) continue; P.set(Math.cos(a) * r, surfY(r) + .08, Math.sin(a) * r); E.set(0, rnd() * 6.28, (rnd() - .5) * .4); Q.setFromEuler(E); M4.compose(P, Q, S.set(1, 1, 1)); on.setMatrixAt(kn++, M4); }
  on.count = kn; g.add(on);
  /* chicken piece and mint leaf (whole bowl only) */
  let chicken = null;
  if (!cut) {
    const cg = new THREE.SphereGeometry(1.9, 32, 20); const pos = cg.attributes.position;
    for (let i = 0; i < pos.count; i++) { const x = pos.getX(i), y = pos.getY(i), z = pos.getZ(i); pos.setXYZ(i, x * 1.35 + .15 * Math.sin(z * 3), y * .72 + .1 * Math.sin(x * 4), z * .95); }
    cg.computeVertexNormals();
    chicken = new THREE.Mesh(cg, new THREE.MeshPhysicalMaterial({ color: 0x8E4116, roughness: .45, clearcoat: .5, clearcoatRoughness: .35 }));
    chicken.position.set(1.8, surfY(1.8) + .7, -1.2); chicken.rotation.set(.1, .6, .15); g.add(chicken);
    const ls = new THREE.Shape(); ls.moveTo(0, 0); ls.quadraticCurveTo(.9, .7, 0, 2.0); ls.quadraticCurveTo(-.9, .7, 0, 0);
    const leaf = new THREE.Mesh(new THREE.ShapeGeometry(ls, 12), new THREE.MeshStandardMaterial({ color: 0x3E8A2E, roughness: .5, side: THREE.DoubleSide }));
    leaf.rotation.set(-1.25, 0, .5); leaf.position.set(-1.6, surfY(1.6) + .25, 1.4); g.add(leaf);
    const leaf2 = leaf.clone(); leaf2.rotation.set(-1.1, 0, -1.9); leaf2.position.set(-.9, surfY(1) + .3, .9); leaf2.scale.setScalar(.8); g.add(leaf2);
  }
  /* cut face: heat map on the vertical section plane x = 0 */
  let heat = null;
  if (cut) {
    const sh = new THREE.Shape(); sh.moveTo(-ri * .6, base + .05);
    for (let i = 0; i <= 24; i++) { const r = -ri * .6 - (ri * .97 - ri * .6) * Math.min(1, i / 6); }
    const pts = [[0, base + .05], [ri * .6, base + .1]]; for (let i = 0; i <= 16; i++) { const r = ri * .97 * (i / 16); pts.push([r, surfY(r)]); }
    const sec = new THREE.Shape(); sec.moveTo(-pts[pts.length - 1][0], pts[pts.length - 1][1]);
    /* closed outline: left surface → base → right surface */
    const outline = []; for (let i = 16; i >= 0; i--) { const r = ri * .97 * (i / 16); outline.push([-r, surfY(r)]); }
    for (let i = 1; i <= 16; i++) { const r = ri * .97 * (i / 16); outline.push([r, surfY(r)]); }
    /* down the inside of the wall and along the base, back to the start */
    outline.push([ri * .86, 2.9], [ri * .6, 1.3], [0, 1.1], [-ri * .6, 1.3], [-ri * .86, 2.9]);
    sec.moveTo(...outline[0]); outline.slice(1).forEach(p => sec.lineTo(...p));
    const sg = new THREE.ShapeGeometry(sec, 1); /* x across, y up, in the plane z = 0 → rotate so the face points +x */
    const hm = heatMat(THREE); hm.uniforms.uR.value = ri * .97; hm.uniforms.uTop.value = top + 1.4; hm.uniforms.uBot.value = base;
    /* the shader reads position.xz as radius: in this face local x is the radius axis, so feed (x, y, 0) */
    heat = new THREE.Mesh(sg, hm); heat.rotation.y = Math.PI / 2; heat.position.x = .01; g.add(heat);
    /* bowl wall section strips (white ceramic cut) */
    const wallSec = new THREE.Shape(); const wp = prof.map(v => [v.x, v.y]);
    wallSec.moveTo(wp[0][0], wp[0][1]); wp.slice(1).forEach(p => wallSec.lineTo(p[0], p[1]));
    const ws1 = new THREE.Mesh(new THREE.ShapeGeometry(wallSec), new THREE.MeshStandardMaterial({ color: 0xEDE8DE, roughness: .6, side: THREE.DoubleSide }));
    ws1.rotation.y = Math.PI / 2; ws1.position.x = .02; g.add(ws1); const ws2 = ws1.clone(); ws2.scale.x = -1; g.add(ws2);
  }
  function update(t, s = {}) {
    const gl = s.glow || 0; gm.emissive.setRGB(.35 * gl, .17 * gl, .02 * gl);
    if (heat) heat.material.uniforms.uT.value = s.heat || 0;
  }
  return { group: g, bowl, grains, heat, chicken, update, surfaceY: surfY(0) };
}

/* riceMacro(THREE, scene, o) → { hero, update(t, s) }  Units: mm. A bed of cooked basmati grains seen in macro, one hero grain
   in the centre. s.inner: 0..1 the hero grain turns translucent and tiny water glints appear inside it (the way into the
   molecular view). Grain ≈ 7 mm long (cooked basmati is longer; the scale chip says ≈). */
export function riceMacro(THREE, scene, o = {}) {
  let seed = o.seed ?? 4; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
  const grainGeo = (len, r) => {
    const g = new THREE.CapsuleGeometry(r, len, 8, 24); g.rotateZ(Math.PI / 2); const p = g.attributes.position;
    for (let i = 0; i < p.count; i++) { const x = p.getX(i), y = p.getY(i), z = p.getZ(i); const taper = 1 - .18 * (x / (len / 2 + r)) ** 2; const bump = 1 + .025 * Math.sin(x * 5.1 + z * 3.3) + .02 * Math.sin(y * 7 + x * 2); p.setXYZ(i, x, y * taper * bump, z * taper * bump * .92); }
    g.computeVertexNormals(); return g;
  };
  const geo = grainGeo(6.2, .62);
  const mat = new THREE.MeshPhysicalMaterial({ color: 0xF6EFE0, roughness: .38, metalness: 0, clearcoat: .5, clearcoatRoughness: .4, sheen: .6, sheenColor: new THREE.Color(0xFFF1D6), emissive: 0x3a2a12, emissiveIntensity: .25 });
  const saff = mat.clone(); saff.color.set(0xF29A2E); saff.emissive.set(0x4a2304);
  const yel = mat.clone(); yel.color.set(0xF3C653);
  const bed = new THREE.Group(); scene.add(bed);
  const mats = [mat, saff, yel], N = 1800, inst = mats.map(m => new THREE.InstancedMesh(geo, m, N)), cnt = [0, 0, 0];
  const M4 = new THREE.Matrix4(), Qt = new THREE.Quaternion(), Eu = new THREE.Euler(), Pv = new THREE.Vector3(), Sv = new THREE.Vector3(1, 1, 1);
  for (let i = 0; i < N; i++) {
    const u = rnd(), w = u < .66 ? 0 : u < .86 ? 1 : 2; const a = rnd() * Math.PI * 2, r = 1.6 + Math.sqrt(rnd()) * 24;
    Pv.set(Math.cos(a) * r, -1.0 - rnd() * 2.4 - r * .03, Math.sin(a) * r); Eu.set((rnd() - .5) * .7, rnd() * 6.28, (rnd() - .5) * .5); Qt.setFromEuler(Eu);
    M4.compose(Pv, Qt, Sv); inst[w].setMatrixAt(cnt[w]++, M4);
  }
  inst.forEach((m, i) => { m.count = cnt[i]; bed.add(m); });
  const heroMat = mat.clone(); heroMat.transparent = true;
  const hero = new THREE.Mesh(geo, heroMat); hero.position.set(0, 0, 0); hero.rotation.set(.12, .5, .05); scene.add(hero);
  /* water glints inside the hero grain */
  const n = 260, gp = new Float32Array(n * 3); for (let i = 0; i < n; i++) { const x = (rnd() - .5) * 6.6, rr = .8 * Math.sqrt(rnd()) * (1 - .3 * (x / 3.3) ** 2), a = rnd() * 6.28; gp.set([x, Math.cos(a) * rr, Math.sin(a) * rr * .9], i * 3); }
  const gg = new THREE.BufferGeometry(); gg.setAttribute('position', new THREE.BufferAttribute(gp, 3));
  const c = document.createElement('canvas'); c.width = c.height = 32; const x = c.getContext('2d'); const rg = x.createRadialGradient(16, 16, 0, 16, 16, 16); rg.addColorStop(0, 'rgba(210,235,255,1)'); rg.addColorStop(.4, 'rgba(120,180,255,.5)'); rg.addColorStop(1, 'rgba(80,140,255,0)'); x.fillStyle = rg; x.fillRect(0, 0, 32, 32);
  const glints = new THREE.Points(gg, new THREE.PointsMaterial({ size: .16, map: new THREE.CanvasTexture(c), transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, opacity: 0 }));
  hero.add(glints);
  return {
    hero, update(t, s = {}) {
      const k = s.inner || 0; heroMat.opacity = 1 - .55 * k; heroMat.depthWrite = k < .5; glints.material.opacity = k; glints.rotation.x = t * .2;
      bed.position.y = 0;
    }
  };
}
