"""Mosquito Magnets (script v2, delegated Dec 12) · the film: python3 compose_mosq.py <en|te>
Footage T1/T2 (terrace), M (macro), L (two-choice box), S (skin, microscopic) + drawn scenes + the ready 3D Data Chart style.
One subject (DIR-16): the amber scent marker, YOUR SMELL; every join is a Reveal Lens opening from it.
Writes pic_<L>.mp4, voice/bed wavs, caps/cues/plan json for finalize.py (final.sh)."""
import sys, json, subprocess, os, math, numpy as np, soundfile as sf, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import lines as LX
L = sys.argv[1]; TE = L == 'te'
REPO = '/home/claude/why-channel-studio'; ENG = f'{REPO}/pipeline/why_engine'
BASE = '/home/claude/mosq'; PRIV = '/home/claude/private_refs/mosq'; OUT = f'{BASE}/film'; S = f'{OUT}/w_{L}'; os.makedirs(S, exist_ok=True)
FPS, SR, W, H = 30, 48000, 1080, 1920
run = lambda a: subprocess.run(a, check=True)
r30 = lambda x: round(x * FPS) / FPS
ENC = ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', '-pix_fmt', 'yuv420p', '-r', str(FPS), '-an']
ease = lambda x: 0. if x <= 0 else 1. if x >= 1 else x * x * (3 - 2 * x)
clamp = lambda x, a=0., b=1.: max(a, min(b, x))
lerp = lambda a, b, k: a + (b - a) * k
T = lambda en, te: te if TE else en
INK, CREAM, AMBER, RED, BLUE, GREEN = (10, 11, 13), (244, 241, 234), (255, 178, 36), (232, 57, 46), (120, 170, 255), (140, 220, 140)
# ================= voice, word timings, timeline =================
WJ = json.load(open(f'{BASE}/voice/words.json')); TXT = LX.TE if TE else LX.EN
ORDERV = ['S1', 'F1', 'N1', 'N2', 'N3', 'N4', 'F2', 'S2']
DUR = {k: sf.info(f'{BASE}/voice/{L}_{k}.mp3').duration for k in ORDERV}
GAP = {'S1': .3, 'F1': .55, 'N1': .5, 'N2': .45, 'N3': .6, 'N4': .75, 'F2': .3}
OPEN = .6; at = {'S1': OPEN + .35}                                             # 0–0.6 s: the mosquito lands (whine) → SLAP
for a_, b_ in zip(ORDERV, ORDERV[1:]): at[b_] = r30(at[a_] + DUR[a_] + GAP[a_])
WD = {}; LS = {}                                                             # words (film time) · line starts
for k in ORDERV:
    ws = [w for w in WJ[f'{L}_{k}'] if w['type'] == 'word' and not w['text'].startswith('[')]
    WD[k] = [dict(w=w['text'], s=at[k] + w['start'], e=at[k] + w['end']) for w in ws]; i = 0; LS[k] = []
    for ln in TXT[k]: LS[k].append(WD[k][i]['s']); i += len(ln.split())
def wt(k, key, nth=0):
    hits = [w for w in WD[k] if w['w'].strip(',.…?:!"').lower().startswith(key.lower())]; return hits[nth]['s']
def we(k): return at[k] + DUR[k]
def le(k, i): return LS[k][i + 1] if i + 1 < len(LS[k]) else we(k)          # end of line i (start of the next)
CLD = {p: sf.info(f'/home/claude/bag/work/voice_cl_{L}_{p}.wav').duration for p in ('yt', 'ig')}
CL = r30(we('S2') + .55); END = r30(CL + max(CLD.values()) + 2.6); LD = .45
# words the pictures act on (DIR-03)
w_sweet = wt('F1', T('sweet', 'తీపి')); w_evid = wt('N1', T('evidence', 'ఆధారం'))
w_breath = wt('N1', T('breath', 'ఊపిరి')); w_heat = wt('N1', T('heat', 'వేడి')); w_smell = wt('N1', T('smell', 'వాసన'))
w_breathes = wt('N1', T('breathes', 'ఊపిరి'), 0 if not TE else 1); w_warm = wt('N1', T('warm', 'వెచ్చ')); w_whyyou = wt('N1', T('why', 'మిమ్మల్నే'))
w_2022 = wt('N2', '2022'); w_nylon = wt('N2', T('nylon', 'నైలాన్')); w_hours = wt('N2', T('hours', 'గంటల')); w_skin2 = wt('N2', T("skin's", 'వాసనంతా'))
w_ends = wt('N2', T('ends', 'చివర్లా')); w_mosq_in = wt('N2', T('mosquitoes', 'దోమల్ని'))
w_nopeople = LS['N3'][0]; w_noblood = wt('N3', T('blood', 'రక్తం')); w_just = wt('N3', T('just', 'ఉన్నది')); w_fav = wt('N3', T('favourite', 'ఫేవరెట్'))
w_33 = LS['N3'][2]; w_hund = wt('N3', T('hundred', 'వంద'))
w_skin4 = wt('N4', T('skin', 'చర్మంలో')); w_oil = wt('N4', T('oil', 'నూనె')); w_bact = wt('N4', T('bacteria', 'బ్యాక్టీరియా'))
w_acids = wt('N4', T('acids', 'యాసిడ్స్‌గా')); w_cheese = wt('N4', T('cheese', 'చీజ్')); w_carb = wt('N4', T('carboxylic', 'కార్బాక్సిలిక్'))
w_3yrs = wt('N4', T('three', 'మూడేళ్ళ')); w_still = wt('N4', T('still', 'ఫేవరెట్లు'))
# cuts (one subject: the amber scent marker; joins open from it)
cut_a2 = None                                                                # set from the T1 clip length below
cut_m = r30(LS['N1'][1] - .2); cut_c = r30(LS['N1'][2] - .1); cut_d = r30(at['N2'] - .15)
cut_e = r30(LS['N2'][1] - .1); cut_f = r30(LS['N2'][2] - .1); cut_l = r30(w_mosq_in - .1)
cut_g = r30(w_33 - .15); cut_h = r30(at['N4'] - .1); cut_s = r30(w_skin4 - .05); cut_j = r30(min(LS['N4'][2] - .1, cut_s + 7.85 / .9 - .5)); cut_k = r30(LS['N4'][3] - .1)
cut_t2 = r30(at['F2'] - .45)
# ================= helpers =================
def font(sz, mono=False):
    if TE: return ImageFont.truetype(f'{ENG}/engine/fonts/WhyTeluguBlack.ttf', sz)
    return ImageFont.truetype(f'{REPO}/brand/fonts/{"SpaceMono-Bold" if mono else "ArchivoBlack-Regular"}.ttf', sz)
