# Varanasi IMAX Short, v5 premium editorial revision (brief of Dec 21; v4 kept in edit_v4/).
# usage: python3 film.py te|en [still t1 t2 ...]      renders <OUT>/Varanasi_IMAX_<LG>_YT_v5.mp4 and _IG_v5_clean.mp4
import os, sys, csv, json, re, difflib, subprocess, glob, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

LG = sys.argv[1] if len(sys.argv) > 1 else 'te'; TE = LG == 'te'
STILL = [float(x) for x in sys.argv[3:]] if len(sys.argv) > 2 and sys.argv[2] == 'still' else []
W, H, FPS = 1080, 1920, 24
HERE = os.path.dirname(os.path.abspath(__file__)) + '/'; V = HERE + '../'; R = V + '../../'
A = '/home/claude/assets_in/raw/'; U = '/mnt/user-data/uploads/'; CAPD = '/home/claude/v4/caps/'; FONTS = '/home/claude/v5/fonts/'
TMP = '/tmp/v5/'; OUT = os.environ.get('OUT', TMP); os.makedirs(TMP, exist_ok=True)
T_ = lambda en, te: te if TE else en
ease = lambda u: (lambda x: x * x * x * (x * (6 * x - 15) + 10))(min(1, max(0, u)))
WARM, GOLD, DIM = (226, 238, 244), (95, 175, 212), (150, 160, 166)       # BGR: warm white, muted gold

# ---------- narration v5
S, E = {}, {}
for r in csv.DictReader(open(V + f'voice/line_times_v5_{LG}.csv')): S[int(r['line'])] = float(r['start']); E[int(r['line'])] = float(r['end'])
L = {int(a): b.strip() for a, b in (l.rstrip('\n').split('\t', 1) for l in open(V + f'script_{LG}_v5.txt') if l.strip())}
ORD = sorted(L); VOX = V + f'voice/vo_{LG}_v5.wav'
RAW = {}
for n, w, s, e in json.load(open(V + f'voice/words_{LG}_v5.json')):
    if not (w.startswith('[') or w.endswith(']')): RAW.setdefault(n, []).append((s, e, w))
nm = lambda w: re.sub(r'[^\w%.]', '', w.lower())
WT = {}
for n in ORD:
    dw = L[n].split(); src = RAW.get(n, []); st = [None] * len(dw); en = [None] * len(dw)
    for b in difflib.SequenceMatcher(None, [nm(q) for q in dw], [nm(x[2]) for x in src], autojunk=False).get_matching_blocks():
        for j in range(b.size): st[b.a + j], en[b.a + j] = src[b.b + j][0], src[b.b + j][1]
    known = [j for j in range(len(dw)) if st[j] is not None]
    for j in range(len(dw)):
        if st[j] is None:
            p = max([k for k in known if k < j], default=None); q = min([k for k in known if k > j], default=None)
            a = en[p] if p is not None else S[n]; b = st[q] if q is not None else E[n]; gap = [k for k in range(len(dw)) if (p is None or k > p) and (q is None or k < q)]
            i = gap.index(j); st[j] = a + (b - a) * i / len(gap); en[j] = a + (b - a) * (i + 1) / len(gap)
    WT[n] = [(st[j], en[j], dw[j]) for j in range(len(dw))]
def kw(n, key, k=0):
    m = [s for s, e, w in RAW.get(n, []) if key in w] or [s for s, e, w in WT[n] if key in w]
    return m[min(k, len(m) - 1)] if m else S[n]
END = E[ORD[-1]] + 1.35   # + logo

# ---------- sources
def first(p): g = sorted(glob.glob(p)); return g[0] if g else None
TR = A + '01-varanasi-imax-1.43-trailer-1080p.mp4'; EV = A + '02a-hyderabad-globetrotter-led-screen-crowd-SILENT-480p.mp4'
BAH = A + '03-baahubali-shivalingam-scene-hindi-720p.mp4'; RRR = A + '04-rrr-interval-animals-scene.mp4'
SIN = A + '05-sinners-imax-trailer2.mp4'; DUN = A + '06-dune-part-three-final-trailer.mp4'; PO = A + '07-varanasi-posters-rajamouli/'
SPE = first(U + 'YTDown_com_YouTube_Media_muuCXAlM7CU*.mp4'); MAG = first(U + 'YTDown_com_YouTube_Media_TJWLLrnH5gA*.mp4')
class Clip:
    def __init__(s, path, ss, crop, size, speed=1.0):
        vf = f'crop={crop},' + (f'setpts=PTS/{speed},' if speed != 1 else '') + f'fps={FPS},scale={size[0]}:{size[1]}:flags=lanczos'
        s.w, s.h = size; s.p = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', f'{ss:.3f}', '-i', path, '-an', '-vf', vf, '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], stdout=subprocess.PIPE)
        s.n = -1; s.last = np.zeros((s.h, s.w, 3), np.uint8)
    def at(s, k):
        while s.n < k:
            b = s.p.stdout.read(s.w * s.h * 3)
            if len(b) < s.w * s.h * 3: break
            s.last = np.frombuffer(b, np.uint8).reshape(s.h, s.w, 3); s.n += 1
        return s.last
    def close(s):
        try: s.p.kill()
        except Exception: pass
def grab(path, sec, crop, size):
    p = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{sec:.3f}', '-i', path, '-frames:v', '1', '-vf', f'crop={crop},scale={size[0]}:{size[1]}:flags=lanczos', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], capture_output=True)
    return np.frombuffer(p.stdout, np.uint8).reshape(size[1], size[0], 3).copy()
