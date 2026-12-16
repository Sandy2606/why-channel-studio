"""Howrah Bridge Short · WF-02 production previews (owner Dec 16): EN opening, TE opening, EN construction (shots 11-14).
python3 preview.py <work_dir> open_en|open_te|build_en|open8_en|station_en|station_te [render|compose|all]
Correction pass (owner Dec 16 review): excerpt kinds open8_en (first 8 s), station_en/te (into the station and out), build_en.
World shots come from ../world/howrah (C++), rendered in 30-frame chunks by 2 workers (resumable, timed).
Composition: archival/present-day photos (sharp: never upscaled beyond 1.0x), matched dissolves, chips and labels via ASS
(libass shapes Telugu), captions via finalize.write_ass, sound mix (edited voice, library SFX, the four new SFX, music) at -14 LUFS."""
import json, os, subprocess, sys, time, hashlib
from concurrent.futures import ThreadPoolExecutor
import numpy as np, cv2
REPO = '/home/claude/why-channel-studio'; V = REPO + '/videos/2026-12-23_howrah-bridge'
sys.path.insert(0, REPO + '/pipeline/why_engine/render'); import finalize
WD, KIND = sys.argv[1], sys.argv[2]; STEP = sys.argv[3] if len(sys.argv) > 3 else 'all'
L = 'te' if KIND.endswith('te') else 'en'; TE = L == 'te'
W, H, FPS, SR = 1080, 1920, 30, 48000
BIN = V + '/world/howrah'; FONTS = REPO + '/pipeline/why_engine/engine/fonts'; REF = WD + '/ref'
words = json.load(open(f'{WD}/timeline_words_{L}.json')); beats = json.load(open(f'{WD}/beats.json'))[L]
S_ = lambda b: beats['S'][str(b)]; E_ = lambda b: beats['E'][str(b)]
def at(w, n=0):
    hits = [x['s'] for x in words if x['w'].lower().strip('.,!?') == w.lower().strip('.,!?')]
    return hits[n]
# ---------------- plan ----------------
if KIND.startswith(('open', 'station')):
    T1, T2, T3, T4, T5 = 0, S_(1), S_(2), S_(3), S_(4)
    T0, END = 0.0, E_(4) + .55
if KIND.startswith('station'): T0 = T4 - 1.0                  # excerpt: last second of the tower shot, the postcard, the station and the exit
if KIND.startswith('open8'): END = T3                         # excerpt: the first 8 s (photo -> matched 3D -> under the deck)
if KIND.startswith(('open', 'station')):
    STEEL = at('twenty-six') if not TE else at('ఇరవై')
    PILLAR = at('single') if not TE else at('స్తంభం')
    shots = [dict(name='o1', t0=1.2, t1=T2, args={}),
             dict(name='o2', t0=T2, t1=T3, args={}),
             dict(name='o3', t0=T3, t1=T4, args={}),
             dict(name='p1900', t0=T4, t1=T5, args={}),
             dict(name='plat', t0=T5, t1=END, args={})]
else:
    T0, END = 43.45, 62.75
    TW = at('towers,'); PUSH = at('push'); HEAVY = at('heavy,'); BAL = at('balance'); HANG = at('hang'); THERE = at('there'); CANT = at('cantilever')
    ARM = at('arm'); SPAN = at('span')
    s11, s12, s13, s14 = T0, at('from'), at("there's", 1), THERE
    shots = [dict(name='c11', t0=s11, t1=s12, args=dict(TW0=TW - .25 - s11, TW1=TW + 1.15 - s11, AN0=TW + 1.0 - s11, AN1=s12 - .15 - s11)),
             dict(name='c12', t0=s12, t1=s13, args=dict(CA0=PUSH - s12, CA1=BAL + .3 - s12, DM0=HEAVY - s12, BL=BAL - s12)),
             dict(name='c13', t0=s13, t1=s14, args=dict(SU0=HANG - .1 - s13, SU1=s14 - .45 - s13)),
             dict(name='c14', t0=s14, t1=END, args={})]
