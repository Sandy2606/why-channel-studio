"""Elevator Short — full hybrid edit per language. python3 compose_full.py <lang> [--skip-render]
Timeline (all cut points on 1/30 s):
  clip A (Ravi presses 7) → 3D speed hook → clip A (doors, ride) → Reveal Lens IN → 3D shaft (lines 2–8)
  → Reveal Lens OUT → clip B (Ravi steps out, colleagues step in) + re-levelling gauge inset (line 9)
  → 3D montage "counting · checking · correcting" (labelled replay) → clip A button press (callback)
  → 3D recap to the end (closing line + CTA are added by finalize.py)
Writes work/full_<lang>.mp4, work/plan_<lang>.json, work/caps_<lang>.json, work/cues_<lang>.json, work/bedF/voiceF wavs."""
import sys, json, subprocess, os, numpy as np, soundfile as sf
from PIL import Image, ImageDraw
L = sys.argv[1]; SKIP = '--skip-render' in sys.argv
FPS, SR, LEAD = 30, 48000, .15
E = '/home/claude/why-channel-studio/pipeline/why_engine'; WK = '/home/claude/el/work'; RW = '/home/claude/el/raw'; S = f'/home/claude/el/full/{L}'
os.makedirs(S, exist_ok=True)
b = json.loads(open(f'{E}/productions/elevator/media/beats.js').read().split('=', 1)[1].rstrip(';\n'))[L]
r30 = lambda x: round(x * FPS) / FPS
ENC = ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', '-pix_fmt', 'yuv420p', '-r', str(FPS), '-an']
FILM = "scale=1097:1920:flags=lanczos,crop=1080:1920,setsar=1"
def run(a): subprocess.run(a, check=True)
def dur(p): return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p], capture_output=True, text=True).stdout)
cld = max(sf.info(f'/home/claude/bag/work/voice_cl_{L}_{p}.wav').duration for p in ('yt', 'ig'))
T0, Y, S0, S8 = r30(b['china'] - .15), r30(b['yet']), r30(b['L2']), r30(b['L8e'])
M0, M1, REC = r30(b['counting'] - .1), r30(b['button'] - .1), r30(b['calc'] - .1)
CL = round(b['L10e'] + .3, 3); END = r30(CL + cld + 1.0)
RB1 = 1.6 if (M0 - b['L8e']) < 10 else 1.0; B1 = r30(S8 + 4 / RB1)                     # clip B: Ravi steps out (0–4 s)
clipB_end = 4 + (M0 - B1)                                                                   # then 1× until the montage
RV0, RV1 = r30(max(b['L9'] - .2, b['L8e'] + .6)), r30(b['L9e'] + .3)
plan = dict(T0=T0, Y=Y, S0=S0, S8=S8, M0=M0, M1=M1, REC=REC, cl=CL, end=END, RB1=RB1, B1=B1, clipB_end=clipB_end, RV0=RV0, RV1=RV1)
json.dump(plan, open(f'{WK}/plan_{L}.json', 'w'), indent=1); print(plan)
# ---------- 3D windows ----------
WIN = {'tower': (T0, Y), 'shaft': (S0, S8 + .5), 'tail': (S8, r30(S8 + .5)), 'relevel': (RV0, RV1), 'montage': (M0, M1), 'recap': (REC, END)}
def render(name):
    a, z = WIN[name]; out = f'{S}/{name}.mp4'
    if SKIP and os.path.exists(out): return out
    env = dict(os.environ, RANGE=f'{a}:{z}')
    with open(f'{S}/{name}.log', 'w') as lg: subprocess.run(['node', 'render/render.js', 'productions/elevator/science.html', 'sci', L, out, '30'], cwd=E, env=env, stdout=lg, stderr=lg, check=True)
    return out
for n in WIN: render(n); print('rendered', n, flush=True)
# ---------- film pieces ----------
def film(src, ss, dsrc, dout, out):
    sp = dout / dsrc
    run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{ss:.3f}', '-t', f'{dsrc + .3:.3f}', '-i', src, '-vf', f'{FILM},setpts={sp:.5f}*(PTS-STARTPTS),fps={FPS}', '-frames:v', str(round(dout * FPS)), *ENC, out])
