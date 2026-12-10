"""Maps fresh v3 (board approved Dec 9) · the film: python3 compose_fresh.py <en|te>
Footage (Berlin R1 · Sandeep V1 · the other driver V2) + the channel's 3D Hyderabad (city5.html, page time = film time − start of line 6)
+ the ready 3D Data Chart style (line 13). One subject: the blue location dot; joins are Reveal Lenses on it; actions on their words
(DIR-03 v2, DIR-16); sounds and music follow the scene sheet's cue sheet (SD-06, MU-03). Writes the inputs finalize.py needs."""
import sys, json, subprocess, os, math, numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFont, ImageFilter
L = sys.argv[1]; TE = L == 'te'
REPO = '/home/claude/why-channel-studio'; ENG = f'{REPO}/pipeline/why_engine'; PAGE = f'{ENG}/productions/maps/city5.html'
BASE = '/home/claude/maps2'; PRIV = '/home/claude/private_refs/maps2'; OUT = f'{BASE}/film3'; S = f'{OUT}/w_{L}'; os.makedirs(S, exist_ok=True)
FPS, SR, W, H = 30, 48000, 1080, 1920
LN = {x['n']: x for x in json.load(open(f'{BASE}/voice/lines.json'))[L]}
run = lambda a: subprocess.run(a, check=True)
r30 = lambda x: round(x * FPS) / FPS
ENC = ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', '-pix_fmt', 'yuv420p', '-r', str(FPS), '-an']
ease = lambda x: 0. if x <= 0 else 1. if x >= 1 else x * x * (3 - 2 * x)
clamp = lambda x, a=0., b=1.: max(a, min(b, x))
lerp = lambda a, b, k: a + (b - a) * k
T = lambda en, te: te if TE else en
INK, CREAM, BLUE, RED, AMBER = (10, 11, 13), (244, 241, 234), (76, 141, 255), (232, 57, 46), (255, 178, 36)
# ================= timeline (same as the approved board and the page beats) =================
GAP = {1: .35, 2: .75, 3: 1.05, 4: .3, 5: .3, 6: .3, 7: .3, 8: .3, 9: .35, 10: .35, 11: 1.7, 12: .35, 13: .35, 14: .45, 15: .35, 16: .45}
at = {1: .8}
for n in range(2, 18): at[n] = r30(at[n - 1] + LN[n - 1]['dur'] + GAP[n - 1])
def wt(n, key, nth=0):
    hits = [w for w in LN[n]['words'] if w['w'].strip(',.…?:!"').lower().startswith(key)]; return at[n] + hits[nth]['s']
def we(n): return at[n] + LN[n]['dur']
BT = json.load(open(f'{ENG}/productions/maps/media/beats_fresh.json'))[L]; T0 = at[6]
assert abs(BT['page_t0'] - T0) < .02, 'page beats out of date'
CLD = {p: sf.info(f'/home/claude/bag/work/voice_cl_{L}_{p}.wav').duration for p in ('yt', 'ig')}
CL = r30(we(17) + .5); END = r30(CL + max(CLD.values()) + 2.6); LD = .45
w_99 = wt(1, T('ninety', 'తొంభై')); w_red2 = wt(2, T('red', 'ఎర్రగా')); w_no2 = wt(2, T('no', 'లేని')); w_pocket = wt(3, T('pocket', 'జేబులోనే'))
w_dash = wt(5, T('dashboard', 'డాష్‌బోర్డ్')); w_nav = wt(5, T('navigation', 'నావిగేషన్')); w_wait = wt(5, T('waits', 'వెయిట్')); w_upd = wt(5, T('update', 'అప్‌డేట్'))
w_red10 = wt(10, T('red', 'ఎర్రగా')); w_single = wt(12, T('single', 'ఒక్క')); w_plus = wt(12, T('plus', 'ప్లస్'))
w_usual = wt(13, T('usually', 'మామూలుగా')); w_now = wt(13, T('now', 'ఇప్పుడ')); w_mach = wt(13, T('machine', 'మెషీన్'))
w_99b = wt(15, T('ninety', 'తొంభై')); w_stuck = wt(15, T('stuck', 'ఇరుక్కున్న'))
P = lambda k: BT[k] + T0                                                    # page beat → film time
# cuts
R1_SPD = clamp(6.5 / max(1, w_99 - .05), .9, 1.1); R1_END = r30(min(w_99 - .05, 6.5 / R1_SPD))
cut_c = r30(at[4] - .6); cut_d = r30(at[5] - .05); cut_e = r30(at[6] + .05)
cut_g = r30(we(11) + .25); cut_h = r30(at[13]); cut_i = r30(at[14]); cut_k = r30(at[15]); cut_l = r30(at[16])
# ================= helpers =================
def font(sz, mono=False):
    if TE: return ImageFont.truetype(f'{ENG}/engine/fonts/WhyTeluguBlack.ttf', sz)
    return ImageFont.truetype(f'{REPO}/brand/fonts/{"SpaceMono-Bold" if mono else "ArchivoBlack-Regular"}.ttf', sz)
