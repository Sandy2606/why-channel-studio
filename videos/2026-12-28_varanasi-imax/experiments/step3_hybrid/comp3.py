"""Step 3 hybrid compositor. For every frame: Gemini plate B (locked, never warped) + restrained drifting dust on the plate
+ the king's contact shadow from the shadow catcher + the premultiplied 3D layer (king, army, standards, their slope)
+ the centred vertical matte (2.39 -> 1.43, width unchanged) + the theatre surround + label + caption.
  python3 comp3.py frames WORK [first last]   -> WORK/png/c%03d.png (captioned canvas), WORK/clean/m%03d.png (1.43 master, no matte)
  python3 comp3.py still WORK i name          -> one canvas still
"""
import os, sys, json, numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); VID = os.path.dirname(os.path.dirname(HERE)); REPO = os.path.dirname(os.path.dirname(VID))
sys.path.insert(0, f"{VID}/edit")
import grade as g
from compose import label
from PIL import Image, ImageDraw, ImageFont

FPS = 12; S = int(os.environ.get("S3SCALE", "1"))
if S == 1: W, H, CW, CH, Y0, BAND = 540, 378, 540, 960, 215, (76, 302)      # preview: 2.39 = 540x226, 1.90 = 540x284 (rows 47..330), 1.43 = 540x378
else: W, H, CW, CH, Y0, BAND = 1080, 755, 1080, 1920, 430, (152, 604)        # full: 2.39 = 1080x452, 1.90 = 1080x568, 1.43 = 1080x755
WORKDIR = os.environ.get("S3WORK", f"{HERE}/work")
OPEN0, OPEN1 = 3.70, 4.40


def sst(x): x = min(max(x, 0.), 1.); return x * x * x * (x * (6 * x - 15) + 10)
def matte_rows(t):
    e = sst((t - OPEN0) / (OPEN1 - OPEN0)); return int(round(BAND[0] * (1 - e))), int(round(BAND[1] + (H - BAND[1]) * e)), e


_plate = None
def plate():
    global _plate
    if _plate is None:
        p = cv2.cvtColor(cv2.imread(f"{HERE}/plates/plateB_armies.png"), cv2.COLOR_BGR2RGB)
        _plate = cv2.resize(p, (W, H), interpolation=cv2.INTER_AREA).astype(np.float32) / 255.
    return _plate