for s in shots: s['D'] = s['t1'] - s['t0']; s['frames'] = int(round(s['D'] * FPS)) + 2
shots_all = shots
for s in shots: s['need'] = (max(0, int((T0 - s['t0']) * FPS) - 1), min(s['frames'], int((END - s['t0']) * FPS) + 2))   # frames this excerpt uses
os.makedirs(f'{WD}/shots', exist_ok=True); os.makedirs(f'{WD}/prev', exist_ok=True)
def key(s): return f"{L}_{s['name']}_" + hashlib.md5(json.dumps([s['D'], s['args']], sort_keys=True).encode()).hexdigest()[:6]
# ---------------- render ----------------
def render_chunk(job):
    s, c0, n = job
    out = f"{WD}/shots/{key(s)}_{c0:05d}.mp4"
    if os.path.exists(out): return 0
    args = [BIN, s['name'], str(W), str(H), str(c0), str(n), str(FPS), f"D={s['D']:.4f}"] + [f'{k}={v:.4f}' for k, v in s['args'].items()]
    t = time.time()
    p1 = subprocess.Popen(args, stdout=subprocess.PIPE)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                    '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '15', '-pix_fmt', 'yuv420p', out + '.part.mp4'], stdin=p1.stdout, check=True)
    p1.wait(); os.rename(out + '.part.mp4', out)
    return time.time() - t
if STEP in ('render', 'all'):
    jobs = [(s, c0, min(30, s['frames'] - c0)) for s in shots for c0 in range(0, s['frames'], 30) if c0 + 30 > s['need'][0] and c0 < s['need'][1]]
    t = time.time(); done = list(ThreadPoolExecutor(2).map(render_chunk, jobs)); el = time.time() - t
    nf = sum(j[2] for j, d in zip(jobs, done) if d)
    if nf: print(f'rendered {nf} frames in {el:.0f} s wall = {el / nf:.2f} s/frame (2 workers); per-process {sum(done) / nf:.2f} s/frame', flush=True)
    json.dump({'frames': nf, 'wall': el}, open(f'{WD}/prev/perf_{KIND}.json', 'w'))
if STEP == 'render': sys.exit()
# ---------------- picture ----------------
class Shot:
    def __init__(self, s):
        self.s = s; self.files = [f"{WD}/shots/{key(s)}_{c0:05d}.mp4" for c0 in range(0, s['frames'], 30)]; self.fi = -1; self.cap = None; self.buf = []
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
SH = {s['name']: Shot(s) for s in shots}
def shot_at(t):
    for s in shots:
        if s['t0'] <= t < s['t1']: return s
    return shots[-1]
def world_frame(name, t):
    s = SH[name].s; return SH[name].frame(int((t - s['t0']) * FPS))
ph4 = cv2.imread(f'{REF}/HowrahBridgeApril2025.jpg')        # 3000x4000 portrait
PH = ph4[404:404 + 1920, 0:1080].copy()                     # native 1:1 crop (no scaling): the Howrah tower, the boat; the 3D camera o1 is matched to it
def photo_today(t): return PH
pc = cv2.imread(f'{REF}/Pontoon_Bridge_-_Calcutta.jpg')     # 1200x757: shown as a card at <= 0.9x
def postcard(bg, t):
    img = cv2.GaussianBlur(bg, (0, 0), 6); img = cv2.addWeighted(img, .45, np.zeros_like(img), .55, 0)
    card = cv2.resize(pc, (1080, 681), interpolation=cv2.INTER_AREA)   # 0.9x of the 1200 px scan, centred: the 3D p1900 camera is matched to this band
    x, y = 0, 960 - 681 // 2
    sh = img[y + 18:y + 18 + card.shape[0], x + 12:x + 12 + card.shape[1]]; img[y + 18:y + 18 + card.shape[0], x + 12:x + 12 + card.shape[1]] = (sh * .4).astype(np.uint8)
    img[y:y + card.shape[0], x:x + card.shape[1]] = card
    return img
LEAD = []   # (t0, t1, chip_y, shot, anchor): a leader line from the label card to the part it names (LAY-02)
ANCH = {}
def anchors(s):
    if s['name'] in ANCH: return ANCH[s['name']]
    a, b = s['need']; args = [BIN, s['name'], '270', '480', str(a), str(b - a), str(FPS), f"D={s['D']:.4f}"] + [f'{k}={v:.4f}' for k, v in s['args'].items()]
    o = subprocess.run(args, env=dict(os.environ, LABELS='1'), stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, text=True).stderr
    fr = {}; k = a - 1
    for l in o.splitlines():
        x = l.split()
        if x[0] == 'F': k += 1; fr[k] = {}
        elif x[0] == 'L': fr[k][x[1]] = (float(x[2]) * W / int(x[5]), float(x[3]) * H / int(x[6]), float(x[4]))
    ANCH[s['name']] = fr; return fr