_cc = {}
def chip(im, txt, cx, cy, a=1., sz=30, fg=CREAM, bd=(255, 255, 255), mono=False):
    if a <= .01: return
    k = (txt, sz, fg, bd, mono)
    if k not in _cc:
        fo = font(sz, mono); tw = int(ImageDraw.Draw(Image.new('L', (1, 1))).textlength(txt, font=fo)); h = sz + 28
        c = Image.new('RGBA', (tw + 48, h + 4), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
        d.rounded_rectangle([2, 2, tw + 45, h + 1], 18, fill=INK + (225,), outline=bd + (255,), width=2); d.text((tw / 2 + 24, h / 2 + 3), txt, font=fo, fill=fg, anchor='mm'); _cc[k] = c
    c = _cc[k]
    if a < 1: c = c.copy(); c.putalpha(c.getchannel('A').point(lambda v: int(v * a)))
    cx = clamp(cx, c.width / 2 + 24, W - c.width / 2 - 24); im.alpha_composite(c, (int(cx - c.width / 2), int(cy - c.height / 2)))
def pop(t, t0, t1=None, d=.25): return ease((t - t0) / d) * (1 - ease((t - t1) / d) if t1 is not None else 1)
def label(im, txt): chip(im, txt, 540, 1846, .9, 18, mono=True, bd=(90, 90, 90))
def dot(im, x, y, r=18, a=1., ring=0.):
    if a <= .01: return
    o = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(o)
    if ring > 0: rr = r * (1.8 + 2.6 * ring); d.ellipse([x - rr, y - rr, x + rr, y + rr], outline=BLUE + (int(220 * (1 - ring) * a),), width=5)
    d.ellipse([x - r * 2.2, y - r * 2.2, x + r * 2.2, y + r * 2.2], fill=BLUE + (int(60 * a),))
    d.ellipse([x - r * 1.35, y - r * 1.35, x + r * 1.35, y + r * 1.35], fill=(255, 255, 255, int(255 * a))); d.ellipse([x - r, y - r, x + r, y + r], fill=BLUE + (int(255 * a),))
    im.alpha_composite(o)
def zoom_on(src, cx, cy, z, ox=None, oy=None):
    """src zoomed by z about (cx,cy); (cx,cy) lands at (ox,oy) (default: stays put), source kept inside the frame"""
    ox = cx if ox is None else ox; oy = cy if oy is None else oy; a = 1 / z
    x0 = clamp(cx - ox * a, 0, W - W * a); y0 = clamp(cy - oy * a, 0, H - H * a)
    return src.transform((W, H), Image.AFFINE, (a, 0, x0, 0, a, y0), Image.BICUBIC), (cx - x0) / a, (cy - y0) / a
def gen(src, ss, d, out, speed=1.0):
    n = round(d * FPS); speed = clamp(speed, .9, 1.1)
    run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{ss:.3f}', '-i', src, '-vf', f"setpts=PTS/{speed},scale=-2:1920:flags=lanczos,crop=1080:1920,fps={FPS},setsar=1,tpad=stop_mode=clone:stop_duration=3", '-frames:v', str(n), *ENC, out + '.tmp.mp4'])
    os.replace(out + '.tmp.mp4', out)
def frames_of(src, ss, n, speed):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{ss:.3f}', '-i', src, '-vf', f'setpts=PTS/{speed},scale=-2:1920:flags=lanczos,crop=1080:1920,fps={FPS},tpad=stop_mode=clone:stop_duration=3', '-frames:v', str(n), '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True, check=True).stdout
    return [Image.frombytes('RGB', (W, H), raw[i:i + W * H * 3]) for i in range(0, len(raw) - W * H * 3 + 1, W * H * 3)]
def img(p): return Image.open(p).convert('RGB').resize((W, H))
SEG = {}
def drawn(name, t0, t1, fn):
    f = f'{S}/{name}.mp4'; SEG[name] = (t0, t1, f)
    if os.path.exists(f): return
    n = round((t1 - t0) * FPS); p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', *ENC, f + '.tmp.mp4'], stdin=subprocess.PIPE)
    for i in range(n): p.stdin.write(fn(t0 + i / FPS).convert('RGB').tobytes())
    p.stdin.close(); assert p.wait() == 0; os.replace(f + '.tmp.mp4', f); print('scene', name, flush=True)
