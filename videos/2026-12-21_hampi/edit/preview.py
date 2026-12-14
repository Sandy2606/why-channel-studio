"""Hampi Short · WF-02 opening preview (beats 1-4 start), one language per run.
python3 preview.py <work_dir> en|te <out.mp4>
Picture: world shot s1 (gem trays -> crane up to the gopuram) | hard cut on the end of line 1 to the real photo P1 (slow push,
HAMPI · TODAY) | question card on beat 3 | rewind flash on "Let's go back" | world shot s4 (aerial over the boulder hills, landing
in the 1520 bazaar), with RECONSTRUCTION on every world frame and the beat-4 chips.
Sound: the edited voice, 1520 bazaar -> dead cut to wind on the photo, distant bell, rewind woosh, aerial wind -> bazaar + ox carts,
the score entering softly on the question. Captions: the WHY? ASS style (finalize.write_ass). Loudness -14 LUFS."""
import json, os, subprocess, sys
import numpy as np, cv2, cairo
REPO = '/home/claude/why-channel-studio'
sys.path.insert(0, REPO + '/pipeline/why_engine/render'); import finalize
WD, L, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
W, H, FPS, SR = 1080, 1920, 30, 48000
FONTS = REPO + '/pipeline/why_engine/engine/fonts'
words = json.load(open(f'{WD}/timeline_words_{L}.json'))
def wt(i): return words[i]['s'], words[i]['e']
# ---- timing, synced to each language's own narration ----
if L == 'en':
    CUT1 = 2.95                                   # end of "...on these streets."
    Q = words[[i for i, w in enumerate(words) if w['g'] == 2][0]]['s']          # "So what happened..."
    BACK = [w['s'] for w in words if w['w'].startswith("Let's")][0]
    S4 = 8.2; END = 18.25; LAND = 6.0
    Y1520 = [w['s'] for w in words if w['w'] == 'Fifteen'][0]
    KING = [w['s'] for w in words if w['w'].startswith('Krishnadevaraya')][0]
    QUOTE = [w['s'] for w in words if w['w'] == 'Portuguese'][0] - .1
else:
    CUT1 = 2.4
    Q = words[[i for i, w in enumerate(words) if w['g'] == 2][0]]['s']
    BACK = words[[i for i, w in enumerate(words) if w['g'] == 3][0]]['s']
    S4 = 7.7; END = 16.95; LAND = 5.3
    Y1520 = [w['s'] for w in words if w['w'] == 'పదిహేను'][0]
    KING = [w['s'] for w in words if w['w'] == 'రాజు'][0]
    AMUKTA = [w['s'] for w in words if w['w'].startswith('తెలుగులో')][0]
    QUOTE = None
N = int(round(END * FPS))
# ---- assets ----
class Clip:                                       # sequential reader (frames are asked for in order), keeps memory low
    def __init__(self, p): self.cap = cv2.VideoCapture(p); self.i = -1; self.f = None; self.n = int(self.cap.get(cv2.CAP_PROP_FRAME_COUNT))
    def __len__(self): return self.n
    def __getitem__(self, k):
        k = min(k, self.n - 1)
        while self.i < k:
            ok, f = self.cap.read()
            if not ok: break
            self.f = f; self.i += 1
        return self.f
s1 = Clip(f'{WD}/render/s1_{L}.mp4'); s4 = Clip(f'{WD}/render/s4_{L}.mp4')
photo = cv2.imread(f'{WD}/assets/unsplash_tJzOzX9qkQY.jpg')            # 3239 x 2159
GX, GY = 2240, 760                                                         # gopuram centre in the photo
def photo_frame(t):                                                       # slow push toward the gopuram
    u = min(1, max(0, (t - CUT1) / max(.1, BACK - CUT1)))
    z = 1.0 + .10 * (u * .6 + .4 * u * u)
    ch = 2159 / z; cw = ch * W / H
    cx = min(max(GX - 60 * u, cw / 2), 3239 - cw / 2); cy = min(max(1079 + (GY - 1079) * .35 * u, ch / 2), 2159 - ch / 2)
    M = np.float32([[W / cw, 0, -(cx - cw / 2) * W / cw], [0, H / ch, -(cy - ch / 2) * H / ch]])
    return cv2.warpAffine(photo, M, (W, H), flags=cv2.INTER_AREA if z < 1.2 else cv2.INTER_LINEAR)
# ---- overlays (cairo) ----
def surface_to_bgra(s):
    a = np.ndarray((s.get_height(), s.get_width(), 4), np.uint8, s.get_data()).copy(); return a
