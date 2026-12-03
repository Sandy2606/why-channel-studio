"""Animated technical cutaways (B digesters, C submerged outlet, D combined-sewer regulator, E chlorine contact) and the
A final-settling plate. The supplied SVGs are rendered once with their static flow marks removed; every flow mark, particle,
water level and spill is then drawn per frame in code. Diagram space is 1080x1050, placed at y=DY in the 1080x1920 frame."""
import numpy as np, cv2, math, re, subprocess, os
from engine import *
import scenes_mid as M
from scenes_mid import text_card, over, illus_tag

PK = '/home/claude/handoff5/pkg/'
LAY = PK + 'animation_layers/'
CACHE = '/home/claude/flush_prod/plates/diag/'; os.makedirs(CACHE, exist_ok=True)
DY = 330
BG = np.array([23, 39, 47], np.float32) / 255.
AMB = (1.0, .70, .14)

# ---------------- svg -> base layers ----------------
def _strip(s, ids=(), dashed=True, extra=()):
    for i in ids:
        s = re.sub(r'<g id="%s"[^>]*>.*?</g>' % i, '', s, flags=re.S)
        s = re.sub(r'<path id="%s"[^>]*/>' % i, '', s)
        s = re.sub(r'<rect id="%s"[^>]*/>' % i, '', s)
    if dashed: s = re.sub(r'<path [^>]*stroke-dasharray="20 20"[^>]*/>', '', s)
    for pat in extra: s = re.sub(pat, '', s)
    return s

_B = {}
def base(name, ids=(), extra=(), dashed=True, key=''):
    k = name + key
    if k not in _B:
        out = CACHE + k + '.png'
        if not os.path.exists(out):
            svg = _strip(open(LAY + name + '.svg').read(), ids, dashed, extra)
            open(CACHE + k + '.svg', 'w').write(svg)
            subprocess.run(['rsvg-convert', '-w', '1080', '-h', '1050', CACHE + k + '.svg', '-o', out], check=True)
        im = cv2.imread(out, cv2.IMREAD_UNCHANGED)
        rgb = cv2.cvtColor(im[..., :3], cv2.COLOR_BGR2RGB).astype(np.float32) / 255.; a = im[..., 3:4].astype(np.float32) / 255. if im.shape[2] == 4 else np.ones(im.shape[:2] + (1,), np.float32)
        _B[k] = rgb * a + BG * (1 - a)
    return _B[k].copy()

_C = {}
def ctx(k):
    if k not in _C:
        im = cv2.imread(LAY + f'{k}_context_native.png'); _C[k] = cv2.cvtColor(im, cv2.COLOR_BGR2RGB).astype(np.float32) / 255.
    return _C[k]

# ---------------- path tools ----------------
class Path:
    def __init__(self, pts):
        self.p = np.array(pts, np.float32); seg = np.diff(self.p, axis=0); self.l = np.hypot(seg[:, 0], seg[:, 1])
        self.cum = np.concatenate([[0], np.cumsum(self.l)]); self.L = float(self.cum[-1])
    def at(self, s):
        s = min(max(s, 0), self.L); i = min(int(np.searchsorted(self.cum, s, 'right') - 1), len(self.l) - 1)
        u = (s - self.cum[i]) / max(self.l[i], 1e-6); d = (self.p[i + 1] - self.p[i]) / max(self.l[i], 1e-6)
        return self.p[i] + u * (self.p[i + 1] - self.p[i]), d

def curve(p0, c, p1, n=12):
    return [((1 - u) ** 2 * p0[0] + 2 * (1 - u) * u * c[0] + u * u * p1[0], (1 - u) ** 2 * p0[1] + 2 * (1 - u) * u * c[1] + u * u * p1[1]) for u in np.linspace(0, 1, n)]

