"""Elevator previews. python3 compose_prev.py open <lang> | decel <lang>
open : clip A (Ravi presses 7) → 3D speed hook → clip A (doors, ride) → Reveal Lens into the 3D shaft (lines 1–2)
decel: the 3D signature sequence (lines 7–8): speed plan, distance left, brake, levelling"""
import sys, json, subprocess, os, numpy as np, soundfile as sf
from PIL import Image, ImageDraw
sys.path.insert(0, '/home/claude/why-channel-studio/pipeline/why_engine/render'); import finalize
MODE, L = sys.argv[1], sys.argv[2]; FPS = 30; SR = 48000; LEAD = .15
E = '/home/claude/why-channel-studio/pipeline/why_engine'; P = '/home/claude/el/prev'; WK = '/home/claude/el/work'
b = json.loads(open(f'{E}/productions/elevator/media/beats.js').read().split('=', 1)[1].rstrip(';\n'))[L]
r30 = lambda x: round(x * FPS) / FPS
ENC = ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-pix_fmt', 'yuv420p', '-r', str(FPS), '-an']
FILM = "scale=1097:1920:flags=lanczos,crop=1080:1920,setsar=1"
def run(a): subprocess.run(a, check=True)
def film(ss, dur_src, dur_out, out):
    sp = dur_out / dur_src
    run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{ss:.3f}', '-t', f'{dur_src + .2:.3f}', '-i', '/home/claude/el/raw/clipA.mp4', '-vf', f'{FILM},setpts={sp:.5f}*(PTS-STARTPTS),fps={FPS}', '-frames:v', str(round(dur_out * FPS)), *ENC, out])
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
    mu = load('/home/claude/why-channel-studio/music/beneath_the_rising_current.mp3'); mu = mu[int(moff * SR):int(moff * SR) + n]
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
if MODE == 'open':
    T0, Y, S0, S1 = r30(b['china'] - .15), r30(b['yet']), r30(b['L2']), r30(b['L2e'] + .6)
    film(0, T0, T0, f'{P}/o0_{L}.mp4'); cut(f'{P}/tower_{L}.mp4', 0, Y - T0, f'{P}/o1_{L}.mp4')
    rd = (8.2 - 2.4) / (S0 - Y)                         # clip A doors + ride, gently sped up to fit
    film(2.4, 8.2 - 2.4, S0 - Y, f'{P}/o2_{L}.mp4'); film(8.2, .5 * rd, .5, f'{P}/lensA_{L}.mp4')
    lens(f'{P}/lensA_{L}.mp4', f'{P}/open_{L}.mp4', f'{P}/o3_{L}.mp4')
    cut(f'{P}/open_{L}.mp4', .5, S1 - S0 - .5, f'{P}/o4_{L}.mp4')
    open(f'{P}/o_{L}.txt', 'w').write(''.join(f"file '{P}/o{i}_{L}.mp4'\n" for i in range(5)))
    run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{P}/o_{L}.txt', '-c', 'copy', f'{P}/open_pic_{L}.mp4'])
    cues = [('ui_click', b['press'] + .05, .35, 0), ('sub_knock', b['speed'] + .05, .55, 0), ('sub_knock', b['cm'] + .05, .45, 0), ('ui_click', Y, .18, 0),
            ('sparkle_soft', S0 + .05, .1, 0), ('machine_hum', S0, .1, S1 - S0), ('ui_click', max(b['request'], b['computer']) + .3, .25, 0), ('ui_bell', max(b['request'], b['computer']) + .35, .08, 0)]
    mix(0, S1, cues, f'{P}/open_{L}.wav', 18.0)
    mux(f'{P}/open_pic_{L}.mp4', f'{P}/open_{L}.wav', caps(0, S1), f'/home/claude/el/final/WHY_Elevator_OpeningPreview_{U}.mp4')
else:
    D0, D1 = r30(b['L7'] - .4), r30(b['L8e'] + .6)
    cues = [('machine_hum', D0, .12, b['brake'] + .3 - D0), ('sub_knock', b['brake'] + .02, .6, 0), ('ui_click', b['brake'], .3, 0), ('ui_pop', b['level'] + .05, .25, 0), ('ui_bell', b['L8e'] - .05, .12, 0)]
    cues += [('tick', b['slows'] - .3 + i * .35 * (1 + i * .12), .22, 0) for i in range(7)]
    mix(D0, D1, cues, f'{P}/decel_{L}.wav', 60.0)
    mux(f'{P}/decel_{L}.mp4', f'{P}/decel_{L}.wav', caps(D0, D1), f'/home/claude/el/final/WHY_Elevator_DecelPreview_{U}.mp4')
print(MODE, L, 'ok')
