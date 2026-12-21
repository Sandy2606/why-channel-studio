"""Grade a linear float32 render from the Varanasi renderer: exposure, bloom, filmic curve, vignette, light grain.
Usage: python3 grade.py in.raw W H out.png [exposure] [bloom] [vignette] [warmth]"""
import sys, numpy as np, cv2

def load(path, w, h):
    return np.fromfile(path, dtype=np.float32).reshape(h, w, 3)

def filmic(x):
    # ACES-like curve (Narkowicz), applied per channel
    a, b, c, d, e = 2.51, 0.03, 2.43, 0.59, 0.14
    return np.clip((x * (a * x + b)) / (x * (c * x + d) + e), 0, 1)

def grade(img, exposure=1.0, bloom=0.12, vignette=0.35, warmth=0.0, seed=1, split=0.0):
    x = img * exposure
    if bloom > 0:
        h, w = x.shape[:2]
        bright = np.maximum(x - 1.0, 0)
        small = cv2.resize(bright, (w // 4, h // 4), interpolation=cv2.INTER_AREA)
        glow = np.zeros_like(small)
        for s in (2, 6, 16):
            glow += cv2.GaussianBlur(small, (0, 0), s * w / 1080)
        x = x + cv2.resize(glow, (w, h), interpolation=cv2.INTER_LINEAR) * bloom
    if warmth:
        x = x * np.array([1 + warmth, 1, 1 - warmth], np.float32)
    y = filmic(x) ** (1 / 2.2)
    if split:
        # split-tone: cool, slightly teal shadows and warm highlights, weighted by luminance
        lum = (y @ np.array([.2126, .7152, .0722], np.float32))[..., None]
        sh = np.clip(1 - lum * 2.2, 0, 1)
        y = y + split * (sh * np.array([-.05, .0, .06], np.float32) + (1 - sh) * lum * np.array([.02, .0, -.03], np.float32))
    if vignette:
        h, w = y.shape[:2]
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        r = ((xx / w - .5) ** 2) * 1.2 + ((yy / h - .5) ** 2)
        y = y * (1 - vignette * r)[..., None]
    rng = np.random.default_rng(seed)
    y = y + (rng.standard_normal(y.shape[:2]).astype(np.float32)[..., None] * 0.006)
    return np.clip(y, 0, 1)

def to8(y):
    return (y * 255 + .5).astype(np.uint8)

if __name__ == "__main__":
    a = sys.argv
    w, h = int(a[2]), int(a[3])
    vals = [float(v) for v in a[5:9]] + [None] * 4
    ex = vals[0] or 1.0
    bl = vals[1] if vals[1] is not None else .12
    vg = vals[2] if vals[2] is not None else .35
    wm = vals[3] if vals[3] is not None else 0
    out = to8(grade(load(a[1], w, h), ex, bl, vg, wm))
    cv2.imwrite(a[4], cv2.cvtColor(out, cv2.COLOR_RGB2BGR))
