"""HYD revised scenes (treatment correction): path-based pipe flow, rake, grit, SBR stages with floc formation,
withdrawal cutaway, chlorine lens, release / nala / river. Reuses engine + existing scene helpers."""
import numpy as np, cv2, math, json
from engine import *
from scenes_open import hires, streak_layer, hblur, vblur, stream, x01_masks, VP
import scenes_open as SO
import scenes_mid as M
from scenes_mid import text_card, over, illus_tag, lens, micro_img, crop_view, flocs, bubble_field, alt_plate, a08_plate, nala_mask
from PIL import Image, ImageDraw

ART = '/home/claude/review_v3/art/'
CREAMf = np.array([.957, .945, .918], np.float32); AMBERf = np.array([1.0, .70, .14], np.float32)


def dot(fr, x, y, r, col, a):
    """Alpha-blended filled circle (local patch)."""
    x, y, r = int(x), int(y), max(1, int(r))
    x0, y0, x1, y1 = max(0, x - r - 2), max(0, y - r - 2), min(fr.shape[1], x + r + 3), min(fr.shape[0], y + r + 3)
    if x1 <= x0 or y1 <= y0 or a <= 0: return
    m = np.zeros((y1 - y0, x1 - x0), np.float32); cv2.circle(m, (x - x0, y - y0), r, 1.0, -1, cv2.LINE_AA)
    m = (m * a)[..., None]; fr[y0:y1, x0:x1] = fr[y0:y1, x0:x1] * (1 - m) + np.array(col, np.float32) * m

# ---------------- path-following cutaway water (adapted from the handoff's PathFlow, RGB) ----------------
class PathFlow:
    """Centre-line arc length s and transverse n are cached; a travelling front and a stable multi-frequency texture are advected
    along s inside a feathered tube matte. Only the pipe interior changes; walls and rims stay."""
    def __init__(self, shape, pts_1080, radius_1080):
        h, w = shape[:2]; sc = w / 1080.
        p = np.array(pts_1080, np.float32) * sc; r = radius_1080 * sc
        x0 = max(0, int(p[:, 0].min() - r - 3)); x1 = min(w, int(p[:, 0].max() + r + 4)); y0 = max(0, int(p[:, 1].min() - r - 3)); y1 = min(h, int(p[:, 1].max() + r + 4))
        self.box = (x0, y0, x1, y1)
        yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
        ds = np.full(xx.shape, 1e10, np.float32); s = np.zeros_like(xx); n = np.zeros_like(xx); tot = 0.
        for a, b in zip(p[:-1], p[1:]):
            v = b - a; Lg = float(np.linalg.norm(v)); dx = xx - a[0]; dy = yy - a[1]
            u = np.clip((dx * v[0] + dy * v[1]) / Lg ** 2, 0, 1); d2 = (dx - u * v[0]) ** 2 + (dy - u * v[1]) ** 2; take = d2 < ds
            ds[take] = d2[take]; s[take] = (tot + u * Lg)[take]; n[take] = ((dx * v[1] - dy * v[0]) / Lg)[take]; tot += Lg
        self.s = s / sc; self.n = n / max(r, 1); self.length = tot / sc
        self.mask = np.clip((r - np.sqrt(ds)) / max(1.1 * sc, 1), 0, 1).astype(np.float32)

    def apply(self, img, t, start, speed=230., strength=1., pulse=None, water=(.45, .34, .18)):
        x0, y0, x1, y1 = self.box; reg = img[y0:y1, x0:x1]; age = t - start
        if age < 0: return
        travel = age * speed; s = self.s; n = self.n
        front = np.clip((travel - s) / 13 + .5, 0, 1)
        if pulse is not None: front = front * np.clip((s - (travel - pulse * speed)) / 16 + .5, 0, 1)
        q = s - travel
        ripple = (np.sin(q * .18 + n * 4.1) + .5 * np.sin(q * .41 - n * 6.5) + .28 * np.sin(q * .91 + n * 9.0)) / 1.78
        gloss = np.exp(-((n + .25) / .30) ** 2)
        foam = np.clip((ripple - .55) * 1.6, 0, .65) * (.55 + .45 * gloss)
        wcol = np.array(water, np.float32)[None, None, :] * (.82 + .24 * ripple[..., None]) + gloss[..., None] * np.array([.11, .10, .08]) + foam[..., None] * np.array([.34, .32, .25])
        interior = reg * .22 + np.array([.036, .031, .025])
        col = interior * (1 - front[..., None]) + wcol * front[..., None]
        a = (self.mask * strength)[..., None]
        reg[:] = reg * (1 - a) + np.clip(col, 0, 1) * a

