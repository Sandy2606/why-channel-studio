# Varanasi IMAX Short, v4: real-footage edit (scene_sheet_v4.md, script v4, voice v4).
# usage: python3 film.py te|en [still t1 t2 ...]     (no 'still': renders the film)
import os, sys, csv, json, re, difflib, subprocess, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

LG = sys.argv[1] if len(sys.argv) > 1 else 'te'; TE = LG == 'te'
STILL = [float(x) for x in sys.argv[3:]] if len(sys.argv) > 2 and sys.argv[2] == 'still' else []
W, H, FPS = 1080, 1920, 24
HERE = os.path.dirname(os.path.abspath(__file__)) + '/'; V = HERE + '../'; R = V + '../../'
A = os.environ.get('ASSETS', '/home/claude/assets_in/raw/'); U = '/mnt/user-data/uploads/'; CAPD = '/home/claude/v4/caps/'; TMP = '/tmp/v4/'
OUT = os.environ.get('OUT', TMP); os.makedirs(TMP, exist_ok=True)
T_ = lambda en, te: te if TE else en
ease = lambda u: (lambda x: x * x * x * (x * (6 * x - 15) + 10))(min(1, max(0, u)))

# ---------- script, voice and timing (v4)
S, E = {}, {}
for r in csv.DictReader(open(V + f'voice/line_times_v4_{LG}.csv')): S[int(r['line'])] = float(r['start']); E[int(r['line'])] = float(r['end'])
L = {int(a): b.strip() for a, b in (l.rstrip('\n').split('\t', 1) for l in open(V + f'script_{LG}_v4.txt') if l.strip())}
NL = max(L); VOX = V + f'voice/vo_{LG}_v4.wav'; END = E[NL] + 0.8
VOWAV = TMP + f'vo_{LG}_v4_16k.wav'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', VOX, '-ac', '1', '-ar', '16000', VOWAV], check=True)
nm = lambda w: re.sub(r'[^\w]', '', w.lower())
def _voiced():
    import scipy.io.wavfile as wf
    sr, a = wf.read(VOWAV); a = a.astype(np.float32) / 32768; hop = sr // 100; n = len(a) // hop
    db = 20 * np.log10(np.sqrt(np.mean(a[:n * hop].reshape(n, hop) ** 2, 1)) + 1e-9)
    return db > np.median(db) - 18
VOI = _voiced()
_al = {}
for n, w, s, e in json.load(open(V + f'voice/words_{LG}_v4.json')): _al.setdefault(n, []).append((s, e, w))
WT = {}
for n in L:
    dw = L[n].split(); st = [None] * len(dw); en = [None] * len(dw); src = [x for x in _al.get(n, []) if not x[2].startswith('[') and not x[2].endswith(']')]
    if src:
        for b in difflib.SequenceMatcher(None, [nm(q) for q in dw], [nm(x[2]) for x in src], autojunk=False).get_matching_blocks():
            for j in range(b.size): st[b.a + j], en[b.a + j] = src[b.b + j][0], src[b.b + j][1]
    if any(v is None for v in st):
        fr = np.where(VOI[int(S[n] * 100):int(E[n] * 100)])[0] / 100 + S[n]
        if len(fr) < 2: fr = np.array([S[n], E[n]])
        Lw = np.array([max(2, len(w)) for w in dw], float); c = np.concatenate([[0], np.cumsum(Lw) / Lw.sum()])
        for j in range(len(dw)):
            if st[j] is None: st[j] = float(fr[min(len(fr) - 1, int(c[j] * (len(fr) - 1)))]); en[j] = float(fr[min(len(fr) - 1, int(c[j + 1] * (len(fr) - 1)))])
    for j in range(1, len(dw)):
        if st[j] < st[j - 1]: st[j] = st[j - 1] + .05
    WT[n] = [(st[j], max(en[j], st[j] + .1), dw[j]) for j in range(len(dw))]
def wd(n, key, k=0):
    m = [s for s, e, w in WT[n] if key in w]
    return m[min(k, len(m) - 1)] if m else S[n]

# ---------- picture sources
class Clip:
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
def first(pat):
    import glob; g = sorted(glob.glob(pat)); return g[0] if g else None