def leaders(img, t):
    for a, b, y, name, an in LEAD:
        if not (a <= t < b): continue
        s = SH[name].s; k = int((t - s['t0']) * FPS); q = anchors(s).get(k, {}).get(an)
        if not q or q[2] <= 0 or not (40 < q[0] < W - 140 and 250 < q[1] < 1550): continue
        al = min(1, (t - a) / .25, (b - t) / .2); p0 = (130, y + 88); p1 = (int(q[0]), int(q[1]))
        ov = img.copy()
        cv2.line(ov, p0, p1, (20, 19, 18), 9, cv2.LINE_AA); cv2.line(ov, p0, p1, (36, 178, 255), 4, cv2.LINE_AA)
        cv2.circle(ov, p1, 11, (20, 19, 18), -1, cv2.LINE_AA); cv2.circle(ov, p1, 7, (36, 178, 255), -1, cv2.LINE_AA)
        img = cv2.addWeighted(ov, al, img, 1 - al, 0)
    return img
def picture(t):
    img = picture0(t)
    return leaders(img, t) if LEAD else img
def picture0(t):
    s = shot_at(t)
    if KIND.startswith(('open', 'station')):
        if t < 1.2: return photo_today(t)
        if t < 1.65:                                          # dissolve real photo -> matched 3D frame (same lens, horizon and tower)
            a = (t - 1.2) / .45; return cv2.addWeighted(photo_today(t), 1 - a, world_frame('o1', t), a, 0)
        if s['name'] == 'p1900':
            u = t - s['t0']; bg = world_frame('p1900', t)
            if u < 1.35: return postcard(bg, u)
            if u < 1.8:                                       # the card dissolves into the matched 3D view; the blurred surround clears first
                a = (u - 1.35) / .45; card = postcard(bg, u); y0 = 960 - 681 // 2
                out = cv2.addWeighted(card, max(0, 1 - 2 * a), bg, min(1, 2 * a), 0)
                out[y0:y0 + 681] = cv2.addWeighted(card[y0:y0 + 681], 1 - a, bg[y0:y0 + 681], a, 0); return out
            return bg
    return world_frame(s['name'], t)
# ---------------- chips (ASS) ----------------
ts = lambda x: f"{int(x // 3600)}:{int(x % 3600 // 60):02d}:{x % 60:05.2f}"
F = 'WhyTelugu Black' if TE else 'Archivo Black'
EV = []
def ev(a, b, text, x, y, st='Chip', fad=(180, 180), al=7):
    a, b = max(a, T0) - T0, min(b, END) - T0
    if b - a < .1: return
    EV.append(f"Dialogue: 1,{ts(a)},{ts(b)},{st},,0,0,0,,{{\\an{al}\\pos({x},{y})\\fad({fad[0]},{fad[1]})}}{text}")
AMB = '{\\c&H0024B2FF&}'
T = lambda en, te: te if TE else en
REC = T('RECONSTRUCTION', 'పునర్నిర్మాణ దృశ్యం')
if KIND.startswith(('open', 'station')):
    ev(.15, 1.6, AMB + T('HOWRAH BRIDGE · TODAY', 'హౌరా బ్రిడ్జ్ · ఇప్పుడు'), 60, 150)
    ev(.15, 1.6, 'PHOTO: TUNIR66 · CC BY 4.0 · WIKIMEDIA COMMONS', 60, 1850, 'Tiny')
    ev(1.65, T4, T('3D MODEL', '3D మోడల్'), 60, 150, 'Small', (150, 0))
    ev(STEEL, T2 - .05, T('26,500 TONNES OF STEEL', '26,500 టన్నుల ఉక్కు'), 60, 300)
    ev(PILLAR, T3 - .05, AMB + T('0 PILLARS IN THE RIVER', 'నదిలో 0 స్తంభాలు'), 60, 300)
    ev(T4 + .1, T4 + 1.3, 'POSTCARD c.1905 · F. HARTMANN · PUBLIC DOMAIN', 60, 1850, 'Tiny')
    ev(T4 + 1.4, END, REC, 60, 150, 'Small', (150, 0))
    ev(T4 + 1.5, T5 - .05, AMB + '1900', 60, 230)
    ev(T5 + .2, END - .1, T('HOWRAH STATION · 1900', 'హౌరా స్టేషన్ · 1900'), 60, 230)