def page(name, t0, t1):
    """render the 3D Hyderabad for film window [t0, t1) (page time = film − T0)"""
    f = f'{S}/{name}.mp4'; SEG[name] = (t0, t1, f)
    if os.path.exists(f): return
    env = dict(os.environ, RANGE=f'{t0 - T0:.4f}:{t1 - T0:.4f}')
    run(['node', f'{ENG}/render/render.js', PAGE, 'maps', L, f], ) if False else subprocess.run(['node', 'render/render.js', PAGE, 'maps', L, f], cwd=ENG, env=env, check=True)
    print('page', name, flush=True)
# ================= A · Berlin: the clip, then the plate (lines 1–3) =================
R1 = f'{PRIV}/R1_clip.mp4'; SEG['a'] = (0, R1_END, f'{S}/a.mp4')
if not os.path.exists(SEG['a'][2]): gen(R1, 0, R1_END, SEG['a'][2], R1_SPD)
PLATE = None
def plate():
    global PLATE
    if PLATE is None:
        p = f'{S}/a.mp4.last.png'
        if not os.path.exists(p): run(['ffmpeg', '-v', 'error', '-y', '-sseof', '-0.05', '-i', SEG['a'][2], '-frames:v', '1', '-update', '1', p])
        PLATE = Image.open(p).convert('RGB')
    return PLATE
SUBJ = (772, 1381)                                                          # the phone at the front of the wagon (measured on the last frame)
SPLIT_IN, SPLIT_OUT = at[2] - .15, at[3] + .25
def map_panel(w, h, t, red, dots=0.):
    import random; rnd = random.Random(4); p = Image.new('RGB', (w, h), (27, 31, 37)); d = ImageDraw.Draw(p)
    for gx in range(-40, w, 120):
        for gy in range(-30, h, 110):
            if h * .3 < gy + 50 < h * .7: continue
            d.rectangle([gx + 10, gy + 10, gx + 104, gy + 94], fill=rnd.choice([(47, 53, 62), (52, 58, 68), (60, 44, 46), (42, 52, 72)]))
    for gy in (int(h * .12), int(h * .86)): d.rectangle([0, gy - 7, w, gy + 7], fill=(63, 71, 83))
    d.rectangle([0, h * .3, w, h * .7], fill=(30, 52, 80)); d.rectangle([w * .43, 0, w * .57, h], fill=(63, 71, 83))
    d.text((60, h * .5), 'SPREE', font=ImageFont.truetype(f'{REPO}/brand/fonts/SpaceMono-Bold.ttf', 26), fill=(80, 110, 150), anchor='lm')
    if red > 0: d.rectangle([w * .455, h * (.5 - .5 * red), w * .545, h * (.5 + .5 * red)], fill=RED)
    p = p.convert('RGBA'); n = int(99 * dots)
    if n:
        o = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d2 = ImageDraw.Draw(o)
        for i in range(n):
            k = i / 98; sp = ease(clamp(dots * 1.6 - k * .6)); x = w * .5 + ((i % 3) - 1) * 26; y = h * .5 + (k - .5) * h * .92 * sp
            d2.ellipse([x - 10, y - 10, x + 10, y + 10], fill=(255, 255, 255, 255)); d2.ellipse([x - 7, y - 7, x + 7, y + 7], fill=BLUE + (255,))
        p.alpha_composite(o)
    return p.convert('RGB')
def berlin_view(t):
    """the plate after the clip: slow push to the wagon that keeps going through the split (no hold); in line 3 the push dives into the subject phone's dot"""
    k1 = ease((t - R1_END) / max(.5, SPLIT_OUT - R1_END)); kd = ease((t - SPLIT_OUT) / max(.6, cut_c + LD - SPLIT_OUT))
    z = lerp(1.0, 1.22, k1) * math.exp(lerp(0, math.log(5.2), kd)); ox = lerp(SUBJ[0], 540, kd); oy = lerp(SUBJ[1], 960, kd)
    return zoom_on(plate(), SUBJ[0], SUBJ[1], z, ox, oy)
