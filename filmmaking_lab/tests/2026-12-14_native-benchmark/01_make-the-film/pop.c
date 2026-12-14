/* "Why does popcorn pop?" : a custom CPU path for one physical transformation.
   Method: make-the-film (find what happens -> proof the doubt -> workprint -> look/name/change -> deliver).
   What happens: a kernel heats on an iron pan until the steam inside bursts the hull; the starch foams out,
   the kernel turns inside out and leaps, tumbles and lands.
   Renderer: signed-distance raymarching (kernel hull, two hull halves, seven noise-displaced foam lobes),
   soft shadows, AO, wet-iron reflection, heat shimmer, steam and hull-chip particles, bloom, filmic grade.
   Every frame is a pure function of t. Build: gcc -O3 -march=native -ffast-math -fopenmp pop.c -lm -o pop
   Usage: ./pop W H FPS SECONDS [t_still out.ppm] > raw_rgb24   (writes events.json beside it) */
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

typedef struct { float x, y, z; } v3;
static inline v3 V(float x, float y, float z) { v3 r = {x, y, z}; return r; }
static inline v3 add(v3 a, v3 b) { return V(a.x + b.x, a.y + b.y, a.z + b.z); }
static inline v3 sub(v3 a, v3 b) { return V(a.x - b.x, a.y - b.y, a.z - b.z); }
static inline v3 mul(v3 a, float s) { return V(a.x * s, a.y * s, a.z * s); }
static inline v3 vmul(v3 a, v3 b) { return V(a.x * b.x, a.y * b.y, a.z * b.z); }
static inline float dot(v3 a, v3 b) { return a.x * b.x + a.y * b.y + a.z * b.z; }
static inline float len(v3 a) { return sqrtf(dot(a, a)); }
static inline v3 nrm(v3 a) { return mul(a, 1.0f / (len(a) + 1e-9f)); }
static inline v3 cross(v3 a, v3 b) { return V(a.y * b.z - a.z * b.y, a.z * b.x - a.x * b.z, a.x * b.y - a.y * b.x); }
static inline float clampf(float v, float a, float b) { return v < a ? a : v > b ? b : v; }
static inline float mixf(float a, float b, float k) { return a + (b - a) * k; }
static inline v3 mix3(v3 a, v3 b, float k) { return add(a, mul(sub(b, a), k)); }
static inline float sstep(float a, float b, float x) { float t = clampf((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t); }
static inline float smin(float a, float b, float k) { float h = clampf(0.5f + 0.5f * (b - a) / k, 0, 1); return mixf(b, a, h) - k * h * (1 - h); }

/* ---------- value noise ---------- */
static inline float hash3(int x, int y, int z) { uint32_t h = (uint32_t)x * 374761393u + (uint32_t)y * 668265263u + (uint32_t)z * 2147483647u;   /* unsigned: no overflow UB */ h = (h ^ (h >> 13)) * 1274126177u; return ((h ^ (h >> 16)) & 0xffffff) / 16777216.0f; }
static float vnoise(v3 p) {
  int ix = (int)floorf(p.x), iy = (int)floorf(p.y), iz = (int)floorf(p.z);
  float fx = p.x - ix, fy = p.y - iy, fz = p.z - iz;
  fx = fx * fx * (3 - 2 * fx); fy = fy * fy * (3 - 2 * fy); fz = fz * fz * (3 - 2 * fz);
  float a = mixf(hash3(ix, iy, iz), hash3(ix + 1, iy, iz), fx), b = mixf(hash3(ix, iy + 1, iz), hash3(ix + 1, iy + 1, iz), fx);
  float c = mixf(hash3(ix, iy, iz + 1), hash3(ix + 1, iy, iz + 1), fx), d = mixf(hash3(ix, iy + 1, iz + 1), hash3(ix + 1, iy + 1, iz + 1), fx);
  return mixf(mixf(a, b, fy), mixf(c, d, fy), fz);
}
static float fbm(v3 p) { return 0.5f * vnoise(p) + 0.25f * vnoise(mul(p, 2.03f)) + 0.125f * vnoise(mul(p, 4.11f)); }

/* ---------- the event table (one clock for picture and sound) ---------- */
#define T_TREMBLE 1.6f
#define T_CRACK 3.85f
#define T_POP 4.2f
#define SLOW 0.38f            /* slow motion after the pop */
static float g_land = 0, g_land2 = 0;   /* computed below */
/* flight in scene units; a jump a few kernel-heights high */
static const float VY0 = 3.1f, VX0 = 0.55f, G = 9.0f, REST = 0.28f, BOUNCE = 0.32f;

typedef struct {
  float t, tremble, crack, pop, k;  /* k: foam growth 0..1+ */
  v3 pos; float rx, ry, rz;        /* body pose */
  float flash, shake;
} State;

static void pose(float t, State *s) {
  memset(s, 0, sizeof *s); s->t = t;
  s->tremble = sstep(T_TREMBLE, T_POP, t); s->tremble *= s->tremble;
  s->crack = sstep(T_CRACK, T_POP, t);
  float u = t - T_POP;
  s->pop = u > 0;
  float k = u > 0 ? 1 - expf(-u / 0.045f) : 0;            /* explosive growth */
  k *= 1 + 0.10f * expf(-u / 0.25f) * sinf(u * 30) * (u > 0); /* a small overshoot wobble */
  s->k = k;
  float baseY = 0.30f;
  s->pos = V(0, baseY, 0);
  if (t < T_POP) {
    float a = s->tremble * 0.07f;
    s->rz = a * sinf(t * 61) + a * 0.5f * sinf(t * 97 + 1);
    s->rx = a * 0.6f * sinf(t * 73 + 2);
    s->pos.y += s->tremble * 0.006f * fabsf(sinf(t * 83));
    s->ry = 0.35f;
  } else {
    float tau = u * SLOW;                                   /* physical time inside the slow motion */
    float tl = (2 * VY0) / G * 0.5f + sqrtf(VY0 * VY0 / (G * G)) * 0.5f; (void)tl;
    float t1 = 2 * VY0 / G;                                 /* first landing (lands back at base height + REST lift) */
    float y, x;
    if (tau < t1) { y = VY0 * tau - 0.5f * G * tau * tau; x = VX0 * tau; }
    else { float v2 = VY0 * BOUNCE, t2 = 2 * v2 / G, tb = tau - t1;
      x = VX0 * t1 + VX0 * 0.4f * fminf(tb, t2) + VX0 * 0.1f * fmaxf(0, tb - t2);
      y = tb < t2 ? v2 * tb - 0.5f * G * tb * tb : 0; }
    s->pos = V(x * 0.9f, baseY + REST * sstep(0, 0.08f, u) + y * 0.42f, 0);
    float spin = fminf(tau, t1) * 7.5f + (tau > t1 ? 0.6f * (1 - expf(-(tau - t1) * 6)) : 0);
    s->rz = -spin; s->rx = spin * 0.55f; s->ry = 0.35f + spin * 0.3f;
    s->flash = expf(-u / 0.06f);
    s->shake = expf(-u / 0.12f);
  }
}

/* ---------- scene SDF ---------- */
typedef struct { float d; int m; } Hit;
static State S;
static float CR[3][3];        /* body rotation (world -> body) */
static void rotm(float rx, float ry, float rz) {
  float cx = cosf(rx), sx = sinf(rx), cy = cosf(ry), sy = sinf(ry), cz = cosf(rz), sz = sinf(rz);
  float Rz[3][3] = {{cz, -sz, 0}, {sz, cz, 0}, {0, 0, 1}}, Rx[3][3] = {{1, 0, 0}, {0, cx, -sx}, {0, sx, cx}}, Ry[3][3] = {{cy, 0, sy}, {0, 1, 0}, {-sy, 0, cy}};
  float A[3][3], B[3][3];
  for (int i = 0; i < 3; i++) for (int j = 0; j < 3; j++) { A[i][j] = 0; for (int k = 0; k < 3; k++) A[i][j] += Ry[i][k] * Rx[k][j]; }
  for (int i = 0; i < 3; i++) for (int j = 0; j < 3; j++) { B[i][j] = 0; for (int k = 0; k < 3; k++) B[i][j] += A[i][k] * Rz[k][j]; }
  for (int i = 0; i < 3; i++) for (int j = 0; j < 3; j++) CR[i][j] = B[j][i];   /* transpose: world -> body */
}
static inline v3 tobody(v3 p) { v3 q = sub(p, S.pos); return V(CR[0][0] * q.x + CR[0][1] * q.y + CR[0][2] * q.z, CR[1][0] * q.x + CR[1][1] * q.y + CR[1][2] * q.z, CR[2][0] * q.x + CR[2][1] * q.y + CR[2][2] * q.z); }

static float kernelSDF(v3 p) {          /* teardrop kernel, ~0.5 tall, pointed at the bottom */
  float y = p.y, taper = 1.0f - 0.42f * sstep(0.1f, -0.30f, y);
  v3 r = V(0.20f * taper, 0.27f, 0.165f * taper);
  float k0 = len(V(p.x / r.x, p.y / r.y, p.z / r.z)), k1 = len(V(p.x / (r.x * r.x), p.y / (r.y * r.y), p.z / (r.z * r.z)));
  return k0 * (k0 - 1.0f) / (k1 + 1e-6f);
}
static const float LOBE[7][4] = {   /* direction (x,y,z) of the bloom, radius */
  {0.0f, 1.0f, 0.1f, 0.30f}, {0.85f, 0.45f, 0.2f, 0.26f}, {-0.8f, 0.55f, -0.1f, 0.27f}, {0.25f, 0.2f, 0.9f, 0.24f},
  {-0.3f, 0.25f, -0.9f, 0.25f}, {0.55f, -0.35f, -0.5f, 0.20f}, {-0.45f, -0.3f, 0.55f, 0.21f}};
static Hit scene(v3 pw) {
  Hit h = {1e9f, 0};
  v3 p = tobody(pw);
  if (len(p) > 1.25f) { h.d = len(p) - 1.1f; h.m = 0; return h; }   /* bounding sphere */
  float k = S.k;
  if (k <= 0) {
    float d = kernelSDF(p);
    if (S.crack > 0) {                  /* a seam opens before the burst */
      float seam = fabsf(p.x * 0.9f + p.z * 0.4f + 0.02f * sinf(p.y * 40)) - 0.004f - 0.006f * S.crack;
      d = fmaxf(d, -fmaxf(seam, -p.y - 0.05f + 0.4f * (1 - S.crack)));
    }
    h.d = d; h.m = 1; return h;
  }
  /* foam: lobes grow out of the centre */
  float n = fbm(mul(p, 7.0f));
  float foam = 1e9f;
  for (int i = 0; i < 7; i++) {
    v3 dir = nrm(V(LOBE[i][0], LOBE[i][1], LOBE[i][2]));
    v3 c = mul(dir, 0.20f * k);
    float r = LOBE[i][3] * (0.30f + 0.52f * k);
    foam = smin(foam, len(sub(p, c)) - r, 0.07f);
  }
  foam += (n - 0.5f) * 0.07f * k + 0.010f * sinf(p.x * 34) * sinf(p.y * 31) * k;
  /* the hull splits into two halves that fold open around the bottom */
  float ang = 1.9f * fminf(k, 1.0f);
  v3 hinge = V(0, -0.24f, 0);
  float best = 1e9f;
  for (int s = -1; s <= 1; s += 2) {
    v3 q = sub(p, hinge);
    float a = s * ang, ca = cosf(a), sa = sinf(a);
    q = V(ca * q.x + sa * q.y, -sa * q.x + ca * q.y, q.z);   /* rotate about z */
    q = add(q, hinge);
    q = sub(q, V(s * 0.03f * k, -0.04f * k, 0));
    float sc = 1.0f - 0.45f * fminf(k, 1.0f);   /* the hull shrinks to flakes on the foam */
    float shell = (fabsf(kernelSDF(mul(q, 1.0f / sc))) - 0.011f) * sc;
    shell = fmaxf(shell, -s * q.x);       /* keep one side */
    best = fminf(best, shell);
  }
  if (foam < best) { h.d = foam; h.m = 2; } else { h.d = best; h.m = 1; }
  return h;
}
static float sdf(v3 p) { return scene(p).d; }
static v3 normalAt(v3 p) {
  const float e = 0.0015f;
  return nrm(V(sdf(add(p, V(e, 0, 0))) - sdf(sub(p, V(e, 0, 0))), sdf(add(p, V(0, e, 0))) - sdf(sub(p, V(0, e, 0))), sdf(add(p, V(0, 0, e))) - sdf(sub(p, V(0, 0, e)))));
}
static int march(v3 ro, v3 rd, float tmax, float *tout, int *mat) {
  /* bounding sphere around the body */
  v3 oc = sub(ro, S.pos); float b = dot(oc, rd), c = dot(oc, oc) - 1.2f * 1.2f, disc = b * b - c;
  if (disc < 0) return 0;
  float t = fmaxf(0, -b - sqrtf(disc)), t1 = fminf(tmax, -b + sqrtf(disc));
  for (int i = 0; i < 110 && t < t1; i++) {
    Hit h = scene(add(ro, mul(rd, t)));
    if (h.d < 0.0007f * (1 + t)) { *tout = t; *mat = h.m; return 1; }
    t += h.d * 0.8f;
  }
  return 0;
}
static float softShadow(v3 ro, v3 rd) {
  v3 oc = sub(ro, S.pos); float b = dot(oc, rd), c = dot(oc, oc) - 1.2f * 1.2f;
  if (b * b - c < 0 || (-b + sqrtf(fmaxf(0, b * b - c))) < 0) return 1;
  float res = 1, t = 0.01f;
  for (int i = 0; i < 40 && t < 4; i++) { float h = sdf(add(ro, mul(rd, t))); if (h < 0.0005f) return 0; res = fminf(res, 9 * h / t); t += clampf(h, 0.01f, 0.2f); }
  return clampf(res, 0, 1);
}
static float ao(v3 p, v3 n) { float o = 0, w = 1; for (int i = 1; i <= 4; i++) { float h = 0.03f * i; o += w * (h - sdf(add(p, mul(n, h)))); w *= 0.6f; } return clampf(1 - 3.5f * o, 0, 1); }

/* ---------- lighting ---------- */
static v3 L_KEY, L_RIM;
static const v3 C_KEY = {3.2f, 2.85f, 2.4f}, C_RIM = {2.6f, 1.1f, 0.35f};
static v3 shadeObj(v3 p, v3 rd, int m) {
  v3 n = normalAt(p), v = mul(rd, -1);
  float sh = softShadow(add(p, mul(n, 0.004f)), L_KEY), occ = ao(p, n);
  v3 alb; float spec, rough, wrap;
  if (m == 1) { alb = V(0.78f, 0.38f, 0.08f); spec = 0.9f; rough = 0.15f; wrap = 0.35f; }   /* glossy amber hull */
  else { float f = fbm(mul(tobody(p), 13)); alb = mix3(V(0.62f, 0.56f, 0.45f), V(0.55f, 0.45f, 0.30f), f); spec = 0.10f; rough = 0.6f; wrap = 0.25f; }
  float ndl = (dot(n, L_KEY) + wrap) / (1 + wrap); ndl = fmaxf(ndl, 0);
  v3 hlf = nrm(add(L_KEY, v));
  float sp = powf(fmaxf(dot(n, hlf), 0), m == 1 ? 90.0f : 12.0f) * spec;
  float rim = powf(1 - fmaxf(dot(n, v), 0), 3) * (m == 1 ? 0.8f : 0.5f);
  float ndr = fmaxf((dot(n, L_RIM) + 0.3f) / 1.3f, 0);
  v3 col = vmul(alb, add(mul(C_KEY, ndl * sh), add(mul(C_RIM, ndr * 0.55f), V(0.10f, 0.09f, 0.10f))));
  col = mul(col, occ);
  col = add(col, mul(C_KEY, sp * sh));
  col = add(col, mul(V(1.0f, 0.55f, 0.2f), rim * 0.6f));
  if (m == 2) col = add(col, mul(V(0.30f, 0.20f, 0.10f), powf(fmaxf(0, dot(n, mul(L_KEY, -1))), 2) * 0.25f));   /* thin-foam glow */
  if (m == 1 && S.k <= 0) col = add(col, mul(V(1.0f, 0.35f, 0.05f), 0.25f * S.tremble * (0.6f + 0.4f * sinf(S.t * 40))));   /* heating glow */
  return col;
}
static v3 background(v3 rd, float sx, float sy) {
  /* dark kitchen, warm bokeh */
  v3 c = mix3(V(0.020f, 0.018f, 0.022f), V(0.07f, 0.045f, 0.03f), clampf(0.5f + rd.y, 0, 1));
  static const float B[6][4] = {{0.18f, 0.22f, 0.10f, 1.0f}, {0.78f, 0.15f, 0.07f, 0.8f}, {0.62f, 0.33f, 0.05f, 0.5f}, {0.10f, 0.42f, 0.06f, 0.4f}, {0.88f, 0.40f, 0.09f, 0.6f}, {0.40f, 0.09f, 0.05f, 0.7f}};
  for (int i = 0; i < 6; i++) { float dx = sx - B[i][0], dy = sy - B[i][1], d = sqrtf(dx * dx + dy * dy); float a = sstep(B[i][2], B[i][2] * 0.85f, d) * 0.10f * B[i][3]; c = add(c, mul(V(1.0f, 0.62f, 0.28f), a)); }
  return c;
}
static v3 shadePan(v3 p, v3 rd, float sx, float sy) {
  /* cast iron: dark, slightly oily; reflection of the object; heat tint near the centre */
  v3 n = V(0, 1, 0);
  float g = fbm(V(p.x * 9, 0, p.z * 9)), sc = fbm(V(p.x * 60, 1, p.z * 3));
  n = nrm(V((g - 0.5f) * 0.08f, 1, (sc - 0.5f) * 0.05f));
  float sh = softShadow(add(p, V(0, 0.002f, 0)), L_KEY);
  float ndl = fmaxf(dot(n, L_KEY), 0);
  v3 alb = mix3(V(0.035f, 0.032f, 0.032f), V(0.06f, 0.05f, 0.045f), g);
  v3 col = vmul(alb, add(mul(C_KEY, ndl * (0.35f + 0.65f * sh)), V(0.05f, 0.05f, 0.05f)));
  v3 r = sub(rd, mul(n, 2 * dot(rd, n)));
  float tr; int mr;
  float fres = 0.04f + 0.5f * powf(1 - fmaxf(0, -dot(rd, n)), 5);
  if (march(add(p, mul(n, 0.003f)), r, 6, &tr, &mr)) col = add(col, mul(shadeObj(add(p, mul(r, tr)), r, mr), 0.35f * (0.5f + fres)));
  else col = add(col, mul(background(r, sx, sy), 0.6f * fres));
  float hot = expf(-(p.x * p.x + p.z * p.z) / 0.9f);
  col = add(col, mul(V(0.30f, 0.07f, 0.01f), hot * 0.25f * (0.7f + 0.3f * S.tremble)));
  float fade = sstep(9.0f, 3.0f, len(p));
  return mix3(background(rd, sx, sy), col, fade);
}

/* ---------- particles (steam wisps, hull chips) : pure functions of t ---------- */
static float rnd1(int i, int k) { return hash3(i, k, 77); }
typedef struct { v3 p; float r, a; int kind; } Part;
static int particles(float t, Part *out, int max) {
  int n = 0;
  for (int i = 0; i < 26 && n < max; i++) {   /* steam: rising wisps from the hot kernel, then a burst at the pop */
    float life = 2.6f, born = T_TREMBLE - 0.8f + rnd1(i, 1) * 5.5f, age = t - born;
    if (age < 0 || age > life) continue;
    float u = age / life;
    v3 o = (born < T_POP) ? V(0, 0.45f, 0) : add(S.pos, V(0, 0.2f, 0));
    out[n].p = add(o, V((rnd1(i, 2) - 0.5f) * 0.5f * u + 0.12f * sinf(age * 2 + i), u * 1.3f, (rnd1(i, 3) - 0.5f) * 0.3f));
    out[n].r = 0.05f + 0.22f * u; out[n].a = 0.10f * sinf(3.14159f * u) * (born < T_POP ? 0.4f + 0.6f * S.tremble : 1.0f); out[n].kind = 0; n++;
  }
  if (t > T_POP) for (int i = 0; i < 40 && n < max; i++) {   /* the burst: hull chips and a steam puff */
    float u = (t - T_POP) * SLOW;
    v3 dir = nrm(V(rnd1(i, 4) - 0.5f, rnd1(i, 5) * 0.9f + 0.2f, rnd1(i, 6) - 0.5f));
    float sp = 1.2f + 2.0f * rnd1(i, 7);
    v3 p = add(V(0, 0.32f, 0), V(dir.x * sp * u, dir.y * sp * u - 0.5f * G * 0.35f * u * u, dir.z * sp * u));
    if (p.y < 0.01f) p.y = 0.01f;
    out[n].p = p; out[n].kind = i < 22 ? 1 : 0;
    out[n].r = out[n].kind ? 0.010f + 0.010f * rnd1(i, 8) : 0.05f + 0.20f * fminf(u * 2, 1);
    out[n].a = out[n].kind ? 1 : 0.10f * expf(-u * 2.5f);
    n++;
  }
  return n;
}

/* ---------- camera ---------- */
static v3 camPos, camF, camR, camU; static float camFov;
static void camera(float t) {
  float follow = t > T_POP ? sstep(T_POP, T_POP + 0.5f, t) : 0;
  v3 look = V(0.0f, 0.34f, 0);
  look = add(look, mul(sub(S.pos, V(0, 0.3f, 0)), 0.55f * follow));
  float push = sstep(0, T_POP, t);
  v3 eye = V(0.35f - 0.15f * push, 0.62f - 0.06f * push, 2.6f - 0.55f * push);
  eye = add(eye, V(0.25f * sstep(T_POP + 1.0f, 10, t), 0.25f * follow + 0.18f * sstep(T_POP + 1.5f, 10, t), 1.35f * sstep(T_POP - 0.05f, T_POP + 0.7f, t)));
  float sh = S.shake * 0.018f;
  eye = add(eye, V(sh * sinf(t * 90), sh * sinf(t * 113 + 1), 0));
  camPos = eye; camF = nrm(sub(look, eye)); camR = nrm(cross(camF, V(0, 1, 0))); camU = cross(camR, camF);
  camFov = 0.52f;
}

int main(int argc, char **argv) {
  int W = argc > 1 ? atoi(argv[1]) : 540, H = argc > 2 ? atoi(argv[2]) : 960, FPS = argc > 3 ? atoi(argv[3]) : 30;
  float DUR = argc > 4 ? atof(argv[4]) : 10.0f;
  float still = argc > 5 ? atof(argv[5]) : -1; const char *stillOut = argc > 6 ? argv[6] : 0;
  L_KEY = nrm(V(-0.55f, 0.75f, 0.45f)); L_RIM = nrm(V(0.7f, 0.15f, -0.7f));
  /* events for the sound (computed from the same physics) */
  float t1 = 2 * VY0 / G, t2 = 2 * VY0 * BOUNCE / G;
  g_land = T_POP + t1 / SLOW; g_land2 = g_land + t2 / SLOW;
  FILE *ev = fopen("events.json", "w");
  fprintf(ev, "{\"tremble\":%.4f,\"crack\":%.4f,\"pop\":%.4f,\"land\":%.4f,\"land2\":%.4f,\"duration\":%.3f}\n", T_TREMBLE, T_CRACK, T_POP, g_land, g_land2, DUR);
  fclose(ev);
  float *buf = malloc(sizeof(float) * 3 * W * H), *tmp = malloc(sizeof(float) * 3 * W * H);
  uint8_t *out = malloc(3 * W * H);
  int qw = W / 4, qh = H / 4; float *bl = malloc(sizeof(float) * 3 * qw * qh), *bl2 = malloc(sizeof(float) * 3 * qw * qh);
  int f0 = 0, f1 = (int)(DUR * FPS);
  if (still >= 0) { f0 = (int)(still * FPS + 0.5f); f1 = f0 + 1; }
  Part parts[96];
  for (int f = f0; f < f1; f++) {
    float t = (float)f / FPS;
    pose(t, &S); rotm(S.rx, S.ry, S.rz); camera(t);
    float aspect = (float)W / H, th = tanf(camFov * 0.5f);
#pragma omp parallel for schedule(dynamic, 4)
    for (int y = 0; y < H; y++) for (int x = 0; x < W; x++) {
      float sx = (x + 0.5f) / W, sy = (y + 0.5f) / H;
      v3 rd = nrm(add(camF, add(mul(camR, (2 * sx - 1) * th * aspect), mul(camU, (1 - 2 * sy) * th))));
      v3 col; float tt; int m;
      float tp = rd.y < 0 ? -camPos.y / rd.y : 1e9f;
      if (march(camPos, rd, fminf(tp, 20), &tt, &m)) col = shadeObj(add(camPos, mul(rd, tt)), rd, m);
      else if (tp < 1e8f) col = shadePan(add(camPos, mul(rd, tp)), rd, sx, sy);
      else col = background(rd, sx, sy);
      float *o = buf + 3 * (y * W + x); o[0] = col.x; o[1] = col.y; o[2] = col.z;
    }
    /* heat shimmer over the pan before the pop (screen-space warp of the lower half) */
    float shim = (t < T_POP ? 0.4f + 0.6f * S.tremble : expf(-(t - T_POP) * 2)) * 2.2f * W / 540.0f;
    memcpy(tmp, buf, sizeof(float) * 3 * W * H);
#pragma omp parallel for
    for (int y = H / 3; y < H; y++) {
      float band = sstep(H / 3.0f, H * 0.6f, y);
      for (int x = 0; x < W; x++) {
        float dx = shim * band * sinf(y * 0.09f + t * 9 + sinf(x * 0.03f + t * 3) * 2);
        int sx2 = (int)clampf(x + dx, 0, W - 1);
        float *o = buf + 3 * (y * W + x), *i2 = tmp + 3 * (y * W + sx2); o[0] = i2[0]; o[1] = i2[1]; o[2] = i2[2];
      }
    }
    /* particles: project and splat (soft additive steam, small lit chips) */
    int np = particles(t, parts, 96);
    for (int i = 0; i < np; i++) {
      v3 q = sub(parts[i].p, camPos); float z = dot(q, camF); if (z < 0.1f) continue;
      float px = (dot(q, camR) / (z * th * aspect) + 1) * 0.5f * W, py = (1 - dot(q, camU) / (z * th)) * 0.5f * H;
      float pr = parts[i].r / (z * th) * 0.5f * H;
      if (!(pr < 0.5f * H) || !(px > -W) || !(px < 2 * W) || !(py > -H) || !(py < 2 * H)) continue;   /* too close or off frame: skip before any float->int cast */
      int x0 = (int)(px - pr - 1), x1 = (int)(px + pr + 1), y0 = (int)(py - pr - 1), y1 = (int)(py + pr + 1);
      for (int y = y0 < 0 ? 0 : y0; y <= y1 && y < H; y++) for (int x = x0 < 0 ? 0 : x0; x <= x1 && x < W; x++) {
        float d = sqrtf((x - px) * (x - px) + (y - py) * (y - py)) / (pr + 1e-3f); if (d > 1) continue;
        float *o = buf + 3 * (y * W + x);
        if (parts[i].kind == 0) { float a = parts[i].a * (1 - d * d) * (0.6f + 0.4f * vnoise(V(x * 0.05f, y * 0.05f, t))); o[0] += a * 1.4f; o[1] += a * 1.3f; o[2] += a * 1.2f; }
        else { float a = sstep(1.0f, 0.7f, d); o[0] = mixf(o[0], 1.6f, a); o[1] = mixf(o[1], 0.75f, a); o[2] = mixf(o[2], 0.18f, a); }
      }
    }
    /* bloom at quarter size */
    for (int y = 0; y < qh; y++) for (int x = 0; x < qw; x++) {
      float s[3] = {0, 0, 0};
      for (int j = 0; j < 4; j++) for (int i = 0; i < 4; i++) { float *o = buf + 3 * ((y * 4 + j) * W + x * 4 + i); for (int c = 0; c < 3; c++) s[c] += fmaxf(0, o[c] - 0.85f); }
      for (int c = 0; c < 3; c++) bl[3 * (y * qw + x) + c] = s[c] / 16;
    }
    for (int pass = 0; pass < 3; pass++) {
      for (int y = 0; y < qh; y++) for (int x = 0; x < qw; x++) for (int c = 0; c < 3; c++) { float s = 0; for (int k = -4; k <= 4; k++) { int xx = x + k; xx = xx < 0 ? 0 : xx >= qw ? qw - 1 : xx; s += bl[3 * (y * qw + xx) + c]; } bl2[3 * (y * qw + x) + c] = s / 9; }
      for (int y = 0; y < qh; y++) for (int x = 0; x < qw; x++) for (int c = 0; c < 3; c++) { float s = 0; for (int k = -4; k <= 4; k++) { int yy = y + k; yy = yy < 0 ? 0 : yy >= qh ? qh - 1 : yy; s += bl2[3 * (yy * qw + x) + c]; } bl[3 * (y * qw + x) + c] = s / 9; }
    }
    /* grade: exposure + flash, filmic curve, warm, vignette, grain */
    float expo = 1.0f + 0.6f * S.flash;
#pragma omp parallel for
    for (int y = 0; y < H; y++) for (int x = 0; x < W; x++) {
      float *o = buf + 3 * (y * W + x); int bx = x / 4 < qw ? x / 4 : qw - 1, by = y / 4 < qh ? y / 4 : qh - 1;
      float vx = (x + 0.5f) / W - 0.5f, vy = (y + 0.5f) / H - 0.5f, vig = 1 - 0.9f * (vx * vx * 1.6f + vy * vy);
      float gr = (hash3(x, y, f) - 0.5f) * 0.025f;
      for (int c = 0; c < 3; c++) {
        float v = (o[c] + 0.9f * bl[3 * (by * qw + bx) + c]) * expo * vig;
        v = (v * (2.51f * v + 0.03f)) / (v * (2.43f * v + 0.59f) + 0.14f);   /* ACES fit */
        v = powf(clampf(v, 0, 1), 1 / 2.2f) + gr;
        out[3 * (y * W + x) + c] = (uint8_t)(clampf(v, 0, 1) * 255 + 0.5f);
      }
    }
    if (stillOut) { FILE *pf = fopen(stillOut, "wb"); fprintf(pf, "P6 %d %d 255\n", W, H); fwrite(out, 1, 3 * W * H, pf); fclose(pf); }
    else fwrite(out, 1, 3 * W * H, stdout);
    if (f % 30 == 0) fprintf(stderr, "frame %d\n", f);
  }
  return 0;
}
