"""Hampi Short · full film picture (silent) + chips/labels + audio bed, one language per run.
python3 film.py <work_dir> en|te
Writes <work_dir>/final/pic_<L>.mp4 (picture with chips, no captions), bed_<L>_<plat>.wav (voice + ambience + SFX + music),
voice_<L>_<plat>.wav (narration + closing line), caps_<L>.json; finalize.py then adds captions, CTA card, logo and the -14 LUFS mix."""
import json, math, os, subprocess, sys
import numpy as np, cv2, cairo
REPO = '/home/claude/why-channel-studio'
WD, L = sys.argv[1], sys.argv[2]; TE = L == 'te'
W, H, FPS, SR = 1080, 1920, 30, 48000
P = json.load(open(f'{WD}/plan_{L}.json')); END = P['END']; N = int(round(END * FPS))
OUT = f'{WD}/final'; os.makedirs(OUT, exist_ok=True)
words = json.load(open(f'{WD}/timeline_words_{L}.json'))
# ---------------------------------------------------------------- sources
class Shot:
    def __init__(self, L, name, frames):
        self.files = sorted(f for f in os.listdir(f'{WD}/shots') if f.startswith(f'{L}_{name}_') and f.endswith('.mp4') and 'part' not in f)
        self.cur = -1; self.cap = None; self.idx = -1; self.f = None; self.base = 0
    def get(self, k):
        k = max(0, k)
        while True:
            c = k // 45
            if c != self.cur:
                self.cur = c; self.cap = cv2.VideoCapture(f'{WD}/shots/{self.files[min(c, len(self.files) - 1)]}'); self.idx = -1
            while self.idx < k % 45:
                ok, f = self.cap.read()
                if not ok: return self.f
                self.f = f; self.idx += 1
            return self.f
def load_photo(p, cx, cy, crop_w, crop_h):
    im = cv2.imread(p); return im, cx, cy, crop_w, crop_h
PH = {
    'bazaar': (cv2.imread(f'{WD}/cm/bazaar_orig.jpg'), 1979, 1296, 1458, 2592, (1979, 760)),
    'p_gopuram': (cv2.imread(f'{WD}/assets/unsplash_8HYfwI4LNXU.jpg'), 1941, 2912, 3276, 5825, (1941, 2500)),
    'p_chariot': (cv2.imread(f'{WD}/assets/unsplash_CTI-_aVmLsM.jpg'), 1512, 2016, 2268, 4032, (1512, 1700)),
    'p_crowd': (cv2.imread(f'{WD}/assets/unsplash_Btjhskyfj7M.jpg'), 1512, 2016, 2268, 4032, (1512, 1600)),
}
def photo(name, u, zoom=.07):
    im, cx, cy, cw, ch, (fx, fy) = PH[name]
    z = 1 + zoom * u; w2, h2 = cw / z, ch / z
    x = cx + (fx - cx) * (1 - 1 / z); y = cy + (fy - cy) * (1 - 1 / z)
    x = min(max(x, w2 / 2), im.shape[1] - w2 / 2); y = min(max(y, h2 / 2), im.shape[0] - h2 / 2)
    M = np.float32([[W / w2, 0, -(x - w2 / 2) * W / w2], [0, H / h2, -(y - h2 / 2) * H / h2]])
    return cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_AREA)
# ---------------------------------------------------------------- maps
IND = json.load(open(REPO + '/videos/2026-11-08_long_golden_sparrow_s1/visuals/pipeline/india_official.json'))
def my(lat): return math.log(math.tan(math.pi / 4 + math.radians(lat) / 2))
AX = 611.86 / (97.40 - 68.11); BX = -68.11 * AX; AY = 695.7 / (my(6.75) - my(37.08)); BY = -my(37.08) * AY
def to_svg(lon, lat): return (AX * lon + BX, AY * my(lat) + BY)
PL = {'hampi': (76.46, 15.335), 'bijapur': (75.71, 16.83), 'ahmadnagar': (74.74, 19.09), 'golconda': (78.40, 17.38), 'bidar': (77.52, 17.91),
      'battle': (76.35, 16.25), 'merge': (76.0, 17.2), 'penukonda': (77.59, 14.08), 'chandragiri': (79.31, 13.58)}
