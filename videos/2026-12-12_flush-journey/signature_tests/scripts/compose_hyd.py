"""HYD signature sequence: aeration (Veo A) -> blowers stop (Veo C) -> settling (code composite:
a descending clear/sludge interface built from Veo C's last frame and Veo D's calm late frames)."""
import cv2, numpy as np, subprocess, sys

OUT = sys.argv[1] if len(sys.argv) > 1 else "hyd_comp_silent.mp4"
W, H, FPS = 1080, 1920, 24


def read(p):
    cap = cv2.VideoCapture(p); fr = []
    while True:
        ok, f = cap.read()
        if not ok: break
        fr.append(f)
    return fr


A, C, D = read("vid/hydA.mp4"), read("vid/hydC.mp4"), read("vid/hydD.mp4")
seq = []
# 1) aeration: last 1.8 s of A (C continues seamlessly from A's last frame)
seq += A[len(A) - 43:]
# 2) blowers stop: C at 1.33x (drop every 4th frame)
seq += [f for i, f in enumerate(C) if i % 4 != 3]
cut_settle = len(seq)
# 3) settling composite, 3.7 s
N = int(3.7 * FPS)
Cl = C[-1].astype(np.float32)
D_early = D[:int(4.4 * FPS)]           # top half only: real calming ripples
D_late = D[int(5.3 * FPS):]            # calm, clear, blanket, mirror
wC, wD = 804, 820                      # waterlines in C and D
blanket_top = 1410
y = np.arange(H, dtype=np.float32)[:, None, None]


def ss(t):
    t = np.clip(t, 0, 1); return t * t * (3 - 2 * t)


for i in range(N):
    t = i / (N - 1)
    de = D_early[min(len(D_early) - 1, int(t * 1.6 * (len(D_early) - 1)))].astype(np.float32)
    dl = D_late[min(len(D_late) - 1, int(t * (len(D_late) - 1)))].astype(np.float32)
    # --- top (surface) ---
    a_top1 = ss(t / 0.15)                # C last -> D early ripples
    a_top2 = ss((t - 0.35) / 0.45)       # D early -> D late mirror
    top = Cl * (1 - a_top1) + de * a_top1
    top = top * (1 - a_top2) + dl * a_top2
    wl = wC + (wD - wC) * ss(t / 0.5)
    # --- bottom: descending interface ---
    yf = wl + (blanket_top - wl) * ss(t * 1.05)
    # murky band: C rows [wC, 1690] squashed into [yf, band_bottom]
    band_bottom = 1700 - (1700 - 1500) * ss(t)
    src_rows = wC + (y[:, 0, 0] - yf) / max(1.0, band_bottom - yf) * (1690 - wC)
    src_rows = np.clip(src_rows, wC, 1690).astype(np.float32)
    mapx = np.tile(np.arange(W, dtype=np.float32), (H, 1))
    mapy = np.tile(src_rows[:, None], (1, W))
    murky = cv2.remap(Cl, mapx, mapy, cv2.INTER_LINEAR)
    in_band = np.clip((y - yf) / 45.0, 0, 1) * np.clip((band_bottom + 60 - y) / 90.0, 0, 1)
    in_band = in_band * (1 - ss((t - 0.82) / 0.18))  # the last of the band merges into the blanket
    # floor: C's pipes -> D's sludge blanket as flocs land
    floor_mix = ss((t - 0.15) / 0.75)
    floor = Cl * (1 - floor_mix) + dl * floor_mix
    below_front = np.clip((y - yf) / 45.0, 0, 1)
    clear = dl
    bottom = clear * (1 - below_front) + floor * below_front
    bottom = bottom * (1 - in_band) + murky * in_band
    # compose top/bottom at the (moving) waterline with a 6 px seam
    m_top = np.clip((wl + 3 - y) / 6.0, 0, 1)
    frame = top * m_top + bottom * (1 - m_top)
    seq.append(np.clip(frame, 0, 255).astype(np.uint8))

print("total frames", len(seq), "settle starts at", cut_settle / FPS, "s; blowers off at", 43 / FPS, "s")
out = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS),
                        "-i", "-", "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-pix_fmt", "yuv420p", OUT],
                       stdin=subprocess.PIPE)
for f in seq:
    out.stdin.write(f.tobytes())
out.stdin.close(); out.wait()
