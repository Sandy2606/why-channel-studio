"""Elevator previews. python3 compose_prev.py open <lang> | decel <lang>
open : clip A (Ravi presses 7) → 3D speed hook → clip A (doors, ride) → Reveal Lens into the 3D shaft (lines 1–2)
decel: the 3D signature sequence (lines 7–8): speed plan, distance left, brake, levelling"""
import sys, json, subprocess, os, numpy as np, soundfile as sf
from PIL import Image, ImageDraw
sys.path.insert(0, '/home/claude/why-channel-studio/pipeline/why_engine/render'); import finalize
MODE, L = sys.argv[1], sys.argv[2]; FPS = 30; SR = 48000; LEAD = .15
E = '/home/claude/why-channel-studio/pipeline/why_engine'; P = '/home/claude/upi/prev'; WK = '/home/claude/upi/work'
b = json.loads(open(f'{E}/productions/upi/media/beats.js').read().split('=', 1)[1].rstrip(';\n'))[L]
r30 = lambda x: round(x * FPS) / FPS
ENC = ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-pix_fmt', 'yuv420p', '-r', str(FPS), '-an']
FILM = "scale=1097:1920:flags=lanczos,crop=1080:1920,setsar=1"
def run(a): subprocess.run(a, check=True)
def film(ss, dur_src, dur_out, out):
    sp = dur_out / dur_src
    run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{ss:.3f}', '-t', f'{dur_src + .2:.3f}', '-i', '/home/claude/upi/raw/clipA.mp4', '-vf', f'{FILM},setpts={sp:.5f}*(PTS-STARTPTS),fps={FPS}', '-frames:v', str(round(dur_out * FPS)), *ENC, out])
def frames(src, n):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', src, '-frames:v', str(n), '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, 1920, 1080, 3)
def lens(film_src, sci_src, out, n=15, cx=560, cy=820):
    """WHY? Reveal Lens: an amber-ringed circle opens from the subject and the 3D scene grows inside it (0.5 s)."""
    A, B = frames(film_src, n), frames(sci_src, n); yy, xx = np.mgrid[0:1920, 0:1080]; d = np.hypot(xx - cx, yy - cy); outs = []
    for i in range(n):
        k = (i + 1) / n; k = k * k * (3 - 2 * k); R = 30 + k * 2250
        m = np.clip((R - d) / 3, 0, 1)[..., None]; img = (A[i] * (1 - m) + B[i] * m).astype(np.uint8)
        im = Image.fromarray(img); dr = ImageDraw.Draw(im); w = int(14 * (1 - k) + 4)
        if R < 2300: dr.ellipse([cx - R, cy - R, cx + R, cy + R], outline=(255, 178, 36), width=w)
        outs.append(np.array(im))
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1080x1920', '-r', str(FPS), '-i', '-', *ENC, out], stdin=subprocess.PIPE)
    p.stdin.write(np.stack(outs).tobytes()); p.stdin.close(); p.wait()
def cut(src, ss, dur, out): run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{ss:.4f}', '-i', src, '-frames:v', str(round(dur * FPS)), *ENC, out])
def load(p, ch=2):
    x = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', str(ch), '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(x, np.float32).reshape(-1, ch).copy()