KRISHNA = [(73.65, 17.95), (74.3, 17.4), (74.6, 17.0), (75.2, 16.65), (75.8, 16.4), (76.2, 16.2), (76.6, 16.25), (77.3, 16.35), (78.2, 16.4), (78.9, 16.2), (79.6, 16.4), (80.3, 16.25), (80.9, 15.8)]
TUNGA = [(75.6, 13.9), (75.8, 14.5), (76.05, 15.0), (76.46, 15.36), (76.9, 15.6), (77.5, 15.85), (78.1, 15.9), (78.25, 15.95)]
def map_view(lon0, lat0, span):           # span = lon degrees across the frame width
    sx0, sy0 = to_svg(lon0, lat0); k = W / (AX * span)
    return lambda lon, lat: ((to_svg(lon, lat)[0] - sx0) * k + W / 2, (to_svg(lon, lat)[1] - sy0) * k + H / 2), k
def draw_map(view, k, fn):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
    g = cairo.RadialGradient(W / 2, H / 2, 200, W / 2, H / 2, 1300); g.add_color_stop_rgb(0, .14, .17, .19); g.add_color_stop_rgb(1, .06, .07, .08)
    c.set_source(g); c.paint()
    x0, y0 = view(0, 0)
    ox = -to_svg(0, 0)[0]
    for name, rings in IND.items():
        for ring in rings:
            pts = ring if isinstance(ring[0][0], (int, float)) else ring[0]
            c.new_path()
            for i, (px, py) in enumerate(pts):
                X = (px - to_svg(*VIEWC)[0]) * k + W / 2; Y = (py - to_svg(*VIEWC)[1]) * k + H / 2
                (c.move_to if i == 0 else c.line_to)(X, Y)
            c.close_path(); c.set_source_rgb(.76, .66, .5); c.fill_preserve(); c.set_source_rgb(.76, .66, .5); c.set_line_width(1.5); c.stroke()   # no modern state borders
    for river in (KRISHNA, TUNGA):
        c.new_path()
        for i, (lo, la) in enumerate(river): (c.move_to if i == 0 else c.line_to)(*view(lo, la))
        c.set_source_rgb(.22, .50, .70); c.set_line_width(7); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    fn(c)
    a = np.ndarray((H, W, 4), np.uint8, s.get_data()).copy(); return np.ascontiguousarray(a[:, :, :3])
def dot(c, x, y, r, col, ring=0):
    c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgb(*col); c.fill()
    if ring: c.arc(x, y, r + ring, 0, 2 * math.pi); c.set_source_rgba(*col, .35); c.set_line_width(4); c.stroke()
def arrow(c, p, q, u, col, wdt=10, head=30):
    if u <= 0: return
    x = p[0] + (q[0] - p[0]) * u; y = p[1] + (q[1] - p[1]) * u
    c.move_to(*p); c.line_to(x, y); c.set_source_rgb(*col); c.set_line_width(wdt); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    ang = math.atan2(y - p[1], x - p[0])
    c.move_to(x + math.cos(ang) * head * .6, y + math.sin(ang) * head * .6)
    c.line_to(x + math.cos(ang + 2.5) * head, y + math.sin(ang + 2.5) * head); c.line_to(x + math.cos(ang - 2.5) * head, y + math.sin(ang - 2.5) * head)
    c.close_path(); c.fill()
