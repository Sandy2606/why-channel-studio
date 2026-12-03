"""HYD scenes S5–S13: map, screens/grit, microscope, SBR aeration + settling, disinfection lens, Musi release, nala, payoff."""
import numpy as np, cv2, math, json, os
from engine import *
from scenes_open import hires, streak_layer, hblur, vblur, slot
from PIL import Image, ImageDraw, ImageFont
import plan_te

ART = '/home/claude/review_v3/art/'
FD = '/home/claude/bag/work/fonts/'
TEF = FD + 'WhyTeluguBlack.ttf'
INK, CREAM, AMBER = (10, 10, 10), (244, 241, 234), (255, 178, 36)

def font(px, te=True):
    return ImageFont.truetype(TEF if te else FD + 'SpaceMono-Bold.ttf', px, layout_engine=ImageFont.Layout.RAQM)

_tc = {}
def text_card(lines, size=56, pad=(34, 22), fill=(10, 10, 10, 225), color=CREAM, sub=None, subsize=40, amber_first=False):
    """Solid rounded card with Telugu text (PIL RAQM). Returns RGBA float array."""
    key = (tuple(lines), size, sub, amber_first)
    if key in _tc: return _tc[key]
    f = font(size); fs = font(subsize) if sub else None
    tmp = Image.new('RGBA', (10, 10)); d = ImageDraw.Draw(tmp)
    ws = [d.textbbox((0, 0), l, font=f) for l in lines]
    w = max(b[2] - b[0] for b in ws); hl = int(size * 1.35)
    hsub = int(subsize * 1.5) if sub else 0
    if sub: w = max(w, d.textbbox((0, 0), sub, font=fs)[2])
    W_, H_ = w + 2 * pad[0], hl * len(lines) + hsub + 2 * pad[1]
    im = Image.new('RGBA', (W_, H_), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, W_ - 1, H_ - 1], radius=22, fill=fill)
    for i, l in enumerate(lines):
        b = d.textbbox((0, 0), l, font=f)
        d.text(((W_ - (b[2] - b[0])) / 2 - b[0], pad[1] + i * hl + (hl - size) / 2 - b[1] * .5), l, font=f,
               fill=(AMBER if (amber_first and i == 0) else color))
    if sub:
        b = d.textbbox((0, 0), sub, font=fs)
        d.text(((W_ - (b[2] - b[0])) / 2 - b[0], pad[1] + len(lines) * hl + 4), sub, font=fs, fill=(220, 214, 200))
    arr = np.asarray(im).astype(np.float32) / 255.
    _tc[key] = arr
    return arr

def over(fr, rgba, x, y, a=1.0):
    """Alpha-composite RGBA (float) onto frame at top-left (x,y)."""
    h, w = rgba.shape[:2]; x, y = int(x), int(y)
    X0, Y0, X1, Y1 = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
    if X1 <= X0 or Y1 <= Y0 or a <= 0: return fr
    sub = rgba[Y0 - y:Y1 - y, X0 - x:X1 - x]
    al = sub[..., 3:4] * a
    fr[Y0:Y1, X0:X1] = fr[Y0:Y1, X0:X1] * (1 - al) + sub[..., :3] * al
    return fr

def illus_tag(fr, text='చిత్రీకరణ', y=262, a=1.0, x=None):
    c = text_card([text], size=40, pad=(24, 12), fill=(10, 10, 10, 200))
    return over(fr, c, (x if x is not None else W - 140 - c.shape[1]), y, a)