def march(img, P, t, speed, col, w=7, dash=20, gap=20, a=1.0, upto=None, oy=0):
    """Moving dashes along a path (the flow direction), optionally revealed only up to arc length `upto`."""
    if a <= 0: return
    lim = P.L if upto is None else min(P.L, upto); per = dash + gap; ph = (t * speed) % per
    lay = img.copy(); s = ph - per
    while s < lim:
        s0, s1 = max(0, s), min(lim, s + dash)
        if s1 > s0:
            ss = np.linspace(s0, s1, max(2, int((s1 - s0) / 4)))
            q = np.array([P.at(x)[0] for x in ss], np.int32); q[:, 1] += oy
            cv2.polylines(lay, [q], False, col, w, cv2.LINE_AA)
        s += per
    img[:] = img * (1 - a) + lay * a

def dot(fr, x, y, r, col, a):
    x, y, r = int(x), int(y), max(1, int(r))
    x0, y0, x1, y1 = max(0, x - r - 2), max(0, y - r - 2), min(fr.shape[1], x + r + 3), min(fr.shape[0], y + r + 3)
    if x1 <= x0 or y1 <= y0 or a <= 0: return
    m = np.zeros((y1 - y0, x1 - x0), np.float32); cv2.circle(m, (x - x0, y - y0), r, 1.0, -1, cv2.LINE_AA)
    m = (m * a)[..., None]; fr[y0:y1, x0:x1] = fr[y0:y1, x0:x1] * (1 - m) + np.array(col, np.float32) * m

def blob(fr, x, y, r, col, a):
    """Soft, out-of-focus patch (dispersing water) - not a bubble."""
    x, y, r = int(x), int(y), max(2, int(r)); R = 2 * r
    x0, y0, x1, y1 = max(0, x - R), max(0, y - R), min(fr.shape[1], x + R + 1), min(fr.shape[0], y + R + 1)
    if x1 <= x0 or y1 <= y0 or a <= 0: return
    yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
    m = (np.exp(-((xx - x) ** 2 + (yy - y) ** 2) / (r * r)) * a)[..., None]
    fr[y0:y1, x0:x1] = fr[y0:y1, x0:x1] * (1 - m) + np.array(col, np.float32) * m

def ov(img, rgba, x, y, a=1.0):
    h, w = rgba.shape[:2]; x, y = int(x), int(y); Hh, Ww = img.shape[:2]
    X0, Y0, X1, Y1 = max(0, x), max(0, y), min(Ww, x + w), min(Hh, y + h)
    if X1 <= X0 or Y1 <= Y0 or a <= 0: return img
    sub = rgba[Y0 - y:Y1 - y, X0 - x:X1 - x]; al = sub[..., 3:4] * a
    img[Y0:Y1, X0:X1] = img[Y0:Y1, X0:X1] * (1 - al) + sub[..., :3] * al
    return img

def card(fr, lines, x, y, k, size=40, fill=(10, 10, 10, 215), amber=False, center=False, sub=None):
    if k <= 0: return fr
    c = text_card(lines, size=size, pad=(20, 10), fill=fill, amber_first=amber, sub=sub, subsize=int(size * .7)) if sub else text_card(lines, size=size, pad=(20, 10), fill=fill, amber_first=amber)
    if center: x = x - c.shape[1] / 2
    x = min(max(24, x), W - 24 - c.shape[1])
    return over(fr, c, x, y, k)

# ---------------- page layout: context picture on top, cutaway below ----------------
def page(diagram, ctx_img, lt, kd=1.0, cy=860):
    """Context picture first (native size or smaller: never upscaled), then the cutaway full-width; crossfade between them."""
    fr = np.empty((H, W, 3), np.float32); fr[:] = BG
    if ctx_img is not None and kd < 1:
        h, w = ctx_img.shape[:2]
        sc = max(W / w, H / h); bgi = cv2.resize(ctx_img, (int(w * sc / 8) + 1, int(h * sc / 8) + 1), interpolation=cv2.INTER_AREA)
        bgi = cv2.resize(cv2.GaussianBlur(bgi, (0, 0), 3), (int(w * sc) + 1, int(h * sc) + 1))
        oy, ox = (bgi.shape[0] - H) // 2, (bgi.shape[1] - W) // 2
        bgi = bgi[oy:oy + H, ox:ox + W] * .38 + BG * .25
        fr[:] = fr * kd + bgi * (1 - kd); z = min(1.0, 1000 / w) * lerp(.95, 1.0, min(lt, 2.5) / 2.5)
        im = cv2.resize(ctx_img, (int(w * z), int(h * z)), interpolation=cv2.INTER_AREA)
        ch, cw = im.shape[:2]; x0, y0 = (W - cw) // 2, int(cy - ch / 2)
        reg = fr[y0:y0 + ch, x0:x0 + cw]; reg[:] = reg * kd + im * (1 - kd)
    if kd > 0:
        reg = fr[DY:DY + 1050]; reg[:] = reg * (1 - kd) + diagram * kd
    return fr