def dust(t):
    """Two soft noise layers drifting slowly left across the distance (rows ~45-80%), screen-blended at low strength."""
    rng = np.random.default_rng(7); out = np.zeros((H, W), np.float32)
    for k, (sc, sp, amp) in enumerate(((60, 9., .55), (26, 16., .45))):
        base = rng.random((H // sc + 4, W // sc + 6)).astype(np.float32)
        big = cv2.resize(base, ((W // sc + 6) * sc, (H // sc + 4) * sc), interpolation=cv2.INTER_CUBIC)
        off = (t * sp) % sc + 2 * sc; x0 = int(off); out += amp * big[sc:sc + H, x0:x0 + W]
    yy = np.arange(H)[:, None] / H
    band = np.exp(-((yy - .62) / .12) ** 2)
    return np.clip(out - .45, 0, 1) * band * .16


def layer(work, i):
    raw = np.fromfile(f"{work}/f{i:03d}.raw", np.float32).reshape(H, W, 3)
    ax = np.fromfile(f"{work}/f{i:03d}_ax.raw", np.float32).reshape(H, W, 7)
    bg = np.clip(ax[..., 0] + ax[..., 5], 0, 1); alpha = 1 - bg
    fg = g.grade(raw, 1.1, .06, 0, .0, 100 + i, .8)            # grade the 3D layer (premultiplied over black)
    lum = (fg @ np.array([.2126, .7152, .0722], np.float32))[..., None]
    fg = np.clip((fg * .72 + lum * .28) * np.array([1.0, .96, .9], np.float32), 0, 1)   # pull saturation toward the plate's muted palette
    am = np.clip(ax[..., 3] / np.maximum(alpha, 1e-3), 0, 1)[..., None]                  # the army: browner bronze, a little darker, more contrast
    lum = (fg @ np.array([.2126, .7152, .0722], np.float32))[..., None]
    fa = np.clip(((fg * .6 + lum * .4) - .5 * alpha[..., None] * 0) * np.array([.98, .9, .8], np.float32), 0, 1)
    fa = np.clip((fa - .02 * alpha[..., None]) * 1.08, 0, 1) ** 1.12
    fg = fg * (1 - am) + fa * am
    shadow = 1 - ax[..., 5] * (1 - ax[..., 6]) * .72
    return fg, alpha[..., None], shadow[..., None], ax


def master(work, i):
    t = i / FPS; fg, a, sh, ax = layer(work, i)
    bgp = plate() * sh; d = dust(t)[..., None] * np.array([1., .86, .68], np.float32)
    bgp = 1 - (1 - bgp) * (1 - d)                                # screen blend
    return np.clip(fg + bgp * (1 - a), 0, 1)


_th = {}
def theatre(n):
    if n not in _th:
        r = np.fromfile(f"{WORKDIR}/th_{n}.raw", np.float32).reshape(CH, CW, 3)
        m = np.fromfile(f"{WORKDIR}/th_{n}_ax.raw", np.float32).reshape(CH, CW, 7)[..., 4:5]
        _th[n] = (g.grade(r, 1.15 if n == "b2" else 1.0, 0, .1, 0, 2, .5), m)
    return _th[n]


def tfont(px):
    f = ImageFont.truetype(f"{REPO}/brand/fonts/NotoSansTelugu.ttf", px, layout_engine=ImageFont.Layout.RAQM)
    try: f.set_variation_by_name(b"Black")
    except Exception: pass
    return f


CAP = (0.20, 3.32, ["మరి వీడు కత్తి పైకెత్తి...", "సిగ్నల్ ఎవరికి ఇస్తున్నాడు?"])


def canvas(pic, t, captions=True):
    top, bot, e = matte_rows(t)
    (p1, m1), (p2, _) = theatre("b1"), theatre("b2")
    plate_c = p1 * (1 - e) + p2 * e
    scr = np.zeros((CH, CW, 3), np.float32); scr[Y0 + top:Y0 + bot] = pic[top:bot]
    out = (plate_c * (1 - m1) + scr * m1)
    out8 = (np.clip(out, 0, 1) * 255 + .5).astype(np.uint8)
    out8 = label(out8, "మన ఉదాహరణ · వారణాసి సీన్ కాదు", 165 * S, 22 * S)
    if captions and CAP[0] <= t < CAP[1]:
        im = Image.fromarray(out8); d = ImageDraw.Draw(im); f = tfont(42 * S)
        for k, s in enumerate(CAP[2]): d.text((270 * S, (723 - 26 + k * 56) * S), s, font=f, fill=(255, 255, 255), anchor="mm", stroke_width=4 * S, stroke_fill=(0, 0, 0))
        out8 = np.asarray(im)
    return out8


if __name__ == "__main__":
    mode, work = sys.argv[1], sys.argv[2]
    if mode == "frames":
        a, b = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (0, 72)
        for sub in ("png", "clean", "nocap"): os.makedirs(f"{work}/{sub}", exist_ok=True)
        for i in range(a, b):
            t = i / FPS; pic = master(work, i)
            cv2.imwrite(f"{work}/clean/m{i:03d}.png", cv2.cvtColor((pic * 255 + .5).astype(np.uint8), cv2.COLOR_RGB2BGR))
            cv2.imwrite(f"{work}/png/c{i:03d}.png", cv2.cvtColor(canvas(pic, t), cv2.COLOR_RGB2BGR))
            cv2.imwrite(f"{work}/nocap/n{i:03d}.png", cv2.cvtColor(canvas(pic, t, False), cv2.COLOR_RGB2BGR))
    elif mode == "still":
        i, name = int(sys.argv[3]), sys.argv[4]; pic = master(work, i)
        cv2.imwrite(name, cv2.cvtColor(canvas(pic, i / FPS), cv2.COLOR_RGB2BGR))