_cc = {}
def chip(im, txt, cx, cy, a=1., sz=30, fg=CREAM, bd=(255, 255, 255), mono=False, sc=1.):
    if a <= .01: return
    k = (txt, sz, fg, bd, mono)
    if k not in _cc:
        fo = font(sz, mono); tw = int(ImageDraw.Draw(Image.new('L', (1, 1))).textlength(txt, font=fo)); h = sz + 28
        c = Image.new('RGBA', (tw + 48, h + 4), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
        d.rounded_rectangle([2, 2, tw + 45, h + 1], 18, fill=INK + (225,), outline=bd + (255,), width=3); d.text((tw / 2 + 24, h / 2 + 3), txt, font=fo, fill=fg, anchor='mm'); _cc[k] = c
    c = _cc[k]
    if sc != 1: c = c.resize((max(1, int(c.width * sc)), max(1, int(c.height * sc))), Image.BICUBIC)
    if a < 1: c = c.copy(); c.putalpha(c.getchannel('A').point(lambda v: int(v * a)))
    cx = clamp(cx, c.width / 2 + 24, W - c.width / 2 - 24); im.alpha_composite(c, (int(cx - c.width / 2), int(cy - c.height / 2)))
def pop(t, t0, t1=None, d=.25): return ease((t - t0) / d) * (1 - ease((t - t1) / d) if t1 is not None else 1)
def stamp(t, t0): k = clamp((t - t0) / .14); return (k > 0) * 1., 1.6 - .6 * ease(k)          # alpha, scale: lands on the word
def label(im, txt): chip(im, txt, 540, 1846, .9, 22, mono=True, bd=(90, 90, 90))
def scent(im, x, y, t, a=1., r=20, lab=None, la=1., up=True):
    """the one subject (DIR-16): amber marker with three rising scent wisps"""
    if a <= .01: return
    o = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(o)
    d.ellipse([x - r * 2.4, y - r * 2.4, x + r * 2.4, y + r * 2.4], fill=AMBER + (int(55 * a),))
    for j in (-1, 0, 1):
        pts = []
        for s in range(14):
            u = s / 13; yy = y - r * 1.3 - u * r * 5.2; xx = x + j * r * 1.05 + math.sin(u * 7 + t * 5 + j * 2) * r * .45 * (.4 + u)
            pts.append((xx, yy))
        ph = (t * .9 + j * .33) % 1; aa = int(230 * a * (1 - ph * .5))
        d.line(pts, fill=AMBER + (aa,), width=max(3, int(r * .28)), joint='curve')
    d.ellipse([x - r * 1.25, y - r * 1.25, x + r * 1.25, y + r * 1.25], fill=CREAM + (int(255 * a),)); d.ellipse([x - r, y - r, x + r, y + r], fill=AMBER + (int(255 * a),))
    im.alpha_composite(o)
    if lab: chip(im, lab, x, y + r * 3.2, a * la, 26, fg=AMBER, bd=AMBER)
def zoom_on(src, cx, cy, z, ox=None, oy=None):
    ox = cx if ox is None else ox; oy = cy if oy is None else oy; a = 1 / z
    x0 = clamp(cx - ox * a, 0, W - W * a); y0 = clamp(cy - oy * a, 0, H - H * a)
    return src.transform((W, H), Image.AFFINE, (a, 0, x0, 0, a, y0), Image.BICUBIC), (cx - x0) / a, (cy - y0) / a
def zmap(cx, cy, z, ox=None, oy=None):
    """where (px,py) of the source lands after zoom_on(...) (for markers)"""
    ox = cx if ox is None else ox; oy = cy if oy is None else oy; a = 1 / z
    x0 = clamp(cx - ox * a, 0, W - W * a); y0 = clamp(cy - oy * a, 0, H - H * a)
    return lambda px, py: ((px - x0) / a, (py - y0) / a)
VF = ',scale=-2:1920:flags=lanczos,crop=1080:1920,fps=30,setsar=1,tpad=stop_mode=clone:stop_duration=3'
def gen(src, ss, d, out, speed=1.0):
    n = round(d * FPS); speed = clamp(speed, .9, 1.1)
    run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{ss:.3f}', '-i', src, '-vf', f"setpts=PTS/{speed}" + VF, '-frames:v', str(n), *ENC, out + '.tmp.mp4']); os.replace(out + '.tmp.mp4', out)
def frames_of(src, ss, n, speed):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{ss:.3f}', '-i', src, '-vf', f'setpts=PTS/{speed}' + VF, '-frames:v', str(n), '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True, check=True).stdout
    return [Image.frombytes('RGB', (W, H), raw[i:i + W * H * 3]) for i in range(0, len(raw) - W * H * 3 + 1, W * H * 3)]
def clipdur(p): return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p], capture_output=True, text=True).stdout)
def img(p): return Image.open(p).convert('RGB').resize((W, H), Image.LANCZOS)
def lastframe(src, speed=1.0):
    p = src + '.last.png'
    if not os.path.exists(p): run(['ffmpeg', '-v', 'error', '-y', '-sseof', '-0.1', '-i', src, '-vf', VF.lstrip(','), '-frames:v', '1', '-update', '1', p])
    return Image.open(p).convert('RGB')