def chip(text, sub=None, font='ArchivoBlack', size=40, amber=False, w_max=900):
    face = {'ArchivoBlack': 'Archivo Black', 'SpaceMono': 'Space Mono', 'Telugu': 'WhyTelugu Black'}[font]
    tmp = cairo.ImageSurface(cairo.FORMAT_ARGB32, 10, 10); c = cairo.Context(tmp)
    c.select_font_face(face, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
    tw = c.text_extents(text).x_advance; sw = 0
    if sub:
        c.set_font_size(size * .55); sw = c.text_extents(sub).x_advance
    pw = int(max(tw, sw) + 56); ph = int(size * 1.55 + (size * .85 if sub else 0))
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, pw, ph); c = cairo.Context(s)
    r = 14; c.new_sub_path()
    for x, y, a0 in ((pw - r, r, -90), (pw - r, ph - r, 0), (r, ph - r, 90), (r, r, 180)):
        c.arc(x, y, r, np.radians(a0), np.radians(a0 + 90))
    c.close_path(); c.set_source_rgba(.07, .07, .08, .82); c.fill()
    c.rectangle(0, 10, 7, ph - 20); c.set_source_rgba(1, .70, .14, 1); c.fill()
    c.select_font_face(face, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
    c.set_source_rgba(1, .70, .14, 1) if amber else c.set_source_rgba(.96, .94, .9, 1)
    c.move_to(28, size * 1.12); c.show_text(text)
    if sub:
        c.set_font_size(size * .55); c.set_source_rgba(.85, .82, .76, 1); c.move_to(28, size * 1.12 + size * .78); c.show_text(sub)
    return surface_to_bgra(s)
def blend(img, ov, x, y, alpha):
    if alpha <= 0: return
    h, w = ov.shape[:2]; x, y = int(x), int(y)
    roi = img[y:y + h, x:x + w].astype(np.float32); a = ov[:, :, 3:4].astype(np.float32) / 255 * alpha
    img[y:y + h, x:x + w] = (roi * (1 - a) + ov[:, :, :3].astype(np.float32) * a).astype(np.uint8)
TE = L == 'te'
fnt = 'Telugu' if TE else 'ArchivoBlack'
RECON = chip('RECONSTRUCTION', None, 'SpaceMono', 30)
TODAY=QUEST=C1520=C1520b=KINGC=AMUK=QUOTEC=QUOTEC2=None
def fade(t, a, b, f=.25): return max(0, min(1, (t - a) / f, (b - t) / f))
# ---- sound ----
def load(p, sr=SR):
    o = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '2', '-ar', str(sr), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(o, np.float32).reshape(-1, 2).copy()
n = int(END * SR); mix = np.zeros((n, 2), np.float32)
def place(x, t0, gain_db=0, fin=.02, fout=.05, t1=None, offset=0):
    a = int(t0 * SR); x = x[int(offset * SR):]
    if t1 is not None: x = x[:max(0, int((t1 - t0) * SR))]
    x = x[:max(0, n - a)].copy()
    if len(x) == 0: return
    g = 10 ** (gain_db / 20); ramp = np.ones(len(x), np.float32)
    fi_, fo = int(fin * SR), int(fout * SR)
    if fi_: ramp[:fi_] = np.linspace(0, 1, fi_)[:len(ramp)]
    if fo and len(x) > fo: ramp[-fo:] *= np.linspace(1, 0, fo)
    mix[a:a + len(x)] += x * (g * ramp)[:, None]
S = REPO + '/sfx/'; NEW = WD + '/sfx_new/'
voice = load(f'{WD}/voice_{L}.wav'); vo = np.zeros((n, 2), np.float32); vo[:min(n, len(voice))] = voice[:n]
bazaar = load(S + 'amb/bazaar.mp3'); wind = load(S + 'wind_ambience.wav'); ox = load(NEW + 'S2_oxcart_a.mp3')
place(bazaar, 0, -15, 0, .01, CUT1)                                # full bazaar from frame 1, dead cut on the photo
place(load(NEW + 'S1_gems_a.mp3'), 0, -15, 0, .2, CUT1)            # gems poured into the tray
place(load(S + 'sparkle_soft.wav'), 1.6 if L == 'en' else .9, -20)  # glint on "diamonds"
place(wind, CUT1, -17, .01, .3, BACK + .3, offset=8)              # wind over the ruins
place(load(S + 'bell_ring.wav'), Q + .35, -27, .05, .8)           # one distant bell
place(load(S + 'woosh_tunnel.wav'), BACK - .15, -14, .02, .2)    # rewind
place(wind, S4, -19, .2, 1.5, S4 + LAND + .8, offset=20)         # high over the hills
place(bazaar, S4 + LAND * .45, -16, 2.5, .3, END, offset=3)      # the city rises as we descend
place(ox, S4 + LAND * .7, -18, 1.5, .3, END)
music = load(REPO + '/music/where_the_river_bends.mp3')
place(music, Q - .2, -21, 1.8, .8, END)                          # the score enters on the question
# duck everything but the voice under speech
env = np.abs(vo[:, 0]); k = int(.15 * SR); env = np.convolve(env, np.ones(k) / k, 'same'); duck = 1 - .45 * np.clip(env / .05, 0, 1)
out = vo + mix * duck[:, None]
open(f'{WD}/prev_{L}.f32', 'wb').write(out.astype(np.float32).tobytes())
wav = f'{WD}/prev_{L}.wav'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', f'{WD}/prev_{L}.f32',
                '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', str(SR), wav], check=True)