# ================= E · chlorine contact (both films) =================
CP = Path([(118, 216), (868, 216), (868, 370), (205, 370), (205, 508), (868, 508), (868, 645), (205, 645), (205, 790), (970, 790)])
_rng = np.random.default_rng(4)
GERMS = [(_rng.uniform(0, 1), _rng.uniform(-38, 38), _rng.uniform(0, 1), _rng.uniform(.9, 1.3)) for _ in range(70)]
def chlorine(t, T, lang='en', second=False, labels=None):
    """T: start, dose (first dose on), dose2 (NYC neutralisation), end."""
    lt = t - T['start']
    d = base('E_chlorine_contact', ids=('contact_path',) + (() if second else ('dose_two',)), dashed=False, key='_nyc' if second else '_hyd')
    march(d, CP, t, 70, (.74, .88, .88), w=5, dash=22, gap=20, a=.55)
    sp = 120; ds = 0
    dose_on = t >= T['dose']
    # chlorine drops + a faint mixing plume that travels with the water
    if dose_on:
        for j in range(4):
            u = ((t * 1.4 + j / 4) % 1); dot(d, 200, 221 + u * 26, 6 * (1 - u) + 2, (.90, .76, .52), 1 - u)
        reach = (t - T['dose']) * sp
        for j in range(26):
            s = (j / 26) * min(reach, CP.L)
            (x, y), dv = CP.at(s); nx, ny = -dv[1], dv[0]; off = 26 * math.sin(j * 2.3 + t)
            blob(d, x + nx * off, y + ny * off, 16, (.86, .80, .55), .10)
    for (u, n, kq, sz) in GERMS:
        s = (u * CP.L + lt * sp) % CP.L
        (x, y), dv = CP.at(s); nx, ny = -dv[1], dv[0]
        x += nx * n; y += ny * n
        a = 1.0
        if dose_on and kq < .78:                                       # ~78% inactivated, the rest survive: reduced, not sterile
            ks = 140 + kq / .78 * (CP.L * .55)
            reached = (t - T['dose']) * sp > s
            if reached and s > ks: a = 1 - prog(s, ks, ks + 120)
        if a <= 0: continue
        if a >= .99: cv2.ellipse(d, (int(x), int(y)), (int(7 * sz), int(4 * sz)), (s * 3) % 180, 0, 360, (.55, .78, .32), -1, cv2.LINE_AA)
        else: dot(d, x, y, 5 * sz * a + 1, (.50, .60, .48), a)
    if second and t >= T['dose2']:
        for j in range(4):
            u = ((t * 1.4 + j / 4) % 1); dot(d, 877, 800 - u * 18, 6 * (1 - u) + 2, (.70, .84, .95), 1 - u)
    fr = page(d, ctx('E'), lt, kd=ease(prog(lt, T.get('ctx', 1.0), T.get('ctx', 1.0) + .35)))
    L = labels or {}
    if 'dose' in L: fr = card(fr, [L['dose']], 270, DY + 30, ease(prog(t, T['dose'], T['dose'] + .4)), size=38, amber=True)
    if 'germs' in L: fr = card(fr, [L['germs']], 80, DY + 900, ease(prog(t, T['dose'] + 1.2, T['dose'] + 1.6)), size=36, center=True)
    if second and 'dose2' in L: fr = card(fr, [L['dose2']], 80, DY + 975, ease(prog(t, T['dose2'], T['dose2'] + .4)), size=34)
    return illus_tag(fr, L.get('tag', 'Illustration'), y=262, a=1.0)