def P2(pts): return [(x * 2, y * 2) for x, y in pts]  # handoff coords were authored on a 540x960 reference
BR = [P2(p) for p in [[(174, 208), (193, 208), (205, 211), (216, 221), (224, 235)], [(174, 375), (194, 375), (208, 378), (218, 388), (224, 400)],
                      [(174, 540), (194, 540), (208, 543), (218, 553), (224, 565)], [(176, 707), (195, 707), (209, 711), (219, 722), (224, 735)]]]
STACK = P2([(224, 235), (224, 866), (225, 885), (232, 898), (245, 905), (267, 907), (539, 907)])
LEFT = P2([(0, 649), (83, 649), (101, 652), (110, 665), (115, 682), (115, 704), (123, 718), (141, 724)])
RIGHT = P2([(539, 649), (469, 649), (451, 652), (439, 666), (433, 683), (433, 705), (425, 719), (405, 725)])
_PF = {}
def pf(key, shape, pts, r):
    k = (key, shape)
    if k not in _PF: _PF[k] = PathFlow(shape, pts, r)
    return _PF[k]

# ---------------- bath (short) ----------------
def bath_frame(t, T):
    TT = dict(T); TT['to_win0'] = .6; TT['to_win1'] = T['end'] - .2; TT['pan0'] = T['end'] - .9
    return _bath(t, TT)

def _bath(t, T):
    # reuse s1 rendering but with a light (not blinding) whip at the end
    saved = SO.hblur
    SO.hblur = lambda fr, k: saved(fr, max(1, int(k * .25)))
    try: fr = SO.s1_frame(t, T)
    finally: SO.hblur = saved
    return fr

# ---------------- stack (path flow), with a cut to the base elbow ----------------
def stack_frame(t, T):
    img = hires('HY-A02', ART + 'HYD/HY-A02_1080x1920.png').copy(); sh = img.shape
    lt = t - T['start']; dur = T['end'] - T['start']
    for i, p in enumerate(BR):
        pf(f'br{i}', sh, p, 6.2).apply(img, lt, .15 + i * .55, 180, pulse=1.4)
    pf('stack', sh, STACK, 11.6).apply(img, lt, .45, 330)
    cut = dur * .55
    if lt < cut:
        q = ease_io(prog(lt, 0, cut)); fr = camera(img, .44, lerp(.30, .50, q), 1.18)
    else:
        q = ease_io(prog(lt, cut, dur)); fr = camera(img, lerp(.52, .60, q), .90, 2.0)
    wb = prog(t, T['end'] - .18, T['end'])
    if wb > 0: fr = hblur(fr, int(2 + 26 * wb))
    return fr

# ---------------- sewer (laterals with path flow + connected jets + trunk), cut out (no zoom-to-black) ----------------
def sewer_frame(t, T):
    img = hires('HY-X01_clean', ART + 'HYD/HY-X01_clean_1080x1920.png').copy(); sf = img.shape[1] / 1080; sh = img.shape
    lt = t - T['start']
    wm = x01_masks(sf); box = (int(280 * sf), int(1440 * sf), int(792 * sf), int(1812 * sf))
    fl = flow_radial(img, box, t, (VP[0] * sf, VP[1] * sf), .30, period=1.7)
    paste(img, fl, box, wm[box[1]:box[3], box[0]:box[2]])
    pf('left', sh, LEFT, 14).apply(img, t, T['lat1'] - .55, 230)
    pf('right', sh, RIGHT, 14).apply(img, t, T['lat2'] - .55, 230)
    SO.stream(img, sf, 318, 1405, 1498, t, prog(t, T['lat1'], T['lat1'] + .3), 1)
    SO.stream(img, sf, 754, 1405, 1498, t + .4, prog(t, T['lat2'], T['lat2'] + .3), -1)
    q = ease_io(prog(lt, 0, T['end'] - T['start']))
    fr = camera(img, lerp(.5, .515, q), lerp(.60, .70, q), lerp(1.18, 1.32, q))
    wi = 1 - prog(lt, 0, .2)
    if wi > 0: fr = vblur(fr, int(2 + 30 * wi))
    return fr