SEG = {}
def drawn(name, t0, t1, fn):
    f = f'{S}/{name}.mp4'; SEG[name] = (t0, t1, f)
    if os.path.exists(f): return
    n = round((t1 - t0) * FPS); p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', *ENC, f + '.tmp.mp4'], stdin=subprocess.PIPE)
    for i in range(n): p.stdin.write(fn(t0 + i / FPS).convert('RGB').tobytes())
    p.stdin.close(); assert p.wait() == 0; os.replace(f + '.tmp.mp4', f); print('scene', name, flush=True)
def footage(name, src, t0, t1, ss=0., fit=None):
    """a clip played over [t0,t1); speed fits `fit` seconds of source into the window (0.9–1.1)"""
    d = t1 - t0; sp = clamp((fit or d) / d, .9, 1.1); SEG[name] = (t0, t1, f'{S}/{name}.mp4'); SEG[name + '_sp'] = sp
    if not os.path.exists(SEG[name][2]): gen(src, ss, d, SEG[name][2], sp)
    return sp
M_ = json.load(open(f'{BASE}/marks.json'))                                    # positions measured on the clips (marks.py)
TF = img(f'{PRIV}/T_frame.png'); LF = img(f'{PRIV}/L_frame.png')
# ================= A · T1: the slap (S1, F1) and the plate after it (N1 line 1) =================
M = f'{PRIV}/M_clip.mp4'; MD = clipdur(M)
SEG['o'] = (0, OPEN, f'{S}/o.mp4')                                            # the opener: the clip's last moment, she is about to bite
if not os.path.exists(SEG['o'][2]): gen(M, MD - .75, OPEN, SEG['o'][2], 1.0)
T1 = f'{PRIV}/T1_clip.mp4'; T1D = clipdur(T1)
cut_a2 = r30(min(cut_m - 1.2, OPEN + (T1D - .1) / .92)); footage('a', T1, OPEN, cut_a2, 0, min(T1D - .1, (cut_a2 - OPEN) * 1.1))
P1 = lastframe(T1); FR = M_['T1_friend_last']; SA = M_['T1_arm_last']
def scene_a2(t):
    u = t - cut_a2; z = 1 + .05 * u
    im, *_ = zoom_on(P1, FR[0], FR[1], z); im = im.convert('RGBA'); mp = zmap(FR[0], FR[1], z)
    a1 = pop(t, at['N1'] - .05); chip(im, T('"SWEET BLOOD"?', '"తీపి రక్తం"?'), 540, 360, a1, 52, fg=CREAM)
    al, sc = stamp(t, w_evid)
    if al: chip(im, T('NO GOOD EVIDENCE', 'సరైన ఆధారం లేదు'), 540, 470, al, 40, fg=(255, 176, 168), bd=RED, sc=sc)
    x, y = mp(*SA); scent(im, x, y, t, ease((t - (cut_m - .5)) / .3), 18)
    label(im, T('DRAMATIZED', 'నాటకీయ దృశ్యం')); return im
drawn('a2', cut_a2, cut_m + LD, scene_a2)
def mark_a2(t): x, y = zmap(FR[0], FR[1], 1 + .05 * (t - cut_a2))(*SA); return x, y
# ================= B · M: how a mosquito finds you (N1 line 2) =================
MSP = footage('m0', M, cut_m, cut_c + LD, 0, min(MD - .8, (cut_c + LD - cut_m) * 1.08))
MQ = M_['M_mosq']
def over_m(im, t):
    chip(im, T('1 · BREATH (CO2)', '1 · ఊపిరి (CO2)'), 540, 300, pop(t, w_breath), 36, bd=BLUE, fg=(200, 220, 255))
    chip(im, T('2 · HEAT', '2 · ఒంటి వేడి'), 540, 400, pop(t, w_heat), 36, bd=RED, fg=(255, 190, 180))
    chip(im, T('3 · SMELL', '3 · ఒంటి వాసన'), 540, 500, pop(t, w_smell), 36, bd=AMBER, fg=AMBER)
    scent(im, MQ[0], MQ[1] + 170, t, ease((t - w_smell) / .3), 22, T('YOUR SMELL', 'మీ వాసన'), pop(t, w_smell + .2))
    label(im, T('DRAMATIZED', 'నాటకీయ దృశ్యం'))
# ================= C · thermal terrace: both breathe, both warm (N1 line 3) =================
def thermal(src):
    a = np.asarray(src); g = cv2.cvtColor(a, cv2.COLOR_RGB2GRAY).astype(np.float32)
    hsv = cv2.cvtColor(a, cv2.COLOR_RGB2HSV); skin = ((hsv[..., 0] < 22) & (hsv[..., 1] > 50) & (hsv[..., 1] < 190) & (hsv[..., 2] > 60)).astype(np.float32)
    body = np.zeros_like(g); cv2.ellipse(body, (260, 1050), (300, 620), 0, 0, 360, 1, -1); cv2.ellipse(body, (880, 1100), (260, 600), 0, 0, 360, 1, -1)
    heat = .22 * g / 255 + .45 * cv2.GaussianBlur(body, (0, 0), 40) + .45 * cv2.GaussianBlur(skin, (0, 0), 6)
    heat = cv2.GaussianBlur(heat, (0, 0), 3); heat = np.clip(heat / heat.max() * 255, 0, 255).astype(np.uint8)
    return Image.fromarray(cv2.cvtColor(cv2.applyColorMap(heat, cv2.COLORMAP_INFERNO), cv2.COLOR_BGR2RGB))