def cut(src, ss, d, out): run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{ss:.4f}', '-i', src, '-frames:v', str(round(d * FPS)), *ENC, out])
def frames(src, n):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', src, '-frames:v', str(n), '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, 1920, 1080, 3)
def lens(film_src, sci_src, out, n=15, cx=560, cy=820, closing=False):
    """WHY? Reveal Lens: amber-ringed circle; opening = 3D grows inside it, closing = 3D shrinks back to the film."""
    A, Bf = frames(film_src, n), frames(sci_src, n); yy, xx = np.mgrid[0:1920, 0:1080]; d = np.hypot(xx - cx, yy - cy); outs = []
    for i in range(n):
        k = (i + 1) / n; k = k * k * (3 - 2 * k); k = 1 - k if closing else k; Rr = 30 + k * 2250
        m = np.clip((Rr - d) / 3, 0, 1)[..., None]; im = Image.fromarray((A[i] * (1 - m) + Bf[i] * m).astype(np.uint8)); dr = ImageDraw.Draw(im); w = int(14 * (1 - k) + 4)
        if 30 < Rr < 2300: dr.ellipse([cx - Rr, cy - Rr, cx + Rr, cy + Rr], outline=(255, 178, 36), width=w)
        outs.append(np.array(im))
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1080x1920', '-r', str(FPS), '-i', '-', *ENC, out], stdin=subprocess.PIPE)
    p.stdin.write(np.stack(outs).tobytes()); p.stdin.close(); assert p.wait() == 0
A_, B_ = f'{RW}/clipA.mp4', f'{RW}/clipB.mp4'
P = []
film(A_, 0, T0, T0, f'{S}/p0.mp4'); P.append('p0')
cut(f'{S}/tower.mp4', 0, Y - T0, f'{S}/p1.mp4'); P.append('p1')
rd = (8.2 - 2.4) / (S0 - Y); film(A_, 2.4, 8.2 - 2.4, S0 - Y, f'{S}/p2.mp4'); P.append('p2')
film(A_, 8.2, .5 * rd, .5, f'{S}/lensA.mp4'); lens(f'{S}/lensA.mp4', f'{S}/shaft.mp4', f'{S}/p3.mp4'); P.append('p3')
cut(f'{S}/shaft.mp4', .5, S8 - S0 - .5, f'{S}/p4.mp4'); P.append('p4')
film(B_, 0, 4, B1 - S8, f'{S}/b1.mp4')                                                       # Ravi steps out
cut(f'{S}/tail.mp4', 0, .5, f'{S}/sciOut.mp4'); lens(f'{S}/b1.mp4', f'{S}/sciOut.mp4', f'{S}/p5.mp4', closing=True); P.append('p5')
cut(f'{S}/b1.mp4', .5, B1 - S8 - .5, f'{S}/p6.mp4'); P.append('p6')
film(B_, 4, M0 - B1, M0 - B1, f'{S}/p7.mp4'); P.append('p7')                                 # colleagues step in, 1×
cut(f'{S}/montage.mp4', 0, M1 - M0, f'{S}/p8.mp4'); P.append('p8')
film(A_, 0, REC - M1, REC - M1, f'{S}/p9.mp4'); P.append('p9')                               # "just a button" callback
cut(f'{S}/recap.mp4', 0, END - REC, f'{S}/p10.mp4'); P.append('p10')
open(f'{S}/list.txt', 'w').write(''.join(f"file '{S}/{p}.mp4'\n" for p in P))
run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{S}/list.txt', '-c', 'copy', f'{S}/cat.mp4'])
# re-levelling gauge inset over clip B (crop the gauge card from the relevel window, rounded mask)
mk = Image.new('L', (960, 330), 0); ImageDraw.Draw(mk).rounded_rectangle([0, 0, 959, 329], 36, fill=255); mk.save(f'{S}/mask.png')
fx = f"[1:v]crop=960:330:60:640,format=rgba[g];[2:v]format=gray[m];[g][m]alphamerge,scale=912:314,fade=t=in:st=0.25:d=0.25:alpha=1,fade=t=out:st={RV1 - RV0 - .45:.2f}:d=0.25:alpha=1,setpts=PTS-STARTPTS+{RV0}/TB[ov];[0:v][ov]overlay=84:170:eof_action=pass[v]"
run(['ffmpeg', '-v', 'error', '-y', '-i', f'{S}/cat.mp4', '-i', f'{S}/relevel.mp4', '-loop', '1', '-i', f'{S}/mask.png', '-filter_complex', fx, '-map', '[v]', '-frames:v', str(round(END * FPS)), *ENC, f'{WK}/full_{L}.part.mp4'])
os.replace(f'{WK}/full_{L}.part.mp4', f'{WK}/full_{L}.mp4'); print('video', dur(f'{WK}/full_{L}.mp4'), 'planned', END)
# ---------- captions ----------
W = json.load(open(f'{WK}/words.json'))[L]
json.dump([{'w': w[0], 's': w[1], 'e': w[2], 'g': li} for li, ln in enumerate(W) for w in ln['words']], open(f'{WK}/caps_{L}.json', 'w'), ensure_ascii=False)
# ---------- sound: SFX cues (library only, no whooshes) ----------
STOP = b['brake'] - .15; DIP = S8 + 4 / RB1 + .6
cues = [dict(sfx='ui_click', at=b['press'] + .05, gain=.35), dict(sfx='riser', at=b['speed'] - 2.5, gain=.16), dict(sfx='sub_knock', at=b['speed'] + .03, gain=.6),
        dict(sfx='sub_knock', at=b['cm'] + .03, gain=.45), dict(sfx='sparkle_soft', at=S0 + .05, gain=.08),
        dict(sfx='machine_hum', at=S0, gain=.13, dur=S8 - S0, fadeIn=.5, fadeOut=.6), dict(sfx='ui_click', at=max(b['request'], b['computer']) + .3, gain=.25),
        dict(sfx='sub_knock', at=b['correct'] + .02, gain=.4), dict(sfx='ui_pop', at=b['correct'] + .1, gain=.18), dict(sfx='ui_click', at=b['down'] + .05, gain=.25),
        dict(sfx='sub_knock', at=b['brake'] + .02, gain=.6), dict(sfx='ui_pop', at=STOP + .1, gain=.2), dict(sfx='ui_bell', at=S8 - 1.0, gain=.1),
        dict(sfx='ui_pop', at=DIP + 2.1, gain=.16), dict(sfx='ui_click', at=M1 + .6, gain=.3), dict(sfx='sparkle_soft', at=REC + .1, gain=.07)]
