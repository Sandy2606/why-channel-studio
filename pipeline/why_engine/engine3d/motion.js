/* WHY? engine · motion control (pure JS, no Three.js). Reusable for elevators, trains, braking, robots.
   sCurve({ dist, vmax, amax, jerk, dt }) → { T, at(τ) → { s, v, a }, tauAtS(s), decelStartS, decelStartT, vmaxReached }
     A jerk-limited ("S-curve") point-to-point move: speed rises smoothly, cruises, and falls smoothly to zero exactly
     at `dist`. The controller can start braking at the right point because it knows the distance left; the profile is
     symmetric here (accel = decel). Tabulated at dt (default 1 ms) and interpolated.
   warp(keys) → f(t) = τ  Monotone cubic (Fritsch–Carlson) time warp through [[videoTime, profileTime], …]:
     lets a real-time profile play slowed down in places (e.g. to fit narration) without speed jumps.
   Physical values are illustrative unless sourced (label the scene SIMPLIFIED). */
export function sCurve({ dist, vmax = 1.6, amax = .8, jerk = 1.0, dt = .001 }) {
  /* integrate an accelerate-to-vmax half, then find the cruise length that makes the total equal dist */
  const acc = []; let a = 0, v = 0, s = 0, t = 0, ph = 0;
  const tj = amax / jerk;
  let ta = Math.max(0, vmax / amax - tj);          /* constant-acceleration time */
  let vpeak = amax * (tj + ta);
  /* if the trip is too short to reach vmax, shrink vpeak by bisection on the half-distance */
  const halfDist = (vp) => { let a = 0, v = 0, s = 0; const tj2 = Math.min(tj, Math.sqrt(vp / jerk)); const am = jerk * tj2; const ta2 = Math.max(0, vp / am - tj2); const T = 2 * tj2 + ta2; for (let t = 0; t < T; t += dt) { const j = t < tj2 ? jerk : t < tj2 + ta2 ? 0 : -jerk; a += j * dt; v += a * dt; s += v * dt; } return s; };
  if (2 * halfDist(vpeak) > dist) { let lo = 0, hi = vpeak; for (let i = 0; i < 40; i++) { const m = (lo + hi) / 2; if (2 * halfDist(m) > dist) hi = m; else lo = m; } vpeak = lo; }
  const tj2 = Math.min(tj, Math.sqrt(vpeak / jerk)), am = jerk * tj2, ta2 = Math.max(0, vpeak / am - tj2), Th = 2 * tj2 + ta2;
  const sh = halfDist(vpeak), cruise = Math.max(0, (dist - 2 * sh) / vpeak), T = 2 * Th + cruise;
  const n = Math.ceil(T / dt) + 1, S = new Float64Array(n), Vv = new Float64Array(n), A = new Float64Array(n);
  a = 0; v = 0; s = 0;
  for (let i = 0; i < n; i++) {
    const tt = i * dt; let j;
    if (tt < Th) j = tt < tj2 ? jerk : tt < tj2 + ta2 ? 0 : -jerk;
    else if (tt < Th + cruise) j = 0, a = 0;
    else { const u = tt - Th - cruise; j = u < tj2 ? -jerk : u < tj2 + ta2 ? 0 : jerk; }
    S[i] = s; Vv[i] = v; A[i] = a;
    a += j * dt; if (tt >= Th && tt < Th + cruise) a = 0; v = Math.max(0, v + a * dt); s += v * dt;
  }
  const scale = dist / S[n - 1]; for (let i = 0; i < n; i++) S[i] *= scale;   /* exact landing */
  const at = (tau) => { const x = Math.max(0, Math.min(T, tau)) / dt; const i = Math.min(n - 2, Math.floor(x)), f = x - i; return { s: S[i] + (S[i + 1] - S[i]) * f, v: Vv[i] + (Vv[i + 1] - Vv[i]) * f, a: A[i] }; };
  const tauAtS = (sv) => { let lo = 0, hi = n - 1; while (hi - lo > 1) { const m = (lo + hi) >> 1; if (S[m] < sv) lo = m; else hi = m; } return lo * dt; };
  return { T, at, tauAtS, decelStartT: Th + cruise, decelStartS: S[Math.min(n - 1, Math.round((Th + cruise) / dt))], vmaxReached: vpeak };
}

export function warp(keys) {
  const x = keys.map(k => k[0]), y = keys.map(k => k[1]), n = x.length;
  const d = [], m = new Array(n).fill(0);
  for (let i = 0; i < n - 1; i++) d.push((y[i + 1] - y[i]) / (x[i + 1] - x[i]));
  m[0] = d[0]; m[n - 1] = d[n - 2];
  for (let i = 1; i < n - 1; i++) m[i] = d[i - 1] * d[i] <= 0 ? 0 : 3 * (d[i - 1] + d[i]) / ((2 * d[i] + d[i - 1]) / d[i - 1] + (d[i] + 2 * d[i - 1]) / d[i]);
  return (t) => {
    if (t <= x[0]) return y[0] + m[0] * (t - x[0]) * 0; if (t >= x[n - 1]) return y[n - 1] + (t - x[n - 1]) * 0;
    let i = 0; while (i < n - 2 && t > x[i + 1]) i++;
    const h = x[i + 1] - x[i], u = (t - x[i]) / h, u2 = u * u, u3 = u2 * u;
    return (2 * u3 - 3 * u2 + 1) * y[i] + (u3 - 2 * u2 + u) * h * m[i] + (-2 * u3 + 3 * u2) * y[i + 1] + (u3 - u2) * h * m[i + 1];
  };
}
