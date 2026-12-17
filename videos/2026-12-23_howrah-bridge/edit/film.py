"""Howrah Bridge Short · full film (owner approval Dec 16: corrected previews are the baseline, commit d035176).
python3 film.py <work_dir> en|te [render|compose|all]
- render: every world shot of this language, 30-frame chunks, 2 workers, resumable (chunks already rendered for the approved
  previews are reused: same shot, duration and arguments -> same key). Measured times go to final/perf_<L>.json.
- compose: per platform (yt, ig): picture (world frames, photos, postcard, seismograph, like/share prompts) with chips burnt in,
  a sound bed (voice + closing line + ambience + SFX + music), then pipeline finalize.py adds captions, the CTA card and logo
  and mixes to -14 LUFS. Output: deliver/WHY_Howrah_<L>_<plat>.mp4"""
import json, math, os, subprocess, sys, time, hashlib
from concurrent.futures import ThreadPoolExecutor
import numpy as np, cv2, cairo
REPO = '/home/claude/why-channel-studio'; V = REPO + '/videos/2026-12-23_howrah-bridge'
sys.path.insert(0, REPO + '/pipeline/why_engine/render'); import finalize
WD, L = sys.argv[1], sys.argv[2]; STEP = sys.argv[3] if len(sys.argv) > 3 else 'all'; TE = L == 'te'
W, H, FPS, SR = 1080, 1920, 30, 48000
BIN = V + '/world/howrah'; FONTS = REPO + '/pipeline/why_engine/engine/fonts'; REF = WD + '/ref'; OUTD = WD + '/final'; os.makedirs(OUTD, exist_ok=True)
words = json.load(open(f'{WD}/timeline_words_{L}.json')); beats = json.load(open(f'{WD}/beats.json'))[L]
S_ = lambda b: beats['S'][str(b)]; E_ = lambda b: beats['E'][str(b)]
def at(w, n=0, g=None):
    hits = [x['s'] for x in words if x['w'].lower().strip('.,!?:') == w.lower().strip('.,!?:') and (g is None or x['g'] == g)]
    return hits[n]
T = lambda en, te: te if TE else en
# ---------------------------------------------------------------- plan (cuts on line starts / sync words; Telugu cut to its own words)
CLD = {p: json.load(open(f'{WD}/cl_{L}_{p}_words.json')) for p in ('yt', 'ig')}
def mp3dur(p): return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p], capture_output=True, text=True).stdout)
cldur = {p: round(mp3dur(f'{WD}/cl_{L}_{p}.mp3'), 2) for p in ('yt', 'ig')}
P = {}
P['T2'], P['T3'], P['T4'], P['T5'] = S_(1), S_(2), S_(3), S_(4)
P['T6'] = E_(4) + .55                                    # the approved station shot runs to here (reused as rendered)
B0, B4 = E_(9) + .25, S_(14) - .33                       # construction sequence (as in the approved preview)
CL = E_(25) + .7; END = CL + max(cldur.values()) + 1.6   # closing line, then the CTA card holds
P['CL'], P['END'] = CL, END
def W_(en, te, n=0, g=None): return at(en, n, g) if not TE else at(te, n, g)
sh = []
def add(name, t0, t1, **args): sh.append(dict(name=name, t0=t0, t1=t1, args=args))
add('o1', 1.2, P['T2'], v=2); add('o2', P['T2'], P['T3'], v=2); add('o3', P['T3'], P['T4'], v=2)
add('p1900', P['T4'], P['T5']); add('plat', P['T5'], P['T6'])
t6, t7 = P['T6'], S_(6) - .05
add('fl6', t6, t7, FL=W_('floating!', 'తేలుతోంది!') - t6, T0=t6)
t8 = S_(7) - .05; add('sh7', t7, t8, OP=W_('opens,', 'తెరిచారు.') - t7, T0=t7)
t9 = S_(8) - .05; add('gp8', t8, t9, GP=W_('pillars?', 'స్తంభాలు', g=7) - t8, T0=t8, SHT=t8 - t7)
t10 = S_(9) - .05; add('sl9', t9, t10, MUD=W_('mud', 'మట్టి') - t9, T0=t9)
add('en10', t10, B0, XO=W_('No', 'నదిలో', g=9) - t10, DIM=W_('fifty-seven', 'యాభై') - t10)
TW = W_('towers,', 'టవర్లు'); PUSH = W_('push', 'ముందుకు'); HEAVY = W_('heavy,', 'బరువు'); BAL = W_('balance', 'balance'); HANG = W_('hang', 'ఇంకో', g=12)
THERE = W_('there', 'అదిగో', g=13); CANT = W_('cantilever', 'cantilever'); ARM = W_('arm', 'arm'); SPAN = W_('span', 'span')
s12 = W_('from', 'ఒక్కో'); s13 = W_("there's", 'మధ్యలో', 1 if not TE else 0); s14 = THERE
add('c11', B0, s12, TW0=TW - .25 - B0, TW1=min(TW + 1.15, s12 - .7) - B0, AN0=min(TW + 1.0, s12 - .75) - B0, AN1=s12 - .15 - B0)
add('c12', s12, s13, CA0=PUSH - s12, CA1=BAL + .3 - s12, DM0=HEAVY - s12, BL=BAL - s12)
add('c13', s13, s14, SU0=HANG - .1 - s13, SU1=s14 - .45 - s13)
add('c14', s14, B4)
t16 = S_(15) - .05; add('lk15', B4, t16, SH0=B4 - s14)
t17 = S_(16) - .05; add('fd16', t16, t17, FA=W_('weight?', 'బరువుని') - t16, TH=W_('thirty', 'ముప్పై') - t16)
t18 = S_(17) - .05; add('dr17', t17, t18, GV=W_('gave', 'కుంగిపోయింది.') - t17, DR=W_('dropped', 'జారింది.') - t17, T0=t17)
t20 = S_(19) - .05; add('seis', t18, t20)                                   # seismograph + share (compositor)
t21 = S_(20) - .05; add('war20', t20, t21)
t22 = S_(21) - .05; add('rv21', t21, t22, RV=W_('rivets,', 'rivets') - t21)
t23 = S_(22) - .05; add('tr22', t22, t23)
t24 = S_(23) - .05; add('cb23', t23, t24, UN=W_('underneath', 'కింద', g=22) - t23, T0=t23)
t25 = S_(24) - .05; add('dk24', t24, t25, T0=t24)
t26 = S_(25) - .05; add('hd25', t25, t26, HF=W_('half', 'సగం', g=24) - t25, FG=W_('fibreglass', 'ఫైబర్‌గ్లాస్') - t25, T0=t25)
add('en26', t26, CL - .3, E1=.9)
add('photo', CL - .3, END)
for s in sh: s['D'] = s['t1'] - s['t0']; s['frames'] = int(round(s['D'] * FPS)) + 2
WORLD = [s for s in sh if s['name'] not in ('seis', 'photo')]
SH = {s['name']: s for s in sh}
json.dump(dict(P=P, shots=sh, cldur=cldur), open(f'{OUTD}/plan_{L}.json', 'w'), indent=1)
if STEP == 'plan': [print(f"{x['name']:6s} {x['t0']:7.2f} {x['t1']:7.2f} {x['D']:5.2f}", {k: round(v, 2) for k, v in x['args'].items()}) for x in sh]; print('END', END, cldur); sys.exit()
def key(s): return f"{L}_{s['name']}_" + hashlib.md5(json.dumps([s['D'], {k: v for k, v in s['args'].items() if k != 'v'} if s['name'] in ('p1900', 'plat', 'c11', 'c12', 'c13', 'c14') else s['args']], sort_keys=True).encode()).hexdigest()[:6]
# ---------------------------------------------------------------- render
def render_chunk(job):
    s, c0, n = job
    out = f"{WD}/shots/{key(s)}_{c0:05d}.mp4"
    if os.path.exists(out): return (0, 0)
    args = [BIN, s['name'], str(W), str(H), str(c0), str(n), str(FPS), f"D={s['D']:.4f}"] + [f'{k}={v:.4f}' for k, v in s['args'].items()]
    t = time.time(); p1 = subprocess.Popen(args, stdout=subprocess.PIPE)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                    '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '15', '-pix_fmt', 'yuv420p', out + '.part.mp4'], stdin=p1.stdout, check=True)
    p1.wait(); os.rename(out + '.part.mp4', out); return (time.time() - t, n)