cues += [dict(sfx='tick', at=round(b['encoder'] + i * .25, 3), gain=.2) for i in range(int((b['turns'] - b['encoder']) / .25))]
cues += [dict(sfx='tick', at=round(M0 + i * .22, 3), gain=.18) for i in range(int((M1 - M0) / 3 / .22))]
json.dump({'start': 0, 'dur': END, 'cues': cues}, open(f'{WK}/cues_{L}.json', 'w'))
# ---------- bed: voice (+0.15 lead) + closing line + ducked library music ----------
def load(p):
    return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).copy()
n = int(END * SR); v = load(f'{WK}/voice_{L}.wav'); mu = load('/home/claude/why-channel-studio/music/beneath_the_rising_current.mp3')[int(18 * SR):]
while len(mu) < n: mu = np.concatenate([mu, mu])
mu = mu[:n]
for plat in ('yt', 'ig'):
    clv = load(f'/home/claude/bag/work/voice_cl_{L}_{plat}.wav'); voice = np.zeros((n, 2), np.float32)
    a = int(LEAD * SR); m = min(len(v), n - a); voice[a:a + m] = v[:m]; c0 = int(CL * SR); m = min(len(clv), n - c0); voice[c0:c0 + m] += clv[:m]
    k = int(.25 * SR); env = np.convolve(np.abs(voice).mean(1), np.ones(k) / k, 'same'); g = .2 - .13 * np.clip(env / .04, 0, 1)
    fade = np.ones(n); fi, fo = int(.6 * SR), int(1.5 * SR); fade[:fi] = np.linspace(0, 1, fi); fade[-fo:] = np.linspace(1, 0, fo)
    sf.write(f'{WK}/bedF_{L}_{plat}.wav', np.clip(voice + mu * (g * fade)[:, None], -1, 1), SR); sf.write(f'{WK}/voiceF_{L}_{plat}.wav', voice, SR)
print('DONE', L)
