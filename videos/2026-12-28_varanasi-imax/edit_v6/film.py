# Varanasi IMAX Short, v6 final (director review of Dec 21; v4 and v5 kept in edit_v4/, edit_v5/).
# usage: python3 film.py te|en [still t1 t2 ...]   renders <OUT>/Varanasi_IMAX_<LG>_IG_v6_film-audio.mp4, _YT_v6.mp4, _clean_v6_backup.mp4
import os, sys, csv, json, re, difflib, subprocess, glob, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

LG = sys.argv[1] if len(sys.argv) > 1 else 'te'; TE = LG == 'te'
STILL = [float(x) for x in sys.argv[3:]] if len(sys.argv) > 2 and sys.argv[2] == 'still' else []
W, H, FPS = 1080, 1920, 24
HERE = os.path.dirname(os.path.abspath(__file__)) + '/'; V = HERE + '../'; R = V + '../../'
A = '/home/claude/assets_in/raw/'; U = '/mnt/user-data/uploads/'; CAPD = '/home/claude/v4/caps/'; FONTS = '/home/claude/v5/fonts/'
TMP = '/tmp/v6/'; OUT = os.environ.get('OUT', TMP); os.makedirs(TMP, exist_ok=True)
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
if not TE:
    # English: the old transcript words sit one word off at some line ends ("...ratio. Many | films"), so align the whole script
    # against the whole transcript at once, snap unmatched words to the next voice onset, and take each line's real end from the audio
    _v = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', VOX, '-ac', '1', '-ar', '8000', '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)
    _db = np.array([20 * np.log10(np.sqrt((_v[i * 400:(i + 1) * 400] ** 2).mean()) + 1e-9) for i in range(len(_v) // 400)])   # 50 ms
    loud = lambda a_, b_: [i / 20 for i in range(int(a_ * 20), min(len(_db), int(b_ * 20))) if _db[i] > -30]
    allraw = sorted(x for n in RAW for x in RAW[n]); sw = [(n, w) for n in ORD for w in L[n].split()]
    tm = [None] * len(sw)
    for b_ in difflib.SequenceMatcher(None, [nm(w) for n, w in sw], [nm(x[2]) for x in allraw], autojunk=False).get_matching_blocks():
        for j in range(b_.size): tm[b_.a + j] = allraw[b_.b + j][:2]
    j = 0
    while j < len(sw):
        if tm[j] is None:
            q = j
            while q < len(sw) and tm[q] is None: q += 1
            a_ = tm[j - 1][1] if j else 0.0; b_ = tm[q][0] if q < len(sw) else len(_v) / 8000
            on = loud(a_ + .05, b_); a_ = on[0] if on else a_
            for i in range(j, q): tm[i] = (a_ + (b_ - a_) * (i - j) / (q - j), a_ + (b_ - a_) * (i - j + 1) / (q - j))
            j = q
        else: j += 1
    WT = {n: [] for n in ORD}
    for (n, w), (s_, e_) in zip(sw, tm): WT[n].append((s_, e_, w))
    for i, n in enumerate(ORD):
        S[n] = WT[n][0][0]; nxt = WT[ORD[i + 1]][0][0] if i + 1 < len(ORD) else len(_v) / 8000
        on = loud(WT[n][-1][0], nxt - .05); E[n] = max(WT[n][-1][1], on[-1] + .05) if on else WT[n][-1][1]
    END = E[ORD[-1]] + 2.0
def kw(n, key, k=0):
    if TE: m = [s for s, e, w in RAW.get(n, []) if key in w] or [s for s, e, w in WT[n] if key in w]
    else: m = [s for s, e, w in WT[n] if key in w] or [s for s, e, w in RAW.get(n, []) if key in w]
    return m[min(k, len(m) - 1)] if m else S[n]
END = E[ORD[-1]] + 2.0    # + outro back to the opening poster (loop)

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
BAHW = ('1080:544:100:88', (1080, 544)); EVW = ('854:480:0:0', (854, 480))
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
CYB = 800; CSQ = 820                         # centres: 1.43/2.39 frames 800, square shots 820 (280..1360)
EV2 = A + '02b-hyderabad-varanasi-title-reveal-crowd-SILENT-480p.mp4'
LB_DEMO = T_('Varanasi IMAX trailer · our 2.39:1 crop', 'వారణాసి IMAX ట్రైలర్ · 2.39:1 క్రాప్ మాదే')
LB_EV = T_('Varanasi launch · Hyderabad', 'వారణాసి లాంచ్ · హైదరాబాద్'); LB_RJ = T_('S.S. Rajamouli · Globetrotter event', 'ఎస్.ఎస్. రాజమౌళి · గ్లోబ్‌ట్రాటర్ ఈవెంట్')

# 1. Hook (lines 1-4): poster, Mahesh glimpse, Hyderabad crowd tease, Rajamouli on video, the article, the one quote
k_rj = kw(1, 'రాజమౌళి' if TE else 'Rajam'); k_mb = kw(1, 'మహేష్' if TE else 'Mahesh')
POST = lambda cv, t, u, k, t0: cv.__setitem__(slice(None), poster('rudhra', PO + '07a-rudhra-poster.jpg', u, 1.0, 1.05, .38))
GLIMPSE = vid('glimpse', TR, 196.0, TRSQ(464), CSQ)
TEASE = vid('tease', SPE, 10.0, SPSQ(420), CSQ, lab=LB_EV)
RJ1 = vid('rj1', SPE, 43.4, SPSQ(450), CSQ, lab=LB_RJ)
P_END = .95 if TE else k_rj - .05
if TE:
    shot('poster', 0, P_END, POST); shot('glimpse', .95, 1.85, GLIMPSE); shot('tease', 1.85, k_rj - .05, TEASE); shot('rj1', k_rj - .05, S[2] - .05, RJ1)
else:
    shot('poster', 0, P_END, POST); shot('rj1', k_rj - .05, k_mb - .05, RJ1); shot('glimpse', k_mb - .05, k_mb + .75, GLIMPSE); shot('tease', k_mb + .75, S[2] - .05, TEASE)
WRAP = cv2.imread(CAPD + 'thewrap_header_1000x462.png')
def f_wrap(cv, t, u, k, t0):
    a = ease((t - t0) / .35); y = int(800 + 30 * (1 - ease((t - t0) / .5))); put(cv, WRAP, y, a)
    label(cv, 'TheWrap · ' + T_('Feb 6, 2026', 'ఫిబ్రవరి 6, 2026'), y - 231 - 26, a)
shot('wrap', S[2] - .05, S[3] - .05, f_wrap)
shot('rj2', S[3] - .05, S[4] - .05, vid('rj2', SPE, 57.4, SPSQ(450), CSQ))
k_q = kw(4, 'గమనించేలా' if TE else 'Let')
QG = np.linspace(0, 1, 380)[:, None, None] ** 1.6
def q_after(cv, t, r, y0, h):
    a = ease((t - k_q + .25) / .4)
    if a <= 0: return
    yb = y0 + h; sub = cv[yb - 380:yb].astype(np.float32); cv[yb - 380:yb] = (sub * (1 - .72 * a * QG)).astype(np.uint8)
    text(cv, '“Let’s make it', 'en_sb', 72, 64, yb - 172, a); text(cv, 'noticeable.”', 'en_sb', 72, 64, yb - 86, a, GOLD)
    text(cv, 'S.S. RAJAMOULI · THEWRAP', 'en_md', 24, 68, yb - 34, a * .8, WARM, track=3)
shot('rj3', S[4] - .05, S[5] - .05, vid('rj3', SPE, 80.2, SPSQ(450), CSQ, after=q_after))
NOCAP = [(k_q - .25, S[5] - .05)]

# 2. First IMAX reveal (lines 5-10): the trishul in our 2.39 crop, then the charge in sync with the trailer, opening on the
#    trailer's hit (3:58.65), a 0.4x ramp after the hit, and a short explanatory hold on the last frame
k_open = kw(8, 'ఐమ్యాక్స్' if TE else 'IMAX')
def t239(cv, t, r, y0, h): ratio_tag(cv, '2.39:1', y0 - 26)
shot('trishul', S[5] - .05, S[7] - .05, vid('trishul', TR, 141.2, TR143, CYB, ratio=lambda t: 2.39, after=t239, lab=LB_DEMO))
HIT1 = 178.65; RAMP_AT = 179.40; RAMP_END = 181.36; SLOW = 2.5
REV0 = max(171.62, HIT1 - (k_open - (S[7] - .05)))
RAMP = TMP + f'ramp_{LG}_{REV0:.2f}.mp4'
if not os.path.exists(RAMP):
    d1 = RAMP_AT - REV0
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{REV0:.3f}', '-t', f'{RAMP_END - REV0:.3f}', '-i', TR, '-an', '-filter_complex',
                    f'[0:v]crop=1544:1080:0:0,scale=1080:755:flags=lanczos,split[x][y];[x]trim=end={d1:.3f},setpts=PTS-STARTPTS[a];'
                    f'[y]trim=start={d1:.3f},setpts={SLOW}*(PTS-STARTPTS),minterpolate=fps={FPS}:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1[b];[a][b]concat=n=2:v=1[o]',
                    '-map', '[o]', '-r', str(FPS), '-c:v', 'libx264', '-pix_fmt', 'yuv444p', '-crf', '13', '-preset', 'veryfast', RAMP], check=True)
SPIRES = [(14, 30, 150, 151), (352, 22, 488, 151)]   # spire tops above the 2.39 line in the 1080x755 frame
k_sp = kw(10, 'శిఖరాలు' if TE else 'spires')
def f_reveal(cv, t, u, k, t0):
    if 'reveal' not in _cl: _cl['reveal'] = Clip(RAMP, 0, '1080:755:0:0', (1080, 755))
    pic = _cl['reveal'].at(k); r = opn(k_open)(t); p = matte(pic, r); y0 = put(cv, p, CYB)
    if t < k_open: ratio_tag(cv, '2.39:1', y0 - 26); label(cv, LB_DEMO, y0 - 26)
    elif t > k_open + 2.4: ratio_tag(cv, '1.43:1', y0 - 26, ease((t - k_open - 2.4) / .4))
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
FREEZE_FROM = S[7] - .05 + (RAMP_AT - REV0) + (RAMP_END - RAMP_AT) * SLOW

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
shot('ice', S[14] - .05, S[15] - .05, vid('ice', TR, 44.3, TR143, CYB, after=g14))
D = .55
def r15(t):
    if t < k190: return 2.39
    if t < k143: return 1 / (1 / 2.39 + (1 / 1.90 - 1 / 2.39) * ease((t - k190) / D))
    return 1 / (1 / 1.90 + (1 / 1.43 - 1 / 1.90) * ease((t - k143) / D))
def g15(cv, t, r, y0, h):
    for kk, s, nxt in ((k239 - .3, '2.39:1', k190), (k190 + D, '1.90:1', k143), (k143 + D, '1.43:1', 1e9)):
        if kk <= t < nxt: text(cv, s, 'en_sb', 96, W // 2, 330, ease((t - kk) / .25), WARM, anchor='c')
shot('battle', S[15] - .05, S[16] - .05, vid('battle', TR, 118.0, TR143, CYB, ratio=r15, after=g15))
RF = grab(TR, 176.0, *TR143); k67 = kw(16, 'అరవై' if TE else '67%')
def f_67(cv, t, u, k, t0):
    y0 = put(cv, RF, CYB); a = ease((t - k67 + .1) / .35)
    dashed(cv, y0 + 151, .6); dashed(cv, y0 + 604, .6)
    ov = cv.copy(); cv2.rectangle(ov, (0, y0), (W, y0 + 151), GOLD, -1); cv2.rectangle(ov, (0, y0 + 604), (W, y0 + 755), GOLD, -1); cv[:] = cv2.addWeighted(ov, .16 * a, cv, 1 - .16 * a, 0)
    text(cv, '+67%', 'en_bd', 150, W // 2, 262, a, GOLD, anchor='c')
    text(cv, T_('MORE PICTURE · same width, 2.39:1 → 1.43:1', 'ఎక్కువ బొమ్మ · ఒకే వెడల్పు, 2.39:1 vs 1.43:1'), 'te_md' if TE else 'en_md', 34 if TE else 28, W // 2, 350, a * .9, WARM, anchor='c')
shot('more', S[16] - .05, S[17] - .05, f_67)

# 5. Remaster (lines 17-20)
shot('imaxch', S[17] - .05, S[18] - .05, vid('imaxch', TR, 21.4, TR143, CYB, lab=T_('IMAX official channel · 1.43:1 trailer', 'IMAX అధికారిక ఛానల్ · 1.43:1 ట్రైలర్')))
shot('remaster', S[18] - .05, S[19] - .05, vid('remaster', TR, 63.2, TRSQ(232), CSQ))
FRZ = grab(TR, 181.30, *TR143)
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
shot('dune1', S[22] - .05, kdun - .08, vid('dune1', DUN, 0.5, DUNB, CYB, ratio=lambda t: 2.39, lab=T_('Dune: Part Three · trailer', 'డ్యూన్: పార్ట్ త్రీ · ట్రైలర్')))
shot('dune2', kdun - .08, S[23] - .05, vid('dune2', DUN, 75.5, DUNT, CYB))

# 7. Hyderabad (lines 23-26): real aerial, the LED stage, the real LED band -> full screen, an excited crowd, Rajamouli
k_band = kw(24, 'ముందు' if TE else 'First'); k_full = kw(24, 'ఒక్కసారిగా' if TE else 'whole')
shot('aerial', S[23] - .05, S[24] - .05, vid('aerial', SPE, 52.2, SPSQ(420), CSQ, lab=LB_EV))
shot('led1', S[24] - .05, k_band - .1, vid('led1', SPE, 28.5, SPSQ(420), CSQ))
shot('led2', k_band - .1, S[25] - .6, vid('led2', EV, 131.0 - (k_full - (k_band - .1)), EVW, CYB))
shot('crowd', S[25] - .6, S[26] - .05, vid('crowd', EV, 237.7, EVW, CYB))
shot('rjstage', S[26] - .05, S[27] - .05, vid('rjstage', SPE, 23.2, SPSQ(450), CSQ))

# 8. Baahubali and RRR (line 27)
k_sl = kw(27, 'శివలింగాన్ని' if TE else 'shivalinga'); k_lift = kw(27, 'ఎత్తినప్పుడు' if TE else 'Bahubali'); k_rrr = kw(27, 'RRR' if TE else 'Bhim')
k_leap = kw(27, 'జంతువులతో' if TE else 'animals'); k_mus = kw(27, 'మ్యూజిక్' if TE else 'music'); k_cam = kw(27, 'కెమెరా' if TE else 'camera'); k_we = kw(27, 'మనం' if TE else 'We')
LB_B = T_('Baahubali: The Beginning (2015)', 'బాహుబలి: ద బిగినింగ్ (2015)'); LB_R = T_('RRR (2022) · Netflix', 'RRR (2022) · నెట్‌ఫ్లిక్స్')
shot('b_strain', S[27] - .05, k_sl - .3, vid('b_strain', BAH, 171.0, BAHW, CYB, lab=LB_B))
shot('b_rise', k_sl - .3, k_lift + .15, vid('b_rise', BAH, 180.4, BAHW, CYB))
shot('b_lift', k_lift + .15, k_rrr - .08, vid('b_lift', BAH, 185.5, BAHW, CYB))
shot('r_bheem', k_rrr - .08, k_leap - .05, vid('r_bheem', RRR, 47.6, RRRSQ(380), CSQ, lab=LB_R))
shot('r_leap', k_leap - .05, k_mus - .05, vid('r_leap', RRR, 34.0, RRRSQ(450), CSQ))
shot('r_pour', k_mus - .05, k_cam - .05, vid('r_pour', RRR, 57.5, RRRSQ(490), CSQ))
shot('b_up', k_cam - .05, k_we - .05, vid('b_up', BAH, 190.3, BAHW, CYB))
shot('seats', k_we - .05, S[28] - .05, vid('seats', EV, 211.0, EVW, CYB))

# 9. Payoff (line 28): the real LED glimpse at the launch -> an excited crowd -> Mahesh in 2.39 -> the frame opens on the word
k28 = kw(28, 'మరి' if TE else 'So'); k28o = kw(28, 'ఒక్కసారిగా' if TE else 'burst')
pmid = (S[28] - .05 + k28 - .05) / 2
shot('p_led', S[28] - .05, pmid, vid('p_led', EV, 264.0, EVW, CYB, lab=LB_EV))
shot('p_crowd', pmid, k28 - .05, vid('p_crowd', EV2, 137.3, EVW, CYB))
def g_pay(cv, t, r, y0, h):
    if t < k28o - .15: label(cv, T_('Imagined example · not a real Varanasi scene', 'ఊహాత్మక ఉదాహరణ · వారణాసిలో నిజమైన సీన్ కాదు'), y0 - 26)
shot('payoff', k28 - .05, S[31] - .05, vid('payoff', TR, 153.2, TR143, CYB, ratio=opn(k28o - .05, .7), after=g_pay))
NOCAP.append((k28o - .05, S[31] - .05))

# 10. Ending (line 31): iconic moments under the one comment question, then back to the opening poster with a subtle logo (loop)
seq = [('e_b', BAH, 195.4, BAHW, CYB, LB_B), ('e_r', RRR, 37.6, RRRSQ(450), CSQ, LB_R), ('e_m', MAG, 808.9, MAGW, CYB, T_('Magadheera (2009)', 'మగధీర (2009)'))]
dt = (E[31] - S[31] + .3) / 3; E_END = S[31] - .05 + 3 * dt
for i, (key, p, ss, fm, cy, lb) in enumerate(seq): shot(key, S[31] - .05 + i * dt, S[31] - .05 + (i + 1) * dt, vid(key, p, ss, fm, cy, lab=lb))
LOGO = cv2.resize(cv2.imread(R + f"brand/avatars/{'why_telugu_profile_2160.png' if TE else 'why_profile_2160.png'}"), (230, 230), interpolation=cv2.INTER_AREA)
_lbg = np.median(LOGO[:8, :8].reshape(-1, 3), 0); LA = np.clip(np.abs(LOGO.astype(np.int16) - _lbg).max(2) / 38.0, 0, 1)[:, :, None]
LGY = 1430; XF_O = .7
def f_outro(cv, t, u, k, t0):
    if 'e_m_hold' not in _cl: _cl['e_m_hold'] = Clip(MAG, 808.9 + dt, MAGW[0], MAGW[1])
    base = BG.copy(); put(base, _cl['e_m_hold'].at(k), CYB)
    pst = poster('rudhra', PO + '07a-rudhra-poster.jpg', 0, 1.0, 1.05, .38); a = ease((t - t0) / XF_O)
    cv[:] = cv2.addWeighted(pst, a, base, 1 - a, 0)
    la = ease((t - t0 - .25) / .4) * (1 - ease((t - (END - .4)) / .35)) * .9
    if la > 0:
        y0 = LGY - 115; x0 = (W - 230) // 2; sub = cv[y0 - 40:y0 + 270, x0 - 40:x0 + 270].astype(np.float32)
        yy, xx = np.mgrid[-155:155, -155:155]; sh = np.clip(1 - np.sqrt(xx ** 2 + yy ** 2) / 155, 0, 1)[:, :, None] ** 1.5
        cv[y0 - 40:y0 + 270, x0 - 40:x0 + 270] = (sub * (1 - .55 * la * sh)).astype(np.uint8)
        sub = cv[y0:y0 + 230, x0:x0 + 230].astype(np.float32); cv[y0:y0 + 230, x0:x0 + 230] = (sub * (1 - LA * la) + LOGO * (LA * la)).astype(np.uint8)
shot('outro', E_END, END, f_outro)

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
        if merged and len(b) == 1 and len(merged[-1]) < 4 and tw(' '.join(x[2] for x in merged[-1] + b)) < 1600 and b[0][0] - merged[-1][-1][1] < .4 and not any(c.isdigit() for x in merged[-1] + b for c in x[2]): merged[-1] += b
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
ASS = TMP + f'v6_{LG}.ass'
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

# ---------- sound: separate stems with explicit automation
#  YT  = voice + own cleared music (MU-01) + synthesized hooves + library SFX
#  IG  = voice + ORIGINAL FILM AUDIO bed (Varanasi trailer, Baahubali, RRR; uncleared, see review) + light SFX
#  CLEAN = voice + SFX + hooves (backup, no music)
SR = 48000; N = int(round(END * FPS)); NS = int(END * SR) + SR
def dec(path, ss=0, d=None, ch=2):
    cmd = ['ffmpeg', '-v', 'error', '-ss', f'{max(0, ss):.3f}'] + (['-t', f'{d:.3f}'] if d else []) + ['-i', path, '-vn', '-ac', str(ch), '-ar', str(SR), '-f', 'f32le', '-']
    x = np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32).reshape(-1, ch).copy()
    if ss < 0: x = np.concatenate([np.zeros((int(-ss * SR), ch), np.float32), x])
    return x
tt = np.arange(NS) / SR
def env(keys, default=None):   # keys: [(t, dB)] -> per-sample dB curve
    k = sorted(keys); return np.interp(tt, [a for a, b in k], [b for a, b in k])
voice = np.zeros((NS, 2), np.float32); v = dec(VOX); voice[:len(v)] = v[:NS]
# voice activity (20 ms blocks): attack immediate, release ~0.35 s, so the bed only rises in real gaps
va = np.abs(voice[:, 0]); blk = SR // 50; nb = NS // blk; vb = va[:nb * blk].reshape(nb, blk).mean(1) > .004
vs = np.zeros(nb); a_ = 0; dec_ = np.exp(-.02 / .35)
for i in range(nb): a_ = 1.0 if vb[i] else a_ * dec_; vs[i] = a_
vsS = np.concatenate([np.repeat(vs, blk), np.zeros(NS - nb * blk)])[:NS]
# smooth the activity curve so gain moves never click (~120 ms)
kern = np.ones(int(.12 * SR)) / int(.12 * SR); vsS = np.convolve(vsS, kern, 'same')
GN, GAP = float(os.environ.get('GN', -12.0)), 6.0     # bed under narration / extra lift in gaps (dB)

def bed_from(segs, xf=.5):
    out = np.zeros((NS, 2), np.float32); info = []
    ref = {}
    for si, sg in enumerate(segs):
        t0, t1, path, off = sg[:4]
        a0, a1 = max(0, t0 - xf / 2), min(END, t1 + xf / 2); x = dec(path, a0 + off, a1 - a0)
        n = min(len(x), int((a1 - a0) * SR)); x = x[:n]
        core = x[int((t0 - a0) * SR):int((t1 - a0) * SR)]; rms = np.sqrt((core ** 2).mean()) + 1e-9
        if len(sg) > 4: rms = ref[sg[4]]
        ref[si] = rms
        x = x * (10 ** (-20 / 20) / rms)                      # each source segment levelled to -20 dBFS RMS
        g = np.ones(n, np.float32); f_ = int(xf * SR)
        if t0 > 0: g[:f_] = np.sin(np.linspace(0, np.pi / 2, f_)) ** 2
        if t1 < END: g[-f_:] = np.cos(np.linspace(0, np.pi / 2, f_)) ** 2
        i = int(a0 * SR); out[i:i + n] += x * g[:, None]; info.append((round(t0, 2), round(t1, 2), os.path.basename(path)[:14], round(t0 + off, 2), round(t1 + off, 2)))
    return ride(out), info
def ride(x, amt=.5, win=2.0, lim=6.0):    # slow rider: halves the bed's own level swings (2 s window) so it stays audible but never jumps out
    m = (x ** 2).mean(1).astype(np.float64); k = int(win * SR); c = np.cumsum(np.concatenate([[0], m]))
    Lv = 10 * np.log10((c[k:] - c[:-k]) / k + 1e-12); Lv = np.concatenate([np.full(k // 2, Lv[0]), Lv, np.full(len(m) - len(Lv) - k // 2, Lv[-1])])
    act = Lv > -50; med = np.median(Lv[act]); g = np.clip(-amt * (Lv - med), -lim, lim); g[~act] = 0
    return x * (10 ** (g / 20)).astype(np.float32)[:, None]
# moments (dB offsets on top of the voice-driven base)
MOM = [(0, 0), (k_open - .9, 0), (k_open - .5, -12), (k_open - .03, -12), (k_open, 5), (k_open + 3.2, 5), (k_open + 3.8, 0),
       (k_full - .8, 0), (k_full - .35, -10), (k_full - .02, -10), (k_full, 5), (S[25] + 1.0, 5), (S[26], 0),
       (k_lift, 0), (k_lift + .3, 3), (k_rrr - .3, 3), (k_rrr, 1), (k_leap + .5, 4), (k_mus, 3), (k_mus + .6, 5), (k_we + .6, 5), (S[28] - .05, 0),
       (k28 - .2, 0), (k28o - .6, 0), (k28o - .45, -14), (k28o - .03, -14), (k28o, 3), (E[28], 3), (E[28] + .3, 10), (S[31] - .3, 10), (S[31] + .2, 3), (END - 1.6, 3), (END, 0)]
G = GN + GAP * (1 - vsS) + env(MOM)
LOOP_XF = 1.4
# --- IG bed (v6.1): every shot carries ITS OWN original sound, sitting low under the narration like a documentary
#     (Rajamouli's own voice when we see him, Sinners' own music on Sinners, Dune's on Dune, the trailer's on the trailer).
#     Only the elevation moments lift: the music builds slowly and its big hit lands on the elevation shot.
B_ = {n: (a, b) for n, a, b, f in SH}
def nat_bed():
    segs = [  # (t0, t1, source, offset so that source time = t + offset, kind)
        (0, P_END, TR, 196.0 - B_['glimpse'][0], 'music'),                                  # poster: the Mahesh glimpse's own trailer sound, pre-lapped
        (B_['glimpse'][0], B_['glimpse'][1], TR, 196.0 - B_['glimpse'][0], 'music'),
        (B_['tease'][0], B_['tease'][1], SPE, 10.0 - B_['tease'][0], 'speech'),
        (B_['rj1'][0], B_['rj1'][1], SPE, 43.4 - B_['rj1'][0], 'speech'),
        (B_['wrap'][0], B_['wrap'][1], SPE, 43.4 - B_['rj1'][0], 'speech'),               # his voice carries on under the article
        (B_['rj2'][0], B_['rj2'][1], SPE, 57.4 - B_['rj2'][0], 'speech'),
        (B_['rj3'][0], B_['rj3'][1], SPE, 80.2 - B_['rj3'][0], 'speech'),
        (B_['trishul'][0], B_['trishul'][1], TR, 141.2 - B_['trishul'][0], 'music'),
        (B_['reveal'][0], B_['reveal'][1], TR, REV0 - B_['reveal'][0], 'music'),          # the charge in sync; the cue builds into the opening
        (B_['verA'][0], B_['verA'][1], TR, 172.2 - B_['verA'][0], 'music'),
        (B_['verB'][0], B_['verB'][1], TR, 172.2 - B_['verB'][0], 'music'),
        (B_['vote'][0], B_['vote'][1], TR, 172.9 - B_['vote'][0], 'music'),
        (B_['ice'][0], B_['ice'][1], TR, 44.3 - B_['ice'][0], 'music'),
        (B_['battle'][0], B_['more'][1], TR, 118.0 - B_['battle'][0], 'music'),          # battle, carrying on under the +67% frame
        (B_['imaxch'][0], B_['imaxch'][1], TR, 21.4 - B_['imaxch'][0], 'music'),
        (B_['remaster'][0], B_['norec'][1], TR, 63.2 - B_['remaster'][0], 'music'),
        (B_['filmedfor'][0], B_['filmedfor'][1], TR, 206.6 - B_['filmedfor'][0], 'music'),  # the trailer's own closing tag under the card
        (B_['sinners'][0], B_['sinners'][1], SIN, 22.0 - B_['sinners'][0], 'music'),     # Sinners' own sound
        (B_['dune1'][0], B_['dune1'][1], DUN, 0.5 - B_['dune1'][0], 'music'),            # Dune's own sound
        (B_['dune2'][0], B_['dune2'][1], DUN, 75.5 - B_['dune2'][0], 'music'),
        (B_['aerial'][0], B_['aerial'][1], SPE, 52.2 - B_['aerial'][0], 'speech'),
        (B_['led1'][0], B_['led1'][1], SPE, 28.5 - B_['led1'][0], 'speech'),
        (B_['led2'][0], B_['crowd'][1], TR, 24.0 - k_full, 'music'),                      # what the LED played: the trailer's opening, its swell on full screen
        (B_['rjstage'][0], B_['rjstage'][1], SPE, 23.2 - B_['rjstage'][0], 'speech'),
        (S[27] - .05, k_rrr - .08, BAH, 185.5 - (k_lift + .15), 'music'),                # Baahubali scene, in sync with the lift
        (k_rrr - .08, S[28] - .05, RRR, 34.0 - (k_leap - .05), 'music'),                 # RRR interval, in sync with the leap
        (S[28] - .05, END - LOOP_XF, TR, 193.95 - k28o, 'music'),                         # the trailer's biggest cue lands on the Mahesh opening
        (END - LOOP_XF, END + .3, TR, 196.0 - B_['glimpse'][0] - END, 'music', 0)]           # tail = the second before the opening sound (loop)
    BASE = {'music': (-16.0, 6.0), 'speech': (-19.5, 3.0)}                                  # dB under narration / lift in gaps
    # elevation curves (music only): slow builds, the hit on the elevation frame, the tail ringing in the pause
    MOMn = [(0, 0),
            (S[7] - .05, -5), (S[7] + 1.5, -3), (S[8], 1), (k_open - .8, 6), (k_open - .05, 10), (k_open, 13), (k_open + 2.3, 13), (S[10], 3), (S[10] + .6, 0),
            (kBo - .3, -3), (kBo, 6), (kBo + 1.2, 6), (S[13], 0),
            (S[20], 0), (S[20] + .6, 3), (S[21] - .3, 3), (S[21], 0), (k21 - 3.0, 0), (k21, 8), (E[21] + .2, 8), (S[22], 2), (kdun - .1, 2), (kdun, 7), (kdun + 1.5, 6), (S[23] - .1, 0),
            (k_band, -2), (k_full - .05, 8), (k_full, 14), (S[25] + 1.0, 14), (S[26] - .1, 4), (S[26], 0),
            (S[27] - .05, -2), (k_lift + .25, 11), (k_rrr - .2, 9), (k_rrr, 6), (k_leap, 7), (k_leap + .6, 13), (k_mus, 10), (k_mus + .6, 12), (k_we + .6, 12), (S[28] - .1, 2),
            (S[28] + .2, -3), (k28, 0), (k28o - .9, 6), (k28o - .05, 10), (k28o, 14), (E[28] + .3, 15), (S[31] - .3, 15), (S[31] + .3, 6), (END - 1.6, 5), (END, 0)]
    mom = env(MOMn); out = np.zeros((NS, 2), np.float32); info = []; xf = .3
    fac = {}
    for si, sg in enumerate(segs):
        t0, t1, path, off, kind = sg[:5]
        a0, a1 = max(0, t0 - xf / 2), min(END, t1 + xf / 2); x = dec(path, a0 + off, a1 - a0)
        n = min(len(x), int((a1 - a0) * SR)); x = x[:n]
        if n < 10: continue
        core = x[int((t0 - a0) * SR):int((t1 - a0) * SR)]; rms = np.sqrt((core ** 2).mean()) + 1e-9
        fac[si] = fac[sg[5]] if len(sg) > 5 else min(10 ** (-20 / 20) / rms, 10 ** (6 / 20))   # level to -20 dBFS RMS, never lift a quiet clip more than 6 dB
        x = x * fac[si]
        if kind == 'speech' and n > 2.2 * SR: x = ride(x, amt=.6)
        g = np.ones(n, np.float32); f_ = int(xf * SR)
        if t0 > 0: g[:f_] = np.sin(np.linspace(0, np.pi / 2, f_)) ** 2
        if t1 < END: g[-f_:] = np.cos(np.linspace(0, np.pi / 2, f_)) ** 2
        i = int(a0 * SR); gn, gp = BASE[kind]; lvl = gn + gp * (1 - vsS[i:i + n]) + (mom[i:i + n] if kind == 'music' else 0)
        out[i:i + n] += x * (g * 10 ** (lvl / 20))[:, None]
        info.append((round(t0, 2), round(t1, 2), os.path.basename(path)[:14], kind, round(t0 + off, 2), round(t1 + off, 2)))
    return out, info
film, INFO_IG = nat_bed()
# --- YT bed: own cleared track; surge (file 143 s) on the Mahesh opening; tail runs into the hook's first second
MUS = R + 'music/before_the_world_wakes.mp3'; SURGE = 143.0; XF = S[23] - 2.5; A0 = 3.0
SEG_YT = [(0, XF, MUS, A0), (XF, END - LOOP_XF, MUS, SURGE - k28o), (END - LOOP_XF, END + .3, MUS, A0 - END, 0)]
music, INFO_YT = bed_from(SEG_YT, xf=2.0)
music *= (10 ** ((G - 1.0) / 20))[:, None]
fxC = np.zeros((NS, 2), np.float32); fxY = np.zeros((NS, 2), np.float32); fxI = np.zeros((NS, 2), np.float32)
SFX = R + 'sfx/'; CAT = json.load(open(SFX + 'catalog.json'))
def add(buf, name, t, db, ss=0, d=None, fi=.02, fo=.3, hit=True):
    f = SFX + (CAT[name]['file'] if name in CAT else name); h = (CAT.get(name, {}).get('hit_at') or 0) if hit else 0
    x = dec(f, ss, d); t = t - h
    if t < 0: x = x[int(-t * SR):]; t = 0
    n = len(x); g = np.ones(n, np.float32); fi_, fo_ = int(fi * SR), int(fo * SR)
    if fi_: g[:fi_] *= np.linspace(0, 1, fi_)
    if fo_ and n > fo_: g[-fo_:] *= np.linspace(1, 0, fo_)
    i = int(t * SR); n = min(n, NS - i); buf[i:i + n] += x[:n] * (g[:n] * 10 ** (db / 20))[:, None]
def hooves(buf, t0, t1, db0=-30, db1=-14, seed=3):   # synthesized heavy hoof impacts (no recording, no rights): gallop triplets
    rng = np.random.default_rng(seed); t = t0
    while t < t1:
        lv = db0 + (db1 - db0) * (t - t0) / (t1 - t0)
        for j, dtj in enumerate((0, .085, .17)):
            n = int(.16 * SR); k = np.arange(n) / SR; f0 = 58 + 10 * rng.random()
            thump = np.sin(2 * np.pi * f0 * k * (1 - .35 * k / .16)) * np.exp(-k / .045)
            dirt = np.convolve(rng.standard_normal(n), np.ones(24) / 24, 'same') * np.exp(-k / .02) * .5
            s = (thump + dirt) * 10 ** ((lv - (3 if j == 1 else 0)) / 20)
            i = int((t + dtj + .01 * rng.random()) * SR); m = min(n, NS - i); buf[i:i + m, 0] += s[:m]; buf[i:i + m, 1] += s[:m] * .92
        t += .46
# common (both mixes): article slide, quote knock, ratio ticks, +67% knock, hatch slide, loop whoosh into the opening boom
for b in (fxC,):
    add(b, 'boom_impact', .05, -13); add(b, 'paper_slide', S[2] - .05, -15, hit=False); add(b, 'sub_knock', k_q, -11, hit=False)
    add(b, 'tick', k_sp, -16, hit=False); add(b, 'sub_knock', kBo + .15, -10, hit=False)
    for kk in (k239 - .3, k190 + D, k143 + D): add(b, 'tick', kk, -12, hit=False)
    add(b, 'sub_knock', k67, -7, hit=False); add(b, 'paper_slide', S[19] + .6, -17, hit=False)
    add(b, 'woosh_deep', END - 1.05, -17, hit=False, fo=.15)
# YT / clean: hooves build to the reveal, low boom, trailer impact, LED boom, Mahesh impact, wind beds
hooves(fxY, S[7] - .2, k_open - .45)
add(fxY, 'wind_ambience.wav', S[6] - .3, -19, 4, S[12] - S[6] + .3, .8, 1.2, hit=False)
add(fxY, 'boom_distant', S[8] + .2, -14, hit=False); add(fxY, 'impact_trailer', k_open + .08, -4)
add(fxY, 'boom_impact', k_full, -9); add(fxY, 'boom_distant', k_leap, -9, hit=False); add(fxY, 'woosh_deep', k_cam - .1, -18, hit=False)
add(fxY, 'wind_ambience.wav', k28 - .2, -20, 10, k28o - k28 + 3, .8, 1.5, hit=False); add(fxY, 'impact_big', k28o + .05, -3)
# IG: the film audio carries the hits; only light reinforcement
add(fxI, 'sub_knock', k_open + .02, -12, hit=False); add(fxI, 'boom_impact', k_full, -12); add(fxI, 'impact_big', k28o + .05, -10)
STEM = dict(voice=voice, film=film, music=music, fxC=fxC, fxY=fxY, fxI=fxI)
MIX = {'YT': voice + music + fxC + fxY, 'IG': voice + film + fxC + fxI, 'CLEAN': voice + fxC + fxY}
print('IG segments (t0, t1, source, kind, from, to):'); [print('  ', s) for s in INFO_IG]
def write_mix(path, mix):
    mix = mix[:int(END * SR)].copy(); f5 = int(.005 * SR); mix[:f5] *= np.linspace(0, 1, f5)[:, None]; mix[-f5:] *= np.linspace(1, 0, f5)[:, None]
    tmp = TMP + '_mix.f32'; mix.astype(np.float32).tofile(tmp)
    r = subprocess.run(['ffmpeg', '-hide_banner', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', tmp, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
    I = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1]); g = -14.0 - I
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', tmp, '-af', f'volume={g:.2f}dB,alimiter=limit=0.82:attack=3:release=60:level=disabled', '-ar', '48000', path], check=True)
    print('mix', os.path.basename(path), 'pre-norm I', I, 'gain', round(g, 2))
if os.environ.get('STEMS'):
    for nm_, x in STEM.items():
        x[:int(END * SR)].astype(np.float32).tofile(TMP + '_st.f32'); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', TMP + '_st.f32', TMP + f'stem_{LG}_{nm_}.wav'], check=True)
    for k_, m_ in MIX.items(): write_mix(TMP + f'mix_{LG}_{k_}.wav', m_)
    sys.exit()
WAV = {k_: TMP + f'mix_{LG}_{k_}.wav' for k_ in MIX}
if os.environ.get('AUDIO_ONLY'):   # picture unchanged: remix the film-audio master only and mux it with the rendered picture
    write_mix(WAV['IG'], MIX['IG'])
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', TMP + f'pic_{LG}.mp4', '-i', WAV['IG'], '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-shortest', '-movflags', '+faststart', OUT + f'Varanasi_IMAX_{LG.upper()}_film-audio_v6.1.mp4'], check=True)
    sys.exit()
for k_, m_ in MIX.items(): write_mix(WAV[k_], m_)
VID = TMP + f'pic_{LG}.mp4'
PR = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-vf', f"ass={ASS}:fontsdir={FONTS},format=yuv420p",
                       '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-maxrate', '14M', '-bufsize', '28M', VID], stdin=subprocess.PIPE)
for i in range(N): PR.stdin.write(frame(i / FPS).tobytes())
PR.stdin.close(); PR.wait()
for k_, tag in (('IG', 'IG_v6_film-audio'), ('YT', 'YT_v6'), ('CLEAN', 'clean_v6_backup')):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', VID, '-i', WAV[k_], '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-shortest', '-movflags', '+faststart', OUT + f'Varanasi_IMAX_{LG.upper()}_{tag}.mp4'], check=True)
print('done', round(END, 2), 'frames', N); print('shots:', ' '.join(f'{n}:{a:.1f}' for n, a, b, f in SH))
