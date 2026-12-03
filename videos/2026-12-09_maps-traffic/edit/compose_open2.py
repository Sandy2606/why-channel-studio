"""Maps traffic — v3 opening preview (user Dec 2: problem first, then a short flashback): python3 compose_open2.py <lang>
0 s the Maps screen (+15 MIN, red road) + nav alert + Sandeep's reaction → his face → "EARLIER · 6:00 AM" flashback
(alarm → STOP, shirt, keys, door) → car door → the empty lane while the narrator asks the question → push into the red road
→ Reveal Lens on "Come, let's go there" → city3: driver's-eye shots along the real route → hard cut to the highway jam on
"There it is!" → stop in the queue → into a car → the driver's phone on "Your phone."
Footage lives in /home/claude/private_refs/maps (never in the repo). Writes /home/claude/maps/opening2/WHY_Maps_opening_v3_<lang>.mp4"""
import sys, subprocess, os, json, numpy as np, soundfile as sf
from PIL import Image, ImageDraw
L = sys.argv[1]; FPS, SR = 30, 48000
PR, OP, O2, VO, SX = '/home/claude/private_refs/maps', '/home/claude/maps/opening', '/home/claude/maps/opening2', '/home/claude/maps/voice', '/home/claude/maps/sfx'
CITY = f'/home/claude/maps/sample3/city_{L}.mp4'
S = f'{O2}/work_{L}'; os.makedirs(S, exist_ok=True)
ENC = ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', '-pix_fmt', 'yuv420p', '-r', str(FPS), '-an']
FILM = "scale=1097:1920:flags=lanczos,crop=1080:1920,setsar=1"
run = lambda a: subprocess.run(a, check=True)
r30 = lambda x: round(x * FPS) / FPS
def dur(p): return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p], capture_output=True, text=True).stdout)
TAG = f'{O2}/tag_{L}.png'
def clip(src, ss, d, out, push=(1, 1), memory=False):
    n = round(d * FPS); z0, z1 = push
    vf = f"{FILM},fps={FPS},scale=w='trunc(1080*({z0}+({z1}-{z0})*n/{n})/2)*2':h=-2:eval=frame,crop=1080:1920"
    if memory: vf += ",eq=saturation=.72:brightness=.02,vignette=PI/4.2"
    args = ['ffmpeg', '-v', 'error', '-y', '-ss', f'{ss:.3f}', '-i', src]
    if memory: args += ['-i', TAG, '-filter_complex', f'[0:v]{vf}[v];[v][1:v]overlay=0:0', '-frames:v', str(n), *ENC, out]
    else: args += ['-vf', vf, '-frames:v', str(n), *ENC, out]
    run(args)
def still(png, d, out, z0=1.0, z1=1.08, cx=.5, cy=.5, memory=False):
    n = round(d * FPS)
    vf = f"scale=2160:3840,zoompan=z='{z0}+({z1}-{z0})*on/{n}':x='iw*{cx}-iw/zoom*{cx}':y='ih*{cy}-ih/zoom*{cy}':d={n}:s=1080x1920:fps={FPS}"
    if memory:
        run(['ffmpeg', '-v', 'error', '-y', '-i', png, '-i', TAG, '-filter_complex', f'[0:v]{vf},eq=saturation=.72,vignette=PI/4.2[v];[v][1:v]overlay=0:0', '-frames:v', str(n), *ENC, out])
    else: run(['ffmpeg', '-v', 'error', '-y', '-i', png, '-vf', vf, '-frames:v', str(n), *ENC, out])
def frames(src, n, start=0):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', src, '-vf', f'trim=start_frame={start}', '-frames:v', str(n), '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, 1920, 1080, 3)
def lens(a_src, b_src, out, n=15, cx=540, cy=900):
    A = frames(a_src, n, start=round(dur(a_src) * FPS) - n); Bf = frames(b_src, n)
    yy, xx = np.mgrid[0:1920, 0:1080]; d = np.hypot(xx - cx, yy - cy)
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1080x1920', '-r', str(FPS), '-i', '-', *ENC, out], stdin=subprocess.PIPE)
    for i in range(n):
        k = (i + 1) / n; k = k * k * (3 - 2 * k); Rr = 30 + k * 2250
        m = np.clip((Rr - d) / 3, 0, 1)[..., None]; im = Image.fromarray((A[min(i, len(A) - 1)] * (1 - m) + Bf[i] * m).astype(np.uint8)); dr = ImageDraw.Draw(im)
        if 30 < Rr < 2300: dr.ellipse([cx - Rr, cy - Rr, cx + Rr, cy + Rr], outline=(255, 178, 36), width=int(14 * (1 - k) + 4))
        p.stdin.write(im.tobytes())
    p.stdin.close(); assert p.wait() == 0