# ---------------- map: routes + pump markers (illustrative), Nagole pin ----------------
PUMPS = [(17.3946, 78.5379)]
def map_frame(t, T):
    TT = dict(T); TT['cap'] = 1e9
    fr = M.s5_frame(t, TT)
    # remove the black fade-in of the old scene: blend from the sewer's last colour quickly instead
    kp = ease(prog(t, T['pump'], T['pump'] + .6))
    if kp > 0:
        x0 = int(M.MX0 - 18 * ease_io(prog(t - T['start'], 0, T['end'] - T['start'])))
        for la, lo in PUMPS:
            px, py = M.ll2px(la, lo); px -= x0; py -= M.MY0
            mx, my = px + .45 * (M.NAGOLE[0] - x0 - px), py + .45 * (M.NAGOLE[1] - M.MY0 - py)
            c = text_card(['పంపు'], size=40, pad=(16, 8), fill=(10, 10, 10, 220))
            cv2.circle(fr, (int(mx), int(my)), 16, (0.04, .04, .04), -1, cv2.LINE_AA)
            ang = t * 6
            for k in range(3):
                a = ang + k * 2.094
                cv2.line(fr, (int(mx), int(my)), (int(mx + 12 * math.cos(a)), int(my + 12 * math.sin(a))), tuple(AMBERf.tolist()), 3, cv2.LINE_AA)
            over(fr, c, mx - c.shape[1] - 24, my - 26, kp)
    return fr

def map_fix_fade(fn):
    def g(t, T):
        fr = fn(t, T)
        return fr
    return g

# ---------------- plant (ALT wide) with capacity card ----------------
def plant_frame(t, T):
    img = alt_plate(); lt = t - T['start']; dur = T['end'] - T['start']
    q = ease_io(prog(lt, 0, dur))
    fr = camera(img, .5, .5, lerp(1.0, 1.08, q))
    kc = ease(prog(t, T['cap'], T['cap'] + .35))
    if kc > 0:
        cc = text_card(['రోజుకి 32 కోట్ల లీటర్లు'], size=70, pad=(40, 26), sub='నాగోల్ శుద్ధి కేంద్రం సామర్థ్యం (320 MLD)', subsize=38, amber_first=True)
        fr = over(fr, cc, (W - cc.shape[1]) / 2, 380 - 40 * (1 - kc), kc)
    fr = illus_tag(fr, 'చిత్రీకరణ', y=262, a=1.0)
    return fr

# ---------------- screens with a moving rake (ALT left screen) ----------------
DEBRIS = None
def debris_sprite(img):
    """Copy of the trapped-debris band (native 60..290 x 588..662) with soft edges; the original band stays (new debris keeps arriving)."""
    global DEBRIS
    s = img.shape[1] / 941
    if DEBRIS is None or DEBRIS[0] != s:
        x0, y0, x1, y1 = int(60 * s), int(588 * s), int(290 * s), int(662 * s)
        rgb = img[y0:y1, x0:x1].copy(); h, w = rgb.shape[:2]
        lum = rgb.mean(2); dark_gap = np.clip((.16 - lum) * 8, 0, 1)  # gaps between bars stay transparent
        yy = np.linspace(-1, 1, h)[:, None]; xx = np.linspace(-1, 1, w)[None, :]
        a = np.clip((1 - np.abs(yy) ** 2.5) * 1.3, 0, 1) * np.clip((1 - np.abs(xx) ** 6) * 1.2, 0, 1) * (1 - .8 * dark_gap)
        DEBRIS = (s, np.dstack([rgb, a.astype(np.float32)]))
    return DEBRIS[1]