# ================= B · digesters and biogas (NYC) =================
B_IN = Path([(85, 490), (306, 490)]); B_GAS = Path([(540, 160), (540, 89), (903, 89), (903, 195)])
B_OUT = Path([(905, 429), (905, 485), (1010, 485)]); B_SOL = Path([(540, 810), (540, 884), (914, 884)])
def _inside(x, y):
    # approximate inner shell: half-width as a function of y
    hw = np.interp(y, [177, 269, 420, 625, 728, 794], [112, 183, 215, 230, 150, 0])
    return abs(x - 540) < hw - 18
_br = np.random.default_rng(7)
BUB = [(_br.uniform(330, 750), _br.uniform(0, 1), _br.uniform(55, 110), _br.uniform(4, 11)) for _ in range(70)]
ORG = [(_br.uniform(340, 740), _br.uniform(420, 770), _br.uniform(0, 1)) for _ in range(90)]
def digester(t, T, labels):
    """T: start, diag (cut to cutaway), gas (gas route), grid (purified out), solids (digestate), end."""
    lt = t - T['start']
    if t < T['diag']:   # context: the eggs, purposeful inset (no extreme zoom)
        fr = page(None, ctx('B'), lt, kd=0)
        fr = card(fr, [labels['eggs']], 540, 1130, ease(prog(lt, .3, .7)), size=44, center=True, amber=True)
        return illus_tag(fr, labels['tag'], y=262, a=1.0)
    d = base('B_digesters_gas', ids=('gas_bubbles',))
    lt2 = t - T['diag']
    march(d, B_IN, t, 60, (.86, .70, .48), upto=B_IN.L * ease(prog(lt2, 0, .8)))
    for (x, y, k) in ORG:  # organic matter breaking down over the shot
        r = 5 * (1 - .7 * ease(prog(t, T['diag'] + .5 + 2 * k, T['diag'] + 3 + 2 * k)))
        if _inside(x, y): dot(d, x + 3 * math.sin(t + k * 9), y, r, (.30, .20, .11), .8)
    kb = ease(prog(lt2, .5, 1.3))
    for (x, ph, v, r) in BUB:
        y = 785 - ((lt2 * v + ph * 400) % 400)
        if y > 392 and _inside(x, y): dot(d, x + 4 * math.sin(y * .05 + ph * 6), y, r * (.6 + .4 * (785 - y) / 400), (.89, .75, .55), .85 * kb)
    if t >= T['gas']:   # gas collects in the dome, leaves through the top pipe
        for j in range(16):
            u = ((t - T['gas']) * .6 + j / 16) % 1
            x = lerp(400 + (j * 41) % 280, 540, u); y = lerp(380, 180, u)
            dot(d, x, y, 5, (.95, .82, .58), .7 * math.sin(math.pi * u))
        march(d, B_GAS, t, 90, (.95, .80, .52), upto=B_GAS.L * ease(prog(t, T['gas'], T['gas'] + 1.0)))
    if t >= T['grid']: march(d, B_OUT, t, 90, (.75, .92, 1.0), upto=B_OUT.L * ease(prog(t, T['grid'], T['grid'] + .6)))
    if t >= T['solids']: march(d, B_SOL, t, 55, (.86, .70, .48), upto=B_SOL.L * ease(prog(t, T['solids'], T['solids'] + .9)))
    fr = page(d, ctx('B'), lt, kd=ease(prog(lt2, 0, .35)))
    y0 = DY
    fr = card(fr, [labels['in']], 40, y0 + 400, ease(prog(lt2, .2, .6)), size=34)
    fr = card(fr, [labels['bio']], 540, y0 + 640, ease(prog(lt2, .9, 1.3)), size=34, center=True)
    if t >= T['gas']: fr = card(fr, [labels['gas']], 640, y0 + 12, ease(prog(t, T['gas'] + .3, T['gas'] + .7)), size=34)
    if t >= T['grid']: fr = card(fr, labels['grid'].split('|'), 1060, y0 + 530, ease(prog(t, T['grid'] + .2, T['grid'] + .6)), size=34, amber=True)
    if t >= T['solids']: fr = card(fr, [labels['solids']], 600, y0 + 940, ease(prog(t, T['solids'] + .2, T['solids'] + .6)), size=34)
    return illus_tag(fr, labels['tag'], y=262, a=1.0)

