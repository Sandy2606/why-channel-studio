"""Flush remake · opening preview (WF-02), lines 1–3, EN or TE: python3 opening.py <lang>
Flush clip (generated, no people) → match cut on the spin to the Musi (generated still, slow push + shimmer, labelled) → back into
the swirl for "Let's follow it" → radial swirl transition → the pipe journey (Three.js) for line 3. Captions in the WHY? ASS style."""
import sys, json, subprocess, os, numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, '/home/claude/why-channel-studio/pipeline/why_engine/render'); from finalize import write_ass
L = sys.argv[1]; FPS, SR, W, H = 30, 48000, 1080, 1920
A, VO, OUT = '/home/claude/flush/assets', '/home/claude/flush/voice', '/home/claude/flush/preview'; os.makedirs(OUT, exist_ok=True)
REPO = '/home/claude/why-channel-studio'; FONTS = '/home/claude/bag/work/fonts'
LN = json.load(open(f'{VO}/lines.json'))
dur = lambda p: float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p], capture_output=True, text=True).stdout)
r30 = lambda x: round(x * FPS) / FPS
ENC = ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', '-pix_fmt', 'yuv420p', '-r', str(FPS), '-an']
run = lambda a: subprocess.run(a, check=True)
d1, d2, d3 = (dur(f'{VO}/lines/{L}_{n:02d}.wav') for n in (1, 2, 3))
w1 = LN[f'{L}_1']['words']; s1 = LN[f'{L}_1']['a']
k = next(i for i, w in enumerate(w1) if w[0].lower().strip(',.') in ('can', 'ఈ'))   # match-cut word: "can end up in this river" / "ఈ నదిలోకి"
v1 = .45; cut = r30(v1 + w1[k][1] - s1 - .05)
musi_end = r30(v1 + d1 + .35); v2 = musi_end + .05
swirl0 = r30(v2 + d2 + .15); pipe0 = r30(swirl0 + .4); v3 = pipe0 + .35
END = r30(max(v3 + d3 + 2.2, pipe0 + 4.5))
CLIP = f'{A}/V1_flush.mp4'
# ---- pictures ----
def clip(ss, d, out, z0=1.0, z1=1.06):
    n = round(d * FPS)
    run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{ss:.3f}', '-i', CLIP, '-vf', f"scale=1097:1920:flags=lanczos,crop=1080:1920,fps={FPS},scale=w='trunc(1080*({z0}+({z1}-{z0})*n/{n})/2)*2':h=-2:eval=frame,crop=1080:1920,setsar=1", '-frames:v', str(n), *ENC, out])
def musi(d, out):
    """slow push-in + gentle horizontal shimmer on the water half (code), label chip"""
    im = Image.open(f'{A}/F2_musi.png').convert('RGB').resize((1188, 2112), Image.LANCZOS); base = np.asarray(im).astype(np.float32)
    lab = 'ILLUSTRATIVE · MUSI RIVER, HYDERABAD' if L == 'en' else 'ఉదాహరణ చిత్రం · మూసీ నది, హైదరాబాద్'
    font = ImageFont.truetype(f'{REPO}/brand/fonts/SpaceMono-Bold.ttf' if L == 'en' else f'{FONTS}/WhyTeluguBlack.ttf', 24 if L == 'en' else 28)
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', *ENC, out], stdin=subprocess.PIPE)
    n = round(d * FPS); yy = np.arange(2112)[:, None]
    for i in range(n):
        t = i / FPS; z = 1 + .05 * i / n
        sh = (np.sin(yy * .09 + t * 3.2) * 2.2 * (yy > 900)).astype(np.int32)   # ripple shift on the water rows
        fr = base.copy(); cols = (np.arange(1188)[None, :] + sh) % 1188; fr = np.take_along_axis(fr, np.repeat(cols[:, :, None], 3, 2), 1)
        img = Image.fromarray(fr.astype(np.uint8)); cw, ch = 1188 / z, 2112 / z; x0 = (1188 - cw) / 2; y0 = (2112 - ch) * .55
        img = img.crop((x0, y0, x0 + cw, y0 + ch)).resize((W, H), Image.LANCZOS); dr = ImageDraw.Draw(img)
        tw = dr.textlength(lab, font=font); dr.rounded_rectangle([540 - tw / 2 - 20, 150 - 26, 540 + tw / 2 + 20, 150 + 26], 14, fill=(10, 11, 13))
        dr.text((540, 151), lab, font=font, fill=(244, 241, 234), anchor='mm'); p.stdin.write(img.tobytes())
    p.stdin.close(); assert p.wait() == 0
def frames(src, n, start=0):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', src, '-vf', f'trim=start_frame={start}', '-frames:v', str(n), '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)
def swirl(a_src, b_src, out, n=12):
    """spin-zoom from the drain into the pipe: the last frames of A rotate and zoom into the centre, B blooms out"""
    Af = frames(a_src, n, start=max(0, round(dur(a_src) * FPS) - n)); Bf = frames(b_src, n)
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', *ENC, out], stdin=subprocess.PIPE)
    for i in range(n):
        k = (i + 1) / n; a = Image.fromarray(Af[min(i, len(Af) - 1)]).rotate(-k * 140, resample=Image.BILINEAR)
        z = 1.45 + 2.2 * k * k; cw, ch = W / z, H / z; a = a.crop(((W - cw) / 2, (H - ch) / 2, (W + cw) / 2, (H + ch) / 2)).resize((W, H)).filter(ImageFilter.GaussianBlur(6 * k))
        b = Image.fromarray(Bf[i]); m = Image.new('L', (W, H), 0); r = 1400 * k ** 1.6; ImageDraw.Draw(m).ellipse([540 - r, 960 - r, 540 + r, 960 + r], fill=255)
        p.stdin.write(Image.composite(b, a, m.filter(ImageFilter.GaussianBlur(60))).tobytes())
    p.stdin.close(); assert p.wait() == 0