# formats: (path, crop, size). Every crop keeps >= 1 source pixel per output pixel (LAY-05).
TR143 = ('1544:1080:0:0', (1080, 755))
TRSQ = lambda x: (f'1080:1080:{x}:0', (1080, 1080))
SP169 = ('1920:1080:0:0', (1080, 608)); SPSQ = lambda x: (f'1080:1080:{x}:0', (1080, 1080))
RRRW = ('1920:880:0:110', (1080, 495)); RRRSQ = lambda x: (f'940:940:{x}:90', (940, 940))
BAHW = ('1280:544:0:88', (1080, 459)); EVW = ('854:480:0:0', (854, 480))
SINW = ('1920:696:0:192', (1080, 392)); DUNB = ('1920:872:0:104', (1080, 490)); DUNT = ('1080:872:420:104', (1080, 872))
MAGW = ('1190:511:90:80', (1080, 464))
def bg():
    y = np.linspace(0, 1, H)[:, None]; x = np.linspace(-1, 1, W)[None, :]
    g = 13 + 10 * np.exp(-((y - .42) ** 2) / .10) * np.exp(-(x ** 2) / 1.4)
    return np.dstack([g * .95, g, g * 1.06]).clip(0, 255).astype(np.uint8)
BG = bg()
def put(cv, pic, cy, a=1.0, x0=None):
    h, w = pic.shape[:2]; y0 = int(round(cy - h / 2)); x0 = (W - w) // 2 if x0 is None else x0
    if a >= .999: cv[y0:y0 + h, x0:x0 + w] = pic
    elif a > 0: cv[y0:y0 + h, x0:x0 + w] = cv2.addWeighted(pic, a, cv[y0:y0 + h, x0:x0 + w], 1 - a, 0)
    return y0
def matte(pic, r):
    h = pic.shape[0]; hv = min(h, int(round(pic.shape[1] / r))); y0 = (h - hv) // 2; return pic[y0:y0 + hv]