TH = thermal(TF); SM, FM = (240, 660), (860, 690); SARM = (380, 990)
def plume(im, x, y, t, t0, dirx):
    k = t - t0
    if k <= 0: return
    o = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(o)
    for i in range(7):
        u = ((k * .8 + i / 7) % 1); r = 14 + 60 * u; px = x + dirx * (30 + 170 * u); py = y - 30 * u + math.sin(u * 6 + i) * 10
        d.ellipse([px - r, py - r, px + r, py + r], fill=(200, 225, 255, int(120 * (1 - u) * min(1, k / .4))))
    im.alpha_composite(o.filter(ImageFilter.GaussianBlur(6)))
def scene_c(t):
    u = t - cut_c; ky = ease((t - w_whyyou + .2) / 1.0); z = lerp(1.04 + .02 * u, 1.55, ky)
    im, *_ = zoom_on(TH, SARM[0], SARM[1] - 200, z); im = im.convert('RGBA'); mp = zmap(SARM[0], SARM[1] - 200, z)
    for (x, y), dx in ((SM, 1), (FM, -1)): x, y = mp(x, y); plume(im, x, y, t, w_breathes, dx)
    for (x, y) in ((260, 860), (880, 900)):
        x, y = mp(x, y); chip(im, T('≈ 37°C', '37°C'), x, y, pop(t, w_warm), 34, bd=RED, fg=(255, 200, 190))
    x, y = mp(*SARM); scent(im, x, y, t, 1., 20, T('YOUR SMELL', 'మీ వాసన'), 1 - pop(t, w_breathes - .3, None))
    x2, y2 = mp(900, 1010); scent(im, x2, y2, t, ease((t - w_breathes) / .4) * (1 - ky * .6), 16)
    al, sc = stamp(t, w_whyyou)
    if al: chip(im, T('SO WHY YOU?', 'మరి మిమ్మల్నే ఎందుకు?'), 540, 330, al, 56, fg=AMBER, bd=AMBER, sc=sc)
    label(im, T('ILLUSTRATIVE THERMAL VIEW', 'థర్మల్ దృశ్యం · ఉదాహరణ')); return im
def mark_c(t):
    u = t - cut_c; ky = ease((t - w_whyyou + .2) / 1.0); z = lerp(1.04 + .02 * u, 1.55, ky); return zmap(SARM[0], SARM[1] - 200, z)(*SARM)
drawn('c', cut_c, cut_d + LD, scene_c)
# ================= D · the lab, 2022 (N2 line 1) =================
LN_, RN_ = (100, 930), (970, 910); BOXC = (540, 830)
def scene_d(t):
    u = t - cut_d; z = 1.0 + .035 * u
    im, *_ = zoom_on(LF, 540, 880, z); im = im.convert('RGBA'); mp = zmap(540, 880, z)
    chip(im, T('2022 · NEW YORK', '2022 · న్యూయార్క్'), 540, 330, pop(t, w_2022), 50)
    chip(im, T('ROCKEFELLER UNIVERSITY · VOSSHALL LAB', 'రాక్‌ఫెల్లర్ యూనివర్సిటీ · వాస్‌హాల్ ల్యాబ్'), 540, 430, pop(t, w_2022 + .5), 26, mono=not TE)
    x, y = mp(*RN_); scent(im, x, y - 40, t, ease((t - cut_d - .2) / .4), 18)
    label(im, T('RECREATION', 'పునఃసృష్టి')); return im
def mark_d(t): x, y = zmap(540, 880, 1.0 + .035 * (t - cut_d))(*RN_); return x, y - 40
drawn('d', cut_d, cut_e + LD, scene_d)
# ================= E · the sleeve: your smell soaks into nylon (N2 line 2) — drawn diagram =================
BGD = None
def bg_dark():
    global BGD
    if BGD is None:
        y, x = np.mgrid[0:H, 0:W]; r = np.sqrt(((x - 540) / 900) ** 2 + ((y - 900) / 1300) ** 2); v = np.clip(1 - r, 0, 1)
        a = np.stack([24 + 22 * v, 22 + 18 * v, 18 + 10 * v], -1).astype(np.uint8); BGD = Image.fromarray(a)
    return BGD
def scene_e(t):
    u = t - cut_e; im = bg_dark().copy().convert('RGBA'); d = ImageDraw.Draw(im)
    sw = 1 + .03 * u; cx, cy = 540, 980
    ax0, ax1, ay, ah = cx - 400 * sw, cx + 360 * sw, cy, 150 * sw                             # forearm, side view
    d.rounded_rectangle([ax0, ay - ah / 2, ax1, ay + ah / 2], int(ah / 2), fill=(196, 140, 104, 255))
    d.ellipse([ax1 - 40 * sw, ay - ah * .62, ax1 + 120 * sw, ay + ah * .62], fill=(186, 130, 96, 255))  # hand
    k = ease((t - w_nylon) / .6)                                                               # the sleeve slides on, at "nylon"
    if k > 0 and lerp(ax1, ax0 + 80 * sw, k) < ax1 - 30 * sw - 2 * int(ah * .6):
        s0 = lerp(ax1, ax0 + 80 * sw, k); sl = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ds = ImageDraw.Draw(sl)
        ds.rounded_rectangle([s0, ay - ah * .62, ax1 - 30 * sw, ay + ah * .62], int(ah * .6), fill=(236, 232, 222, 150), outline=(250, 248, 240, 230), width=4)
        for gx in range(int(s0), int(ax1 - 30 * sw), 14): ds.line([(gx, ay - ah * .6), (gx + 30, ay + ah * .6)], fill=(255, 255, 255, 60), width=2)
        im.alpha_composite(sl)
        chip(im, T('NYLON SLEEVE', 'నైలాన్ గుడ్డ'), (s0 + ax1) / 2, ay + ah + 40, pop(t, w_nylon + .3), 32)
    kc = ease((t - w_hours) / 2.2)                                                               # clock fills on "hours"
    if t > w_hours - .2:
        r = 120; ccx, ccy = 540, 520; d.ellipse([ccx - r, ccy - r, ccx + r, ccy + r], outline=CREAM + (255,), width=6)
        d.pieslice([ccx - r + 14, ccy - r + 14, ccx + r - 14, ccy + r - 14], -90, -90 + 360 * kc, fill=AMBER + (220,))
        a_ = -90 + 360 * kc; d.line([(ccx, ccy), (ccx + (r - 30) * math.cos(math.radians(a_)), ccy + (r - 30) * math.sin(math.radians(a_)))], fill=CREAM, width=8)
        chip(im, T('6 HOURS', '6 గంటలు'), 540, 700, pop(t, w_hours + .2), 40, fg=AMBER, bd=AMBER)
    # the subject: your smell moves from skin into the nylon
    for i, fx in enumerate((.25, .5, .75)):
        x = lerp(ax0 + 80 * sw, ax1 - 30 * sw, fx); scent(im, x, ay - ah * .7, t + i * .3, ease((t - w_skin2 + .3) / .5) if i else 1., 16,
                                                         (T('YOUR SMELL → NYLON', 'వాసన గుడ్డలోకి') if i == 1 else None), pop(t, w_skin2))
    chip(im, T('THEIR SMELL, TRAPPED', 'వాళ్ళ వాసన, గుడ్డలో'), 540, 1260, pop(t, w_skin2 + .5), 34, fg=AMBER, bd=AMBER)
    label(im, T('ILLUSTRATIVE', 'ఉదాహరణ')); return im