else:
    ev(T0, END, REC, 60, 150, 'Small', (0, 0))
    ev(T0 + .2, shots[1]['t0'] - .1, AMB + T('1936–1942 · CONSTRUCTION', '1936–1942 · నిర్మాణం'), 60, 230)
    ev(TW, shots[1]['t0'] - .05, T('TOWERS · 85 m', 'టవర్లు · 85 మీ'), 60, 320); LEAD.append((TW + .5, shots[1]['t0'] - .05, 320, 'c11', 'tower'))
    ev(ARM, HEAVY - .1, AMB + T('CANTILEVER ARM · 142 m', 'cantilever arm · 142 మీ'), 60, 230); LEAD.append((ARM, HEAVY - .1, 230, 'c12', 'arm'))
    ev(HEAVY, BAL + .25, T('SIMPLIFIED DEMONSTRATION', 'సులభంగా చూపిన ఉదాహరణ'), 60, 320)
    ev(BAL, shots[2]['t0'] - .05, AMB + T('ANCHOR ARM · 99 m', 'anchor arm · 99 మీ'), 60, 230); LEAD.append((BAL, shots[2]['t0'] - .05, 230, 'c12', 'anchor'))
    ev(SPAN, shots[3]['t0'] - .05, AMB + T('SUSPENDED SPAN · 172 m', 'suspended span · 172 మీ'), 60, 230); LEAD.append((SPAN, shots[3]['t0'] - .05, 230, 'c13', 'span'))
    ev(CANT, END, AMB + T('BALANCED CANTILEVER', 'BALANCED CANTILEVER'), 60, 230)