# ================= C · submerged outlet (NYC) =================
C_MAIN = Path([(0, 909), (1000, 909)]); C_RISE = [Path([(x, 909), (x, 690)]) for x in (230, 540, 850)]
_cr = np.random.default_rng(11)
PUFF = [(_cr.integers(0, 3), _cr.choice([-1, 1]), _cr.uniform(0, 1), _cr.uniform(.8, 1.2)) for _ in range(90)]
def outlet(t, T, labels):
    """T: start, flow, card (not drinking water), end."""
    lt = t - T['start']
    d = base('C_East_River_submerged_discharge', ids=('water_jets',))
    # gentle surface movement only (no plumes, no waterfall)
    for k in range(3):
        y = 48 + 6 * math.sin(t * 1.1 + k)
    kf = ease(prog(t, T['flow'], T['flow'] + .8))
    march(d, C_MAIN, t, 110, (.70, .87, .90), upto=C_MAIN.L * kf)
    for i, P in enumerate(C_RISE):
        march(d, P, t, 90, (.70, .87, .90), upto=P.L * ease(prog(t, T['flow'] + .5 + .25 * i, T['flow'] + 1.0 + .25 * i)))
    ko = ease(prog(t, T['flow'] + 1.2, T['flow'] + 1.8))
    if ko > 0:
        for (h, side, ph, sp) in PUFF:  # treated water leaves the heads sideways and disperses into the river
            u = ((t - T['flow']) * .35 * sp + ph) % 1
            hx = (230, 540, 850)[h] + side * 70
            x = hx + side * (20 + 190 * u); y = 690 - 70 * u ** 1.6 - 10 * math.sin(ph * 9)
            blob(d, x, y, 8 + 30 * u, (.66, .84, .86), .34 * ko * (1 - u) ** 1.2)
    fr = page(d, ctx('C'), lt, kd=ease(prog(lt, T.get('ctx', 1.0), T.get('ctx', 1.0) + .35)))
    fr = card(fr, [labels['out']], 540, DY + 470, ease(prog(t, T['flow'] + 1.3, T['flow'] + 1.7)), size=36, center=True)
    fr = card(fr, [labels['pipe']], 540, DY + 975, ease(prog(t, T['flow'] + .3, T['flow'] + .7)), size=32, center=True)
    if 'card' in T:
        kc = ease(prog(t, T['card'], T['card'] + .35))
        fr = card(fr, [labels['card']], 540, DY + 180, kc, size=58, center=True, amber=True, fill=(10, 10, 10, 230))
    return illus_tag(fr, labels['tag'], y=262, a=1.0)

def skyline(t, T, labels):
    """Brief closing callback on the skyline context at native size (no extreme zoom)."""
    lt = t - T['start']; fr = page(None, ctx('C'), lt, kd=0, cy=900)
    return illus_tag(fr, labels['tag'], y=262, a=1.0)

# ================= D · combined sewer regulator (NYC) =================
D_IN = Path([(205, 70), (205, 355), (352, 355)]); D_DIV = Path([(475, 750), (475, 885), (45, 885)])
D_SPILL = Path([(575, 431), (655, 431), (655, 478)] + curve((655, 478), (660, 525), (710, 558))[1:] + [(1015, 558)])
_DW = None
def _weir():
    global _DW
    if _DW is None: _DW = base('D_combined_sewer_overflow', ids=('storm_spill', 'rain'), key='_full')[468:742, 606:638].copy()
    return _DW
