"""Maps fresh (scene sheet v2) · the film: python3 film_maps.py <en|te> [preview]
One subject: a phone's blue location dot (DIR-16). Every join is on the dot (Reveal Lens or a continuous transform); every action
sits on its word, timed separately for EN and TE (DIR-03 v2). Worlds: Berlin bridge recreation (REC), WHY? map engine on real
Hyderabad OSM streets (MAP-3D / MAP), drawn phone screens (PHONE), footage V1/V2 (FOOT, DRAMATIZED, screens drawn over).
Outputs for finalize.py: pic_<lang>.mp4, voice/bed per platform, caps, cues, plan. Resumable: segments and chunks are cached."""
import sys, json, subprocess, os, math, numpy as np, soundfile as sf, cairo
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mapeng as M
REPO = '/home/claude/why-channel-studio'
L = sys.argv[1]; TE = L == 'te'; PREVIEW = len(sys.argv) > 2 and sys.argv[2] == 'preview'; TEST = os.environ.get('TEST')
FPS, SR, W, H = 30, 48000, 1080, 1920
BASE = '/home/claude/maps2'; PRIV = '/home/claude/private_refs/maps2'; OUT = f'{BASE}/film'; S = f'{OUT}/w_{L}'; os.makedirs(S, exist_ok=True)
FONTS = '/home/claude/bag/work/fonts'
LN = {x['n']: x for x in json.load(open(f'{BASE}/voice/lines.json'))[L]}
run = lambda a: subprocess.run(a, check=True)
r30 = lambda x: round(x * FPS) / FPS
ENC = ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', '-pix_fmt', 'yuv420p', '-r', str(FPS), '-an']
def font(sz): return ImageFont.truetype(f'{FONTS}/WhyTeluguBlack.ttf' if TE else f'{REPO}/brand/fonts/SpaceMono-Bold.ttf', sz)
ease = lambda x: 0. if x <= 0 else 1. if x >= 1 else x * x * (3 - 2 * x)
clamp = lambda x, a=0., b=1.: max(a, min(b, x))
lerp = lambda a, b, k: a + (b - a) * k
T = lambda en, te: te if TE else en
CREAM, INK, BLUEC, RED, GREEN, AMBER = (244, 241, 234), (14, 16, 20), (41, 115, 255), (219, 43, 43), (56, 184, 97), (255, 178, 36)
# ================= timeline =================
GAP = {1: .35, 2: .75, 3: 1.05, 4: .3, 5: .3, 6: .3, 7: .3, 8: .3, 9: .35, 10: .35, 11: 1.7, 12: .35, 13: .35, 14: .45, 15: .35, 16: .45}
at = {1: .8}
for n in range(2, 18): at[n] = r30(at[n - 1] + LN[n - 1]['dur'] + GAP[n - 1])
def wt(n, key, nth=0):
    m = lambda tok: tok == key or (len(key) >= 3 and tok.startswith(key))
    hits = [w for w in LN[n]['words'] if m(w['w'].strip(',.…?:!').lower())]; return at[n] + hits[nth]['s']
def we(n): return at[n] + LN[n]['dur']
CLD = {p: sf.info(f'/home/claude/bag/work/voice_cl_{L}_{p}.wav').duration for p in ('yt', 'ig')}
CL = r30(we(17) + .5); END = r30(CL + max(CLD.values()) + 2.6); LD = .45
# words (DIR-03 v2: every action on its word)
w_99 = wt(1, T('ninety', 'తొంభై'))
w_red2 = wt(2, T('red', 'ఎర్రగా')); w_no2 = wt(2, T('no', 'లేని'))
w_pocket = wt(3, T('pocket', 'జేబులోనే'))
w_dash = wt(5, T('dashboard', 'డాష్‌బోర్డ్')); w_nav = wt(5, T('navigation', 'నావిగేషన్'))
w_wait = wt(5, T('waits', 'వెయిట్')); w_upd = wt(5, T('update', 'అప్‌డేట్'))
w_follow = wt(6, T('follow', 'వెనకే'))
w_where = wt(7, T('where', 'ఎక్కడ')); w_fast = wt(7, T('fast', 'వేగంగా')); w_name = wt(7, T('name', 'పేరు'))
w_many = wt(8, T('many', 'చాలా'))
w_hund = wt(9, T('hundreds', 'వందల')); w_40 = wt(9, T('forty', 'నలభై')); w_8 = wt(9, T('eight', 'ఎనిమిది'))
# cuts
cut_b = r30(w_pocket - .2)            # REC → the pocket phone (lens on the dot)
cut_c = r30(at[4] - .6)               # → V1 (lens; the horn moment starts here)
cut_d = r30(at[5] - .05)              # → Sandeep's phone (continuous push from the footage)
cut_e = r30(at[6] + .05)              # → the 3D city (lens on the dot)
PEND = r30(at[7] + 1.6) if PREVIEW else END
# ================= drawing helpers =================
def surf(): s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); return s, cairo.Context(s)
def to_rgba(s):
    a = np.ndarray((H, W, 4), np.uint8, s.get_data()).copy(); al = a[..., 3:4].astype(np.float32)
    rgb_ = np.where(al > 0, a[..., :3] * 255. / np.maximum(al, 1), 0)[..., ::-1]
    return Image.fromarray(np.concatenate([rgb_, al], 2).clip(0, 255).astype(np.uint8), 'RGBA')
