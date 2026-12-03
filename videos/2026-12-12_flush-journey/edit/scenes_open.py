"""HYD opening scenes S1–S4: bathroom (HY-A01) -> apartment stack (HY-A02) -> Metro road (HY-X01 populated) -> sewer (HY-X01 clean).
Coordinates are in 1080x1920 plate space; hi-res plates are scaled by sf = plate_w / 1080."""
import numpy as np, cv2, math, os
from engine import *

ART = '/home/claude/review_v3/art/'
STREAK = cv2.cvtColor(cv2.imread(ART + 'shared/flow_streaks_tile.png', cv2.IMREAD_UNCHANGED), cv2.COLOR_BGRA2RGBA).astype(np.float32) / 255.

def hires(name, native):
    """Prefer the ESRGAN x4 plate (downscaled to 2x of 1080 = 2160 wide); fall back to the 1080 export."""
    p = PL + name + '_x4.png'
    if os.path.exists(p): return plate(p, (2160, 3840))
    return plate(native, (1080, 1920))

STREAK_V = np.ascontiguousarray(STREAK.transpose(1, 0, 2))
def streak_layer(w, h, t, vx, vy, tint, scale=1.0, vertical=None):
    """Tiled streak texture (RGBA) scrolled by (vx,vy) px/s; streaks run along the flow. Returns rgb, alpha (h,w)."""
    if vertical is None: vertical = abs(vy) > abs(vx)
    src = STREAK_V if vertical else STREAK
    th, tw = src.shape[:2]
    tile = src if scale == 1 else cv2.resize(src, (max(4, int(tw * scale)), max(4, int(th * scale))))
    tile = cv2.GaussianBlur(tile, (3, 3), 0)
    th, tw = tile.shape[:2]
    reps = (h // th + 2, w // tw + 2)
    big = np.tile(tile, (reps[0], reps[1], 1))
    ox = int(-vx * t) % tw; oy = int(-vy * t) % th
    crop = big[oy:oy + h, ox:ox + w]
    a = np.clip(crop[..., 3] * 3.0, 0, 1)
    rgb = np.ones((h, w, 3), np.float32) * np.array(tint, np.float32)
    return rgb, a

# ---------------- S1 · bathroom ----------------
A01_GLASS = None
def a01_glass(sf):
    global A01_GLASS
    if A01_GLASS is None or A01_GLASS[0] != sf:
        m = cv2.imread('/home/claude/review_v3/masks/HY-A01_flow_guide.png', 0).astype(np.float32) / 255.
        m = cv2.erode(m, np.ones((5, 5), np.uint8))  # ~2 px inside the frame
        m = cv2.resize(m, (int(1080 * sf), int(1920 * sf)), interpolation=cv2.INTER_LINEAR)
        m = feather(m, 2 * sf)
        A01_GLASS = (sf, m)
    return A01_GLASS[1]

def s1_frame(t, T):
    """T: dict of times (global seconds) for this scene."""
    img = hires('HY-A01', ART + 'HYD/HY-A01_1080x1920.png').copy(); sf = img.shape[1] / 1080
    # flush plate press (big button centre ~ (353,565) r 28)
    kp = prog(t, T['press'], T['press'] + .08) * (1 - prog(t, T['press'] + .32, T['press'] + .5))
    if kp > 0:
        cx, cy, r = int(353 * sf), int(565 * sf), int(30 * sf)
        y0, y1, x0, x1 = cy - r, cy + r, cx - r, cx + r
        yy, xx = np.ogrid[y0:y1, x0:x1]
        d = np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2) / r
        a = np.clip((1 - d) * 4, 0, 1) * kp
        shade = 1 - 0.16 * a - 0.10 * np.clip((yy - cy) / r, -1, 1) * a  # inner shadow toward bottom
        img[y0:y1, x0:x1] *= shade[..., None]
    # inspection window: dark before the surge, flowing water after the front passes
    gm = a01_glass(sf); x0, y0, x1, y1 = int(440 * sf), int(1572 * sf), int(811 * sf), int(1694 * sf)
    ts = t - T['flush']
    base = img[y0:y1, x0:x1].copy()
    # seamless scrolling texture made only from the glass interior (never the frame), mirrored horizontally
    global A01_TEX
    try: A01_TEX
    except NameError: A01_TEX = None
    if A01_TEX is None or A01_TEX[0] != sf:
        ix0, ix1 = int(458 * sf), int(795 * sf); iy0, iy1 = y0, y1
        tex = img[iy0:iy1, ix0:ix1].copy()
        k = int(70 * sf); w_ = tex.shape[1]
        ramp = np.linspace(0, 1, k)[None, :, None].astype(np.float32)
        loop = tex[:, :w_ - k].copy()
        loop[:, :k] = tex[:, w_ - k:] * (1 - ramp) + tex[:, :k] * ramp
        A01_TEX = (sf, loop)
    tex = A01_TEX[1]; tw = tex.shape[1]; bw = x1 - x0
    ts_ = max(0.0, ts)
    off = (40 * t + 260 * max(0.0, ts_ - .45)) * sf  # integral of the ramped speed (approx.)
    big = np.hstack([tex, tex, tex])
    o = int(off) % tw
    flowing = big[:, tw - o: tw - o + bw]
    if flowing.shape[1] < bw: flowing = np.pad(flowing, ((0, 0), (0, bw - flowing.shape[1]), (0, 0)), mode='edge')
    rgb, a = streak_layer(x1 - x0, y1 - y0, t, 520 * sf, 0, (1.0, .93, .78), scale=.6 * sf)
    flowing = flowing * (1 - .12 * a[..., None]) + rgb * .12 * a[..., None]
    # surge front L->R
    xs = np.linspace(440, 811, x1 - x0)[None, :]
    front = 440 + (ts / .75) * 420
    wet = np.clip((front - xs) / 50 + .5, 0, 1)
    foam = np.exp(-((xs - front) / 40) ** 2) * (ts > 0) * (ts < 1.4) * (0.4 + 0.6 * a)
    dark = base * .32 + np.array([.05, .04, .03], np.float32)
    content = dark * (1 - wet[..., None]) + flowing * wet[..., None] + foam[..., None] * np.array([.30, .27, .22], np.float32)
    paste(img, content, (x0, y0, x1, y1), gm[y0:y1, x0:x1])
    # camera
    cxs, cys, zs = (.5, .5, 1.0)
    p1 = ease_io(prog(t, 0, T['to_win0']))
    cx, cy, z = .5, lerp(.5, .52, p1), lerp(1.0, 1.05, p1)
    p2 = ease_io(prog(t, T['to_win0'], T['to_win1']))
    cx, cy, z = lerp(cx, .58, p2), lerp(cy, .86, p2), lerp(z, 1.55, p2)
    p3 = ease_io(prog(t, T['pan0'], T['end']))
    cx, z = lerp(cx, .97, p3), lerp(z, 1.75, p3)
    fr = camera(img, cx, cy, z)
    wb = prog(t, T['end'] - .3, T['end'])  # whip blur into the next scene
    if wb > 0: fr = hblur(fr, int(2 + 90 * wb ** 2))
    return fr

