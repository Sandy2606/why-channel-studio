"""UPI Short v3 — full hybrid edit per language. python3 compose3.py <lang> [--skip-render]
  clip A (scan, PIN, soundbox, invitation) → rewind to the PIN tap → slow push → Reveal Lens IN at the phone
  → 3D journey with the running timer → Reveal Lens OUT → clip B (soundbox callback, chai) → Lens IN on "But wait…"
  → 3D twist, ₹15/₹10 → ₹5 example, NPCI netting, RBI, scale → Lens OUT on "So the next time" → clip B to the end
  (closing line + CTA are added by finalize.py). Writes work/v3_full_<lang>.mp4, plan, caps, cues, bed/voice wavs."""
import sys, json, subprocess, os, numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFont
L = sys.argv[1]; SKIP = '--skip-render' in sys.argv
FPS, SR, LEAD = 30, 48000, .15
E = '/home/claude/why-channel-studio/pipeline/why_engine'; WK = '/home/claude/upi/work'; RW = '/home/claude/upi/raw'; S = f'/home/claude/upi/full/{L}'
os.makedirs(S, exist_ok=True)
b = json.loads(open(f'{E}/productions/upi/media/beats.js').read().split('=', 1)[1].rstrip(';\n'))[L]
r30 = lambda x: round(x * FPS) / FPS
ENC = ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', '-pix_fmt', 'yuv420p', '-r', str(FPS), '-an']
FILM = "scale=1097:1920:flags=lanczos,crop=1080:1920,setsar=1"
def run(a): subprocess.run(a, check=True)
def dur(p): return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p], capture_output=True, text=True).stdout)
cld = max(sf.info(f'/home/claude/bag/work/voice_cl_{L}_{p}.wav').duration for p in ('yt', 'ig'))
C0, R1, L2 = r30(b['come']), r30(b['timer'] - .1), r30(b['L2'])
JE = r30(b['box2'] - .35); J8 = r30(b['wait'] + .25); NX = r30(b['next'] - .05)
CL = round(b['L10e'] + .3, 3); END = r30(CL + cld + 1.0)
A_SRC_END = 14.6; PIN_SRC = 4.0; HOLD_SP = .3
plan = dict(C0=C0, R1=R1, L2=L2, JE=JE, J8=J8, NX=NX, cl=CL, end=END); json.dump(plan, open(f'{WK}/v3_plan_{L}.json', 'w'), indent=1); print(plan, flush=True)
# ---------- 3D windows ----------
WIN = {'journey': (L2, r30(JE + .5)), 'twist': (J8, r30(NX + .5))}
def render(name):
    a, z = WIN[name]; out = f'{S}/{name}.mp4'
    if SKIP and os.path.exists(out): return out
    env = dict(os.environ, RANGE=f'{a}:{z}')
    with open(f'{S}/{name}.log', 'w') as lg: subprocess.run(['node', 'render/render.js', 'productions/upi/science.html', 'sci', L, out, '30'], cwd=E, env=env, stdout=lg, stderr=lg, check=True)
    return out
if '--only-render' in sys.argv:
    for n in WIN: render(n); print('rendered', n, flush=True)
    sys.exit()
for n in WIN: render(n)
# ---------- film pieces ----------
def film(src, ss, dsrc, dout, out, extra='', rev=False):
    sp = dout / dsrc; vf = f'{FILM},' + ('reverse,' if rev else '') + f'setpts={sp:.5f}*(PTS-STARTPTS),fps={FPS}' + extra
    run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{ss:.3f}', '-t', f'{dsrc + (0 if rev else .3):.3f}', '-i', src, '-vf', vf, '-frames:v', str(round(dout * FPS)), *ENC, out])