if STEP in ('render', 'all'):
    only = sys.argv[4].split(',') if len(sys.argv) > 4 else None
    jobs = [(s, c0, min(30, s['frames'] - c0)) for s in WORLD for c0 in range(0, s['frames'], 30) if not only or s['name'] in only]
    t = time.time(); done = list(ThreadPoolExecutor(2).map(render_chunk, jobs)); el = time.time() - t
    nf = sum(d[1] for d in done)
    pf = f'{OUTD}/perf_{L}.json'; perf = json.load(open(pf)) if os.path.exists(pf) else []
    perf.append({'frames': nf, 'wall': round(el, 1), 'per_frame_wall': round(el / max(1, nf), 3), 'per_process': round(sum(d[0] for d in done) / max(1, nf), 3), 'shots': only})
    json.dump(perf, open(pf, 'w'), indent=1); print(f'rendered {nf} new frames in {el:.0f} s', flush=True)
if STEP == 'render': sys.exit()
# ---------------------------------------------------------------- picture sources
class Shot:
    def __init__(self, s):
        self.s = s; self.files = [f"{WD}/shots/{key(s)}_{c0:05d}.mp4" for c0 in range(0, s['frames'], 30)]; self.fi = -1; self.buf = []
    def frame(self, k):
        k = max(0, min(self.s['frames'] - 1, k)); ci, j = divmod(k, 30)
        if ci != self.fi:
            cap = cv2.VideoCapture(self.files[ci]); self.buf = []
            while True:
                ok, f = cap.read()
                if not ok: break
                self.buf.append(f)
            self.fi = ci
        return self.buf[min(j, len(self.buf) - 1)]
SRC = {s['name']: Shot(s) for s in WORLD}
def wf(name, t): s = SH[name]; return SRC[name].frame(int(round((t - s['t0']) * FPS)))
def shot_at(t):
    for s in sh:
        if s['t0'] <= t < s['t1']: return s
    return sh[-1]
ph4 = cv2.imread(f'{REF}/HowrahBridgeApril2025.jpg'); PH = ph4[404:404 + 1920, 0:1080].copy()   # native 1:1 crop; o1/en26 are matched to it
def photo_push(u):   # the closing: a slow push into the same photo (downscaled crops only: never above 1:1)
    z = 1 + .0 * u; cw = int(1080 * 1.12 / (1 + .1 * u)); ch = int(cw * 16 / 9); cx, cy = 540, 404 + 960
    x0 = int(min(max(cx - cw / 2, 0), 3000 - cw)); y0 = int(min(max(cy - ch / 2, 0), 4000 - ch))
    return cv2.resize(ph4[y0:y0 + ch, x0:x0 + cw], (W, H), interpolation=cv2.INTER_AREA)
pc = cv2.imread(f'{REF}/Pontoon_Bridge_-_Calcutta.jpg')
def postcard(bg):
    img = cv2.GaussianBlur(bg, (0, 0), 6); img = cv2.addWeighted(img, .45, np.zeros_like(img), .55, 0)
    card = cv2.resize(pc, (1080, 681), interpolation=cv2.INTER_AREA); y = 960 - 681 // 2; img[y:y + 681] = card; return img