W1 = {'en': dict(come=8.24, so=4.32), 'te': dict(come=8.88, so=4.16)}[L]
J, V3GAP = 5.6, {'en': 3.2, 'te': 2.9}[L]
T = {}; P = []; t = 0.0
def add(name, d): global t; T[name] = (r30(t), r30(t + d)); t = r30(t + d); P.append(name)
# 1 — the problem, first frame
still(f'{OP}/phone_maps_{L}.png', 1.5, f'{S}/h1.mp4', 1.0, 1.07, .5, .3); add('h1', 1.5)
clip(f'{PR}/C4.mp4', 0.0, 1.9, f'{S}/h2.mp4', (1.02, 1.06)); add('h2', 1.9)
rT = .25
# 2 — "EARLIER · 6:00 AM": alarm → STOP → shirt → keys → door (a connected memory, sounds carry the rhythm)
fb0 = t
clip(f'{PR}/C1.mp4', 5.0, .8, f'{S}/f1.mp4', (1.04, 1.07), memory=True); add('f1', .8)
still(f'{OP}/phone_alarm_{L}.png', .55, f'{S}/f2.mp4', 1.02, 1.06, .5, .6, memory=True); add('f2', .55)
clip(f'{PR}/C2.mp4', .6, .7, f'{S}/f3.mp4', (1.0, 1.03), memory=True); add('f3', .7)
clip(f'{PR}/C3.mp4', .2, .6, f'{S}/f4.mp4', memory=True); add('f4', .6)
clip(f'{PR}/C3.mp4', 5.7, .7, f'{S}/f5.mp4', memory=True); add('f5', .7)
# 3 — back in the car: the empty lane; the question; push into the red road; Reveal Lens on "Come"
car = t; n2 = r30(car + .3); so = n2 + W1['so']; come = r30(n2 + W1['come'])
clip(f'{PR}/C4.mp4', 5.0, so - t, f'{S}/q1.mp4', (1.02, 1.08)); add('q1', so - t)
still(f'{OP}/phone_maps_{L}.png', come - t, f'{S}/q2.mp4', 1.05, 1.55, .7, .6); add('q2', come - t)
cityD = dur(CITY); lens(f'{S}/q2.mp4', CITY, f'{S}/lens.mp4', cx=760, cy=1150)
run(['ffmpeg', '-v', 'error', '-y', '-i', CITY, '-vf', 'trim=start_frame=15,setpts=PTS-STARTPTS', *ENC, f'{S}/city.mp4'])
add('lens', .5); add('city', cityD - .5)
END = t; c0 = T['lens'][0]
open(f'{S}/list.txt', 'w').write(''.join(f"file '{S}/{p}.mp4'\n" for p in P))
run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{S}/list.txt', '-c', 'copy', f'{S}/video.mp4'])
# ---------- sound ----------
N = int(END * SR) + SR; mix = np.zeros(N)
def load(p):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).astype(float)
db = lambda x: 10 ** (x / 20)
def put(y, at, g=0.0, fi=.01, fo=.05, a=0.0, z=None):
    y = y[int(a * SR):int(z * SR) if z else None] * db(g); n = len(y); e = np.ones(n); fa = int(fi * SR); fb = int(fo * SR)
    if fa: e[:fa] = np.linspace(0, 1, fa)
    if fb: e[-fb:] *= np.linspace(1, 0, fb)
    i = int(at * SR); j = min(N, i + n); mix[i:j] += (y * e)[:j - i]
def bed(y, a, z, g, fi=.6, fo=.8):
    n = int((z - a) * SR); put(np.tile(y, n // len(y) + 2)[:n], a, g, fi, fo)
def ramp(y, a, z, g0, g1, fo=.3):   # a bed whose level glides from g0 to g1 dB
    n = int((z - a) * SR); yy = np.tile(y, n // len(y) + 2)[:n] * db(np.linspace(g0, g1, n)); put(yy, a, 0, .3, fo)
norm = lambda y, pk=-3: y / (np.abs(y).max() + 1e-9) * db(pk)
dawn, jam, kd = norm(load(f'{SX}/colony_dawn.mp3')), norm(load(f'{SX}/traffic_jam.mp3')), norm(load(f'{SX}/keys_door.mp3'))
put(norm(load(f'{SX}/nav_alert.mp3')), 0.0, -10)                                   # the problem lands on frame 1
bed(dawn, 0, fb0, -36, .2, .2)
put(norm(load(f'{SX}/alarm.mp3')), fb0, -12, .02, .03, z=T['f2'][1] - .1 - fb0)       # rings → he taps STOP
put(kd, T['f4'][0] - .05, -9, .005, .1, a=.1, z=1.0)                                  # keys off the hook
put(kd, T['f5'][1] - .45, -9, .005, .2, a=2.75)                                       # the door clicks shut
put(norm(load(f'{SX}/car_door_belt.mp3')), car - .25, -10)                          # car door + belt bridge back to the car
bed(dawn, car, T['q2'][1], -33, .3, .3)
bed(dawn, c0, c0 + 3.9, -27, .2, .6)                                                 # the shop street at dawn
ramp(jam, c0 + 3.7, c0 + J, -34, -17, .01)                                           # traffic grows on the main road …
bed(jam, c0 + J, c0 + 12.0, -14, .02, .5)                                            # … full on the cut to the jam
ramp(jam, c0 + 11.9, END, -30, -30, .4)                                              # muffled inside the car
put(norm(load(f'{VO}/{L}_R.mp3'), -1), rT, 0, .005, .03)
put(norm(load(f'{VO}/{L}_V1.mp3'), -1), n2, 0, .005, .03)
put(norm(load(f'{VO}/{L}_V2.mp3'), -1), c0 + J, 0, .005, .03)
put(norm(load(f'{VO}/{L}_V3.mp3'), -1), c0 + J + V3GAP, 0, .005, .03)
mix = mix[:int(END * SR)]; mix = mix / max(1, np.abs(mix).max() / db(-1))
sf.write(f'{S}/mix.wav', np.stack([mix, mix], 1), SR)
out = f'{O2}/WHY_Maps_opening_v3_{L}.mp4'
run(['ffmpeg', '-v', 'error', '-y', '-i', f'{S}/video.mp4', '-i', f'{S}/mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-shortest', out])
json.dump(dict(T=T, rT=rT, n2=n2, come=come, J=c0 + J, end=END), open(f'{S}/plan.json', 'w'), indent=1)
print(out, round(END, 2), 'lens', c0, 'there-it-is', round(c0 + J, 2))