def cut(src, ss, d, out):
    a = round(ss * FPS); n = round(d * FPS)
    run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-vf', f'trim=start_frame={a}:end_frame={a + n},setpts=PTS-STARTPTS', '-frames:v', str(n), *ENC, out])
    got = int(subprocess.run(['ffprobe', '-v', 'error', '-count_frames', '-select_streams', 'v', '-show_entries', 'stream=nb_read_frames', '-of', 'csv=p=0', out], capture_output=True, text=True).stdout)
    if got < n:   # source ran short: hold its last frame
        run(['ffmpeg', '-v', 'error', '-y', '-i', out, '-vf', f'tpad=stop_mode=clone:stop={n - got}', '-frames:v', str(n), *ENC, out + '.p.mp4']); os.replace(out + '.p.mp4', out)
def frames(src, n):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', src, '-frames:v', str(n), '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, 1920, 1080, 3)
def writer(out):
    return subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1080x1920', '-r', str(FPS), '-i', '-', *ENC, out], stdin=subprocess.PIPE)
def lens(film_src, sci_src, out, n=15, cx=540, cy=900, closing=False):
    """WHY? Reveal Lens: opening = 3D grows inside an amber ring; closing = 3D shrinks back to the film."""
    A, Bf = frames(film_src, n), frames(sci_src, n); yy, xx = np.mgrid[0:1920, 0:1080]; d = np.hypot(xx - cx, yy - cy); p = writer(out)
    for i in range(n):
        k = (i + 1) / n; k = k * k * (3 - 2 * k); k = 1 - k if closing else k; Rr = 30 + k * 2250
        m = np.clip((Rr - d) / 3, 0, 1)[..., None]; im = Image.fromarray((A[i] * (1 - m) + Bf[i] * m).astype(np.uint8)); dr = ImageDraw.Draw(im); w = int(14 * (1 - k) + 4)
        if 30 < Rr < 2300: dr.ellipse([cx - Rr, cy - Rr, cx + Rr, cy + Rr], outline=(255, 178, 36), width=w)
        p.stdin.write(im.tobytes())
    p.stdin.close(); assert p.wait() == 0