AMB, RED, TEAL, GREY = (1, .69, .18), (.78, .2, .16), (.15, .55, .55), (.45, .45, .45)
VIEWC = (76.8, 16.6)
def ss(a, b, t): x = min(1, max(0, (t - a) / (b - a))); return x * x * (3 - 2 * x)
MAPLAB = []   # (t0, t1, text_en, text_te, x, y, style)
def map_frame(name, t, dur, args):
    global VIEWC
    if name == 'map1':
        VIEWC = (76.8, 17.2); z = 7.6 - .5 * t / dur
    elif name == 'map2':
        VIEWC = (76.4, 16.3); z = 6.0 - .6 * t / dur
    else:
        VIEWC = (77.9, 14.6); z = 7.0 - .5 * t / dur
    view, k = map_view(VIEWC[0], VIEWC[1], z)
    P_ = {n: view(*v) for n, v in PL.items()}
    def fn(c):
        if name == 'map1':
            sult = ['bijapur', 'ahmadnagar', 'golconda', 'bidar']; j = args['join']
            for i, sname in enumerate(sult):
                dot(c, *P_[sname], 16, RED, 6)
            dot(c, *P_['hampi'], 20, AMB, 8)
            pairs = [('bijapur', 'ahmadnagar'), ('golconda', 'bidar'), ('ahmadnagar', 'golconda'), ('bijapur', 'golconda'), ('bidar', 'bijapur')]
            span = max(1.2, (j - 1.0) / len(pairs))
            for i, (a, b) in enumerate(pairs):     # rivalries stirred one after another
                t0 = .8 + i * span; u = ss(t0, t0 + .6, t) * (1 - ss(t0 + span, t0 + span + .4, t)) if t < j else 0
                if u > 0: arrow(c, P_[a], P_[b], ss(t0, t0 + .6, t), RED, 7, 24); arrow(c, P_[b], P_[a], ss(t0 + .2, t0 + .8, t), RED, 7, 24)
            if t >= j - .2:                         # they join forces: four lines converge, one arrow points south
                u = ss(j - .2, j + .6, t)
                for s_ in sult: arrow(c, P_[s_], (P_[s_][0] + (P_['merge'][0] - P_[s_][0]) * u, P_[s_][1] + (P_['merge'][1] - P_[s_][1]) * u), 1, RED, 9, 0.01)
                if u >= 1: dot(c, *P_['merge'], 26, RED, 10); arrow(c, P_['merge'], (P_['merge'][0], P_['merge'][1] + 140), ss(j + .6, j + 1.2, t), RED, 16, 44)
        elif name == 'map2':
            tal = args['tal']
            dot(c, *P_['hampi'], 20, AMB, 8)
            arrow(c, P_['merge'], P_['battle'], ss(.2, tal - .3, t), RED, 18, 50)
            arrow(c, P_['hampi'], P_['battle'], ss(.6, tal - .3, t), AMB, 18, 50)
            if t > tal - .3:
                u = ss(tal - .3, tal + .3, t); c.arc(*P_['battle'], 30 + 50 * u, 0, 2 * math.pi); c.set_source_rgba(1, .85, .5, .8 * (1 - u * .6)); c.set_line_width(6); c.stroke()
                dot(c, *P_['battle'], 14, (1, .95, .85))
        else:
            nv = args['never']
            hc = tuple(a + (b - a) * ss(nv, nv + .6, t) for a, b in zip(AMB, GREY))
            dot(c, *P_['hampi'], 20, hc, 8)
            arrow(c, P_['hampi'], P_['penukonda'], ss(.9, 2.2, t), AMB, 12, 36)
            if t > 2.2: dot(c, *P_['penukonda'], 16, AMB, 6)
            arrow(c, P_['penukonda'], P_['chandragiri'], ss(2.6, 3.9, t), AMB, 12, 36)
            if t > 3.9: dot(c, *P_['chandragiri'], 16, AMB, 6)
    return draw_map(view, k, fn), P_