_ph = {}
def poster(name, path, u, z0, z1, fy=.4):
    if name not in _ph:
        im = cv2.imread(path); h, w = im.shape[:2]; s = max(W / w, H / h); _ph[name] = cv2.resize(im, (round(w * s), round(h * s)), interpolation=cv2.INTER_AREA)
    im = _ph[name]; z = z0 + (z1 - z0) * ease(u); h, w = im.shape[:2]
    return cv2.warpAffine(im, np.float32([[z, 0, W / 2 - z * w / 2], [0, z, H * fy - z * h * fy]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)

# ---------- typography (one system: Noto Sans Telugu SemiBold / Inter, warm white + muted gold, soft shadow)
F = dict(te_sb=FONTS + 'NotoTeluguSemiBold.ttf', te_md=FONTS + 'NotoTeluguMedium.ttf', te_bd=FONTS + 'NotoTeluguBold.ttf',
         en_sb=FONTS + 'Inter-SemiBold.otf', en_md=FONTS + 'Inter-Medium.otf', en_bd=FONTS + 'Inter-Bold.otf')
_tc = {}
def text_rgba(text, fk, px, col, track=0, shadow=.55):
    key = (text, fk, px, col, track, shadow)
    if key in _tc: return _tc[key]
    f = ImageFont.truetype(F[fk], px, layout_engine=ImageFont.Layout.RAQM); d0 = ImageDraw.Draw(Image.new('L', (1, 1)))
    if track:
        widths = [d0.textlength(c, font=f) for c in text]; tw = sum(widths) + track * (len(text) - 1)
    else: tw = d0.textlength(text, font=f)
    asc, desc = f.getmetrics(); pad = int(px * .5); im = Image.new('RGBA', (int(tw) + 2 * pad, asc + desc + 2 * pad), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    rgb = col[::-1] + (255,)
    if track:
        x = pad
        for c, w in zip(text, widths): d.text((x, pad), c, font=f, fill=rgb); x += w + track
    else: d.text((pad, pad), text, font=f, fill=rgb)
    if shadow:
        sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); sh.putalpha(im.split()[3].filter(ImageFilter.GaussianBlur(px * .08)).point(lambda v: int(v * shadow)))
        base = Image.new('RGBA', im.size, (0, 0, 0, 0)); base.alpha_composite(sh, (0, max(1, px // 30))); base.alpha_composite(im); im = base
    a = cv2.cvtColor(np.array(im), cv2.COLOR_RGBA2BGRA); _tc[key] = (a, pad); return _tc[key]
def over(cv, rgba, x0, y0, a=1.0):
    h, w = rgba.shape[:2]; x1, y1, x2, y2 = max(0, x0), max(0, y0), min(W, x0 + w), min(H, y0 + h)
    if x2 <= x1 or y2 <= y1 or a <= 0: return
    sub = rgba[y1 - y0:y2 - y0, x1 - x0:x2 - x0]; al = sub[:, :, 3:4].astype(np.float32) / 255 * a
    cv[y1:y2, x1:x2] = (cv[y1:y2, x1:x2].astype(np.float32) * (1 - al) + sub[:, :, :3] * al).astype(np.uint8)
def text(cv, s, fk, px, x, y, a=1.0, col=WARM, anchor='l', track=0, shadow=.55):
    im, pad = text_rgba(s, fk, px, col, track, shadow); w = im.shape[1] - 2 * pad
    x0 = int(x - pad) if anchor == 'l' else int(x - w / 2 - pad) if anchor == 'c' else int(x - w - pad)
    over(cv, im, x0, int(y - pad - px * .78), a)
LAB = 'te_md' if TE else 'en_md'
def label(cv, s, y, a=1.0, x=48):   # small source label, always the same place relative to the picture
    if a <= 0: return
    ov = cv.copy(); cv2.line(ov, (x, y - 13), (x + 26, y - 13), GOLD, 3, cv2.LINE_AA); cv[:] = cv2.addWeighted(ov, a, cv, 1 - a, 0)
    text(cv, s if TE else s.upper(), LAB, 36 if TE else 29, x + 38, y, a * .9, WARM, track=0 if TE else 3, shadow=.5)
def ratio_tag(cv, s, y, a=1.0, x=W - 48): text(cv, s, 'en_sb', 40, x, y, a, GOLD, anchor='r', shadow=.4)
def thin_box(cv, x0, y0, x1, y1, a=1.0, col=GOLD, t=2):
    ov = cv.copy(); L_ = 22
    for (px, py, dx, dy) in ((x0, y0, 1, 1), (x1, y0, -1, 1), (x0, y1, 1, -1), (x1, y1, -1, -1)):
        cv2.line(ov, (px, py), (px + dx * L_, py), col, t, cv2.LINE_AA); cv2.line(ov, (px, py), (px, py + dy * L_), col, t, cv2.LINE_AA)
    cv[:] = cv2.addWeighted(ov, a, cv, 1 - a, 0)
def dashed(cv, y, a=.6, col=WARM):
    ov = cv.copy()
    for x in range(0, W, 34): cv2.line(ov, (x, y), (x + 16, y), col, 2, cv2.LINE_AA)
    cv[:] = cv2.addWeighted(ov, a, cv, 1 - a, 0)

# ---------- shots
SH = []; _cl = {}
def shot(name, t0, t1, fn): SH.append((name, t0, t1, fn))
def vid(key, path, ss, fmt, cy, ratio=None, speed=1.0, after=None, lab=None, fade=0.0):
    crop, size = fmt
    def f(cv, t, u, k, t0):
        if key not in _cl: _cl[key] = Clip(path, ss, crop, size, speed)
        pic = _cl[key].at(k); r = ratio(t) if ratio else None
        p = matte(pic, r) if r else pic; y0 = put(cv, p, cy, a=ease((t - t0) / fade) if fade else 1.0)
        if lab: label(cv, lab, y0 - 26)
        if after: after(cv, t, r, y0, p.shape[0])
    return f
opn = lambda t0, d=.6, a=2.39, b=1.43: (lambda t: 1 / (1 / a + (1 / b - 1 / a) * ease((t - t0) / d)))
CYB = 800                                   # centre for 1.43/2.39 frames; square shots centre at 840 (300..1380)
LB_TR = T_('Varanasi · IMAX 1.43:1 trailer', 'వారణాసి · IMAX 1.43:1 ట్రైలర్'); LB_DEMO = T_('Varanasi IMAX trailer · our 2.39:1 crop', 'వారణాసి IMAX ట్రైలర్ · 2.39:1 క్రాప్ మాదే')
LB_EV = T_('Varanasi launch · Hyderabad', 'వారణాసి లాంచ్ · హైదరాబాద్'); LB_RJ = T_('S.S. Rajamouli · Globetrotter event', 'ఎస్.ఎస్. రాజమౌళి · గ్లోబ్‌ట్రాటర్ ఈవెంట్')

# 1. Hook (lines 1-4): poster, Mahesh glimpse, Hyderabad crowd tease, Rajamouli on video, the article, the one quote
k_rj = kw(1, 'రాజమౌళి' if TE else 'Rajam'); k_mb = kw(1, 'మహేష్' if TE else 'Mahesh')
POST = lambda cv, t, u, k, t0: cv.__setitem__(slice(None), poster('rudhra', PO + '07a-rudhra-poster.jpg', u, 1.0, 1.05, .38))
GLIMPSE = vid('glimpse', TR, 196.0, TRSQ(464), 840)
TEASE = vid('tease', SPE, 10.0, SPSQ(420), 840, lab=LB_EV)
RJ1 = vid('rj1', SPE, 43.4, SPSQ(450), 840, lab=LB_RJ)
if TE:
    shot('poster', 0, .95, POST); shot('glimpse', .95, 1.85, GLIMPSE); shot('tease', 1.85, k_rj - .05, TEASE); shot('rj1', k_rj - .05, S[2] - .05, RJ1)
else:
    shot('poster', 0, k_rj - .05, POST); shot('rj1', k_rj - .05, k_mb - .05, RJ1); shot('glimpse', k_mb - .05, k_mb + .75, GLIMPSE); shot('tease', k_mb + .75, S[2] - .05, TEASE)
WRAP = cv2.imread(CAPD + 'thewrap_header_1000x462.png')
def f_wrap(cv, t, u, k, t0):
    a = ease((t - t0) / .35); y = int(800 + 30 * (1 - ease((t - t0) / .5))); put(cv, WRAP, y, a)
    label(cv, 'TheWrap · ' + T_('Feb 6, 2026', 'ఫిబ్రవరి 6, 2026'), y - 231 - 26, a)
shot('wrap', S[2] - .05, S[3] - .05, f_wrap)
shot('rj2', S[3] - .05, S[4] - .05, vid('rj2', SPE, 57.4, SPSQ(450), 840, lab=LB_RJ))
k_q = kw(4, 'గమనించేలా' if TE else 'Let')
def q_after(cv, t, r, y0, h):
    a = ease((t - k_q + .25) / .4)
    if a <= 0: return
    yb = y0 + h
    text(cv, '“Let’s make it', 'en_sb', 70, 64, yb + 112, a); text(cv, 'noticeable.”', 'en_sb', 70, 64, yb + 196, a, GOLD)
    text(cv, 'S.S. RAJAMOULI · THEWRAP', 'en_md', 23, 68, yb + 250, a * .75, WARM, track=3)
shot('rj3', S[4] - .05, S[5] - .05, vid('rj3', SPE, 80.2, SP169, 690, after=q_after, lab=LB_RJ))
NOCAP = [(k_q - .25, S[5] - .05)]

# 2. First IMAX reveal (lines 5-10): the trishul in our 2.39 crop, then one continuous charge that opens to 1.43
k_open = kw(8, 'ఐమ్యాక్స్' if TE else 'IMAX')
def t239(cv, t, r, y0, h): ratio_tag(cv, '2.39:1', y0 - 26)
shot('trishul', S[5] - .05, S[7] - .05, vid('trishul', TR, 141.2, TR143, CYB, ratio=lambda t: 2.39, after=t239, lab=LB_DEMO))
def g_reveal(cv, t, r, y0, h):
    if t < k_open: ratio_tag(cv, '2.39:1', y0 - 26); label(cv, LB_DEMO, y0 - 26)
    elif t > k_open + 2.4:
        a = ease((t - k_open - 2.4) / .4); ratio_tag(cv, '1.43:1', y0 - 26, a); label(cv, LB_TR, y0 - 26, a)
SPIRES = [(14, 30, 150, 151), (352, 22, 488, 151)]   # spire tops above the 2.39 line in the 1080x755 frame (trailer 3:01.25)
REV0 = 171.65; FRZ_T = 181.25; FRZ = grab(TR, FRZ_T, *TR143)
k_sp = kw(10, 'శిఖరాలు' if TE else 'spires')
def f_reveal(cv, t, u, k, t0):
    if REV0 + (t - t0) < FRZ_T: vid('reveal', TR, REV0, TR143, CYB, ratio=opn(k_open), after=g_reveal)(cv, t, u, k, t0)
    else: y0 = put(cv, FRZ, CYB); ratio_tag(cv, '1.43:1', y0 - 26); label(cv, LB_TR, y0 - 26)
    y0 = CYB - 377
    if t > S[10] + .2: dashed(cv, y0 + 151, .5 * ease((t - S[10] - .2) / .4)); dashed(cv, y0 + 604, .5 * ease((t - S[10] - .2) / .4))
    if t > k_sp - .25:
        a = ease((t - k_sp + .25) / .35)
        for x0, ya, x1, yb in SPIRES: thin_box(cv, x0, y0 + ya, x1, y0 + yb, a)
        lt = T_('outside the 2.39:1 frame', '2.39:1 ఫ్రేమ్ బయట'); fk = 'te_sb' if TE else 'en_sb'; px = 34 if TE else 30
        tw_ = ImageFont.truetype(F[fk], px, layout_engine=ImageFont.Layout.RAQM).getlength(lt); cx = 770
        ov = cv.copy(); cv2.rectangle(ov, (int(cx - tw_ / 2 - 18), y0 + 64), (int(cx + tw_ / 2 + 18), y0 + 116), (16, 15, 14), -1); cv[:] = cv2.addWeighted(ov, .62 * a, cv, 1 - .62 * a, 0)
        text(cv, lt, fk, px, cx, y0 + 102, a, GOLD, anchor='c', shadow=0)
shot('reveal', S[7] - .05, S[12] - .05, f_reveal)
NOCAP.append((k_open - .02, S[10] - .05))

# 3. Director test (lines 12-13): the same source interval at the same width; A open from the start, B opens on the charge
kB = kw(12, 'ఇంకోదాంట్లో' if TE else 'other'); kBo = kw(12, 'దూసుకొచ్చే' if TE else 'charges')
def abtag(s):
    def g(cv, t, r, y0, h): text(cv, s, 'en_bd', 48, 48, y0 - 20, 1, GOLD); ratio_tag(cv, '2.39:1' if (r and r > 2) else '1.43:1', y0 - 26)
    return g
shot('verA', S[12] - .05, kB - .08, vid('verA', TR, 172.2, TR143, CYB, after=abtag('A')))
shot('verB', kB - .08, S[13] - .05, vid('verB', TR, 172.2, TR143, CYB, ratio=opn(kBo), after=abtag('B')))
SMW = 760; SMH = int(1080 * SMW / 1544)
def f_vote(cv, t, u, k, t0):
    for key, rat, cy, tag in (('vA', None, 540, 'A'), ('vB', opn(t0 + 1.2), 1100, 'B')):
        if key not in _cl: _cl[key] = Clip(TR, 172.9, '1544:1080:0:0', (SMW, SMH), 1.0)
        pic = _cl[key].at(k); r = rat(t) if rat else None; p = matte(pic, r) if r else pic; put(cv, p, cy)
        text(cv, tag, 'en_bd', 56, 80, cy + 20, 1, GOLD, anchor='c')
shot('vote', S[13] - .05, S[14] - .05, f_vote)

# 4. Aspect ratio (lines 14-16): live 1.43 shots; each ratio label appears only after its matte has settled
k239 = kw(15, 'టూ' if TE else '2.39'); k190 = kw(15, 'వన్', 0) if TE else kw(15, '1.90'); k143 = kw(15, 'వన్', 1) if TE else kw(15, '1.43')
def g14(cv, t, r, y0, h):
    t0 = S[14] - .05; a = ease((t - t0 - .3) / .5); ov = cv.copy(); yt = y0 + 44
    for x2 in (46, W - 46): cv2.arrowedLine(ov, (W // 2, yt), (x2, yt), GOLD, 3, cv2.LINE_AA, tipLength=.03)
    for y2 in (y0 + 96, y0 + h - 30): cv2.arrowedLine(ov, (64, CYB), (64, y2), GOLD, 3, cv2.LINE_AA, tipLength=.05)
    cv[:] = cv2.addWeighted(ov, a, cv, 1 - a, 0)
    text(cv, T_('width', 'వెడల్పు'), 'te_sb' if TE else 'en_sb', 46, W // 2, yt - 18, a, WARM, anchor='c'); text(cv, T_('height', 'ఎత్తు'), 'te_sb' if TE else 'en_sb', 46, 96, CYB + 14, a)
shot('ice', S[14] - .05, S[15] - .05, vid('ice', TR, 44.3, TR143, CYB, after=g14, lab=LB_TR))
D = .55
def r15(t):
    if t < k190: return 2.39
    if t < k143: return 1 / (1 / 2.39 + (1 / 1.90 - 1 / 2.39) * ease((t - k190) / D))
    return 1 / (1 / 1.90 + (1 / 1.43 - 1 / 1.90) * ease((t - k143) / D))
def g15(cv, t, r, y0, h):
    for kk, s, nxt in ((k239 - .3, '2.39:1', k190), (k190 + D, '1.90:1', k143), (k143 + D, '1.43:1', 1e9)):
        if kk <= t < nxt: text(cv, s, 'en_sb', 96, W // 2, 330, ease((t - kk) / .25), WARM, anchor='c')
shot('battle', S[15] - .05, S[16] - .05, vid('battle', TR, 118.0, TR143, CYB, ratio=r15, after=g15, lab=LB_TR))
RF = grab(TR, 176.0, *TR143); k67 = kw(16, 'అరవై' if TE else '67')
def f_67(cv, t, u, k, t0):
    y0 = put(cv, RF, CYB); a = ease((t - k67 + .1) / .35); label(cv, LB_TR, y0 - 26)
    dashed(cv, y0 + 151, .6); dashed(cv, y0 + 604, .6)
    ov = cv.copy(); cv2.rectangle(ov, (0, y0), (W, y0 + 151), GOLD, -1); cv2.rectangle(ov, (0, y0 + 604), (W, y0 + 755), GOLD, -1); cv[:] = cv2.addWeighted(ov, .16 * a, cv, 1 - .16 * a, 0)
    text(cv, '+67%', 'en_bd', 150, W // 2, 250, a, GOLD, anchor='c')
    text(cv, T_('MORE PICTURE · same width, 2.39:1 → 1.43:1', 'ఎక్కువ బొమ్మ · ఒకే వెడల్పు, 2.39:1 vs 1.43:1'), 'te_md' if TE else 'en_md', 34 if TE else 28, W // 2, 330, a * .9, WARM, anchor='c')
shot('more', S[16] - .05, S[17] - .05, f_67)

# 5. Remaster (lines 17-20)
shot('imaxch', S[17] - .05, S[18] - .05, vid('imaxch', TR, 21.4, TR143, CYB, lab=T_('IMAX official channel · 1.43:1 trailer', 'IMAX అధికారిక ఛానల్ · 1.43:1 ట్రైలర్')))
shot('remaster', S[18] - .05, S[19] - .05, vid('remaster', TR, 63.2, TR143, CYB, lab=LB_TR))
def f_norec(cv, t, u, k, t0):
    y0 = put(cv, FRZ, CYB); a = ease((t - t0 - .6) / .5)
    for ya, yb in ((y0, y0 + 151), (y0 + 604, y0 + 755)):
        ov = cv.copy(); cv2.rectangle(ov, (0, ya), (W, yb), (22, 21, 20), -1)
        for x in range(-300, W, 30): cv2.line(ov, (x, yb), (x + (yb - ya), ya), (52, 52, 56), 2, cv2.LINE_AA)
        cv[:] = cv2.addWeighted(ov, .92 * a, cv, 1 - .92 * a, 0)
    text(cv, T_('Never recorded?', 'రికార్డ్ చేయకపోతే?'), 'te_sb' if TE else 'en_sb', 52, W // 2, y0 + 96, a, WARM, anchor='c')
    label(cv, T_('Hypothetical example', 'ఊహాత్మక ఉదాహరణ'), y0 - 26, a)
shot('norec', S[19] - .05, S[20] - .05, f_norec)
shot('filmedfor', S[20] - .05, S[21] - .05, vid('filmedfor', TR, 209.0, TR143, CYB, speed=.62))

# 6. Sinners and Dune (lines 21-22)
k21 = kw(21, 'తెరుచుకుంటుంది' if TE else 'opens')
def g_sin(cv, t, r, y0, h):
    if t > k21 - .2:
        a = ease((t - k21 + .2) / .4); hv = int(392 + (755 - 392) * ease((t - k21 + .2) / .8)); ov = cv.copy()
        cv2.rectangle(ov, (4, CYB - hv // 2), (W - 5, CYB + hv // 2), GOLD, 2, cv2.LINE_AA); cv[:] = cv2.addWeighted(ov, a, cv, 1 - a, 0)
        label(cv, T_('Illustration · IMAX frame size, not the film\'s footage', 'ఉదాహరణ గ్రాఫిక్ · IMAX ఫ్రేమ్ సైజు, సినిమా ఫుటేజ్ కాదు'), CYB + hv // 2 + 52, a)
shot('sinners', S[21] - .05, S[22] - .05, vid('sinners', SIN, 22.0, SINW, CYB, after=g_sin, lab=T_('Sinners (2025) · trailer', 'సిన్నర్స్ (2025) · ట్రైలర్')))
kdun = kw(22, 'యాక్షన్' if TE else 'full')
LB_D = T_('Dune: Part Three · trailer', 'డ్యూన్: పార్ట్ త్రీ · ట్రైలర్')
shot('dune1', S[22] - .05, kdun - .08, vid('dune1', DUN, 0.5, DUNB, CYB, ratio=lambda t: 2.39, lab=LB_D))
shot('dune2', kdun - .08, S[23] - .05, vid('dune2', DUN, 75.5, DUNT, CYB, lab=LB_D))

# 7. Hyderabad (lines 23-26): real aerial, the real LED band -> full screen, the crowd, Rajamouli
k_band = kw(24, 'ముందు' if TE else 'First'); k_full = kw(24, 'ఒక్కసారిగా' if TE else 'whole')
shot('aerial', S[23] - .05, S[24] - .05, vid('aerial', SPE, 52.2, SPSQ(420), 840, lab=LB_EV))
shot('led1', S[24] - .05, k_band - .1, vid('led1', SPE, 28.5, SPSQ(420), 840, lab=LB_EV))
shot('led2', k_band - .1, S[25] - .6, vid('led2', EV, 131.0 - (k_full - (k_band - .1)), EVW, CYB, lab=T_('Varanasi launch · Hyderabad · 480p source', 'వారణాసి లాంచ్ · హైదరాబాద్ · 480p సోర్స్')))
shot('crowd', S[25] - .6, S[26] - .05, vid('crowd', SPE, 538.3, SPSQ(420), 840, lab=LB_EV))
shot('rjstage', S[26] - .05, S[27] - .05, vid('rjstage', SPE, 23.2, SPSQ(450), 840, lab=LB_RJ))

# 8. Baahubali and RRR (line 27)
k_sl = kw(27, 'శివలింగాన్ని' if TE else 'shivalinga'); k_lift = kw(27, 'ఎత్తినప్పుడు' if TE else 'Bahubali'); k_rrr = kw(27, 'RRR' if TE else 'Bhim')
k_leap = kw(27, 'జంతువులతో' if TE else 'animals'); k_mus = kw(27, 'మ్యూజిక్' if TE else 'music'); k_cam = kw(27, 'కెమెరా' if TE else 'camera'); k_we = kw(27, 'మనం' if TE else 'We')
LB_B = T_('Baahubali: The Beginning (2015)', 'బాహుబలి: ద బిగినింగ్ (2015)'); LB_R = T_('RRR (2022) · Netflix', 'RRR (2022) · నెట్‌ఫ్లిక్స్')
shot('b_strain', S[27] - .05, k_sl - .3, vid('b_strain', BAH, 171.0, BAHW, CYB, lab=LB_B))
shot('b_rise', k_sl - .3, k_lift + .15, vid('b_rise', BAH, 180.4, BAHW, CYB, lab=LB_B))
shot('b_lift', k_lift + .15, k_rrr - .08, vid('b_lift', BAH, 185.5, BAHW, CYB, lab=LB_B))
shot('r_bheem', k_rrr - .08, k_leap - .05, vid('r_bheem', RRR, 47.6, RRRSQ(380), 840, lab=LB_R))
shot('r_leap', k_leap - .05, k_mus - .05, vid('r_leap', RRR, 34.0, RRRSQ(450), 840, lab=LB_R))
shot('r_pour', k_mus - .05, k_cam - .05, vid('r_pour', RRR, 57.5, RRRW, CYB, lab=LB_R))
shot('b_up', k_cam - .05, k_we - .05, vid('b_up', BAH, 190.3, BAHW, CYB, lab=LB_B))
shot('seats', k_we - .05, S[28] - .05, vid('seats', EV, 210.0, EVW, CYB, lab=LB_EV))

# 9. Payoff (line 28): the event builds into Mahesh; the frame opens on the word, then picture and sound only
k28 = kw(28, 'మరి' if TE else 'So'); k28o = kw(28, 'ఒక్కసారిగా' if TE else 'burst')
pmid = (S[28] - .05 + k28 - .05) / 2
shot('p_led', S[28] - .05, pmid, vid('p_led', SPE, 283.0, SPSQ(420), 840, lab=LB_EV))
shot('p_crowd', pmid, k28 - .05, vid('p_crowd', SPE, 543.1, SPSQ(420), 840, lab=LB_EV))
def g_pay(cv, t, r, y0, h):
    if t < k28o - .15: label(cv, T_('Imagined example · not a real Varanasi scene', 'ఊహాత్మక ఉదాహరణ · వారణాసిలో నిజమైన సీన్ కాదు'), y0 - 26)
shot('payoff', k28 - .05, S[31] - .05, vid('payoff', TR, 153.2, TR143, CYB, ratio=opn(k28o - .05, .7), after=g_pay))
NOCAP.append((k28o - .05, S[31] - .05))

# 10. Ending (line 31): iconic moments under the one comment question, then the WHY? logo
seq = [('e_b', BAH, 195.4, BAHW, LB_B), ('e_r', RRR, 37.6, RRRW, LB_R), ('e_m', MAG, 812.0, MAGW, T_('Magadheera (2009)', 'మగధీర (2009)'))]
dt = (E[31] - S[31] + .3) / 3
for i, (key, p, ss, fm, lb) in enumerate(seq): shot(key, S[31] - .05 + i * dt, S[31] - .05 + (i + 1) * dt, vid(key, p, ss, fm, CYB, lab=lb))
LOGO = cv2.resize(cv2.imread(R + f"brand/avatars/{'why_telugu_profile_2160.png' if TE else 'why_profile_2160.png'}"), (520, 520), interpolation=cv2.INTER_AREA)
_lbg = np.median(LOGO[:12, :12].reshape(-1, 3), 0); LA = np.clip(np.abs(LOGO.astype(np.int16) - _lbg).max(2) / 38.0, 0, 1)[:, :, None]
def f_logo(cv, t, u, k, t0):
    a = ease((t - t0) / .35); y0 = 860 - 260; x0 = (W - 520) // 2; sub = cv[y0:y0 + 520, x0:x0 + 520].astype(np.float32)
    cv[y0:y0 + 520, x0:x0 + 520] = (sub * (1 - LA * a) + LOGO * (LA * a)).astype(np.uint8)
shot('logo', S[31] - .05 + 3 * dt, END, f_logo)

def frame(t):
    cv = BG.copy()
    for n, a, b, f in SH:
        if a <= t < b: f(cv, t, (t - a) / max(.01, b - a), int(round((t - a) * FPS)), a); break
    for n, a, b, f in SH:
        if b < t - .5 and n in _cl: _cl.pop(n).close()
    return cv

# ---------- captions: short phrases, max two lines, gold only on key words (ASS, libass shaping)
ts = lambda x: f"{int(x // 3600)}:{int(x % 3600 // 60):02d}:{x % 60:05.2f}"
CF = F['te_sb'] if TE else F['en_sb']; CN = 'NotoTeluguSemiBold' if TE else 'Inter SemiBold'; CS = 84 if TE else 80   # LAY-02 minimum sizes, semibold per the v5 brief
_cf = ImageFont.truetype(CF, 100, layout_engine=ImageFont.Layout.RAQM); _as = sum(_cf.getmetrics()); tw = lambda q: _cf.getlength(q) * CS / _as
KEY = set(nm(x) for x in (['IMAX', 'రాజమౌళి', 'వారణాసి', 'రుద్ర', 'గమనించేలా', 'శిఖరాలు', 'అరవై', 'ఏడు', 'శాతం', 'బాహుబలిలో', 'RRR', 'బాబు', 'ఎంట్రీకి', 'ఒక్కసారిగా', 'LED', 'జనం', 'ఆస్పెక్ట్', 'రేషియో', 'సిన్నర్స్‌లో', 'డ్యూన్', 'పిచ్చెక్కిపోయేదో...']
                               if TE else ['IMAX', 'Rajamouli', 'Varanasi', 'Rudhra', 'noticeable."', 'spires', '67%', 'Baahubali...', 'RRR', 'Mahesh', 'Babu\'s', 'LED', 'crowd', 'aspect', 'ratio.', 'Sinners,', 'Dune:', 'roared.']))
EV_ = []
for n in ORD:
    ws = WT[n]; blocks = []; cur = []
    for i, w in enumerate(ws):
        cur.append(w); s = ' '.join(x[2] for x in cur)
        brk = w[2][-1] in '.?!,' or w[2].endswith('...') or len(cur) >= 5 or tw(s) > 1700 or (i + 1 < len(ws) and ws[i + 1][0] - w[1] > .5)
        if brk: blocks.append(cur); cur = []
    if cur: blocks.append(cur)
    merged = []
    for b in blocks:   # merge very short blocks into the previous one when it still fits two lines
        if merged and len(b) == 1 and len(merged[-1]) < 4 and tw(' '.join(x[2] for x in merged[-1] + b)) < 1600 and b[0][0] - merged[-1][-1][1] < .4: merged[-1] += b
        else: merged.append(b)
    for i, b in enumerate(merged):
        a = b[0][0] - .05; z = merged[i + 1][0][0] - .04 if i + 1 < len(merged) else min(E[n] + .3, (S[ORD[ORD.index(n) + 1]] - .08) if n != ORD[-1] else END)
        words = [x[2] for x in b]; lines = [words]
        if tw(' '.join(words)) > 820:
            best = min(range(1, len(words)), key=lambda j: abs(tw(' '.join(words[:j])) - tw(' '.join(words[j:]))))
            lines = [words[:best], words[best:]]
        hl = False; out = []
        for ln in lines:
            o = []
            for w in ln:
                if nm(w) in KEY and not hl: o.append('{\\c&H005FAFD4&}' + w + '{\\c&H00E2EEF4&}'); hl = True
                else: o.append(w)
            out.append(' '.join(o))
        for w0, w1 in NOCAP:   # the picture plays alone there
            if a < w0 < z: z = w0 - .02
            elif a < w1 < z: a = w1 + .02
            elif w0 <= a and z <= w1: z = a
        if z - a > .25: EV_.append(f"Dialogue: 2,{ts(a)},{ts(z)},Cap,,0,0,0,,{{\\an2\\pos(540,1520)\\fad(80,60)}}{'\\N'.join(out)}")
ASS = TMP + f'v5_{LG}.ass'
open(ASS, 'w').write(f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,{CN},{CS},&H00E2EEF4,&H00E2EEF4,&H00141312,&H8C000000,0,0,0,0,100,100,0,0,1,1.6,2.4,2,0,0,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
""" + '\n'.join(EV_) + '\n')
subprocess.run(f"cp -n {FONTS}*.ttf {FONTS}*.otf {TMP} 2>/dev/null", shell=True)

if STILL:
    ims = []
    for i, t in enumerate(STILL):
        cv2.imwrite(TMP + '_f.png', frame(t))
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-loop', '1', '-t', '0.2', '-i', TMP + '_f.png', '-vf', f"setpts=PTS+{t}/TB,ass={ASS}:fontsdir={FONTS},scale=360:-1", '-frames:v', '1', TMP + f'_s{i}.png'])
        im = cv2.imread(TMP + f'_s{i}.png'); cv2.putText(im, f'{t:.1f}', (8, 22), cv2.FONT_HERSHEY_SIMPLEX, .6, (0, 255, 255), 1); ims.append(im)
        for c in list(_cl): _cl.pop(c).close()
    rows = [np.hstack(ims[i:i + 6] + [np.zeros_like(ims[0])] * (6 - len(ims[i:i + 6]))) for i in range(0, len(ims), 6)]
    cv2.imwrite(TMP + f'stills_{LG}.jpg', np.vstack(rows), [1, 85]); print(TMP + f'stills_{LG}.jpg'); sys.exit()

# ---------- sound: separate stems, explicit automation, real recordings only
SR = 48000; N = int(round(END * FPS)); NS = int(END * SR) + SR
def dec(path, ss=0, d=None, ch=2):
    cmd = ['ffmpeg', '-v', 'error', '-ss', f'{ss:.3f}'] + (['-t', f'{d:.3f}'] if d else []) + ['-i', path, '-vn', '-ac', str(ch), '-ar', str(SR), '-f', 'f32le', '-']
    return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32).reshape(-1, ch).copy()
def env(keys):   # keys: [(t, dB)] -> per-sample gain
    k = sorted(keys); t = np.arange(NS) / SR; return 10 ** (np.interp(t, [a for a, b in k], [b for a, b in k]) / 20)
voice = np.zeros((NS, 2), np.float32); v = dec(VOX); voice[:len(v)] = v[:NS]
# voice activity for ducking (smoothed)
va = np.abs(voice[:, 0]); blk = SR // 50; nb = NS // blk; vb = va[:nb * blk].reshape(nb, blk).mean(1) > .004
vs = np.zeros(nb); a_ = 0
for i in range(nb): a_ = max(a_ * .965, 1.0) if vb[i] else a_ * .965; vs[i] = min(1, a_)
duck = 10 ** (-5.0 * np.repeat(vs, blk)[:NS] / 20); duck = np.concatenate([duck, np.ones(NS - len(duck))])
MUS = R + 'music/before_the_world_wakes.mp3'; SURGE = 143.0; XF = S[23] - 2.5
mB_off = SURGE - k28o                                  # file time = t + mB_off for part B, so the surge lands on the payoff opening
mA = dec(MUS, 0, XF + 3); mB = dec(MUS, XF + mB_off, END - XF + 1)
music = np.zeros((NS, 2), np.float32); na = min(len(mA), NS); music[:na] += mA[:na] * np.clip((XF + 3 - np.arange(na) / SR) / 3, 0, 1)[:, None] ** .5
i0 = int(XF * SR); nb_ = min(len(mB), NS - i0); music[i0:i0 + nb_] += mB[:nb_] * np.clip((np.arange(nb_) / SR) / 3, 0, 1)[:, None] ** .5
# music gain (dB on the file) per beat; under narration the bed sits ~22 LU below the voice (v4 was ~15-16 LU below)
K = [(0, -24), (1.0, -19), (S[5], -19), (S[7], -18), (S[8] + .2, -20), (k_open - .45, -40), (k_open, -3), (k_open + 1.9, -4), (S[10] + .4, -19),
     (S[12], -20), (S[21], -19), (S[23], -19), (k_band, -20), (k_full - .3, -34), (k_full, -2), (S[25] - .1, -3), (S[26], -18), (S[27], -17),
     (k_mus, -17), (k_mus + .6, -9), (k_we + .4, -9), (S[28], -19), (k28, -19), (k28o - .4, -32), (k28o, 1), (k28o + 3.0, 0),
     (S[31], -16), (END - 1.2, -10), (END, -40)]
music *= (env(K) * duck)[:, None]
fx = np.zeros((NS, 2), np.float32); amb = np.zeros((NS, 2), np.float32)
SFX = R + 'sfx/'; CAT = json.load(open(SFX + 'catalog.json'))
def add(buf, name, t, db, ss=0, d=None, fi=.02, fo=.3, hit=True):
    f = SFX + (CAT[name]['file'] if name in CAT else name); h = (CAT.get(name, {}).get('hit_at') or 0) if hit else 0
    x = dec(f, ss, d); t = t - h
    if t < 0: x = x[int(-t * SR):]; t = 0
    n = len(x); g = np.ones(n, np.float32); fi_, fo_ = int(fi * SR), int(fo * SR)
    if fi_: g[:fi_] *= np.linspace(0, 1, fi_)
    if fo_ and n > fo_: g[-fo_:] *= np.linspace(1, 0, fo_)
    i = int(t * SR); n = min(n, NS - i); buf[i:i + n] += x[:n] * (g[:n] * 10 ** (db / 20))[:, None]
add(fx, 'boom_impact', .05, -12)
add(fx, 'paper_slide', S[2] - .05, -15, hit=False)
add(fx, 'sub_knock', k_q, -11, hit=False)
add(amb, 'wind_ambience.wav', S[6] - .3, -17, 4, S[12] - S[6] + .3, .8, 1.2, hit=False)
add(amb, 'amb/horses.mp3', S[7] - .2, -15, 0, k_open + 1.8 - S[7], .6, 1.2, hit=False)
add(fx, 'boom_distant', S[8] + .2, -14, hit=False)
add(fx, 'impact_trailer', k_open + .08, -4)
add(fx, 'tick', k_sp, -16, hit=False); add(fx, 'sub_knock', kBo + .15, -9, hit=False)
for kk in (k239 - .3, k190 + D, k143 + D): add(fx, 'tick', kk, -12, hit=False)
add(fx, 'sub_knock', k67, -7, hit=False); add(fx, 'paper_slide', S[19] + .6, -17, hit=False)
add(fx, 'boom_impact', k_full, -9); add(fx, 'boom_distant', k_leap, -9, hit=False); add(fx, 'woosh_deep', k_cam - .1, -18, hit=False)
add(amb, 'wind_ambience.wav', k28 - .2, -19, 10, k28o - k28 + 3, .8, 1.5, hit=False)
add(fx, 'impact_big', k28o + .05, -3)
add(fx, 'sub_knock', S[31] - .05 + 3 * dt, -14, hit=False)
def write_mix(path, with_music):
    mix = voice + fx + amb + (music if with_music else 0)
    tmp = TMP + '_mix.f32'; mix[:int(END * SR)].astype(np.float32).tofile(tmp)
    r = subprocess.run(['ffmpeg', '-hide_banner', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', tmp, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
    I = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1]); g = -14.0 - I
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', tmp, '-af', f'volume={g:.2f}dB,alimiter=limit=0.82:attack=3:release=60:level=disabled', '-ar', '48000', path], check=True)
    print('mix', os.path.basename(path), 'pre-norm I', I, 'gain', round(g, 2))
if os.environ.get('STEMS'):
    for nm_, x in (('voice', voice), ('music', music), ('fx', fx), ('amb', amb)):
        x[:int(END * SR)].astype(np.float32).tofile(TMP + f'_st.f32'); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', TMP + '_st.f32', TMP + f'stem_{LG}_{nm_}.wav'], check=True)
    sys.exit()
WAV_YT = TMP + f'mix_{LG}_yt.wav'; WAV_IG = TMP + f'mix_{LG}_ig_clean.wav'
write_mix(WAV_YT, True); write_mix(WAV_IG, False)
VID = TMP + f'pic_{LG}.mp4'
PR = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-vf', f"ass={ASS}:fontsdir={FONTS},format=yuv420p",
                       '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-maxrate', '14M', '-bufsize', '28M', VID], stdin=subprocess.PIPE)
for i in range(N): PR.stdin.write(frame(i / FPS).tobytes())
PR.stdin.close(); PR.wait()
for wav, tag in ((WAV_YT, 'YT_v5'), (WAV_IG, 'IG_v5_clean')):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', VID, '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-shortest', '-movflags', '+faststart', OUT + f'Varanasi_IMAX_{LG.upper()}_{tag}.mp4'], check=True)
print('done', round(END, 2), 'frames', N); print('shots:', ' '.join(f'{n}:{a:.1f}' for n, a, b, f in SH))