chips = f'{WD}/prev/chips_{KIND}.ass'
open(chips, 'w').write(f"""[Script Info]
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
# ---------------- captions ----------------
NUM = {'en': [(['twenty-six', 'and', 'a', 'half', 'thousand'], '26,500'), (['nineteen', 'hundred.'], '1900.'), (['four', 'hundred', 'and', 'fifty-seven'], '457'),
              (['thirty'], '30'), (['nineteen', 'forty-three,'], '1943,')],
       'te': [(['ఇరవై', 'ఆరున్నర', 'వేల'], '26,500'), (['పంతొమ్మిది', 'వందల', 'సంవత్సరానికి'], '1900 కి'), (['నాలుగు', 'వందల', 'యాభై', 'ఏడు'], '457'),
              (['ముప్పై'], '30')]}[L]
caps = []; i = 0
while i < len(words):
    w = words[i]; hit = None
    for seq, rep in NUM:
        if [x['w'].lower() for x in words[i:i + len(seq)]] == seq: hit = (seq, rep); break
    if hit: caps.append({'w': hit[1], 's': w['s'], 'e': words[i + len(hit[0]) - 1]['e'], 'g': w['g']}); i += len(hit[0]); continue
    caps.append(dict(w)); i += 1
caps = [dict(c, s=c['s'] - T0, e=c['e'] - T0) for c in caps if c['e'] > T0 + .05 and c['s'] < END - .05]
capass = f'{WD}/prev/caps_{KIND}.ass'; finalize.write_ass(capass, caps, L, 'yt', 999, 2.0)
# ---------------- sound ----------------
n = int((END - T0) * SR)
def load(p):
    o = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(o, np.float32).reshape(-1, 2).copy()
mix = np.zeros((n, 2), np.float32); mus = np.zeros((n, 2), np.float32)
def place(buf, x, t0, gain_db=0, fin=.05, fout=.4, t1=None, off=0):
    a = int((t0 - T0) * SR); x = x[int(off * SR):]
    if t1 is not None: x = x[:max(0, int((t1 - t0) * SR))]
    if a < 0: x = x[-a:]; a = 0
    x = x[:max(0, n - a)]
    if not len(x): return
    r = np.ones(len(x), np.float32); fi, fo = int(fin * SR), int(fout * SR)
    if fi: r[:fi] = np.linspace(0, 1, min(fi, len(x)))[:len(r[:fi])]
    if fo: r[-fo:] = np.minimum(r[-fo:], np.linspace(1, 0, min(fo, len(x)))[-len(r[-fo:]):])
    buf[a:a + len(x)] += x * (10 ** (gain_db / 20) * r)[:, None]
SFX = REPO + '/sfx/'; NEW = WD + '/sfx/'; MUS = REPO + '/music/'
def loop(p, dur):
    x = load(p); k = int(np.ceil(dur * SR / len(x))) + 1; return np.tile(x, (k, 1))
if KIND.startswith(('open', 'station')):
    place(mix, loop(SFX + 'city_bridge_air.mp3', 12), 0, -14, .3, .6, T4 + .2)
    place(mix, loop(SFX + 'amb/oldcity_traffic.mp3', 12), 0, -24, .3, .6, T2 + .4)
    place(mix, loop(SFX + 'harbour_waves.wav', 8), T2 - .3, -20, .4, .6, T4 + .1)
    place(mix, load(SFX + 'amb/ship_bell.mp3'), T4 + .15, -15, .02, .8)
    place(mix, loop(SFX + 'ship_creak.mp3', 6), T4 + 1.3, -20, .4, .5, T5 + .2)
    place(mix, load(NEW + 'train_a.mp3'), T5 - .1, -6, .2, .8, END, off=2.0)
    place(mix, loop(SFX + 'amb_crowd.mp3', 12), T5, -22, .5, .5, END)
    place(mus, loop(MUS + 'where_the_river_bends.mp3', 20), T4 - .3, -3, 1.2, .8, END)
else:
    place(mix, loop(SFX + 'harbour_waves.wav', 25), T0, -22, .4, .8, END)
    place(mix, load(SFX + 'metal_transform.wav'), TW - .2, -14, .05, .6)
    rv = load(NEW + 'rivet_b.mp3')
    for k, tt in enumerate([PUSH + .3, PUSH + 2.4, HANG + .4, HANG + 1.6]): place(mix, rv, tt, -21 - 2 * (k % 2), .05, .5, tt + 1.6)
    place(mix, load(SFX + 'sub_knock.wav'), BAL + .05, -10, .01, .6)
    place(mix, load(SFX + 'sub_knock.wav'), shots[3]['t0'] - .5, -10, .01, .6)
    place(mix, load(NEW + 'horn_b.mp3'), shots[3]['t0'] + 1.2, -16, .1, 1.2)
    place(mus, loop(MUS + 'where_the_river_bends.mp3', 25), T0, -3, .8, 1.0, END, off=8)
vo = load(f'{WD}/voice_{L}.wav'); vseg = vo[int(T0 * SR):int(T0 * SR) + n]; vfull = np.zeros((n, 2), np.float32); vfull[:len(vseg)] = vseg
env = np.abs(vfull[:, 0]); k = int(.25 * SR); env = np.convolve(env, np.ones(k) / k, 'same'); duck = 1 - .7 * np.clip(env / (env.max() * .25 + 1e-6), 0, 1)
out = vfull + mix * (.55 + .45 * duck)[:, None] + mus * (10 ** (-17 / 20)) * duck[:, None]
raw = f'{WD}/prev/mix_{KIND}_raw.wav'; wav = f'{WD}/prev/mix_{KIND}.wav'
import soundfile as sf; sf.write(raw, out, SR)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', raw, '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', str(SR), wav], check=True)
# ---------------- encode ----------------
OUT = f'{WD}/prev/WHY_Howrah_preview_{KIND}.mp4' if KIND in ('open_en', 'open_te') else f'{WD}/prev/WHY_Howrah_v2_{KIND}.mp4'
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', wav,
                      '-vf', f'ass={chips}:fontsdir={FONTS},ass={capass}:fontsdir={FONTS}', '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'veryfast',
                      '-crf', '17', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', OUT], stdin=subprocess.PIPE)
for fi in range(int((END - T0) * FPS)):
    t = T0 + fi / FPS; p.stdin.write(np.ascontiguousarray(picture(t)).tobytes())
p.stdin.close(); p.wait(); print('wrote', OUT, f'{END - T0:.2f} s')
