"""NYC (English) scenes with the assets available: NY-A01 bathroom, NY-A02 tenement stack, OSM map (network, East River crossing,
Newtown Creek), SH-A04 screens/grit, shared microscope lens, shared aeration basin (HY-X02, accurate for activated sludge),
illustrative settling and disinfection lenses, map outflow to the East River."""
import numpy as np, cv2, math, json
from engine import *
from scenes_open import hires, streak_layer, hblur, vblur, slot
import scenes_mid as M
from scenes_mid import text_card, over, illus_tag, lens, micro_img, crop_view, flocs
from PIL import Image, ImageDraw

ART = '/home/claude/review_v3/art/'

# ---------------- N1 · NY-A01 bathroom ----------------
NYM = None
def ny_mask():
    global NYM
    if NYM is None:
        m = cv2.imread(ART + 'NYC/NY-A01_flow_mask.png', 0).astype(np.float32) / 255.
        m = feather(cv2.erode(m, np.ones((3, 3), np.uint8)), 2)
        NYM = m
    return NYM

def n1_frame(t, T):
    img = plate(ART + 'NYC/NY-A01_master_1080x1920.png').copy()
    m = ny_mask()
    ts = t - T['flush']
    # water front: down the stack (y 915 -> 1700), then right along the drain (x 540 -> 1080)
    yy = np.arange(H, dtype=np.float32)[:, None]; xx = np.arange(W, dtype=np.float32)[None, :]
    yfront = 915 + 900 * ease(prog(ts, 0, 1.1)); xfront = 520 + 640 * ease(prog(ts, .9, 1.9))
    vert = (yy < 1650).astype(np.float32) * np.ones((1, W), np.float32)
    fill = np.where(vert > 0, np.clip((yfront - yy) / 40, 0, 1) * np.ones((1, W)), np.clip((xfront - xx) / 40, 0, 1) * (yfront >= 1700))
    fill = (fill * m).astype(np.float32)
    box = (430, 900, 1080, 1790)
    x0, y0, x1, y1 = box
    rgbv, sav = streak_layer(x1 - x0, y1 - y0, t, 0, 520, (.95, .9, .8), scale=.5, vertical=True)
    rgbh, sah = streak_layer(x1 - x0, y1 - y0, t, 480, 0, (.95, .9, .8), scale=.5, vertical=False)
    vreg = vert[y0:y1, x0:x1][..., None]
    sa = sav * vreg[..., 0] + sah * (1 - vreg[..., 0])
    water = np.array([.34, .26, .15], np.float32) * (.7 + .6 * sa[..., None]) + np.array([.95, .9, .8], np.float32) * .45 * sa[..., None]
    reg = img[y0:y1, x0:x1]
    f = fill[y0:y1, x0:x1][..., None] * (.45 + .4 * sa[..., None])
    reg[:] = reg * (1 - f) + water * f
    p = ease_io(prog(t, 0, T['end']))
    fr = camera(img, .5, lerp(.5, .53, p), lerp(1.0, 1.05, p))
    wb = prog(t, T['end'] - .3, T['end'])
    if wb > 0: fr = hblur(fr, int(2 + 90 * wb ** 2))
    return fr

# ---------------- N2 · NY-A02 tenement stack ----------------
NBR = [425, 810, 1175, 1520]
def n2_frame(t, T):
    img = plate(ART + 'NYC/NY-A02_1080x1920.png').copy(); sf = 1.0
    lt = t - T['start']
    for k, y in enumerate(NBR):
        tb = .15 + .35 * k; ff = prog(lt, tb, tb + .45)
        if ff <= 0: continue
        xs = np.linspace(398, 448, 50)[None, :]
        f = np.clip((398 + ff * 60 - xs) / 10, 0, 1).repeat(14, 0).astype(np.float32)
        slot(img, sf, 398, y - 7, 448, y + 7, f, t, 160, 0, water=(.50, .40, .26))
    sfill = prog(lt, .35, 3.4)
    if sfill > 0:
        ys = np.linspace(60, 1785, 1725)[:, None]
        f = np.clip((60 + sfill * 1750 - ys) / 30, 0, 1).repeat(22, 1).astype(np.float32)
        slot(img, sf, 502, 60, 524, 1785, f, t, 0, 420, water=(.50, .40, .26))
    bf = prog(lt, 3.2, 4.2)
    if bf > 0:
        xs = np.linspace(600, 1080, 480)[None, :]
        f = np.clip((600 + bf * 520 - xs) / 30, 0, 1).repeat(18, 0).astype(np.float32)
        slot(img, sf, 600, 1819, 1080, 1837, f, t, 300, 0, water=(.50, .40, .26))
    p = ease_io(prog(lt, .1, T['end'] - T['start']))
    fr = camera(img, .5, lerp(.42, .58, p), 1.08)
    wi = 1 - prog(lt, 0, .3)
    if wi > 0: fr = hblur(fr, int(2 + 90 * wi ** 2))
    return fr