TR = A + '01-varanasi-imax-1.43-trailer-1080p.mp4'; EVA = A + '02a-hyderabad-globetrotter-led-screen-crowd-SILENT-480p.mp4'
BAH = A + '03-baahubali-shivalingam-scene-hindi-720p.mp4'; RRR = A + '04-rrr-interval-animals-scene.mp4'
SIN = A + '05-sinners-imax-trailer2.mp4'; DUN = A + '06-dune-part-three-final-trailer.mp4'; PO = A + '07-varanasi-posters-rajamouli/'
SPE = first(U + 'YTDown_com_YouTube_Media_muuCXAlM7CU*.mp4'); MAG = first(U + 'YTDown_com_YouTube_Media_TJWLLrnH5gA*.mp4')
FMT = {'tr': ('1544:1080:0:0', (1080, 755)), 'bah': ('1280:544:0:88', (1080, 459)), 'rrr': ('1920:940:0:90', (1080, 529)),
       'sin': ('1920:696:0:192', (1080, 392)), 'dun': ('1920:872:0:104', (1080, 490)), 'ev': ('854:480:0:0', (854, 480)),
       'sp': ('1920:1080:0:0', (1080, 608)), 'mag': ('1280:550:0:54', (1080, 464))}
SRC = {'tr': TR, 'bah': BAH, 'rrr': RRR, 'sin': SIN, 'dun': DUN, 'ev': EVA, 'sp': SPE, 'mag': MAG}
CY = 770
def surround():
    y = np.linspace(0, 1, H)[:, None]; x = np.linspace(-1, 1, W)[None, :]
    g = 14 + 9 * np.exp(-((y - .40) ** 2) / .08) * np.exp(-(x ** 2) / 1.2)
    return np.repeat(np.clip(g, 0, 255)[:, :, None], 3, 2).astype(np.uint8)
BG = surround()
_ph = {}
def still(name, path, u, z0=1.0, z1=1.05, fy=.42):
    if name not in _ph:
        im = cv2.imread(path); h, w = im.shape[:2]; s = max(W / w, H / h); _ph[name] = cv2.resize(im, (round(w * s), round(h * s)), interpolation=cv2.INTER_AREA)
    im = _ph[name]; z = z0 + (z1 - z0) * ease(u); h, w = im.shape[:2]
    M = np.float32([[z, 0, W / 2 - z * w / 2], [0, z, H * fy - z * h * fy]])
    return cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
def put(cv, pic, cy=CY, x0=None, a=1.0):
    h, w = pic.shape[:2]; y0 = int(round(cy - h / 2)); x0 = (W - w) // 2 if x0 is None else x0
    if a >= 1: cv[y0:y0 + h, x0:x0 + w] = pic
    elif a > 0: cv[y0:y0 + h, x0:x0 + w] = cv2.addWeighted(pic, a, cv[y0:y0 + h, x0:x0 + w], 1 - a, 0)
    return y0
def matte(pic, ratio):
    h = pic.shape[0]; hv = min(h, int(round(pic.shape[1] / ratio))); y0 = (h - hv) // 2
    return pic[y0:y0 + hv]
AMB = (0, 178, 255)
def frame_from(path, sec, crop, size):
    p = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{sec:.3f}', '-i', path, '-frames:v', '1', '-vf', f'crop={crop},scale={size[0]}:{size[1]}:flags=area', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], capture_output=True)
    return np.frombuffer(p.stdout, np.uint8).reshape(size[1], size[0], 3).copy()
def dash(cv, y, col=(230, 230, 230), a=.8):
    ov = cv.copy()
    for x in range(0, W, 40): cv2.line(ov, (x, y), (x + 22, y), col, 3, cv2.LINE_AA)
    cv[:] = cv2.addWeighted(ov, a, cv, 1 - a, 0)

# ---------- text drawn with PIL
FD = TMP + 'fonts/'; os.makedirs(FD, exist_ok=True)
subprocess.run(f"find {R}pipeline -name '*.ttf' -exec cp -n {{}} {FD} \\; 2>/dev/null; cp -n /usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf {FD} 2>/dev/null", shell=True)
F_TE = FD + 'WhyTeluguBlack.ttf'; F_EN = FD + 'ArchivoBlack-Regular.ttf'; F_Q = FD + 'Lora-Variable.ttf'; F_M = FD + 'SpaceMono-Bold.ttf'; F_LAB = F_TE if TE else F_EN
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
            d.text((x, y), w, font=f, fill=((230, 140, 0) if nm(w) in hl else (20, 19, 18)) + (255,)); x += d.textlength(w + ' ', font=f)
        y += 78
    d.text((70, y + 18), who, font=fs, fill=(95, 90, 84, 255))
    return cv2.cvtColor(np.array(im.crop((0, 0, 960, hh))), cv2.COLOR_RGBA2BGRA)
