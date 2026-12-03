"""Maps traffic — focused sample v4 (user Dec 2, 2nd review): question over the empty lane + the enlarged Maps screen → Reveal Lens on
"Come, let's follow that red line" → city4 (overhead route + 2 km, one driver's-eye shot, top-down jam reveal on "There it is!",
into one car and its phone, location → many phones → the 40 vs 8 km/h demonstration → the road turns red → the map, reports).
python3 compose_city4.py <lang>  → /home/claude/maps/sample4/WHY_Maps_sample4_<lang>.mp4"""
import sys, subprocess, os, json, numpy as np, soundfile as sf
from PIL import Image, ImageDraw
L = sys.argv[1]; FPS, SR = 30, 48000
PR, OP, VO, SX, LIB, O4 = '/home/claude/private_refs/maps', '/home/claude/maps/opening', '/home/claude/maps/voice', '/home/claude/maps/sfx', '/home/claude/why-channel-studio/sfx', '/home/claude/maps/sample4'
B = json.load(open('/home/claude/why-channel-studio/pipeline/why_engine/productions/maps/media/beats_maps.json'))[L]
CITY = f'{O4}/city_{L}.mp4'; S = f'{O4}/work_{L}'; os.makedirs(S, exist_ok=True)
ENC = ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', '-pix_fmt', 'yuv420p', '-r', str(FPS), '-an']
FILM = "scale=1097:1920:flags=lanczos,crop=1080:1920,setsar=1"
run = lambda a: subprocess.run(a, check=True)
r30 = lambda x: round(x * FPS) / FPS
def dur(p): return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p], capture_output=True, text=True).stdout)
def clip(src, ss, d, out, push=(1, 1)):
    n = round(d * FPS); z0, z1 = push
    run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{ss:.3f}', '-i', src, '-vf', f"{FILM},fps={FPS},scale=w='trunc(1080*({z0}+({z1}-{z0})*n/{n})/2)*2':h=-2:eval=frame,crop=1080:1920", '-frames:v', str(n), *ENC, out])
def still(png, d, out, z0, z1, cx, cy):
    n = round(d * FPS)
    run(['ffmpeg', '-v', 'error', '-y', '-i', png, '-vf', f"scale=2160:3840,zoompan=z='{z0}+({z1}-{z0})*on/{n}':x='iw*{cx}-iw/zoom*{cx}':y='ih*{cy}-ih/zoom*{cy}':d={n}:s=1080x1920:fps={FPS}", '-frames:v', str(n), *ENC, out])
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
QD = dur(f'{VO}/{L}_Q.mp3')
T = {}; P = []; t = 0.0
def add(name, d): global t; T[name] = (r30(t), r30(t + d)); t = r30(t + d); P.append(name)
q0 = .2
clip(f'{PR}/C4.mp4', 5.4, 2.3, f'{S}/a.mp4', (1.02, 1.06)); add('a', 2.3)                       # the empty lane (no repeated car shots)
still(f'{OP}/map_full_{L}.png', q0 + QD + .35 - t, f'{S}/b.mp4', 1.0, 1.35, .7, .55); add('b', q0 + QD + .35 - t)   # the enlarged map, push into the red line
lens(f'{S}/b.mp4', CITY, f'{S}/lens.mp4', cx=760, cy=1060)
run(['ffmpeg', '-v', 'error', '-y', '-i', CITY, '-vf', 'trim=start_frame=15,setpts=PTS-STARTPTS', *ENC, f'{S}/city.mp4'])
cd_ = dur(CITY); add('lens', .5); add('city', cd_ - .5)
END = t; c0 = T['lens'][0]
open(f'{S}/list.txt', 'w').write(''.join(f"file '{S}/{p}.mp4'\n" for p in P))
run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{S}/list.txt', '-c', 'copy', f'{S}/video.mp4'])
# ---------- sound ----------
N = int(END * SR) + SR; mix = np.zeros(N)
def load(p):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).astype(float)
db = lambda x: 10 ** (x / 20)
def put(y, at, g=0.0, fi=.01, fo=.05):
    y = y * db(g); n = len(y); e = np.ones(n); fa, fb = int(fi * SR), int(fo * SR)
    if fa: e[:fa] = np.linspace(0, 1, fa)
    if fb: e[-fb:] *= np.linspace(1, 0, fb)
    i = int(at * SR); j = min(N, i + n); mix[i:j] += (y * e)[:j - i]
def bed(y, a, z, g0, g1=None, fi=.3, fo=.4):
    n = int((z - a) * SR); yy = np.tile(y, n // len(y) + 2)[:n] * db(np.linspace(g0, g0 if g1 is None else g1, n)); put(yy, a, 0, fi, fo)
norm = lambda y, pk=-3: y / (np.abs(y).max() + 1e-9) * db(pk)
dawn, jam = norm(load(f'{SX}/colony_dawn.mp3')), norm(load(f'{SX}/traffic_jam.mp3'))
bed(dawn, 0, c0, -32)
bed(dawn, c0, c0 + B['D'] + .2, -30)                                   # the city from above: quiet morning
bed(jam, c0 + B['D'], c0 + B['V2'], -36, -18, .2, .01)                  # the drive: traffic grows …
bed(jam, c0 + B['V2'], c0 + B['A'] + 1.0, -13, None, .01, .3)           # … full on "There it is!"
bed(jam, c0 + B['A'] + 1.0, c0 + B['S4'] + .6, -25, None, .3, .2)       # under the explanation
bed(jam, c0 + B['S4'] + .6, c0 + B['S4r'], -25, -42, .01, .4)           # the city becomes the map
D0 = B['S3u'] - .15; D1 = max(B['S3n'] + .9, D0 + 2.6)
tick = norm(load(f'{LIB}/tick.wav'))
for k in range(1, 11): put(tick, c0 + D0 + (D1 - D0) * k / 10, -17)    # one tick per (sped-up) second of the demonstration
put(norm(load(f'{VO}/{L}_Q.mp3'), -1), q0, 0, .005, .03)
for k, at in (('F', 0), ('D', B['D']), ('V2', B['V2']), ('A', B['A']), ('S1', B['S1']), ('S2', B['S2']), ('S3', B['S3']), ('S4', B['S4'])):
    put(norm(load(f'{VO}/{L}_{k}.mp3'), -1), c0 + at, 0, .005, .03)
mix = mix[:int(END * SR)]; mix = mix / max(1, np.abs(mix).max() / db(-1))
sf.write(f'{S}/mix.wav', np.stack([mix, mix], 1), SR)
out = f'{O4}/WHY_Maps_sample4_{L}.mp4'
run(['ffmpeg', '-v', 'error', '-y', '-i', f'{S}/video.mp4', '-i', f'{S}/mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-shortest', out])
json.dump(dict(T=T, c0=c0, end=END, beats={k: round(c0 + v, 2) for k, v in B.items()}), open(f'{S}/plan.json', 'w'), indent=1)
print(out, round(END, 2), 'lens', c0)
