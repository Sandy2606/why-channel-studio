"""Flush remake v4 · opening (lines 1–7), scene sheet opening v2: python3 opening_v5.py <lang>
One subject (the amber YOUR WATER drop), every cut joined on it with the Reveal Lens, every action on its word
(DIR-03, DIR-06, DIR-12, DIR-14, DIR-15). Footage: owned V1–V4, F3, generated V5. Drawn scenes: WHY? engine look (cairo)."""
import sys, json, subprocess, os, math, numpy as np, soundfile as sf, cairo
from PIL import Image, ImageDraw, ImageFont, ImageFilter
REPO = '/home/claude/why-channel-studio'
sys.path.insert(0, f'{REPO}/pipeline/why_engine/render'); from finalize import write_ass
L = sys.argv[1]; TE = L == 'te'; FPS, SR, W, H = 30, 48000, 1080, 1920
A, OUT = '/home/claude/flush/assets', '/home/claude/flush/preview5'; S = f'{OUT}/w_{L}'; os.makedirs(S, exist_ok=True)
FONTS = '/home/claude/bag/work/fonts'
LN = {x['n']: x for x in json.load(open('/home/claude/flush/v4voice/lines.json'))[L]}
run = lambda a: subprocess.run(a, check=True)
r30 = lambda x: round(x * FPS) / FPS
ENC = ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', '-pix_fmt', 'yuv420p', '-r', str(FPS), '-an']
def font(sz): return ImageFont.truetype(f'{FONTS}/WhyTeluguBlack.ttf' if TE else f'{REPO}/brand/fonts/SpaceMono-Bold.ttf', sz)
def wt(n, *keys, nth=0):
    hits = [w for w in LN[n]['words'] if w['w'].strip(',.…?:!').lower() in keys]; return at[n] + hits[nth]['s']
ease = lambda x: 0. if x <= 0 else 1. if x >= 1 else x * x * (3 - 2 * x)
clamp = lambda x, a=0., b=1.: max(a, min(b, x))
lerp = lambda a, b, k: a + (b - a) * k
T = lambda en, te: te if TE else en
AMBER, CREAM, INK, BLUE = (255, 178, 36), (244, 241, 234), (10, 11, 13), (70, 150, 210)
# ---------------- timeline ----------------
GAP = {1: .3, 2: .15, 3: .2, 4: .25, 5: .3, 6: .3}
at = {1: .45}
for n in range(2, 8): at[n] = r30(at[n - 1] + LN[n - 1]['dur'] + GAP[n - 1])
END = r30(at[7] + LN[7]['dur'] + 1.6); LD = .45
cut = r30(wt(1, T('this', 'ఈ')) - .05); back = r30(wt(1, T('so', 'మరి')) - .08)
w_follow = min(wt(2, T('follow', 'వెనకే')), wt(2, T('your', 'మీ'))); w_your = wt(2, T('your', 'మీ'))
cut_d = r30(at[3] - .1)
w_every, w_above, w_below = wt(3, T('every', 'ప్రతి')), wt(3, T('above', 'పైనా')), wt(3, T('below', 'కిందా'))
cut_e = r30(at[4] - .1)
w_col, w_big1, w_big2 = wt(4, T('colony', 'కాలనీ')), wt(4, T('bigger', 'పెద్ద')), wt(4, T('bigger', 'పెద్ద'), nth=1)
cut_f = r30(w_big2 + .45)
w_thou, w_grav, w_rise = wt(5, T('thousands', 'వేల')), wt(5, T('gravity', 'గ్రావిటీతో')), wt(5, T('ground', 'ఎత్తు'))
w_pump, w_lift = wt(5, T('pumps', 'పంపులు')), wt(5, T('lift', 'లేపుతాయి'))
cut_g = r30(w_thou - .35)
w_nag, w_musi = wt(6, T('nagole', 'నాగోల్')), wt(6, T('musi', 'మూసీ'))
w_route, w_num = wt(6, T('a', 'రోజుకి')), wt(6, T('three', 'ముప్పై'))
cut_h = r30(w_nag + .25)
cut_j = r30(at[7] - .1); w_lift7 = wt(7, T('lift', 'లేపుతాయి'))
print(L, {k: round(v, 2) for k, v in dict(cut=cut, back=back, cut_d=cut_d, cut_e=cut_e, cut_f=cut_f, cut_g=cut_g, cut_h=cut_h, cut_j=cut_j, END=END).items()})
assert back - cut <= 2.05
# ---------------- drawing helpers ----------------
def surf(): s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); return s, cairo.Context(s)
def to_rgba(s):  # cairo premultiplied BGRA → straight RGBA PIL
    a = np.ndarray((H, W, 4), np.uint8, s.get_data()).copy(); al = a[..., 3:4].astype(np.float32)
    rgb = np.where(al > 0, a[..., :3] * 255. / np.maximum(al, 1), 0)[..., ::-1]
    return Image.fromarray(np.concatenate([rgb, al], 2).clip(0, 255).astype(np.uint8), 'RGBA')
