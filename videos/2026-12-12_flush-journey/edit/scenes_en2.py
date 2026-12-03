"""NYC (English) revised scenes: short bathroom, stack, network map with pumps and the East River crossing, screens with a
working rake, grit, the unseen pollution, aeration with oxygen lens and floc formation, separate final settling (plate A),
digesters and biogas (B), chlorine contact with neutralisation (E), submerged outlets (C), combined sewer overflow (D),
skyline callback. Hard cuts only; no dips to black."""
import numpy as np, cv2, math
from engine import *
import scenes_open as SO
import scenes_nyc as N
import scenes_mid as M
import scenes_v2 as V
import diagrams as D
from scenes_mid import text_card, over, illus_tag, crop_view, lens, micro_img
from PIL import Image, ImageDraw

ART = '/home/claude/review_v3/art/'
TAG = 'Illustration'; TAGS = 'Illustration · simplified'

def _soft_blur(fn, k=.25):
    def g(t, T):
        saved = N.hblur
        N.hblur = lambda fr, n: saved(fr, max(1, int(n * k)))
        try: return fn(t, T)
        finally: N.hblur = saved
    return g

bath = _soft_blur(N.n1_frame, .22)
stack = _soft_blur(N.n2_frame, .0)

PUMPS = [(560, 1180), (420, 1010)]
def map_frame(t, T):
    fr = N.n3_frame(t, T)
    kp = ease(prog(t, T['pump'], T['pump'] + .5)) * (1 - prog(t, T['cross0'] + 1.5, T['cross0'] + 2.0))
    if kp > 0:
        for j, (mx, my) in enumerate(PUMPS):
            cv2.circle(fr, (mx, my), 18, (.04, .04, .04), -1, cv2.LINE_AA)
            for k in range(3):
                a = t * 6 + k * 2.094
                cv2.line(fr, (mx, my), (int(mx + 13 * math.cos(a)), int(my + 13 * math.sin(a))), D.AMB, 3, cv2.LINE_AA)
        c = text_card(['Pump stations (illustrative)'], size=38, pad=(18, 8), fill=(10, 10, 10, 215))
        fr = over(fr, c, W - 40 - c.shape[1], 1230, kp)
    return fr

# ---------------- screens: rake on SH-A04 (geometry in 1080-frame plate coordinates) ----------------
DEB = None
def _debris(img, s):
    global DEB
    if DEB is None or DEB[0] != s:
        x0, y0, x1, y1 = int(0 * s), int(820 * s), int(470 * s), int(985 * s)
        rgb = img[y0:y1, x0:x1].copy(); h, w = rgb.shape[:2]
        lum = rgb.mean(2); gap = np.clip((.16 - lum) * 8, 0, 1)
        yy = np.linspace(-1, 1, h)[:, None]; xx = np.linspace(-1, 1, w)[None, :]
        a = np.clip((1 - np.abs(yy) ** 2.5) * 1.3, 0, 1) * np.clip((1 - np.abs(xx) ** 6) * 1.2, 0, 1) * (1 - .8 * gap)
        DEB = (s, np.dstack([rgb, a.astype(np.float32)]))
    return DEB[1]

def rake(img, t, t0):
    s = img.shape[1] / 1080
    k = prog(t, t0, t0 + 3.2)
    if k <= 0 or k >= 1: return
    yb = lerp(960, 640, ease_io(k)); xr = 430 + (yb - 610) * .143
    sp = _debris(img, s); fade = 1 - prog(k, .86, 1.0)
    sub = sp.copy(); sub[..., 3] *= fade
    D.ov(img, sub, 0, (yb - 150) * s, 1.0)
    p1 = (0, int(yb * s)); p2 = (int(xr * s), int(yb * s))
    cv2.line(img, (p1[0], p1[1] + int(6 * s)), (p2[0], p2[1] + int(6 * s)), (.08, .07, .06), max(2, int(10 * s)), cv2.LINE_AA)
    cv2.line(img, p1, p2, (.42, .42, .40), max(2, int(8 * s)), cv2.LINE_AA)
    cv2.line(img, (p1[0], p1[1] - int(3 * s)), (p2[0], p2[1] - int(3 * s)), (.75, .72, .66), max(1, int(2 * s)), cv2.LINE_AA)
    for j in range(16):
        x = lerp(8, xr - 8, j / 15) * s
        cv2.line(img, (int(x), int(yb * s)), (int(x - 3 * s), int((yb + 16) * s)), (.30, .30, .29), max(1, int(3 * s)), cv2.LINE_AA)

