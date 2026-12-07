"""Maps traffic — full Short (user approved sample4 Dec 7: "Go ahead"). python3 compose_full.py <lang>
Cold open (Maps +15 MIN, nav alert, his reaction) → "EARLIER · 6:00 AM" flashback (alarm, shirt, keys, door) → the empty lane with
the question → the enlarged map → Reveal Lens on "Come, let's follow that red line" → city4 (route, driver's eye, top-down jam,
one car, its phone, 40 vs 8 km/h, many phones, the road turns red, reports) → tail.js part 1 (prediction, Berlin 2020 recreation)
→ C5 (he takes the faster route; E1) → tail.js part 2 (E2 callback; the closing line + CTA are added by finalize.py).
Writes /home/claude/maps/full/: full_<L>.mp4 (silent picture), plan, caps, cues, bed/voice wavs per platform.
Footage stays in /home/claude/private_refs/maps (never in the repo)."""
import sys, subprocess, os, json, numpy as np, soundfile as sf
from PIL import Image, ImageDraw
L = sys.argv[1]; FPS, SR = 30, 48000
PR, OP, O2, VO, SX, LIB, FU = ('/home/claude/private_refs/maps', '/home/claude/maps/opening', '/home/claude/maps/opening2', '/home/claude/maps/voice',
                               '/home/claude/maps/sfx', '/home/claude/why-channel-studio/sfx', '/home/claude/maps/full')
MED = '/home/claude/why-channel-studio/pipeline/why_engine/productions/maps/media'
B = json.load(open(f'{MED}/beats_maps.json'))[L]; BT = json.load(open(f'{MED}/beats_tail.json'))[L]
CITY, TAIL = f'/home/claude/maps/sample4/city_{L}.mp4', f'{FU}/tail_{L}.mp4'
S = f'{FU}/work_{L}'; os.makedirs(S, exist_ok=True)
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
    if memory: run(['ffmpeg', '-v', 'error', '-y', '-i', png, '-i', TAG, '-filter_complex', f'[0:v]{vf},eq=saturation=.72,vignette=PI/4.2[v];[v][1:v]overlay=0:0', '-frames:v', str(n), *ENC, out])
    else: run(['ffmpeg', '-v', 'error', '-y', '-i', png, '-vf', vf, '-frames:v', str(n), *ENC, out])
def seg(src, a, b, out):   # frame-exact piece of a 30 fps render
    run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-vf', f'trim=start_frame={round(a * FPS)}:end_frame={round(b * FPS)},setpts=PTS-STARTPTS', *ENC, out])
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
def xfade(a_src, b_src, out, n=12):   # short dissolve, kept inside one file
    A = frames(a_src, n, start=round(dur(a_src) * FPS) - n); Bf = frames(b_src, n)
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1080x1920', '-r', str(FPS), '-i', '-', *ENC, out], stdin=subprocess.PIPE)
    for i in range(n): k = (i + 1) / (n + 1); p.stdin.write((A[i] * (1 - k) + Bf[i] * k).astype(np.uint8).tobytes())
    p.stdin.close(); assert p.wait() == 0
