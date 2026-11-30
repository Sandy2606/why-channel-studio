/* WHY? engine 3D · wave fields.
   standingWaves(THREE, { w, d, lambda }) → { mesh, update(t, k), spots(dims) }
     A horizontal slice through the field of a microwave cavity: where reflected waves overlap they reinforce (hot spots,
     amber) or cancel (cold spots, blue). Simplified: a product of two standing waves with half-wavelength spacing
     (λ ≈ 12.2 cm at 2.45 GHz → hot spots ≈ 6 cm apart). The pattern is fixed to the cavity, not to the turntable,
     which is why the turntable carries food through both. k: 0..1 visibility. A gentle shimmer shows it is a field. */
export function standingWaves(THREE, o = {}) {
  const w = o.w || 30, d = o.d || 35, lam = o.lambda || 12.2;
  const mat = new THREE.ShaderMaterial({
    uniforms: { uT: { value: 0 }, uK: { value: 0 }, uW: { value: w }, uD: { value: d }, uL: { value: lam } },
    transparent: true, depthWrite: false, depthTest: false, side: THREE.DoubleSide,
    vertexShader: 'varying vec2 vU; void main(){ vU = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position,1.); }',
    fragmentShader: `uniform float uT, uK, uW, uD, uL; varying vec2 vU;
      void main(){
        float x = (vU.x - .5) * uW, z = (vU.y - .5) * uD, kk = 6.2831853 / uL;
        float I = pow(sin(kk * x + .9) * sin(kk * z * .93 + 1.7), 2.);
        I = .82 * I + .18 * pow(sin(kk * (x * .7 + z * .7) + .4), 2.);
        I *= .92 + .08 * sin(uT * 3.);
        vec3 hot = vec3(1., .62, .12), cold = vec3(.18, .36, .85);
        vec3 c = mix(cold, hot, smoothstep(.18, .72, I));
        float edge = smoothstep(0., .05, vU.x) * smoothstep(1., .95, vU.x) * smoothstep(0., .05, vU.y) * smoothstep(1., .95, vU.y);
        gl_FragColor = vec4(c, uK * edge * (.36 + .4 * abs(I - .45)));
        #include <colorspace_fragment>
      }` });
  const mesh = new THREE.Mesh(new THREE.PlaneGeometry(w, d), mat); mesh.rotation.x = -Math.PI / 2; mesh.renderOrder = 5;
  /* world positions of a strong spot and a weak spot near the front (for labels) */
  const kk = 2 * Math.PI / lam;
  const findSpot = (hot, x0, z0) => { let best = null, bv = hot ? -1 : 9; for (let x = -w / 2 + 3; x <= w / 2 - 3; x += .25) for (let z = -d / 2 + 3; z <= d / 2 - 3; z += .25) { let I = Math.sin(kk * x + .9) ** 2 * Math.sin(kk * z * .93 + 1.7) ** 2; I = .82 * I + .18 * Math.sin(kk * (x * .7 + z * .7) + .4) ** 2; const dist = Math.hypot(x - x0, z - z0); const score = (hot ? I : -I) - dist * .02; if (best === null || score > bv) { bv = score; best = [x, z]; } } return best; };
  const sp = [findSpot(true, -6, 6), findSpot(true, 6, -6), findSpot(false, 6, 8), findSpot(false, -6, -8)];
  return {
    mesh, update(t, k) { mat.uniforms.uT.value = t; mat.uniforms.uK.value = k; mesh.visible = k > .01; },
    spots() { return sp.map(([x, z]) => mesh.localToWorld(new THREE.Vector3(x, z, 0))); }
  };
}

/* wavePath(THREE, curve, o) → a glowing wave drawn as a ribbon of points with a sinusoidal offset
   o: { n, amp, cycles, size, color } ; update(t, k, speed) moves the wave along the curve (used by microwave.js and mesh act). */