# ---------------- N3 / N9 · NYC map ----------------
NMAP = None; ROADS = None
def nyc_map():
    global NMAP, ROADS
    if NMAP is None:
        m = cv2.cvtColor(cv2.imread('/home/claude/flush_prod/map_nyc/mosaic.png'), cv2.COLOR_BGR2RGB).astype(np.float32) / 255.
        water = (np.abs(m[..., 0] - 170 / 255) < .06) & (np.abs(m[..., 1] - 211 / 255) < .06) & (np.abs(m[..., 2] - 223 / 255) < .06)
        hsv = cv2.cvtColor((m * 255).astype(np.uint8), cv2.COLOR_RGB2HSV)
        roads = ((hsv[..., 2] > 235) & (hsv[..., 1] < 25)) | ((hsv[..., 0] > 12) & (hsv[..., 0] < 35) & (hsv[..., 1] > 60) & (hsv[..., 2] > 200))
        g = m.mean(2, keepdims=True)
        graded = (g * .55 + m * .45) * np.array([.92, .93, 1.0], np.float32) * .55 + .03
        wm = cv2.GaussianBlur(water.astype(np.float32), (3, 3), 0)[..., None]
        graded = graded * (1 - wm) + np.array([.16, .34, .46], np.float32) * wm
        NMAP = graded; ROADS = cv2.GaussianBlur(roads.astype(np.float32), (3, 3), 0)
    return NMAP, ROADS

def nll(lat, lon):
    z = 13; n = 2 ** z
    x = (lon + 180) / 360 * n; y = (1 - math.log(math.tan(math.radians(lat)) + 1 / math.cos(math.radians(lat))) / math.pi) / 2 * n
    return (x - 2410) * 256, (y - 3075) * 256
NTC = nll(40.734167, -73.946389)
NX0, NY0 = 300, 128