def rake_layer(img, t, T):
    s = img.shape[1] / 941
    k = prog(t, T['rake'], T['rake'] + 3.2)  # one lift cycle
    if k <= 0 or k >= 1: return
    yb = lerp(625, 410, ease_io(k))  # rake rises along the screen
    xl = 30 + (yb - 430) * .11 + 6; xr = 220 + (yb - 430) * .26 - 4
    # carried debris (fades as it tips over the top into the discharge chute)
    sp = debris_sprite(img)
    fade = 1 - prog(k, .86, 1.0)
    dh = sp.shape[0]
    x0 = int((xl + 8) * s); y0 = int((yb - 58) * s)
    sub = sp.copy(); sub[..., 3] *= fade
    sw = int((xr - xl - 10) * s)
    sub = cv2.resize(sub, (max(8, sw), dh))
    h, w = sub.shape[:2]
    X0, Y0, X1, Y1 = max(0, x0), max(0, y0), min(img.shape[1], x0 + w), min(img.shape[0], y0 + h)
    if X1 > X0 and Y1 > Y0:
        al = sub[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0, 3:4]
        img[Y0:Y1, X0:X1] = img[Y0:Y1, X0:X1] * (1 - al) + sub[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0, :3] * al
    # rake beam + tines (steel), drawn across the bars
    p1 = (int(xl * s), int(yb * s)); p2 = (int(xr * s), int(yb * s))
    cv2.line(img, (p1[0], p1[1] + int(5 * s)), (p2[0], p2[1] + int(5 * s)), (.08, .07, .06), max(2, int(9 * s)), cv2.LINE_AA)
    cv2.line(img, p1, p2, (.42, .42, .40), max(2, int(7 * s)), cv2.LINE_AA)
    cv2.line(img, (p1[0], p1[1] - int(3 * s)), (p2[0], p2[1] - int(3 * s)), (.75, .72, .66), max(1, int(2 * s)), cv2.LINE_AA)
    for j in range(14):
        x = lerp(xl + 6, xr - 6, j / 13) * s
        cv2.line(img, (int(x), int(yb * s)), (int(x - 3 * s), int((yb + 14) * s)), (.30, .30, .29), max(1, int(3 * s)), cv2.LINE_AA)

def screen_frame(t, T):
    img = alt_plate().copy(); s = img.shape[1] / 941
    def box(x0, y0, x1, y1): return (int(x0 * s), int(y0 * s), int(x1 * s), int(y1 * s))
    for (bx, vx, vy, per, st) in [((40, 640, 300, 740), 0, 120, .9, .85), ((330, 560, 510, 650), 0, 120, .9, .85), ((0, 690, 470, 1300), -10, 160, 1.3, .9)]:
        b = box(*bx); fl = flow_shift(img, b, t, vx * s, vy * s, period=per)
        hh, ww = b[3] - b[1], b[2] - b[0]
        yy = np.linspace(0, 1, hh)[:, None]; xx = np.linspace(0, 1, ww)[None, :]
        a = np.clip(np.minimum(yy, 1 - yy) * 8, 0, 1) * np.clip(np.minimum(xx, 1 - xx) * 8, 0, 1) * st
        paste(img, fl, b, a)
    rake_layer(img, t, T)
    lt = t - T['start']; dur = T['end'] - T['start']
    if t < T['rake'] - .2:
        q = ease_io(prog(lt, 0, T['rake'] - T['start'])); fr = crop_view(img, 0, 240, 520, t_zoom=lerp(1.0, 1.05, q))
    else:  # closer on the left screen for the lift
        q = ease_io(prog(t, T['rake'] - .2, T['end'])); fr = crop_view(img, 0, 300, 380, t_zoom=lerp(1.0, 1.04, q))
    return illus_tag(fr, 'చిత్రీకరణ', y=262, a=1.0, x=64)