def hblur(fr, k):
    k = max(1, k) | 1
    return cv2.blur(fr, (k, 1))
def vblur(fr, k):
    k = max(1, k) | 1
    return cv2.blur(fr, (1, k))

# ---------------- S2 · apartment stack ----------------
BR_Y = [422, 748, 1080, 1410]
def slot(img, sf, x0, y0, x1, y1, fill, t, vx, vy, water=(.60, .40, .17)):
    """Illustrative cutaway slot on an opaque pipe: dark interior + cut rim + moving water where fill (0..1 mask) > 0."""
    X0, Y0, X1, Y1 = int(x0 * sf), int(y0 * sf), int(x1 * sf), int(y1 * sf)
    w, h = X1 - X0, Y1 - Y0
    if w <= 2 or h <= 2: return
    reg = img[Y0:Y1, X0:X1]
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    # rounded-rectangle alpha
    r = min(w, h) / 2
    dx = np.maximum(np.maximum(r - xx, xx - (w - 1 - r)), 0); dy = np.maximum(np.maximum(r - yy, yy - (h - 1 - r)), 0)
    a = np.clip(r - np.sqrt(dx ** 2 + dy ** 2) + .5, 0, 1)
    interior = reg * .22 + .02
    # inner shadow along the leading cut edge (top or left)
    edge = (yy / max(h, 1)) if w > h else (xx / max(w, 1))
    interior = interior * (0.55 + 0.45 * edge[..., None])
    # water
    rgb, sa = streak_layer(w, h, t, vx * sf, vy * sf, (.92, .86, .72), scale=.5 * sf)
    across = (xx / max(w - 1, 1)) if h > w else (yy / max(h - 1, 1))
    spec = np.exp(-((across - .3) / .12) ** 2)
    wat = np.array(water, np.float32) * (0.8 + 0.45 * sa[..., None]) + rgb * .55 * sa[..., None] + spec[..., None] * .25
    f = fill if np.ndim(fill) else np.full((h, w), fill, np.float32)
    content = interior * (1 - f[..., None]) + wat * f[..., None]
    reg[:] = reg * (1 - a[..., None]) + content * a[..., None]
    # cut rim highlight (1-2 px), on the far edge
    rim = (np.clip(1 - np.abs(edge - .96) * 22, 0, 1) + .6 * np.clip(1 - np.abs(edge - .04) * 22, 0, 1)) * a
    reg[:] = reg + rim[..., None] * .26