# seismograph (compositor, illustrative trace) and the share prompt that grows out of its spike
EQ = W_('earthquake!', 'భూకంపంగా'); SHARE = W_('Send', 'పంపండి.') if True else 0; KOL = W_('Kolkata?', 'కోల్‌కతాలో')
def trace_y(tau):
    n = 9 * math.sin(tau * 23.1) + 6 * math.sin(tau * 41.7 + 1) + 4 * math.sin(tau * 77.3 + 2)
    g = math.exp(-((tau - EQ) / .55) ** 2) if tau < EQ else math.exp(-(tau - EQ) / 1.1)
    return 960 + n * (1 + 2.5 * g) + 330 * g * math.sin(tau * 31) * (1 if tau > EQ - .9 else 0)
def seismo(t, plat):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, .08, .09, .1); g.add_color_stop_rgb(1, .04, .045, .05); c.set_source(g); c.paint()
    # the drum (paper wrapped on a cylinder, seen front on)
    x0, x1, y0, y1 = 60, 1020, 560, 1360
    gd = cairo.LinearGradient(0, y0, 0, y1); gd.add_color_stop_rgb(0, .55, .53, .48); gd.add_color_stop_rgb(.15, .93, .91, .85); gd.add_color_stop_rgb(.85, .93, .91, .85); gd.add_color_stop_rgb(1, .5, .48, .44)
    c.rectangle(x0, y0, x1 - x0, y1 - y0); c.set_source(gd); c.fill()
    sp = 170.0; off = (t * sp) % 60
    c.set_line_width(1.2)
    for k in range(-1, 18):
        x = x0 + k * 60 - off
        if x0 < x < x1: c.move_to(x, y0); c.line_to(x, y1); c.set_source_rgba(.6, .3, .25, .25); c.stroke()
    for k in range(1, 13): y = y0 + k * 66; c.move_to(x0, y); c.line_to(x1, y); c.set_source_rgba(.6, .3, .25, .2); c.stroke()
    pen = 760
    c.set_line_width(3.2); c.set_source_rgb(.08, .09, .12)
    first = True
    for x in range(x0, pen + 1, 2):
        tau = t - (pen - x) / sp
        y = min(y1 - 20, max(y0 + 20, trace_y(tau)))
        (c.move_to if first else c.line_to)(x, y); first = False
    c.stroke()
    yp = min(y1 - 20, max(y0 + 20, trace_y(t)))
    c.set_line_width(7); c.set_source_rgb(.2, .21, .23); c.move_to(1040, 420); c.line_to(pen + 8, yp - 6); c.stroke()
    c.arc(pen, yp, 9, 0, 2 * math.pi); c.set_source_rgb(.12, .12, .14); c.fill()
    for yy in (y0 - 30, y1 + 30): c.rectangle(x0 - 30, yy - 22, x1 - x0 + 60, 44); c.set_source_rgb(.26, .27, .28); c.fill()
    a = np.ndarray((H, W, 4), np.uint8, s.get_data()).copy(); return np.ascontiguousarray(a[:, :, :3])
# ---------------------------------------------------------------- platform prompts (like / share), drawn with cairo
def overlay(img, draw):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); draw(c)
    a = np.ndarray((H, W, 4), np.uint8, s.get_data()); al = a[:, :, 3:4].astype(np.float32) / 255
    return (img.astype(np.float32) * (1 - al) + a[:, :, :3].astype(np.float32)).clip(0, 255).astype(np.uint8)
def thumb(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.rectangle(-30, -6, 14, 38); c.fill()
    c.move_to(-12, -6); c.line_to(-2, -30); c.curve_to(2, -44, 18, -42, 14, -24); c.line_to(10, -8); c.line_to(30, -8)
    c.curve_to(40, -8, 40, 2, 34, 6); c.curve_to(40, 10, 38, 18, 32, 20); c.curve_to(36, 24, 34, 31, 28, 32); c.line_to(-12, 32); c.close_path(); c.fill(); c.restore()
def heart(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s); c.move_to(0, 30); c.curve_to(-46, 0, -30, -36, 0, -14); c.curve_to(30, -36, 46, 0, 0, 30); c.close_path(); c.fill(); c.restore()
def yt_share(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s); c.move_to(-30, 24); c.curve_to(-26, -6, -6, -14, 10, -14); c.line_to(10, -32); c.line_to(38, -2); c.line_to(10, 26); c.line_to(10, 8)
    c.curve_to(-8, 8, -22, 12, -30, 24); c.close_path(); c.fill(); c.restore()
def ig_share(c, x, y, s):   # paper plane
    c.save(); c.translate(x, y); c.scale(s, s); c.move_to(-34, -4); c.line_to(34, -30); c.line_to(10, 32); c.line_to(0, 6); c.close_path(); c.fill()
    c.set_source_rgba(.08, .07, .06, .9); c.set_line_width(3); c.move_to(0, 6); c.line_to(34, -30); c.stroke(); c.restore()
LIKE = W_('like.', 'like'); KOLK = KOL
def prompt(img, t, plat):
    def badge(c, u, icon, x, y, tap):
        a = min(1, u / .15, (1.6 - u) / .25) if 0 <= u <= 1.6 else 0
        if a <= 0: return
        sc = 1 + .18 * math.exp(-((u - tap) / .08) ** 2) - .08 * (1 - min(1, u / .15))
        c.set_source_rgba(.07, .07, .06, .55 * a); c.arc(x, y, 64 * sc, 0, 2 * math.pi); c.fill()
        c.set_source_rgba(1, .70, .14, a); icon(c, x, y, 1.25 * sc)
        r = (u - tap) / .45
        if 0 < r < 1: c.set_source_rgba(1, .70, .14, .7 * (1 - r) * a); c.set_line_width(5); c.arc(x, y, 64 + 70 * r, 0, 2 * math.pi); c.stroke()
    u1 = t - LIKE + .1
    if -.1 < u1 < 1.7: img = overlay(img, lambda c: badge(c, u1, thumb if plat == 'yt' else heart, 900, 1120, .55))
    u2 = t - KOLK - .2
    if -.1 < u2 < 1.7: img = overlay(img, lambda c: badge(c, u2, yt_share if plat == 'yt' else ig_share, 900, 1330, .55))
    return img
def grow_to_share(img, t):   # the spike line curls up into the share prompt (before the badge appears)
    u = (t - (KOLK - .45)) / .65
    if not 0 < u < 1.15: return img
    def d(c):
        c.set_source_rgba(1, .70, .14, min(1, 1.2 - u)); c.set_line_width(8); c.set_line_cap(cairo.LINE_CAP_ROUND)
        pts = [(760 + (900 - 760) * k / 40 + 60 * math.sin(k / 40 * math.pi), 960 + (1330 - 960) * (k / 40) ** 1.5) for k in range(41)]
        n = max(2, int(41 * min(1, u)))
        c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:n]]; c.stroke()
    return overlay(img, d)