S = f'{OUT}/w_{L}'; os.makedirs(S, exist_ok=True)
clip(0, cut, f'{S}/a.mp4', 1.0, 1.05)                         # flush, push in
musi(musi_end - cut, f'{S}/b.mp4')                             # the river
clip(min(3.0, dur(CLIP) - (swirl0 - musi_end) - .2), swirl0 - musi_end, f'{S}/c.mp4', 1.08, 1.22)   # back into the swirl
pipe = '/home/claude/flush/s03_pipe.mp4'
run(['ffmpeg', '-v', 'error', '-y', '-i', pipe, '-vf', f'trim=start_frame=0:end_frame={round((END - pipe0 + .4) * FPS)},setpts=PTS-STARTPTS', *ENC, f'{S}/dfull.mp4'])
swirl(f'{S}/c.mp4', f'{S}/dfull.mp4', f'{S}/x.mp4', 12)
run(['ffmpeg', '-v', 'error', '-y', '-i', f'{S}/dfull.mp4', '-vf', f'trim=start_frame=12,setpts=PTS-STARTPTS', '-frames:v', str(round((END - pipe0) * FPS)), *ENC, f'{S}/d.mp4'])
open(f'{S}/l.txt', 'w').write(''.join(f"file '{S}/{x}.mp4'\n" for x in 'abcxd'))
run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{S}/l.txt', '-c', 'copy', f'{S}/pic.mp4'])
# ---- sound ----
N = int(END * SR) + SR; vox = np.zeros(N); amb = np.zeros(N)
def load(p):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout; return np.frombuffer(raw, np.float32).astype(float)
db = lambda x: 10 ** (x / 20); nrm = lambda y, pk=-1: y / (np.abs(y).max() + 1e-9) * db(pk)
def put(buf, y, at, g=0, fi=.01, fo=.05):
    y = y * db(g); n = len(y); e = np.ones(n); a_, b_ = int(fi * SR), int(fo * SR)
    if a_: e[:a_] = np.linspace(0, 1, a_)
    if b_: e[-b_:] *= np.linspace(1, 0, b_)
    i = int(at * SR); j = min(N, i + n); buf[i:j] += (y * e)[:j - i]
def bed(y, a, z, g, fi=.4, fo=.5): n = int((z - a) * SR); put(amb, np.tile(y, n // len(y) + 2)[:n], a, g, fi, fo)
for n, at in ((1, v1), (2, v2), (3, v3)): put(vox, nrm(load(f'{VO}/lines/{L}_{n:02d}.wav')), at, 0, .005, .03)
fl = nrm(load(f'{A}/sfx_flush.mp3')); put(amb, fl, 0, -7, .002, .4)
bed(nrm(load(f'{REPO}/sfx/waterfall.wav')), cut - .1, musi_end + .2, -27, .15, .3)
put(amb, fl[int(1.6 * SR):], musi_end - .05, -12, .05, .3)          # back to the swirl: gurgle
put(amb, nrm(load(f'{REPO}/sfx/woosh_deep.wav')), swirl0 - .25, -18, .05, .4)
bed(nrm(load(f'{A}/sfx_sewer.mp3')), pipe0 - .1, END, -17, .3, .4)
mu = load(f'{REPO}/music/the_quiet_meridian.mp3')[:N]; mu = np.pad(mu, (0, max(0, N - len(mu))))
tt = np.arange(N) / SR; k_ = int(.25 * SR); env = np.convolve(np.abs(vox), np.ones(k_) / k_, 'same')
mus = mu * (.16 - .1 * np.clip(env / .04, 0, 1)) * np.clip((tt - cut) / 1.0, 0, 1) * np.clip((END - tt) / .6, 0, 1)
mix = vox + amb + mus; wav = f'{S}/mix.wav'; sf.write(wav, np.clip(mix[:int(END * SR)], -1, 1), SR)
run(['ffmpeg', '-v', 'error', '-y', '-i', wav, '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '48000', f'{S}/mixn.wav'])
# ---- captions ----
caps = []
for g, (n, at) in enumerate(((1, v1), (2, v2), (3, v3))):
    o = LN[f'{L}_{n}']
    for w, a_, b_ in o['words']: caps.append({'w': w, 's': at + a_ - o['a'], 'e': at + b_ - o['a'], 'g': g})
ass = f'{S}/caps.ass'; write_ass(ass, caps, L, 'yt', END + 10, 1)
out = f'{OUT}/WHY_Flush_opening_preview_{L.upper()}.mp4'
run(['ffmpeg', '-v', 'error', '-y', '-i', f'{S}/pic.mp4', '-i', f'{S}/mixn.wav', '-vf', f'ass={ass}:fontsdir={FONTS}', '-map', '0:v', '-map', '1:a', '-shortest',
     '-c:v', 'libx264', '-crf', '19', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', out])
print(L, 'END', END, 'cut', cut, 'pipe0', pipe0, out)