def s2_frame(t, T):
    img = hires('HY-A02', ART + 'HYD/HY-A02_1080x1920.png').copy(); sf = img.shape[1] / 1080
    t0 = T['start']; lt = t - t0
    for k, y in enumerate(BR_Y):
        tb = .15 + .32 * k
        ff = prog(lt, tb, tb + .45)
        if ff <= 0: continue
        xs = np.linspace(335, 398, int(63 * sf))[None, :]
        front = 335 + ff * 75
        f = np.clip((front - xs) / 12, 0, 1).repeat(int(14 * sf), 0).astype(np.float32)
        slot(img, sf, 335, y - 7, 398, y + 7, f, t, 160, 0)
    # stack fills downward
    sfill = prog(lt, .35, 3.1)
    if sfill > 0:
        ys = np.linspace(140, 1745, int(1605 * sf))[:, None]
        front = 140 + sfill * 1620
        f = np.clip((front - ys) / 30, 0, 1).repeat(int(24 * sf), 1).astype(np.float32)
        slot(img, sf, 435, 140, 459, 1745, f, t, 0, 420)
    bf = prog(lt, 2.9, 3.8)
    if bf > 0:
        xs = np.linspace(520, 1080, int(560 * sf))[None, :]
        front = 520 + bf * 600
        f = np.clip((front - xs) / 30, 0, 1).repeat(int(18 * sf), 0).astype(np.float32)
        slot(img, sf, 520, 1803, 1080, 1821, f, t, 300, 0)
    p = ease_io(prog(lt, .1, 3.6))
    cx, cy, z = lerp(.36, .5, p), lerp(.27, .82, p), lerp(1.32, 1.16, p)
    fr = camera(img, cx, cy, z)
    wi = 1 - prog(lt, 0, .3)
    if wi > 0: fr = hblur(fr, int(2 + 90 * wi ** 2))
    wo = prog(t, T['end'] - .22, T['end'])
    if wo > 0: fr = hblur(fr, int(2 + 70 * wo ** 2))
    return fr

# ---------------- S3 · Metro road (populated, context cut) ----------------
def s3_frame(t, T):
    img = plate(ART + 'HYD/HY-X01_populated_1080x1920.png', (1080, 1920))
    lt = t - T['start']; d = T['end'] - T['start']
    p = ease_io(prog(lt, 0, d))
    fr = camera(img, .5, lerp(.40, .58, p), 1.06)
    wi = 1 - prog(lt, 0, .2)
    if wi > 0: fr = hblur(fr, int(2 + 22 * wi ** 2))
    wo = prog(lt, d - .22, d)
    if wo > 0: fr = vblur(fr, int(2 + 34 * wo ** 2))
    return fr

# ---------------- S4 · sewer (clean) ----------------
TRUNK_C, TRUNK_R = (535, 1555), 252
VP = (560, 1445)
X01M = None
def x01_masks(sf):
    global X01M
    if X01M is None or X01M[0] != sf:
        h, w = int(1920 * sf), int(1080 * sf)
        m = np.zeros((h, w), np.float32)
        cv2.circle(m, (int(TRUNK_C[0] * sf), int(TRUNK_C[1] * sf)), int((TRUNK_R - 6) * sf), 1, -1)
        cut = np.zeros_like(m); cut[int(1492 * sf):, :] = 1
        tun = np.zeros_like(m)
        poly = np.array([[455, 1492], [665, 1492], [600, 1452], [520, 1452]], np.float32) * sf
        cv2.fillPoly(tun, [poly.astype(np.int32)], 1)
        water = np.maximum(m * cut, tun)
        X01M = (sf, feather(water, 6 * sf))
    return X01M[1]