# ---------------- S5 · map ----------------
MAP = None
def map_base():
    global MAP
    if MAP is None:
        m = cv2.cvtColor(cv2.imread('/home/claude/flush_prod/map/mosaic.png'), cv2.COLOR_BGR2RGB).astype(np.float32) / 255.
        water = (np.abs(m[..., 0] - 170 / 255) < .06) & (np.abs(m[..., 1] - 211 / 255) < .06) & (np.abs(m[..., 2] - 223 / 255) < .06)
        g = m.mean(2, keepdims=True)
        graded = (g * .55 + m * .45) * np.array([1.0, .93, .82], np.float32) * .62 + .04
        wcol = np.array([.20, .42, .52], np.float32)
        wm = cv2.GaussianBlur(water.astype(np.float32), (3, 3), 0)[..., None]
        graded = graded * (1 - wm) + wcol * wm
        MAP = graded
    return MAP

def ll2px(lat, lon):
    z = 13; n = 2 ** z
    x = (lon + 180) / 360 * n; y = (1 - math.log(math.tan(math.radians(lat)) + 1 / math.cos(math.radians(lat))) / math.pi) / 2 * n
    return (x - 5880) * 256, (y - 3690) * 256

NAGOLE = ll2px(17.37753, 78.56012)
ORIGINS = [(17.3457, 78.5522), (17.3687, 78.5247), (17.4058, 78.5591), (17.3524, 78.5274), (17.3946, 78.5379), (17.4116, 78.5440), (17.3300, 78.5800)]
MX0, MY0 = 400, 120  # frame window into the mosaic (map drawn at 1:1, panned only)

def s5_frame(t, T):
    lt = t - T['start']
    m = map_base()
    dx = -18 * ease_io(prog(lt, 0, T['end'] - T['start']))
    x0 = int(MX0 + dx); y0 = MY0
    fr = m[y0:y0 + H, x0:x0 + W].copy()
    if fr.shape[0] < H: fr = np.pad(fr, ((0, H - fr.shape[0]), (0, 0), (0, 0)), mode='edge')
    nx, ny = NAGOLE[0] - x0, NAGOLE[1] - y0
    img = Image.fromarray(to_u8(fr)).convert('RGBA'); lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    # indicative flow routes converging on Nagole (drawn progressively, dots travelling along)
    for k, (la, lo) in enumerate(ORIGINS):
        ox, oy = ll2px(la, lo); ox -= x0; oy -= y0
        mx, my = (ox + nx) / 2 + (oy - ny) * .18, (oy + ny) / 2 - (ox - nx) * .18
        pts = [((1 - u) ** 2 * ox + 2 * (1 - u) * u * mx + u ** 2 * nx, (1 - u) ** 2 * oy + 2 * (1 - u) * u * my + u ** 2 * ny) for u in np.linspace(0, 1, 60)]
        pr = ease(prog(lt, .4 + .22 * k, 1.9 + .22 * k))
        if pr <= 0: continue
        upto = max(2, int(pr * len(pts)))
        d.line(pts[:upto], fill=(255, 178, 36, 150), width=6, joint='curve')
        for j in range(4):
            u = ((lt * .45 + j / 4 + k * .13) % 1.0)
            if u > pr: continue
            px, py = pts[min(len(pts) - 1, int(u * (len(pts) - 1)))]
            d.ellipse([px - 7, py - 7, px + 7, py + 7], fill=(255, 205, 110, 235))
        cxo, cyo = pts[0]; d.ellipse([cxo - 9, cyo - 9, cxo + 9, cyo + 9], fill=(244, 241, 234, 200), outline=(10, 10, 10, 200), width=3)
    img.alpha_composite(lay)
    fr = np.asarray(img.convert('RGB')).astype(np.float32) / 255.
    # Nagole pin + label card with leader line
    kp = ease(prog(lt, 1.0, 1.4))
    if kp > 0:
        r = 20 * kp
        cv2.circle(fr, (int(nx), int(ny)), int(r + 9), (0.04, 0.04, 0.04), -1, cv2.LINE_AA)
        cv2.circle(fr, (int(nx), int(ny)), int(r), (1.0, .70, .14), -1, cv2.LINE_AA)
        pulse = (lt * 1.2) % 1
        ov = fr.copy(); cv2.circle(ov, (int(nx), int(ny)), int(30 + 70 * pulse), (1.0, .70, .14), 4, cv2.LINE_AA)
        fr[:] = fr * (1 - .6 * (1 - pulse)) + ov * .6 * (1 - pulse)
        card = text_card(['నాగోల్'], size=64, sub='మురుగునీటి శుద్ధి కేంద్రం', subsize=40)
        cx_, cy_ = nx - card.shape[1] / 2, ny - 360
        cv2.line(fr, (int(nx), int(ny - 30)), (int(nx), int(cy_ + card.shape[0])), (0.96, .95, .92), 4, cv2.LINE_AA)
        over(fr, card, cx_, cy_, kp)
    # Musi label (river runs across the frame near y ~ 1000)
    km = ease(prog(lt, 1.6, 2.1))
    if km > 0:
        mc = text_card(['మూసీ నది'], size=46, pad=(22, 10), fill=(12, 40, 54, 220))
        over(fr, mc, 90, ny + 70, km)
    # capacity card (te08)
    kc = ease(prog(t, T['cap'], T['cap'] + .35))
    if kc > 0:
        cc = text_card(['రోజుకి 32 కోట్ల లీటర్లు'], size=70, pad=(40, 26), sub='శుద్ధి చేసే సామర్థ్యం (320 MLD)', subsize=40, amber_first=True)
        yy = 330 - 40 * (1 - kc)
        over(fr, cc, (W - cc.shape[1]) / 2, yy, kc)
    # attribution + indicative note
    note = text_card(['మార్గాలు సూచనప్రాయం · © OpenStreetMap contributors'], size=30, pad=(18, 8), fill=(10, 10, 10, 170))
    over(fr, note, 64, 1585, 1.0)
    fi = prog(lt, 0, .45)
    if globals().get('MAP_FADE', False): fr = fr * fi
    fo = prog(t, T['end'] - .3, T['end'])
    if fo > 0: fr = fr * (1 - fo) + fo * 1.0 * .0 + fr * 0
    return fr