# ---------------- grit: heavy grains settle out; labelled section shows collection ----------------
def grit_inset(t, k):
    """Generic grit-channel section (labelled illustration): water flows right, grains drop into a hopper, a screw lifts them out."""
    w, h = 940, 420
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 26, fill=(10, 10, 10, 215))
    # channel walls
    d.line([(60, 110), (860, 110)], fill=(244, 241, 234, 120), width=2)
    d.polygon([(60, 300), (420, 300), (480, 360), (560, 360), (620, 300), (860, 300), (860, 320), (620, 320), (560, 380), (480, 380), (420, 320), (60, 320)], fill=(140, 132, 118, 255))
    d.rectangle([60, 140, 860, 300], fill=(70, 86, 92, 160))
    for j in range(8):  # flow arrows
        x = 80 + ((t * 90 + j * 105) % 760)
        d.line([(x, 190), (x + 40, 190)], fill=(244, 241, 234, 150), width=3); d.polygon([(x + 40, 183), (x + 52, 190), (x + 40, 197)], fill=(244, 241, 234, 150))
    rng = np.random.default_rng(5)
    for j in range(36):  # grains: drift right while falling into the hopper
        ph = (t * .55 + j / 36) % 1
        x = 120 + rng.uniform(0, 380) + ph * 120; y = 150 + ph ** 1.4 * 200
        if y > 330: continue
        r = rng.uniform(4, 7); d.ellipse([x - r, y - r, x + r, y + r], fill=(196, 168, 112, 255))
    # pile in the hopper + screw lifting it out
    d.polygon([(470, 372), (570, 372), (548, 340), (492, 340)], fill=(196, 168, 112, 255))
    d.line([(540, 372), (900, 130)], fill=(160, 152, 138, 255), width=26)   # inclined screw conveyor casing
    for j in range(9):
        u = ((j + (t * 1.2) % 1) / 9); cx, cy = lerp(548, 892, u), lerp(366, 136, u)
        d.line([(cx - 9, cy - 9), (cx + 9, cy + 9)], fill=(255, 178, 36, 255), width=4)
    d.text((760, 150), 'బయటకు', font=M.font(30), fill=(255, 178, 36, 255))
    f = M.font(40); d.text((70, 30), 'ఇసుక, రాళ్లు అడుగుకు చేరి బయటకు', font=f, fill=(244, 241, 234, 255))
    f2 = M.font(30); d.text((70, 362), 'చిత్రీకరణ', font=f2, fill=(220, 214, 200, 255))
    return np.asarray(im).astype(np.float32) / 255.

def grit_frame(t, T):
    img = alt_plate().copy(); s = img.shape[1] / 941
    def box(x0, y0, x1, y1): return (int(x0 * s), int(y0 * s), int(x1 * s), int(y1 * s))
    for (bx, vx, vy, per) in [((560, 600, 941, 860), -20, 40, 2.4), ((640, 880, 941, 1350), 0, 70, 2.0)]:
        b = box(*bx); fl = flow_shift(img, b, t, vx * s, vy * s, period=per)
        hh, ww = b[3] - b[1], b[2] - b[0]
        yy = np.linspace(0, 1, hh)[:, None]; xx = np.linspace(0, 1, ww)[None, :]
        paste(img, fl, b, np.clip(np.minimum(yy, 1 - yy) * 6, 0, 1) * np.clip(np.minimum(xx, 1 - xx) * 6, 0, 1) * .9)
    lt = t - T['start']; dur = T['end'] - T['start']
    q = ease_io(prog(lt, 0, dur))
    fr = crop_view(img, 560, 700, 380, t_zoom=lerp(1.0, 1.06, q))  # closer composition than the screen shot
    # heavier grains falling under gravity with slight downstream drift
    rng = np.random.default_rng(9)
    for i in range(90):
        x0 = rng.uniform(80, 1000); y0 = rng.uniform(200, 900); v = rng.uniform(70, 140)
        ph = ((lt * v + i * 53) % 700)
        y = y0 + ph; x = x0 - ph * .18
        if y > 1500: continue
        a = .75 * math.sin(math.pi * ph / 700)
        r = int(rng.uniform(3, 6))
        dot(fr, x, y, r, (.30, .24, .14), a)
    ki = ease(prog(lt, dur * .35, dur * .35 + .4))
    if ki > 0: fr = over(fr, grit_inset(t, ki), 70, 300, ki)
    return fr