# ---- captions (on-screen text: numbers as digits) ----
caps = []; i = 0
NUM = {('Five', 'hundred'): '500', ('Fifteen', 'twenty.'): '1520.', ('పదిహేను', 'వందల', 'ఇరవై.'): '1520.'}
while i < len(words):
    w = words[i]
    if w['s'] >= END - .05: break
    hit = None
    for k_, v in NUM.items():
        if tuple(x['w'] for x in words[i:i + len(k_)]) == k_: hit = (k_, v)
    if hit:
        caps.append({'w': hit[1], 's': w['s'], 'e': words[i + len(hit[0]) - 1]['e'], 'g': w['g']}); i += len(hit[0]); continue
    caps.append({'w': w['w'], 's': w['s'], 'e': w['e'], 'g': w['g']}); i += 1
ass = OUT.replace('.mp4', '.ass'); finalize.write_ass(ass, caps, L, 'yt', 999, 2.0)
F = 'WhyTelugu Black' if TE else 'Archivo Black'
txt = open(ass, encoding='utf-8').read()
style = (f"Style: Chip,{F},{58 if TE else 52},&H00E2EEF4,&H00E2EEF4,&H33141312,&H00000000,0,0,0,0,100,100,0,0,3,16,0,7,0,0,0,1\n"
         f"Style: Small,Space Mono,32,&H00D0DCE0,&H00D0DCE0,&H33141312,&H00000000,-1,0,0,0,100,100,0,0,3,12,0,7,0,0,0,1\n")
txt = txt.replace('[Events]', style + '\n[Events]')
ts = lambda x: f"{int(x // 3600)}:{int(x % 3600 // 60):02d}:{x % 60:05.2f}"
AMB = '{\\c&H0024B2FF&}'
def ev(a, b, text, x, y, st='Chip', fad=(180, 180)):
    return f"Dialogue: 1,{ts(a)},{ts(b)},{st},,0,0,0,,{{\\pos({x},{y})\\fad({fad[0]},{fad[1]})}}{text}"
E = []
E.append(ev(CUT1 + .04, BACK - .05, AMB + ('HAMPI · TODAY' if not TE else 'హంపి · ఇప్పుడు'), 76, 150, fad=(120, 150)))
E.append(ev(Q - .1, BACK - .05, 'WHAT HAPPENED TO\\NVIJAYANAGARA?' if not TE else 'విజయనగరానికి ఏమైంది?', 76, 1120))
kend = (QUOTE - .2) if QUOTE else END + 1
E.append(ev(Y1520, KING - .3, AMB + '{\\fs84}1520', 76, 236))
E.append(ev(Y1520 + .4, KING - .3, 'VIJAYANAGARA EMPIRE' if not TE else 'విజయనగర సామ్రాజ్యం', 76, 372))
E.append(ev(KING, kend, 'KRISHNADEVARAYA' if not TE else 'శ్రీకృష్ణదేవరాయలు', 76, 236))
if TE: E.append(ev(AMUKTA, END + 1, 'ఆముక్తమాల్యద రచయిత', 76, 350))
else:
    E.append(ev(KING + .3, kend, 'r. 1509–1529', 80, 340, 'Small'))
    E.append(ev(QUOTE, END + 1, '“the best provided\\Ncity in the world”', 76, 236))
    E.append(ev(QUOTE + .3, END + 1, 'DOMINGO PAES · PORTUGUESE TRAVELLER · c.1520', 80, 430, 'Small'))
open(ass, 'w', encoding='utf-8').write(txt.rstrip('\n') + '\n' + '\n'.join(E) + '\n')
# ---- picture ----
def frames():
  for fi in range(N):
      t = fi / FPS
      if t < CUT1:
          img = s1[min(fi, len(s1) - 1)].copy(); world = True
      elif t < BACK:
          img = photo_frame(t); world = False
      else:
          k = max(0, int(round((t - S4) * FPS))); img = s4[min(k, len(s4) - 1)].copy(); world = True
          # rewind transition: the photo blurs, brightens and spins back into the 1520 world
          if t < S4 + .25:
              u = (t - BACK) / (S4 + .25 - BACK)
              ph = photo_frame(BACK)
              Mz = cv2.getRotationMatrix2D((W / 2, H / 2), 0, 1 + .5 * u)
              ph = cv2.warpAffine(ph, Mz, (W, H))
              ph = cv2.blur(ph, (1 + int(40 * u), 1 + int(40 * u)))
              mixa = min(1, max(0, (u - .45) / .5))
              img = cv2.addWeighted(ph, 1 - mixa, img, mixa, 0)
              flash = np.full_like(img, 245); fa = .85 * np.exp(-((u - .5) / .22) ** 2)
              img = cv2.addWeighted(img, 1 - fa, flash, fa, 0)
      if world and (t < CUT1 or t >= S4 + .1): blend(img, RECON, 60, 150, 1.0)
      yield img

enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-framerate', str(FPS), '-i', '-',
                        '-i', wav, '-vf', f'ass={ass}:fontsdir={FONTS}', '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'veryfast',
                        '-crf', '18', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', OUT], stdin=subprocess.PIPE)
for f in frames(): enc.stdin.write(f.tobytes())
enc.stdin.close(); enc.wait(); print('wrote', OUT, N / FPS, 's')