# ---------------- S6 · screens, grit, murky water (SH-A04_ALT) ----------------
def alt_plate():
    return hires('SH-A04_ALT', ART + 'shared/SH-A04_ALT_1080x1920.png')

def crop_view(img, nx0, ny0, nw, t_zoom=1.0, dx=0, dy=0):
    """View a native-coordinate (941x1672 space) 9:16 window: nx0,ny0 top-left, nw width (native px)."""
    s = img.shape[1] / 941
    cx = (nx0 + nw / 2 + dx) * s / img.shape[1]; cy = (ny0 + nw * 16 / 9 / 2 + dy) * s / img.shape[0]
    z = 941 / nw * t_zoom
    return camera(img, cx, cy, z)

def s6_frame(t, T):
    img = alt_plate().copy(); s = img.shape[1] / 941
    # moving water regions (native coords -> plate px)
    def box(x0, y0, x1, y1): return (int(x0 * s), int(y0 * s), int(x1 * s), int(y1 * s))
    # cascade through the two screens
    for (x0, y0, x1, y1) in [(40, 600, 300, 730), (330, 520, 510, 610)]:
        b = box(x0, y0, x1, y1)
        fl = flow_shift(img, b, t, 0, 120 * s, period=.9)
        a = np.ones((b[3] - b[1], b[2] - b[0]), np.float32); a = feather(a * 0 + 1, 0)
        yy = np.linspace(0, 1, b[3] - b[1])[:, None]; xx = np.linspace(0, 1, b[2] - b[0])[None, :]
        a = np.clip(np.minimum(yy, 1 - yy) * 8, 0, 1) * np.clip(np.minimum(xx, 1 - xx) * 8, 0, 1)
        paste(img, fl, b, a * .85)
    # turbulent channel flowing toward camera (left), calmer channel (right)
    for (x0, y0, x1, y1, vy, vx, per) in [(0, 690, 470, 1672, 160, -10, 1.3), (560, 600, 941, 860, 40, -20, 2.4), (640, 880, 941, 1672, 70, 0, 2.0)]:
        b = box(x0, y0, x1, y1)
        fl = flow_shift(img, b, t, vx * s, vy * s, period=per)
        hh, ww = b[3] - b[1], b[2] - b[0]
        yy = np.linspace(0, 1, hh)[:, None]; xx = np.linspace(0, 1, ww)[None, :]
        a = np.clip(np.minimum(yy, 1 - yy) * 6, 0, 1) * np.clip(np.minimum(xx, 1 - xx) * 6, 0, 1)
        paste(img, fl, b, a * .9)
    lt = t - T['start']
    if t < T['grit']:  # screens
        p = ease_io(prog(t, T['start'], T['grit']))
        fr = crop_view(img, 0, 240, 520, t_zoom=lerp(1.0, 1.06, p), dy=lerp(0, 20, p))
    elif t < T['murk']:  # grit channel (sand settles out)
        p = ease_io(prog(t, T['grit'], T['murk']))
        fr = crop_view(img, 470, 520, 471, t_zoom=lerp(1.0, 1.07, p))
        # grit specks sinking toward the gravel bed
        rng = np.random.default_rng(7)
        for i in range(70):
            x = rng.uniform(200, 1000); y0_ = rng.uniform(700, 1500); sp = rng.uniform(40, 90)
            y = y0_ + ((t * sp + i * 37) % 260)
            al = .55 * math.sin(math.pi * (((t * sp + i * 37) % 260) / 260))
            cv2.circle(fr, (int(x - (y - y0_) * .25), int(y)), int(rng.uniform(2, 4)), (0.20, .16, .10), -1, cv2.LINE_AA)
    else:  # murky water close-up (the hard question)
        p = ease_io(prog(t, T['murk'], T['end']))
        fr = crop_view(img, 10, 820, 450, t_zoom=lerp(1.0, 1.12, p))
    wi = 1 - prog(lt, 0, .35)
    if wi > 0: fr = fr * (1 - wi) + 0 * wi
    for edge in (T['grit'], T['murk']):  # quick dissolves between the three views
        k = 1 - abs(t - edge) / .2
    return fr

