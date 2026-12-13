import cv2, json, numpy as np
from scipy.optimize import minimize
from matplotlib.path import Path as MP
i = cv2.imread('/home/claude/mumbai/assets_in/maps/1843_Murphy_Map_of_Island_of_Bombay_and_Colaba.png'); Hm, Wm = i.shape[:2]
hsv = cv2.cvtColor(i, cv2.COLOR_BGR2HSV)
m = ((hsv[..., 1] > 60) & (hsv[..., 2] < 250)).astype(np.uint8)
m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)); m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((7, 7), np.uint8))
m[int(Hm * .74):, :int(Wm * .56)] = 0; m[:int(Hm * .13)] = 0; m[:, int(Wm * .84):] = 0; m[:int(Hm * .25), :int(Wm * .22)] = 0                       # title block, margins
geo = json.loads(open('/home/claude/why-channel-studio/pipeline/why_engine/productions/mumbai/media/geo.js').read().split('=', 1)[1].rstrip(';\n'))
X0, Z0, ST = -700, -1300, 5; NX, NZ = 300, 480
gx, gz = np.meshgrid(X0 + np.arange(NX) * ST, Z0 + np.arange(NZ) * ST); pts = np.c_[gx.ravel(), gz.ravel()]
tgt = np.zeros(len(pts), bool)
for p in list(geo['ISL'].values()): tgt |= MP(np.array(p)).contains_points(pts)
tgt = tgt.reshape(NZ, NX).astype(np.float32)
roi = np.zeros_like(tgt); roi[(gz > -950) & (gz < 950) & (gx > -560) & (gx < 560)] = 1     # judge only where our world is
def warp(p):
    s, th, tx, tz, k = p; c, sn = np.cos(np.radians(th)), np.sin(np.radians(th))
    A = np.array([[s * k * c, -s * sn, tx], [s * k * sn, s * c, tz]])           # map px -> world
    # world grid px -> world: x = X0 + col*ST ; compose to map px -> grid px
    G = np.array([[1 / ST, 0, -X0 / ST], [0, 1 / ST, -Z0 / ST], [0, 0, 1]]) @ np.vstack([A, [0, 0, 1]])
    return cv2.warpAffine(m.astype(np.float32), G[:2], (NX, NZ), flags=cv2.INTER_LINEAR), A
def cost(p):
    w, _ = warp(p); inter = (w * tgt * roi).sum(); uni = (np.maximum(w, tgt) * roi).sum(); return -inter / max(uni, 1) + abs(p[4] - 1) * .3
ys, xs = np.nonzero(m); mb = (xs.min(), ys.min(), xs.max(), ys.max())
isl = np.vstack([np.array(p) for p in geo['ISL'].values()]); ib = (isl[:, 0].min(), isl[:, 1].min(), isl[:, 0].max(), isl[:, 1].max())
s0 = (ib[3] - ib[1]) / (mb[3] - mb[1])
best = None
for th in (-8, -3, 2, 7):
    for dz in (-150, -50, 50, 150):
        p0 = [s0, th, ib[0] - mb[0] * s0, ib[1] - mb[1] * s0 + dz - 150, 1.0]
        r = minimize(cost, p0, method='Nelder-Mead', options={'maxiter': 1500, 'xatol': .05, 'fatol': 1e-5})
        if best is None or r.fun < best.fun: best = r; print(th, dz, r.fun)
p = best.x; w, A = warp(p); print('params', p, 'IoU', -best.fun)
json.dump({'A': A.tolist(), 'size': [Wm, Hm]}, open('fit1843.json', 'w'))
vis = np.dstack([tgt * 255, w * 255, np.zeros_like(w)]).astype(np.uint8); cv2.imwrite('fit1843.png', cv2.resize(vis, (NX * 2, NZ * 2)))
