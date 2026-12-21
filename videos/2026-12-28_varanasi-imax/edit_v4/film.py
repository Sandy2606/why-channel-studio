# Varanasi IMAX Short, v4: real-footage edit (scene_sheet_v4.md).
# usage: python3 film.py te|en [still t1 t2 ...]
import os, sys, csv, json, re, difflib, subprocess, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

LG = sys.argv[1] if len(sys.argv) > 1 else 'te'; TE = LG == 'te'
STILL = [float(x) for x in sys.argv[3:]] if len(sys.argv) > 2 and sys.argv[2] == 'still' else []
W, H, FPS = 1080, 1920, 24
HERE = os.path.dirname(os.path.abspath(__file__)) + '/'; V = HERE + '../'; R = V + '../../'
A = os.environ.get('ASSETS', '/home/claude/assets_in/raw/'); CAPD = '/home/claude/v4/caps/'; TMP = '/tmp/v4/'
os.makedirs(TMP, exist_ok=True)
T_ = lambda en, te: te if TE else en
ease = lambda u: (lambda x: x * x * x * (x * (6 * x - 15) + 10))(min(1, max(0, u)))

# ---------- script and timing
S, E = {}, {}
for r in csv.DictReader(open(V + 'voice/line_times.csv')):
    n = int(r['line']); S[n] = float(r[f'{LG}_start']); E[n] = float(r[f'{LG}_end'])
L = {int(a): b.strip() for a, b in (l.rstrip('\n').split('\t', 1) for l in open(V + f'script_{LG}_v3.txt') if l.strip())}
END = E[31] + 0.7
VOMP3 = V + f'voice/vo_{LG}.mp3'; VOWAV = TMP + f'vo_{LG}.wav'
if not os.path.exists(VOWAV): subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', VOMP3, '-ac', '1', '-ar', '16000', VOWAV], check=True)
nm = lambda w: re.sub(r'[^\w]', '', w.lower())

def _voiced():
    import scipy.io.wavfile as wf
    sr, a = wf.read(VOWAV); a = a.astype(np.float32) / 32768; hop = sr // 100; n = len(a) // hop
    db = 20 * np.log10(np.sqrt(np.mean(a[:n * hop].reshape(n, hop) ** 2, 1)) + 1e-9)
    return db > np.median(db) - 18
VOI = _voiced()

if TE:
    _el = [(x['start'], x['end'], x['text']) for x in json.load(open(V + 'voice/words_te_part1_el.json')) if x.get('type') == 'word' and not x['text'].startswith('[')]
else:
    _el = [(s, e, w) for w, s, e in json.load(open(V + 'voice/words_en.json'))]
WT = {}   # line -> [(start, end, word)] for every script word
for n in L:
    dw = L[n].split(); st = [None] * len(dw); en = [None] * len(dw)
    src = [x for x in _el if S[n] - .08 <= x[0] < E[n] + .05] if (not TE or n <= 16) else []
    if src:
        for b in difflib.SequenceMatcher(None, [nm(q) for q in dw], [nm(x[2]) for x in src], autojunk=False).get_matching_blocks():
            for j in range(b.size): st[b.a + j], en[b.a + j] = src[b.b + j][0], src[b.b + j][1]
    if any(v is None for v in st):   # no alignment: spread words over the voiced frames of the line
        fr = np.where(VOI[int(S[n] * 100):int(E[n] * 100)])[0] / 100 + S[n]
        if len(fr) < 2: fr = np.array([S[n], E[n]])
        Lw = np.array([max(2, len(w)) for w in dw], float); c = np.concatenate([[0], np.cumsum(Lw) / Lw.sum()])
        for j in range(len(dw)):
            if st[j] is None: st[j] = float(fr[min(len(fr) - 1, int(c[j] * (len(fr) - 1)))]); en[j] = float(fr[min(len(fr) - 1, int(c[j + 1] * (len(fr) - 1)))])
    WT[n] = [(st[j], max(en[j], st[j] + .1), dw[j]) for j in range(len(dw))]
def wd(n, key, k=0):
    """start time of the k-th word of line n that contains key"""
    m = [s for s, e, w in WT[n] if key in w]
    return m[min(k, len(m) - 1)] if m else S[n]