# ---------------- S7 / S10 · microscope lens ----------------
MICRO = None
def micro_img():
    global MICRO
    if MICRO is None:
        p = '/home/claude/review_v3_test/SH-A02_illustrative_x4.png'
        MICRO = cv2.cvtColor(cv2.imread(p), cv2.COLOR_BGR2RGB).astype(np.float32) / 255.
    return MICRO

def lens_bg(t, src='murk'):
    if src == 'murk':
        img = alt_plate()
        fr = crop_view(img, 10, 820, 450, t_zoom=1.12)
    else:
        img = plate('/home/claude/flush_prod/plates/X02_916_clean.png')
        fr = camera(img, .5, .62, 1.6)
    fr = cv2.GaussianBlur(fr, (0, 0), 14) * .55
    return fr

def lens(fr, content, cx, cy, R, k):
    """Draw a circular microscope view of `content` (H x W frame-sized) with a dark bezel."""
    if k <= 0: return fr
    r = R * ease(k)
    yy, xx = np.ogrid[:H, :W]
    d = np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2)
    a = np.clip(r - d + 1, 0, 1).astype(np.float32)
    fr = fr * (1 - a[..., None]) + content * a[..., None]
    ring = (np.clip(1 - np.abs(d - r - 9) / 10, 0, 1)).astype(np.float32)
    fr = fr * (1 - ring[..., None] * .9) + ring[..., None] * np.array([.12, .12, .12], np.float32) * .9
    hl = (np.clip(1 - np.abs(d - r - 3) / 2.5, 0, 1) * np.clip((cy - yy) / R, 0, 1)).astype(np.float32)
    return fr + hl[..., None] * .35