def picture(t, plat):
    s = shot_at(t); nm = s['name']
    if t < 1.2: img = PH.copy()
    elif t < 1.65: a = (t - 1.2) / .45; img = cv2.addWeighted(PH, 1 - a, wf('o1', t), a, 0)
    elif nm == 'p1900':
        u = t - s['t0']; bg = wf('p1900', t)
        if u < 1.35: img = postcard(bg)
        elif u < 1.8:
            a = (u - 1.35) / .45; card = postcard(bg); y0 = 960 - 681 // 2
            img = cv2.addWeighted(card, max(0, 1 - 2 * a), bg, min(1, 2 * a), 0); img[y0:y0 + 681] = cv2.addWeighted(card[y0:y0 + 681], 1 - a, bg[y0:y0 + 681], a, 0)
        else: img = bg
    elif nm == 'seis': img = grow_to_share(seismo(t, plat), t)
    elif nm == 'photo':
        u = t - s['t0']; img = photo_push(min(1, u / max(1, END - s['t0'])))
        if u < .45: img = cv2.addWeighted(wf('en26', SH['en26']['t1'] - 1 / FPS), 1 - u / .45, img, u / .45, 0)   # matched 3D frame -> the real photo
    else: img = wf(nm, t)
    # short dissolves only where two worlds meet (era changes and x-ray cutaways); everything else is a straight cut
    for nb in ('fd16', 'seis', 'war20', 'cb23'):
        b = SH[nb]; prev = sh[sh.index(b) - 1]
        if b['t0'] <= t < b['t0'] + .25 and prev['name'] not in ('seis',):
            pv = wf(prev['name'], prev['t1'] - 1 / FPS) if prev['name'] != 'seis' else seismo(prev['t1'] - .01, plat)
            img = cv2.addWeighted(pv, 1 - (t - b['t0']) / .25, img, (t - b['t0']) / .25, 0)
    return prompt(img, t, plat)
# ---------------------------------------------------------------- chips (ASS), same style as the approved previews
ts = lambda x: f"{int(x // 3600)}:{int(x % 3600 // 60):02d}:{x % 60:05.2f}"
F = 'WhyTelugu Black' if TE else 'Archivo Black'
EV = []
def ev(a, b, text, x=60, y=230, st='Chip', fad=(180, 180)):
    b = min(b, END)
    if b - a < .15: return
    EV.append(f"Dialogue: 1,{ts(a)},{ts(b)},{st},,0,0,0,,{{\\an7\\pos({x},{y})\\fad({fad[0]},{fad[1]})}}{text}")