# ---------------- murky water (the question) ----------------
def murk_frame(t, T):
    img = alt_plate().copy(); s = img.shape[1] / 941
    b = (0, int(820 * s), int(470 * s), int(1672 * s))
    fl = flow_shift(img, b, t, -10 * s, 160 * s, period=1.3)
    hh, ww = b[3] - b[1], b[2] - b[0]
    yy = np.linspace(0, 1, hh)[:, None]; xx = np.linspace(0, 1, ww)[None, :]
    paste(img, fl, b, np.clip(np.minimum(yy, 1 - yy) * 6, 0, 1) * np.clip(np.minimum(xx, 1 - xx) * 6, 0, 1) * .9)
    q = ease_io(prog(t - T['start'], 0, T['end'] - T['start']))
    return crop_view(img, 10, 820, 450, t_zoom=lerp(1.0, 1.12, q))

# ---------------- SBR stages: fill -> air (+ micro lens) -> flocs form -> air off -> settle ----------------
STAGES = ['నింపడం', 'గాలి', 'నిలకడ', 'పై నీరు తీయడం']
def stage_dial(fr, active, k=1.0, y=262):
    pad = 18; f = M.font(34)
    im = Image.new('RGBA', (W - 128, 78), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, W - 129, 77], 22, fill=(10, 10, 10, 210))
    x = 22
    for i, s in enumerate(STAGES):
        bb = d.textbbox((0, 0), s, font=f); tw = bb[2] - bb[0]
        col = (255, 178, 36, 255) if i == active else (200, 196, 186, 200)
        if i == active: d.rounded_rectangle([x - 10, 12, x + tw + 10, 66], 16, outline=(255, 178, 36, 255), width=3)
        d.text((x, 16 - bb[1] * .4), s, font=f, fill=col); x += tw + 44
        if i < len(STAGES) - 1: d.text((x - 32, 16), '›', font=f, fill=(200, 196, 186, 200))
    arr = np.asarray(im).astype(np.float32) / 255.
    return over(fr, arr, 64, y, k)

FINES = None
def fines():
    global FINES
    if FINES is None:
        rng = np.random.default_rng(21); out = []
        for i, (sp, x0, y0) in enumerate(flocs()):
            cx, cy = x0 + sp.shape[1] / 2, y0 + sp.shape[0] / 2
            for j in range(14):
                ang = rng.uniform(0, 2 * math.pi); rr = rng.uniform(40, 150)
                out.append((i, cx + rr * math.cos(ang), cy + rr * math.sin(ang) * .7, rng.uniform(1.5, 3.2)))
        FINES = out
    return FINES

def basin(t, T, floc_alpha, k_form):
    t_stop = T['stop']
    clean = plate('/home/claude/flush_prod/plates/X02_916_clean.png').copy()
    agit = (1 - ease(prog(t, t_stop, t_stop + 1.8))) * ease(prog(t, T['air'] - .2, T['air'] + .6))
    inflow = ease(prog(t, T['fill'], T['fill'] + .5)) * (1 - prog(t, T['air'], T['air'] + .8))
    b = (0, 760, 1080, M.WATERLINE)
    a_ = max(agit, .55 * inflow)
    if a_ > 0:
        fl = flow_shift(clean, b, t, 60 * a_ + 90 * inflow, -25 * a_, period=.7)
        yy = np.linspace(0, 1, b[3] - b[1])[:, None]
        paste(clean, fl, b, np.clip(yy * 4, 0, 1) * np.ones((1, 1080), np.float32) * (.85 * a_))
    fr = clean
    k_set = ease(prog(t, t_stop + .2, t_stop + 4.0))
    # fine particles converging into flocs (formation), then the real flocs
    if k_form < 1:
        for (i, x, y, r) in fines():
            sp, x0, y0 = flocs()[i]; cx, cy = x0 + sp.shape[1] / 2, y0 + sp.shape[0] / 2
            px = lerp(x, cx, ease(k_form)) + 6 * math.sin(t * 1.3 + i); py = lerp(y, cy, ease(k_form)) + 5 * math.cos(t * 1.1 + i)
            a = .6 * (1 - ease(k_form))
            dot(fr, px, py, r, (.36, .28, .15), a)
    for i, (sp, x0, y0) in enumerate(flocs()):
        ph = i * 1.7
        cx = x0 + 26 * math.sin(t * .9 + ph) * (1 - k_set)
        cy_air = y0 + 30 * math.sin(t * 1.1 + ph * 1.3)
        target = M.FLOOR - sp.shape[0] * .6 - 18 * ((i * 37) % 7) / 7
        cy = lerp(cy_air, max(cy_air, target), ease(prog(t, t_stop + .2 + .04 * (i % 9), t_stop + 3.6 + .05 * (i % 7))))
        fr = over(fr, sp, cx, cy, floc_alpha)
    if t > T['air'] - .1:
        fr = bubble_field(fr, t, t_stop)
    return fr