# ---------------------------------------------------------------- chips and labels (ASS: shapes Telugu correctly)
ts = lambda x: f"{int(x // 3600)}:{int(x % 3600 // 60):02d}:{x % 60:05.2f}"
F = 'WhyTelugu Black' if TE else 'Archivo Black'
EV = []
def ev(a, b, text, x, y, st='Chip', fad=(180, 180), al=7):
    if b - a < .1: return
    EV.append(f"Dialogue: 1,{ts(a)},{ts(b)},{st},,0,0,0,,{{\\an{al}\\pos({x},{y})\\fad({fad[0]},{fad[1]})}}{text}")
AMBC = '{\\c&H0024B2FF&}'
SH = {s['name']: s for s in P['shots']}
def T(en, te): return te if TE else en
# world shots: RECONSTRUCTION
for s in P['shots']:
    if s['kind'] == 'world': ev(s['t0'] + (.25 if s['name'] == 's4' else 0), s['t1'], 'RECONSTRUCTION', 60, 150, 'Small', (0, 0))
b = SH['bazaar']
ev(b['t0'] + .3, b['t1'] - .05, AMBC + T('HAMPI BAZAAR · TODAY', 'హంపి బజార్ · ఇప్పుడు'), 60, 150, fad=(150, 150))
ev(b['t0'] + .3, b['t1'] - .05, 'PHOTO: BALAJIWORLD · CC BY-SA 3.0', 60, 1840, 'Tiny', (150, 150))
ev(P['Q'] - .1, b['t1'] - .05, T('WHAT HAPPENED TO\\NVIJAYANAGARA?', 'విజయనగరానికి ఏమైంది?'), 540, 1120, al=8)
KING, QUOTE = P['KING'], P['QUOTE']; Y1520 = P['Y1520']
ev(Y1520, KING - .3, AMBC + '{\\fs84}1520', 60, 236)
ev(Y1520 + .4, KING - .3, T('VIJAYANAGARA EMPIRE', 'విజయనగర సామ్రాజ్యం'), 60, 372)
if TE:
    ev(KING, QUOTE - .2, 'శ్రీకృష్ణదేవరాయలు', 60, 236); ev(P['AMUKTA'], QUOTE - .2, 'ఆముక్తమాల్యద రచయిత', 60, 350)
    ev(QUOTE, SH['s4']['t1'] - .1, '"ప్రపంచంలోనే అన్ని సరుకులూ', 60, 236)
    ev(QUOTE, SH['s4']['t1'] - .1, 'బాగా దొరికే నగరం"', 60, 344)
    ev(QUOTE + .3, SH['s4']['t1'] - .1, 'DOMINGO PAES · c.1520', 64, 460, 'Small')
else:
    ev(KING, QUOTE - .2, 'KRISHNADEVARAYA', 60, 236); ev(KING + .3, QUOTE - .2, 'r. 1509–1529', 64, 340, 'Small')
    ev(QUOTE, SH['s4']['t1'] - .1, '“the best provided', 60, 236)
    ev(QUOTE, SH['s4']['t1'] - .1, 'city in the world”', 60, 330)
    ev(QUOTE + .3, SH['s4']['t1'] - .1, 'DOMINGO PAES · PORTUGUESE TRAVELLER · c.1520', 64, 440, 'Small')
n9 = SH['night']; ev(n9['t0'] + .4, n9['t1'] - .2, T('SOURCE: A PORTUGUESE ACCOUNT', 'ఆధారం: ఒక పోర్చుగీసు కథనం'), 60, 236, 'Small')
e12 = SH['empty']; ev(e12['t0'] + 1.0, e12['t1'] - .2, T('CAESAR FREDERICK, 1567', 'సీజర్ ఫ్రెడరిక్, 1567'), 60, 236, 'Small')
pg = SH['p_chariot']; ev(pg['t0'] + .1, SH['p_crowd']['t1'] - 5, AMBC + T('VIRUPAKSHA CAR FESTIVAL', 'విరూపాక్ష రథోత్సవం'), 60, 150)
for nm in ('p_gopuram', 'p_chariot', 'p_crowd'):
    s = SH[nm]; who = 'SANDIP KALAL' if nm == 'p_gopuram' else 'VENU JAMPANA'
    ev(s['t0'] + .1, s['t1'], f'PHOTO: {who} / UNSPLASH', 60, 1840, 'Tiny', (0, 0))
