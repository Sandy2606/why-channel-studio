"""Flush remake v4 · opening preview (WF-02), lines 1–7: python3 opening_v4.py <lang>
V1 flush → V2 Musi (≤2 s, labelled) → V1 push into the drain + YOUR WATER marker → V3 building pipe (+ joining streams)
→ Remotion isometric-flow → V4 sewer on 'a bigger one' → Remotion map-route (schematic) → F3 aerial (reconstruction) push
→ Remotion blueprint-draw → plant progress strip → V5 pump house (strip: PUMPS)."""
import sys, json, subprocess, os, math, numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFont, ImageFilter
REPO = '/home/claude/why-channel-studio'
sys.path.insert(0, f'{REPO}/pipeline/why_engine/render'); from finalize import write_ass
sys.path.insert(0, f'{REPO}/pipeline/remotion_effects'); from remotion_clip import render_clip, cue
L = sys.argv[1]; TE = L == 'te'; FPS, SR, W, H = 30, 48000, 1080, 1920
A, OUT = '/home/claude/flush/assets', '/home/claude/flush/preview3'; S = f'{OUT}/w_{L}'; os.makedirs(S, exist_ok=True)
FONTS = '/home/claude/bag/work/fonts'
LN = {x['n']: x for x in json.load(open('/home/claude/flush/v4voice/lines.json'))[L]}
run = lambda a: subprocess.run(a, check=True)
r30 = lambda x: round(x * FPS) / FPS
ENC = ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', '-pix_fmt', 'yuv420p', '-r', str(FPS), '-an']
FONT = (f'{FONTS}/WhyTeluguBlack.ttf', 30) if TE else (f'{REPO}/brand/fonts/SpaceMono-Bold.ttf', 26)
font = lambda sz=None: ImageFont.truetype(FONT[0], sz or FONT[1])
def wt(n, *keys, nth=0):
    ws = LN[n]['words']; hits = [w for w in ws if w['w'].strip(',.…?:').lower() in keys]; return hits[nth]['s']
# ---- timeline ----
GAP = {1: .3, 2: .15, 3: .2, 4: .25, 5: .3, 6: .3}
at = {1: .45}
for n in range(2, 8): at[n] = r30(at[n - 1] + LN[n - 1]['dur'] + GAP[n - 1])
END = r30(at[7] + LN[7]['dur'] + 1.6)
cut = r30(at[1] + wt(1, 'ఈ' if TE else 'this') - .05)            # match cut to the river
back = r30(at[1] + wt(1, 'మరి' if TE else 'so') - .08)           # back to the bowl for the question
cut_d = r30(at[3] - .1)                                           # building pipe
cut_e = r30(at[4] - .1)                                           # isometric flow
cut_f = r30(at[4] + wt(4, 'పెద్ద' if TE else 'bigger') - .08)    # 'a bigger one' → real sewer
cut_g = r30(at[5] - .12)                                          # map route
cut_h = r30(at[6] - .12)                                          # Nagole aerial
cut_i = r30(at[6] + wt(6, 'రోజుకి' if TE else 'a', nth=0 if TE else 0) - .1)   # 'A plant built for…' → blueprint
cut_j = r30(at[7] - .1)                                           # pump house
print(L, dict(cut=cut, back=back, cut_d=cut_d, cut_e=cut_e, cut_f=cut_f, cut_g=cut_g, cut_h=cut_h, cut_i=cut_i, cut_j=cut_j, END=END))
assert back - cut <= 2.05, 'Musi shot must stay ≤ 2 s'
# ---- Remotion clips (owned effects) ----
SRC_SEW = 'మూలం: సాధారణ సీవర్ ఇంజినీరింగ్' if TE else 'SOURCE: GENERAL SEWER ENGINEERING'
SRC_NAG = 'మూలం: INDIAN INFRASTRUCTURE · THE WATER DIGEST' if TE else 'SOURCE: INDIAN INFRASTRUCTURE · THE WATER DIGEST'
def rc(effect, props, d, name):
    out = f'{S}/{name}.mp4'
    if not os.path.exists(out): render_clip(effect, {'demo': False, **props, 'durationFrames': round(d * FPS)}, aspect='9x16', lang=L, out=out)
    return out