def stream(img, sf, x, ytop, ybot, t, k, direction=1, width=13):
    """Jet from a lateral outlet in the trunk wall, arcing inward and down onto the water. k = 0..1 intensity."""
    if k <= 0: return
    pad = 60
    x0, x1 = int((x - pad) * sf), int((x + pad) * sf); y0, y1 = int((ytop - 10) * sf), int((ybot + 30) * sf)
    w, h = x1 - x0, y1 - y0
    m = np.zeros((h, w), np.float32)
    pts = []
    for u in np.linspace(0, 1, 24):
        px = (pad + direction * 34 * u) * sf; py = (10 + (ybot - ytop) * u ** 1.6) * sf
        pts.append((px, py))
    pts = np.array(pts, np.int32)
    for i in range(len(pts) - 1):
        thick = max(2, int((width * (0.8 + .5 * i / len(pts))) * sf))
        cv2.line(m, tuple(pts[i]), tuple(pts[i + 1]), 1.0, thick, cv2.LINE_AA)
    m = feather(m, 2 * sf)
    rgb, sa = streak_layer(w, h, t, 0, 700 * sf, (1.0, .95, .85), scale=.35 * sf, vertical=True)
    col = np.array([.62, .48, .30], np.float32) * (1 - .55 * sa[..., None]) + np.array([.95, .90, .80], np.float32) * .55 * sa[..., None]
    alpha = np.clip(m * 1.1 * k, 0, 1)
    # foam where the jet lands
    fx, fy = pts[-1]
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    rx, ry = 34 * sf, 9 * sf
    fd = ((xx - fx) / rx) ** 2 + ((yy - fy) / ry) ** 2
    rgb2, sa2 = streak_layer(w, h, t * .7, 90 * sf, 0, (1, 1, 1), scale=.3 * sf, vertical=False)
    foam = np.clip((1 - fd) * 1.4, 0, 1) * np.clip(sa2 * 2.2 - .2, 0, 1) * .9 * k
    ring = np.exp(-((np.sqrt(fd) - (1.1 + (t * 2.3) % 1.2)) / .10) ** 2) * .12 * k
    reg = img[y0:y1, x0:x1]
    reg[:] = reg * (1 - alpha[..., None]) + col * alpha[..., None]
    reg[:] = reg * (1 - foam[..., None]) + np.array([.86, .80, .70], np.float32) * foam[..., None]
    reg[:] = reg + ring[..., None] * np.array([.5, .45, .38], np.float32)

def s4_frame(t, T):
    img = hires('HY-X01_clean', ART + 'HYD/HY-X01_clean_1080x1920.png').copy(); sf = img.shape[1] / 1080
    lt = t - T['start']
    wm = x01_masks(sf); box = (int(280 * sf), int(1440 * sf), int(792 * sf), int(1812 * sf))
    fl = flow_radial(img, box, t, (VP[0] * sf, VP[1] * sf), .30, period=1.7)
    paste(img, fl, box, wm[box[1]:box[3], box[0]:box[2]])
    kl = prog(t, T['lat1'] - .2, T['lat1'] + .4); kr = prog(t, T['lat2'] - .2, T['lat2'] + .4)
    # lateral slots (flow toward the trunk), then the outlet streams
    if kl > 0:
        xs = np.linspace(0, 150, int(150 * sf))[None, :]
        f = np.clip((kl * 190 - xs) / 20, 0, 1).repeat(int(16 * sf), 0).astype(np.float32)
        slot(img, sf, 0, 1289, 150, 1305, f, t, 220, 0)
    if kr > 0:
        xs = np.linspace(1080, 935, int(145 * sf))[None, :]
        f = np.clip((1080 - xs - (1 - kr) * 190) / 20, 0, 1)
        f = np.clip((kr * 190 - (1080 - xs)) / 20, 0, 1)[:, ::-1].repeat(int(16 * sf), 0).astype(np.float32)
        slot(img, sf, 935, 1292, 1080, 1308, f, t, -220, 0)
    stream(img, sf, 318, 1405, 1498, t, prog(t, T['lat1'], T['lat1'] + .35), 1)
    stream(img, sf, 754, 1405, 1498, t + .4, prog(t, T['lat2'], T['lat2'] + .35), -1)
    p = ease_io(prog(lt, 0, T['push0'] - T['start']))
    cy0 = .62
    cx, cy, z = lerp(.5, .515, p), lerp(cy0, .70, p), lerp(1.18, 1.28, p)
    q = prog(t, T['push0'], T['end'])
    if q > 0:
        e = q ** 2.2
        cx, cy, z = lerp(cx, VP[0] / 1080, e), lerp(cy, VP[1] / 1920, e), lerp(z, 3.4, e)
    fr = camera(img, cx, cy, z)
    wi = 1 - prog(lt, 0, .25)
    if wi > 0: fr = vblur(fr, int(2 + 120 * wi ** 2))
    if q > 0:
        fr = fr * (1 - .92 * prog(t, T['end'] - .35, T['end']))
    return fr