# ---------- picture sources
class Clip:
    """sequential frame reader: source seconds ss.. at 24 fps, scaled to (w,h) after an optional crop"""
    def __init__(s, path, ss, w, h, crop=None, speed=1.0):
        vf = (f'crop={crop},' if crop else '') + (f'setpts=PTS/{speed},' if speed != 1 else '') + f'fps={FPS},scale={w}:{h}:flags=area'
        s.w, s.h = w, h; s.p = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', f'{ss:.3f}', '-i', path, '-an', '-vf', vf, '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], stdout=subprocess.PIPE)
        s.n = -1; s.last = np.zeros((h, w, 3), np.uint8)
    def at(s, k):
        while s.n < k:
            b = s.p.stdout.read(s.w * s.h * 3)
            if len(b) < s.w * s.h * 3: break
            s.last = np.frombuffer(b, np.uint8).reshape(s.h, s.w, 3); s.n += 1
        return s.last
    def close(s):
        try: s.p.kill()
        except Exception: pass

TR = A + '01-varanasi-imax-1.43-trailer-1080p.mp4'; EVA = A + '02a-hyderabad-globetrotter-led-screen-crowd-SILENT-480p.mp4'
BAH = A + '03-baahubali-shivalingam-scene-hindi-720p.mp4'; RRR = A + '04-rrr-interval-animals-scene.mp4'
SIN = A + '05-sinners-imax-trailer2.mp4'; DUN = A + '06-dune-part-three-final-trailer.mp4'; PO = A + '07-varanasi-posters-rajamouli/'
FMT = {  # name -> (path-crop, display size)
    'tr': ('1544:1080:0:0', (1080, 755)), 'bah': ('1280:544:0:88', (1080, 459)), 'rrr': ('1920:940:0:90', (1080, 529)),
    'sin': ('1920:696:0:192', (1080, 392)), 'dun': ('1920:872:0:104', (1080, 490)), 'ev': ('854:480:0:0', (854, 480))}
SRC = {'tr': TR, 'bah': BAH, 'rrr': RRR, 'sin': SIN, 'dun': DUN, 'ev': EVA}
CY = 770   # centre of the picture on the phone canvas; captions sit at y=1446 below it

def surround():
    y = np.linspace(0, 1, H)[:, None]; x = np.linspace(-1, 1, W)[None, :]
    g = 15 + 9 * np.exp(-((y - .40) ** 2) / .08) * np.exp(-(x ** 2) / 1.2)
    return np.repeat(np.clip(g, 0, 255)[:, :, None], 3, 2).astype(np.uint8) + np.array([1, 0, 0], np.uint8)
BG = surround()

def photo(path, cover=True):
    im = cv2.imread(path); h, w = im.shape[:2]; s = max(W / w, H / h) if cover else min(W / w, H / h)
    return cv2.resize(im, (round(w * s), round(h * s)), interpolation=cv2.INTER_AREA)