iso = rc('isometric-flow', {'stages': ['మీ బిల్డింగ్', 'కాలనీ డ్రైనేజీ', 'పెద్ద డ్రైన్', 'ఇంకా పెద్దది'] if TE else ['YOUR BUILDING', 'COLONY DRAIN', 'BIGGER SEWER', 'TRUNK SEWER'],
         'simplified': True, 'source': SRC_SEW,
         'cues': {'travel': cue(at[4] + wt(4, 'కాలనీ' if TE else 'colony') - cut_e)}}, cut_f - cut_e, 'iso')
mp = rc('map-route', {'origin': 'మీ ఇల్లు' if TE else 'YOUR HOME', 'destination': 'నాగోల్ ప్లాంట్' if TE else 'NAGOLE PLANT',
        'distance': 'ఊహా చిత్రం · మ్యాప్ కాదు' if TE else 'SCHEMATIC · NOT A REAL MAP', 'travelLabel': 'గ్రావిటీ + పంపులు' if TE else 'GRAVITY + PUMPS',
        'routeSource': SRC_NAG, 'distanceSource': 'Schematic label, no distance claimed',
        'cues': {'draw': cue(at[5] + .2 - cut_g), 'arrive': cue(at[5] + wt(5, 'పంపులు' if TE else 'pumps') - cut_g)}}, cut_h - cut_g, 'map')
bp = rc('blueprint-draw', {'subject': 'నాగోల్ STP · మీ నీళ్ల దారి' if TE else "NAGOLE STP · YOUR WATER'S ROUTE",
        'labels': [{'text': 'పంపులు + స్క్రీన్లు', 'at': 0}, {'text': 'బ్యాక్టీరియా ట్యాంకులు', 'at': 3}, {'text': 'క్లోరిన్ → నది', 'at': 6}] if TE else
                  [{'text': 'PUMPS + SCREENS', 'at': 0}, {'text': 'BACTERIA TANKS', 'at': 3}, {'text': 'CHLORINE → RIVER', 'at': 6}],
        'scaleNote': 'సరళీకరించిన చిత్రం · స్కేల్ కాదు' if TE else 'SIMPLIFIED · NOT TO SCALE',
        'outline': [[8, 20], [30, 20], [30, 45], [55, 45], [55, 20], [92, 20], [92, 80], [55, 80], [8, 80]], 'source': SRC_NAG,
        'cues': {'draw': 4}}, cut_j - cut_i, 'bp')
print('remotion ok')
# ---- base pictures ----
def gen(src, ss, d, out, z0=1.0, z1=1.05, speed=1.0):
    n = round(d * FPS)
    run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{ss:.3f}', '-i', src, '-vf', f"setpts=PTS/{speed},scale=1097:1920:flags=lanczos,crop=1080:1920,fps={FPS},scale=w='trunc(1080*({z0}+({z1}-{z0})*n/{n})/2)*2':h=-2:eval=frame,crop=1080:1920,setsar=1,tpad=stop_mode=clone:stop_duration=2", '-frames:v', str(n), *ENC, out])
def still(img, d, out, z0=1.0, z1=1.08):
    n = round(d * FPS)
    run(['ffmpeg', '-v', 'error', '-y', '-loop', '1', '-framerate', str(FPS), '-i', img, '-vf', f"scale=1080:1920,zoompan=z='{z0}+({z1}-{z0})*on/{n}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s=1080x1920:fps={FPS}", '-frames:v', str(n), *ENC, out])
def fit(src, d, out, lift=0):   # Remotion clip: exact length; lift moves content up (clears the caption line)
    lf = f'crop=1080:{1920 - lift}:0:{lift},pad=1080:1920:0:0:color=0xF3F0E9,' if lift else ''
    run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-vf', f'{lf}fps={FPS},tpad=stop_mode=clone:stop_duration=3', '-frames:v', str(round(d * FPS)), *ENC, out])