A_, B_ = f'{RW}/clipA.mp4', f'{RW}/clipB.mp4'
P = []
film(A_, 0, A_SRC_END, C0, f'{S}/p0.mp4'); P.append('p0')                                              # scan, PIN, soundbox, invitation
film(A_, PIN_SRC, A_SRC_END - PIN_SRC, R1 - C0, f'{S}/p1.mp4', rev=True); P.append('p1')             # rewind to the PIN tap
hold = L2 - R1
film(A_, PIN_SRC, hold * HOLD_SP, hold, f'{S}/p2.mp4', extra=",scale=iw*1.06:ih*1.06,crop=1080:1920"); P.append('p2')
film(A_, PIN_SRC + hold * HOLD_SP, .5 * HOLD_SP, .5, f'{S}/lensA.mp4', extra=",scale=iw*1.06:ih*1.06,crop=1080:1920")
lens(f'{S}/lensA.mp4', f'{S}/journey.mp4', f'{S}/p3.mp4', cx=824, cy=1120); P.append('p3')
cut(f'{S}/journey.mp4', .5, JE - L2 - .5, f'{S}/p4.mp4'); P.append('p4')
B1_SRC = 7.0; B1 = J8 - JE
film(B_, 0, B1_SRC * (B1 + .5) / B1, B1 + .5, f'{S}/b1.mp4')                                                                 # callback: speaker, chai handed
cut(f'{S}/journey.mp4', JE - L2, .5, f'{S}/sciOut.mp4'); lens(f'{S}/b1.mp4', f'{S}/sciOut.mp4', f'{S}/p5.mp4', cx=1000, cy=1300, closing=True); P.append('p5')
cut(f'{S}/b1.mp4', .5, B1 - .5, f'{S}/p6.mp4'); P.append('p6')
cut(f'{S}/b1.mp4', B1, .5, f'{S}/b1tail.mp4'); lens(f'{S}/b1tail.mp4', f'{S}/twist.mp4', f'{S}/p7.mp4', cx=540, cy=900); P.append('p7')
cut(f'{S}/twist.mp4', .5, NX - J8 - .5, f'{S}/p8.mp4'); P.append('p8')
ED = END - NX; e1 = min(ED * .55, 5.5)
film(B_, B1_SRC * (B1 + .5) / B1, 5.0, e1, f'{S}/b2.mp4')                                                               # sip, phone away
cut(f'{S}/twist.mp4', NX - J8, .5, f'{S}/sciOut2.mp4'); lens(f'{S}/b2.mp4', f'{S}/sciOut2.mp4', f'{S}/p9.mp4', closing=True); P.append('p9')
cut(f'{S}/b2.mp4', .5, e1 - .5, f'{S}/p10.mp4'); P.append('p10')
film(B_, B1_SRC * (B1 + .5) / B1 + 5.0, min(3.0, 14.9 - B1_SRC * (B1 + .5) / B1 - 5.0), ED - e1, f'{S}/p11.mp4'); P.append('p11')                                 # walks away; the stall stays
open(f'{S}/list.txt', 'w').write(''.join(f"file '{S}/{p}.mp4'\n" for p in P))
run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{S}/list.txt', '-c', 'copy', f'{S}/cat.mp4'])
print('cat', dur(f'{S}/cat.mp4'), 'planned', END, flush=True)
# ---------- footage overlays: timer card, rewind tag, account chips, green tick ----------
FD = '/home/claude/bag/work/fonts/'; TEF = FD + 'WhyTeluguBlack.ttf'
fm = ImageFont.truetype(FD + 'SpaceMono-Bold.ttf', 58); fl = ImageFont.truetype(FD + 'ArchivoBlack-Regular.ttf', 20) if L == 'en' else ImageFont.truetype(TEF, 24)
fc = ImageFont.truetype(FD + 'ArchivoBlack-Regular.ttf', 34) if L == 'en' else ImageFont.truetype(TEF, 38)
TX = {'en': dict(lab='ILLUSTRATIVE · SLOWED DOWN', rw='◀◀  REWIND', deb="RAVI'S ACCOUNT  −₹15 ✓", cre="SELLER'S ACCOUNT  +₹15 ✓"),
      'te': dict(lab='ఉదాహరణ · నెమ్మదిగా', rw='◀◀  వెనక్కి', deb='రవి అకౌంట్  −₹15 ✓', cre='చాయ్‌వాలా అకౌంట్  +₹15 ✓')}[L]
sm = lambda x: 0 if x <= 0 else 1 if x >= 1 else x * x * (3 - 2 * x)
def card(d, cx, y, text, font, al, col=(244, 241, 234), edge=(255, 178, 36)):
    w = d.textlength(text, font=font) + 64; x0 = max(48, min(1080 - 48 - w, cx - w / 2))
    d.rounded_rectangle([x0, y, x0 + w, y + 76], 26, fill=(10, 11, 13, int(225 * al)), outline=edge + (int(110 * al),), width=3)
    d.text((x0 + w / 2, y + 38), text, font=font, fill=col + (int(255 * al),), anchor='mm')
def timer(d, v, al):
    txt = f'    {v:.2f} s'; tw = max(d.textlength(txt, font=fm), d.textlength(TX['lab'], font=fl)) + 60; x1 = 1080 - 60; x0 = x1 - tw; y0 = 210
    d.rounded_rectangle([x0, y0, x1, y0 + 118], 28, fill=(10, 11, 13, int(230 * al)), outline=(255, 178, 36, int(90 * al)), width=3)
    ca = (244, 241, 234, int(255 * al)); d.text(((x0 + x1) / 2, y0 + 50), txt, font=fm, fill=ca, anchor='mm')
    ix, iy = (x0 + x1) / 2 - d.textlength(txt, font=fm) / 2 + 26, y0 + 52
    d.ellipse([ix - 17, iy - 17, ix + 17, iy + 17], outline=ca, width=5); d.line([ix, iy, ix, iy - 10], fill=ca, width=4); d.rectangle([ix - 5, iy - 27, ix + 5, iy - 21], fill=ca)
    d.text(((x0 + x1) / 2, y0 + 96), TX['lab'], font=fl, fill=(143, 195, 255, int(255 * al)), anchor='mm')
