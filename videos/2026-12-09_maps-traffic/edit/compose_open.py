"""Maps traffic — connected opening preview per language: python3 compose_open.py <lang>
Bedroom (C1, alarm insert) → N1 over getting ready (C2) and keys/door (C3) → car (C4): door + belt, nav alert, Maps insert
(+15 min, the real OSM route) with Sandeep's reaction R → his face, the look-out at the empty lane, N2 → push into the phone's
red jam → WHY? Reveal Lens on "Come, let's find out" → the code-built OSM city sample (street journey → jam → phone → pins → map).
Footage + face-based frames live in /home/claude/private_refs/maps (never in the repo). Writes /home/claude/maps/opening/WHY_Maps_opening_<lang>.mp4"""
import sys, subprocess, os, json, numpy as np, soundfile as sf
from PIL import Image, ImageDraw
L = sys.argv[1]; FPS, SR = 30, 48000
PR, OP, VO, SX, LIB = '/home/claude/private_refs/maps', '/home/claude/maps/opening', '/home/claude/maps/voice', '/home/claude/maps/sfx', '/home/claude/why-channel-studio/sfx'
CITY = f'/home/claude/maps/sample2/city_{L}.mp4' if os.path.exists(f'/home/claude/maps/sample2/city_{L}.mp4') else '/home/claude/maps/sample2/city_en.mp4'
S = f'{OP}/work_{L}'; os.makedirs(S, exist_ok=True)
ENC = ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', '-pix_fmt', 'yuv420p', '-r', str(FPS), '-an']
FILM = "scale=1097:1920:flags=lanczos,crop=1080:1920,setsar=1"
run = lambda a: subprocess.run(a, check=True)
r30 = lambda x: round(x * FPS) / FPS
def dur(p): return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p], capture_output=True, text=True).stdout)
def clip(src, ss, d, out, push=(1, 1)):
    n = round(d * FPS); z0, z1 = push
    vf = f"{FILM},fps={FPS},scale=w='trunc(1080*({z0}+({z1}-{z0})*n/{n})/2)*2':h=-2:eval=frame,crop=1080:1920"
    run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{ss:.3f}', '-i', src, '-vf', vf, '-frames:v', str(n), *ENC, out])
def still(png, d, out, z0=1.0, z1=1.08, cx=.5, cy=.5):
    n = round(d * FPS)
    vf = (f"scale=2160:3840,zoompan=z='{z0}+({z1}-{z0})*on/{n}':x='iw*{cx}-iw/zoom*{cx}':y='ih*{cy}-ih/zoom*{cy}':d={n}:s=1080x1920:fps={FPS}")
    run(['ffmpeg', '-v', 'error', '-y', '-i', png, '-vf', vf, '-frames:v', str(n), *ENC, out])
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
VD = {k: dur(f'{VO}/{L}_{k}.mp3') for k in ('N1', 'R', 'N2')}
COME = {'en': 8.96, 'te': 10.56}[L]          # "Come, let's find out" / "రండి, చూద్దాం" inside N2 (ElevenLabs word timings)
SO = {'en': 4.64, 'te': 5.84}[L]             # "So how does…" / "మరి…"
# ---------- timeline ----------
T = {}; P = []; t = 0.0
def add(name, d): global t; T[name] = (r30(t), r30(t + d)); t = r30(t + d); P.append(name)
clip(f'{PR}/C1.mp4', 0, 5.2, f'{S}/a1.mp4', (1, 1.04)); add('a1', 5.2)
still(f'{OP}/phone_alarm_{L}.png', 1.3, f'{S}/a2.mp4', 1.0, 1.06, .5, .55); add('a2', 1.3)
clip(f'{PR}/C1.mp4', 6.9, 1.1, f'{S}/a3.mp4', (1.04, 1.06)); add('a3', 1.1)
n1 = t + .1
clip(f'{PR}/C2.mp4', 0, 3.0, f'{S}/b1.mp4', (1, 1.05)); add('b1', 3.0)
clip(f'{PR}/C3.mp4', 0, 2.2, f'{S}/b2.mp4'); add('b2', 2.2)
clip(f'{PR}/C3.mp4', 4.6, 1.9, f'{S}/b3.mp4'); add('b3', 1.9)
car = t
clip(f'{PR}/C4.mp4', 0, 1.4, f'{S}/c1.mp4', (1, 1.02)); add('c1', 1.4)
still(f'{OP}/phone_maps_{L}.png', 2.6, f'{S}/c2.mp4', 1.0, 1.12, .5, .3); add('c2', 2.6)
rT = T['c2'][0] + .4; n2 = r30(rT + VD['R'] + .6)
so = n2 + SO; come = r30(n2 + COME)
clip(f'{PR}/C4.mp4', 1.4, so - t, f'{S}/c3.mp4', (1.02, 1.07)); add('c3', so - t)
still(f'{OP}/phone_maps_{L}.png', come - t, f'{S}/c4.mp4', 1.05, 1.55, .7, .6); add('c4', come - t)
cityD = dur(CITY); lens(f'{S}/c4.mp4', CITY, f'{S}/lens.mp4', cx=760, cy=1150)
run(['ffmpeg', '-v', 'error', '-y', '-i', CITY, '-vf', 'trim=start_frame=15,setpts=PTS-STARTPTS', *ENC, f'{S}/city.mp4'])
add('lens', .5); add('city', cityD - .5)
END = t
open(f'{S}/list.txt', 'w').write(''.join(f"file '{S}/{p}.mp4'\n" for p in P))
run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{S}/list.txt', '-c', 'copy', f'{S}/video.mp4'])
# ---------- sound ----------
N = int(END * SR) + SR; mix = np.zeros(N)
def load(p):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).astype(float)
def db(x): return 10 ** (x / 20)
def put(y, at, g=0.0, fi=.01, fo=.05, dmax=None):
    if dmax: y = y[:int(dmax * SR)]
    y = y * db(g); n = len(y); e = np.ones(n); a = int(fi * SR); b = int(fo * SR)
    if a: e[:a] = np.linspace(0, 1, a)
    if b: e[-b:] *= np.linspace(1, 0, b)
    i = int(at * SR); j = min(N, i + n); mix[i:j] += (y * e)[:j - i]