V = lambda n: f'{A}/{n}.mp4'
cl = (cut - 0) / 6.5
gen(V('V1_flush'), 0, cut, f'{S}/a.mp4', 1.0, 1.05, speed=min(1, 6.5 / cut))
gen(V('V2_musi'), .3, back - cut, f'{S}/b.mp4', 1.0, 1.03)
gen(V('V1_flush'), max(0, 6.55 - (cut_d - back)), cut_d - back, f'{S}/c.mp4', 1.06, 1.35)      # push into the drain
gen(V('V3_cutaway'), 0, cut_e - cut_d, f'{S}/d.mp4', 1.0, 1.02, speed=min(1, 6.5 / (cut_e - cut_d)))
fit(iso, cut_f - cut_e, f'{S}/e.mp4', lift=170)
gen(V('V4_sewer'), 0, cut_g - cut_f, f'{S}/f.mp4', 1.0, 1.06)
fit(mp, cut_h - cut_g, f'{S}/g.mp4')
still(f'{A}/F3_plant.png', cut_i - cut_h, f'{S}/h.mp4', 1.0, 1.1)
fit(bp, cut_j - cut_i, f'{S}/i.mp4')
gen(V('V5_pump'), 0, END - cut_j, f'{S}/j.mp4', 1.0, 1.04, speed=min(1, 6.5 / (END - cut_j)))
open(f'{S}/l.txt', 'w').write(''.join(f"file '{S}/{x}.mp4'\n" for x in 'abcdefghij'))
run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{S}/l.txt', '-c', 'copy', f'{S}/base.mp4'])
# ---- overlays: labels, YOUR WATER marker, joining streams, plant progress strip ----
AMBER, CREAM, INK = (242, 169, 59), (244, 241, 234), (10, 11, 13)
def chip(dr, cx, cy, txt, f, bg=INK, fg=CREAM, pad=20, r=14):
    tw = dr.textlength(txt, font=f); h = f.size + 22
    dr.rounded_rectangle([cx - tw / 2 - pad, cy - h / 2, cx + tw / 2 + pad, cy + h / 2], r, fill=bg); dr.text((cx, cy + 1), txt, font=f, fill=fg, anchor='mm')
def drop(im, x, y, s=1.0, a=1.0, lab=True):
    """amber glowing water drop + label"""
    g = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(g); r = 26 * s
    d.ellipse([x - r * 2.2, y - r * 2.2, x + r * 2.2, y + r * 2.2], fill=AMBER + (int(90 * a),)); g = g.filter(ImageFilter.GaussianBlur(18 * s)); d = ImageDraw.Draw(g)
    d.ellipse([x - r, y - r * .3, x + r, y + r * 1.4], fill=AMBER + (int(255 * a),)); d.polygon([(x - r * .92, y + r * .1), (x, y - r * 1.6), (x + r * .92, y + r * .1)], fill=AMBER + (int(255 * a),))
    d.ellipse([x - r * .45, y + r * .1, x - r * .05, y + r * .6], fill=(255, 240, 210, int(200 * a)))
    if lab and a > .3:
        f = font(26 if TE else 22); txt = 'మీ నీళ్లు' if TE else 'YOUR WATER'; tw = d.textlength(txt, font=f)
        lx = x + r + 18 if x < W - tw - 120 else x - r - 18 - tw - 32
        d.rounded_rectangle([lx, y - 22, lx + tw + 32, y + 26], 12, fill=INK + (int(230 * a),)); d.text((lx + 16, y + 2), txt, font=f, fill=AMBER + (int(255 * a),), anchor='lm')
    im.alpha_composite(g)
STAGES = ['పంపులు', 'స్క్రీన్లు', 'ఇసుక', 'బ్యాక్టీరియా', 'క్లోరిన్', 'నది'] if TE else ['PUMPS', 'SCREENS', 'GRIT', 'BACTERIA', 'CHLORINE', 'RIVER']
def strip(im, cur, a):
    g = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(g); f = font(22 if TE else 18)
    x0, x1, y = 70, 1010, 262; d.rounded_rectangle([x0 - 10, y - 34, x1 + 10, y + 34], 18, fill=INK + (int(215 * a),))
    n = len(STAGES); cw = (x1 - x0) / n
    for i, st in enumerate(STAGES):
        cx = x0 + cw * (i + .5)
        if i < n - 1: d.line([cx + 8, y + 18, cx + cw - 8, y + 18], fill=(90, 90, 90, int(255 * a)), width=2)
        col = AMBER if i == cur else (CREAM if i < cur else (130, 128, 122))
        d.ellipse([cx - 6, y + 12, cx + 6, y + 24], fill=col + (int(255 * a),))
        d.text((cx, y - 8), st, font=f, fill=col + (int(255 * a),), anchor='mm')
    im.alpha_composite(g)
