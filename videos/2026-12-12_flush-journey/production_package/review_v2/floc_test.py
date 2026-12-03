"""Feasibility: separate the baked-in flocs of HY-X02 into a clean plate + real floc cut-outs."""
import sys, cv2, numpy as np

src, out = sys.argv[1], sys.argv[2]
im = cv2.imread(src)
H, W = im.shape[:2]
# Underwater section only (between the waterline and the diffuser grid).
roi = np.zeros((H, W), np.uint8); roi[375:525, 20:525] = 255
lab = cv2.cvtColor(im, cv2.COLOR_BGR2LAB).astype(np.float32)
bg = cv2.medianBlur(im, 31)
labbg = cv2.cvtColor(bg, cv2.COLOR_BGR2LAB).astype(np.float32)
d = np.sqrt(((lab - labbg) ** 2)[..., 1:].sum(-1)) + np.abs(lab[..., 0] - labbg[..., 0]) * 0.6
mask = ((d > 14) & (roi > 0)).astype(np.uint8) * 255
mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, np.ones((2, 2), np.uint8))
mask = cv2.dilate(mask, np.ones((5, 5), np.uint8))
n, lbl, stats, _ = cv2.connectedComponentsWithStats(mask)
keep = np.zeros_like(mask)
flocs = 0
for i in range(1, n):
    x, y, w, h, a = stats[i]
    if a >= 25:
        keep[lbl == i] = 255; flocs += 1
clean = cv2.inpaint(im, keep, 9, cv2.INPAINT_TELEA)
vis = im.copy(); vis[keep > 0] = (0, 0, 255)
cv2.imwrite(out + '_mask.png', keep); cv2.imwrite(out + '_clean.png', clean)
cv2.imwrite(out + '_compare.png', np.hstack([im, vis, clean]))
print('floc components kept:', flocs)