SFX = json.load(open('/home/claude/why-channel-studio/sfx/catalog.json'))
def sfx(name): return load('/home/claude/why-channel-studio/sfx/' + SFX[name]['file'])
def mix(t0, t1, cues, out, moff):
    n = int((t1 - t0) * SR); v = load(f'{WK}/voice_{L}.wav'); voice = np.zeros((n, 2), np.float32)
    a = int((LEAD - t0) * SR)
    if a >= 0: m = min(len(v), n - a); voice[a:a + m] = v[:m]
    else: seg = v[-a:-a + n]; voice[:len(seg)] = seg
    mu = load('/home/claude/why-channel-studio/music/where_the_river_bends.mp3'); mu = mu[int(moff * SR):int(moff * SR) + n]
    if len(mu) < n: mu = np.pad(mu, ((0, n - len(mu)), (0, 0)))
    k = int(.25 * SR); env = np.convolve(np.abs(voice).mean(1), np.ones(k) / k, 'same'); g = .2 - .13 * np.clip(env / .04, 0, 1)
    fade = np.ones(n); fi = int(.6 * SR); fo = int(1.0 * SR); fade[:fi] = np.linspace(0, 1, fi); fade[-fo:] = np.linspace(1, 0, fo)
    fx = np.zeros((n, 2), np.float32)
    for name, at, gain, dur in cues:
        s = sfx(name); hit = SFX[name].get('hit_at', 0) or 0; i0 = int((at - t0 - hit) * SR)
        if dur: s = s[:int(dur * SR)]; f = min(len(s), int(.5 * SR)); s[:f] *= np.linspace(0, 1, f)[:, None]; s[-f:] *= np.linspace(1, 0, f)[:, None]
        if i0 < 0: s = s[-i0:]; i0 = 0
        m = min(len(s), n - i0)
        if m > 0: fx[i0:i0 + m] += s[:m] * gain
    y = voice + mu * (g * fade)[:, None] + fx
    # loudness to about −14 LUFS (simple RMS proxy, peak-safe)
    rms = np.sqrt((voice ** 2).mean() + 1e-9); y *= min(.22 / rms * .55, .97 / np.abs(y).max())
    sf.write(out, y, SR)
    run(['ffmpeg', '-v', 'error', '-y', '-i', out, '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', str(SR), out[:-4] + '_n.wav']); os.replace(out[:-4] + '_n.wav', out)
def caps(t0, t1):
    W = json.load(open(f'{WK}/words.json'))[L]; cap = []
    for li, ln in enumerate(W):
        for w in ln['words']:
            if t0 - LEAD <= w[1] < t1 - LEAD - .2: cap.append({'w': w[0], 's': w[1] - t0, 'e': w[2] - t0, 'g': li, 'l': li})
    return cap