def rgb(c, a=1.): return (c[0] / 255, c[1] / 255, c[2] / 255, a)
_chips = {}
def chip_img(txt, sz=26, fg=CREAM, bg=INK, ba=235):
    k = (txt, sz, fg, bg, ba)
    if k not in _chips:
        f = font(sz); tw = int(ImageDraw.Draw(Image.new('L', (1, 1))).textlength(txt, font=f)); h = sz + 24
        im = Image.new('RGBA', (tw + 40, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.rounded_rectangle([0, 0, tw + 39, h - 1], 14, fill=bg + (ba,)); d.text((20 + tw / 2, h / 2 + 1), txt, font=f, fill=fg, anchor='mm'); _chips[k] = im
    return _chips[k]
def put_chip(im, txt, cx, cy, a=1., sz=26, fg=CREAM, bg=INK, scale=1.):
    if a <= 0.01: return
    c = chip_img(txt, sz, fg, bg)
    if scale != 1: c = c.resize((max(1, int(c.width * scale)), max(1, int(c.height * scale))), Image.LANCZOS)
    if a < 1: c = c.copy(); c.putalpha(c.getchannel('A').point(lambda v: int(v * a)))
    im.alpha_composite(c, (int(cx - c.width / 2), int(cy - c.height / 2)))
def drop_ctx(cr, x, y, s, a=1., tail=0., dx=0., dy=-1.):
    """the YOUR WATER drop: same colour and size in every technique. tail = stream length behind it (growth)."""
    r = 26 * s
    if tail > 0:
        g = cairo.LinearGradient(x, y, x - dx * tail, y - dy * tail); g.add_color_stop_rgba(0, *rgb(AMBER, .85 * a)); g.add_color_stop_rgba(1, *rgb(AMBER, 0))
        cr.set_source(g); cr.set_line_width(r * 1.2); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.move_to(x, y); cr.line_to(x - dx * tail, y - dy * tail); cr.stroke()
    rg = cairo.RadialGradient(x, y, 0, x, y, r * 3.2); rg.add_color_stop_rgba(0, *rgb(AMBER, .55 * a)); rg.add_color_stop_rgba(1, *rgb(AMBER, 0))
    cr.set_source(rg); cr.arc(x, y, r * 3.2, 0, 2 * math.pi); cr.fill()
    cr.save(); cr.translate(x, y); ang = math.atan2(dy, dx) - math.pi / 2 if tail > 0 else 0; cr.rotate(ang)
    cr.move_to(0, -r * 1.65); cr.curve_to(r * .55, -r * .7, r * 1.05, -r * .1, r * 1.05, r * .45); cr.arc(0, r * .45, r * 1.05, 0, math.pi)
    cr.curve_to(-r * 1.05, -r * .1, -r * .55, -r * .7, 0, -r * 1.65); cr.close_path(); cr.set_source_rgba(*rgb(AMBER, a)); cr.fill()
    cr.arc(-r * .35, r * .35, r * .25, 0, 2 * math.pi); cr.set_source_rgba(1, .95, .85, .8 * a); cr.fill(); cr.restore()
# ---------------- base footage segments (each runs LD past its cut, for the lens) ----------------
def gen(src, ss, d, out, z0=1.0, z1=1.05, speed=1.0):
    n = round(d * FPS); speed = clamp(speed, .9, 1.1)
    run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{ss:.3f}', '-i', src, '-vf', f"setpts=PTS/{speed},scale=1097:1920:flags=lanczos,crop=1080:1920,fps={FPS},scale=w='trunc(1080*({z0}+({z1}-{z0})*n/{n})/2)*2':h=-2:eval=frame,crop=1080:1920,setsar=1,tpad=stop_mode=clone:stop_duration=3", '-frames:v', str(n), *ENC, out])
V = lambda n: f'{A}/{n}.mp4'
SEG = {}  # name: (t0, t1, file)
def seg(name, t0, t1, make):
    f = f'{S}/{name}.mp4'; make(f, t1 - t0); SEG[name] = (t0, t1, f)
seg('a', 0, cut, lambda f, d: gen(V('V1_flush'), 0, d, f, 1.0, 1.05, 6.5 / d))
seg('b', cut, back, lambda f, d: gen(V('V2_musi'), .3, d, f, 1.0, 1.03))
seg('c', back, cut_d + LD, lambda f, d: gen(V('V1_flush'), max(0, 6.55 - d), d, f, 1.06, 1.38))
seg('d', cut_d, cut_e + LD, lambda f, d: gen(V('V3_cutaway'), 0, d, f, 1.0, 1.02, 6.5 / d))
seg('f', cut_f, cut_g + LD, lambda f, d: gen(V('V4_sewer'), 0, d, f, 1.0, 1.06))
seg('j', cut_j, END, lambda f, d: gen(V('V5_pump'), 0, d, f, 1.0, 1.04, 6.5 / d))
# ---------------- drop path, footage parts ----------------
D3 = 412  # x of the building stack in V3
SPD_D = clamp(6.5 / (cut_e + LD - cut_d), .9, 1.1)
def tab(tb, x):
    for (x0, y0), (x1, y1) in zip(tb, tb[1:]):
        if x <= x1: return lerp(y0, y1, clamp((x - x0) / (x1 - x0)))
    return tb[-1][1]
B2 = [(0, 862), (1.43, 795), (2.86, 600), (4.29, 350), (5.73, 137), (7, -60)]        # a floor branch (tracked in V3), source seconds
BEND = [(0, 1725), (1.43, 1662), (2.86, 1500), (4.29, 1325), (5.73, 1150), (7, 990)]  # the stack's bend into the street pipe
src3 = lambda t: max(0, t - cut_d) * SPD_D
branch_y = lambda t, k: tab(B2, src3(t)) + 540 * k
bend_y = lambda t: tab(BEND, src3(t))
Y_HOLD = 470; T_HOLD0, T_HOLD1 = cut_d + 1.0, min(w_below, w_above) + .9
def y3(t):   # drops down the stack, passes its own flat while the others join, then on to the bend
    if t < T_HOLD0: return lerp(240, Y_HOLD, ease((t - cut_d) / (T_HOLD0 - cut_d)))
    if t < T_HOLD1: return Y_HOLD + 40 * (t - T_HOLD0) / max(.1, T_HOLD1 - T_HOLD0)
    return lerp(Y_HOLD + 40, bend_y(cut_e) - 30, ease((t - T_HOLD1) / max(.2, cut_e - T_HOLD1)))
# joining drops in the building (DIR-03: water from every flat joins ours, at the words)
def floors_below(t):
    return [k for k in range(-4, 4) if y3(t) + 60 < branch_y(t, k) < bend_y(t) - 60]
def floors_rel(t, above):
    yd = y3(t); ks = [k for k in range(-4, 4) if 60 < branch_y(t, k) < bend_y(t) - 60]
    return sorted([k for k in ks if (branch_y(t, k) < yd - 60) == above], key=lambda k: abs(branch_y(t, k) - yd))
JOIN = []   # (spawn, merge, kind, floor k): each drop leaves its floor's branch pipe and merges with ours
def solve_merge(ts, k, above):
    t = ts + .3
    while t < cut_e + LD:
        yb = branch_y(t, k) + (1800 * (t - ts - .3) if above else 0)
        if (above and yb >= y3(t)) or (not above and y3(t) >= branch_y(t, k)): return t
        t += 1 / FPS
    return None
for i in range(3):   # flats above: their water falls down the stack from above the frame onto ours
    ts = w_above + .14 * i; tm = ts + .3 + (y3(ts + .4) + 60) / 1800; JOIN.append((ts, tm, 'above', None))
fb = floors_below(w_below)
for i in range(2):   # flats below: their water leaves the branch pipe and joins as ours passes
    if not fb: break
    k = fb[0]; ts = w_below + .2 * i; tm = solve_merge(ts, k, False)
    if tm: JOIN.append((ts, tm, 'below', k))
print('joins', [(round(a, 2), round(b, 2), c, k) for a, b, c, k in JOIN])
def merges(t): return sum(1 for j in JOIN if t >= j[1])
S_D = .75; GR = .12; S_E = S_D + GR * len(JOIN)
def drop_d(t): m = merges(t); return D3, y3(t), S_D + GR * m, 1, 40 * m, 0, 1
# ---------------- engine scene E: pipes getting bigger (line 4) ----------------
EP = [(0, -80), (0, 0), (900, 0), (900, 500), (2400, 500), (2400, 1400), (3400, 1400)]
def plen(P):
    c = [0]
    for a, b in zip(P, P[1:]): c.append(c[-1] + math.dist(a, b))
    return c
EC = plen(EP)
def along(P, C, s):
    s = clamp(s, 0, C[-1])
    for i in range(len(P) - 1):
        if s <= C[i + 1]:
            k = (s - C[i]) / max(1e-6, C[i + 1] - C[i]); (x0, y0), (x1, y1) = P[i], P[i + 1]
            return x0 + (x1 - x0) * k, y0 + (y1 - y0) * k, (x1 - x0) / max(1e-6, C[i + 1] - C[i]), (y1 - y0) / max(1e-6, C[i + 1] - C[i])
    return P[-1][0], P[-1][1], 1, 0
EK = [(cut_e, 0), (w_col, EC[1]), (w_big1, EC[3]), (w_big2, EC[5]), (cut_f + LD, EC[5] + 380)]
def keyed(K, t):
    if t <= K[0][0]: return K[0][1]
    for (t0, v0), (t1, v1) in zip(K, K[1:]):
        if t <= t1: return lerp(v0, v1, (t - t0) / max(1e-6, t1 - t0))
    return K[-1][1]
def e_cam(t):
    z = keyed([(cut_e, 1.0), (w_col, 1.0), (w_big1, .55), (w_big2, .3), (cut_f + LD, .27)], t)
    k = ease((t - cut_e) / 1.0); ax, ay = lerp(D3, 540, k), lerp(y3(cut_e), 1150, k)
    x, y, dx, dy = along(EP, EC, keyed(EK, t)); return x, y, dx, dy, z, ax, ay
PIPES_E = [  # (points, width, label key)
    ([(0, -1400), (0, 0)], 16, 0), ([(0, 0), (900, 0), (900, 500)], 44, 1),
    ([(300, -700), (300, 0)], 14, None), ([(600, -700), (600, 0)], 14, None),
    ([(900, 500), (2400, 500), (2400, 1400)], 130, 2), ([(1500, -400), (1500, 500)], 44, None), ([(2000, -400), (2000, 500)], 44, None),
    ([(2400, 1400), (6000, 1400)], 380, 3), ([(3300, 200), (3300, 1400)], 130, None), ([(2400, -2000), (2400, 500)], 0, None)]
LAB_E = [T("YOUR BUILDING'S PIPE", 'మీ బిల్డింగ్ పైప్'), T('COLONY DRAIN', 'కాలనీ డ్రైనేజీ'), T('BIGGER SEWER', 'ఇంకా పెద్ద డ్రైన్'), T('TRUNK SEWER', 'ఇంకా పెద్దది')]
LAB_ET = [cut_e + .2, w_col, w_big1, w_big2]
def scene_e(t):
    x, y, dx, dy, z, ax, ay = e_cam(t); sx = lambda X: (X - x) * z + ax; sy = lambda Y: (Y - y) * z + ay
    s, cr = surf(); cr.set_source_rgb(.04, .043, .05); cr.paint()
    # soil band below the road
    cr.set_source_rgba(.12, .1, .08, 1); cr.rectangle(0, sy(-260), W, H); cr.fill()
    cr.set_source_rgba(.45, .45, .45, 1); cr.set_line_width(max(2, 6 * z)); cr.move_to(0, sy(-260)); cr.line_to(W, sy(-260)); cr.stroke()
    for bx in range(-400, 7000, 300):   # buildings on the road
        h_ = 600 + (bx * 37 % 500); cr.set_source_rgba(.6, .6, .6, .5); cr.set_line_width(max(1.5, 4 * z))
        cr.rectangle(sx(bx - 110), sy(-260 - h_), 220 * z, h_ * z); cr.stroke()
    tt = t * 260
    for pts, w_, li in PIPES_E:
        if w_ == 0: continue
        cr.set_line_cap(cairo.LINE_CAP_BUTT); cr.set_line_join(cairo.LINE_JOIN_ROUND)
        def path():
            cr.move_to(sx(pts[0][0]), sy(pts[0][1]))
            for X, Y in pts[1:]: cr.line_to(sx(X), sy(Y))
        hl = li is not None and t >= LAB_ET[li]
        path(); cr.set_source_rgba(.30, .32, .35, 1); cr.set_line_width((w_ + 18) * z); cr.stroke()
        path(); cr.set_source_rgba(*rgb(BLUE, .95 if hl else .75)); cr.set_line_width(w_ * z); cr.stroke()
        path(); cr.set_source_rgba(.75, .88, 1, .55); cr.set_line_width(max(1, w_ * z * .18)); cr.set_dash([18 * z + 4, 40 * z + 8], -tt * z); cr.stroke(); cr.set_dash([])
    # other buildings' water flowing in (blue dots)
    for bx in (300, 600):
        for k in range(6):
            yy = -700 + ((t * 420 + k * 120) % 700); cr.set_source_rgba(.75, .9, 1, .9); cr.arc(sx(bx), sy(yy), max(2.5, 9 * z), 0, 6.3); cr.fill()
    for bx in (1500, 2000):
        for k in range(6):
            yy = -400 + ((t * 520 + k * 150) % 900); cr.set_source_rgba(.75, .9, 1, .9); cr.arc(sx(bx), sy(yy), max(3, 16 * z), 0, 6.3); cr.fill()
    for k in range(6):
        yy = 200 + ((t * 600 + k * 200) % 1200); cr.set_source_rgba(.75, .9, 1, .9); cr.arc(sx(3300), sy(yy), max(3, 30 * z), 0, 6.3); cr.fill()
    im = to_rgba(s)
    li = max(i for i, tl in enumerate(LAB_ET) if t >= tl - .001) if t >= LAB_ET[0] else -1
    if li >= 0: put_chip(im, LAB_E[li], 540, 640, ease((t - LAB_ET[li]) / .25), 36, fg=AMBER if li else CREAM, scale=.85 + .15 * ease((t - LAB_ET[li]) / .25))
    return im
def drop_e(t):
    x, y, dx, dy, z, ax, ay = e_cam(t); return ax, ay, S_E, 1, 40 + 90 * clamp((t - w_col) / 2), dx, dy
# ---------------- engine scene G: across the city, downhill, a pump, to Nagole (lines 5–6) ----------------
def ys(x):   # ground surface (world y grows downward = downhill to the right)
    if x < 2300: return .15 * x
    if x < 2700: return lerp(345, -100, ease((x - 2300) / 400))
    return -100 + .15 * (x - 2700)
def yp(x):   # sewer
    if x < 2330: return ys(x) + 220
    if x < 2700: return 80
    return ys(x) + 180
PUMPX, PLANTX = 2330, 3900
GK = [(cut_g, 150), (w_grav, 700), (w_pump + .1, PUMPX), (w_lift + .9, PUMPX), (w_nag, PLANTX)]
def g_drop_world(t):
    x = keyed(GK, t)
    if x < PUMPX - 1: return x, yp(x)
    if t < w_lift + .9:   # lifted by the pump
        k = ease((t - (w_pump + .2)) / max(.3, w_lift + .9 - w_pump - .2)); return PUMPX, lerp(ys(PUMPX - 1) + 220, 80, k)
    return x, yp(x)
def g_cam(t):
    z = keyed([(cut_g, 1.0), (w_thou, 1.0), (w_thou + 1.2, .62), (cut_h + LD, .62)], t)
    x, y = g_drop_world(t); _, yl = g_drop_world(t - .5)
    k = ease((t - (w_nag - 1.3)) / 1.0)   # the camera settles on the plant as the drop arrives at its inlet
    x = lerp(x, PLANTX + 120, k); yl = lerp(yl, ys(PLANTX) + 60, k)
    return x, yl, z
def scene_g(t):
    cx, cy, z = g_cam(t); sx = lambda X: (X - cx) * z + 540; sy = lambda Y: (Y - cy) * z + 1150
    s, cr = surf(); g0 = cairo.LinearGradient(0, 0, 0, H); g0.add_color_stop_rgb(0, .05, .07, .1); g0.add_color_stop_rgb(1, .03, .03, .04); cr.set_source(g0); cr.paint()
    for i in range(-10, 60):   # the distant city (parallax), so the frame reads as a whole city, not a strip
        bx = i * 120 - (cx * .25 * z) % 120 - 600; h_ = 220 + (i * 7919 % 9) * 55; base = sy(ys(cx)) - 60
        cr.set_source_rgba(.13, .15, .19, 1); cr.rectangle(bx, base - h_, 96, h_ + 60); cr.fill()
        for wy in range(int(base - h_ + 20), int(base), 46):
            if (i * 31 + wy) % 5 == 0: cr.set_source_rgba(.9, .75, .4, .35); cr.rectangle(bx + 20, wy, 14, 18); cr.fill()
    xs = list(range(-1500, 5200, 20))
    cr.move_to(sx(xs[0]), sy(ys(xs[0])))
    for X in xs[1:]: cr.line_to(sx(X), sy(ys(X)))
    cr.line_to(sx(xs[-1]), H + 50); cr.line_to(sx(xs[0]), H + 50); cr.close_path(); cr.set_source_rgba(.12, .1, .08, 1); cr.fill()
    cr.move_to(sx(xs[0]), sy(ys(xs[0])))
    for X in xs[1:]: cr.line_to(sx(X), sy(ys(X)))
    cr.set_source_rgba(.55, .55, .55, 1); cr.set_line_width(4); cr.stroke()
    flow = clamp((t - w_thou) / .6); spd = 1 + 1.4 * clamp((t - w_grav) / .5)
    for hx in range(-1400, PLANTX - 100, 70):   # homes, each feeding the sewer
        if PUMPX - 60 < hx < 2720: continue
        gy = ys(hx); hh = 70 + (hx * 13 % 50)
        cr.set_source_rgba(.75, .75, .72, .8); cr.rectangle(sx(hx - 24), sy(gy - hh), 48 * z, hh * z); cr.fill()
        cr.set_source_rgba(.35, .38, .42, 1); cr.set_line_width(max(2, 8 * z)); cr.move_to(sx(hx), sy(gy)); cr.line_to(sx(hx), sy(yp(hx))); cr.stroke()
        if flow > 0:
            for k in range(2):
                fy = gy + ((t * 160 + k * 110 + hx) % 220); cr.set_source_rgba(.75, .9, 1, .9 * flow); cr.arc(sx(hx), sy(min(fy, yp(hx))), max(2.5, 6 * z), 0, 6.3); cr.fill()
    def sewer_path():
        X = -1500; cr.move_to(sx(X), sy(yp(X)))
        for X in range(-1480, PUMPX, 20): cr.line_to(sx(X), sy(yp(X)))
        cr.line_to(sx(PUMPX), sy(ys(PUMPX - 1) + 220)); cr.line_to(sx(PUMPX), sy(80))
        for X in range(PUMPX + 20, PLANTX + 20, 20): cr.line_to(sx(X), sy(yp(X)))
    sewer_path(); cr.set_source_rgba(.30, .32, .35, 1); cr.set_line_width(64 * z); cr.stroke()
    sewer_path(); cr.set_source_rgba(*rgb(BLUE, .85)); cr.set_line_width(44 * z); cr.stroke()
    sewer_path(); cr.set_source_rgba(.8, .92, 1, .8 * max(flow, .25)); cr.set_line_width(max(2, 12 * z)); cr.set_dash([6, 22], -t * 120 * spd); cr.stroke(); cr.set_dash([])
    # pumping station on the hill's foot
    px, py = sx(PUMPX), sy(ys(PUMPX - 1) - 10); on = clamp((t - w_pump) / .3)
    cr.set_source_rgba(.85, .85, .82, 1); cr.rectangle(px - 70 * z, py - 120 * z, 140 * z, 120 * z); cr.fill()
    cr.save(); cr.translate(px, py - 60 * z); cr.rotate(t * 9 * on)
    for k in range(4): cr.rotate(math.pi / 2); cr.set_source_rgba(*rgb(AMBER if on else (120, 120, 120), 1)); cr.rectangle(-6 * z, 0, 12 * z, 42 * z); cr.fill()
    cr.restore()
    # Nagole plant + the Musi beyond it
    plx, ply = sx(PLANTX), sy(ys(PLANTX))
    for k in range(3): cr.set_source_rgba(.35, .55, .6, 1); cr.rectangle(plx + (k * 110 - 40) * z, ply - 46 * z, 90 * z, 40 * z); cr.fill()
    cr.set_source_rgba(.9, .9, .88, 1); cr.rectangle(plx - 60 * z, ply - 120 * z, 80 * z, 110 * z); cr.fill()
    rv = clamp((t - w_musi) / .4)
    cr.set_source_rgba(*rgb(BLUE, .5 + .5 * rv)); cr.rectangle(plx + 360 * z, ply - 10 * z, 600 * z, 70 * z); cr.fill()
    im = to_rgba(s)
    put_chip(im, T('SCHEMATIC', 'ఊహా చిత్రం'), 540, 250, 1, 20)
    put_chip(im, T('THOUSANDS OF HOMES', 'వేల ఇళ్లు'), 540, 620, ease((t - w_thou) / .25) * (1 - ease((t - w_grav + .1) / .2)), 34)
    if w_grav - .1 <= t < w_rise:
        a = ease((t - w_grav) / .25); im2 = ImageDraw.Draw(im)
        put_chip(im, T('GRAVITY ↘', 'గ్రావిటీ ↘'), 540, 620, a, 34, fg=AMBER)
    put_chip(im, T('GROUND RISES', 'ఎత్తు'), sx(2500), sy(ys(2500)) - 90, ease((t - w_rise) / .25) * (1 - ease((t - w_pump) / .2)), 26)
    put_chip(im, T('PUMPING STATION', 'పంపింగ్ స్టేషన్'), px, py - 190 * z - 20, ease((t - w_pump) / .25) * (1 - ease((t - w_nag + .8) / .3)), 26, fg=AMBER)
    put_chip(im, T('NAGOLE STP', 'నాగోల్ STP'), plx, ply - 190 * z - 30, ease((t - w_nag + .25) / .25), 30, fg=AMBER)
    put_chip(im, T('MUSI', 'మూసీ'), plx + 660 * z, ply + 110 * z, ease((t - w_musi) / .25) if t >= w_musi else 0, 24)
    return im
def drop_g(t):
    cx, cy, z = g_cam(t); x, y = g_drop_world(t); x2, y2 = g_drop_world(t + .05)
    dx, dy = x2 - x, y2 - y; n = math.hypot(dx, dy) or 1
    return (x - cx) * z + 540, (y - cy) * z + 1150, S_E, 1, 120, dx / n, dy / n
# ---------------- scene H: Nagole aerial (F3) — pull back from the inlet, then the route draws over the real tanks ----------------
F3 = Image.open(f'{A}/F3_plant.png').convert('RGB').resize((W, H), Image.LANCZOS)
PH = (468, 576)
ROUTE = [(PH, T('PUMPS', 'పంపులు')), ((585, 700), T('SCREENS', 'స్క్రీన్లు')), ((420, 730), T('GRIT', 'ఇసుక')),
         ((380, 1010), T('BACTERIA TANKS', 'బ్యాక్టీరియా ట్యాంకులు')), ((720, 960), T('CHLORINE', 'క్లోరిన్')), ((930, 420), T('RIVER', 'నది'))]
def h_cam(t):
    k = ease((t - cut_h) / 1.1); z = lerp(2.05, 1.0, k); S_ = (lerp(540, PH[0], k), lerp(1150, PH[1], k)); return z, S_
def scene_h(t):
    z, (Sx, Sy) = h_cam(t)
    # screen = (img - PH) * z + S  →  img = (screen - S) / z + PH
    a_ = 1 / z; im = F3.transform((W, H), Image.AFFINE, (a_, 0, PH[0] - Sx * a_, 0, a_, PH[1] - Sy * a_), Image.BILINEAR, fillcolor=(30, 40, 35)).convert('RGBA')
    s, cr = surf(); M = lambda p: ((p[0] - PH[0]) * z + Sx, (p[1] - PH[1]) * z + Sy)
    rv = clamp((t - w_musi) / .4) if t >= w_musi else 0

    rk = clamp((t - w_route) / max(.8, (w_num - w_route) + .6)) * (len(ROUTE) - 1)
    if t >= w_route:
        cr.set_line_width(7); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.set_source_rgba(*rgb(AMBER, .95)); cr.set_dash([16, 12], -t * 40)
        cr.move_to(*M(ROUTE[0][0]))
        for i in range(1, len(ROUTE)):
            f_ = clamp(rk - (i - 1))
            if f_ <= 0: break
            p0, p1 = M(ROUTE[i - 1][0]), M(ROUTE[i][0]); cr.line_to(lerp(p0[0], p1[0], f_), lerp(p0[1], p1[1], f_))
        cr.stroke(); cr.set_dash([])
        for i in range(len(ROUTE)):
            if rk >= i - .05: p = M(ROUTE[i][0]); cr.set_source_rgba(*rgb(AMBER, 1)); cr.arc(p[0], p[1], 11, 0, 6.3); cr.fill()
    im.alpha_composite(to_rgba(s))
    if rv > 0: q = M((880, 330)); put_chip(im, T('MUSI RIVER', 'మూసీ నది'), q[0], q[1], rv * (1 - ease((t - w_route) / .3)), 28, fg=(160, 210, 255))
    put_chip(im, T('RECONSTRUCTION · NAGOLE STP', 'పునర్నిర్మాణ చిత్రం · నాగోల్ STP'), 540, 250, 1 - ease((t - cut_j + .9) / .3), 24)
    if t >= w_route:
        fade = 1 - ease((t - cut_j + .8) / .35)
        for i, (p, lab) in enumerate(ROUTE):
            a = ease((rk - i + .3) / .3) * fade
            if a > 0: q = M(p); put_chip(im, f'{i + 1} {lab}', clamp(q[0] + 10, 170, 910), q[1] - 46, a, 22, fg=AMBER if i == 0 else CREAM)
    if t >= w_num:   # 320 MLD counts up (source: Indian Infrastructure)
        k = ease((t - w_num) / 1.3); a = ease((t - w_num) / .2) * (1 - ease((t - cut_j + .7) / .3))
        put_chip(im, T(f'{int(round(320 * k))} MILLION LITRES / DAY', f'రోజుకి {int(round(32 * k))} కోట్ల లీటర్లు'), 540, 1290, a, 34, fg=AMBER)
        put_chip(im, T('SOURCE: INDIAN INFRASTRUCTURE', 'మూలం: INDIAN INFRASTRUCTURE'), 540, 1362, a * .9, 18)
    return im
def drop_h(t): z, (Sx, Sy) = h_cam(t); return Sx, Sy, S_E, 1, 0, 0, 1
# ---------------- render the drawn scenes to segments ----------------
def render_scene(name, t0, t1, fn):
    f = f'{S}/{name}.mp4'; n = round((t1 - t0) * FPS)
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', *ENC, f], stdin=subprocess.PIPE)
    for i in range(n): p.stdin.write(fn(t0 + i / FPS).convert('RGB').tobytes())
    p.stdin.close(); assert p.wait() == 0; SEG[name] = (t0, t1, f)
render_scene('e', cut_e, cut_f + LD, scene_e)
render_scene('g', cut_g, cut_h + LD, scene_g)
render_scene('h', cut_h, cut_j + LD, scene_h)
print('segments ok')
# ---------------- global drop path (the one subject) ----------------
def drop_c(t):
    if t < w_follow: return None
    b = ease((t - w_follow) / .45); sk = ease((t - (at[2] + LN[2]['dur'])) / max(.3, cut_d - at[2] - LN[2]['dur']))
    return lerp(640, 700, sk), lerp(1050, 1120, sk) - 40 * b * (1 - sk), S_D * b * (1 - .25 * sk), b, 0, 0, 1
def drop_j(t):
    k = ease((t - w_lift7 + .1) / 1.0); return lerp(560, 760, k), lerp(1240, 760, k), S_E, 1, 90 * k * (1 - k) * 4, .4, -1
ORDER = [('a', None), ('b', None), ('c', drop_c), ('d', drop_d), ('e', drop_e), ('f', lambda t: (540 + 22 * math.sin(t * 2.1), 1150, S_E, 1, 50, 0, -1)),
         ('g', drop_g), ('h', drop_h), ('j', drop_j)]
LENS = {'d', 'e', 'f', 'g', 'h', 'j'}    # these segments open with the Reveal Lens from the drop
def active(t):
    cur = None
    for name, _ in ORDER:
        if t >= SEG[name][0] - 1e-6: cur = name
    return cur
def drop_at(name, t):
    fn = dict(ORDER)[name]; return fn(t) if fn else None
def drop_state(t):
    n = active(t); i = [o[0] for o in ORDER].index(n); t0 = SEG[n][0]
    cur = drop_at(n, t)
    if n in LENS and t < t0 + LD and i > 0:
        prev = drop_at(ORDER[i - 1][0], t); k = ease((t - t0) / LD)
        if prev and cur: return tuple(lerp(a, b, k) for a, b in zip(prev, cur)), k, prev
    return cur, None, None
# ---------------- final composite: footage/scenes + lens + drop + joins + strip ----------------
class Reader:
    def __init__(s, f): s.p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', f, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE); s.i = 0; s.last = None
    def get(s, i):
        while s.i <= i:
            b = s.p.stdout.read(W * H * 3)
            if len(b) == W * H * 3: s.last = np.frombuffer(b, np.uint8).reshape(H, W, 3)
            s.i += 1
        return s.last
RD = {}
def frame_of(name, t):
    if name not in RD: RD[name] = Reader(SEG[name][2])
    return RD[name].get(int(round((t - SEG[name][0]) * FPS)))
STAGES = [r[1] for r in ROUTE]
def strip(im, cur, a):
    s, cr = surf(); x0, x1, y = 70, 1010, 262
    cr.set_source_rgba(*rgb(INK, .85 * a)); cr.rectangle(x0 - 10, y - 36, x1 - x0 + 20, 72); cr.fill()
    n = len(STAGES); cw = (x1 - x0) / n
    for i in range(n):
        cx = x0 + cw * (i + .5)
        if i < n - 1: cr.set_source_rgba(.4, .4, .4, a); cr.set_line_width(2); cr.move_to(cx + 10, y + 20); cr.line_to(cx + cw - 10, y + 20); cr.stroke()
        col = AMBER if i == cur else (130, 128, 122); cr.set_source_rgba(*rgb(col, a)); cr.arc(cx, y + 20, 7, 0, 6.3); cr.fill()
    im.alpha_composite(to_rgba(s)); f = font(20 if TE else 17); d = ImageDraw.Draw(im)
    for i, st in enumerate(STAGES):
        cx = x0 + cw * (i + .5); col = AMBER if i == cur else (150, 148, 142); d.text((cx, y - 8), st.split(' ')[0] if not TE else st.split(' ')[0], font=f, fill=col + (int(255 * a),), anchor='mm')
lab_musi = T('ILLUSTRATIVE · MUSI RIVER, HYDERABAD', 'ఉదాహరణ చిత్రం · మూసీ నది, హైదరాబాద్')
yy_ = np.mgrid[0:H, 0:W]
wr = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', *ENC, f'{S}/pic.mp4'], stdin=subprocess.PIPE)
NF = round(END * FPS); SPL = []
for fi in range(NF):
    t = fi / FPS; n = active(t); i = [o[0] for o in ORDER].index(n)
    base = frame_of(n, t).astype(np.float32)
    dstate, lk, _ = drop_state(t)
    if lk is not None:   # Reveal Lens: the new shot opens in an amber ring centred on the drop; old shot keeps playing outside
        old = frame_of(ORDER[i - 1][0], t).astype(np.float32); cx, cy = dstate[0], dstate[1]
        R = lerp(30, 2300, lk); dist = np.sqrt((yy_[1] - cx) ** 2 + (yy_[0] - cy) ** 2)
        m = np.clip((R - dist) / 40 + .5, 0, 1)[..., None]; ring = np.exp(-((dist - R) / 14) ** 2)[..., None] * (1 - lk * .6)
        base = old * (1 - m) + base * m; base = base * (1 - ring) + np.array(AMBER, np.float32) * ring
    im = Image.fromarray(base.clip(0, 255).astype(np.uint8)).convert('RGBA')
    s, cr = surf()
    if n == 'd' or (n == 'e' and t < cut_e + LD):   # water from every flat joins ours (DIR-03)
        for ts, tm, kind, prm in JOIN:
            if t < ts or t >= tm + .25: continue
            if kind == 'above': sx_ = D3; yy2 = -60 + 1800 * max(0, t - ts - .3) + 0 * ts
            else: yb = branch_y(t, prm); sx_ = lerp(D3 + 190, D3, ease((t - ts) / .3)); yy2 = yb
            if t < tm: drop_ctx(cr, sx_, min(yy2, y3(t)) if kind == 'above' else yy2, .5, 1, 0)
            else:   # merge: splash ring on our drop
                k = (t - tm) / .25; cr.set_source_rgba(*rgb(AMBER, .8 * (1 - k))); cr.set_line_width(4); cr.arc(D3, y3(t), 34 + 60 * k, 0, 6.3); cr.stroke()
        if w_every <= t < w_every + .9:   # 'every flat': each floor's branch pipe lights up
            a = math.sin(math.pi * (t - w_every) / .9)
            for k in range(-4, 4):
                yb = branch_y(t, k)
                if 60 < yb < bend_y(t) - 60:
                    g = cairo.RadialGradient(D3 + 150, yb, 0, D3 + 150, yb, 70); g.add_color_stop_rgba(0, *rgb(AMBER, .6 * a)); g.add_color_stop_rgba(1, *rgb(AMBER, 0))
                    cr.set_source(g); cr.arc(D3 + 150, yb, 70, 0, 6.3); cr.fill()
    if dstate:
        x, y, sc, a, tail, dx, dy = dstate; drop_ctx(cr, x, y, sc, a, tail, dx, dy)
    im.alpha_composite(to_rgba(s))
    if dstate and dstate[3] > .3 and t >= w_your and not (n == 'h' and t >= w_route):
        x, y = dstate[0], dstate[1]; lx = x + 150 if x < 700 else x - 150
        put_chip(im, T('YOUR WATER', 'మీ నీళ్లు'), lx, y + 4, ease((t - w_your) / .3) * dstate[3], 24, fg=AMBER)
    if cut <= t < back: put_chip(im, lab_musi, 540, 250, 1, 24)
    if t >= cut_j - .8: strip(im, 0, ease((t - cut_j + .8) / .4))
    wr.stdin.write(im.convert('RGB').tobytes())
wr.stdin.close(); assert wr.wait() == 0
print('pictures ok')
# ---------------- sound (real recordings from sfx/) ----------------
N = int(END * SR) + SR; vox = np.zeros(N); amb = np.zeros(N)
def load(p):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout; return np.frombuffer(raw, np.float32).astype(float)
db = lambda x: 10 ** (x / 20); nrm = lambda y, pk=-1: y / (np.abs(y).max() + 1e-9) * db(pk)
def put(buf, y, t0, g=0, fi=.01, fo=.05):
    y = y * db(g); n = len(y); e = np.ones(n); a_, b_ = int(fi * SR), int(fo * SR)
    if a_: e[:a_] = np.linspace(0, 1, a_)
    if b_: e[-b_:] *= np.linspace(1, 0, b_)
    i = int(t0 * SR); j = min(N, i + n); buf[i:j] += (y * e)[:j - i]
def bed(y, a, z, g, fi=.4, fo=.5, ramp=None):
    n = int((z - a) * SR); y = np.tile(y, n // len(y) + 2)[:n]
    if ramp: y = y * np.linspace(db(ramp), 1, n)
    put(amb, y, a, g, fi, fo)
CAT = json.load(open(f'{REPO}/sfx/catalog.json')); SFX = lambda k: nrm(load(f'{REPO}/sfx/{CAT[k]["file"]}'))
for n in range(1, 8): put(vox, nrm(load('/home/claude/flush/' + LN[n]['file'])), at[n], 0, .005, .03)
fl, bub, sew, hum, wf = SFX('toilet_flush'), SFX('water_bubbles'), SFX('sewer_flow_amb'), SFX('machine_hum'), SFX('waterfall')
put(amb, fl, 0, -8, .002, .4); bed(wf, cut - .1, back + .2, -26, .15, .3)
put(amb, fl[int(1.6 * SR):], back - .05, -13, .05, .3); put(amb, bub[:int(.6 * SR)], w_follow, -20, .02, .3)
put(amb, fl[int(2.2 * SR):], cut_d, -17, .05, .6)
for ts, tm, kind, _ in JOIN: put(amb, bub[int(.5 * SR):int(1.0 * SR)], tm - .03, -18, .01, .15)        # each flat's water joins
bed(sew, cut_e, w_col, -30, .3, .1); bed(sew, w_col, w_big1, -24, .05, .1); bed(sew, w_big1, w_big2, -19, .05, .1); bed(sew, w_big2, cut_g + .3, -14, .05, .4)
bed(sew, cut_g, cut_h, -24, .2, .3); bed(hum, w_pump - .1, w_lift + 1.0, -22, .15, .5); put(amb, SFX('pin_push'), w_nag, -14)
bed(wf, cut_h, cut_j + .3, -32, .3, .4)
for i in range(len(ROUTE)): put(amb, SFX('tick'), w_route + i * max(.8, (w_num - w_route) + .6) / (len(ROUTE) - 1), -19, .001, .02)
put(amb, SFX('scribble'), w_route + .05, -24, .02, .3)
bed(hum, cut_j - .05, END, -15, .08, .6); bed(sew, cut_j, END, -20, .2, .6)
mu = load(f'{REPO}/music/the_quiet_meridian.mp3')[:N]; mu = np.pad(mu, (0, max(0, N - len(mu))))
tt = np.arange(N) / SR; k_ = int(.25 * SR); env = np.convolve(np.abs(vox), np.ones(k_) / k_, 'same')
mus = mu * (.16 - .1 * np.clip(env / .04, 0, 1)) * np.clip((tt - cut) / 1.0, 0, 1) * np.clip((END - tt) / .8, 0, 1)
mix = vox + amb + mus; wav = f'{S}/mix.wav'; sf.write(wav, np.clip(mix[:int(END * SR)], -1, 1), SR)
run(['ffmpeg', '-v', 'error', '-y', '-i', wav, '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '48000', f'{S}/mixn.wav'])
caps = []
for g, n in enumerate(range(1, 8)):
    for w in LN[n]['words']: caps.append({'w': w['w'], 's': at[n] + w['s'], 'e': at[n] + w['e'], 'g': g})
ass = f'{S}/caps.ass'; write_ass(ass, caps, L, 'yt', END + 10, 1)
out = f'{OUT}/WHY_Flush_v4_opening_v2_{L.upper()}.mp4'
run(['ffmpeg', '-v', 'error', '-y', '-i', f'{S}/pic.mp4', '-i', f'{S}/mixn.wav', '-vf', f'ass={ass}:fontsdir={FONTS}', '-map', '0:v', '-map', '1:a', '-shortest',
     '-c:v', 'libx264', '-crf', '19', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', out])
print('done', out)