def regulator(t, T, labels):
    """T: start, normal (dry weather), rain (storm starts), spill (level over the weir), end."""
    lt = t - T['start']
    d = base('D_combined_sewer_overflow', ids=('storm_spill', 'rain'),
             extra=(r'<path d="M354 435H726V739H354Z"[^>]*/>', r'<path d="M354 435Q[^"]*"[^>]*/>'), key='_dry')
    raining = ease(prog(t, T['rain'], T['rain'] + .6))
    level = lerp(600, 438, ease_io(prog(t, T['rain'] + .4, T['spill'])))
    # sewage in the chamber (level animated); drawn under the weir
    yy = np.arange(269, 739)
    wave = 5 * np.sin(np.arange(354, 726) * .05 + t * 3)
    reg = d[269:739, 354:726]
    top = (level + wave)[None, :]; ys = yy[:, None]
    m = np.clip(ys - top, 0, 1)[..., None]
    col = np.array([.52, .38, .23], np.float32) * (1 - .25 * ((ys - level) / 300).clip(0, 1))[..., None] + 0 * m
    reg[:] = reg * (1 - m * .95) + col * m * .95
    d[468:742, 606:638] = _weir()
    surf = np.stack([np.arange(354, 726), (level + wave)], 1).astype(np.int32)
    cv2.polylines(d, [surf], False, (.84, .69, .55), 4, cv2.LINE_AA)
    march(d, D_IN, t, 80 + 80 * raining, (.89, .75, .55))
    march(d, D_DIV, t, 80, (.89, .75, .55))
    ks = ease(prog(t, T['spill'] - .2, T['spill'] + .4))
    if ks > 0:
        q = np.array([D_SPILL.at(s)[0] for s in np.linspace(0, D_SPILL.L, 80)], np.int32)
        lay = d.copy(); cv2.polylines(lay, [q], False, (.66, .51, .35), 28, cv2.LINE_AA); d[:] = d * (1 - ks) + lay * ks
        march(d, D_SPILL, t, 120, (.86, .75, .63), w=5, dash=13, gap=16, a=ks)
    if raining > 0:
        for j in range(40):
            x = (j * 97 + 30) % 1080; u = ((t * 2.2 + j * .37) % 1)
            y0 = -10 + u * 90
            cv2.line(d, (int(x), int(y0)), (int(x - 10), int(y0 + 30)), (.71, .80, .85), 3, cv2.LINE_AA) if u < .9 else None
    kd = ease(prog(lt, T.get('ctx', 1.0), T.get('ctx', 1.0) + .35))
    fr = page(d, ctx('D'), lt, kd=kd)
    if raining > 0:  # rain over the street context too
        for j in range(70):
            x = 140 + (j * 61) % 800; u = ((t * 2.6 + j * .29) % 1); y = 790 + u * 130
            if kd < 1: cv2.line(fr, (int(x), int(y)), (int(x - 6), int(y + 22)), (.80, .86, .90), 2, cv2.LINE_AA)
    fr = card(fr, [labels['treat']], 40, DY + 960, ease(prog(lt, .6, 1.0)), size=34)
    fr = card(fr, [labels['spill']], 1040, DY + 610, ks, size=34, amber=True)
    return illus_tag(fr, labels['tag'], y=262, a=1.0)

# ================= A · final settling (NYC) =================
A_NAT = None; A_TILE = None; AS = 1.0
FB = (1033, 1162, 130, 862)   # flights band (native y0,y1,x0,x1)
def a_plate():
    global A_NAT, A_TILE, AS
    if A_NAT is None:
        x4 = '/home/claude/flush_prod/plates/NY-A07_x4.png'
        if os.path.exists(x4):
            im = cv2.imread(x4); im = cv2.resize(im, (2160, round(1672 * 2160 / 941)), interpolation=cv2.INTER_AREA)
        else: im = cv2.imread(PK + 'new_art/A_NY-A07_settling_native.png')
        A_NAT = cv2.cvtColor(im, cv2.COLOR_BGR2RGB).astype(np.float32) / 255.; AS = A_NAT.shape[1] / 941
        y0, y1, x0, x1 = [int(v * AS) for v in FB]; A_TILE = A_NAT[y0:y1, int(330 * AS):int(498 * AS)].copy()
    return A_NAT