def n3_frame(t, T, outflow=False):
    lt = t - T['start']
    m, roads = nyc_map()
    x0 = int(NX0 - 14 * ease_io(prog(lt, 0, T['end'] - T['start']))); y0 = NY0
    fr = m[y0:y0 + H, x0:x0 + W].copy(); rd = roads[y0:y0 + H, x0:x0 + W]
    px, py = NTC[0] - x0, NTC[1] - y0
    if not outflow:
        # the network: street-following lines revealed outward over the city (illustrative of the sewer grid)
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        dist = np.sqrt((xx - 470) ** 2 + (yy - 900) ** 2)
        rr = 1300 * ease(prog(t, T['net0'], T['net0'] + 2.6))
        rev = np.clip((rr - dist) / 120, 0, 1) * cv2.erode(rd, np.ones((2, 2), np.uint8)) * .38
        fr = fr * (1 - rev[..., None]) + np.array([1.0, .70, .14], np.float32) * rev[..., None]
        kc = ease(prog(t, T.get('miles', T['net0'] + .3), T.get('miles', T['net0'] + .3) + .4)) * (1 - prog(t, T['cross0'] - .3, T['cross0']))
        if kc > 0:
            c = text_card(['6,000+ miles'], size=72, pad=(38, 22), sub='of sewer pipes', subsize=40, amber_first=True)
            over(fr, c, (W - c.shape[1]) / 2, 300, kc)
        # crossing under the East River to Newtown Creek (illustrative route)
        kr = ease(prog(t, T['cross0'], T['cross0'] + 2.2))
        if kr > 0:
            sx, sy = 330, 1075
            pts = [((1 - u) * sx + u * px, (1 - u) * sy + u * py + 70 * math.sin(math.pi * u)) for u in np.linspace(0, 1, 50)]
            upto = max(2, int(kr * len(pts)))
            for i in range(upto - 1):
                if i % 3 == 2: continue
                cv2.line(fr, (int(pts[i][0]), int(pts[i][1])), (int(pts[i + 1][0]), int(pts[i + 1][1])), (1.0, .74, .2), 7, cv2.LINE_AA)
            rc = text_card(['beneath the East River'], size=42, pad=(22, 10), fill=(12, 34, 48, 220))
            over(fr, rc, (sx + px) / 2 - rc.shape[1] / 2 - 60, (sy + py) / 2 - 150, prog(t, T['cross0'] + .5, T['cross0'] + 1.0))
    else:
        # treated water leaves the plant into the East River (illustrative arrow)
        ka = ease(prog(lt, .4, 2.0))
        ex, ey = px - 190, py - 40
        if ka > 0:
            qx, qy = lerp(px, ex, ka), lerp(py, ey, ka)
            cv2.line(fr, (int(px), int(py)), (int(qx), int(qy)), (.55, .85, 1.0), 9, cv2.LINE_AA)
            if ka > .95:
                cv2.circle(fr, (int(ex), int(ey)), 16, (.55, .85, 1.0), -1, cv2.LINE_AA)
            rc = text_card(['East River'], size=50, pad=(24, 12), fill=(12, 34, 48, 225))
            over(fr, rc, ex - rc.shape[1] / 2 - 60, ey - 150, ka)
    kp = ease(prog(t, T.get('pin', T['start'] + .6), T.get('pin', T['start'] + .6) + .4))
    if kp > 0:
        cv2.circle(fr, (int(px), int(py)), int(29 * kp), (0.04, 0.04, 0.04), -1, cv2.LINE_AA)
        cv2.circle(fr, (int(px), int(py)), int(20 * kp), (1.0, .70, .14), -1, cv2.LINE_AA)
        card = text_card(['Newtown Creek'], size=60, sub='Wastewater Treatment Plant', subsize=38)
        cy_ = py + 120
        cv2.line(fr, (int(px), int(py + 30)), (int(px), int(cy_)), (0.96, .95, .92), 4, cv2.LINE_AA)
        over(fr, card, min(W - 150 - card.shape[1], px - card.shape[1] / 2), cy_, kp)
    note = text_card(['Routes illustrative · © OpenStreetMap contributors'], size=28, pad=(18, 8), fill=(10, 10, 10, 170))
    over(fr, note, 64, 1585, 1.0)
    if globals().get('N3_FADE', False): fr = fr * prog(lt, 0, .4)
    return fr

def n9_frame(t, T): return n3_frame(t, T, outflow=True)

# ---------------- N4 · screens, grit, murky water (SH-A04 main) ----------------
def n4_frame(t, T):
    img = hires('SH-A04', ART + 'shared/SH-A04_1080x1920.png').copy(); s = img.shape[1] / 941
    def box(x0, y0, x1, y1): return (int(x0 * s), int(y0 * s), int(x1 * s), int(y1 * s))
    for (bx, vx, vy, per, st) in [((0, 840, 440, 1200), 0, 140, .9, .9), ((0, 1000, 600, 1450), 60, 90, 1.2, .9), ((500, 560, 900, 900), -30, 50, 2.0, .8), ((640, 1200, 941, 1672), 0, 40, 2.4, .8)]:
        b = box(*bx); fl = flow_shift(img, b, t, vx * s, vy * s, period=per)
        hh, ww = b[3] - b[1], b[2] - b[0]
        yy = np.linspace(0, 1, hh)[:, None]; xx = np.linspace(0, 1, ww)[None, :]
        a = np.clip(np.minimum(yy, 1 - yy) * 6, 0, 1) * np.clip(np.minimum(xx, 1 - xx) * 6, 0, 1) * st
        paste(img, fl, b, a)
    if t < T['grit']:
        p = ease_io(prog(t, T['start'], T['grit'])); fr = crop_view(img, 0, 380, 470, t_zoom=lerp(1.0, 1.06, p))
    elif t < T['murk']:
        p = ease_io(prog(t, T['grit'], T['murk'])); fr = crop_view(img, 471, 470, 470, t_zoom=lerp(1.0, 1.06, p))
    else:
        p = ease_io(prog(t, T['murk'], T['end'])); fr = crop_view(img, 0, 990, 380, t_zoom=lerp(1.0, 1.10, p))
    fr = illus_tag(fr, 'Illustration', y=262, a=1.0)
    wi = 1 - prog(t, T['start'], T['start'] + .35)
    if wi > 0: fr = fr * (1 - wi)
    return fr