def mark_e(t): sw = 1 + .03 * (t - cut_e); return 540, 980 - 150 * sw * .7
drawn('e', cut_e, cut_f + LD, scene_e)
# ================= F · two sleeves, two ends (N2 line 3), then the clip: mosquitoes in =================
def lab_marks(im, t, mp, a=1.):
    x, y = mp(*LN_); chip(im, T('SLEEVE A', 'గుడ్డ A'), x + 60, y + 150, a * pop(t, w_ends - .1), 30, mono=not TE)
    scent(im, x, y - 40, t, a * ease((t - w_ends) / .3), 16)
    x, y = mp(*RN_); chip(im, T('SLEEVE B', 'గుడ్డ B'), x - 60, y + 150, a * pop(t, w_ends + .15), 30, mono=not TE)
    scent(im, x, y - 40, t, a, 16)
def scene_f(t):
    u = t - cut_f; z = 1.12 + .03 * u
    im, *_ = zoom_on(LF, 540, 880, z); im = im.convert('RGBA'); mp = zmap(540, 880, z); lab_marks(im, t, mp)
    label(im, T('RECREATION', 'పునఃసృష్టి')); return im
drawn('f', cut_f, cut_l, scene_f)
Lc = f'{PRIV}/L_clip.mp4'; LSP = footage('l', Lc, cut_l, cut_g + LD, 0, min(clipdur(Lc) - .1, (cut_g + LD - cut_l) * 1.1))
LK = M_['L_keys']
def LRt(t):   # the right chamber in the moving clip (measured keyframes, clip time)
    u = (t - cut_l) * LSP
    for (a0, x0, y0), (a1, x1, y1) in zip(LK, LK[1:]):
        if u <= a1: k = clamp((u - a0) / (a1 - a0)); return lerp(x0, x1, k), lerp(y0, y1, k)
    return LK[-1][1], LK[-1][2]
LR = M_['L_plate']
def over_l(im, t):
    dark = ease((t - w_nopeople + .1) / .2) * (1 - ease((t - w_fav + .3) / .4))
    if dark > 0: im.alpha_composite(Image.new('RGBA', (W, H), (0, 0, 0, int(150 * dark))))
    for i, (tt, txt) in enumerate(((w_nopeople, T('NO PEOPLE', 'మనుషులు లేరు')), (w_noblood, T('NO BLOOD', 'రక్తం లేదు')), (w_just, T('JUST THE SMELL', 'వాసన ఒక్కటే')))):
        al, sc = stamp(t, tt)
        if al: chip(im, txt, 540, 360 + i * 120, al * (1 - ease((t - w_fav + .1) / .3)), 48, fg=AMBER if i == 2 else CREAM, bd=AMBER if i == 2 else CREAM, sc=sc)
    x, y = LRt(t); u = (t - cut_l) * LSP; scent(im, x, y - 40 - 40 * ease(u / 8), t, 1., 18 + 10 * ease((u - 3) / 5))
    chip(im, T('THE FAVOURITE', 'ఫేవరెట్'), x, y + 260, pop(t, w_fav + .1), 38, fg=AMBER, bd=AMBER)
    label(im, T('RECREATION', 'పునఃసృష్టి'))
# ================= G · Subject 33: the ready 3D Data Chart style (N3 line 3) =================
SEG['g'] = (cut_g, cut_h + LD, f'{S}/g.mp4')
if not os.path.exists(SEG['g'][2]):
    spec = json.load(open(f'{BASE}/chart/{L}.json')); spec['title'] = ''; spec['start'] = .6; spec['stagger'] = .9                        # hero grows on "Subject 33", LAST last
    json.dump(spec, open(f'{S}/chart.json', 'w'), ensure_ascii=False)
    run(['python3', f'{REPO}/pipeline/styles/render_style.py', 'chart_3d', '--spec', f'{S}/chart.json', '--aspect', '9x16', '--video', SEG['g'][2] + '.raw.mp4', '--dur', f'{cut_h + LD - cut_g:.3f}'])
    run(['ffmpeg', '-v', 'error', '-y', '-i', SEG['g'][2] + '.raw.mp4', '-vf', f'scale=1080:1920,fps={FPS}', *ENC, SEG['g'][2]])
G_SPEC = json.load(open(f'{S}/chart.json'))
def over_g(im, t):
    chip(im, T('ATTRACTION SCORE · ROUND 1 · 8 PEOPLE', 'ఆకర్షణ స్కోరు · మొదటి రౌండ్ · 8 మంది'), 540, 190, pop(t, cut_g + .2), 30)