def bed(y, a, z, g, fi=.6, fo=.8):
    n = int((z - a) * SR); yy = np.tile(y, n // len(y) + 2)[:n]; put(yy, a, g, fi, fo)
def norm(y, peak=-3): return y / (np.abs(y).max() + 1e-9) * db(peak)
dawn, jam = norm(load(f'{SX}/colony_dawn.mp3')), norm(load(f'{SX}/traffic_jam.mp3'))
bed(dawn, 0, T['a1'][1], -26, .8, .4)                                   # outside the window, then muffled indoors
bed(dawn, T['a1'][1], T['b3'][1], -36, .3, .5)
put(norm(load(f'{SX}/alarm.mp3')), 2.6, -12, .05, .04, dmax=T['a2'][1] - .25 - 2.6)   # rings until he taps STOP
put(norm(load(f'{SX}/keys_door.mp3')), T['b2'][0] - .1, -11)
put(norm(load(f'{SX}/car_door_belt.mp3')), car - .15, -10)
bed(dawn, car, T['c4'][1], -34, .4, .3)                                  # quiet lane outside the car
put(norm(load(f'{SX}/nav_alert.mp3')), T['c2'][0] + .02, -12)
# city: lane birds → traffic swells as the camera reaches the jam (city t≈5.5–8) → muffled in the car (phone) → map
c0 = T['lens'][0]
bed(dawn, c0, c0 + 6.0, -27, .3, 1.5)
bed(jam, c0 + 4.5, c0 + 9.0, -15, 1.8, .3)
bed(jam, c0 + 9.0, c0 + 10.4, -27, .1, .3)
bed(jam, c0 + 10.4, c0 + 13.2, -18, .3, 1.4)
put(norm(load(f'{SX}/nav_alert.mp3')), c0 + 9.1, -18)
pin = norm(load(f'{LIB}/pin_push.wav'))
for k in range(5): put(pin, c0 + 10.55 + k * .26, -24 - k)
# voices
put(norm(load(f'{VO}/{L}_N1.mp3'), -1), n1, 0, .005, .03)
put(norm(load(f'{VO}/{L}_R.mp3'), -1), rT, 0, .005, .03)
put(norm(load(f'{VO}/{L}_N2.mp3'), -1), n2, 0, .005, .03)
mix = mix[:int(END * SR)]; mix = mix / max(1, np.abs(mix).max() / db(-1))
sf.write(f'{S}/mix.wav', np.stack([mix, mix], 1), SR)
out = f'{OP}/WHY_Maps_opening_{L}.mp4'
run(['ffmpeg', '-v', 'error', '-y', '-i', f'{S}/video.mp4', '-i', f'{S}/mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-shortest', out])
json.dump(dict(T=T, n1=n1, rT=rT, n2=n2, come=come, end=END), open(f'{S}/plan.json', 'w'), indent=1)
print(out, round(END, 2), 'come', come)
