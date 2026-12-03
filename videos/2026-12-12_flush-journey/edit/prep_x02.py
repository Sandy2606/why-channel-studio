"""Prepare HY-X02: 9:16 hi-res plate (ESRGAN x4 crop), clean plate (baked flocs inpainted), and real floc cut-outs."""
import cv2, numpy as np, json
NAT = cv2.imread('/home/claude/review_v3/art/HYD/HY-X02_native.png')
X4 = cv2.imread('/home/claude/review_v2_test/HY-X02_SBR_basin_x4.png')
H, W = NAT.shape[:2]
# floc mask on the native plate (same method as the v2 test, ROI extended to 545)
roi = np.zeros((H, W), np.uint8); roi[375:548, 20:525] = 255
lab = cv2.cvtColor(NAT, cv2.COLOR_BGR2LAB).astype(np.float32)
labbg = cv2.cvtColor(cv2.medianBlur(NAT, 31), cv2.COLOR_BGR2LAB).astype(np.float32)
d = np.sqrt(((lab - labbg) ** 2)[..., 1:].sum(-1)) + np.abs(lab[..., 0] - labbg[..., 0]) * .6
mask = ((d > 14) & (roi > 0)).astype(np.uint8) * 255
mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, np.ones((2, 2), np.uint8))
n, lbl, st, _ = cv2.connectedComponentsWithStats(cv2.dilate(mask, np.ones((5, 5), np.uint8)))
keep = np.zeros_like(mask); comps = []
for i in range(1, n):
    x, y, w, h, a = st[i]
    if a >= 25: keep[lbl == i] = 255; comps.append((x, y, w, h, i))
# clean plate at x4: upscale mask, dilate, inpaint
k4 = cv2.resize(keep, (W * 4, H * 4), interpolation=cv2.INTER_NEAREST)
k4 = cv2.dilate(k4, np.ones((9, 9), np.uint8))
clean4 = cv2.inpaint(X4, k4, 7, cv2.INPAINT_TELEA)
# 9:16 crop: native x 90..497 (407 px) full height -> 1080x1920
cx0, cx1 = 90 * 4, 497 * 4
def crop916(img): return cv2.resize(img[:, cx0:cx1], (1080, 1920), interpolation=cv2.INTER_AREA)
cv2.imwrite('/home/claude/flush_prod/plates/X02_916.png', crop916(X4))
cv2.imwrite('/home/claude/flush_prod/plates/X02_916_clean.png', crop916(clean4))
# floc sprites from the native plate (Lanczos to plate scale), alpha from the soft colour-difference
S = 1080 / 407
sprites = []
dsoft = np.clip((d - 8) / 16, 0, 1)
for (x, y, w, h, i) in comps:
    if w * h < 60: continue
    pad = 3
    x0, y0, x1, y1 = max(0, x - pad), max(0, y - pad), min(W, x + w + pad), min(H, y + h + pad)
    rgb = NAT[y0:y1, x0:x1]; a = (dsoft[y0:y1, x0:x1] * (lbl[y0:y1, x0:x1] == i)).astype(np.float32)
    a = cv2.GaussianBlur(a, (3, 3), 0)
    big = cv2.resize(rgb, (int((x1 - x0) * S), int((y1 - y0) * S)), interpolation=cv2.INTER_LANCZOS4)
    ab = cv2.resize(a, (big.shape[1], big.shape[0]), interpolation=cv2.INTER_LINEAR)
    rgba = np.dstack([big, (np.clip(ab * 1.4, 0, 1) * 255).astype(np.uint8)])
    fn = f'/home/claude/flush_prod/plates/floc_{len(sprites):02d}.png'; cv2.imwrite(fn, rgba)
    sprites.append({'file': fn, 'x': (x0 - 90) * S, 'y': y0 * S, 'w': big.shape[1], 'h': big.shape[0]})
json.dump(sprites, open('/home/claude/flush_prod/plates/flocs.json', 'w'), indent=0)
print(len(sprites), 'floc sprites')