def over(cv, rgba, x0, y0, a=1.0):
    h, w = rgba.shape[:2]; x1, y1 = max(0, x0), max(0, y0); x2, y2 = min(W, x0 + w), min(H, y0 + h)
    if x2 <= x1 or y2 <= y1 or a <= 0: return
    sub = rgba[y1 - y0:y2 - y0, x1 - x0:x2 - x0]; al = sub[:, :, 3:4].astype(np.float32) / 255 * a
    roi = cv[y1:y2, x1:x2].astype(np.float32); cv[y1:y2, x1:x2] = (roi * (1 - al) + sub[:, :, :3] * al).astype(np.uint8)
_bt = {}
def btext(cv, text, px, cx, cy, a=1.0, col=(255, 255, 255), fnt=None, anchor='c'):
    k = (text, px, col, fnt)
    if k not in _bt:
        f = font(fnt or F_EN, px); d0 = ImageDraw.Draw(Image.new('L', (1, 1))); bb = d0.textbbox((0, 0), text, font=f, stroke_width=8)
        im = Image.new('RGBA', (bb[2] - bb[0] + 20, bb[3] - bb[1] + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.text((10 - bb[0], 10 - bb[1]), text, font=f, fill=col[::-1] + (255,), stroke_width=8, stroke_fill=(10, 10, 12, 255)); _bt[k] = cv2.cvtColor(np.array(im), cv2.COLOR_RGBA2BGRA)
    im = _bt[k]; h, w = im.shape[:2]; x0 = int(cx - w / 2) if anchor == 'c' else int(cx); over(cv, im, x0, int(cy - h / 2), a)
def tag(cv, text, y, a=1.0, col=(255, 255, 255)): btext(cv, text, 54, 48, y, a, col, F_EN, anchor='l')
_emo = {}
def thumb(size):
    if size not in _emo:
        try:
            f = ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf', 109); im = Image.new('RGBA', (150, 150), (0, 0, 0, 0))
            ImageDraw.Draw(im).text((10, 10), '👍', font=f, embedded_color=True); im = im.crop(im.getbbox()).resize((size, size), Image.LANCZOS)
            _emo[size] = cv2.cvtColor(np.array(im), cv2.COLOR_RGBA2BGRA)
        except Exception: _emo[size] = None
    return _emo[size]

WRAP = cv2.imread(CAPD + 'thewrap_header_1000x462.png')
Q1 = quote_card("You can seamlessly blend between the shots.", 'IMAX TEAM (PER RAJAMOULI) · THEWRAP, FEB 6 2026')
Q2 = quote_card("Why should we make it unnoticeable? Let’s make it noticeable.", 'S.S. RAJAMOULI · THEWRAP, FEB 6 2026', hl=('noticeable',))

# ---------- shots
SH = []; _clips = {}
def shot(name, t0, t1, fn): SH.append((name, t0, t1, fn))
ratio_open = lambda t0, d=.75, a=2.39, b=1.43: (lambda t: 1 / (1 / a + (1 / b - 1 / a) * ease((t - t0) / d)))
def clipf(key, fmt, ss, speed=1.0, ratio=None, after=None, cy=CY):
    crop, (w, h) = FMT[fmt]
    def f(cv, t, u, k):
        if key not in _clips: _clips[key] = Clip(SRC[fmt], ss, w, h, crop, speed)
        pic = _clips[key].at(k); r = ratio(t) if ratio else None
        put(cv, matte(pic, r) if r else pic, cy)
        if after: after(cv, t, r)
    return f
def stillf(name, path, z0=1.0, z1=1.05, fy=.42):
    def f(cv, t, u, k): cv[:] = still(name, path, u, z0, z1, fy)
    return f
BAND_TOP = lambda r: int(CY - round(W / r) / 2)
def ratio_tag(cv, t, r):
    if r is None: return
    if r < 1.5 or r > 2.3: tag(cv, '1.43 IMAX' if r < 1.5 else '2.39', BAND_TOP(r) - 46, col=AMB if r < 1.5 else (235, 235, 235))

# Hook: lines 1-4
r1 = wd(1, 'రాజమౌళి') if TE else wd(1, 'Rajamouli')
shot('rudhra', 0, r1 - .05, stillf('rudhra', PO + '07a-rudhra-poster.jpg', 1.0, 1.06, .38))
def f_raj(cv, t, u, k):
    cv[:] = still('raj', PO + '07e-ss-rajamouli-photo-cc0.jpg', (t - r1) / 8, 1.0, 1.08, .30)
    if t >= S[2] - .05:
        tt = t - (S[2] - .05)
        if t < S[3] - .05:
            cv[:] = cv2.convertScaleAbs(cv, alpha=1 - .45 * ease(tt / .4)); put(cv, WRAP, int(1060 + 60 * (1 - ease(tt / .45))), a=ease(tt / .3))
        else:
            cv[:] = cv2.convertScaleAbs(cv, alpha=.55); q = Q1 if t < S[4] - .05 else Q2; t0 = S[3] if q is Q1 else S[4]
            over(cv, q, (W - q.shape[1]) // 2, int(890 + 40 * (1 - ease((t - t0) / .4))), ease((t - t0 + .05) / .3))
shot('rajamouli', r1 - .05, S[5] - .05, f_raj)

# Demo: lines 5-13, Rudhra's entry in the Varanasi IMAX trailer (2:44-2:59), our 2.39 crop
CU, WIDE = 165.0, 171.6
def f_band(cv, t, u, k):
    a = ease((t - S[5]) / .5); hv = 452; y0 = CY - hv // 2
    ov = cv.copy(); cv2.rectangle(ov, (0, y0), (W, y0 + hv), (40, 40, 44), -1); cv2.rectangle(ov, (2, y0), (W - 3, y0 + hv), AMB, 4, cv2.LINE_AA)
    cv[:] = cv2.addWeighted(ov, a, cv, 1 - a, 0); tag(cv, '2.39', y0 - 46, a)
shot('band', S[5] - .05, S[6] - .05, f_band)
shot('cu239', S[6] - .05, S[7] - .05, clipf('cu239', 'tr', CU, ratio=lambda t: 2.39, after=ratio_tag))
shot('wide239', S[7] - .05, S[8] - .05, clipf('wide239', 'tr', WIDE, ratio=lambda t: 2.39, after=ratio_tag))
k_open = (wd(8, 'ఫ్రేమ్') - .3) if TE else wd(8, 'IMAX')
def g_open(cv, t, r):
    ratio_tag(cv, t, r)
    if r and r < 2.3:
        a = .55 * ease((t - k_open - .4) / .4); dash(cv, CY - 226, a=a); dash(cv, CY + 226, a=a)
shot('wideopen', S[8] - .05, S[10] - .05, clipf('wideopen', 'tr', WIDE, ratio=ratio_open(k_open), after=g_open))
FRZ = frame_from(TR, WIDE + (S[10] - S[8]) * .98, FMT['tr'][0], FMT['tr'][1])
def f_outside(cv, t, u, k):
    put(cv, FRZ); top = CY - 377; a = ease((t - wd(10, 'శిఖరాలు' if TE else 'spires') + .2) / .4)
    for y0, y1 in ((top, CY - 226), (CY + 226, CY + 377)):
        ov = cv.copy(); cv2.rectangle(ov, (3, y0 + 2), (W - 4, y1 - 2), AMB, 5, cv2.LINE_AA); cv[:] = cv2.addWeighted(ov, a, cv, 1 - a, 0)
    dash(cv, CY - 226); dash(cv, CY + 226); tag(cv, '1.43 IMAX', top - 46, col=AMB)
    btext(cv, T_('OUTSIDE THE 2.39 FRAME', '2.39 ఫ్రేమ్ బయట'), 52, W / 2, top + 75, a, fnt=F_LAB)
shot('outside', S[10] - .05, S[11] - .05, f_outside)
TA = matte(FRZ, 1.43); TB = matte(frame_from(TR, WIDE + .5, FMT['tr'][0], FMT['tr'][1]), 2.39)
def f_director(cv, t, u, k):
    a = ease((t - S[11] - .2) / .4) if t < S[12] else 1
    for i, (pic, lab) in enumerate(((TA, 'A'), (TB, 'B'))):
        sm = cv2.resize(pic, (720, int(pic.shape[0] * 720 / 1080)), interpolation=cv2.INTER_AREA); cy = 560 if i == 0 else 1110
        put(cv, sm, cy, x0=300, a=ease((t - S[11] - .25 * i) / .35) if t < S[12] else 1); btext(cv, lab, 150, 150, cy, a, col=AMB)
shot('director', S[11] - .05, S[12] - .05, f_director)
kB = wd(12, 'ఇంకోదాంట్లో' if TE else 'other'); kBo = wd(12, 'దూసుకొచ్చే') if TE else wd(12, 'charges')
def g_A(cv, t, r): btext(cv, 'A', 120, 90, CY - 377 - 70, col=AMB)
def g_B(cv, t, r): btext(cv, 'B', 120, 90, BAND_TOP(r) - 70, col=AMB)
shot('verA', S[12] - .05, kB - .1, clipf('verA', 'tr', WIDE, after=g_A))
shot('verB', kB - .1, S[13] - .05, clipf('verB', 'tr', WIDE, ratio=ratio_open(kBo), after=g_B))
shot('vote', S[13] - .05, S[14] - .05, f_director)

# Explain: lines 14-16 and 19 on Rudhra's entry (real 1.43 frame)
RF = frame_from(TR, 174.5, FMT['tr'][0], FMT['tr'][1])
k239 = wd(15, 'టూ') if TE else wd(15, '2.39'); k190 = wd(15, 'వన్', 0) if TE else wd(15, '1.90'); k143 = wd(15, 'వన్', 1) if TE else wd(15, '1.43')
def f_ratio(cv, t, u, k):
    if t < k239: r = 1.43
    elif t < k190: r = 2.39
    elif t < k143: r = 1 / (1 / 2.39 + (1 / 1.90 - 1 / 2.39) * ease((t - k190) / .6))
    else: r = 1 / (1 / 1.90 + (1 / 1.43 - 1 / 1.90) * ease((t - k143) / .6))
    y0 = put(cv, matte(RF, r)); top = CY - 377
    if t < S[15] - .05:
        a = ease((t - S[14]) / .5); ov = cv.copy()
        cv2.arrowedLine(ov, (W // 2, top + 40), (40, top + 40), AMB, 6, cv2.LINE_AA, tipLength=.04); cv2.arrowedLine(ov, (W // 2, top + 40), (W - 40, top + 40), AMB, 6, cv2.LINE_AA, tipLength=.04)
        cv2.arrowedLine(ov, (60, CY), (60, top + 90), AMB, 6, cv2.LINE_AA, tipLength=.06); cv2.arrowedLine(ov, (60, CY), (60, top + 715), AMB, 6, cv2.LINE_AA, tipLength=.06)
        cv[:] = cv2.addWeighted(ov, a, cv, 1 - a, 0)
        btext(cv, T_('WIDTH', 'వెడల్పు'), 56, W / 2, top - 50, a, fnt=F_LAB); btext(cv, T_('HEIGHT', 'ఎత్తు'), 56, 180, CY, a, fnt=F_LAB)
    elif t < S[16] - .05:
        btext(cv, '2.39' if t < k190 else ('1.90' if t < k143 else '1.43'), 150, W / 2, y0 - 120)
    else:
        btext(cv, '+67%', 170, W / 2, CY + 377 + 100, ease((t - wd(16, 'అరవై' if TE else '67%')) / .3), col=AMB); dash(cv, CY - 226, a=.5); dash(cv, CY + 226, a=.5)
shot('ratio', S[14] - .05, S[17] - .05, f_ratio)
shot('imaxch', S[17] - .05, S[18] - .05, clipf('imaxch', 'tr', 21.0))
shot('remaster', S[18] - .05, S[19] - .05, clipf('remaster', 'tr', 133.0))
def f_notfilmed(cv, t, u, k):
    pic = matte(RF, 2.39); put(cv, pic); hv = pic.shape[0]; a = ease((t - S[19] - 1.0) / .6)
    for y0, y1 in ((CY - 377, CY - hv // 2), (CY + hv // 2, CY + 377)):
        ov = cv.copy(); cv2.rectangle(ov, (0, y0), (W, y1), (40, 40, 44), -1)
        for x in range(-400, W, 36): cv2.line(ov, (x, y1), (x + (y1 - y0), y0), (70, 70, 78), 3, cv2.LINE_AA)
        cv[:] = cv2.addWeighted(ov, a, cv, 1 - a, 0)
    btext(cv, T_('NOT FILMED', 'షూట్ చేయలేదు'), 60, W / 2, CY - 377 + 75, a, fnt=F_LAB)
shot('notfilmed', S[19] - .05, S[20] - .05, f_notfilmed)
shot('filmedfor', S[20] - .05, S[21] - .05, clipf('filmedfor', 'tr', 209.0, speed=.6))

# Proof: lines 21-26
k21 = wd(21, 'తెరుచుకుంటుంది') if TE else wd(21, 'opens')
def g_sinners(cv, t, r):
    if t > k21 - .3:
        a = ease((t - k21 + .3) / .5); hv = int(392 + (755 - 392) * ease((t - k21 + .3) / .9)); ov = cv.copy()
        cv2.rectangle(ov, (6, int(CY - hv / 2)), (W - 6, int(CY + hv / 2)), AMB, 5, cv2.LINE_AA); cv[:] = cv2.addWeighted(ov, a, cv, 1 - a, 0)
        btext(cv, 'IMAX 1.43', 60, W / 2, int(CY + hv / 2) + 70, a)
shot('sinners', S[21] - .05, S[22] - .05, clipf('sinners', 'sin', 22.0, after=g_sinners))
kdun = wd(22, 'యాక్షన్‌కి') if TE else wd(22, 'action')
shot('dune_face', S[22] - .05, kdun - .1, clipf('dune_face', 'dun', 0.5, ratio=lambda t: 2.39))
shot('dune_action', kdun - .1, S[23] - .05, clipf('dune_action', 'dun', 75.5))
shot('aerial', S[23] - .05, S[24] - .05, clipf('aerial', 'sp', 52.0) if SPE else clipf('aerial', 'ev', 11.0))
kfull = wd(24, 'ఒక్కసారిగా') if TE else wd(24, 'whole')
shot('led', S[24] - .05, S[25] - .05, clipf('led', 'ev', 131.0 - (kfull - (S[24] - .05))))
ROAR = 190.0
shot('roar', S[25] - .05, S[26] - .05, clipf('roar', 'sp', ROAR) if SPE else clipf('roar', 'ev', 192.0))
shot('stage', S[26] - .05, S[27] - .05, clipf('stage', 'sp', 150.0) if SPE else clipf('stage', 'ev', 48.0))

# Peak and end: lines 27-32
kr = wd(27, 'RRR'); kup = wd(27, 'మ్యూజిక్') if TE else wd(27, 'music'); kpeak = wd(27, 'లేచాం') if TE else wd(27, 'rose', 2)
shot('bahu', S[27] - .05, kr - .05, clipf('bahu', 'bah', 183.0))
shot('rrr', kr - .05, kup - .05, clipf('rrr', 'rrr', 31.0))
shot('bahu2', kup - .05, S[28] - .05, clipf('bahu2', 'bah', 196.0))
k28 = wd(28, 'మరి') if TE else wd(28, 'So'); kopen = wd(28, 'ఒక్కసారిగా') if TE else wd(28, 'burst')
shot('glimpse', S[28] - .05, k28 - .05, clipf('glimpse', 'ev', 131.0))
shot('mahesh', k28 - .05, S[29] + .9, clipf('mahesh', 'tr', 156.0, ratio=ratio_open(kopen - .1, .8), after=ratio_tag))
shot('title', S[29] + .9, S[30] - .05, clipf('title', 'tr', 182.0))
klike = wd(30, 'లైక్') if TE else wd(30, 'like')
def f_like(cv, t, u, k):
    cv[:] = still('ast', PO + '07d-varanasi-asteroid-poster.jpg', u, 1.0, 1.04, .40); cv[:] = cv2.convertScaleAbs(cv, alpha=.8)
    a = ease((t - S[30] - .1) / .35); press = ease((t - klike) / .12) * (1 - ease((t - klike - .15) / .2)); on = t >= klike
    bw, bh, cx, cy = 560, 150, W // 2, 1180; s = 1 - .06 * press; w2, h2 = int(bw * s / 2), int(bh * s / 2); col = (0, 178, 255) if on else (40, 40, 40)
    ov = cv.copy(); cv2.rectangle(ov, (cx - w2 + h2, cy - h2), (cx + w2 - h2, cy + h2), col, -1)
    cv2.circle(ov, (cx - w2 + h2, cy), h2, col, -1, cv2.LINE_AA); cv2.circle(ov, (cx + w2 - h2, cy), h2, col, -1, cv2.LINE_AA)
    cv[:] = cv2.addWeighted(ov, a, cv, 1 - a, 0); th = thumb(96)
    if th is not None: over(cv, th, cx - w2 + 40, cy - 48, a)
    btext(cv, T_('LIKE', 'లైక్'), 70, cx + 50, cy, a, fnt=F_LAB)
shot('like', S[30] - .05, S[31] - .05, f_like)
TILES = [frame_from(BAH, 190.0, FMT['bah'][0], (560, 238)), frame_from(RRR, 33.0, FMT['rrr'][0], (560, 274)),
         frame_from(MAG, 816.0, FMT['mag'][0], (560, 241)) if MAG else frame_from(TR, 157.0, FMT['tr'][0], (560, 392))]
TNAME = [T_('BAAHUBALI', 'బాహుబలి'), 'RRR', T_('MAGADHEERA', 'మగధీర')]
def f_comment(cv, t, u, k):
    for i, (tl, y) in enumerate(zip(TILES, (520, 820, 1120))):
        a = ease((t - S[31] - .25 * i) / .35); put(cv, tl, y, x0=440, a=a); btext(cv, TNAME[i], 50, 230, y, a, fnt=F_LAB)
    btext(cv, '?', 170, W / 2, 300, ease((t - S[31] - .8) / .3), col=AMB)
shot('comment', S[31] - .05, S[32] - .05, f_comment)
shot('loop', S[32] - .05, END, stillf('rudhra', PO + '07a-rudhra-poster.jpg', 1.06, 1.0, .38))

def frame(t):
    cv = BG.copy()
    for n, a, b, f in SH:
        if a <= t < b: f(cv, t, (t - a) / max(.01, b - a), int(round((t - a) * FPS))); break
    for n, a, b, f in SH:
        if b < t - .5 and n in _clips: _clips.pop(n).close()
    return cv

# ---------- captions and labels (ASS)
ts = lambda x: f"{int(x // 3600)}:{int(x % 3600 // 60):02d}:{x % 60:05.2f}"
CS = 84 if TE else 80; CAPN = 'WhyTelugu Black' if TE else 'Archivo Black'
_f = ImageFont.truetype(F_TE if TE else F_EN, 100); _as = sum(_f.getmetrics()); tw = lambda q: _f.getlength(q) * CS / _as
EV = []
def phrases(words, maxw=930):
    out, cur = [], []
    for x in words:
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
    if b - a > .2: EV.append(f"Dialogue: 1,{ts(a)},{ts(b)},Kick,,0,0,0,,{{\\an5\\pos(540,{y})\\fad(200,200)}}{text}")
KY = CY - 377 - 110
DEMO = T_('VARANASI IMAX TRAILER · CROP BY US', 'వారణాసి IMAX ట్రైలర్ · క్రాప్ మాదే')
lab(S[2] - .05, S[3] - .1, T_('THEWRAP INTERVIEW', 'ద ర్యాప్ ఇంటర్వ్యూ'), 760)
lab(S[6] - .05, S[11] - .1, DEMO, KY - 40); lab(S[12] - .05, S[13] - .1, DEMO, KY - 40)
lab(S[14] - .05, S[17] - .1, T_('VARANASI · IMAX 1.43 TRAILER', 'వారణాసి · IMAX 1.43 ట్రైలర్'), KY - 40)
lab(S[17] - .05, S[18] - .1, T_('IMAX OFFICIAL CHANNEL · 1.43 TRAILER', 'IMAX అధికారిక ఛానల్ · 1.43 ట్రైలర్'), KY)
lab(S[18] - .05, S[19] - .1, T_('VARANASI · IMAX 1.43 TRAILER', 'వారణాసి · IMAX 1.43 ట్రైలర్'), KY)
lab(S[19] - .05, S[21] - .1, T_('VARANASI · IMAX 1.43 TRAILER', 'వారణాసి · IMAX 1.43 ట్రైలర్'), KY)
lab(S[21] - .05, S[22] - .1, T_('SINNERS (2025) · TRAILER', 'సిన్నర్స్ (2025) · ట్రైలర్'), KY)
lab(S[22] - .05, S[23] - .1, T_('DUNE: PART THREE · TRAILER', 'డ్యూన్: పార్ట్ త్రీ · ట్రైలర్'), CY - 245 - 80)
lab(S[23] - .05, S[27] - .1, T_('VARANASI LAUNCH · HYDERABAD · T-SERIES', 'వారణాసి లాంచ్ · హైదరాబాద్ · T-సిరీస్'), CY - 304 - 80)
lab(S[27] - .05, kr - .1, T_('BAAHUBALI: THE BEGINNING (2015)', 'బాహుబలి: ద బిగినింగ్ (2015)'), CY - 230 - 80)
lab(kr - .05, kup - .1, T_('RRR (2022) · NETFLIX', 'RRR (2022) · నెట్‌ఫ్లిక్స్'), CY - 265 - 80)
lab(kup - .05, S[28] - .1, T_('BAAHUBALI: THE BEGINNING (2015)', 'బాహుబలి: ద బిగినింగ్ (2015)'), CY - 230 - 80)
lab(S[28] - .05, k28 - .1, T_('VARANASI LAUNCH · HYDERABAD', 'వారణాసి లాంచ్ · హైదరాబాద్'), CY - 240 - 80)
lab(k28 - .05, S[29] + .85, DEMO, KY - 40)
ASS = TMP + f'v4_{LG}.ass'
open(ASS, 'w').write(f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,{CAPN},{CS},&H00FFFFFF,&H00FFFFFF,&H00141312,&H80000000,0,0,0,0,100,100,0,0,1,6,2,5,0,0,0,1
Style: Kick,{CAPN},{50 if TE else 46},&H00E2EEF4,&H00E2EEF4,&H33141312,&H00000000,0,0,0,0,100,100,0,0,3,14,0,5,0,0,0,1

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

# ---------- sound
SFX = R + 'sfx/'; CAT = json.load(open(SFX + 'catalog.json')); SN = []
def snd(f, t, vol=0, ss=0, d=None, fi=.02, fo=.3, hit=False, lp=None):
    if hit: t -= CAT.get(os.path.basename(f).rsplit('.', 1)[0], {}).get('hit_at', 0)
    if t < 0: ss -= t; d = (d + t) if d else d; t = 0
    SN.append((f, t, vol, ss, d, fi, fo, lp))
sf = lambda n: SFX + CAT[n]['file'] if n in CAT else SFX + n
snd(sf('boom_impact'), .05, -9)
snd(sf('paper_slide'), S[2] - .05, -8); snd(sf('paper_slide'), S[3] - .02, -10); snd(sf('paper_slide'), S[4] - .02, -10)
snd(sf('tick'), S[5] + .05, -6); snd(sf('woosh_air'), S[7] - .05, -14, hit=True)
snd(sf('impact_trailer'), k_open + .25, -5, hit=True)
snd(sf('marker'), wd(10, 'శిఖరాలు' if TE else 'spires') - .2, -12)
snd(sf('mouse_click'), S[11] + .3, -10); snd(sf('mouse_click'), S[11] + .55, -10)
snd(sf('sub_knock'), kBo + .25, -5); snd(sf('mouse_click'), S[13] + .1, -11)
for kk in (k239, k190, k143): snd(sf('tick'), kk, -5)
snd(sf('sub_knock'), wd(16, 'అరవై' if TE else '67%'), -4); snd(sf('stamp'), S[19] + 1.0, -10)
snd(sf('woosh_deep'), S[21] - .3, -15); snd(sf('sub_knock'), k21, -6)
if SPE: snd(SPE, S[25] - .35, -3, ROAR, (S[26] - S[25]) + 1.2, .25, .8)
else: snd(sf('amb_crowd'), S[25] - .3, -8, 0, 2.5, .2, .8)
snd(sf('impact_big'), kopen + .3, -6, hit=True); snd(sf('mouse_click'), klike, -6)
MUS = R + 'music/before_the_world_wakes.mp3'; MOFF = 143.0 - kpeak
mstart = max(0.0, -MOFF); mss = max(0.0, MOFF)
N = int(round(END * FPS)); WAV = TMP + f'film_{LG}.wav'; inp = []; fl = []; k = 0
for f, t, vol, ss, d, fi, fo, lp in SN:
    dd = d or float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout) - ss; dd = min(dd, END - t)
    if dd < .05: continue
    inp += ['-ss', f'{ss:.3f}', '-t', f'{dd:.3f}', '-i', f]
    fl.append(f"[{k}:a]aresample=48000,aformat=channel_layouts=stereo" + (f",lowpass=f={lp}" if lp else '') + f",volume={vol}dB,afade=t=in:d={fi:.3f},afade=t=out:st={max(0, dd - fo):.3f}:d={fo:.3f},adelay={int(t * 1000)}:all=1[a{k}]"); k += 1
mlen = END - mstart
inp += ['-ss', f'{mss:.3f}', '-t', f'{mlen:.3f}', '-i', MUS]
fl.append(f"[{k}:a]aresample=48000,aformat=channel_layouts=stereo,volume=-11dB,afade=t=in:d=2.5,afade=t=out:st={max(0, mlen - 1.2):.2f}:d=1.2,adelay={int(mstart * 1000)}:all=1[a{k}]"); k += 1
fl.append(''.join(f'[a{i}]' for i in range(k)) + f"amix=inputs={k}:normalize=0:duration=longest,aresample=48000[bed]")
inp += ['-i', VOX]; fl.append(f"[{k}:a]aresample=48000,aformat=channel_layouts=stereo,apad,atrim=0:{N / FPS + 1:.3f},asplit[v][key]")
fl.append(f"[bed][key]sidechaincompress=threshold=0.03:ratio=4:attack=20:release=400[bd];[bd][v]amix=inputs=2:normalize=0:duration=longest,loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000,alimiter=limit=0.84:level=disabled,asetpts=N/SR/TB,apad,atrim=0:{N / FPS:.3f}[m]")
subprocess.run(['ffmpeg', '-v', 'error', '-y'] + inp + ['-filter_complex', ';'.join(fl), '-map', '[m]', WAV], check=True)
out = OUT + f'Varanasi_IMAX_{LG.upper()}_preview.mp4'
PR = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', WAV, '-vf', f"ass={ASS}:fontsdir={FD},format=yuv420p",
                       '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-maxrate', '12M', '-bufsize', '24M', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', '-shortest', out], stdin=subprocess.PIPE)
for i in range(N): PR.stdin.write(frame(i / FPS).tobytes())
PR.stdin.close(); PR.wait(); print(out, N, round(END, 2))
print('shots:', ' '.join(f'{n}:{a:.1f}' for n, a, b, f in SH))