def o2_lens(t, T):
    """Micro view: dissolved oxygen (tiny, non-bubble specks) diffusing to the microbes; organic material slowly breaks up."""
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
        x, y = lerp(sx, tx, ph), lerp(sy, ty, ph)
        a = .55 * math.sin(math.pi * ph)
        dot(content, x, y, 2, (.80, .92, 1.0), a)
    fr = lens(bg, content, 540, 860, 450, prog(lt, 0, .45))
    c = text_card(['ఆక్సిజన్ అందుకుంటున్న సూక్ష్మజీవులు'], size=44, pad=(22, 10), fill=(10, 10, 10, 210))
    fr = over(fr, c, (W - c.shape[1]) / 2, 1330, prog(lt, .5, .9))
    return illus_tag(fr, 'చిత్రీకరణ', y=262, a=1.0)

def sbr_frame(t, T):
    if T['lens0'] <= t < T['lens1']:
        return o2_lens(t, T)
    k_form = prog(t, T['floc'] + .2, T['floc'] + 3.0)
    floc_alpha = .25 + .75 * ease(k_form)
    fr = basin(t, T, floc_alpha, k_form)
    q = ease_io(prog(t, T['start'], T['end']))
    fr = camera(fr, .5, .5, lerp(1.0, 1.05, q))
    st = 0 if t < T['air'] else (1 if t < T['stop'] else 2)
    fr = stage_dial(fr, st, 1.0, y=262)
    if t > T['stop'] + .5:
        c = text_card(['సమయం వేగంగా చూపించాం'], size=34, pad=(18, 8), fill=(10, 10, 10, 190))
        fr = over(fr, c, W - 64 - c.shape[1], 360, prog(t, T['stop'] + .5, T['stop'] + .9))
    return fr

# ---------------- withdrawal: labelled SBR cutaway (generic, not Nagole's decanter) ----------------
def draw_frame(t, T):
    lt = t - T['start']; dur = T['end'] - T['start']
    base = plate('/home/claude/flush_prod/plates/X02_916_clean.png')
    fr = cv2.GaussianBlur(base, (0, 0), 10) * .5
    w, h = 960, 1060; x0, y0 = 60, 300
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 30, fill=(10, 10, 10, 228))
    tx0, tx1, ty0, ty1 = 120, 840, 240, 860
    k_draw = ease(prog(lt, .6, dur * .55))
    level = lerp(300, 470, k_draw)
    d.rectangle([tx0, level, tx1, ty1], fill=(92, 118, 120, 255))                  # clarified water
    blanket = 720
    d.rectangle([tx0, blanket, tx1, ty1], fill=(112, 82, 44, 255))                 # retained sludge blanket
    for j in range(40):
        rng = np.random.default_rng(j); x = rng.uniform(tx0 + 10, tx1 - 10); y = rng.uniform(blanket + 8, ty1 - 8)
        d.ellipse([x - 5, y - 4, x + 5, y + 4], fill=(86, 60, 30, 255))
    d.line([(tx0, ty0), (tx0, ty1), (tx1, ty1), (tx1, ty0)], fill=(200, 196, 186, 255), width=8)
    # withdrawal intake just below the falling surface -> pipe out (generic mechanism, labelled)
    iy = level + 26
    d.rectangle([520, iy - 12, 700, iy + 12], outline=(255, 178, 36, 255), width=5)
    d.line([(700, iy), (tx1 + 40, iy), (tx1 + 40, 170), (w - 30, 170)], fill=(255, 178, 36, 255), width=10)
    for j in range(5):
        u = ((lt * .8 + j / 5) % 1)
        px = lerp(tx1 + 40, w - 40, u); d.ellipse([px - 7, 163, px + 7, 177], fill=(160, 210, 220, 255))
    # excess sludge: separate small pump-out at the bottom (appears in the last part of the line)
    k_ex = ease(prog(lt, dur * .62, dur * .62 + .5))
    if k_ex > 0:
        a = int(255 * k_ex)
        d.line([(300, ty1 - 20), (300, ty1 + 60), (40, ty1 + 60)], fill=(150, 105, 55, a), width=10)
        f3 = M.font(36); d.text((60, ty1 + 80), 'అదనపు మడ్డి వేరుగా బయటకు', font=f3, fill=(244, 241, 234, a))
    f = M.font(40)
    d.text((tx0, 60), 'పై నీరు మాత్రమే బయటకు', font=f, fill=(244, 241, 234, 255))
    k_keep = ease(prog(lt, dur * .35, dur * .35 + .5))
    if k_keep > 0:
        d.text((tx0 + 20, blanket - 60), 'కొంత మడ్డి ట్యాంకులోనే', font=M.font(36), fill=(255, 205, 120, int(255 * k_keep)))
    d.text((w - 190, h - 56), 'చిత్రీకరణ', font=M.font(30), fill=(220, 214, 200, 255))
    arr = np.asarray(im).astype(np.float32) / 255.
    fr = over(fr, arr, x0, y0, ease(prog(lt, 0, .35)))
    fr = stage_dial(fr, 3, 1.0, y=180)
    return fr