ev(SH['p_gopuram']['t0'] + .1, SH['p_gopuram']['t1'], AMBC + T('VIRUPAKSHA TEMPLE · TODAY', 'విరూపాక్ష ఆలయం · ఇప్పుడు'), 60, 150)
# ---------------------------------------------------------------- picture
os.makedirs(f'{OUT}/tmp', exist_ok=True)
shots = {s['name']: Shot(L, s['name'], s['frames']) for s in P['shots'] if s['kind'] == 'world'}
labs_done = set()
def label_map(name, P_, s):
    if name in labs_done: return
    labs_done.add(name); a, b = s['t0'], s['t1']
    def lab(key, en, te, dt=0, st='MapLab', dx=28, dy=-30):
        x, y = P_[key]; ev(a + dt, b, T(en, te), int(x + dx), int(y + dy), st, (200, 120))
    if name == 'map1':
        lab('hampi', 'VIJAYANAGARA', 'విజయనగరం', .2, 'MapHi'); lab('bijapur', 'BIJAPUR', 'బీజాపూర్', .4)
        lab('ahmadnagar', 'AHMADNAGAR', 'అహ్మద్‌నగర్', .5); lab('golconda', 'GOLCONDA', 'గోల్కొండ', .6); lab('bidar', 'BIDAR', 'బీదర్', .7)
        ev(a + .3, b, T('DECCAN SULTANATES', 'దక్కన్ సుల్తానులు'), 60, 236, 'Chip')
        x, y = P_['hampi']; ev(a + .3, b, T('KRISHNA', 'కృష్ణా'), int(P_['battle'][0] + 120), int(P_['battle'][1] + 10), 'River', (200, 120))
    elif name == 'map2':
        lab('hampi', 'VIJAYANAGARA', 'విజయనగరం', .1, 'MapHi')
        ev(a + args_of(name)['tal'] - .2, b, AMBC + T('BATTLE OF TALIKOTA', 'తళ్ళికోట యుద్ధం'), 60, 236, 'Chip')
        ev(a + .2, b, T('JANUARY 1565', 'జనవరి 1565'), 60, 350, 'Chip')
        ev(a + .2, b, T('KRISHNA RIVER', 'కృష్ణా నది'), int(P_['battle'][0] + 150), int(P_['battle'][1] + 40), 'River', (200, 120))
    else:
        lab('hampi', 'HAMPI', 'హంపి', .1, 'MapHi'); lab('penukonda', 'PENUKONDA', 'పెనుకొండ', 2.2)
        lab('chandragiri', 'CHANDRAGIRI', 'చంద్రగిరి', 3.9, 'MapLab', -40, 40)
        ev(a + 4.1, b, T('near Tirupati', 'తిరుపతి దగ్గర'), int(P_['chandragiri'][0] - 40), int(P_['chandragiri'][1] + 110), 'Small', (200, 120))
def args_of(name): return SH[name].get('args', {})
enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-framerate', str(FPS), '-i', '-',
                        '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '15', '-pix_fmt', 'yuv420p', f'{OUT}/tmp/raw_{L}.mp4'], stdin=subprocess.PIPE)