def scene_b(t):
    im, sx, sy = berlin_view(t); im = im.convert('RGBA')
    if SPLIT_IN <= t < SPLIT_OUT + .4:
        k = ease((t - SPLIT_IN) / .4) * (1 - ease((t - SPLIT_OUT) / .4)); yb = int(lerp(H, 960, k))
        off = int(lerp(0, 560, k)); canvas = Image.new('RGBA', (W, H), INK + (255,)); canvas.paste(im, (0, -off))   # the whole picture slides up: no doubled wagon
        mp = map_panel(W, 960, t, ease((t - w_red2) / .7)); canvas.paste(mp.crop((0, 0, W, H - yb)), (0, yb))
        d = ImageDraw.Draw(canvas); d.rectangle([0, yb - 4, W, yb + 4], fill=CREAM); im = canvas
        dot(im, 540, yb + 480, 20, k, ((t - SPLIT_IN) % 1.2) / 1.2)
        chip(im, T('THE STREET', 'వీధిలో'), 540, 70, k, 28); chip(im, T('THE MAP', 'మ్యాప్‌లో'), 540, yb + 70, k, 28)
        chip(im, T('JAM · 0 CARS', 'జామ్ · ఒక్క కారూ లేదు'), 540, yb + 700, pop(t, w_no2) * k, 32, fg=(255, 176, 168), bd=RED)
        chip(im, T('Simon Weckert · "Google Maps Hacks" (2020)', 'సైమన్ వెకర్ట్ · "Google Maps Hacks" (2020)'), 540, 880, k * .95, 20)
        label(im, T('RECREATION · MAP ILLUSTRATIVE', 'పునఃసృష్టి · మ్యాప్ ఉదాహరణ'))
        return im
    chip(im, T('99 PHONES', '99 ఫోన్లు'), 760, 1180, pop(t, w_99, SPLIT_IN - .1), 32, fg=(188, 212, 255), bd=BLUE)
    if t >= SPLIT_OUT:   # line 3: the one dot
        g = ease((t - SPLIT_OUT - .2) / .5); r = 10 * math.exp(lerp(0, math.log(5.2), ease((t - SPLIT_OUT) / max(.6, cut_c + LD - SPLIT_OUT)))) * .55
        dot(im, sx, sy, max(9, r), g, ((t - SPLIT_OUT) % 1.1) / 1.1)
        chip(im, T('IN YOUR POCKET', 'మీ జేబులోనే'), 540, 520, pop(t, w_pocket), 36, fg=(188, 212, 255), bd=BLUE)
    label(im, T('RECREATION', 'పునఃసృష్టి')); return im
def dot_b(t):
    if t < SPLIT_OUT: return None
    _, sx, sy = berlin_view(t); return (sx, sy)
drawn('b', R1_END, cut_c + LD, scene_b)
# ================= C/D · Sandeep (V1), then his phone fills the frame (lines 4–5) =================
V1 = f'{PRIV}/V1_clip.mp4'; dC = cut_d - cut_c; SPD_C = clamp(6.0 / (dC + .05), .9, 1.1)
SEG['c'] = (cut_c, cut_d + .05, f'{S}/c.mp4')
if not os.path.exists(SEG['c'][2]): gen(V1, 0, cut_d + .05 - cut_c, SEG['c'][2], SPD_C)
S_END = dC * SPD_C
def P1(sv):
    x = 65 - 45 * (sv - 4); top = 818 + 37 * (sv - 4); k = 1920 / 2544 / (1080 / 1456)
    return x * k - (1456 * 1920 / 2544 - 1080) / 2, (top + 134) * k, 222 * k
ASP = .48; SCW = int(H * ASP); V1F = []
SAN = (780, 1186); ZS = 1.2                                                # Sandeep's queue on the live map; zoomed so only his part of town shows
def page_still(tag, pt):
    p = f'{S}/scr_{tag}_{pt:.2f}.jpg'
    if not os.path.exists(p): subprocess.run(['node', 'render/stills3d.js', PAGE, L, f'{S}/scr_{tag}', f'{pt:.2f}'], cwd=ENG, check=True, env=dict(os.environ, CLEAN='1'))
    return img(p)