QD, E1D = dur(f'{VO}/{L}_Q.mp3'), dur(f'{VO}/{L}_E1.mp3')
T = {}; P = []; t = 0.0
def add(name, d): global t; T[name] = (r30(t), r30(t + d)); t = r30(t + d); P.append(name)
# 1 — the problem, first frame; his reaction
still(f'{OP}/phone_maps_lit_{L}.png', 1.5, f'{S}/h1.mp4', 1.0, 1.07, .5, .3); add('h1', 1.5)
clip(f'{PR}/C4.mp4', 0.0, 1.9, f'{S}/h2.mp4', (1.02, 1.06)); add('h2', 1.9)
rT = .25
# 2 — "EARLIER · 6:00 AM" flashback
fb0 = t
clip(f'{PR}/C1.mp4', 5.0, .8, f'{S}/f1.mp4', (1.04, 1.07), memory=True); add('f1', .8)
still(f'{OP}/phone_alarm_{L}.png', .55, f'{S}/f2.mp4', 1.02, 1.06, .5, .6, memory=True); add('f2', .55)
clip(f'{PR}/C2.mp4', .6, .7, f'{S}/f3.mp4', (1.0, 1.03), memory=True); add('f3', .7)
clip(f'{PR}/C3.mp4', .2, .6, f'{S}/f4.mp4', memory=True); add('f4', .6)
clip(f'{PR}/C3.mp4', 5.7, .7, f'{S}/f5.mp4', memory=True); add('f5', .7)
# 3 — back in the car: the empty lane while the question is asked, then the enlarged map, then the lens
car = t; qT = r30(car + .3)
clip(f'{PR}/C4.mp4', 5.4, 2.3, f'{S}/a.mp4', (1.02, 1.06)); add('a', 2.3)
bd = qT + QD + .35 - t
still(f'{OP}/map_full_{L}.png', bd, f'{S}/b.mp4', 1.0, 1.35, .7, .55); add('b', bd)
lens(f'{S}/b.mp4', CITY, f'{S}/lens.mp4', cx=760, cy=1060)
cityD = dur(CITY) - .8; seg(CITY, .5, cityD, f'{S}/city.mp4'); add('lens', .5); add('city', cityD - .5)   # drop the static map hold (QC freeze)
c0 = T['lens'][0]
# 4 — prediction + Berlin (tail part 1), hard cut from the city's map to the tail's map (same map identity)
t1 = t; seg(TAIL, 0, BT['Bend'], f'{S}/t1.mp4'); add('t1', BT['Bend'])
# 5 — C5: he takes the faster route (E1), dissolve in from the Berlin street
c5d = r30(max(6.4, E1D + .9))
clip(f'{PR}/C5.mp4', 0.0, min(c5d, 6.55), f'{S}/c5raw.mp4', (1.0, 1.05))
if c5d > 6.55: c5d = 6.55
xfade(f'{S}/t1.mp4', f'{S}/c5raw.mp4', f'{S}/x1.mp4', 12)
seg(f'{S}/c5raw.mp4', 12 / FPS, c5d, f'{S}/c5.mp4')
# the dissolve replaces the last 12 frames of t1
seg(TAIL, 0, BT['Bend'] - 12 / FPS, f'{S}/t1.mp4'); T['t1'] = (t1, r30(t1 + BT['Bend'] - 12 / FPS)); t = T['t1'][1]
add('x1', 12 / FPS); c5t = T['x1'][0]; add('c5', c5d - 12 / FPS)
# 6 — tail part 2: the E2 callback and the closing scene
e2s = BT['E2'] - .05; t2 = t; seg(TAIL, e2s, BT['end'], f'{S}/t2.mp4'); add('t2', BT['end'] - e2s)
END = t; e2T = t2 + .05; CL = r30(e2T + BT['E2d'] + .5)
open(f'{S}/list.txt', 'w').write(''.join(f"file '{S}/{p}.mp4'\n" for p in P))
run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{S}/list.txt', '-c', 'copy', f'{FU}/full_{L}.mp4'])
# ---------- voice timeline ----------
VOX = [('R', rT), ('Q', qT), ('F', c0)] + [(k, c0 + B[k]) for k in ('D', 'V2', 'A', 'S1', 'S2', 'S3', 'S4')] + \
      [('P1', t1 + BT['P1']), ('P2', t1 + BT['P2']), ('B1', t1 + BT['B1']), ('B2', t1 + BT['B2']), ('E1', c5t + .45), ('E2', e2T)]
N = int(END * SR); amb = np.zeros(N); vox = np.zeros(N)
def load(p, ch=1):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', str(ch), '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    y = np.frombuffer(raw, np.float32).astype(float); return y if ch == 1 else y.reshape(-1, ch)
db = lambda x: 10 ** (x / 20)
def put(buf, y, at, g=0.0, fi=.01, fo=.05, a=0.0, z=None):
    y = y[int(a * SR):int(z * SR) if z else None] * db(g); n = len(y); e = np.ones(n); fa, fb = int(fi * SR), int(fo * SR)
    if fa: e[:fa] = np.linspace(0, 1, fa)
    if fb: e[-fb:] *= np.linspace(1, 0, fb)
    i = int(at * SR); j = min(N, i + n)
    if j > i: buf[i:j] += (y * e)[:j - i]