def settling(t, T, labels):
    """T: start, tilt (move down to the floor), ret (return sludge), exc (excess sludge), end."""
    img = a_plate().copy(); lt = t - T['start']; S = AS
    sb = lambda b: tuple(int(v * S) for v in b)
    for (bx, vx, vy, per, st) in [((815, 430, 941, 720), 0, 110, .8, .9), ((40, 470, 800, 715), 18, 0, 3.0, .6)]:
        bx = sb(bx); fl = flow_shift(img, bx, t, vx * S, vy * S, period=per); hh, ww = bx[3] - bx[1], bx[2] - bx[0]
        yy = np.linspace(0, 1, hh)[:, None]; xx = np.linspace(0, 1, ww)[None, :]
        paste(img, fl, bx, np.clip(np.minimum(yy, 1 - yy) * 6, 0, 1) * np.clip(np.minimum(xx, 1 - xx) * 6, 0, 1) * st)
    y0, y1, x0, x1 = [int(v * S) for v in FB]; tw = A_TILE.shape[1]; off = (t * 34 * S) % tw
    n = (x1 - x0) // tw + 3; strip = np.concatenate([A_TILE] * n, 1)
    s0 = int(off); band = strip[:, s0:s0 + (x1 - x0)]
    xx = np.linspace(0, 1, x1 - x0)[None, :]; yy = np.linspace(0, 1, y1 - y0)[:, None]
    a = np.clip(np.minimum(xx, 1 - xx) * 9, 0, 1) * np.clip(np.minimum(yy, 1 - yy) * 14, 0, 1)
    img[y0:y1, x0:x1] = img[y0:y1, x0:x1] * (1 - a[..., None]) + band * a[..., None]
    for i, (sp, fx, fy) in enumerate(M.flocs()[:26]):
        sc = .45 * S
        sm = cv2.resize(sp, (max(4, int(sp.shape[1] * sc)), max(4, int(sp.shape[0] * sc))))
        x = (60 + (i * 89) % 720) * S; yA = 760 + (i * 47) % 160
        yv = yA + ((lt * (14 + i % 5 * 3) + i * 31) % 260)
        al = .8 * math.sin(math.pi * ((yv - yA) / 260))
        img = ov(img, sm, x, yv * S, max(0, al))
    q = ease_io(prog(t, T['tilt'], T['tilt'] + 2.2))
    fr = camera(img, .5, lerp(.36, .66, q), lerp(1.12, 1.18, q))
    fr = illus_tag(fr, labels['tag'], y=262, a=1.0)
    kr = ease(prog(t, T['ret'], T['ret'] + .4)); ke = ease(prog(t, T['exc'], T['exc'] + .4))
    if kr > 0 or ke > 0:
        fr = sludge_insert(fr, t, kr, ke, labels)
    return fr

def sludge_insert(fr, t, kr, ke, labels):
    """Labelled schematic: settled sludge leaves the hopper; part returns to aeration, the excess goes on to digestion."""
    from PIL import Image, ImageDraw
    w, h = 900, 330; im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 26, fill=(10, 10, 10, 222))
    f = M.font(34)
    d.rounded_rectangle([30, 120, 250, 210], 16, outline=(200, 160, 100, 255), width=4); d.text((52, 145), labels['settled'], font=f, fill=(244, 241, 234, 255))
    def arrow(pts, col, k):
        if k <= 0: return
        n = len(pts); d.line(pts, fill=col + (int(255 * k),), width=8)
        (xa, ya), (xb, yb) = pts[-2], pts[-1]; ang = math.atan2(yb - ya, xb - xa)
        d.polygon([(xb, yb), (xb - 22 * math.cos(ang - .45), yb - 22 * math.sin(ang - .45)), (xb - 22 * math.cos(ang + .45), yb - 22 * math.sin(ang + .45))], fill=col + (int(255 * k),))
    arrow([(250, 150), (380, 70), (520, 70)], (255, 178, 36), kr)
    if kr > 0: d.text((535, 48), labels['ret'], font=f, fill=(255, 205, 120, int(255 * kr)))
    arrow([(250, 185), (380, 260), (520, 260)], (190, 140, 90), ke)
    if ke > 0: d.text((535, 238), labels['exc'], font=f, fill=(244, 241, 234, int(255 * ke)))
    arr = np.asarray(im).astype(np.float32) / 255.
    return over(fr, arr, (W - w) / 2, 1010, max(kr, ke))