_m0 = page_still('map0', BT['S4r'] - .25); _a = np.asarray(_m0).astype(int); _b = (_a[..., 2] > 200) & (_a[..., 0] < 110) & (_a[..., 1] > 110) & (_a[..., 1] < 170)
_ys, _xs = np.where(_b[600:1700, 300:1080]); SAN = (int(np.median(_xs)) + 300, int(np.median(_ys)) + 600) if len(_xs) > 200 else SAN   # Sandeep's page dot
MAP0 = zoom_on(_m0, SAN[0], SAN[1], ZS)[0]                                    # flat live map, before his route is on
MAP1 = zoom_on(page_still('map1', BT['S4r'] + .88), SAN[0], SAN[1], ZS)[0]    # navigation on: his route, in this language
def phone_on(bg, scr, cx, cy, h, light=1.):
    w = h * ASP; b = h * .05; x0, y0 = cx - w / 2, cy - h / 2; d = ImageDraw.Draw(bg)
    d.rounded_rectangle([x0 - b, y0 - b * 1.6, x0 + w + b, y0 + h + b * 1.6], int(b * 2.2), fill=(12, 12, 14, 255))
    sc = scr.crop(((W - SCW) // 2, 0, (W - SCW) // 2 + SCW, H)).resize((max(1, int(w)), max(1, int(h))), Image.BILINEAR)
    if light < 1: sc = Image.blend(Image.new('RGB', sc.size, (6, 6, 8)), sc, light)
    mk = Image.new('L', sc.size, 0); ImageDraw.Draw(mk).rounded_rectangle([0, 0, sc.width - 1, sc.height - 1], int(b * 1.2), fill=255); bg.paste(sc, (int(x0), int(y0)), mk)
def d_state(t):
    sv = min(6.5, S_END + (t - cut_d) * SPD_C); px, py, ph = P1(sv); k = ease((t - cut_d - .15) / max(.5, w_dash + .1 - cut_d - .15))
    h = math.exp(lerp(math.log(ph), math.log(W * 1.05 / ASP), k)); cx, cy = lerp(px, 540, k), lerp(py, 960 + 140 * k, k); return k, h, h / ph, cx, cy, px, py
def screen(t):
    u = max(0., t - cut_d); m = Image.blend(MAP0, MAP1, ease((t - w_nav) / .5)); z = 1.0 + .012 * u   # the live map creeps, as a nav screen does
    return zoom_on(m, SAN[0], SAN[1], z)[0]
def scene_d(t):
    if not V1F: V1F.extend(frames_of(V1, S_END, round((cut_e + LD - cut_d) * FPS) + 2, SPD_C))
    k, h, s, cx, cy, px, py = d_state(t); bgf = V1F[min(len(V1F) - 1, int(round((t - cut_d) * FPS)))]
    a = 1 / s; ox = clamp(px - cx * a, 0, W - W * a); oy = clamp(py - cy * a, 0, H - H * a)
    im = bgf.transform((W, H), Image.AFFINE, (a, 0, ox, 0, a, oy), Image.BILINEAR)
    if k > .02: im = im.filter(ImageFilter.GaussianBlur(min(12, 10 * k)))
    im = im.convert('RGBA'); phone_on(im, screen(t), cx, cy, h, light=ease((t - cut_d - .3) / .4))
    x, y, sc, a_, ring, lift = dot_d_state(t); dot(im, x, y - 260 * lift, 18 * sc * (1 + .3 * lift), a_, ring)
    chip(im, T('AMEERPET · 24 MIN', 'అమీర్‌పేట్ · 24 నిమిషాలు'), 540, 300, pop(t, w_nav + .2) * k, 34, bd=BLUE)
    chip(im, T("SANDEEP'S PHONE", 'సందీప్ ఫోన్'), x, y - 260 * lift - 90, pop(t, w_nav + .3) * k, 26, fg=(188, 212, 255), bd=BLUE)
    chip(im, T('SPEED + LOCATION · ANONYMOUS', 'వేగం + లొకేషన్ · పేరు లేకుండా'), 540, 1300, pop(t, w_upd + .2) * k, 24, fg=(188, 212, 255), bd=BLUE)
    label(im, T('DRAMATIZED · SCREEN ILLUSTRATIVE · © OPENSTREETMAP', 'నాటకీయ దృశ్యం · స్క్రీన్ ఉదాహరణ · © OpenStreetMap')); return im
def dot_d_state(t):
    k, h, s, cx, cy, px, py = d_state(t); u = max(0., t - cut_d); z = 1.0 + .012 * u
    sx = SAN[0]; sy = SAN[1]                                                 # zoom is about SAN, so it stays put on the screen image
    x = cx + (sx - W / 2) / SCW * h * ASP; y = cy + (sy / H - .5) * h
    a = ease((t - cut_d - .45) / .3); ring = ((t - w_wait) % .9) / .9 if w_wait <= t < w_upd + .3 else 0; lift = ease((t - w_upd) / .9)
    return x, y, lerp(.3, 1, k), a, ring, lift
def dot_d(t): x, y, sc, a, ring, lift = dot_d_state(t); return (x, y - 260 * lift)
drawn('d', cut_d, cut_e + LD, scene_d)
if os.environ.get('UPTO') == 'd': sys.exit(0)
# ================= E · the 3D Hyderabad, lines 6–11 =================
page('e', cut_e, cut_g + LD)
# ================= G · the other driver (V2), line 12: the alert first, on its own =================
V2 = f'{PRIV}/V2_clip.mp4'; dG = cut_h - cut_g; SPD_G = clamp(8.0 / (dG + .05), .9, 1.1); V2P = json.load(open(f'{BASE}/v2_phone.json'))
SCR2 = page_still('scr2', BT['BK'] + 1.0); V2F = []
def scene_g(t):
    if not V2F: V2F.extend(frames_of(V2, 0, round((cut_h + LD - cut_g) * FPS) + 2, SPD_G))
    u = t - cut_g; sv = u * SPD_G; im = V2F[min(len(V2F) - 1, int(round(u * FPS)))].convert('RGBA')
    cx, cy, hh = V2P['cx0'] + V2P['cx_per_s'] * sv, V2P['cy0'] + V2P['cy_per_s'] * sv, V2P['h']; ww = int(hh * .48)
    lit = ease((u - .3) / .3)
    if lit > 0:   # the dark screen in the footage wakes with our drawn live map + the alert card (tracked)
        sc = SCR2.crop((0, 300, W, 300 + 2250)).resize((ww, hh)); sc = Image.blend(Image.new('RGB', sc.size, (6, 6, 8)), sc, lit); im.paste(sc, (int(cx - ww / 2), int(cy - hh / 2)))
        d = ImageDraw.Draw(im); a = ease((u - .45) / .2)
        if a > 0: d.rounded_rectangle([cx - ww / 2 + 6, cy - hh / 2 + 8, cx + ww / 2 - 6, cy - hh / 2 + 46], 8, fill=RED + (int(255 * a),)); d.text((cx, cy - hh / 2 + 27), T('+15 MIN', '+15 ని.'), font=font(19), fill=CREAM + (int(255 * a),), anchor='mm')
    chip(im, T('+15 MIN', '+15 నిమిషాలు'), 330, 820, pop(u, .5, None, .2), 44, fg=(255, 176, 168), bd=RED)
    if pop(u, .5, None, .2) > .5: ImageDraw.Draw(im).line([(300, 860), (cx + 30, cy - hh / 2 + 10)], fill=RED, width=5)
    chip(im, T('NO STOPPED CARS IN SIGHT', 'ఆగిన కారు ఒక్కటీ లేదు'), 540, 300, pop(t, w_single), 30)
    label(im, T('DRAMATIZED · SCREEN ILLUSTRATIVE', 'నాటకీయ దృశ్యం · స్క్రీన్ ఉదాహరణ')); return im
drawn('g', cut_g, cut_h + LD, scene_g)
# ================= H · line 13, the ready 3D Data Chart style =================
SEG['h'] = (cut_h, cut_i + LD, f'{S}/h.mp4')
if not os.path.exists(SEG['h'][2]):
    spec = json.load(open(f'{BASE}/board/l13_{L}.json')); spec['start'] = round(w_usual - cut_h, 2); spec['stagger'] = round(max(.4, (w_mach - w_usual) / 2), 2)
    json.dump(spec, open(f'{S}/l13.json', 'w'), ensure_ascii=False)
    run(['python3', f'{REPO}/pipeline/styles/render_style.py', 'chart_3d', '--spec', f'{S}/l13.json', '--aspect', '9x16', '--video', SEG['h'][2] + '.raw.mp4', '--dur', f'{cut_i + LD - cut_h:.3f}'])
    run(['ffmpeg', '-v', 'error', '-y', '-i', SEG['h'][2] + '.raw.mp4', '-vf', f'scale=1080:1920,fps={FPS}', *ENC, SEG['h'][2]])
# ================= I · line 14 on the map =================
page('i', cut_i, cut_k + LD)
# ================= K · line 15, the callback: Berlin =================
P2 = img(f'{BASE}/board/r1_5.5.png')
def scene_k(t):
    u = t - cut_k; top = zoom_on(P2, 540, 900, 1.0 + .02 * u)[0].crop((0, 420, W, 1380)); im = Image.new('RGB', (W, H)); im.paste(top, (0, 0))
    im.paste(map_panel(W, 960, t, 1.0, dots=ease((t - w_99b) / 1.6)), (0, 960)); im = im.convert('RGBA'); d = ImageDraw.Draw(im); d.rectangle([0, 956, W, 964], fill=CREAM)
    dot(im, 540, 1440, 20, 1 - ease((t - w_99b) / .5), (u % 1.2) / 1.2)
    chip(im, T('99 SLOW DOTS', '99 నెమ్మది డాట్లు'), 540, 300, pop(t, w_99b), 34, fg=(188, 212, 255), bd=BLUE)
    chip(im, T('= 99 STUCK CARS', '= 99 ఆగిపోయిన కార్లు'), 540, 1700, pop(t, w_stuck), 34, fg=(255, 176, 168), bd=RED)
    label(im, T('RECREATION · MAP ILLUSTRATIVE', 'పునఃసృష్టి · మ్యాప్ ఉదాహరణ')); return im
drawn('k', cut_k, cut_l + LD, scene_k)
# ================= L · lines 16–17 + closing on the map =================
page('l', cut_l, END)
# ================= composite: Reveal Lens on the dot at each join =================
ORDER = ['a', 'b', 'c', 'd', 'e', 'g', 'h', 'i', 'k', 'l']
LENS = {'c': lambda t: dot_b(t) or (540, 960), 'e': lambda t: dot_d(t), 'g': lambda t: (115, 556), 'h': lambda t: (100, 1060), 'i': lambda t: (195, 480), 'k': lambda t: (540, 960), 'l': lambda t: (540, 1440)}
def active(t):
    cur = None
    for n in ORDER:
        if t >= SEG[n][0] - 1e-6: cur = n
    return cur
class Reader:
    def __init__(s, f, start):
        s.p = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', f'{start / FPS:.4f}', '-i', f, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE); s.i = start; s.last = None
    def get(s, i):
        while s.i <= i:
            b = s.p.stdout.read(W * H * 3)
            if len(b) == W * H * 3: s.last = np.frombuffer(b, np.uint8).reshape(H, W, 3)
            s.i += 1
        return s.last
yy_ = np.mgrid[0:H, 0:W]
def chips_over(n, im, t):
    if n == 'a': chip(im, T('2020 · BERLIN', '2020 · బెర్లిన్'), 540, 160, pop(t, .3), 34); label(im, T('RECREATION', 'పునఃసృష్టి'))
    if n == 'c': chip(im, T('HYDERABAD · 9 AM', 'హైదరాబాద్ · ఉదయం 9'), 540, 160, pop(t, at[4] + .2), 32); label(im, T('DRAMATIZED', 'నాటకీయ దృశ్యం'))
    if n == 'e' and t > P('BKe'):   # the stranger's phone: its dot keeps pulsing while we wait for the alert (subject, no hold)
        ph = ((t - P('BKe')) % 1.2) / 1.2; o = Image.new('RGBA', (W, H), (0, 0, 0, 0)); rr = 30 + 70 * ph
        ImageDraw.Draw(o).ellipse([115 - rr, 556 - rr, 115 + rr, 556 + rr], outline=BLUE + (int(230 * (1 - ph)),), width=6); im.alpha_composite(o)
    if n == 'l':
        chip(im, T('SOMEONE AHEAD', 'ముందు ఎవరో'), 540, 330, pop(t, P('PW') - .3, P('P17') - .2), 34, fg=(188, 212, 255), bd=BLUE)
        chip(im, T('THE FASTEST WAY?', 'వేగమైన దారి?'), 540, 960, pop(t, P('PF')), 46, fg=(188, 212, 255), bd=BLUE)
NF = round(END * FPS); CH = 450
def chunk(c0):
    out = f'{S}/c_{c0 // CH:03d}.mp4'
    if os.path.exists(out): return out
    RD = {}
    def fr(name, t):
        idx = int(round((t - SEG[name][0]) * FPS))
        if name not in RD: RD[name] = Reader(SEG[name][2], max(0, idx))
        return RD[name].get(idx)
    wr = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', *ENC, out + '.tmp.mp4'], stdin=subprocess.PIPE)
    for fi in range(c0, min(NF, c0 + CH)):
        t = fi / FPS; n = active(t); i = ORDER.index(n); base = fr(n, t); t0 = SEG[n][0]
        if n == 'h':   # the chart: a slow push the whole time, so its opening (before "usually") never holds
            base = np.asarray(zoom_on(Image.fromarray(base), 540, 900, 1 + .07 * (t - t0) / (SEG['h'][1] - t0))[0])
        base = base.astype(np.float32)
        if n in LENS and t < t0 + LD:
            old = fr(ORDER[i - 1], t).astype(np.float32); cx, cy = LENS[n](t0); lk = ease((t - t0) / LD)
            R = lerp(30, 2300, lk); dist = np.sqrt((yy_[1] - cx) ** 2 + (yy_[0] - cy) ** 2)
            m = np.clip((R - dist) / 40 + .5, 0, 1)[..., None]; ring = np.exp(-((dist - R) / 14) ** 2)[..., None] * (1 - lk * .6)
            base = old * (1 - m) + base * m; base = base * (1 - ring) + np.array(BLUE, np.float32) * ring
        im = Image.fromarray(base.clip(0, 255).astype(np.uint8)).convert('RGBA'); chips_over(n, im, t)
        wr.stdin.write(im.convert('RGB').tobytes())
    wr.stdin.close(); assert wr.wait() == 0; os.replace(out + '.tmp.mp4', out); print('chunk', c0 // CH, flush=True); return out
outs = [chunk(c0) for c0 in range(0, NF, CH)]
open(f'{S}/chunks.txt', 'w').write(''.join(f"file '{o}'\n" for o in outs))
PIC = f'{OUT}/pic_{L}.mp4'; run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{S}/chunks.txt', '-c', 'copy', PIC]); print('pictures ok', flush=True)
# ================= sound (cue sheet: SD-01/03/06, MU-03) =================
N = int(END * SR) + SR; vox = np.zeros(N); amb = np.zeros(N)
def load(p):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout; return np.frombuffer(raw, np.float32).astype(float)
db = lambda x: 10 ** (x / 20); nrm = lambda y, pk=-1: y / (np.abs(y).max() + 1e-9) * db(pk)
def put(buf, y, t0, g=0, fi=.01, fo=.05):
    y = y * db(g); n = len(y); e = np.ones(n); a_, b_ = int(fi * SR), int(fo * SR)
    if a_: e[:a_] = np.linspace(0, 1, a_)
    if b_: e[-b_:] *= np.linspace(1, 0, b_)
    i = int(t0 * SR); j = min(N, i + n); buf[i:j] += (y * e)[:j - i]
def bed(y, a, z, g, fi=.4, fo=.5):
    if z > a: n = int((z - a) * SR); put(amb, np.tile(y, n // len(y) + 2)[:n], a, g, fi, fo)
CAT = json.load(open(f'{REPO}/sfx/catalog.json')); SFX = lambda k: nrm(load(f'{REPO}/sfx/{CAT[k]["file"]}'))
for n in range(1, 18): put(vox, nrm(load(LN[n]['file'])), at[n], 0, .005, .03)
wheels, air, tick, knock, unfold, ticker = SFX('handcart_wheels_bridge'), SFX('city_bridge_air'), SFX('tick'), SFX('sub_knock'), SFX('map_unfold'), SFX('ticker_run')
jam = nrm(load('/home/claude/maps/sfx/traffic_jam.mp3')); alert = nrm(load('/home/claude/maps/sfx/nav_alert.mp3'))
bed(wheels, 0, w_no2, -10, .02, .12); bed(air, 0, SPLIT_OUT + .4, -24, .2, .6)                 # 0–0.8 s: the wheels' own moment; stop on "no traffic" → silence beat
put(amb, knock, w_pocket, -12)                                                                 # L3 "pocket"
put(amb, jam[:int(.9 * SR)], cut_c, -8, .02, .35); bed(jam, cut_c + .6, cut_e, -25, .3, .5)    # L4 horns' own moment, then low
put(amb, tick, w_upd + .1, -16, .001, .02); put(amb, unfold, cut_e - .05, -16, .02, .4)        # L5 lift · L6 rise
bed(jam, cut_e + .3, we(11), -31, .6, .8)
put(amb, tick, P('S1') + .5, -19, .001, .02); bed(ticker, P('S3'), P('S4') - .1, -26, .1, .3)  # L7 tag · L9 sped-up clock
put(amb, knock, w_red10, -13); put(amb, tick, P('S4r'), -16, .001, .02); put(amb, tick, P('BKe'), -16, .001, .02)   # L10 red · crash · L11 counter
put(amb, alert, cut_g + .3, -7, .005, .1)                                                       # L12: the nav alert on its own, no voice, no music
for k in range(3): put(amb, tick, cut_h + json.load(open(f'{S}/l13.json'))['start'] + k * json.load(open(f'{S}/l13.json'))['stagger'] + .2, -18, .001, .02)
put(amb, tick, P('ALf'), -16, .001, .02)
bed(wheels, cut_k, cut_l, -16, .3, .6)                                                          # L15 callback: the same wheels
put(amb, alert, P('PW'), -22, .005, .2)                                                         # L16 callback: the alert, very soft, on "warning you"
put(amb, tick, P('PF'), -16, .001, .02)
mu = load(f'{REPO}/music/before_the_world_wakes.mp3'); tt = np.arange(N) / SR; MU_IN = w_pocket - .3
music = np.zeros(N); n_ = min(N, len(mu) + int(MU_IN * SR)); music[int(MU_IN * SR):n_] = mu[:n_ - int(MU_IN * SR)]
gate = np.clip((tt - MU_IN) / 1.2, 0, 1) * (1 - np.clip((tt - (we(11) - .6)) / .8, 0, 1) * (1 - np.clip((tt - (at[12] + .6)) / 1.5, 0, 1)))
gate *= 1 - .4 * np.clip((tt - cut_k) / .6, 0, 1) * (1 - np.clip((tt - cut_l) / .8, 0, 1))      # hushed in the callback
music *= gate * np.clip((END - tt) / 2.0, 0, 1)
CAPS = []
for g, n in enumerate(range(1, 18)):
    for w in LN[n]['words']: CAPS.append({'w': w['w'], 's': at[n] + w['s'], 'e': at[n] + w['e'], 'g': g})
for p in ('yt', 'ig'):
    v = vox.copy(); put(v, nrm(load(f'/home/claude/bag/work/voice_cl_{L}_{p}.wav')), CL, 0, .005, .03)
    k_ = int(.25 * SR); env = np.convolve(np.abs(v), np.ones(k_) / k_, 'same'); mus = music * (.16 - .1 * np.clip(env / .04, 0, 1))
    sf.write(f'{OUT}/voice_{L}_{p}.wav', np.clip(v[:int(END * SR)], -1, 1), SR); sf.write(f'{OUT}/bed_{L}_{p}.wav', np.clip((v + amb + mus)[:int(END * SR)], -1, 1), SR)
json.dump(CAPS, open(f'{OUT}/caps_{L}.json', 'w'), ensure_ascii=False)
json.dump({'start': 0, 'dur': END, 'cues': []}, open(f'{OUT}/cues_{L}.json', 'w'))
json.dump({'cl': CL, 'end': END, 'cld': CLD, 'holds': []}, open(f'{OUT}/plan_{L}.json', 'w'))
print('done', L, round(END, 2), flush=True)