lab_musi = 'ఉదాహరణ చిత్రం · మూసీ నది, హైదరాబాద్' if TE else 'ILLUSTRATIVE · MUSI RIVER, HYDERABAD'
lab_plant = 'పునర్నిర్మాణ చిత్రం · నాగోల్ STP' if TE else 'RECONSTRUCTION · NAGOLE STP'
ease = lambda x: 0 if x <= 0 else 1 if x >= 1 else x * x * (3 - 2 * x)
t_flat = at[3] + wt(3, 'ప్రతి' if TE else 'every')
def marker_pos(t):
    if at[2] <= t < cut_d:                                   # sinking into the drain
        k = ease((t - at[2]) / max(.1, cut_d - at[2])); return 500, 860 + 60 * k, 1.0 - .25 * k, ease((t - at[2]) / .35)
    if cut_d <= t < cut_e:                                   # down the building's stack
        k = (t - cut_d) / (cut_e - cut_d); return 412, 260 + 1180 * k, .8, 1
    if cut_f <= t < cut_g:                                   # riding the sewer
        k = (t - cut_f) / (cut_g - cut_f); return 540 + 30 * math.sin(t * 2.1), 1280 - 120 * k, .9, ease((t - cut_f) / .3)
    if cut_j + .2 <= t < END:                                # pumped up into the inlet channel
        k = ease((t - cut_j - .2) / (END - cut_j - .2)); return 700, 560 + 280 * k, .9, ease((t - cut_j - .2) / .3)
    return None