# ================= H · back on the terrace: "their skin" (N4 line 1), the arm grows into the microscope =================
def scene_h(t):
    k = ease((t - cut_h) / max(.6, cut_s + LD - cut_h)); z = math.exp(lerp(math.log(1.1), math.log(5.0), k ** 1.6))
    im, *_ = zoom_on(TF, SARM[0], SARM[1], z, lerp(SARM[0], 540, k), lerp(SARM[1], 960, k)); im = im.convert('RGBA')
    x, y = zmap(SARM[0], SARM[1], z, lerp(SARM[0], 540, k), lerp(SARM[1], 960, k))(*SARM)
    scent(im, x, y, t, 1., 20 * (1 + k), T('THEIR SKIN', 'చర్మంలో'), pop(t, cut_h + .6))
    label(im, T('DRAMATIZED', 'నాటకీయ దృశ్యం')); return im
def mark_h(t): return 540, 960
drawn('h', cut_h, cut_s + LD, scene_h)
# ================= I · S: oil → bacteria → acids → cheese (N4 line 2) =================
Sc = f'{PRIV}/S_clip.mp4'; SSP = footage('s', Sc, cut_s, cut_j + LD, 0, min(clipdur(Sc) - .1, (cut_j + LD - cut_s) * 1.1))
SO, SB, SP0 = M_['S_oil'], M_['S_bact'], M_['S_pore']
def spos(t, p):   # the clip pushes in toward the pore: follow a point of the first frame
    k = clamp((t - cut_s) * SSP / 8); c = (lerp(SP0[0], M_['S_pore_end'][0], k), lerp(SP0[1], M_['S_pore_end'][1], k)); z = lerp(1, M_['S_zoom_end'], k)
    return c[0] + (p[0] - SP0[0]) * z, c[1] + (p[1] - SP0[1]) * z
def chips_acids(im, t):
    q = 1 - ease((t - w_carb + .25) / .2)
    chip(im, T('→ ACIDS', 'యాసిడ్స్‌గా'), 540, 330, pop(t, w_acids) * q, 44, fg=AMBER, bd=AMBER)
    al, sc = stamp(t, w_cheese)
    if al: chip(im, T('SMELL ≈ CHEESE', 'వాసన చీజ్ లాగా'), 540, 450, al * q, 48, fg=AMBER, bd=AMBER, sc=sc)
def over_s(im, t):
    SO_ = spos(t, SO); SB_ = spos(t, SB); SP = spos(t, SP0)
    chip(im, T('SKIN OIL (SEBUM)', 'చర్మం నూనె (సీబమ్)'), SO_[0], SO_[1] + 120, pop(t, w_oil), 32, fg=AMBER, bd=AMBER)
    chip(im, T('BACTERIA EAT IT', 'బ్యాక్టీరియా తింటాయి'), SB_[0], SB_[1] - 130, pop(t, w_bact), 32, bd=GREEN, fg=(200, 255, 200))
    chips_acids(im, t)
    scent(im, SP[0], SP[1], t, ease((t - w_acids) / .4), 24)
    label(im, T('ILLUSTRATIVE · NOT TO SCALE', 'ఉదాహరణ · కొలతలు కాదు'))
# ================= J · carboxylic acids (N4 line 3): the plate keeps pushing, the marker grows =================
SPL = lastframe(Sc); SP = M_['S_pore_end']
def scene_j(t):
    u = t - cut_j; z = 1.0 + .06 * u
    im, *_ = zoom_on(SPL, SP[0], SP[1], z); im = im.convert('RGBA'); x, y = zmap(SP[0], SP[1], z)(*SP)
    scent(im, x, y, t, 1., 24 + 10 * ease((t - w_carb) / .6), None); chips_acids(im, t)
    al, sc = stamp(t, w_carb)
    if al: chip(im, T('CARBOXYLIC ACIDS', 'కార్బాక్సిలిక్ యాసిడ్స్'), 540, 330, al, 50, fg=AMBER, bd=AMBER, sc=sc)
    chip(im, T('FAVOURITES: FAR MORE', 'ఫేవరెట్లలో: చాలా ఎక్కువ'), 540, 450, pop(t, w_carb + .7), 36)
    label(im, T('ILLUSTRATIVE · NOT TO SCALE', 'ఉదాహరణ · కొలతలు కాదు')); return im
def mark_j(t): return zmap(SP[0], SP[1], 1.0 + .06 * (t - cut_j))(*SP)
drawn('j', cut_j, cut_k + LD, scene_j)
# ================= K · three years later, still the favourite (N4 line 4) =================
LPL = lastframe(Lc)
def scene_k(t):
    u = t - cut_k; z = 1.0 + .04 * u
    im, *_ = zoom_on(LPL, LR[0], LR[1], z); im = im.convert('RGBA'); mp = zmap(LR[0], LR[1], z)
    chip(im, T('IN THAT STUDY · 3 YEARS LATER', 'ఆ స్టడీలోనే · మూడేళ్ళ తర్వాత'), 540, 330, pop(t, w_3yrs), 36)
    x, y = mp(*LR); scent(im, x, y - 40, t, 1., 22)
    al, sc = stamp(t, w_still)
    if al: chip(im, T('STILL THE FAVOURITE', 'ఇప్పటికీ ఫేవరెట్'), x - 60, y + 170, al, 40, fg=AMBER, bd=AMBER, sc=sc)
    label(im, T('RECREATION', 'పునఃసృష్టి')); return im