def sh_flow(t):
    img = SO.hires('SH-A04', ART + 'shared/SH-A04_1080x1920.png').copy(); s = img.shape[1] / 941
    def box(x0, y0, x1, y1): return (int(x0 * s), int(y0 * s), int(x1 * s), int(y1 * s))
    for (bx, vx, vy, per, st) in [((0, 840, 440, 1200), 0, 140, .9, .9), ((0, 1000, 600, 1450), 60, 90, 1.2, .9), ((500, 560, 900, 900), -30, 50, 2.0, .8), ((640, 1200, 941, 1672), 0, 40, 2.4, .8)]:
        b = box(*bx); fl = flow_shift(img, b, t, vx * s, vy * s, period=per)
        hh, ww = b[3] - b[1], b[2] - b[0]
        yy = np.linspace(0, 1, hh)[:, None]; xx = np.linspace(0, 1, ww)[None, :]
        paste(img, fl, b, np.clip(np.minimum(yy, 1 - yy) * 6, 0, 1) * np.clip(np.minimum(xx, 1 - xx) * 6, 0, 1) * st)
    return img

def screen(t, T):
    img = sh_flow(t); rake(img, t, T['rake'])
    if t < T['rake'] - .2:
        q = ease_io(prog(t, T['start'], T['rake'])); fr = crop_view(img, 0, 380, 470, t_zoom=lerp(1.0, 1.05, q))
    else:
        q = ease_io(prog(t, T['rake'] - .2, T['end'])); fr = crop_view(img, 0, 430, 400, t_zoom=lerp(1.0, 1.04, q))
    return illus_tag(fr, TAG, y=262, a=1.0)

def grit_inset(t, title, tag):
    w, h = 940, 420
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 26, fill=(10, 10, 10, 215))
    d.polygon([(60, 300), (420, 300), (480, 360), (560, 360), (620, 300), (860, 300), (860, 320), (620, 320), (560, 380), (480, 380), (420, 320), (60, 320)], fill=(140, 132, 118, 255))
    d.rectangle([60, 140, 860, 300], fill=(70, 86, 92, 160))
    for j in range(8):
        x = 80 + ((t * 90 + j * 105) % 760)
        d.line([(x, 190), (x + 40, 190)], fill=(244, 241, 234, 150), width=3); d.polygon([(x + 40, 183), (x + 52, 190), (x + 40, 197)], fill=(244, 241, 234, 150))
    rng = np.random.default_rng(5)
    for j in range(36):
        ph = (t * .55 + j / 36) % 1
        x = 120 + rng.uniform(0, 380) + ph * 120; y = 150 + ph ** 1.4 * 200
        if y > 330: continue
        r = rng.uniform(4, 7); d.ellipse([x - r, y - r, x + r, y + r], fill=(196, 168, 112, 255))
    d.polygon([(470, 372), (570, 372), (548, 340), (492, 340)], fill=(196, 168, 112, 255))
    d.line([(540, 372), (900, 130)], fill=(160, 152, 138, 255), width=26)
    for j in range(9):
        u = ((j + (t * 1.2) % 1) / 9); cx, cy = lerp(548, 892, u), lerp(366, 136, u)
        d.line([(cx - 9, cy - 9), (cx + 9, cy + 9)], fill=(255, 178, 36, 255), width=4)
    d.text((70, 30), title, font=M.font(40), fill=(244, 241, 234, 255))
    d.text((70, 362), tag, font=M.font(30), fill=(220, 214, 200, 255))
    return np.asarray(im).astype(np.float32) / 255.

def grit(t, T):
    img = sh_flow(t); lt = t - T['start']; dur = T['end'] - T['start']
    fr = crop_view(img, 471, 470, 470, t_zoom=lerp(1.0, 1.06, ease_io(prog(lt, 0, dur))))
    rng = np.random.default_rng(9)
    for i in range(80):
        x0 = rng.uniform(80, 1000); y0 = rng.uniform(200, 900); v = rng.uniform(70, 140)
        ph = ((lt * v + i * 53) % 700); y = y0 + ph; x = x0 - ph * .18
        if y < 1500: V.dot(fr, x, y, rng.uniform(3, 6), (.30, .24, .14), .75 * math.sin(math.pi * ph / 700))
    ki = ease(prog(lt, .5, .9))
    if ki > 0: fr = over(fr, grit_inset(t, 'Heavy grit settles and is removed', TAG), 70, 300, ki)
    return fr