order = P['shots']; last = None
for fi in range(N):
    t = fi / FPS
    s = next((x for x in order if x['t0'] - 1e-6 <= t < x['t1']), None)
    if s is None:                                   # gap (the rewind): handled below
        s = SH['s4']
    nm = s['name']; u = (t - s['t0']) / max(.1, s['t1'] - s['t0'])
    if s['kind'] == 'world':
        img = shots[nm].get(int(round((t - s['t0']) * FPS))).copy()
    elif s['kind'] == 'photo':
        img = photo(nm, min(1, max(0, (t - s['t0']) / (s['t1'] - s['t0'] if nm != 'p_crowd' else 9))), .07 if nm == 'bazaar' else .1)
    else:
        img, P_ = map_frame(nm, t - s['t0'], s['t1'] - s['t0'], args_of(nm)); label_map(nm, P_, s)
    # transitions
    if P['CUT1'] <= t < P['CUT1'] + .27:            # then -> now: a short dissolve between the matched frames
        a = (t - P['CUT1']) / .27; s1 = shots['s1'].get(SH['s1']['frames'] - 3)
        img = cv2.addWeighted(s1, 1 - a, img, a, 0)
    if P['BACK'] <= t < P['S4'] + .25:              # rewind: the photo spins back into 1520
        uu = (t - P['BACK']) / (P['S4'] + .25 - P['BACK'])
        ph = photo('bazaar', 1.0, .07); Mz = cv2.getRotationMatrix2D((W / 2, H / 2), 0, 1 + .5 * uu); ph = cv2.warpAffine(ph, Mz, (W, H))
        ph = cv2.blur(ph, (1 + int(40 * uu), 1 + int(40 * uu))); w0 = shots['s4'].get(max(0, int(round((t - P['S4']) * FPS))))
        mixa = min(1, max(0, (uu - .45) / .5)); img = cv2.addWeighted(ph, 1 - mixa, w0, mixa, 0)
        fa = .85 * math.exp(-((uu - .5) / .22) ** 2); img = cv2.addWeighted(img, 1 - fa, np.full_like(img, 245), fa, 0)
    for nb in ('map1', 'map3', 'p_gopuram'):          # soft 8-frame dissolves into maps and the present-day ending
        s2 = SH[nb]
        if s2['t0'] <= t < s2['t0'] + .27 and last is not None: img = cv2.addWeighted(last, 1 - (t - s2['t0']) / .27, img, (t - s2['t0']) / .27, 0)
    if t < s['t0'] + .27 and nm in ('map1', 'map3', 'p_gopuram'): pass
    else: last = img
    enc.stdin.write(np.ascontiguousarray(img).tobytes())
enc.stdin.close(); enc.wait()
ass = f'{OUT}/tmp/chips_{L}.ass'
open(ass, 'w', encoding='utf-8').write(f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Chip,{F},{58 if TE else 52},&H00E2EEF4,&H00E2EEF4,&H33141312,&H00000000,0,0,0,0,100,100,0,0,3,16,0,7,0,0,0,1
Style: Small,Space Mono,32,&H00D0DCE0,&H00D0DCE0,&H33141312,&H00000000,-1,0,0,0,100,100,0,0,3,12,0,7,0,0,0,1
Style: Tiny,Space Mono,22,&H00C8D2D6,&H00C8D2D6,&H66141312,&H00000000,0,0,0,0,100,100,0,0,3,6,0,7,0,0,0,1
Style: MapLab,{F},{46 if TE else 40},&H00E2EEF4,&H00E2EEF4,&H00141312,&H00000000,0,0,0,0,100,100,0,0,1,4,0,7,0,0,0,1
Style: MapHi,{F},{54 if TE else 46},&H0024B2FF,&H0024B2FF,&H00141312,&H00000000,0,0,0,0,100,100,0,0,1,5,0,7,0,0,0,1
Style: River,{F},{36 if TE else 30},&H00E8C27A,&H00E8C27A,&H00141312,&H00000000,0,-1,0,0,100,100,0,0,1,3,0,7,0,0,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
""" + '\n'.join(EV) + '\n')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{OUT}/tmp/raw_{L}.mp4', '-vf', f'ass={ass}:fontsdir={REPO}/pipeline/why_engine/engine/fonts',
                '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', '-pix_fmt', 'yuv420p', f'{OUT}/pic_{L}.mp4'], check=True)
print('picture', L, N / FPS)