def s7_frame(t, T):
    lt = t - T['start']; dur = T['end'] - T['start']
    fr = lens_bg(t, 'murk')
    mi = micro_img(); h, w = mi.shape[:2]
    rot = -3 + 4 * lt / dur
    zoom = lerp(1.0, 1.08, lt / dur)
    M = cv2.getRotationMatrix2D((w / 2, h * .45), rot, (2 * 450 / w) * 1.05 * zoom)
    M[0, 2] += 540 - w / 2; M[1, 2] += 860 - h * .45
    content = cv2.warpAffine(mi, M, (W, H), borderMode=cv2.BORDER_REFLECT)
    blur = 1 - ease(prog(lt, .2, 1.2))
    if blur > 0: content = cv2.GaussianBlur(content, (0, 0), .5 + 10 * blur)
    fr = lens(fr, content, 540, 860, 450, prog(lt, 0, .6))
    fr = illus_tag(fr, 'చిత్రీకరణ', y=262, a=prog(lt, .8, 1.2))
    return fr

# ---------------- S8 / S9 · SBR aeration -> silence -> settling ----------------
FLOCS = None
DIFF = [(42, 1648), (342, 1648), (653, 1648), (953, 1648), (61, 1595), (345, 1595), (645, 1595), (947, 1595), (74, 1547), (348, 1547), (640, 1547), (932, 1547),
        (90, 1502), (350, 1502), (634, 1502), (916, 1502), (106, 1465), (353, 1465), (626, 1465), (908, 1465), (119, 1428), (356, 1428), (618, 1428), (894, 1428)]
WATERLINE, FLOOR = 960, 1820
def flocs():
    global FLOCS
    if FLOCS is None:
        meta = json.load(open('/home/claude/flush_prod/plates/flocs.json'))
        FLOCS = []
        for m in meta:
            im = cv2.imread(m['file'], cv2.IMREAD_UNCHANGED)
            rgba = cv2.cvtColor(im, cv2.COLOR_BGRA2RGBA).astype(np.float32) / 255.
            FLOCS.append((rgba, m['x'], m['y']))
    return FLOCS

def bubble_field(fr, t, t_stop, seed=3):
    """Fine-bubble plumes from every disc diffuser; emission stops at t_stop, released bubbles keep rising and fade at the surface."""
    rng = np.random.default_rng(seed)
    ov = np.zeros_like(fr); al = np.zeros(fr.shape[:2], np.float32)
    for (dx, dy) in DIFF:
        depth = (dy - 1420) / 230  # 0 back .. 1 front
        for j in range(46):
            ph = rng.uniform(0, 1); sp = rng.uniform(230, 400) * (0.8 + .3 * depth)
            per = (dy - WATERLINE) / sp
            n = math.floor((t - ph * per) / per)
            te_ = ph * per + n * per
            if te_ > t_stop:
                n = math.floor((t_stop - ph * per) / per); te_ = ph * per + n * per
            age = t - te_
            if age < 0 or age > per: continue
            y = dy - 8 - sp * age
            if y < WATERLINE + 3: continue
            rise = (dy - y) / (dy - WATERLINE)
            spread = (10 + 70 * rise) * (0.6 + .5 * depth)
            x = dx + rng.uniform(-1, 1) * spread + 6 * math.sin(age * 8 + j)
            r = rng.uniform(1.2, 3.6) * (0.7 + .5 * depth) * (1 + .3 * rise)
            a = rng.uniform(.25, .6) * min(1, age * 6) * min(1, (y - WATERLINE) / 40)
            cv2.circle(ov, (int(x), int(y)), int(max(1, r)), (0.90, .90, .86), -1, cv2.LINE_AA)
            cv2.circle(al, (int(x), int(y)), int(max(1, r)), float(a), -1, cv2.LINE_AA)
    al = cv2.GaussianBlur(al, (3, 3), 0)
    return fr * (1 - al[..., None]) + ov * al[..., None]

