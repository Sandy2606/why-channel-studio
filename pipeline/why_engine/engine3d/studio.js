/* WHY? engine 3D · documentary studio: renderer, kitchen counter, blurred real-location backdrop, warm key/rim lights.
   Matches a 3D object to the cinematic footage it is cut against (same counter, same warm evening light, same backdrop).

   makeRenderer(THREE, canvas, W, H) → renderer (ACES, sRGB, preserveDrawingBuffer for frame capture)
   kitchenStudio(THREE, scene, renderer, o) → { counter, backdrop, lights, setMood(k) }
     o: { bg: 'media/kitchen_bg.jpg'  blurred still from the real footage (no people)
          counterY: -15  top of the counter (cm)   backdropZ: -140   backdropW: 520
          tone: 0x0B0C0E  fog colour }
   granite(THREE) → CanvasTexture: speckled grey stone like the footage's counter.
   contactShadow(THREE, w, d) → soft dark plane to sit under an object (cheap, no shadow maps). */
import { RoomEnvironment } from './vendor/addons/RoomEnvironment.js';

export function makeRenderer(THREE, canvas, W = 1080, H = 1920) {
  const r = new THREE.WebGLRenderer({ canvas, antialias: true, preserveDrawingBuffer: true });
  r.setSize(W, H, false); r.setPixelRatio(1); r.toneMapping = THREE.ACESFilmicToneMapping; r.toneMappingExposure = 1.0; r.outputColorSpace = THREE.SRGBColorSpace;
  return r;
}

export function granite(THREE, size = 1024, seed = 3) {
  const c = document.createElement('canvas'); c.width = c.height = size; const x = c.getContext('2d');
  let s = seed; const rnd = () => (s = (s * 16807) % 2147483647) / 2147483647;
  x.fillStyle = '#5d5f62'; x.fillRect(0, 0, size, size);
  const cols = ['#2e2f31', '#3d3e40', '#77797c', '#8d8e90', '#a9a9a7', '#1f2022', '#6a6458'];
  for (let i = 0; i < size * size / 14; i++) { x.fillStyle = cols[(rnd() * cols.length) | 0]; const r = .6 + rnd() * 2.2; x.globalAlpha = .35 + rnd() * .6; x.fillRect(rnd() * size, rnd() * size, r, r); }
  x.globalAlpha = 1;
  const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t;
}

export function contactShadow(THREE, w, d, strength = .75) {
  const c = document.createElement('canvas'); c.width = c.height = 256; const x = c.getContext('2d');
  const g = x.createRadialGradient(128, 128, 10, 128, 128, 128); g.addColorStop(0, `rgba(0,0,0,${strength})`); g.addColorStop(.55, `rgba(0,0,0,${strength * .55})`); g.addColorStop(1, 'rgba(0,0,0,0)');
  x.fillStyle = g; x.fillRect(0, 0, 256, 256);
  const m = new THREE.Mesh(new THREE.PlaneGeometry(w, d), new THREE.MeshBasicMaterial({ map: new THREE.CanvasTexture(c), transparent: true, depthWrite: false }));
  m.rotation.x = -Math.PI / 2; return m;
}

export function kitchenStudio(THREE, scene, renderer, o = {}) {
  const Y = o.counterY ?? -15, tone = o.tone ?? 0x0B0C0E;
  const pm = new THREE.PMREMGenerator(renderer); scene.environment = pm.fromScene(new RoomEnvironment(), .04).texture; scene.environmentIntensity = o.envI ?? .45;
  scene.background = new THREE.Color(tone); scene.fog = new THREE.Fog(tone, o.fogNear ?? 170, o.fogFar ?? 420);
  /* counter: speckled stone top + front edge */
  const gt = granite(THREE); gt.repeat.set(3, 1.6);
  const top = new THREE.Mesh(new THREE.BoxGeometry(o.counterW ?? 300, 4, o.counterD ?? 120), new THREE.MeshStandardMaterial({ map: gt, roughness: .42, metalness: .05 }));
  top.position.set(0, Y - 2, (o.counterZ ?? 10)); scene.add(top);
  /* backdrop: the real location, blurred, on a gently curved wall far behind the subject */
  let backdrop = null;
  if (o.bg) {
    const tex = new THREE.TextureLoader().load(o.bg); tex.colorSpace = THREE.SRGBColorSpace;
    const bw = o.backdropW ?? 520, bh = bw * 1120 / 1536;
    const geo = new THREE.CylinderGeometry(o.backdropR ?? 260, o.backdropR ?? 260, bh, 48, 1, true, Math.PI * .72, Math.PI * .56);
    backdrop = new THREE.Mesh(geo, new THREE.MeshBasicMaterial({ map: tex, side: THREE.BackSide, fog: false, color: new THREE.Color(o.bgTint ?? 0xb8b0a4) }));
    backdrop.position.set(0, Y + bh / 2 - 30, (o.backdropZ ?? 0)); scene.add(backdrop);
  }
  /* lights: warm under-cabinet key (as in the footage), soft fill, cool rim to separate dark metal from the dark room */
  const hemi = new THREE.HemisphereLight(0xFFE3C2, 0x17120D, .55); scene.add(hemi);
  const key = new THREE.DirectionalLight(0xFFD7A8, 2.6); key.position.set(-30, 90, 70); scene.add(key);
  const fill = new THREE.DirectionalLight(0xFFC890, .7); fill.position.set(80, 20, 90); scene.add(fill);
  const rim = new THREE.DirectionalLight(0x8DB6FF, 1.4); rim.position.set(60, 40, -90); scene.add(rim);
  const rim2 = new THREE.DirectionalLight(0xFFB070, .9); rim2.position.set(-90, 30, -60); scene.add(rim2);
  return { counter: top, backdrop, lights: { hemi, key, fill, rim, rim2 }, setMood(k) { key.intensity = 2.6 * k; fill.intensity = .7 * k; } };
}
