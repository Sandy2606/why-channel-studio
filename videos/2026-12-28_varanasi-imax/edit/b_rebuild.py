"""B1/B2 rebuild (pass 2): new battlefield renders composited into a dark theatre surround on the phone frame,
plus old-vs-new comparison sheets and a true-ratio reference at identical width.
Inputs in /tmp/vr: n_b1.raw, n_b2.raw (1500x1049 battlefield renders), th_b1/th_b2 .raw and _m.raw (1080x1920 theatre plates).
"""
import sys, os, numpy as np, cv2
sys.path.insert(0, os.path.dirname(__file__))
import grade as g
from compose import label, save
from PIL import Image, ImageDraw, ImageFont

R = "/tmp/vr"
V = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
O = f"{V}/stills"
FL = "/home/claude/fonts" if os.path.isdir("/home/claude/fonts") else "/usr/share/fonts"
W, H = 1500, 1049          # battlefield render
Y0, X0 = 296, 210          # screen top row on the phone; left crop of the render (the screen is 1500 px wide, the phone shows 1080 of it)
BAND = (210, 838)          # 2.39 band rows inside the render


def font(px, weight=b"SemiBold"):
    import glob
    p = glob.glob(f"{FL}/**/Montserrat[[]wght[]].ttf", recursive=True)[0]
    f = ImageFont.truetype(p, px)
    try: f.set_variation_by_name(weight)
    except Exception: pass
    return f


def battle(n):
    return g.to8(g.grade(g.load(f"{R}/n_{n}.raw", W, H), 1.4, .15, .15, 0, 1, 1.0))


def phone(n, b):
    """Composite the crisp battlefield picture into the theatre plate's screen."""
    plate = g.to8(g.grade(g.load(f"{R}/th_{n}.raw", 1080, 1920), 1.25 if n == "b2" else 1.1, 0, .1, 0, 2, .5))
    m = np.fromfile(f"{R}/th_{n}_m.raw", np.float32).reshape(1920, 1080)[..., None]
    pic = np.zeros_like(plate)
    src = b.copy()
    if n == "b1": src[:BAND[0]] = 0; src[BAND[1]:] = 0      # the unused part of the big screen stays dark
    pic[Y0:Y0 + H] = src[:, X0:X0 + 1080]
    out = (plate * (1 - m) + pic * m).astype(np.uint8)
    out = label(out, "మన ఉదాహరణ · వారణాసి సీన్ కాదు", 200)
    im = Image.fromarray(out); d = ImageDraw.Draw(im)
    d.text((1040, 262), "ENLARGED VIEW · NOT TO SCALE", font=font(24), fill=(255, 240, 206, 150), anchor="rm")
    return np.asarray(im)


def tag(img, text, y, px=40):
    im = Image.fromarray(img); d = ImageDraw.Draw(im, "RGBA"); f = font(px)
    tw = d.textlength(text, font=f); x = (im.width - tw) / 2
    d.rounded_rectangle([x - 20, y - px * .8, x + tw + 20, y + px * .8], radius=px * .7, fill=(0, 0, 0, 170))
    d.text((x, y), text, font=f, fill=(255, 240, 206, 255), anchor="lm")
    return np.asarray(im)


if __name__ == "__main__":
    B = {n: battle(n) for n in ("b1", "b2")}
    P = {n: phone(n, B[n]) for n in ("b1", "b2")}
    for n in P: save(f"{O}/{n.upper()}_v2.png", P[n])
    # side by side: original | rebuilt, for B1 and for B2
    old = {n: cv2.cvtColor(cv2.imread(f"{O}/{n.upper()}.png"), cv2.COLOR_BGR2RGB) for n in ("b1", "b2")}
    for n in ("b1", "b2"):
        a = tag(old[n], f"{n.upper()} · original", 1560); b = tag(P[n], f"{n.upper()} · rebuilt", 1560)
        sheet = np.concatenate([a, np.zeros((1920, 24, 3), np.uint8), b], 1)
        save(f"{O}/{n.upper()}_old_vs_new.png", cv2.resize(sheet, (sheet.shape[1] // 2, 960), interpolation=cv2.INTER_AREA))
    # B1 v2 vs B2 v2 with the band edges marked (same camera, only the frame grows)
    a, b = P["b1"].copy(), P["b2"].copy()
    for im in (a, b):
        for yy in (Y0 + BAND[0], Y0 + BAND[1]):
            for x in range(0, 1080, 24): cv2.line(im, (x, yy), (x + 12, yy), (255, 214, 120), 2)
    a = tag(a, "B1 · 2.39 band", 1460); b = tag(b, "B2 · 1.43, same camera", 1460)
    save(f"{O}/B1_vs_B2_v2.png", cv2.resize(np.concatenate([a, np.zeros((1920, 24, 3), np.uint8), b], 1), (1092, 960), interpolation=cv2.INTER_AREA))
    # true-ratio reference: the whole render width scaled to 1080, no overscan
    t = np.full((1920, 1080, 3), 10, np.uint8)
    full = cv2.resize(B["b2"], (1080, 755), interpolation=cv2.INTER_AREA)
    band = cv2.resize(B["b1"][BAND[0]:BAND[1]], (1080, 452), interpolation=cv2.INTER_AREA)
    t[180:180 + 452] = band; t[900:900 + 755] = full
    t = tag(t, "2.39 : 1  →  1080 × 452", 120, 38); t = tag(t, "1.43 : 1  →  1080 × 755", 840, 38)
    t = tag(t, "same width · uncropped · true ratios", 1760, 32)
    save(f"{O}/B_true_ratio_reference.png", t)
    print("visible sizes  cinematic: B1", 1080, "x", BAND[1] - BAND[0], f"({1080 / (BAND[1] - BAND[0]):.2f}:1)", " B2 1080 x", H, f"({1080 / H:.2f}:1)",
          " | true: 2.39 -> 1080 x", round(1080 / 2.39), " 1.43 -> 1080 x", round(1080 / 1.43))