def bed(y, a, z, g0, g1=None, fi=.3, fo=.4):
    n = int((z - a) * SR); yy = np.tile(y, n // len(y) + 2)[:n] * db(np.linspace(g0, g0 if g1 is None else g1, n)); put(amb, yy, a, 0, fi, fo)
norm = lambda y, pk=-3: y / (np.abs(y).max() + 1e-9) * db(pk)
for k, at in VOX: put(vox, norm(load(f'{VO}/{L}_{k}.mp3'), -1), at, 0, .005, .03)
dawn, jam, kd = norm(load(f'{SX}/colony_dawn.mp3')), norm(load(f'{SX}/traffic_jam.mp3')), norm(load(f'{SX}/keys_door.mp3'))
put(amb, norm(load(f'{SX}/nav_alert.mp3')), 0.0, -10)                                     # the problem lands on frame 1
bed(dawn, 0, fb0, -36, None, .2, .2)
put(amb, norm(load(f'{SX}/alarm.mp3')), fb0, -12, .02, .03, z=T['f2'][1] - .1 - fb0)       # rings → STOP
put(amb, kd, T['f4'][0] - .05, -9, .005, .1, a=.1, z=1.0)                                  # keys
put(amb, kd, T['f5'][1] - .45, -9, .005, .2, a=2.75)                                       # door
put(amb, norm(load(f'{SX}/car_door_belt.mp3')), car - .25, -10)                           # car door + belt
bed(dawn, car, c0, -33, None, .3, .3)
bed(dawn, c0, c0 + B['D'] + .2, -30)
bed(jam, c0 + B['D'], c0 + B['V2'], -36, -18, .2, .01)
bed(jam, c0 + B['V2'], c0 + B['A'] + 1.0, -13, None, .01, .3)                              # full on "There it is!"
bed(jam, c0 + B['A'] + 1.0, c0 + B['S4'] + .6, -25, None, .3, .2)
bed(jam, c0 + B['S4'] + .6, c0 + B['S4r'], -25, -42, .01, .4)
D0 = B['S3u'] - .15; D1 = max(B['S3n'] + .9, D0 + 2.6); tick = norm(load(f'{LIB}/tick.wav'))
for k in range(1, 11): put(amb, tick, c0 + D0 + (D1 - D0) * k / 10, -17)
bed(dawn, c5t, T['c5'][1], -31, None, .4, .4)                                              # the lane again, car pulls away
bed(jam, T['t2'][0], T['t2'][0] + BT['E2know'] + 1.2, -40, -30, .4, .6)                    # the red road, from far
# ---------- music: ducked under the voice, in from the lens, resolving at the end ----------
mu = load('/home/claude/why-channel-studio/music/before_the_world_wakes.mp3', 2)
mu = np.tile(mu, (N // len(mu) + 2, 1))[:N] if len(mu) < N else mu[:N]
fade = np.clip((np.arange(N) / SR - (c0 - .3)) / 1.2, 0, 1); fade *= np.clip((END - np.arange(N) / SR) / .8, 0, 1)
json.dump(dict(T=T, c0=c0, t1=t1, c5=c5t, t2=t2, e2=e2T, cl=CL, end=END, vox=VOX), open(f'{FU}/plan_{L}.json', 'w'), indent=1)
for plat in ('yt', 'ig'):
    clv = load(f'/home/claude/bag/work/voice_cl_{L}_{plat}.wav'); v = vox.copy(); put(v, clv, CL, 0, .005, .03)
    voice = np.stack([v, v], 1); k = int(.25 * SR); env = np.convolve(np.abs(v), np.ones(k) / k, 'same'); g = .2 - .13 * np.clip(env / .04, 0, 1)
    out = voice + np.stack([amb, amb], 1) + mu * (g * fade)[:, None]
    sf.write(f'{FU}/bed_{L}_{plat}.wav', np.clip(out, -1, 1), SR); sf.write(f'{FU}/voice_{L}_{plat}.wav', voice, SR)
json.dump({'start': 0, 'dur': END, 'cues': []}, open(f'{FU}/cues_{L}.json', 'w'))
run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'caps_full.py'), L])
print(L, 'END', round(END, 2), 'CL', CL, 'c0', c0, 't1', t1, 'c5', c5t, 't2', t2)