def overlay_at(t):
    ov = None
    def D():
        nonlocal ov
        if ov is None: ov = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0))
        return ImageDraw.Draw(ov)
    if C0 <= t < R1: card(D(), 540, 170, TX['rw'], fc, min(1, (t - C0) / .15) * (1 - sm((t - R1 + .2) / .2)))
    if R1 <= t < L2 + .5: timer(D(), 0.0, min(1, (t - R1) / .15))
    if JE <= t < b['box2'] + 2.4: timer(D(), 2.0, 1 - sm((t - b['box2'] - 2.0) / .4))
    if b['paid'] - .1 <= t < J8: card(D(), 540, 1000, TX['deb'], fc, min(1, (t - b['paid'] + .1) / .2), edge=(255, 138, 106))
    if b['money2'] - .1 <= t < J8: card(D(), 540, 1100, TX['cre'], fc, min(1, (t - b['money2'] + .1) / .2), edge=(124, 227, 139))
    if b['tick'] - .1 <= t < b['tick'] + 1.8:
        d = D(); k = min(1, (t - b['tick'] + .1) / .25); al = k * (1 - sm((t - b['tick'] - 1.4) / .4)); r = 70 + 20 * (1 - k)
        d.ellipse([540 - r, 640 - r, 540 + r, 640 + r], fill=(33, 196, 93, int(255 * al))); d.line([(505, 642), (532, 670), (580, 612)], fill=(255, 255, 255, int(255 * al)), width=16, joint='curve')
    return ov
rd = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', f'{S}/cat.mp4', '-frames:v', str(round(END * FPS)), '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
pw = writer(f'{WK}/v3_full_{L}.part.mp4'); FR = 1080 * 1920 * 3
for i in range(round(END * FPS)):
    buf = rd.stdout.read(FR)
    if len(buf) < FR: break
    t = i / FPS; ov = overlay_at(t)
    if ov is not None: im = Image.frombytes('RGB', (1080, 1920), buf).convert('RGBA'); im.alpha_composite(ov); buf = im.convert('RGB').tobytes()
    pw.stdin.write(buf)
pw.stdin.close(); rd.wait(); assert pw.wait() == 0
os.replace(f'{WK}/v3_full_{L}.part.mp4', f'{WK}/v3_full_{L}.mp4'); print('video', dur(f'{WK}/v3_full_{L}.mp4'), 'planned', END, flush=True)
# ---------- captions (soundbox lines in quotes) ----------
W = json.load(open(f'{WK}/words3.json'))[L]; caps = []
for li, ln in enumerate(W):
    ws = ln['words']
    for k, w in enumerate(ws):
        txt = w[0]
        if ln['line'].startswith('box'): txt = ('"' if k == 0 else '') + txt.rstrip('.') + ('"' if k == len(ws) - 1 else '')
        caps.append({'w': txt, 's': w[1], 'e': w[2], 'g': li})