_ph = {}
def still(name, path, u, z0=1.0, z1=1.05, fy=.42, dim=0.0, blur=0):
    """full-bleed still with a slow push (never beyond the source's native size)"""
    if name not in _ph: _ph[name] = photo(path)
    im = _ph[name]; z = z0 + (z1 - z0) * ease(u); h, w = im.shape[:2]
    M = np.float32([[z, 0, W / 2 - z * w / 2], [0, z, H * fy - z * h * fy]]); out = cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    if blur: out = cv2.GaussianBlur(cv2.resize(out, (W // 4, H // 4), interpolation=cv2.INTER_AREA), (0, 0), blur); out = cv2.resize(out, (W, H))
    if dim: out = cv2.convertScaleAbs(out, alpha=1 - dim)
    return out

def put(cv, pic, cy=CY, x0=None, a=1.0):
    h, w = pic.shape[:2]; y0 = int(round(cy - h / 2)); x0 = (W - w) // 2 if x0 is None else x0
    if a >= 1: cv[y0:y0 + h, x0:x0 + w] = pic
    else: cv[y0:y0 + h, x0:x0 + w] = cv2.addWeighted(pic, a, cv[y0:y0 + h, x0:x0 + w], 1 - a, 0)
    return y0

def matte(pic, ratio):
    """centre crop of a picture to width/ratio rows (the IMAX expansion is centred)"""
    h = pic.shape[0]; hv = min(h, int(round(pic.shape[1] / ratio))); y0 = (h - hv) // 2
    return pic[y0:y0 + hv]

AMB = (0, 178, 255)   # BGR amber
def guides(cv, ratio, a=1.0, cy=CY, col=AMB):
    hv = int(round(W / ratio)); y0 = int(cy - hv / 2)
    ov = cv.copy(); cv2.line(ov, (0, y0), (W, y0), col, 3, cv2.LINE_AA); cv2.line(ov, (0, y0 + hv), (W, y0 + hv), col, 3, cv2.LINE_AA)
    return cv2.addWeighted(ov, a, cv, 1 - a, 0)

# ---------- cards drawn with PIL
FD = TMP + 'fonts/'; os.makedirs(FD, exist_ok=True)
subprocess.run(f"find {R}pipeline -name '*.ttf' -exec cp -n {{}} {FD} \\; ; cp -n /usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf {FD}", shell=True)
F_TE = FD + 'WhyTeluguBlack.ttf'; F_EN = FD + 'ArchivoBlack-Regular.ttf'; F_Q = FD + 'Lora-Variable.ttf'; F_M = FD + 'SpaceMono-Bold.ttf'
def font(p, px):
    f = ImageFont.truetype(p, px)
    if p == F_Q:
        try: f.set_variation_by_axes([600])
        except Exception: pass
    return f
def wrap(dr, text, f, maxw):
    lines, cur = [], ''
    for w in text.split():
        t = (cur + ' ' + w).strip()
        if dr.textlength(t, font=f) > maxw and cur: lines.append(cur); cur = w
        else: cur = t
    return lines + [cur]
def quote_card(text, who, hl=()):
    f = font(F_Q, 64); fs = font(F_M, 26); im = Image.new('RGBA', (960, 760), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    lines = wrap(d, text, f, 830); hh = 78 * len(lines) + 200
    d.rounded_rectangle((0, 0, 960, hh), 26, fill=(244, 238, 226, 245)); d.text((60, 22), '“', font=font(F_Q, 120), fill=(30, 140, 220, 255))
    y = 120
    for ln in lines:
        x = 70
        for w in ln.split():
            c = (230, 140, 0) if nm(w) in hl else (20, 19, 18)
            d.text((x, y), w, font=f, fill=c + (255,)); x += d.textlength(w + ' ', font=f)
        y += 78
    d.text((70, y + 18), who, font=fs, fill=(95, 90, 84, 255))
    a = np.array(im.crop((0, 0, 960, hh))); return cv2.cvtColor(a, cv2.COLOR_RGBA2BGRA)
def over(cv, rgba, x0, y0, a=1.0):
    h, w = rgba.shape[:2]; al = rgba[:, :, 3:4].astype(np.float32) / 255 * a
    roi = cv[y0:y0 + h, x0:x0 + w].astype(np.float32); cv[y0:y0 + h, x0:x0 + w] = (roi * (1 - al) + rgba[:, :, :3] * al).astype(np.uint8)
def big_text(text, px, col=(255, 255, 255), fnt=None):
    f = font(fnt or F_EN, px); d0 = ImageDraw.Draw(Image.new('L', (1, 1))); bb = d0.textbbox((0, 0), text, font=f, stroke_width=8)
    im = Image.new('RGBA', (bb[2] - bb[0] + 20, bb[3] - bb[1] + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((10 - bb[0], 10 - bb[1]), text, font=f, fill=col[::-1] + (255,), stroke_width=8, stroke_fill=(10, 10, 12, 255))
    return cv2.cvtColor(np.array(im), cv2.COLOR_RGBA2BGRA)
_bt = {}
def btext(cv, text, px, cx, cy, a=1.0, col=(255, 255, 255), fnt=None):
    k = (text, px, col, fnt)
    if k not in _bt: _bt[k] = big_text(text, px, col, fnt)
    im = _bt[k]; h, w = im.shape[:2]; over(cv, im, int(cx - w / 2), int(cy - h / 2), a)

WRAP = cv2.imread(CAPD + 'thewrap_header_1000x462.png')
Q1 = quote_card("You can seamlessly blend between the shots.", 'IMAX TEAM (PER RAJAMOULI) · THEWRAP, FEB 6 2026')
Q2 = quote_card("Why should we make it unnoticeable? Let’s make it noticeable.", 'S.S. RAJAMOULI · THEWRAP, FEB 6 2026', hl=('noticeable',))

# ---------- shots
SH = []   # (name, t0, t1, fn(cv, t, u, k))
def shot(name, t0, t1, fn): SH.append((name, t0, t1, fn))
_clips = {}
def clipf(key, fmt, ss, speed=1.0, ratio=None, guide=None, cy=CY):
    """a moving picture from a source; ratio(t) gives the matte (None: native)"""
    path = SRC[fmt]; crop, (w, h) = FMT[fmt]
    def f(cv, t, u, k):
        if key not in _clips: _clips[key] = Clip(path, ss, w, h, crop, speed)
        pic = _clips[key].at(k)
        r = ratio(t) if ratio else None
        put(cv, matte(pic, r) if r else pic, cy)
        if guide: guide(cv, t)
    return f
def stillf(name, path, z0=1.0, z1=1.05, fy=.42):
    def f(cv, t, u, k): cv[:] = still(name, path, u, z0, z1, fy)
    return f
def frame_from(path, sec, crop, size):
    p = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{sec:.3f}', '-i', path, '-frames:v', '1', '-vf', f'crop={crop},scale={size[0]}:{size[1]}:flags=area', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], capture_output=True)
    return np.frombuffer(p.stdout, np.uint8).reshape(size[1], size[0], 3)

ratio_open = lambda t0, d=.7, a=2.39, b=1.43: (lambda t: 1 / (1 / a + (1 / b - 1 / a) * ease((t - t0) / d)))

# Hook: lines 1-4
r1 = wd(1, 'రాజమౌళి') if TE else wd(1, 'Rajamouli')
shot('rudhra', 0, r1 - .05, stillf('rudhra', PO + '07a-rudhra-poster.jpg', 1.0, 1.06, .38))
def f_raj(cv, t, u, k):
    cv[:] = still('raj', PO + '07e-ss-rajamouli-photo-cc0.jpg', (t - r1) / 8, 1.0, 1.08, .30)
    if t >= S[2] - .05:   # article card slides up over the photo, then quote cards
        tt = t - (S[2] - .05)
        if t < S[3] - .05:
            cv[:] = cv2.convertScaleAbs(cv, alpha=1 - .45 * ease(tt / .4)); y = int(1060 + 60 * (1 - ease(tt / .45)))
            put(cv, WRAP, y, a=ease(tt / .3))
        else:
            cv[:] = cv2.convertScaleAbs(cv, alpha=.55); q = Q1 if t < S[4] - .05 else Q2; t0 = S[3] if q is Q1 else S[4]
            over(cv, q, (W - q.shape[1]) // 2, int(890 + 40 * (1 - ease((t - t0) / .4))), ease((t - t0 + .05) / .3))
shot('rajamouli', r1 - .05, S[5] - .05, f_raj)

# Demo: lines 5-13 (pending the owner's demo shot): slate
def f_slate(cv, t, u, k):
    btext(cv, 'DEMO SHOT', 90, W / 2, CY - 60, col=(200, 200, 200)); btext(cv, 'pending (lines 5-13)', 44, W / 2, CY + 50, col=(140, 140, 140), fnt=F_M)
shot('demo', S[5] - .05, S[14] - .05, f_slate)

# Explain: lines 14-20 on the real 1.43 trailer frame (Africa, 1:06)
AF = frame_from(TR, 66.0, FMT['tr'][0], FMT['tr'][1])
k190 = wd(15, 'వన్', 0) if TE else wd(15, '1.90'); k143 = wd(15, 'వన్', 1) if TE else wd(15, '1.43'); k239 = wd(15, 'టూ') if TE else wd(15, '2.39')
def f_ratio(cv, t, u, k):
    if t < k239: r = 1.43
    elif t < k190: r = 2.39
    elif t < k143: r = 1 / (1 / 2.39 + (1 / 1.90 - 1 / 2.39) * ease((t - k190) / .6))
    else: r = 1 / (1 / 1.90 + (1 / 1.43 - 1 / 1.90) * ease((t - k143) / .6))
    if t < k239: r = 1.43
    pic = matte(AF, r); y0 = put(cv, pic)
    if t < S[15]:   # width and height arrows
        a = ease((t - S[14]) / .5); ov = cv.copy(); top = CY - 755 // 2
        cv2.arrowedLine(ov, (W // 2, top + 40), (40, top + 40), AMB, 6, cv2.LINE_AA, tipLength=.04); cv2.arrowedLine(ov, (W // 2, top + 40), (W - 40, top + 40), AMB, 6, cv2.LINE_AA, tipLength=.04)
        cv2.arrowedLine(ov, (60, CY), (60, top + 90), AMB, 6, cv2.LINE_AA, tipLength=.06); cv2.arrowedLine(ov, (60, CY), (60, top + 715), AMB, 6, cv2.LINE_AA, tipLength=.06)
        cv[:] = cv2.addWeighted(ov, a, cv, 1 - a, 0)
        btext(cv, T_('WIDTH', 'వెడల్పు'), 56, W / 2, top - 50, a, fnt=None if not TE else F_TE); btext(cv, T_('HEIGHT', 'ఎత్తు'), 56, 170, CY, a, fnt=None if not TE else F_TE)
    elif t < S[16]:
        lab = '2.39' if t < k190 else ('1.90' if t < k143 else '1.43'); btext(cv, lab, 150, W / 2, y0 - 120, col=(255, 255, 255))
    else:
        btext(cv, '+67%', 170, W / 2, CY - 755 // 2 - 120, ease((t - wd(16, 'అరవై' if TE else '67%')) / .3), col=AMB)
shot('ratio', S[14] - .05, S[17] - .05, f_ratio)

shot('imaxch', S[17] - .05, S[18] - .05, clipf('imaxch', 'tr', 21.0))
shot('remaster', S[18] - .05, S[19] - .05, clipf('remaster', 'tr', 133.0))
def f_notfilmed(cv, t, u, k):
    pic = matte(AF, 2.39); put(cv, pic); hv = pic.shape[0]; a = ease((t - S[19] - 1.0) / .6)
    for y0, y1 in ((CY - 755 // 2, CY - hv // 2), (CY + hv // 2, CY + 755 // 2)):
        ov = cv.copy(); cv2.rectangle(ov, (0, y0), (W, y1), (40, 40, 44), -1)
        for x in range(-400, W, 36): cv2.line(ov, (x, y1), (x + (y1 - y0), y0), (70, 70, 78), 3, cv2.LINE_AA)
        cv[:] = cv2.addWeighted(ov, a, cv, 1 - a, 0)
    btext(cv, T_('NOT FILMED', 'షూట్ చేయలేదు'), 60, W / 2, CY - 755 // 2 + 75, a, fnt=None if not TE else F_TE)
shot('notfilmed', S[19] - .05, S[20] - .05, f_notfilmed)
shot('filmedfor', S[20] - .05, S[21] - .05, clipf('filmedfor', 'tr', 208.6))

# Proof: lines 21-26
def g_sinners(cv, t):
    k = wd(21, 'తెరుచుకుంటుంది') if TE else wd(21, 'opens')
    if t > k - .3:
        a = ease((t - k + .3) / .5); hv = int(392 + (755 - 392) * ease((t - k + .3) / .9)); ov = cv.copy()
        cv2.rectangle(ov, (6, int(CY - hv / 2)), (W - 6, int(CY + hv / 2)), AMB, 5, cv2.LINE_AA); cv[:] = cv2.addWeighted(ov, a, cv, 1 - a, 0)
        btext(cv, 'IMAX 1.43', 60, W / 2, int(CY + hv / 2) + 70, a)
shot('sinners', S[21] - .05, S[22] - .05, clipf('sinners', 'sin', 22.0, guide=g_sinners))
kdun = wd(22, 'యాక్షన్‌కి') if TE else wd(22, 'action')
shot('dune_face', S[22] - .05, kdun - .1, clipf('dune_face', 'dun', 0.5, ratio=lambda t: 2.39))
shot('dune_action', kdun - .1, S[23] - .05, clipf('dune_action', 'dun', 75.5))
shot('aerial', S[23] - .05, S[24] - .05, clipf('aerial', 'ev', 11.0))
kfull = wd(24, 'ఒక్కసారిగా') if TE else wd(24, 'whole')
shot('led', S[24] - .05, S[25] - .05, clipf('led', 'ev', 131.0 - (kfull - (S[24] - .05)) ))
shot('roar', S[25] - .05, S[26] - .05, clipf('roar', 'ev', 192.0))
shot('stage', S[26] - .05, S[27] - .05, clipf('stage', 'ev', 48.0))

# Peak and end: lines 27-31
kr = wd(27, 'RRR'); kup = wd(27, 'మ్యూజిక్') if TE else wd(27, 'music')
shot('bahu', S[27] - .05, kr - .05, clipf('bahu', 'bah', 183.0))
shot('rrr', kr - .05, kup - .05, clipf('rrr', 'rrr', 31.0))
shot('bahu2', kup - .05, S[28] - .05, clipf('bahu2', 'bah', 196.0))
kopen = wd(28, 'ఒక్కసారిగా') if TE else wd(28, 'frame')
shot('mahesh', S[28] - .05, S[29] - .05, clipf('mahesh', 'tr', 156.0, ratio=ratio_open(kopen + .2, .8), guide=lambda cv, t: None))
shot('title', S[29] - .05, S[30] - .05, clipf('title', 'tr', 182.0))
TILES = [frame_from(BAH, 190.0, FMT['bah'][0], (500, 212)), frame_from(RRR, 33.0, FMT['rrr'][0], (500, 281)), frame_from(TR, 157.0, FMT['tr'][0], (500, 350))]
def f_comment(cv, t, u, k):
    ys = [520, 790, 1110]
    for i, (tl, y) in enumerate(zip(TILES, ys)):
        a = ease((t - S[30] - .25 * i) / .35); put(cv, tl, y, a=a)
    btext(cv, '?', 200, W / 2, 300, ease((t - S[30] - .8) / .3), col=AMB)
shot('comment', S[30] - .05, S[31] - .05, f_comment)
shot('loop', S[31] - .05, END, stillf('rudhra', PO + '07a-rudhra-poster.jpg', 1.06, 1.0, .38))

def frame(t):
    cv = BG.copy()
    for n, a, b, f in SH:
        if a <= t < b:
            f(cv, t, (t - a) / max(.01, b - a), int(round((t - a) * FPS))); break
    for n, a, b, f in SH:   # free readers of finished shots
        if b < t - .5 and n in _clips: _clips.pop(n).close()
    return cv

# ---------- captions and labels (ASS)
ts = lambda x: f"{int(x // 3600)}:{int(x % 3600 // 60):02d}:{x % 60:05.2f}"
CS = 84 if TE else 80; CAPF = F_TE if TE else F_EN; CAPN = 'WhyTelugu Black' if TE else 'Archivo Black'
_f = ImageFont.truetype(CAPF, 100); _as = sum(_f.getmetrics()); tw = lambda q: _f.getlength(q) * CS / _as
EV = []
def phrases(words, maxw=930):
    out, cur = [], []
    for i, x in enumerate(words):
        if cur and (tw(' '.join(y[2] for y in cur + [x])) > maxw or len(cur) >= 4): out.append(cur); cur = []
        cur.append(x)
        if x[2][-1] in '.?!,' or x[2].endswith('...'): out.append(cur); cur = []
    if cur: out.append(cur)
    return out
for n in L:
    ph = phrases(WT[n])
    for i, p in enumerate(ph):
        end = ph[i + 1][0][0] - .04 if i + 1 < len(ph) else min(E[n] + .25, S.get(n + 1, END) - .06)
        for j, (s, e, w) in enumerate(p):
            a = s if j else max(0, s - .04); b = p[j + 1][0] - .01 if j + 1 < len(p) else end
            txt = ' '.join(('{\\c&H0024B2FF&}' + y[2] + '{\\c&HFFFFFF&}') if q == j else y[2] for q, y in enumerate(p))
            if b - a > .02: EV.append(f"Dialogue: 2,{ts(a)},{ts(b)},Cap,,0,0,0,,{{\\an5\\pos(540,1446)}}{txt}")
def lab(a, b, text, y=300):
    EV.append(f"Dialogue: 1,{ts(a)},{ts(b)},Kick,,0,0,0,,{{\\an5\\pos(540,{y})\\fad(200,200)}}{text}")
KY = CY - 755 // 2 - 70
lab(S[2] - .05, S[3] - .1, T_('THEWRAP INTERVIEW', 'ద ర్యాప్ ఇంటర్వ్యూ'), 760)
lab(S[17] - .05, S[18] - .1, T_('IMAX OFFICIAL CHANNEL · 1.43 TRAILER', 'IMAX అధికారిక ఛానల్ · 1.43 ట్రైలర్'), KY)
lab(S[18] - .05, S[19] - .1, T_('VARANASI · IMAX 1.43 TRAILER', 'వారణాసి · IMAX 1.43 ట్రైలర్'), KY)
lab(S[20] - .05, S[21] - .1, T_('VARANASI · IMAX 1.43 TRAILER', 'వారణాసి · IMAX 1.43 ట్రైలర్'), KY)
lab(S[21] - .05, S[22] - .1, T_('SINNERS (2025) · TRAILER', 'సిన్నర్స్ (2025) · ట్రైలర్'), KY)
lab(S[22] - .05, S[23] - .1, T_('DUNE: PART THREE · TRAILER', 'డ్యూన్: పార్ట్ త్రీ · ట్రైలర్'), CY - 490 // 2 - 80)
lab(S[23] - .05, S[27] - .1, T_('VARANASI LAUNCH · HYDERABAD · T-SERIES', 'వారణాసి లాంచ్ · హైదరాబాద్ · T-సిరీస్'), CY - 480 // 2 - 80)
lab(S[27] - .05, kr - .1, T_('BAAHUBALI: THE BEGINNING (2015)', 'బాహుబలి: ద బిగినింగ్ (2015)'), CY - 459 // 2 - 80)
lab(kr - .05, kup - .1, T_('RRR (2022) · NETFLIX', 'RRR (2022) · నెట్‌ఫ్లిక్స్'), CY - 529 // 2 - 80)
lab(kup - .05, S[28] - .1, T_('BAAHUBALI: THE BEGINNING (2015)', 'బాహుబలి: ద బిగినింగ్ (2015)'), CY - 459 // 2 - 80)
lab(S[28] - .05, S[29] - .1, T_('VARANASI · IMAX 1.43 TRAILER · FRAME CROPPED BY US', 'వారణాసి ట్రైలర్ · ఫ్రేమ్ మేమే క్రాప్ చేశాం'), KY)
ASS = TMP + f'v4_{LG}.ass'
open(ASS, 'w').write(f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,{CAPN},{CS},&H00FFFFFF,&H00FFFFFF,&H00141312,&H80000000,0,0,0,0,100,100,0,0,1,6,2,5,0,0,0,1
Style: Kick,{CAPN},{56 if TE else 52},&H00E2EEF4,&H00E2EEF4,&H33141312,&H00000000,0,0,0,0,100,100,0,0,3,14,0,5,0,0,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
""" + '\n'.join(EV) + '\n')

if STILL:
    ims = []
    for i, t in enumerate(STILL):
        cv2.imwrite(TMP + '_f.png', frame(t))
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-loop', '1', '-t', '0.2', '-i', TMP + '_f.png', '-vf', f"setpts=PTS+{t}/TB,ass={ASS}:fontsdir={FD},scale=360:-1", '-frames:v', '1', TMP + f'_s{i}.png'])
        ims.append(cv2.imread(TMP + f'_s{i}.png'))
        for c in list(_clips): _clips.pop(c).close()
    rows = [np.hstack(ims[i:i + 6] + [np.zeros_like(ims[0])] * (6 - len(ims[i:i + 6]))) for i in range(0, len(ims), 6)]
    cv2.imwrite(TMP + f'stills_{LG}.jpg', np.vstack(rows), [1, 85]); print(TMP + f'stills_{LG}.jpg'); sys.exit()
print('shots:', ' '.join(f'{n}:{a:.1f}' for n, a, b, f in SH))