def mark_k(t): x, y = zmap(LR[0], LR[1], 1.0 + .04 * (t - cut_k))(*LR); return x, y - 40
drawn('k', cut_k, cut_t2 + LD, scene_k)
# ================= T2 · the callback (F2, S2) and the closing over it =================
T2 = f'{PRIV}/T2_clip.mp4'; T2D = clipdur(T2); T2SP = clamp((T2D - .15) / (END - cut_t2), .9, 1.1)
T2END = r30(cut_t2 + (T2D - .15) / T2SP); SEG['t2'] = (cut_t2, min(END, T2END), f'{S}/t2.mp4')
if not os.path.exists(SEG['t2'][2]): gen(T2, 0, SEG['t2'][1] - cut_t2, SEG['t2'][2], T2SP)
TA2 = M_['T2_arm']
if T2END < END:   # any tail past the clip: its last frame keeps pushing in (no frozen hold)
    P2 = lastframe(T2)
    def scene_t2b(t): return zoom_on(P2, 540, 900, 1 + .03 * (t - T2END))[0]
    drawn('t2b', T2END, END, scene_t2b)
def over_t2(im, t):
    al, sc = stamp(t, wt('S2', T('cheese', 'చీజ్')))
    if al: chip(im, T('CHEESE.', 'చీజ్.'), 540, 380, al * (1 - ease((t - CL) / .3)), 64, fg=AMBER, bd=AMBER, sc=sc)
    scent(im, TA2[0], TA2[1], t, 1 - ease((t - cut_t2 - 1.0) / .4), 18)
    if t < CL: label(im, T('DRAMATIZED', 'నాటకీయ దృశ్యం'))
# ================= composite: Reveal Lens from the marker at each join =================
ORDER = ['o', 'a', 'a2', 'm0', 'c', 'd', 'e', 'f', 'l', 'g', 'h', 's', 'j', 'k', 't2'] + (['t2b'] if T2END < END else [])
LENS = {'m0': mark_a2, 'c': lambda t: (MQ[0], MQ[1] + 170), 'd': mark_c, 'e': mark_d, 'f': mark_e, 'g': lambda t: (LRt(t)[0], LRt(t)[1] - 80),
        'h': lambda t: (540, 700), 's': mark_h, 'a': lambda t: (0, 0), 'k': mark_j, 't2': mark_k}
LENS.pop('a', None)                                                           # o → a is a hard cut on the slap (match on the arm)
OVER = {'m0': over_m, 'l': over_l, 'g': over_g, 's': over_s, 't2': over_t2, 't2b': over_t2}
def chips_a(im, t):
    label(im, T('DRAMATIZED', 'నాటకీయ దృశ్యం'))