def s8_frame(t, T):
    t_stop = T['stop']
    clean = plate('/home/claude/flush_prod/plates/X02_916_clean.png').copy()
    # surface agitation while air is on; calms after stop
    agit = 1 - ease(prog(t, t_stop, t_stop + 1.8))
    b = (0, 760, 1080, WATERLINE)
    if agit > 0:
        fl = flow_shift(clean, b, t, 60 * agit, -25 * agit, period=.7)
        yy = np.linspace(0, 1, b[3] - b[1])[:, None]
        a = np.clip(yy * 4, 0, 1) * np.ones((1, 1080), np.float32) * (.85 * agit)
        rgb, sa = streak_layer(1080, b[3] - b[1], t, 140, 30, (1, 1, 1), scale=.8)
        fl = fl * (1 - .18 * sa[..., None] * agit) + .18 * sa[..., None] * agit
        paste(clean, fl, b, a)
    fr = clean
    # flocs: convection while aerated, settling after the stop (time-compressed)
    k_set = ease(prog(t, t_stop + .2, t_stop + 4.0))
    for i, (sp, x0, y0) in enumerate(flocs()):
        ph = i * 1.7
        cx = x0 + 26 * math.sin(t * .9 + ph) * (1 - k_set)
        cy_air = y0 + 30 * math.sin(t * 1.1 + ph * 1.3)
        target = FLOOR - sp.shape[0] * .6 - 18 * ((i * 37) % 7) / 7
        cy = lerp(cy_air, max(cy_air, target), ease(prog(t, t_stop + .2 + .04 * (i % 9), t_stop + 3.6 + .05 * (i % 7))))
        sq = 1.0
        fr = over(fr, sp, cx, cy, 1.0)
    fr = bubble_field(fr, t, t_stop)
    lt = t - T['start']
    p = ease_io(prog(t, T['start'], T['end']))
    fr = camera(fr, .5, .5, lerp(1.0, 1.05, p))
    if t > t_stop + .5:
        fr = illus_tag(fr, 'సమయం వేగంగా చూపించాం', y=262, a=prog(t, t_stop + .5, t_stop + 1.0) * (1 - prog(t, T['end'] - .3, T['end'])))
    wi = 1 - prog(lt, 0, .3)
    if wi > 0: fr = fr * (1 - wi)
    return fr

# ---------------- S10 · disinfection lens ----------------
def pathogens(t, k_inact, seed=11):
    """Illustrative bacteria in treated water; most lose colour and break up (inactivated), a few remain (reduced, not sterile)."""
    rng = np.random.default_rng(seed)
    mi = micro_img(); h, w = mi.shape[:2]
    base = cv2.GaussianBlur(cv2.resize(mi, (W, int(W * h / w)))[:H], (0, 0), 22)
    base = base.mean(2, keepdims=True) * .55 + base * .45
    content = cv2.resize(base, (W, H)) * np.array([.62, .70, .68], np.float32) + np.array([.05, .07, .07], np.float32)
    layer = np.zeros((H, W, 3), np.float32); al = np.zeros((H, W), np.float32)
    for i in range(30):
        x = rng.uniform(190, 890); y = rng.uniform(480, 1240); ang = rng.uniform(0, 180)
        rod = rng.random() < .6; L_ = rng.uniform(36, 58); Wd = rng.uniform(12, 18); R_ = rng.uniform(14, 21)
        x += 16 * math.sin(t * .5 + i); y += 12 * math.cos(t * .45 + i * 1.3); ang += 10 * math.sin(t * .3 + i)
        survive = (i % 5 == 0)
        k = 0 if survive else min(1, max(0, k_inact * (1.3 + .5 * rng.random()) - .1 * (i % 3)))
        col = np.array([.42, .36, .16]) * (1 - k) + np.array([.60, .60, .56]) * k
        a = .9 * (1 - .75 * k)
        if k > .5:  # fragmented
            for f in range(5):
                fx = x + rng.uniform(-L_, L_) * k; fy = y + rng.uniform(-L_, L_) * .6 * k
                cv2.circle(layer, (int(fx), int(fy)), int(3 + 2 * rng.random()), tuple(col), -1, cv2.LINE_AA)
                cv2.circle(al, (int(fx), int(fy)), int(3 + 2 * rng.random()), float(a * .7), -1, cv2.LINE_AA)
        else:
            if rod:
                cv2.ellipse(layer, (int(x), int(y)), (int(L_), int(Wd)), ang, 0, 360, tuple(col), -1, cv2.LINE_AA)
                cv2.ellipse(al, (int(x), int(y)), (int(L_), int(Wd)), ang, 0, 360, float(a), -1, cv2.LINE_AA)
                cv2.ellipse(layer, (int(x - 2), int(y - 3)), (int(L_ * .7), int(Wd * .35)), ang, 0, 360, tuple(col * 1.5), -1, cv2.LINE_AA)
            else:
                cv2.circle(layer, (int(x), int(y)), int(R_), tuple(col), -1, cv2.LINE_AA)
                cv2.circle(al, (int(x), int(y)), int(R_), float(a), -1, cv2.LINE_AA)
                cv2.circle(layer, (int(x - 3), int(y - 4)), int(R_ * .4), tuple(col * 1.5), -1, cv2.LINE_AA)
    layer = cv2.GaussianBlur(layer, (0, 0), 1.6); al = cv2.GaussianBlur(al, (0, 0), 1.6)
    return content * (1 - al[..., None]) + layer * al[..., None]