json.dump(caps, open(f'{WK}/v3_caps_{L}.json', 'w'), ensure_ascii=False)
# ---------- sound: library SFX, meaningful moments only ----------
cues = [dict(sfx='amb_bazaar', at=0, gain=.34, dur=L2 + .6, fadeIn=.4, fadeOut=.6),
        dict(sfx='tag_scan_beep', at=1.25, gain=.12), *[dict(sfx='key_press', at=round(2.4 + i * .42, 2), gain=.22) for i in range(4)],
        dict(sfx='ticker_run', at=C0 + .05, gain=.1, dur=R1 - C0, fadeOut=.2),
        dict(sfx='mouse_click', at=b['encrypted'] + .1, gain=.25), dict(sfx='machine_hum', at=b['switch'], gain=.1, dur=b['asks'] - b['switch'], fadeIn=.6, fadeOut=.6),
        dict(sfx='tag_scan_beep', at=b['upiid'] + .1, gain=.1), dict(sfx='tick', at=b['pinok'] + .2, gain=.25), dict(sfx='tick', at=b['money'] + .2, gain=.25),
        dict(sfx='coins_clink', at=b['takes'] + .2, gain=.14), dict(sfx='coins_clink', at=b['adds'] + .2, gain=.14),
        dict(sfx='amb_bazaar', at=JE, gain=.34, dur=J8 - JE + .5, fadeIn=.3, fadeOut=.5),
        dict(sfx='sub_knock', at=b['wait'] + .05, gain=.45), dict(sfx='paper_slide', at=b['owes'] - .1, gain=.3),
        dict(sfx='tick', at=b['n15'] + .05, gain=.2), dict(sfx='tick', at=b['n10'] + .05, gain=.2), dict(sfx='stamp', at=b['n5'] + .05, gain=.35),
        dict(sfx='ticker_run', at=b['several'] + .2, gain=.09, dur=2.2, fadeOut=.4), dict(sfx='sub_knock', at=b['total'] + .05, gain=.4), dict(sfx='vault_open', at=b['rbi'] + .1, gain=.22),
        dict(sfx='amb_bazaar', at=NX, gain=.34, dur=END - NX, fadeIn=.4, fadeOut=1.2)]
t = R1 + .05                                                       # the timer's soft ticking, from the invitation to just before the callback
while t < JE - .6: cues.append(dict(sfx='tick', at=round(t, 3), gain=.12 if t < L2 + 2 else .045)); t += .5
json.dump({'start': 0, 'dur': END, 'cues': cues}, open(f'{WK}/v3_cues_{L}.json', 'w'))
# ---------- bed: voice (+lead) + closing line + ducked music with silences around the soundbox ----------
def load(p):
    return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).copy()
n = int(END * SR); v = load(f'{WK}/voice3_{L}.wav'); mu = load('/home/claude/why-channel-studio/music/where_the_river_bends.mp3')
while len(mu) < n: mu = np.concatenate([mu, mu])
mu = mu[:n]; tt = np.arange(n) / SR
def bump(a, z, f=.4): return np.clip((tt - (a - f)) / f, 0, 1) * np.clip(((z + f) - tt) / f, 0, 1)
dip = 1 - .85 * np.maximum.reduce([bump(b['box1'] - .5, b['Ebox1'] + .3), bump(b['box2'] - .5, b['Ebox2'] + .3), .6 * bump(b['wait'], b['wait'] + 1.0)])
for plat in ('yt', 'ig'):
    clv = load(f'/home/claude/bag/work/voice_cl_{L}_{plat}.wav'); voice = np.zeros((n, 2), np.float32)
    a = int(LEAD * SR); m = min(len(v), n - a); voice[a:a + m] = v[:m]; c0 = int(CL * SR); m = min(len(clv), n - c0); voice[c0:c0 + m] += clv[:m]
    k = int(.25 * SR); env = np.convolve(np.abs(voice).mean(1), np.ones(k) / k, 'same'); g = .2 - .13 * np.clip(env / .04, 0, 1)
    fade = np.ones(n); fi, fo = int(.6 * SR), int(1.5 * SR); fade[:fi] = np.linspace(0, 1, fi); fade[-fo:] = np.linspace(1, 0, fo)
    sf.write(f'{WK}/v3_bed_{L}_{plat}.wav', np.clip(voice + mu * (g * fade * dip)[:, None], -1, 1), SR); sf.write(f'{WK}/v3_voice_{L}_{plat}.wav', voice, SR)
print('DONE', L, flush=True)