def murk_bg():
    img = hires('SH-A04', ART + 'shared/SH-A04_1080x1920.png')
    return cv2.GaussianBlur(crop_view(img, 0, 990, 380, t_zoom=1.10), (0, 0), 14) * .55

# ---------------- N5 · microscope ----------------
def n5_frame(t, T):
    lt = t - T['start']; dur = T['end'] - T['start']
    fr = murk_bg()
    mi = micro_img(); h, w = mi.shape[:2]
    M_ = cv2.getRotationMatrix2D((w / 2, h * .45), 3 - 4 * lt / dur, (2 * 450 / w) * 1.05 * lerp(1.0, 1.08, lt / dur))
    M_[0, 2] += 540 - w / 2; M_[1, 2] += 860 - h * .45
    content = cv2.warpAffine(mi, M_, (W, H), borderMode=cv2.BORDER_REFLECT)
    blur = 1 - ease(prog(lt, .2, 1.2))
    if blur > 0: content = cv2.GaussianBlur(content, (0, 0), .5 + 10 * blur)
    fr = lens(fr, content, 540, 860, 450, prog(lt, 0, .6))
    return illus_tag(fr, 'Illustration', y=262, a=prog(lt, .8, 1.2))

# ---------------- N6 · aeration (shared basin, continuous aeration) ----------------
def n6_frame(t, T):
    T2 = dict(T); T2['stop'] = 1e9
    fr = M.s8_frame(t, T2)
    return illus_tag(fr, 'Illustration', y=262, a=1.0)

# ---------------- N7 · settling (illustrative, micro view: flocs sink, water clears) ----------------
def n7_frame(t, T):
    lt = t - T['start']; dur = T['end'] - T['start']
    fr = murk_bg()
    base = plate('/home/claude/flush_prod/plates/X02_916_clean.png')
    content = cv2.resize(base[960:1700, 120:960], (W, H)) * 1.1 + .03
    k = ease(prog(lt, .4, dur - .3))
    content = content * (1 - .25 * k) + np.array([.55, .55, .48], np.float32) * .25 * k
    fl = flocs()
    for i, (sp, x0, y0) in enumerate(fl[:24]):
        x = 220 + (i * 97) % 640; y_air = 470 + (i * 53) % 650
        y = lerp(y_air, 1250 - (i % 5) * 18, ease(prog(lt, .3 + .03 * (i % 8), dur - .2)))
        big = cv2.resize(sp, (int(sp.shape[1] * 1.7), int(sp.shape[0] * 1.7)))
        content = over(content, big, x, y, 1.0)
    fr = lens(fr, content, 540, 860, 450, prog(lt, 0, .5))
    return illus_tag(fr, 'Illustration · time-compressed', y=262, a=prog(lt, .4, .8))

# ---------------- N8 · disinfection lens (shared) ----------------
def n8_frame(t, T):
    lt = t - T['start']; dur = T['end'] - T['start']
    fr = murk_bg() * .9
    content = cv2.GaussianBlur(M.pathogens(t, ease(prog(lt, 1.0, dur - .6))), (0, 0), 1.2)
    fr = lens(fr, content, 540, 860, 450, prog(lt, 0, .5))
    return illus_tag(fr, 'Illustration', y=262, a=prog(lt, .4, .8))

ORDER = ['N1', 'N2', 'N3', 'N4', 'N5', 'N6', 'N7', 'N8', 'N9']
TABLE = {'N1': n1_frame, 'N2': n2_frame, 'N3': n3_frame, 'N4': n4_frame, 'N5': n5_frame, 'N6': n6_frame, 'N7': n7_frame, 'N8': n8_frame, 'N9': n9_frame}
