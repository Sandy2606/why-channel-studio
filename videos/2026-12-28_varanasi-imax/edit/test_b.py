"""Test B: 10 s zero-credit motion test of the central reveal (lines 7-8), 24 fps, 1080x1920.
  python3 test_b.py render START END   render battlefield frames START..END-1 into /tmp/vr/tb/
  python3 test_b.py compose            grade, composite into the theatre surround, caption, mix library sounds, encode
Timeline (s): 0-2 push-in (camera z -1.2 -> 0, eases to a stop) | 3.0-4.0 sword raise | 5.5-6.0 pause |
6.0-6.9 frame opens 2.39 -> 1.43 with the camera locked | 6.7-8.5 army raises weapons (staggered) | hold to 10.
"""
import sys, os, subprocess, numpy as np, cv2
sys.path.insert(0, os.path.dirname(__file__))
import grade as g
from compose import label
from PIL import Image, ImageDraw, ImageFont

FPS, N = 24, 240
R = "/tmp/vr"; TB = f"{R}/tb"; os.makedirs(TB, exist_ok=True)
REPO = "/home/claude/why-channel-studio"
VID = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W, H, BAND, Y0, SPP = 1080, 1049, (210, 838), 296, 12


def ss(x): x = min(max(x, 0.0), 1.0); return x * x * (3 - 2 * x)
def sst(x): x = min(max(x, 0.0), 1.0); return x * x * x * (x * (6 * x - 15) + 10)


def params(i):
    t = i / FPS
    x = min(max(t / 2.0, 0), 1)
    return dict(t=t, push=1.2 * (1 - x) ** 3, up=ss(t - 3.0), army=min(max((t - 6.7) / 1.8, 0), 1), e=sst((t - 6.0) / 0.9))


def render(a, b):
    for i in range(a, b):
        out = f"{TB}/f{i:04d}.raw"
        if os.path.exists(out): continue
        p = params(i); full = p["t"] >= 6.0
        env = dict(os.environ, VARA_CROP="1", VARA_T=f"{p['t']:.4f}", VARA_PUSH=f"{p['push']:.5f}", VARA_UP=f"{p['up']:.4f}", VARA_ARMY=f"{p['army']:.4f}")
        subprocess.run(["/tmp/vara", "bt", str(W), str(H if full else BAND[1] - BAND[0]), str(SPP), out + ".tmp"], env=env, stderr=subprocess.DEVNULL, check=True)
        os.replace(out + ".tmp", out)


def tfont(px):
    f = ImageFont.truetype(f"{REPO}/brand/fonts/NotoSansTelugu.ttf", px, layout_engine=ImageFont.Layout.RAQM)
    try: f.set_variation_by_name(b"Black")
    except Exception: pass
    return f


def mfont(px):
    import glob
    f = ImageFont.truetype(glob.glob("/home/claude/**/Montserrat[[]wght[]].ttf", recursive=True)[0], px)
    try: f.set_variation_by_name(b"SemiBold")
    except Exception: pass
    return f


CAPS = [(0.15, 2.0, ["అంతమందితో వీడొక్కడు", "ఎట్లా కొట్లాడతాడు?"]),
        (2.1, 5.45, ["మరి వీడు కత్తి పైకెత్తి...", "సిగ్నల్ ఎవరికి ఇస్తున్నాడు?"])]


def caption(im, lines):
    d = ImageDraw.Draw(im); f = tfont(84)
    for k, s in enumerate(lines):
        y = 1446 - 52 + k * 112
        d.text((540, y), s, font=f, fill=(255, 255, 255), anchor="mm", stroke_width=7, stroke_fill=(0, 0, 0))