AMB = '{\\c&H0024B2FF&}'
REC = T('RECONSTRUCTION', 'పునర్నిర్మాణ దృశ్యం'); ILL = T('SIMPLIFIED ILLUSTRATION', 'సులభంగా చూపిన దృశ్యం')
STEEL = W_('twenty-six', 'ఇరవై'); PILLAR = W_('single', 'స్తంభం')
ev(.15, 1.6, AMB + T('HOWRAH BRIDGE · TODAY', 'హౌరా బ్రిడ్జ్ · ఇప్పుడు'), 60, 150)
ev(.15, 1.6, 'PHOTO: TUNIR66 · CC BY 4.0 · WIKIMEDIA COMMONS', 60, 1850, 'Tiny')
ev(1.65, P['T4'], T('3D MODEL', '3D మోడల్'), 60, 150, 'Small', (150, 0))
ev(STEEL, P['T3'] - .05, T('26,500 TONNES OF STEEL', '26,500 టన్నుల ఉక్కు'), 60, 300)
ev(PILLAR, P['T4'] - .05, AMB + T('0 PILLARS IN THE RIVER', 'నదిలో 0 స్తంభాలు'), 60, 300)
ev(P['T4'] + .1, P['T4'] + 1.3, 'POSTCARD c.1905 · F. HARTMANN · PUBLIC DOMAIN', 60, 1850, 'Tiny')
ev(P['T4'] + 1.4, SH['en10']['t0'], REC, 60, 150, 'Small', (150, 0))
ev(P['T4'] + 1.5, P['T5'] - .05, AMB + '1900', 60, 230)
ev(P['T5'] + .2, P['T6'] - .1, T('HOWRAH STATION · 1900', 'హౌరా స్టేషన్ · 1900'), 60, 230)
s = SH['fl6']; ev(s['t0'] + .2, s['t1'] - .1, T('FLOATING BRIDGE · 1874', 'తేలే వంతెన · 1874'), 60, 230)
s = SH['sh7']; ev(s['t0'] + s['args']['OP'], s['t1'] - .1, AMB + T('MIDDLE SECTION OPENS FOR SHIPS', 'ఓడల కోసం మధ్య భాగం తెరుచుకుంది'), 60, 230)
s = SH['gp8']; ev(s['t0'] + s['args']['GP'], s['t1'] - .1, AMB + T('WHAT IF: PILLARS IN THE RIVER?', 'నదిలో స్తంభాలు పెడితే?'), 60, 230); ev(s['t0'] + s['args']['GP'], s['t1'] - .1, ILL, 60, 330, 'Small')
s = SH['sl9']; ev(s['t0'] + .2, s['t0'] + s['args']['MUD'] - 1.6, T('SHIPS TO CALCUTTA PORT', 'కలకత్తా పోర్ట్‌కి ఓడలు'), 60, 230)
ev(s['t0'] + s['args']['MUD'] - 1.5, s['t1'] - .1, AMB + T('SLOW WATER, SILT BUILDS UP', 'నీరు నెమ్మదిస్తే మట్టి పేరుకుపోతుంది'), 60, 230); ev(s['t0'] + .2, s['t1'] - .1, ILL, 60, 150, 'Small')
s = SH['en10']; ev(s['t0'] + .2, s['t1'] - .1, T('IMAGINE: NO BRIDGE YET', 'ఊహించండి: ఇంకా వంతెన లేదు'), 60, 150, 'Small')
ev(s['t0'] + s['args']['XO'], s['t0'] + s['args']['DIM'] - .1, AMB + T('NO PILLARS IN THE RIVER', 'నదిలో స్తంభాలు వద్దు'), 60, 230)
ev(s['t0'] + s['args']['DIM'] + .4, s['t1'] - .1, AMB + T('ABOUT 457 m TO CROSS', 'దాదాపు 457 మీ దాటాలి'), 60, 230)
# construction (as approved)
ev(B0, B4, REC, 60, 150, 'Small', (0, 0))
ev(B0 + .2, s12 - .1, AMB + T('1936–1942 · CONSTRUCTION', '1936–1942 · నిర్మాణం'), 60, 230)
ev(TW, s12 - .05, T('TOWERS · 85 m', 'టవర్లు · 85 మీ'), 60, 320)
ev(ARM, HEAVY - .1, AMB + T('CANTILEVER ARM · 142 m', 'cantilever arm · 142 మీ'), 60, 230)
ev(HEAVY, BAL + .25, T('SIMPLIFIED DEMONSTRATION', 'సులభంగా చూపిన ఉదాహరణ'), 60, 320)
ev(BAL, s13 - .05, AMB + T('ANCHOR ARM · 99 m', 'anchor arm · 99 మీ'), 60, 230)
ev(SPAN, s14 - .05, AMB + T('SUSPENDED SPAN · 172 m', 'suspended span · 172 మీ'), 60, 230)
ev(CANT, B4, AMB + T('BALANCED CANTILEVER', 'BALANCED CANTILEVER'), 60, 230)
LEAD = [(TW + .5, s12 - .05, 320, 'c11', 'tower'), (ARM, HEAVY - .1, 230, 'c12', 'arm'), (BAL, s13 - .05, 230, 'c12', 'anchor'), (SPAN, s14 - .05, 230, 'c13', 'span')]
s = SH['lk15']; ev(s['t0'] + .1, s['t1'] - .1, AMB + T('1943 · COMPLETE', '1943 · పూర్తి'), 60, 230)
s = SH['fd16']; ev(s['t0'] + .1, s['t1'], T('CUTAWAY · SIMPLIFIED', 'లోపలి దృశ్యం · సులభంగా'), 60, 150, 'Small')
ev(s['t0'] + s['args']['TH'] - .1, s['t1'] - .1, AMB + T('FOUNDATION ≈ 26.5 m DEEP', 'పునాది · దాదాపు 26.5 మీ లోతు'), 60, 230)
ev(s['t0'] + s['args']['TH'] + .3, s['t1'] - .1, T('HOWRAH SIDE · CALCUTTA SIDE 31.4 m', 'హౌరా వైపు · కలకత్తా వైపు 31.4 మీ'), 60, 330, 'Small')
s = SH['dr17']; ev(s['t0'] + .1, s['t1'] - .1, REC, 60, 150, 'Small'); ev(s['t0'] + .2, s['t0'] + s['args']['DR'] - .1, T('NIGHT · SINKING THE CAISSON', 'రాత్రి · పునాది దించుతున్నారు'), 60, 230)
ev(s['t0'] + s['args']['DR'], s['t1'] - .1, AMB + T('DROPPED 2 FEET (0.6 m)', '2 అడుగులు (0.6 మీ) జారింది'), 60, 230)
s = SH['seis']; ev(s['t0'] + .1, EQ - .1, T('KIDDERPORE SEISMOGRAPH', 'కిద్దర్‌పూర్ సీస్మోగ్రాఫ్'), 60, 230); ev(s['t0'] + .1, s['t1'] - .1, T('ILLUSTRATIVE TRACE', 'ఉదాహరణ గీత'), 60, 150, 'Small')
ev(EQ, KOLK - .5, AMB + T('RECORDED AS AN EARTHQUAKE', 'భూకంపంగా నమోదైంది'), 60, 230)
s = SH['war20']; ev(s['t0'] + .1, s['t1'] - .1, REC, 60, 150, 'Small'); ev(s['t0'] + .2, W_('Tata', 'టాటా') - .1, AMB + T('1939 · WORLD WAR II', '1939 · రెండో ప్రపంచ యుద్ధం'), 60, 230)
ev(W_('Tata', 'టాటా'), s['t1'] - .1, AMB + T('MOST STEEL FROM TATA STEEL', 'ఎక్కువ ఉక్కు టాటా స్టీల్‌దే'), 60, 230); ev(W_('Tata', 'టాటా') + .3, s['t1'] - .1, T('23,500 OF 26,500 TONNES', '26,500 లో 23,500 టన్నులు'), 60, 330, 'Small')
s = SH['rv21']; ev(s['t0'] + s['args']['RV'] - .2, s['t1'] - .1, AMB + T('RIVETS, NOT NUTS AND BOLTS', 'nuts, bolts కాదు · rivets'), 60, 230)
s = SH['tr22']; FEB = W_('February', 'ఫిబ్రవరి'); TRAM = W_('tram.', 'ట్రామ్.')
ev(FEB, s['t1'] - .1, AMB + T('3 FEB 1943', '3 ఫిబ్రవరి 1943'), 60, 230); ev(TRAM - .1, s['t1'] - .1, T('FIRST VEHICLE: A TRAM', 'మొదటి వాహనం: ట్రామ్'), 60, 330)
ev(s['t0'] + .1, s['t1'] - .1, REC, 60, 150, 'Small')
s = SH['cb23']; ev(s['t0'] + .2, s['t1'] - .1, T('TODAY', 'ఇప్పుడు'), 60, 150, 'Small'); ev(s['t0'] + s['args']['UN'] - .3, s['t1'] - .1, AMB + T('SHIPS PASS UNDERNEATH', 'ఓడలు కింద నుంచే'), 60, 230)
s = SH['dk24']; ev(W_('paan', 'పాన్,'), s['t1'] - .1, AMB + T('PAAN AND GUTKHA SPIT', 'పాన్, గుట్కా ఉమ్ము'), 60, 230)
s = SH['hd25']; ev(s['t0'] + .2, s['t1'], T('HANGER BASE · STEEL HOOD', 'hanger అడుగు · ఉక్కు కవర్'), 60, 150, 'Small')
ev(s['t0'] + .2, s['t0'] + s['args']['HF'] - .1, T('STEEL HOOD · 6 mm', 'ఉక్కు కవర్ · 6 మిమీ'), 60, 230)
ev(s['t0'] + s['args']['HF'], s['t0'] + s['args']['FG'] - .1, AMB + T('6 mm → UNDER 3 mm · 2007–2011', '6 మిమీ నుంచి 3 మిమీ లోపు · 2007–2011'), 60, 230)
ev(s['t0'] + s['args']['FG'], s['t1'] - .1, AMB + T('FIBREGLASS COVERS FITTED', 'ఫైబర్‌గ్లాస్ కవర్లు'), 60, 230)
s = SH['en26']; JOB = W_('job,', 'బాధ్యత', g=25)
ev(JOB, CL - .05, T('HOW WOULD YOU STOP', 'ఉమ్మివేయడం ఎలా'), 60, 260); ev(JOB, CL - .05, AMB + T('THE SPITTING?', 'ఆపుతారు?'), 60, 360); ev(JOB + .5, CL - .05, T('TELL US IN THE COMMENTS', 'కామెంట్‌లో చెప్పండి'), 60, 470, 'Small')
ev(CL - .25, END, 'PHOTO: TUNIR66 · CC BY 4.0 · WIKIMEDIA COMMONS', 60, 1850, 'Tiny')
def chips_ass(path):
    open(path, 'w').write(f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Chip,{F},{58 if TE else 52},&H00E2EEF4,&H00E2EEF4,&H33141312,&H00000000,0,0,0,0,100,100,0,0,3,16,0,7,0,0,0,1
Style: Small,{'WhyTelugu Black' if TE else 'Space Mono'},{36 if TE else 32},&H00D0DCE0,&H00D0DCE0,&H33141312,&H00000000,-1,0,0,0,100,100,0,0,3,12,0,7,0,0,0,1
Style: Tiny,Space Mono,22,&H00C8D2D6,&H00C8D2D6,&H66141312,&H00000000,0,0,0,0,100,100,0,0,3,6,0,7,0,0,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
""" + '\n'.join(EV) + '\n')
# leader lines (as in the approved construction preview)
ANCH = {}
def anchors(s):
    if s['name'] in ANCH: return ANCH[s['name']]
    args = [BIN, s['name'], '270', '480', '0', str(s['frames']), str(FPS), f"D={s['D']:.4f}"] + [f'{k}={v:.4f}' for k, v in s['args'].items()]
    o = subprocess.run(args, env=dict(os.environ, LABELS='1'), stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, text=True).stderr
    fr = {}; k = -1
    for l in o.splitlines():
        x = l.split()
        if x[0] == 'F': k += 1; fr[k] = {}
        elif x[0] == 'L': fr[k][x[1]] = (float(x[2]) * W / int(x[5]), float(x[3]) * H / int(x[6]), float(x[4]))
    ANCH[s['name']] = fr; return fr
def leaders(img, t):
    for a, b, y, name, an in LEAD:
        if not (a <= t < b): continue
        s = SH[name]; k = int(round((t - s['t0']) * FPS)); q = anchors(s).get(k, {}).get(an)
        if not q or q[2] <= 0 or not (40 < q[0] < W - 140 and 250 < q[1] < 1550): continue
        al = min(1, (t - a) / .25, (b - t) / .2); p0 = (130, y + 88); p1 = (int(q[0]), int(q[1])); ov = img.copy()
        cv2.line(ov, p0, p1, (20, 19, 18), 9, cv2.LINE_AA); cv2.line(ov, p0, p1, (36, 178, 255), 4, cv2.LINE_AA)
        cv2.circle(ov, p1, 11, (20, 19, 18), -1, cv2.LINE_AA); cv2.circle(ov, p1, 7, (36, 178, 255), -1, cv2.LINE_AA)
        img = cv2.addWeighted(ov, al, img, 1 - al, 0)
    return img
# ---------------------------------------------------------------- captions (numbers as digits) for finalize
NUM = {'en': [(['twenty-six', 'and', 'a', 'half', 'thousand'], '26,500'), (['nineteen', 'hundred.'], '1900.'), (['four', 'hundred', 'and', 'fifty-seven'], '457'),
              (['thirty'], '30'), (['nineteen', 'forty-three,'], '1943,'), (['two', 'feet.'], '2 feet.')],
       'te': [(['ఇరవై', 'ఆరున్నర', 'వేల'], '26,500'), (['పంతొమ్మిది', 'వందల', 'సంవత్సరానికి'], '1900 కి'), (['నాలుగు', 'వందల', 'యాభై', 'ఏడు'], '457'),
              (['ముప్పై'], '30'), (['పంతొమ్మిది', 'వందల', 'నలభై', 'మూడు,'], '1943,'), (['రెండు', 'అడుగులు'], '2 అడుగులు')]}[L]
caps = []; i = 0
while i < len(words):
    w = words[i]; hit = None
    for seq, rep in NUM:
        if [x['w'].lower() for x in words[i:i + len(seq)]] == seq: hit = (seq, rep); break
    if hit: caps.append({'w': hit[1], 's': w['s'], 'e': words[i + len(hit[0]) - 1]['e'], 'g': w['g']}); i += len(hit[0]); continue
    caps.append({k: w[k] for k in ('w', 's', 'e', 'g')}); i += 1
json.dump(caps, open(f'{OUTD}/caps_{L}.json', 'w'), ensure_ascii=False)
# ---------------------------------------------------------------- sound
n = int(END * SR)
def load(p):
    o = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(o, np.float32).reshape(-1, 2).copy()
CACHE = {}
def snd(p):
    if p not in CACHE: CACHE[p] = load(p)
    return CACHE[p]
def place(buf, p, t0, db=0, fin=.05, fout=.4, t1=None, off=0, loop=False):
    x = snd(p); x = x[int(off * SR):]
    if t1 is not None:
        m = int((t1 - t0) * SR)
        if loop and len(x) < m: x = np.tile(x, (m // len(x) + 2, 1))
        x = x[:max(0, m)]
    a = int(t0 * SR)
    if a < 0: x = x[-a:]; a = 0
    x = x[:max(0, n - a)].copy()
    if not len(x): return
    r = np.ones(len(x), np.float32); fi, fo = int(fin * SR), int(fout * SR)
    if fi: r[:min(fi, len(x))] = np.linspace(0, 1, min(fi, len(x)))
    if fo and len(x) > fo: r[-fo:] *= np.linspace(1, 0, fo)
    buf[a:a + len(x)] += x * (10 ** (db / 20) * r)[:, None]
SF = REPO + '/sfx/'; NEW = WD + '/sfx/'; MU = REPO + '/music/'
amb = np.zeros((n, 2), np.float32); mus = np.zeros((n, 2), np.float32)
g = lambda k: (SH[k]['t0'], SH[k]['t1'])
# today (opening)
place(amb, SF + 'city_bridge_air.mp3', 0, -14, .3, .6, P['T4'] + .2, loop=True); place(amb, SF + 'amb/oldcity_traffic.mp3', 0, -24, .3, .6, P['T3'] + .4, loop=True)
place(amb, SF + 'harbour_waves.wav', P['T3'] - .3, -20, .4, .6, P['T4'] + .1, loop=True)
# 1900
place(amb, SF + 'amb/ship_bell.mp3', P['T4'] + .15, -15, .02, .8); place(amb, SF + 'ship_creak.mp3', P['T4'] + 1.3, -20, .4, .5, P['T5'] + .2, loop=True)
place(amb, NEW + 'train_a.mp3', P['T5'] - .1, -6, .2, .8, P['T6'], off=2.0); place(amb, SF + 'amb_crowd.mp3', P['T5'], -22, .5, .5, g('gp8')[1], loop=True)
a, b = g('fl6'); place(amb, SF + 'ship_creak.mp3', a, -15, .1, .4, b + .3, loop=True); place(amb, SF + 'harbour_waves.wav', a, -19, .2, .5, g('gp8')[1], loop=True)
a, b = g('sh7'); place(amb, NEW + 'horn_a.mp3', a + .2, -12, .05, 1.0); place(amb, SF + 'ship_creak.mp3', a + SH['sh7']['args']['OP'], -14, .1, .6, b + .4, off=3)
a, b = g('gp8'); place(amb, SF + 'riser.wav', a + SH['gp8']['args']['GP'] - .6, -24, .05, .6)
a, b = g('sl9'); place(amb, SF + 'harbour_waves.wav', a, -21, .3, .5, b, loop=True, off=5); place(amb, SF + 'sludge_drain.wav', a + SH['sl9']['args']['MUD'] - 1.2, -26, .5, .8, b)
a, b = g('en10'); place(amb, SF + 'city_bridge_air.mp3', a, -24, .5, .5, b, loop=True, off=4); place(amb, SF + 'marker.wav', a + SH['en10']['args']['DIM'], -18, .02, .3)
# construction (as approved)
place(amb, SF + 'harbour_waves.wav', B0, -22, .4, .8, B4, loop=True); place(amb, SF + 'metal_transform.wav', TW - .2, -14, .05, .6)
for k, tt in enumerate([PUSH + .3, PUSH + 2.4, HANG + .4, HANG + 1.6]): place(amb, NEW + 'rivet_b.mp3', tt, -21 - 2 * (k % 2), .05, .5, tt + 1.6)
place(amb, SF + 'sub_knock.wav', BAL + .05, -10, .01, .6); place(amb, SF + 'sub_knock.wav', s14 - .5, -10, .01, .6); place(amb, NEW + 'horn_b.mp3', s14 + 1.2, -16, .1, 1.2)
a, b = g('lk15'); place(amb, SF + 'harbour_waves.wav', a, -24, .3, .5, b, loop=True)
# foundations, the night drop, seismograph (music silent)
a, b = g('fd16'); place(amb, SF + 'space_drone.wav', a, -26, .6, .8, b, loop=True); place(amb, SF + 'sub_knock.wav', a + SH['fd16']['args']['TH'], -14, .01, .6)
a, b = g('dr17'); DR = a + SH['dr17']['args']['DR']; place(amb, SF + 'amb/night_seafront.mp3', a, -20, .4, .5, b + .4, loop=True)
place(amb, SF + 'amb/picks_carts.mp3', a, -26, .4, .3, DR - .2, loop=True); place(amb, SF + 'boom_distant.wav', DR - .05, -8, .01, 1.5); place(amb, SF + 'sub_knock.wav', DR, -8, .01, 1.0)
place(amb, SF + 'amb/earth_dump.mp3', a + SH['dr17']['args']['GV'], -18, .2, .8, DR + 1.5)
a, b = g('seis'); place(amb, SF + 'scribble.wav', a, -22, .2, .4, b, loop=True); place(amb, SF + 'impact_big.wav', EQ - .05, -16, .01, 1.0)
# war, rivets, tram
a, b = g('war20'); place(amb, NEW + 'train_b.mp3', a, -12, .3, .6, b); place(amb, NEW + 'horn_a.mp3', a + 1.0, -22, .1, 1.0)
a, b = g('rv21'); RV = a + SH['rv21']['args']['RV']; place(amb, NEW + 'rivet_a.mp3', RV - .9, -10, .02, .5, b)
a, b = g('tr22'); place(amb, SF + 'amb/night_seafront.mp3', a, -26, .4, .5, b, loop=True); place(amb, NEW + 'tram_a.mp3', a + .3, -11, .2, .8, b + .2)
# today, ship callback, dusk
a, b = g('cb23'); place(amb, SF + 'city_bridge_air.mp3', a, -16, .3, .5, b, loop=True); place(amb, NEW + 'horn_a.mp3', a + SH['cb23']['args']['UN'] - 1.6, -12, .05, 1.2)
a, b = g('dk24'); place(amb, SF + 'amb/oldcity_traffic.mp3', a, -20, .3, .5, b + .3, loop=True)
a, b = g('hd25'); place(amb, SF + 'amb/oldcity_traffic.mp3', a, -28, .3, .5, b, loop=True); place(amb, SF + 'paper_slide.wav', a + SH['hd25']['args']['FG'], -20, .02, .3)
a, b = g('en26'); place(amb, SF + 'city_bridge_air.mp3', a, -20, .5, 1.0, END, loop=True); place(amb, NEW + 'horn_b.mp3', CL + 2.2, -18, .1, 1.5)   # the steamer's horn: callback under the closing
# prompts: soft clicks (like, share)
place(amb, SF + 'mouse_click.wav', LIKE + .45, -14, .005, .1); place(amb, SF + 'mouse_click.wav', KOLK + .65, -14, .005, .1)
# music: river theme 4-15, silence 16-19, wartime theme 20-22, river theme from 23
place(mus, MU + 'where_the_river_bends.mp3', P['T4'] - .3, -3, 1.2, 1.6, SH['fd16']['t0'] + .6, loop=True)
place(mus, MU + 'before_the_world_wakes.mp3', SH['war20']['t0'] - .2, -3, 1.0, 1.4, SH['cb23']['t0'] + .5, loop=True)
place(mus, MU + 'where_the_river_bends.mp3', SH['cb23']['t0'], -3, 1.4, 2.5, END, off=30, loop=True)
voice = load(f'{WD}/voice_{L}.wav'); vo = np.zeros((n, 2), np.float32); vo[:min(n, len(voice))] = voice[:n]
def write_wav(path, arr):
    tmp = path + '.f32'; open(tmp, 'wb').write(np.clip(arr, -1, 1).astype(np.float32).tobytes())
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', tmp, path], check=True); os.remove(tmp)
# ---------------------------------------------------------------- compose per platform
CLOSE_TXT = {('en', 'yt'): 'For more extraordinary stories hidden in the world around you, subscribe to WHY?',
             ('en', 'ig'): 'For more extraordinary stories hidden in the world around you, follow WHY?',
             ('te', 'yt'): 'ఇలా మన చుట్టూ ఉన్న ప్రపంచం వెనక దాగున్న కథలు తెలుసుకోవాలంటే మన WHY? ఛానల్‌ని సబ్‌స్క్రైబ్ చేసుకోండి.',
             ('te', 'ig'): 'ఇలా మన చుట్టూ ఉన్న ప్రపంచం వెనక దాగున్న కథలు తెలుసుకోవాలంటే మన WHY? పేజీని ఫాలో అవ్వండి.'}
os.makedirs(WD + '/deliver', exist_ok=True)
for plat in ('yt', 'ig'):
    cl = load(f'{WD}/cl_{L}_{plat}.mp3'); v2 = vo.copy(); a = int(CL * SR); m = min(len(cl), n - a); v2[a:a + m] += cl[:m] * .95
    k = int(.25 * SR); env = np.convolve(np.abs(v2[:, 0]), np.ones(k) / k, 'same'); duck = 1 - .7 * np.clip(env / (env.max() * .25 + 1e-6), 0, 1)
    bed = v2 + amb * (.55 + .45 * duck)[:, None] + mus * (10 ** (-17 / 20)) * duck[:, None]
    write_wav(f'{OUTD}/bed_{L}_{plat}.wav', bed); write_wav(f'{OUTD}/voice_{L}_{plat}.wav', v2)
    json.dump({'start': 0, 'dur': END, 'cues': []}, open(f'{OUTD}/cues_{L}_{plat}.json', 'w'))
    chips = f'{OUTD}/chips_{L}.ass'; chips_ass(chips)
    pic = f'{OUTD}/pic_{L}_{plat}.mp4'; t0 = time.time()
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-vf', f'ass={chips}:fontsdir={FONTS}', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '15', '-pix_fmt', 'yuv420p', pic], stdin=subprocess.PIPE)
    for fi in range(int(round(END * FPS))):
        t = fi / FPS; p.stdin.write(np.ascontiguousarray(leaders(picture(t, plat), t)).tobytes())
    p.stdin.close(); p.wait(); print('picture', L, plat, f'{time.time() - t0:.0f} s', flush=True)
    finalize.CLOSING[L][plat] = CLOSE_TXT[(L, plat)]
    sys.argv = ['finalize', '--video', pic, '--cues', f'{OUTD}/cues_{L}_{plat}.json', '--bed', f'{OUTD}/bed_{L}_{plat}.wav', '--voice', f'{OUTD}/voice_{L}_{plat}.wav',
                '--caps', f'{OUTD}/caps_{L}.json', '--lang', L, '--plat', plat, '--cl', f'{CL:.2f}', '--cldur', f'{cldur[plat]:.2f}',
                '--out', f'{WD}/deliver/WHY_Howrah_{L.upper()}_{"YouTube" if plat == "yt" else "Instagram"}.mp4', '--fonts', FONTS]
    finalize.main()