def rgb(c, a=1.): return (c[0] / 255, c[1] / 255, c[2] / 255, a)
_chips = {}
def chip_img(txt, sz, fg, bg):
    k = (txt, sz, fg, bg)
    if k not in _chips:
        f = font(sz); tw = int(ImageDraw.Draw(Image.new('L', (1, 1))).textlength(txt, font=f)); h = sz + 24
        im = Image.new('RGBA', (tw + 40, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.rounded_rectangle([0, 0, tw + 39, h - 1], 14, fill=bg + (235,)); d.text((20 + tw / 2, h / 2 + 1), txt, font=f, fill=fg, anchor='mm'); _chips[k] = im
    return _chips[k]
def put_chip(im, txt, cx, cy, a=1., sz=26, fg=CREAM, bg=INK):
    if a <= 0.01: return
    c = chip_img(txt, sz, fg, bg)
    if a < 1: c = c.copy(); c.putalpha(c.getchannel('A').point(lambda v: int(v * a)))
    cx = clamp(cx, c.width / 2 + 30, W - c.width / 2 - 30); im.alpha_composite(c, (int(cx - c.width / 2), int(cy - c.height / 2)))
def pop(t, t0, t1=None, d=.25): return ease((t - t0) / d) * (1 - ease((t - t1) / d) if t1 is not None else 1)
def map_frame(cam, **kw):
    s, cr = M.surface(); M.draw_city(cr, cam, **kw); return s, cr
# ================= world: Sandeep, the queue, the stranger =================
SJ = 453.0                     # Sandeep, metres into the jam stretch
CRASH = 850.0                  # the crash at the head of the queue
SPOS, SYAW = M.JAM.at(SJ)          # Sandeep's car: middle lane of the 12 m trunk carriageway
def nav_yaw(ang): return math.degrees(math.atan2(math.cos(ang), math.sin(ang)))   # road heading → camera yaw (road points up)
SYAWD = nav_yaw(SYAW)
def lane(line, m, off):
    p, a = line.at(m); return p + off * np.array([math.sin(a), -math.cos(a)]), a
# ================= segments =================
SEG = {}
def render_scene(name, t0, t1, fn):
    f = f'{S}/{name}.mp4'; SEG[name] = (t0, t1, f)
    if os.path.exists(f) or t0 >= PEND or TEST: return
    n = round((t1 - t0) * FPS)
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', *ENC, f + '.tmp.mp4'], stdin=subprocess.PIPE)
    for i in range(n): p.stdin.write(fn(t0 + i / FPS).convert('RGB').tobytes())
    p.stdin.close(); assert p.wait() == 0; os.replace(f + '.tmp.mp4', f); print('scene', name, flush=True)
def gen(src, ss, d, out, z0=1.0, z1=1.04, speed=1.0):
    n = round(d * FPS); speed = clamp(speed, .9, 1.1)
    run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{ss:.3f}', '-i', src, '-vf', f"setpts=PTS/{speed},scale=-2:1920:flags=lanczos,crop=1080:1920,fps={FPS},scale=w='trunc(1080*({z0}+({z1}-{z0})*n/{n})/2)*2':h=-2:eval=frame,crop=1080:1920,setsar=1,tpad=stop_mode=clone:stop_duration=4", '-frames:v', str(n), *ENC, out + '.tmp.mp4'])
    os.replace(out + '.tmp.mp4', out)
def seg(name, t0, t1, make):
    f = f'{S}/{name}.mp4'; SEG[name] = (t0, t1, f)
    if not os.path.exists(f) and t0 < PEND and not TEST: make(f, t1 - t0)
# ---------- A: Berlin bridge (REC), lines 1–3 ----------
CART_V = 1.25
def cart_y(t): return -2.0 + CART_V * t
SPLIT_IN, SPLIT_OUT = at[2] - .15, at[3] + .1
def bridge_cam(t, cy=960):
    y = cart_y(t); ko = ease(t / (w_99 + .6)); k99 = ease((t - w_99) / 1.2); kp = ease((t - SPLIT_OUT) / max(.5, cut_b + LD - SPLIT_OUT))
    # frame 1: a side view across the river (bright: sky, water, the bridge, the man) → swings round behind him by "ninety-nine"
    dist = lerp(lerp(lerp(42, 10, ko), 6.5, k99), 1.5, kp); pitch = lerp(lerp(lerp(3, 10, ko), 22, k99), 62, kp); fl = lerp(3600, 1500, ease(t / 3.0))
    yaw = lerp(lerp(78, -14, ko) + 2 * math.sin(t * .3), -8, kp)
    return M.Cam(lerp(.9, 1.5, kp), y + lerp(1.2, 0, kp), dist, yaw, pitch, f=fl, tz=lerp(lerp(6.4, 6.6, ko), 6.6, kp), cy=cy)
def draw_rec(cr, cam, t):
    y = cart_y(t); M.draw_bridge(cr, cam); M.person(cr, cam, 1.5, y + 1.45, math.pi / 2, step=t * 5.5, z=6.0)
    M.cart(cr, cam, 1.5, y, phones=ease((t - w_99) / .6))
SUBJ_I = 37                                                           # the one dot in the cart we follow
_rs = np.random.RandomState(9); _pp = [(_rs.uniform(-.45, .45), _rs.uniform(-.25, .25)) for _ in range(99)]
def subj_world(t): return 1.5 + _pp[SUBJ_I][0], cart_y(t) + _pp[SUBJ_I][1], 6.86
def map_bridge(t, cy):
    cam = M.Cam(1.5, cart_y(t) + 30, 150, 0, 90, cy=cy); s, cr = M.surface(); M.draw_bridge(cr, cam)
    kr = ease((t - w_red2) / .7)
    if kr > 0:   # the bridge turns red outward from the cart
        y = cart_y(t); a_, b_ = y - 300 * kr, y + 300 * kr
        M.fill(cr, cam.PP(np.array([[-8, a_, 6.1], [8, a_, 6.1], [8, b_, 6.1], [-8, b_, 6.1]])), M.C['red'], .9)
    q, _ = cam.P([[1.5, cart_y(t), 6.9]]); M.dot(cr, q[0, 0], q[0, 1], 1.1, 1, ((t - w_99) % 1.2) / 1.2)   # the cart, as the map sees it
    return s, cam
def scene_a(t):
    if SPLIT_IN <= t < SPLIT_OUT + .4:
        k = ease((t - SPLIT_IN) / .4) * (1 - ease((t - SPLIT_OUT) / .4))
        s, cr = M.surface(); draw_rec(cr, bridge_cam(t, cy=lerp(960, 520, k)), t); top = Image.fromarray(M.to_rgb(s))
        ms, mcam = map_bridge(t, cy=1180); bot = Image.fromarray(M.to_rgb(ms))
        yb = int(lerp(H, 960, k)); im = top.copy(); im.paste(bot.crop((0, yb, W, H)), (0, yb))
        d = ImageDraw.Draw(im); d.rectangle([0, yb - 3, W, yb + 3], fill=CREAM); im = im.convert('RGBA')
        put_chip(im, T('ON THE BRIDGE', 'బ్రిడ్జ్ మీద'), 540, 120, k, 26)
        put_chip(im, T('ON THE MAP', 'మ్యాప్‌లో'), 540, yb + 70, k, 26)
        put_chip(im, T('NO CARS', 'కార్లు లేవు'), 800, 330, pop(t, w_no2, SPLIT_OUT) * k, 24, fg=AMBER)
        put_chip(im, T('Simon Weckert · "Google Maps Hacks" (2020)', 'సైమన్ వెకర్ట్ · "Google Maps Hacks" (2020)'), 540, 880, k * .95, 18)
        return im
    s, cr = M.surface(); draw_rec(cr, bridge_cam(t), t); return Image.fromarray(M.to_rgb(s)).convert('RGBA')
def dot_a(t):
    if t < SPLIT_OUT: return None
    cam = bridge_cam(t, cy=960 if not (SPLIT_IN <= t < SPLIT_OUT + .4) else lerp(960, 520, ease((t - SPLIT_IN) / .4) * (1 - ease((t - SPLIT_OUT) / .4))))
    q, z = cam.P([subj_world(t)]); r = max(1.0, cam.scale_at(z[0]) * .016)
    a = ease((t - SPLIT_OUT) / .5)                                      # line 3: one of the 99 is singled out
    g = ease((t - SPLIT_OUT - .4) / 1.2)
    return dict(x=q[0, 0], y=q[0, 1], s=max(r / 15, .35) * lerp(1, 2.4, g), a=a, ring=((t - SPLIT_OUT) % 1.1) / 1.1)
render_scene('a', 0, cut_b + LD, scene_a)
# ---------- B: the dot is in your pocket (PHONE) ----------
PH_C, PH_H = (540, 880), 1120                    # phone screen centre / height at rest (screen aspect 9:16)
def nav_cam(dist=380, pitch=58, ahead=60): p, _ = M.JAM.at(SJ + ahead); return M.Cam(p[0], p[1], dist, SYAWD, pitch)
def nav_screen(t, route=0., cam=None):
    """our own navigation screen design (no Google UI): daylight map, route ahead coloured by speed"""
    cam = cam or nav_cam(); traffic = []
    if route > 0:
        m1 = SJ + route * (CRASH + 120 - SJ)
        for m in np.arange(SJ, m1, 25): traffic.append((M.JAM.sub(m, min(m + 27, m1), 4), M.speed_col(4 if m < CRASH else 45), 1., 11))
    s, cr = map_frame(cam, R=520, traffic=traffic); im = Image.fromarray(M.to_rgb(s)).convert('RGBA')
    q, _ = cam.P([SPOS]); return im, (q[0, 0], q[0, 1])
def eta_card(im, a, y=150):
    if a <= .01: return
    put_chip(im, T('AMEERPET · 24 MIN', 'అమీర్‌పేట్ · 24 నిమిషాలు'), 540, y, a, 40, fg=CREAM, bg=(24, 92, 210))
ASP = .48                                   # screen width/height, matched to the real phone in the footage
SCW = int(H * ASP)                          # the 1080×1920 screen render is cropped to this width
def phone_on(bg, scr, cx, cy, h, light=1.):
    """composite a phone (black body) whose screen is image scr (centre-cropped to ASP), screen centre (cx,cy), screen height h"""
    scr = scr.crop(((W - SCW) // 2, 0, (W - SCW) // 2 + SCW, H)); w = h * ASP; b = h * .05; x0, y0 = cx - w / 2, cy - h / 2
    d = ImageDraw.Draw(bg); d.rounded_rectangle([x0 - b, y0 - b * 1.6, x0 + w + b, y0 + h + b * 1.6], int(b * 2.2), fill=(12, 12, 14, 255))
    if w >= 4 and h >= 4:
        sc = scr.resize((max(1, int(w)), max(1, int(h))), Image.BILINEAR)
        if light < 1: sc = Image.blend(Image.new('RGBA', sc.size, (6, 6, 8, 255)), sc, light)
        mk = Image.new('L', sc.size, 0); ImageDraw.Draw(mk).rounded_rectangle([0, 0, sc.width - 1, sc.height - 1], int(b * 1.2), fill=255)
        bg.paste(sc, (int(x0), int(y0)), mk)
def denim(im):
    g = np.linspace(0, 1, H)[:, None]
    arr = (np.array([42, 62, 98]) * (1 - .25 * g)[..., None] + np.random.RandomState(1).randint(0, 10, (H, W, 1))).clip(0, 255).astype(np.uint8)
    return Image.fromarray(np.broadcast_to(arr, (H, W, 3)).copy()).convert('RGBA')
DENIM = denim(None)
def pocket_front(im, top):
    d = ImageDraw.Draw(im); d.polygon([(90, top + 40), (540, top), (990, top + 40), (1080, H), (0, H)], fill=(48, 70, 110, 255))
    for o in (14, 26): d.line([(90, top + 40 + o), (540, top + o), (990, top + 40 + o)], fill=(206, 150, 70, 255), width=3)
def b_state(t):
    k = ease((t - cut_b) / max(.5, cut_c + LD - cut_b - .2))          # pull back from the dot to the whole phone
    da = dot_a(cut_b); r0 = (da['s'] if da else 2.5) * 15
    scr, dp = nav_screen(t); sx, sy = dp[0] / W, dp[1] / H        # dot's place on the screen (fraction)
    h1 = PH_H; h0 = h1 * (r0 / 15) / .78                           # at k=0 the dot is as big as it was in the cart
    h = math.exp(lerp(math.log(h0), math.log(h1), k))
    dx0, dy0 = (da['x'], da['y']) if da else (540, 900)
    cx = lerp(dx0 - (dp[0] - W / 2) / SCW * h * ASP, PH_C[0], k); cy = lerp(dy0 - (sy - .5) * h, PH_C[1] + 60, k)
    return scr, cx, cy, h, (cx + (dp[0] - W / 2) / SCW * h * ASP, cy + (sy - .5) * h), .78 * h / h1
def scene_b(t):
    scr, cx, cy, h, dp, ds = b_state(t); im = DENIM.copy(); phone_on(im, scr, cx, cy, h)
    k = ease((t - cut_b) / max(.5, cut_c + LD - cut_b - .2)); pocket_front(im, int(lerp(H + 400, cy + h * .22, k))); return im
def dot_b(t): _, _, _, _, dp, ds = b_state(t); return dict(x=dp[0], y=dp[1], s=ds, a=1)
render_scene('b', cut_b, cut_c + LD, scene_b)
# ---------- C: V1, Sandeep in the jam (FOOT, DRAMATIZED) ----------
V1 = f'{PRIV}/V1_clip.mp4'; dC = cut_d - cut_c; SPD_C = clamp(6.0 / (dC + .05), .9, 1.1)
seg('c', cut_c, cut_d + .05, lambda f, d: gen(V1, 0, d, f, 1.0, 1.0, SPD_C))
# ---------- D: Sandeep's phone (PHONE), line 5 — V1 keeps playing; the drawn phone tracks the real one, then we push in ----------
S_END = dC * SPD_C                                                   # V1 source time at the cut
def P1(sv):   # the dashboard phone in V1 (measured at 3.0–5.8 s, output pixels): it drifts left as the shot pushes in
    x = 65 - 45 * (sv - 4); top = 818 + 37 * (sv - 4); k = 1920 / 2544 / (1080 / 1456)
    return x * k - (1456 * 1920 / 2544 - 1080) / 2, (top + 134) * k, 222 * k
V1F = []
def v1_frames():
    if not V1F:
        raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{S_END:.3f}', '-i', V1, '-vf', f'setpts=PTS/{SPD_C},scale=-2:1920:flags=lanczos,crop=1080:1920,fps={FPS}', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True, check=True).stdout
        V1F.extend(Image.frombytes('RGB', (W, H), raw[i:i + W * H * 3]) for i in range(0, len(raw) - W * H * 3 + 1, W * H * 3))
    return V1F
def d_state(t):
    sv = min(6.5, S_END + (t - cut_d) * SPD_C); px, py, ph = P1(sv)
    k = ease((t - cut_d - .15) / max(.5, w_dash + .1 - cut_d - .15))
    h = math.exp(lerp(math.log(ph), math.log(W * 1.05 / ASP), k)); s = h / ph
    cx, cy = lerp(px, 540, k), lerp(py, 960 + 140 * k, k); return k, h, s, cx, cy, px, py
def d_cam(t):   # the navigation map creeps with the queue and slowly zooms in, as a live nav screen does
    u = max(0., t - cut_d); return nav_cam(dist=380 - 14 * u, pitch=58 - .8 * u, ahead=60 - 3 * u)
def scene_d(t):
    k, h, s, cx, cy, px, py = d_state(t); fr = v1_frames(); bgf = fr[min(len(fr) - 1, int(round((t - cut_d) * FPS)))]
    a = 1 / s; ox = clamp(px - cx * a, 0, W - W * a); oy = clamp(py - cy * a, 0, H - H * a)
    im = bgf.transform((W, H), Image.AFFINE, (a, 0, ox, 0, a, oy), Image.BILINEAR)
    if k > .02: im = im.filter(ImageFilter.GaussianBlur(min(12, 10 * k)))
    im = im.convert('RGBA'); route = ease((t - w_nav) / 1.0); scr, _ = nav_screen(t, route, d_cam(t))
    eta_card(scr, pop(t, w_nav + .3), 210)
    phone_on(im, scr, cx, cy, h, light=ease((t - cut_d - .3) / .4)); return im
def dot_d(t):
    k, h, s, cx, cy, px, py = d_state(t); cam = d_cam(t); q, _ = cam.P([SPOS]); x = cx + (q[0, 0] - W / 2) / SCW * h * ASP; y = cy + (q[0, 1] / H - .5) * h
    a = ease((t - cut_d - .45) / .3); lift = ease((t - w_upd) / .9)
    ring = ((t - w_wait) % .9) / .9 if w_wait <= t < w_upd + .3 else 0
    return dict(x=x, y=y - 260 * lift, s=lerp(.3, 1, k) * (1 + .35 * lift), a=a, ring=ring, lab=T("SANDEEP'S PHONE", 'సందీప్ ఫోన్') if t >= w_nav + .2 else None)
render_scene('d', cut_d, cut_e + LD, scene_d)
# ---------- E: the 3D city (MAP-3D), lines 6–9 ----------
QUEUE = []                                                          # (m, lane offset, kind, colour, is_sandeep)
rsq = np.random.RandomState(5)
for off in (-3.4, 0., 3.4):
    m = CRASH - 8 - rsq.uniform(0, 4); placed = off != 0
    while m > -1300:
        kind = 'bus' if rsq.rand() < .06 else 'auto' if rsq.rand() < .2 else 'car'; me = False
        if not placed and m - SJ < 9: m = SJ; kind = 'car'; me = placed = True
        QUEUE.append((m, off, kind, (.78, .8, .82) if me else M.CARCOL[rsq.randint(len(M.CARCOL))], me))
        m -= (12.5 if kind == 'bus' else 6.8) + rsq.uniform(0, 2.2)
def jam_pos(m):
    """position on the combined road: m ≥ 0 on the jam stretch, m < 0 back along the route"""
    return M.JAM.at(m) if m >= 0 else M.ROUTE.at(M.ROUTE.L + m)
def queue_m(m0, t): return m0 + .35 * math.sin(t * .6 + m0 * .37)        # the queue creeps and stops (≈ walking pace at most)
def e_cam(t):
    k = ease((t - cut_e) / max(1., w_where - cut_e)); kb = ease((t - w_many + .2) / 1.4); kh = ease((t - w_hund) / 1.2)
    dist = lerp(lerp(28, 140, k), 520, kb * .6 + kh * .4); pitch = lerp(lerp(30, 42, k), 52, kb)
    yaw = SYAWD - 35 + 10 * k + 8 * kb + 3 * math.sin(t * .2); p, _ = M.JAM.at(SJ + 10 * kb)
    return M.Cam(p[0], p[1], dist, yaw, pitch, tz=lerp(6, 0, k))
DOTZ = 7.0
def scene_e(t):
    cam = e_cam(t); s, cr = M.surface(); M.draw_city(cr, cam, R=lerp(220, 900, clamp(cam.d / 520)))
    vis = []
    for m0, off, kind, col, me in QUEUE:
        mm = m0 if me else queue_m(m0, t); p, a = jam_pos(mm); p = p + off * np.array([math.sin(a), -math.cos(a)])
        if np.hypot(*(p - cam.t[:2])) < cam.d * 1.6 + 60: vis.append((np.hypot(*(p - cam.pos[:2])), p, a, kind, col))
    vis.sort(key=lambda v: -v[0])
    for _, p, a, kind, col in vis: M.car(cr, cam, p[0], p[1], a, col, brake=.8, kind=kind)
    q, _ = cam.P([[*SPOS, 1.6], [*SPOS, DOTZ]])                     # the stem: this dot is the phone in this car
    cr.set_source_rgba(*M.C['dot'], .8); cr.set_line_width(3); cr.set_dash([7, 6]); cr.move_to(*q[0]); cr.line_to(*q[1]); cr.stroke(); cr.set_dash([])
    im = Image.fromarray(M.to_rgb(s)).convert('RGBA'); return im
def dot_e(t):
    cam = e_cam(t); q, z = cam.P([[*SPOS, DOTZ]]); return dict(x=q[0, 0], y=q[0, 1], s=1, a=1, lab=T("SANDEEP'S PHONE", 'సందీప్ ఫోన్') if t < w_where - .1 else None)
cut_f = r30(at[10] + .0)
render_scene('e', cut_e, min(PEND, cut_f + LD), scene_e)
# ================= the subject per segment =================
ORDER = [('a', dot_a), ('b', dot_b), ('c', None), ('d', dot_d), ('e', dot_e)]
NAMES = [o[0] for o in ORDER]; DOTF = dict(ORDER)
LENS = {'b', 'c', 'e'}
def active(t):
    cur = None
    for name in NAMES:
        if name in SEG and t >= SEG[name][0] - 1e-6: cur = name
    return cur
def dot_state(t):
    n = active(t); i = NAMES.index(n); t0 = SEG[n][0]; fn = DOTF[n]; cur = fn(t) if fn else None
    if n in LENS and t < t0 + LD and i > 0:
        pf = DOTF[NAMES[i - 1]]; prev = pf(t) if pf else None; k = ease((t - t0) / LD)
        if prev and cur: return {kk: (lerp(prev[kk], cur[kk], k) if isinstance(cur.get(kk), (int, float)) and kk in prev else cur.get(kk)) for kk in cur}, k
        return (cur or prev), k
    return cur, None
def draw_dot(im, d):
    if not d or d.get('a', 1) <= .01: return
    s, cr = surf(); M.dot(cr, d['x'], d['y'], d['s'], d['a'], d.get('ring', 0)); im.alpha_composite(to_rgba(s))
    if d.get('lab'): put_chip(im, d['lab'], d['x'] + (190 if d['x'] < 640 else -190), d['y'], d['a'], 24, fg=CREAM, bg=(24, 92, 210))
if TEST:   # stills at the named moments, no rendering: TEST="a:1.0,b:9.5" or "auto"
    SCN = dict(a=scene_a, b=scene_b, d=scene_d, e=scene_e)
    pts = [(nm, float(x)) for nm, x in (p.split(':') for p in TEST.split(','))]
    ims = []
    for nm, x in pts:
        im = SCN[nm](x); d = DOTF[nm](x) if DOTF[nm] else None; draw_dot(im, d); ims.append(im.convert('RGB').resize((360, 640)))
    sh = Image.new('RGB', (360 * len(ims), 640)); [sh.paste(im, (i * 360, 0)) for i, im in enumerate(ims)]; sh.save('/tmp/test_frames.jpg')
    print({k: round(v, 2) for k, v in dict(w_99=w_99, w_red2=w_red2, w_no2=w_no2, SPLIT_IN=SPLIT_IN, SPLIT_OUT=SPLIT_OUT, cut_b=cut_b, cut_c=cut_c, cut_d=cut_d, w_dash=w_dash, w_nav=w_nav, w_wait=w_wait, w_upd=w_upd, cut_e=cut_e, w_where=w_where, PEND=PEND).items()}); sys.exit(0)
# ================= composite (resumable chunks) =================
class Reader:
    def __init__(s, f, start):
        s.p = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', f'{start / FPS:.4f}', '-i', f, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE); s.i = start; s.last = None
    def get(s, i):
        while s.i <= i:
            b = s.p.stdout.read(W * H * 3)
            if len(b) == W * H * 3: s.last = np.frombuffer(b, np.uint8).reshape(H, W, 3)
            s.i += 1
        return s.last
yy_ = np.mgrid[0:H, 0:W]
LAB = {'a': T('RECREATION · BERLIN 2020', 'పునఃసృష్టి · బెర్లిన్ 2020'), 'c': T('DRAMATIZED', 'నాటకీయ దృశ్యం'), 'e': '© OpenStreetMap contributors'}
def chips_after(n, im, t):
    if n in LAB and not (n == 'a' and SPLIT_IN <= t < SPLIT_OUT + .4): put_chip(im, LAB[n], 540, 1820 if n == 'e' else 70, .9, 18)
    if n == 'b': put_chip(im, T('YOUR PHONE', 'మీ ఫోన్'), 540, 230, pop(t, w_pocket + .1), 28, fg=CREAM, bg=(24, 92, 210))
    if n == 'd' and t > w_nav: put_chip(im, T('ILLUSTRATIVE', 'ఉదాహరణ'), 540, 1820, .9, 18)
    if n == 'e':
        d, _ = dot_state(t)
        if d:
            put_chip(im, T('WHERE: HERE', 'ఎక్కడ: ఇక్కడ'), d['x'], d['y'] - 120, pop(t, w_where, w_hund - .3, .2), 24)
            put_chip(im, T('SPEED: 8 KM/H', 'వేగం: గంటకి 8 కి.మీ.'), d['x'], d['y'] - 190, pop(t, w_fast, w_hund - .3, .2), 24, fg=AMBER)
            put_chip(im, T('NAME: —', 'పేరు: —'), d['x'], d['y'] - 260, pop(t, w_name, w_name + .9, .2), 24)
NF = round(PEND * FPS); CH = 450
def chunk(c0):
    out = f'{S}/{"p" if PREVIEW else "c"}_{c0 // CH:03d}.mp4'
    if os.path.exists(out): return out
    RD = {}
    def frame_of(name, t):
        idx = int(round((t - SEG[name][0]) * FPS))
        if name not in RD: RD[name] = Reader(SEG[name][2], max(0, idx))
        return RD[name].get(idx)
    wr = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', *ENC, out + '.tmp.mp4'], stdin=subprocess.PIPE)
    for fi in range(c0, min(NF, c0 + CH)):
        t = fi / FPS; n = active(t); i = NAMES.index(n)
        base = frame_of(n, t).astype(np.float32); d, lk = dot_state(t)
        if lk is not None:   # Reveal Lens: the next shot opens out of the dot
            old = frame_of(NAMES[i - 1], t).astype(np.float32); cx, cy = (d['x'], d['y']) if d else (540, 900)
            R = lerp(30, 2300, lk); dist = np.sqrt((yy_[1] - cx) ** 2 + (yy_[0] - cy) ** 2)
            m = np.clip((R - dist) / 40 + .5, 0, 1)[..., None]; ring = np.exp(-((dist - R) / 14) ** 2)[..., None] * (1 - lk * .6)
            base = old * (1 - m) + base * m; base = base * (1 - ring) + np.array(BLUEC, np.float32) * ring
        im = Image.fromarray(base.clip(0, 255).astype(np.uint8)).convert('RGBA')
        if n not in ('c',) or lk is not None: draw_dot(im, d)
        chips_after(n, im, t)
        wr.stdin.write(im.convert('RGB').tobytes())
    wr.stdin.close(); assert wr.wait() == 0; os.replace(out + '.tmp.mp4', out); print('chunk', c0 // CH, flush=True); return out
outs = [chunk(c0) for c0 in range(0, NF, CH)]
open(f'{S}/chunks.txt', 'w').write(''.join(f"file '{o}'\n" for o in outs))
PIC = f'{OUT}/{"prev" if PREVIEW else "pic"}_{L}.mp4'
run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{S}/chunks.txt', '-c', 'copy', PIC])
print('pictures ok', PIC, flush=True)
# ================= sound (SD-01/03/06, MU-03) =================
N = int(END * SR) + SR; vox = np.zeros(N); amb = np.zeros(N)
def load(p):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout; return np.frombuffer(raw, np.float32).astype(float)
db = lambda x: 10 ** (x / 20); nrm = lambda y, pk=-1: y / (np.abs(y).max() + 1e-9) * db(pk)
def put(buf, y, t0, g=0, fi=.01, fo=.05):
    y = y * db(g); n = len(y); e = np.ones(n); a_, b_ = int(fi * SR), int(fo * SR)
    if a_: e[:a_] = np.linspace(0, 1, a_)
    if b_: e[-b_:] *= np.linspace(1, 0, b_)
    i = int(t0 * SR); j = min(N, i + n); buf[i:j] += (y * e)[:j - i]
def bed(y, a, z, g, fi=.4, fo=.5):
    if z <= a: return
    n = int((z - a) * SR); y = np.tile(y, n // len(y) + 2)[:n]; put(amb, y, a, g, fi, fo)
CAT = json.load(open(f'{REPO}/sfx/catalog.json')); SFX = lambda k: nrm(load(f'{REPO}/sfx/{CAT[k]["file"]}'))
for n in range(1, 18): put(vox, nrm(load(LN[n]['file'])), at[n], 0, .005, .03)
wheels, air, tick, knock, unfold = SFX('handcart_wheels_bridge'), SFX('city_bridge_air'), SFX('tick'), SFX('sub_knock'), SFX('map_unfold')
jam = nrm(load('/home/claude/maps/sfx/traffic_jam.mp3')); alert = nrm(load('/home/claude/maps/sfx/nav_alert.mp3'))
# 0–0.8 s: the wheels are the first thing heard (story sound, own moment), under the voice through lines 1–2, stop on "no traffic"
bed(wheels, 0, w_no2, -10, .02, .12); bed(air, 0, SPLIT_OUT + .4, -24, .2, .6)
put(amb, knock, w_pocket, -12)                                       # line 3: felt, on "pocket"
put(amb, jam[:int(.9 * SR)], cut_c, -8, .02, .35)                   # line 4: the horn chorus gets its own moment…
bed(jam, cut_c + .6, cut_d + .3, -24, .3, .5)                       # …then sits low
bed(jam, cut_d, cut_e, -32, .2, .4)
put(amb, tick, w_upd + .1, -16, .001, .02)                           # line 5: one tick on the lift (SD-03)
put(amb, unfold, cut_e - .05, -16, .02, .4)                          # line 6: the rise (paper/air, not a whoosh)
bed(jam, cut_e + .3, cut_f + .3, -30, .6, .6)
put(amb, tick, w_where, -19, .001, .02); put(amb, tick, w_fast, -19, .001, .02)
mu = load(f'{REPO}/music/before_the_world_wakes.mp3'); tt = np.arange(N) / SR
MU_IN = w_pocket - .3                                                # MU-03: silent until line 3's answer, then in
music = np.zeros(N); n_ = min(N, len(mu) + int(MU_IN * SR)); music[int(MU_IN * SR):n_] = mu[:n_ - int(MU_IN * SR)]
music *= np.clip((tt - MU_IN) / 1.2, 0, 1) * np.clip((PEND - tt) / 1.0, 0, 1) * (1 + .25 * np.clip((tt - cut_e) / 1.5, 0, 1))
def mixes(plat):
    v = vox.copy()
    if not PREVIEW: cl = load(f'/home/claude/bag/work/voice_cl_{L}_{plat}.wav'); put(v, nrm(cl), CL, 0, .005, .03)
    k_ = int(.25 * SR); env = np.convolve(np.abs(v), np.ones(k_) / k_, 'same')
    mus = music * (.16 - .1 * np.clip(env / .04, 0, 1))
    return v, v + amb + mus
if PREVIEW:
    v, mix = mixes('yt'); n_ = int(PEND * SR); mix = mix[:n_] * min(1, db(-2.0) / (np.abs(mix[:n_]).max() + 1e-9)); wav = f'{OUT}/prev_{L}.wav'; sf.write(wav, mix, SR)
    run(['ffmpeg', '-v', 'error', '-y', '-i', PIC, '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', f'{OUT}/PREVIEW_Maps_{L.upper()}.mp4'])
    print('preview ok', f'{OUT}/PREVIEW_Maps_{L.upper()}.mp4', PEND); sys.exit(0)
for p in ('yt', 'ig'):
    v, mix = mixes(p); sf.write(f'{OUT}/voice_{L}_{p}.wav', np.clip(v[:int(END * SR)], -1, 1), SR); sf.write(f'{OUT}/bed_{L}_{p}.wav', np.clip(mix[:int(END * SR)], -1, 1), SR)
caps = []
for g, n in enumerate(range(1, 18)):
    for w in LN[n]['words']: caps.append({'w': w['w'], 's': at[n] + w['s'], 'e': at[n] + w['e'], 'g': g})
json.dump(caps, open(f'{OUT}/caps_{L}.json', 'w'), ensure_ascii=False)
json.dump({'start': 0, 'dur': END, 'cues': []}, open(f'{OUT}/cues_{L}.json', 'w'))
json.dump({'cl': CL, 'end': END, 'cld': CLD}, open(f'{OUT}/plan_{L}.json', 'w'))
print('done', L, END, flush=True)