def s10_frame(t, T):
    lt = t - T['start']; dur = T['end'] - T['start']
    fr = lens_bg(t, 'x02')
    content = pathogens(t, ease(prog(lt, 1.2, dur - .8)))
    content = cv2.GaussianBlur(content, (0, 0), 1.2)
    fr = lens(fr, content, 540, 860, 450, prog(lt, 0, .5))
    fr = illus_tag(fr, 'చిత్రీకరణ', y=262, a=prog(lt, .5, .9))
    wi = 1 - prog(lt, 0, .3)
    if wi > 0: fr = fr * (1 - wi)
    return fr

# ---------------- S11–S13 · Musi release, nala, payoff (HY-A08) ----------------
NALA = None
def a08_plate():
    return hires('HY-A08', ART + 'HYD/HY-A08_1080x1920.png')

def nala_mask(img):
    global NALA
    if NALA is None or NALA[0] != img.shape:
        s = img.shape[1] / 941
        m = np.zeros(img.shape[:2], np.float32)
        poly = np.array([[244, 535], [262, 535], [300, 600], [340, 650], [405, 690], [418, 738], [330, 738], [300, 702], [265, 662], [235, 612], [222, 570]], np.float32) * s
        cv2.fillPoly(m, [poly.astype(np.int32)], 1.0)
        # only the watery pixels inside the polygon (cool/bright), not the green banks
        f = img; lum = f.mean(2); g = f[..., 1] - (f[..., 0] + f[..., 2]) / 2
        m = m * np.clip((.07 - g) * 14, 0, 1)
        NALA = (img.shape, feather(m, 3 * s))
    return NALA[1]