def murk(t, T):
    img = sh_flow(t)
    return crop_view(img, 0, 990, 380, t_zoom=lerp(1.0, 1.10, ease_io(prog(t, T['start'], T['end']))))

# ---------------- aeration: continuous, oxygen lens, flocs form ----------------
def o2_lens(t, T):
    lt = t - T['lens0']; dur = T['lens1'] - T['lens0']
    bg = cv2.GaussianBlur(plate('/home/claude/flush_prod/plates/X02_916_clean.png'), (0, 0), 14) * .55
    mi = micro_img(); h, w = mi.shape[:2]
    Mx = cv2.getRotationMatrix2D((w / 2, h * .45), -2 + 3 * lt / max(dur, .1), (2 * 450 / w) * 1.05)
    Mx[0, 2] += 540 - w / 2; Mx[1, 2] += 860 - h * .45
    content = cv2.warpAffine(mi, Mx, (W, H), borderMode=cv2.BORDER_REFLECT)
    rng = np.random.default_rng(13)
    for j in range(140):
        sx, sy = rng.uniform(120, 960), rng.uniform(430, 1300); tx, ty = rng.uniform(380, 720), rng.uniform(700, 1050)
        ph = ((lt * .35 + j / 140) % 1)
        V.dot(content, lerp(sx, tx, ph), lerp(sy, ty, ph), 2, (.80, .92, 1.0), .55 * math.sin(math.pi * ph))
    fr = lens(bg, content, 540, 860, 450, prog(lt, 0, .45))
    c = text_card(['Oxygen reaching the microbes'], size=44, pad=(22, 10), fill=(10, 10, 10, 210))
    fr = over(fr, c, (W - c.shape[1]) / 2, 1330 - 30, prog(lt, .5, .9))
    return illus_tag(fr, TAG, y=262, a=1.0)

def aer(t, T):
    if T['lens0'] <= t < T['lens1']: return o2_lens(t, T)
    k_form = prog(t, T['floc'] + .2, T['floc'] + 3.0)
    fr = V.basin(t, T, .25 + .75 * ease(k_form), k_form)
    fr = camera(fr, .5, .5, lerp(1.0, 1.05, ease_io(prog(t, T['start'], T['end']))))
    if t >= T['floc'] + 1.0:
        c = text_card(['Flocs'], size=44, pad=(22, 10), fill=(10, 10, 10, 210))
        fr = over(fr, c, 80, 1080, ease(prog(t, T['floc'] + 1.0, T['floc'] + 1.4)))
    return illus_tag(fr, TAG, y=262, a=1.0)

LA = {'tag': TAG, 'settled': 'Settled sludge', 'ret': 'Back to aeration', 'exc': 'Excess: to digesters'}
LB = {'eggs': 'Egg-shaped digesters', 'in': 'Excess sludge', 'bio': 'Microbes break it down', 'gas': 'Biogas', 'grid': 'Purified gas|to the network',
      'solids': 'Solids: dewatered separately', 'tag': TAGS}
LE = {'dose': 'Chlorine-based dose', 'germs': 'Germs reduced, not all removed', 'dose2': 'Excess chlorine neutralized', 'tag': TAGS}
LC = {'out': 'Treated water mixes into the river', 'pipe': 'Outlets shown schematically', 'card': 'Not drinking water', 'tag': TAGS}
LD = {'treat': 'Normal flow: to the treatment plant', 'spill': 'Heavy rain: overflow to the river', 'tag': 'Simplified combined sewer regulator'}
LS = {'tag': TAG}

ORDER = ['N1', 'N2', 'N3', 'screen', 'grit', 'murk', 'aer', 'settle', 'dig', 'chlor', 'outlet', 'cso', 'sky']
TABLE = {'N1': bath, 'N2': stack, 'N3': map_frame, 'screen': screen, 'grit': grit, 'murk': murk, 'aer': aer,
         'settle': lambda t, T: D.settling(t, T, LA), 'dig': lambda t, T: D.digester(t, T, LB),
         'chlor': lambda t, T: D.chlorine(t, T, 'en', True, LE), 'outlet': lambda t, T: D.outlet(t, T, LC),
         'cso': lambda t, T: D.regulator(t, T, LD), 'sky': lambda t, T: D.skyline(t, T, LS)}