# ---------------- chlorine (lens with a dosing point) ----------------
def chlor_frame(t, T):
    lt = t - T['start']; dur = T['end'] - T['start']
    bg = cv2.GaussianBlur(plate('/home/claude/flush_prod/plates/X02_916_clean.png')[200:1400], (0, 0), 14)
    bg = cv2.resize(bg, (W, H)) * .55
    content = cv2.GaussianBlur(M.pathogens(t, ease(prog(lt, .8, dur - .4))), (0, 0), 1.2)
    fr = lens(bg, content, 540, 900, 440, prog(lt, 0, .4))
    # dosing nozzle feeding the water (above the lens) with falling drops
    cv2.line(fr, (540, 330), (540, 430), (.75, .74, .70), 14, cv2.LINE_AA)
    cv2.line(fr, (420, 330), (540, 330), (.75, .74, .70), 14, cv2.LINE_AA)
    for j in range(4):
        u = ((lt * 1.6 + j / 4) % 1); y = 440 + u * 70
        cv2.circle(fr, (540, int(y)), 7, (.80, .92, .70), -1, cv2.LINE_AA)
    c = text_card(['క్లోరిన్'], size=50, pad=(24, 10), fill=(10, 10, 10, 220))
    fr = over(fr, c, 130, 300, prog(lt, .2, .6))
    return illus_tag(fr, 'చిత్రీకరణ', y=262, a=1.0)

# ---------------- release -> nala -> river (HY-A08), with the not-drinking-water card ----------------
def release_frame(t, T):
    fr = M.s11_frame(t, T)
    kc = ease(prog(t, T['card'], T['card'] + .35)) * (1 - prog(t, T['nala0'] - .3, T['nala0']))
    if kc > 0:
        c = text_card(['ఇవి తాగునీళ్లు కాదు'], size=60, pad=(32, 18), fill=(10, 10, 10, 228), amber_first=True)
        fr = over(fr, c, (W - c.shape[1]) / 2, 640, kc)
    return fr

ORDER = ['bath', 'stack', 'road', 'sewer', 'map', 'plant', 'screen', 'grit', 'murk', 'sbr', 'draw', 'chlor', 'release']
import diagrams as DG
LTE = {'dose': 'క్లోరిన్', 'germs': 'క్రిములు తగ్గుతాయి, అన్నీ పోవు', 'tag': 'చిత్రీకరణ · సరళీకృతం'}
def chlor_e(t, T):
    TT = dict(T); TT['ctx'] = .8; TT['dose'] = T['start'] + 1.3
    return DG.chlorine(t, TT, 'te', False, LTE)

TABLE = {'bath': bath_frame, 'stack': stack_frame, 'road': SO.s3_frame, 'sewer': sewer_frame, 'map': map_frame, 'plant': plant_frame,
         'screen': screen_frame, 'grit': grit_frame, 'murk': murk_frame, 'sbr': sbr_frame, 'draw': draw_frame, 'chlor': chlor_e,
         'release': release_frame}