def s11_frame(t, T):
    img = a08_plate().copy(); s = img.shape[1] / 941
    def box(x0, y0, x1, y1): return (int(x0 * s), int(y0 * s), int(x1 * s), int(y1 * s))
    # outfall cascade + foam spreading + river current
    for (bx, vx, vy, per, strength) in [((95, 870, 345, 1040), 90, 130, .8, .95), ((150, 960, 900, 1160), 70, 20, 1.4, .85), ((0, 1100, 941, 1672), 26, 6, 2.6, .8), ((330, 540, 941, 1100), 18, 2, 3.0, .7)]:
        b = box(*bx)
        fl = flow_shift(img, b, t, vx * s, vy * s, period=per)
        hh, ww = b[3] - b[1], b[2] - b[0]
        yy = np.linspace(0, 1, hh)[:, None]; xx = np.linspace(0, 1, ww)[None, :]
        a = np.clip(np.minimum(yy, 1 - yy) * 6, 0, 1) * np.clip(np.minimum(xx, 1 - xx) * 6, 0, 1) * strength
        paste(img, fl, b, a)
    # dry-weather nala: grade murky inside its mask once the story reaches it, and keep it flowing
    km = ease(prog(t, T['nala0'], T['nala0'] + 1.2))
    nm = nala_mask(img)
    b = box(215, 540, 425, 750)
    fl = flow_shift(img, b, t, 40 * s, 55 * s, period=1.0)
    murky = fl * np.array([.62, .55, .36], np.float32) + np.array([.10, .08, .03], np.float32)
    mix = fl * (1 - km) + murky * km
    paste(img, mix, b, nm[b[1]:b[3], b[0]:b[2]])
    # camera: outfall close -> pan up to the nala -> pull back to the wide river (payoff)
    if t < T['nala0']:
        p = ease_io(prog(t, T['start'], T['nala0']))
        cx, cy, z = lerp(.24, .26, p), lerp(.58, .57, p), lerp(1.95, 2.02, p)
    elif t < T['wide0']:
        p = ease_io(prog(t, T['nala0'] - .2, T['nala0'] + 1.6))
        cx, cy, z = lerp(.26, .34, p), lerp(.57, .40, p), lerp(2.02, 2.2, p)
    else:
        p = ease_io(prog(t, T['wide0'], T['wide0'] + 4.5))
        cx, cy, z = lerp(.34, .5, p), lerp(.40, .5, p), lerp(2.2, 1.0, p)
    fr = camera(img, cx, cy, z)
    if t < T['wide0'] + 1.5:
        fr = illus_tag(fr, 'చిత్రీకరణ · అసలు నాగోల్ ప్రదేశం కాదు', y=262, a=prog(t, T['start'] + .3, T['start'] + .7) * (1 - prog(t, T['wide0'] + 1.0, T['wide0'] + 1.5)))
    if T['nala0'] + .4 < t < T['wide0']:
        ka = prog(t, T['nala0'] + .4, T['nala0'] + .8) * (1 - prog(t, T['wide0'] - .4, T['wide0']))
        c = text_card(['మురుగు కాలువ'], size=52, pad=(26, 12))
        # leader line from the card to the channel (channel centre projected through the camera)
        sx, sy = img.shape[1] / 941 * 300, img.shape[1] / 941 * 640
        zz = (W / img.shape[1]) * z; vx = min(max(cx * img.shape[1], W / zz / 2), img.shape[1] - W / zz / 2); vy = min(max(cy * img.shape[0], H / zz / 2), img.shape[0] - H / zz / 2)
        px, py = (sx - vx) * zz + W / 2, (sy - vy) * zz + H / 2
        cxp, cyp = 560, 520
        if ka > 0:
            ov = fr.copy(); cv2.line(ov, (int(cxp + 40), int(cyp + c.shape[0])), (int(px), int(py)), (0.96, .95, .92), 4, cv2.LINE_AA)
            cv2.circle(ov, (int(px), int(py)), 9, (1.0, .70, .14), -1, cv2.LINE_AA)
            fr = fr * (1 - ka) + ov * ka
        fr = over(fr, c, cxp, cyp, ka)
    wi = 1 - prog(t, T['start'], T['start'] + .3)
    if wi > 0 and globals().get('S11_FADE', False): fr = fr * (1 - wi)
    return fr

ORDER = ['S5', 'S6', 'S7', 'S8', 'S10', 'S11']
TABLE = {'S5': s5_frame, 'S6': s6_frame, 'S7': s7_frame, 'S8': s8_frame, 'S10': s10_frame, 'S11': s11_frame}