def compose(only=None):
    p1 = g.to8(g.grade(g.load(f"{R}/th_b1.raw", 1080, 1920), 1.1, 0, .1, 0, 2, .5)).astype(np.float32)
    p2 = g.to8(g.grade(g.load(f"{R}/th_b2.raw", 1080, 1920), 1.25, 0, .1, 0, 2, .5)).astype(np.float32)
    m = np.fromfile(f"{R}/th_b2_m.raw", np.float32).reshape(1920, 1080)[..., None]
    os.makedirs(f"{TB}/png", exist_ok=True)
    for i in (only or range(N)):
        p = params(i); t, e = p["t"], p["e"]
        raw = np.fromfile(f"{TB}/f{i:04d}.raw", np.float32)
        can = np.zeros((H, W, 3), np.float32)
        if raw.size == W * H * 3: can[:] = raw.reshape(H, W, 3)
        else: can[BAND[0]:BAND[1]] = raw.reshape(BAND[1] - BAND[0], W, 3)
        pic = g.to8(g.grade(can, 1.4, .15, .15, 0, 1000 + i, 1.0))
        top, bot = round(BAND[0] * (1 - e)), round(BAND[1] + (H - BAND[1]) * e)
        pic[:top] = 0; pic[bot:] = 0
        plate = p1 * (1 - e) + p2 * e
        scr = np.zeros((1920, 1080, 3), np.float32); scr[Y0:Y0 + H] = pic
        out = (plate * (1 - m) + scr * m).clip(0, 255).astype(np.uint8)
        out = label(out, "మన ఉదాహరణ · వారణాసి సీన్ కాదు", 200)
        im = Image.fromarray(out); d = ImageDraw.Draw(im)
        d.text((1040, 262), "ENLARGED VIEW · NOT TO SCALE", font=mfont(24), fill=(255, 240, 206), anchor="rm")
        for a, b, lines in CAPS:
            if a <= t < b: caption(im, lines)
        cv2.imwrite(f"{TB}/png/{i:04d}.png", cv2.cvtColor(np.asarray(im), cv2.COLOR_RGB2BGR))
    if only: return
    # temporary sound from the library (war cry and sword ring still to be supplied)
    S = f"{REPO}/sfx"
    mix = (f'ffmpeg -y -loglevel error -i {S}/wind_ambience.wav -i {S}/heartbeat_slow.wav -i {S}/riser.wav -i {S}/impact_trailer.wav -i {S}/amb/drums.mp3 -i {S}/wind_ambience.wav '
           '-filter_complex "'
           '[0]atrim=0:5.5,afade=t=in:d=0.4,afade=t=out:st=5.2:d=0.3,volume=0.55[w];'
           '[1]atrim=0:3.5,adelay=2000|2000,volume=0.7[h];'
           '[2]atrim=0:2.53,afade=t=out:st=2.43:d=0.1,adelay=2970|2970,volume=0.8[r];'
           '[3]atrim=start=0.86,asetpts=PTS-STARTPTS,adelay=5930|5930,volume=0.95[i];'
           '[4]atrim=0:4,afade=t=out:st=3.4:d=0.6,adelay=6050|6050,volume=0.9[d];'
           '[5]atrim=20:24,afade=t=in:d=0.5,adelay=6000|6000,volume=0.35[w2];'
           '[w][h][r][i][d][w2]amix=inputs=6:normalize=0,atrim=0:10,alimiter=limit=0.75:level=0[a]" '
           f'-map "[a]" -ar 48000 -ac 2 {TB}/audio.wav')
    subprocess.run(mix, shell=True, check=True)
    out = f"{VID}/tests/test_B_reveal.mp4"; os.makedirs(os.path.dirname(out), exist_ok=True)
    subprocess.run(f"ffmpeg -y -loglevel error -framerate {FPS} -i {TB}/png/%04d.png -i {TB}/audio.wav -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p "
                   f"-c:a aac -b:a 192k -shortest -movflags +faststart {out}", shell=True, check=True)
    print(out)


if __name__ == "__main__":
    if sys.argv[1] == "render": render(int(sys.argv[2]), int(sys.argv[3]))
    elif sys.argv[1] == "preview": compose([int(x) for x in sys.argv[2:]])
    else: compose()