def mux(video, audio, cap, out):
    ass = out[:-4] + '.ass'; finalize.write_ass(ass, cap, L, 'yt', 9999, 1); tmp = out[:-4] + '.part.mp4'
    run(['ffmpeg', '-v', 'error', '-y', '-i', video, '-i', audio, '-vf', f'ass={ass}:fontsdir=/home/claude/bag/work/fonts', '-map', '0:v', '-map', '1:a', '-shortest',
         '-c:v', 'libx264', '-crf', '19', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', tmp]); os.replace(tmp, out)
U = L.upper()
from PIL import ImageFont
FD = '/home/claude/bag/work/fonts/'
def timer_overlay(src, out, t0, n):
    """the illustrative 2 s timer over the footage (same card as the engine): runs 0→2 s ending on 'received', rewinds on 'what'"""
    rd = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', src, '-frames:v', str(n), '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1080x1920', '-r', str(FPS), '-i', '-', *ENC, out], stdin=subprocess.PIPE)
    lab = 'ILLUSTRATIVE TIMING' if L == 'en' else 'ఉదాహరణ టైమింగ్'
    fm = ImageFont.truetype(FD + 'SpaceMono-Bold.ttf', 58); fl = ImageFont.truetype(FD + ('ArchivoBlack-Regular.ttf' if L == 'en' else 'WhyTeluguBlack.ttf'), 20 if L == 'en' else 24)
    a, bb, rw = b['received'] - 2.0, b['received'], b['what']
    for i in range(n):
        t = t0 + i / FPS; buf = rd.stdout.read(1080 * 1920 * 3)
        if len(buf) < 1080 * 1920 * 3: break
        im = Image.frombytes('RGB', (1080, 1920), buf).convert('RGBA')
        if t >= a - .2:
            v = 2 * min(1, max(0, (t - a) / 2)) if t < rw else 2 * (1 - min(1, (t - rw) / .6) ** 2 * (3 - 2 * min(1, (t - rw) / .6)) if t < rw + .6 else 0)
            if t >= rw + .6: v = 0
            al = min(1, (t - a + .2) / .2)
            ov = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
            txt = f'    {v:.2f} s'; tw = max(d.textlength(txt, font=fm), d.textlength(lab, font=fl)) + 60; x1 = 1080 - 60; x0 = x1 - tw; y0 = 210; y1 = y0 + 118
            d.rounded_rectangle([x0, y0, x1, y1], 28, fill=(10, 11, 13, int(230 * al)), outline=(255, 178, 36, int(90 * al)), width=3)
            ix, iy = (x0 + x1) / 2 - d.textlength(txt, font=fm) / 2 + 26, y0 + 52; ca = (244, 241, 234, int(255 * al))
            d.ellipse([ix - 17, iy - 17, ix + 17, iy + 17], outline=ca, width=5); d.line([ix, iy, ix, iy - 10], fill=ca, width=4); d.rectangle([ix - 5, iy - 27, ix + 5, iy - 21], fill=ca)
            d.text(((x0 + x1) / 2, y0 + 50), txt, font=fm, fill=(244, 241, 234, int(255 * al)), anchor='mm'); d.text(((x0 + x1) / 2, y0 + 96), lab, font=fl, fill=(154, 154, 154, int(255 * al)), anchor='mm')
            im = Image.alpha_composite(im, ov)
        p.stdin.write(im.convert('RGB').tobytes())
    p.stdin.close(); rd.wait(); assert p.wait() == 0
if MODE == 'open':
    S0, S1 = r30(b['L2']), r30(b['L2e'] + .6)
    film(0, S0, S0, f'{P}/f0_{L}.mp4'); timer_overlay(f'{P}/f0_{L}.mp4', f'{P}/o0_{L}.mp4', 0, round(S0 * FPS))
    film(S0, .5, .5, f'{P}/lensA_{L}.mp4'); lens(f'{P}/lensA_{L}.mp4', f'{P}/open_{L}.mp4', f'{P}/o1_{L}.mp4', cx=750, cy=1400)
    cut(f'{P}/open_{L}.mp4', .5, S1 - S0 - .5, f'{P}/o2_{L}.mp4')
    open(f'{P}/o_{L}.txt', 'w').write(''.join(f"file '{P}/o{i}_{L}.mp4'\n" for i in range(3)))
    run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{P}/o_{L}.txt', '-c', 'copy', f'{P}/open_pic_{L}.mp4'])
    cues = [('ui_click', b['scan'] + .05, .25, 0), ('ui_click', b['pin'] + .4, .18, 0), ('ui_bell', b['received'] - .15, .14, 0), ('tick', b['what'] + .05, .2, 0), ('tick', b['what'] + .25, .2, 0), ('tick', b['what'] + .45, .2, 0),
            ('sparkle_soft', S0 + .05, .1, 0), ('sub_knock', b['encrypted'], .4, 0)]
    mix(0, S1, cues, f'{P}/open_{L}.wav', 18.0)
    mux(f'{P}/open_pic_{L}.mp4', f'{P}/open_{L}.wav', caps(0, S1), f'/home/claude/upi/final/WHY_UPI_OpeningPreview_{U}.mp4')
else:
    D0, D1 = r30(b['L8'] - .3), r30(b['L9e'] + .4)
    cues = [('sub_knock', b['surprise'] + .02, .5, 0), ('ui_pop', b['owes'], .2, 0), ('ticker_run', b['several'] + .3, .12, 0), ('sub_knock', b['total'] + .02, .45, 0), ('sub_knock', b['rbi'] + .02, .5, 0)]
    mix(D0, D1, cues, f'{P}/twist_{L}.wav', 50.0)
    mux(f'{P}/twist_{L}.mp4', f'{P}/twist_{L}.wav', caps(D0, D1), f'/home/claude/upi/final/WHY_UPI_SettlementPreview_{U}.mp4')
print(MODE, L, 'ok')
