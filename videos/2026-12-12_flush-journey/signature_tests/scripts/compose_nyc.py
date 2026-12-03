"""NYC signature sequence: Veo plate (ferry moving, clean underwater) + tracked hull sprite + code bubble wake."""
import cv2, numpy as np, subprocess, sys

SRC = "vid/nyc2.mp4"
OUT = sys.argv[1] if len(sys.argv) > 1 else "nyc_comp_silent.mp4"
W, H = 1080, 1920
cap = cv2.VideoCapture(SRC)
frames = []
while True:
    ok, f = cap.read()
    if not ok:
        break
    frames.append(f)
n = len(frames)

# --- track ferry (template from frame 0) ---
f0 = frames[0]
tx0, ty0, tx1, ty1 = 120, 362, 545, 470
tmpl = cv2.cvtColor(f0[ty0:ty1, tx0:tx1], cv2.COLOR_BGR2GRAY)
xs = []
prev = tx0
for f in frames:
    g = cv2.cvtColor(f[340:500], cv2.COLOR_BGR2GRAY)
    r = cv2.matchTemplate(g, tmpl, cv2.TM_CCOEFF_NORMED)
    _, _, _, loc = cv2.minMaxLoc(r)
    x = loc[0]
    if abs(x - prev) > 40:  # reject jumps
        x = prev
    xs.append(x)
    prev = x
xs = np.array(xs, float)
# smooth the track
k = 9
xs_s = np.convolve(np.pad(xs, k // 2, mode="edge"), np.ones(k) / k, mode="valid")
print("ferry x: start", xs_s[0], "end", xs_s[-1])

# --- hull sprite (cut from the hand-fixed still, 1152 wide) ---
spr = cv2.imread("hull_sprite.png", cv2.IMREAD_UNCHANGED)  # BGRA
s = W / 1152.0
spr = cv2.resize(spr, (int(spr.shape[1] * s), int(spr.shape[0] * s)), interpolation=cv2.INTER_AREA)
sh, sw = spr.shape[:2]
spr_rgb = spr[:, :, :3].astype(np.float32)
spr_a = (spr[:, :, 3:4].astype(np.float32) / 255.0)
ramp = np.clip(np.arange(sw) / 110.0, 0, 1)[None, :, None] ** 1.5
prop_x = int(128 * s)
wash = np.ones((1, sw, 1), np.float32); wash[:, :prop_x] = 0.55
spr_a = spr_a * ramp * wash
# match the video's underwater grade: scale sprite colour toward plate mean in its area
WATERLINE = 572
base_x0 = 0  # sprite designed for ferry left edge at 122 (video px)
prop = (int(190 * s), int((665 - 596) * s))  # propeller hub in sprite coords

rng = np.random.default_rng(3)
bubbles = []  # x, y, vx, vy, r, age, life
out = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}",
                        "-r", "24", "-i", "-", "-c:v", "libx264", "-preset", "slow", "-crf", "16",
                        "-pix_fmt", "yuv420p", OUT], stdin=subprocess.PIPE)
for i, f in enumerate(frames):
    fr = f.astype(np.float32)
    dx = xs_s[i] - 122.0
    bob = 1.5 * np.sin(i / 24.0 * 2 * np.pi * 0.35)
    x0 = int(round(base_x0 + dx))
    y0 = int(round(WATERLINE - 3 + bob))
    # grade sprite to local plate brightness
    xa, xb = max(0, x0), min(W, x0 + sw)
    if xb > xa:
        sx0 = xa - x0
        region = fr[y0:y0 + sh, xa:xb]
        sp = spr_rgb[:, sx0:sx0 + (xb - xa)]
        al = spr_a[:, sx0:sx0 + (xb - xa)]
        # top 6 px of the hull sit right under the surface: soften
        al = al.copy(); al[:6] *= np.linspace(0, 1, 6)[:, None, None]
        fr[y0:y0 + sh, xa:xb] = region * (1 - al) + sp * al
    # bubble wake from the propeller
    px, py = x0 + prop[0], y0 + prop[1]
    for _ in range(6):
        bubbles.append([px + rng.normal(0, 8), py + rng.normal(0, 14), rng.normal(-1.2, 0.6), rng.normal(-0.6, 0.3),
                        rng.uniform(1.2, 3.6), 0, rng.uniform(24, 48)])
    lay = np.zeros((H, W), np.float32)
    keep = []
    for b in bubbles:
        b[0] += b[2]; b[1] += b[3]; b[3] -= 0.02; b[5] += 1
        if b[5] < b[6] and b[1] > WATERLINE + 4:
            a = 0.55 * (1 - b[5] / b[6])
            cv2.circle(lay, (int(b[0]), int(b[1])), max(1, int(b[4])), a, -1, lineType=cv2.LINE_AA)
            keep.append(b)
    bubbles = keep
    lay = cv2.GaussianBlur(lay, (0, 0), 0.8)[:, :, None]
    fr = fr * (1 - lay) + np.array([235, 245, 240], np.float32) * lay
    out.stdin.write(np.clip(fr, 0, 255).astype(np.uint8).tobytes())
out.stdin.close(); out.wait()
print("frames", n)
