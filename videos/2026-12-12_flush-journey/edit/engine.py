"""Flush Journey render engine: fixed plates as virtual sets + selective code motion.
All plates are 9:16. A camera is (cx, cy, zoom) in plate-normalised coords (zoom 1 = full plate)."""
import numpy as np, cv2, math, os
W, H, FPS = 1080, 1920, 30
ART = '/home/claude/review_v3/art/'
PL = '/home/claude/flush_prod/plates/'

_cache = {}
def plate(path, scale_to=None):
    """Load an RGB float32 plate (0..1). scale_to=(w,h) resizes once with INTER_AREA."""
    k = (path, scale_to)
    if k not in _cache:
        im = cv2.cvtColor(cv2.imread(path, cv2.IMREAD_COLOR), cv2.COLOR_BGR2RGB).astype(np.float32) / 255.
        if scale_to and (im.shape[1], im.shape[0]) != tuple(scale_to):
            im = cv2.resize(im, scale_to, interpolation=cv2.INTER_AREA if scale_to[0] < im.shape[1] else cv2.INTER_CUBIC)
        _cache[k] = im
    return _cache[k]

def ease(x): x = min(1., max(0., x)); return x * x * (3 - 2 * x)
def ease_io(x): x = min(1., max(0., x)); return 0.5 - 0.5 * math.cos(math.pi * x)
def lerp(a, b, x): return a + (b - a) * x
def clamp01(x): return min(1., max(0., x))
def prog(t, a, b): return clamp01((t - a) / (b - a)) if b > a else float(t >= a)

def camera(img, cx, cy, zoom, rot=0.0):
    """Render frame from plate img with centre (cx,cy) normalised and zoom (>=1)."""
    h, w = img.shape[:2]
    s = (W / w) * zoom  # plate px -> frame px
    # clamp centre so the view stays inside the plate
    hw, hh = W / s / 2, H / s / 2
    px = min(max(cx * w, hw), w - hw); py = min(max(cy * h, hh), h - hh)
    M = cv2.getRotationMatrix2D((px, py), rot, s)
    M[0, 2] += W / 2 - px; M[1, 2] += H / 2 - py
    return cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)

def feather(mask, r):
    if r <= 0: return mask
    k = int(r) * 2 + 1
    return cv2.GaussianBlur(mask, (k, k), r / 2)

def flow_shift(src, mask_box, t, vx, vy, period=1.2):
    """Classic two-phase flow map: the texture inside box drifts by (vx,vy) px/s, crossfading two phases so it never jumps.
    Returns the warped crop for box (x0,y0,x1,y1) of src."""
    x0, y0, x1, y1 = mask_box
    pad = int(max(abs(vx), abs(vy)) * period) + 4
    X0, Y0 = max(0, x0 - pad), max(0, y0 - pad); X1, Y1 = min(src.shape[1], x1 + pad), min(src.shape[0], y1 + pad)
    region = src[Y0:Y1, X0:X1]
    out = np.zeros((y1 - y0, x1 - x0, 3), np.float32)
    for ph in (0.0, 0.5):
        p = ((t / period) + ph) % 1.0
        wgt = 1 - abs(2 * p - 1)
        dx, dy = vx * period * (p - 0.5), vy * period * (p - 0.5)
        M = np.float32([[1, 0, -(x0 - X0) + dx], [0, 1, -(y0 - Y0) + dy]])
        # sample region shifted back by (dx,dy): content appears to move by +(dx,dy)
        M[0, 2] = -(x0 - X0) - dx * 0 + 0
        M = np.float32([[1, 0, X0 - x0 + dx], [0, 1, Y0 - y0 + dy]])
        warped = cv2.warpAffine(region, M, (x1 - x0, y1 - y0), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        out += warped * wgt
    return out

def flow_radial(src, box, t, vp, speed, period=1.6):
    """Texture drifts toward vanishing point vp (plate px): radial scale flow map (two phases)."""
    x0, y0, x1, y1 = box
    out = np.zeros((y1 - y0, x1 - x0, 3), np.float32)
    for ph in (0.0, 0.5):
        p = ((t / period) + ph) % 1.0; wgt = 1 - abs(2 * p - 1)
        k = 1 + speed * (p - 0.5)  # >1 samples farther out -> content shrinks toward vp
        M = np.float32([[k, 0, vp[0] - k * vp[0] - x0 * 0], [0, k, vp[1] - k * vp[1]]])
        # map output pixel (x,y) [in box coords] -> src coords: vp + k*((x+x0)-vp)
        Minv = np.float32([[k, 0, vp[0] + k * (x0 - vp[0])], [0, k, vp[1] + k * (y0 - vp[1])]])
        warped = cv2.warpAffine(src, Minv, (x1 - x0, y1 - y0), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REFLECT)
        out += warped * wgt
    return out

def paste(dst, crop, box, alpha):
    """Composite crop into dst inside box using alpha (2D, box-sized, 0..1)."""
    x0, y0, x1, y1 = box
    a = alpha[..., None]
    dst[y0:y1, x0:x1] = dst[y0:y1, x0:x1] * (1 - a) + crop * a

def vignette(shape, strength=0.35):
    h, w = shape[:2]
    y, x = np.ogrid[:h, :w]
    d = np.sqrt(((x - w / 2) / (w / 2)) ** 2 + ((y - h / 2) / (h / 2)) ** 2)
    return (1 - strength * np.clip(d - 0.55, 0, 1) ** 1.5).astype(np.float32)[..., None]

VIG = None
def finish(frame, vig=0.28, grain=0.012, seed=0):
    """Light finishing: vignette + very fine grain (σ ≤ 3/255 per methods note)."""
    global VIG
    if VIG is None: VIG = vignette((H, W), vig)
    f = frame * VIG
    if grain > 0:
        rng = np.random.default_rng(seed)
        f = f + rng.normal(0, grain, (H // 2, W // 2, 1)).repeat(2, 0).repeat(2, 1).astype(np.float32)
    return np.clip(f, 0, 1)

def to_u8(frame): return (np.clip(frame, 0, 1) * 255 + 0.5).astype(np.uint8)