fr = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', f'{S}/base.mp4', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
wr = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', *ENC, f'{S}/pic.mp4'], stdin=subprocess.PIPE)
lf = font(); i = 0
while True:
    buf = fr.stdout.read(W * H * 3)
    if len(buf) < W * H * 3: break
    t = i / FPS; i += 1
    im = Image.frombytes('RGB', (W, H), buf).convert('RGBA'); d = ImageDraw.Draw(im)
    if cut <= t < back: chip(d, 540, 250, lab_musi, lf)
    if cut_h <= t < cut_i: chip(d, 540, 250, lab_plant, lf)
    if cut_d <= t < cut_e and t >= t_flat:                    # streams from every flat join the stack
        g = Image.new('RGBA', (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
        for j, yb in enumerate((300, 640, 980, 1320)):
            k = ease((t - t_flat - j * .25) / .5)
            if k > 0: gd.line([700 - 280 * k, yb, 700, yb], fill=(110, 180, 230, int(220 * min(1, (cut_e - t) / .3))), width=9)
        im.alpha_composite(g.filter(ImageFilter.GaussianBlur(1.5)))
    m = marker_pos(t)
    if m: drop(im, m[0], m[1] + 6 * math.sin(t * 3), m[2], m[3])
    if t >= cut_j - .9: strip(im, 0, ease((t - cut_j + .9) / .4))
    wr.stdin.write(im.convert('RGB').tobytes())
wr.stdin.close(); assert wr.wait() == 0; fr.wait()
print('pictures ok')
# ---- sound (real recordings from sfx/) ----
N = int(END * SR) + SR; vox = np.zeros(N); amb = np.zeros(N)
def load(p):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout; return np.frombuffer(raw, np.float32).astype(float)
db = lambda x: 10 ** (x / 20); nrm = lambda y, pk=-1: y / (np.abs(y).max() + 1e-9) * db(pk)
def put(buf, y, t0, g=0, fi=.01, fo=.05):
    y = y * db(g); n = len(y); e = np.ones(n); a_, b_ = int(fi * SR), int(fo * SR)
    if a_: e[:a_] = np.linspace(0, 1, a_)
    if b_: e[-b_:] *= np.linspace(1, 0, b_)
    i = int(t0 * SR); j = min(N, i + n); buf[i:j] += (y * e)[:j - i]
def bed(y, a, z, g, fi=.4, fo=.5, ramp=None):
    n = int((z - a) * SR); y = np.tile(y, n // len(y) + 2)[:n]
    if ramp: y = y * np.linspace(db(ramp), 1, n)
    put(amb, y, a, g, fi, fo)
SFX = lambda k: nrm(load(f'{REPO}/sfx/{json.load(open(f"{REPO}/sfx/catalog.json"))[k]["file"]}'))
for n in range(1, 8): put(vox, nrm(load('/home/claude/flush/' + LN[n]['file'])), at[n], 0, .005, .03)
fl = SFX('toilet_flush'); put(amb, fl, 0, -8, .002, .4)
bed(SFX('waterfall'), cut - .1, back + .2, -26, .15, .3)
put(amb, fl[int(1.6 * SR):], back - .05, -13, .05, .3)                 # back in the bowl: gurgle into the drain
put(amb, fl[int(2.2 * SR):], cut_d, -17, .05, .6)                    # dropping down the stack
for j in range(4): put(amb, SFX('water_bubbles')[:int(.5 * SR)], t_flat + j * .25, -24, .02, .2)   # each floor joins
sew = SFX('sewer_flow_amb'); bed(sew, cut_e, cut_f, -28, .3, .2); bed(sew, cut_f - .05, cut_g + .3, -15, .1, .4, ramp=-6)   # grows with each bigger pipe
put(amb, SFX('map_unfold'), cut_g, -18, .01, .3)
bed(SFX('machine_hum'), at[5] + wt(5, 'పంపులు' if TE else 'pumps') - .2, cut_h, -26, .3, .4)    # pumping station
put(amb, SFX('pin_push'), at[5] + wt(5, 'పంపులు' if TE else 'pumps') + .9, -14)
bed(SFX('waterfall'), cut_h, cut_i + .3, -32, .3, .4)                 # wide outdoor plant: distant water
put(amb, SFX('scribble'), cut_i + .25, -20, .02, .2)
for j in range(6): put(amb, SFX('tick'), cut_j - .9 + j * .07, -20, .001, .02)     # strip lands
bed(SFX('machine_hum'), cut_j - .05, END, -15, .08, .6); bed(sew, cut_j, END, -20, .2, .6)
mu = load(f'{REPO}/music/the_quiet_meridian.mp3')[:N]; mu = np.pad(mu, (0, max(0, N - len(mu))))
tt = np.arange(N) / SR; k_ = int(.25 * SR); env = np.convolve(np.abs(vox), np.ones(k_) / k_, 'same')
mus = mu * (.16 - .1 * np.clip(env / .04, 0, 1)) * np.clip((tt - cut) / 1.0, 0, 1) * np.clip((END - tt) / .8, 0, 1)
mix = vox + amb + mus; wav = f'{S}/mix.wav'; sf.write(wav, np.clip(mix[:int(END * SR)], -1, 1), SR)
run(['ffmpeg', '-v', 'error', '-y', '-i', wav, '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '48000', f'{S}/mixn.wav'])
# ---- captions + mux ----
caps = []
for g, n in enumerate(range(1, 8)):
    for w in LN[n]['words']: caps.append({'w': w['w'], 's': at[n] + w['s'], 'e': at[n] + w['e'], 'g': g})
ass = f'{S}/caps.ass'; write_ass(ass, caps, L, 'yt', END + 10, 1)
out = f'{OUT}/WHY_Flush_v4_opening_preview_{L.upper()}.mp4'
run(['ffmpeg', '-v', 'error', '-y', '-i', f'{S}/pic.mp4', '-i', f'{S}/mixn.wav', '-vf', f'ass={ass}:fontsdir={FONTS}', '-map', '0:v', '-map', '1:a', '-shortest',
     '-c:v', 'libx264', '-crf', '19', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', out])
print('done', out)