OVER['a'] = chips_a; OVER['o'] = lambda im, t: label(im, T('DRAMATIZED', 'నాటకీయ దృశ్యం'))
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
YY, XX = np.mgrid[0:H, 0:W].astype(np.float32)
def chart_fit(a):   # the chart sits higher so its labels clear the caption band (y≈1446)
    s = cv2.resize(a, (int(W * .86), int(H * .86)), interpolation=cv2.INTER_AREA); out = cv2.copyMakeBorder(s, 40, H - 40 - s.shape[0], (W - s.shape[1]) // 2, W - s.shape[1] - (W - s.shape[1]) // 2, cv2.BORDER_REPLICATE)
    return out
NF = round(END * FPS); CH = 450
def chunk(c0):
    out = f'{S}/c_{c0 // CH:03d}.mp4'
    if os.path.exists(out): return out
    RD = {}
    def fr(name, t):
        idx = int(round((t - SEG[name][0]) * FPS))
        if name not in RD: RD[name] = Reader(SEG[name][2], max(0, idx))
        a = RD[name].get(idx); return chart_fit(a) if name == 'g' else a
    wr = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', *ENC, out + '.tmp.mp4'], stdin=subprocess.PIPE)
    for fi in range(c0, min(NF, c0 + CH)):
        t = fi / FPS; n = active(t); i = ORDER.index(n); base = fr(n, t); t0 = SEG[n][0]
        if n in LENS and t < t0 + LD:
            old = fr(ORDER[i - 1], t); cx, cy = LENS[n](t0); lk = ease((t - t0) / LD)
            R = lerp(30, 2300, lk); dist = np.sqrt((XX - cx) ** 2 + (YY - cy) ** 2)
            m = np.clip((R - dist) / 40 + .5, 0, 1)[..., None]; ring = (np.exp(-((dist - R) / 14) ** 2) * (1 - lk * .6))[..., None]
            b = old * (1 - m) + base * m; base = (b * (1 - ring) + np.array(AMBER, np.float32) * ring).clip(0, 255).astype(np.uint8)
        im = Image.fromarray(base).convert('RGBA')
        if n in OVER: OVER[n](im, t)
        wr.stdin.write(im.convert('RGB').tobytes())
    wr.stdin.close(); assert wr.wait() == 0; os.replace(out + '.tmp.mp4', out); print('chunk', c0 // CH, flush=True); return out
if os.environ.get('STILLS'):   # STILLS="t1,t2,..." → frames to look at before the full composite
    for tt in [float(x) for x in os.environ['STILLS'].split(',')]:
        n = active(tt); idx = int(round((tt - SEG[n][0]) * FPS))
        a = Reader(SEG[n][2], idx).get(idx); a = chart_fit(a) if n == 'g' else a
        im = Image.fromarray(a).convert('RGBA')
        if n in OVER: OVER[n](im, tt)
        im.convert('RGB').save(f'{S}/still_{tt:06.2f}.jpg', quality=88)
    sys.exit(0)
outs = [chunk(c0) for c0 in range(0, NF, CH)]
open(f'{S}/chunks.txt', 'w').write(''.join(f"file '{o}'\n" for o in outs))
PIC = f'{OUT}/pic_{L}.mp4'; run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{S}/chunks.txt', '-c', 'copy', PIC]); print('pictures ok', flush=True)
# ================= sound (cue sheet: SD-01/03/06, MU-03) =================
N = int(END * SR) + SR; vox = np.zeros(N); amb = np.zeros(N)
def load(p):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout; return np.frombuffer(raw, np.float32).astype(float)
db = lambda x: 10 ** (x / 20); nrm = lambda y, pk=-1: y / (np.abs(y).max() + 1e-9) * db(pk)
def put(buf, y, t0, g=0, fi=.01, fo=.05):
    if t0 < 0: y = y[int(-t0 * SR):]; t0 = 0
    y = y * db(g); n = len(y); e = np.ones(n); a_, b_ = int(fi * SR), int(fo * SR)
    if a_: e[:a_] = np.linspace(0, 1, a_)
    if b_: e[-b_:] *= np.linspace(1, 0, b_)
    i = int(t0 * SR); j = min(N, i + n); buf[i:j] += (y * e)[:j - i]
def bed(y, a, z, g, fi=.4, fo=.5):
    if z > a: n = int((z - a) * SR); put(amb, np.tile(y, n // len(y) + 2)[:n], a, g, fi, fo)
CAT = json.load(open(f'{REPO}/sfx/catalog.json')); SFX = lambda k: nrm(load(f'{REPO}/sfx/{CAT[k]["file"]}'))
for k in ORDERV: put(vox, nrm(load(f'{BASE}/voice/{L}_{k}.mp3')), at[k], 0, .005, .03)
whine, slap, roof, lab, tick, knock, stampS, ticker = SFX('mosquito_whine'), SFX('skin_slap'), SFX('amb_rooftop_evening'), SFX('amb_lab'), SFX('tick'), SFX('sub_knock'), SFX('stamp'), SFX('ticker_run')
SLAP_T = OPEN + M_['T1_slap'] / SEG['a_sp']                                          # the slap in the footage, at film speed
wh = whine[:int((CAT['mosquito_whine']['hit_at'] + .1) * SR)]                   # the whine rises to its closest point …
put(amb, wh, SLAP_T - len(wh) / SR, -6, .3, .08); put(amb, slap, SLAP_T - CAT['skin_slap']['hit_at'], -2, .001, .1)   # … and the slap cuts it
bed(roof, 0, cut_d + .2, -22, .05, .6)                                           # terrace: T1, the plate, the thermal view
put(amb, knock, w_evid, -14)                                                     # NO GOOD EVIDENCE
for tt in (w_breath, w_heat, w_smell): put(amb, tick, tt, -16, .001, .02)        # the three cues
put(amb, knock, w_whyyou, -13)
bed(lab, cut_d, cut_g + LD, -26, .5, .5)                                         # the lab: room tone
put(amb, tick, w_2022, -16, .001, .02); put(amb, tick, w_hours, -17, .001, .02); put(amb, tick, w_ends, -18, .001, .02); put(amb, tick, w_ends + .15, -18, .001, .02)
for tt in (w_nopeople, w_noblood, w_just): put(amb, stampS, tt - .02, -11, .001, .05)   # the twist: three stamps in silence
put(amb, knock, w_fav, -13)
g0 = cut_g + G_SPEC['start']; bed(ticker, g0, g0 + 1.25 + 2 * G_SPEC['stagger'], -24, .05, .2); put(amb, knock, g0 + 1.1, -12)   # chart style: ticker, knock on the hero
put(amb, tick, w_oil, -17, .001, .02); put(amb, tick, w_bact, -17, .001, .02); put(amb, tick, w_acids, -16, .001, .02); put(amb, knock, w_cheese, -13)
put(amb, knock, w_carb, -14); put(amb, tick, w_3yrs, -16, .001, .02); put(amb, knock, w_still, -13)
bed(lab, cut_k, cut_t2 + .3, -28, .3, .4)
bed(roof, cut_t2, END, -22, .3, 1.5); put(amb, whine[int(.6 * SR):int(3.2 * SR)], cut_t2 + .2, -18, .4, .6)   # callback: the rooftop, a far whine
put(amb, knock, wt('S2', T('cheese', 'చీజ్')), -12)
mu = load(f'{REPO}/music/the_quiet_meridian.mp3'); tt = np.arange(N) / SR; MU_IN = at['N1'] - .2
music = np.zeros(N); n_ = min(N, len(mu) + int(MU_IN * SR)); music[int(MU_IN * SR):n_] = mu[:n_ - int(MU_IN * SR)]
gate = np.clip((tt - MU_IN) / 1.0, 0, 1)
gate *= 1 - np.clip((tt - (w_nopeople - .45)) / .35, 0, 1) * (1 - np.clip((tt - (w_fav - .2)) / 1.2, 0, 1))     # out for the twist, back on "favourite"
gate *= 1 - .45 * np.clip((tt - cut_t2) / .5, 0, 1) * (1 - np.clip((tt - (CL - .2)) / .8, 0, 1))                 # hushed for the callback dialogue, resolves on the closing
music *= gate * np.clip((END - tt) / 2.0, 0, 1)
CAPS = []
for g, k in enumerate(ORDERV):
    for w in WD[k]: CAPS.append({'w': w['w'], 's': w['s'], 'e': w['e'], 'g': g})
for p in ('yt', 'ig'):
    v = vox.copy(); put(v, nrm(load(f'/home/claude/bag/work/voice_cl_{L}_{p}.wav')), CL, 0, .005, .03)
    k_ = int(.25 * SR); env = np.convolve(np.abs(v), np.ones(k_) / k_, 'same'); mus = music * (.16 - .1 * np.clip(env / .04, 0, 1))
    sf.write(f'{OUT}/voice_{L}_{p}.wav', np.clip(v[:int(END * SR)], -1, 1), SR); sf.write(f'{OUT}/bed_{L}_{p}.wav', np.clip((v + amb + mus)[:int(END * SR)], -1, 1), SR)
json.dump(CAPS, open(f'{OUT}/caps_{L}.json', 'w'), ensure_ascii=False)
json.dump({'start': 0, 'dur': END, 'cues': []}, open(f'{OUT}/cues_{L}.json', 'w'))
json.dump({'cl': CL, 'end': END, 'cld': CLD, 'holds': [], 'cuts': {n: SEG[n][0] for n in ORDER}}, open(f'{OUT}/plan_{L}.json', 'w'))
print('done', L, round(END, 2), flush=True)
