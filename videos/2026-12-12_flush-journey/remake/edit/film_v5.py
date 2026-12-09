"""Flush remake v4 · the full film, lines 1–21 (scene sheet opening v2 pattern, carried through): python3 film_v5.py <lang>
One subject (the amber YOUR WATER drop), every cut joined on it (Reveal Lens / growth into the drop), every action on its word
(DIR-03, DIR-06, DIR-12, DIR-14, DIR-15). Footage: owned V1–V4, F3, F4, F5, generated V5–V7, F11–F14. Drawn scenes: WHY? engine look.
Outputs for finalize.py: pic_<lang>.mp4 (silent), voice/bed per platform, caps, cues. Resumable: segments and 15 s chunks are cached
(delete a file to redo it)."""
import sys, json, subprocess, os, math, numpy as np, soundfile as sf, cairo
from PIL import Image, ImageDraw, ImageFont
REPO = '/home/claude/why-channel-studio'
L = sys.argv[1]; TE = L == 'te'; FPS, SR, W, H = 30, 48000, 1080, 1920
A, OUT = '/home/claude/flush/assets', '/home/claude/flush/film'; S = f'{OUT}/w_{L}'; os.makedirs(S, exist_ok=True)
FONTS = '/home/claude/bag/work/fonts'
LN = {x['n']: x for x in json.load(open('/home/claude/flush/v4voice/lines.json'))[L]}
run = lambda a: subprocess.run(a, check=True)
r30 = lambda x: round(x * FPS) / FPS
ENC = ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', '-pix_fmt', 'yuv420p', '-r', str(FPS), '-an']
def font(sz): return ImageFont.truetype(f'{FONTS}/WhyTeluguBlack.ttf' if TE else f'{REPO}/brand/fonts/SpaceMono-Bold.ttf', sz)
ease = lambda x: 0. if x <= 0 else 1. if x >= 1 else x * x * (3 - 2 * x)
clamp = lambda x, a=0., b=1.: max(a, min(b, x))
lerp = lambda a, b, k: a + (b - a) * k
T = lambda en, te: te if TE else en
AMBER, CREAM, INK, BLUE = (255, 178, 36), (244, 241, 234), (10, 11, 13), (70, 150, 210)
def wt(n, key, nth=0):
    m = lambda tok: tok == key or (len(key) >= 3 and tok.startswith(key))
    hits = [w for w in LN[n]['words'] if m(w['w'].strip(',.…?:!').lower())]; return at[n] + hits[nth]['s']
# ================= timeline =================
GAP = {1: .3, 2: .15, 3: .2, 4: .25, 5: .3, 6: .3, 7: .35, 8: .25, 9: .25, 10: .35, 11: .35, 12: .25, 13: .3, 14: .35, 15: 1.2, 16: .25, 17: .35, 18: .35, 19: .3, 20: .4}
at = {1: .45}
for n in range(2, 22): at[n] = r30(at[n - 1] + LN[n - 1]['dur'] + GAP[n - 1])
CLD = {p: sf.info(f'/home/claude/bag/work/voice_cl_{L}_{p}.wav').duration for p in ('yt', 'ig')}
CL = r30(at[21] + LN[21]['dur'] + .5); END = r30(CL + max(CLD.values()) + 2.6); LD = .45
# --- opening words (1–7) ---
cut = r30(wt(1, T('this', 'ఈ')) - .05); back = r30(wt(1, T('so', 'మరి')) - .08)
w_follow = min(wt(2, T('follow', 'వెనకే')), wt(2, T('your', 'మీ'))); w_your = wt(2, T('your', 'మీ'))
cut_d = r30(at[3] - .1)
w_every, w_above, w_below = wt(3, T('every', 'ప్రతి')), wt(3, T('above', 'పైనా')), wt(3, T('below', 'కిందా'))
cut_e = r30(at[4] - .1)
w_col, w_big1, w_big2 = wt(4, T('colony', 'కాలనీ')), wt(4, T('bigger', 'పెద్ద')), wt(4, T('bigger', 'పెద్ద'), nth=1)
cut_f = r30(w_big2 + .45)
w_thou, w_grav, w_rise = wt(5, T('thousands', 'వేల')), wt(5, T('gravity', 'గ్రావిటీ')), wt(5, T('ground', 'ఎత్తు'))
w_pump, w_lift = wt(5, T('pumps', 'పంపులు')), wt(5, T('lift', 'లేపుతాయి'))
cut_g = r30(w_thou - .35)
w_nag, w_musi = wt(6, T('nagole', 'నాగోల్')), wt(6, T('musi', 'మూసీ'))
w_route, w_num = wt(6, T('a', 'రోజుకి')), wt(6, T('three', 'ముప్పై'))
cut_h = r30(w_nag + .25)
cut_j = r30(at[7] - .1); w_lift7 = wt(7, T('lift', 'లేపుతాయి'))
# --- 8–21 ---
cut_k = r30(at[8] - .1)
w_bot, w_pla, w_clo = wt(8, T('bottles', 'బాటిల్స్')), wt(8, T('plastic', 'ప్లాస్టిక్')), wt(8, T('cloth', 'బట్టలు'))
w_any, w_stop8, w_jam, w_rake = wt(8, T('anything', 'పెద్దవన్నీ')), wt(8, T('stops', 'ఆగిపోతాయి')), wt(8, T('jam', 'జామ్')), wt(8, T('rake', 'రేక్'))
cut_l = r30(w_any - .1); cut_m = r30(w_rake - .15)
cut_n = r30(at[9] - .1); w_hair, w_wipes = wt(9, T('hair', 'వెంట్రుకలు')), wt(9, T('wipes', 'వైప్స్'))
cut_o = r30(at[10] - .1); w_slows, w_sand, w_wear = wt(10, T('slows', 'నెమ్మది')), wt(10, T('sand', 'ఇసుక')), wt(10, T('wear', 'లేకపోతే'))
cut_p = r30(at[11] - .1); w_looks, w_isnt, w_diss = wt(11, T('looks', 'కనిపిస్తాయి')), wt(11, T("isn't", 'కాదు')), wt(11, T('dissolved', 'కరిగి'))
if TE: w_dirt11 = wt(11, 'మురికి'); W3 = [w_dirt11, w_dirt11 + .4, w_dirt11 + .8]
else: W3 = [wt(11, 'food'), wt(11, 'soap'), wt(11, 'waste')]
cut_q = r30(at[12] - .1); w_hungry = wt(12, T('hungry', 'ఆకలితో'))
cut_r = r30(w_hungry - .05)
w_air13, w_eat, w_clump = wt(13, T('air', 'గాలి')), wt(13, T('eat', 'తినేసి')), wt(13, T('clump', 'ముద్దలవుతాయి'))
w_onoff, w_with, w_amm, w_nitra = wt(14, T('on', 'ఆన్')), wt(14, T('with', 'ఉంటే')), wt(14, T('ammonia', 'అమ్మోనియా')), wt(14, T('nitrate', 'నైట్రేట్'))
w_without, w_n2, w_most = wt(14, T('without', 'లేకపోతే')), wt(14, T('nitrogen', 'నైట్రోజన్')), wt(14, T('most', 'పీల్చే'))
cut_s = r30(at[15] - .1)
w_stop15, w_still, w_sink, w_clear = wt(15, T('stops', 'ఆగిపోతుంది')), wt(15, T('still', 'నిశ్శబ్దం')), wt(15, T('sink', 'దిగుతాయి')), wt(15, T('clearer', 'శుభ్రంగా'))
w_pipe = wt(16, T('pipe', 'పైప్'))
cut_t = r30(at[17] - .1); w_pass, w_chl = wt(17, T('passes', 'దాటుతాయి')), wt(17, T('chlorine', 'క్లోరిన్'))
cut_u = r30(at[18] - .1); w_gas, w_wat18, w_more = wt(18, T('gas', 'గ్యాస్')), wt(18, T('water', 'నీళ్లుగా')), wt(18, T('more', 'కొత్త'))
w_extra, w_removed = wt(18, T('extra', 'ఎక్కువైన')), wt(18, T('removed', 'తీసేశాక'))
cut_v = r30(w_extra - .1)
cut_w = r30(at[19] - .1); w_tested, w_board = wt(19, T('tested', 'టెస్ట్')), wt(19, T('pollution', 'పొల్యూషన్'))
cut_x = r30(at[20] - .1); w_musi20, w_tank = wt(20, T('musi', 'మూసీ')), wt(20, T('tankers', 'ట్యాంకర్ల'))
w_gard, w_build = wt(20, T('gardens', 'గార్డెన్ల')), wt(20, T('building', 'కన్'))
w_drink, w_but = wt(20, T('drinking', 'తాగే')), wt(20, T('but', 'కానీ'))
cut_y = r30(w_tank - .15); cut_z = r30(w_but - .05)
cut_aa = r30(at[21] - .1); w_under, w_whole, w_back = wt(21, T('under', 'కింద')), wt(21, T('whole', 'వ్యవస్థ')), wt(21, T('back', 'వెనక్కి'))
w_hard, w_small = wt(21, T('hardest', 'కష్టపడ్డ')), wt(21, T('small', 'చిన్నవాళ్లు'))
cut_bb = r30(w_under - .1); cut_cc = r30(w_hard - .35)
print(L, 'END', END, 'CL', CL, {k: round(v, 2) for k, v in dict(cut_k=cut_k, cut_p=cut_p, cut_r=cut_r, cut_s=cut_s, cut_t=cut_t, cut_x=cut_x, cut_aa=cut_aa, cut_cc=cut_cc).items()})
assert back - cut <= 2.05 and END < 180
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
def put_chip(im, txt, cx, cy, a=1., sz=26, fg=CREAM, bg=INK, scale=1.):
    if a <= 0.01: return
    c = chip_img(txt, sz, fg, bg)
    if scale != 1: c = c.resize((max(1, int(c.width * scale)), max(1, int(c.height * scale))), Image.LANCZOS)
    if a < 1: c = c.copy(); c.putalpha(c.getchannel('A').point(lambda v: int(v * a)))
    cx = clamp(cx, c.width / 2 + 30, W - c.width / 2 - 30); im.alpha_composite(c, (int(cx - c.width / 2), int(cy - c.height / 2)))
def pop(t, t0, t1=None, d=.25):   # fade-in at t0, fade-out at t1
    return ease((t - t0) / d) * (1 - ease((t - t1) / d) if t1 is not None else 1)
def drop_shape(cr, x, y, r):
    cr.move_to(x, y - r * 1.65); cr.curve_to(x + r * .55, y - r * .7, x + r * 1.05, y - r * .1, x + r * 1.05, y + r * .45); cr.arc(x, y + r * .45, r * 1.05, 0, math.pi)
    cr.curve_to(x - r * 1.05, y - r * .1, x - r * .55, y - r * .7, x, y - r * 1.65); cr.close_path()
def drop_ctx(cr, x, y, s, a=1., tail=0., dx=0., dy=-1.):
    r = 26 * s
    if a <= .01: return
    if tail > 0:
        g = cairo.LinearGradient(x, y, x - dx * tail, y - dy * tail); g.add_color_stop_rgba(0, *rgb(AMBER, .85 * a)); g.add_color_stop_rgba(1, *rgb(AMBER, 0))
        cr.set_source(g); cr.set_line_width(r * 1.2); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.move_to(x, y); cr.line_to(x - dx * tail, y - dy * tail); cr.stroke()
    gl = min(r * 3.2, 140)
    rg = cairo.RadialGradient(x, y, 0, x, y, gl); rg.add_color_stop_rgba(0, *rgb(AMBER, .55 * a)); rg.add_color_stop_rgba(1, *rgb(AMBER, 0))
    cr.set_source(rg); cr.arc(x, y, gl, 0, 2 * math.pi); cr.fill()
    cr.save(); cr.translate(x, y); cr.rotate(math.atan2(dy, dx) - math.pi / 2 if tail > 0 else 0); drop_shape(cr, 0, 0, r); cr.set_source_rgba(*rgb(AMBER, a)); cr.fill()
    cr.arc(-r * .35, r * .35, r * .25, 0, 2 * math.pi); cr.set_source_rgba(1, .95, .85, .8 * a); cr.fill(); cr.restore()
def ink_bg(cr, top=(.05, .07, .1), bot=(.03, .03, .04)):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *top); g.add_color_stop_rgb(1, *bot); cr.set_source(g); cr.paint()
def blend(base_rgba, s): base_rgba.alpha_composite(to_rgba(s)); return base_rgba
STILL = {}
def still(name):
    if name not in STILL: STILL[name] = Image.open(f'{A}/{name}.png').convert('RGB').resize((W, H), Image.LANCZOS)
    return STILL[name]
def kb(name, t, t0, t1, F=(540, 960), z0=1.0, z1=1.08):
    """Ken Burns about F; returns image + mapping image→screen"""
    z = lerp(z0, z1, clamp((t - t0) / max(.1, t1 - t0))); a = 1 / z
    im = still(name).transform((W, H), Image.AFFINE, (a, 0, F[0] - F[0] * a, 0, a, F[1] - F[1] * a), Image.BILINEAR).convert('RGBA')
    return im, (lambda p: ((p[0] - F[0]) * z + F[0], (p[1] - F[1]) * z + F[1]))
# ================= segments =================
V = lambda n: f'{A}/{n}.mp4'
SEG = {}
def gen(src, ss, d, out, z0=1.0, z1=1.05, speed=1.0):
    n = round(d * FPS); speed = clamp(speed, .9, 1.1)
    run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{ss:.3f}', '-i', src, '-vf', f"setpts=PTS/{speed},scale=1097:1920:flags=lanczos,crop=1080:1920,fps={FPS},scale=w='trunc(1080*({z0}+({z1}-{z0})*n/{n})/2)*2':h=-2:eval=frame,crop=1080:1920,setsar=1,tpad=stop_mode=clone:stop_duration=4", '-frames:v', str(n), *ENC, out + '.tmp.mp4'])
    os.replace(out + '.tmp.mp4', out)
def seg(name, t0, t1, make):
    f = f'{S}/{name}.mp4'
    if not os.path.exists(f): make(f, t1 - t0)
    SEG[name] = (t0, t1, f)
def render_scene(name, t0, t1, fn):
    f = f'{S}/{name}.mp4'; SEG[name] = (t0, t1, f)
    if os.path.exists(f): return
    n = round((t1 - t0) * FPS)
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', *ENC, f + '.tmp.mp4'], stdin=subprocess.PIPE)
    for i in range(n): p.stdin.write(fn(t0 + i / FPS).convert('RGB').tobytes())
    p.stdin.close(); assert p.wait() == 0; os.replace(f + '.tmp.mp4', f); print('scene', name, flush=True)
# ---------- footage ----------
seg('a', 0, cut, lambda f, d: gen(V('V1_flush'), 0, d, f, 1.0, 1.05, 6.5 / d))
seg('b', cut, back, lambda f, d: gen(V('V2_musi'), .3, d, f, 1.0, 1.03))
seg('c', back, cut_d + LD, lambda f, d: gen(V('V1_flush'), max(0, 6.55 - d), d, f, 1.06, 1.38))
seg('d', cut_d, cut_e + LD, lambda f, d: gen(V('V3_cutaway'), 0, d, f, 1.0, 1.02, 6.5 / d))
seg('f', cut_f, cut_g + LD, lambda f, d: gen(V('V4_sewer'), 0, d, f, 1.0, 1.06))
seg('j', cut_j, cut_k + LD, lambda f, d: gen(V('V5_pump'), 0, d, f, 1.0, 1.04, 6.5 / d))
seg('k', cut_k, cut_l + LD, lambda f, d: gen(V('V6_barscreen'), 0, d, f, 1.0, 1.04))
seg('m', cut_m, cut_n + LD, lambda f, d: gen(V('V6_barscreen'), 2.4, d, f, 1.04, 1.08))
seg('q', cut_q, cut_r + .05, lambda f, d: gen(V('V7_aeration'), 0, d, f, 1.0, 1.05))
seg('x', cut_x, cut_y + LD, lambda f, d: gen(V('V2_musi'), 1.2, d, f, 1.0, 1.04))
seg('aa', cut_aa, cut_bb + LD, lambda f, d: gen(V('V1_flush'), 0, d, f, 1.0, 1.05, 6.5 / max(d, 6.5)))
def pingpong(f, d):
    pp = f'{S}/v2pp.mp4'
    if not os.path.exists(pp): run(['ffmpeg', '-v', 'error', '-y', '-i', V('V2_musi'), '-filter_complex', '[0:v]split[a][b];[b]reverse[r];[a][r]concat=n=2:v=1[o]', '-map', '[o]', '-an', pp])
    gen(pp, 0, d, f, 1.0, 1.06, .9)
seg('cc', cut_cc, END, pingpong)
# ================= drop path (opening, as approved) =================
D3 = 412
SPD_D = clamp(6.5 / (cut_e + LD - cut_d), .9, 1.1)
def tab(tb, x):
    for (x0, y0), (x1, y1) in zip(tb, tb[1:]):
        if x <= x1: return lerp(y0, y1, clamp((x - x0) / (x1 - x0)))
    return tb[-1][1]
B2 = [(0, 862), (1.43, 795), (2.86, 600), (4.29, 350), (5.73, 137), (7, -60)]
BEND = [(0, 1725), (1.43, 1662), (2.86, 1500), (4.29, 1325), (5.73, 1150), (7, 990)]
src3 = lambda t: max(0, t - cut_d) * SPD_D
branch_y = lambda t, k: tab(B2, src3(t)) + 540 * k
bend_y = lambda t: tab(BEND, src3(t))
Y_HOLD = 470; T_HOLD0, T_HOLD1 = cut_d + 1.0, min(w_below, w_above) + .9
def y3(t):
    if t < T_HOLD0: return lerp(240, Y_HOLD, ease((t - cut_d) / (T_HOLD0 - cut_d)))
    if t < T_HOLD1: return Y_HOLD + 40 * (t - T_HOLD0) / max(.1, T_HOLD1 - T_HOLD0)
    return lerp(Y_HOLD + 40, bend_y(cut_e) - 30, ease((t - T_HOLD1) / max(.2, cut_e - T_HOLD1)))
def floors_below(t): return [k for k in range(-4, 4) if y3(t) + 60 < branch_y(t, k) < bend_y(t) - 60]
def solve_merge(ts, k):
    t = ts + .3
    while t < cut_e + LD:
        if y3(t) >= branch_y(t, k): return t
        t += 1 / FPS
    return None
JOIN = []
for i in range(3):
    ts = w_above + .14 * i; JOIN.append((ts, ts + .3 + (y3(ts + .4) + 60) / 1800, 'above', None))
fb = floors_below(w_below)
for i in range(2):
    if not fb: break
    ts = w_below + .2 * i; tm = solve_merge(ts, fb[0])
    if tm: JOIN.append((ts, tm, 'below', fb[0]))
merges = lambda t: sum(1 for j in JOIN if t >= j[1])
S_D = .75; GR = .12; S_E = S_D + GR * len(JOIN)
def drop_d(t): m = merges(t); return D3, y3(t), S_D + GR * m, 1, 40 * m, 0, 1
# ---------- E: pipes getting bigger ----------
EP = [(0, -80), (0, 0), (900, 0), (900, 500), (2400, 500), (2400, 1400), (3400, 1400)]
def plen(P):
    c = [0]
    for a_, b_ in zip(P, P[1:]): c.append(c[-1] + math.dist(a_, b_))
    return c
EC = plen(EP)
def along(P, C, s):
    s = clamp(s, 0, C[-1])
    for i in range(len(P) - 1):
        if s <= C[i + 1]:
            k = (s - C[i]) / max(1e-6, C[i + 1] - C[i]); (x0, y0), (x1, y1) = P[i], P[i + 1]
            return x0 + (x1 - x0) * k, y0 + (y1 - y0) * k, (x1 - x0) / max(1e-6, C[i + 1] - C[i]), (y1 - y0) / max(1e-6, C[i + 1] - C[i])
    return P[-1][0], P[-1][1], 1, 0
def keyed(K, t):
    if t <= K[0][0]: return K[0][1]
    for (t0, v0), (t1, v1) in zip(K, K[1:]):
        if t <= t1: return lerp(v0, v1, (t - t0) / max(1e-6, t1 - t0))
    return K[-1][1]
EK = [(cut_e, 0), (w_col, EC[1]), (w_big1, EC[3]), (w_big2, EC[5]), (cut_f + LD, EC[5] + 380)]
def e_cam(t):
    z = keyed([(cut_e, 1.0), (w_col, 1.0), (w_big1, .55), (w_big2, .3), (cut_f + LD, .27)], t)
    k = ease((t - cut_e) / 1.0); ax, ay = lerp(D3, 540, k), lerp(y3(cut_e), 1150, k)
    x, y, dx, dy = along(EP, EC, keyed(EK, t)); return x, y, dx, dy, z, ax, ay
PIPES_E = [([(0, -1400), (0, 0)], 16, 0), ([(0, 0), (900, 0), (900, 500)], 44, 1), ([(300, -700), (300, 0)], 14, None), ([(600, -700), (600, 0)], 14, None),
           ([(900, 500), (2400, 500), (2400, 1400)], 130, 2), ([(1500, -400), (1500, 500)], 44, None), ([(2000, -400), (2000, 500)], 44, None),
           ([(2400, 1400), (6000, 1400)], 380, 3), ([(3300, 200), (3300, 1400)], 130, None)]
LAB_E = [T("YOUR BUILDING'S PIPE", 'మీ బిల్డింగ్ పైప్'), T('COLONY DRAIN', 'కాలనీ డ్రైనేజీ'), T('BIGGER SEWER', 'ఇంకా పెద్ద డ్రైన్'), T('TRUNK SEWER', 'ఇంకా పెద్దది')]
LAB_ET = [cut_e + .2, w_col, w_big1, w_big2]
def scene_e(t):
    x, y, dx, dy, z, ax, ay = e_cam(t); sx = lambda X: (X - x) * z + ax; sy = lambda Y: (Y - y) * z + ay
    s, cr = surf(); cr.set_source_rgb(.04, .043, .05); cr.paint()
    cr.set_source_rgba(.12, .1, .08, 1); cr.rectangle(0, sy(-260), W, H); cr.fill()
    cr.set_source_rgba(.45, .45, .45, 1); cr.set_line_width(max(2, 6 * z)); cr.move_to(0, sy(-260)); cr.line_to(W, sy(-260)); cr.stroke()
    for bx in range(-400, 7000, 300):
        h_ = 600 + (bx * 37 % 500); cr.set_source_rgba(.6, .6, .6, .5); cr.set_line_width(max(1.5, 4 * z)); cr.rectangle(sx(bx - 110), sy(-260 - h_), 220 * z, h_ * z); cr.stroke()
    tt = t * 260
    for pts, w_, li in PIPES_E:
        cr.set_line_cap(cairo.LINE_CAP_BUTT); cr.set_line_join(cairo.LINE_JOIN_ROUND)
        def path():
            cr.move_to(sx(pts[0][0]), sy(pts[0][1]))
            for X, Y in pts[1:]: cr.line_to(sx(X), sy(Y))
        hl = li is not None and t >= LAB_ET[li]
        path(); cr.set_source_rgba(.30, .32, .35, 1); cr.set_line_width((w_ + 18) * z); cr.stroke()
        path(); cr.set_source_rgba(*rgb(BLUE, .95 if hl else .75)); cr.set_line_width(w_ * z); cr.stroke()
        path(); cr.set_source_rgba(.75, .88, 1, .55); cr.set_line_width(max(1, w_ * z * .18)); cr.set_dash([18 * z + 4, 40 * z + 8], -tt * z); cr.stroke(); cr.set_dash([])
    for bx in (300, 600):
        for k in range(6): yy = -700 + ((t * 420 + k * 120) % 700); cr.set_source_rgba(.75, .9, 1, .9); cr.arc(sx(bx), sy(yy), max(2.5, 9 * z), 0, 6.3); cr.fill()
    for bx in (1500, 2000):
        for k in range(6): yy = -400 + ((t * 520 + k * 150) % 900); cr.set_source_rgba(.75, .9, 1, .9); cr.arc(sx(bx), sy(yy), max(3, 16 * z), 0, 6.3); cr.fill()
    for k in range(6): yy = 200 + ((t * 600 + k * 200) % 1200); cr.set_source_rgba(.75, .9, 1, .9); cr.arc(sx(3300), sy(yy), max(3, 30 * z), 0, 6.3); cr.fill()
    im = to_rgba(s)
    li = max(i for i, tl in enumerate(LAB_ET) if t >= tl - .001) if t >= LAB_ET[0] else -1
    if li >= 0: put_chip(im, LAB_E[li], 540, 640, ease((t - LAB_ET[li]) / .25), 36, fg=AMBER if li else CREAM, scale=.85 + .15 * ease((t - LAB_ET[li]) / .25))
    return im
def drop_e(t): x, y, dx, dy, z, ax, ay = e_cam(t); return ax, ay, S_E, 1, 40 + 90 * clamp((t - w_col) / 2), dx, dy
# ---------- G: across the city ----------
def ys(x):
    if x < 2300: return .15 * x
    if x < 2700: return lerp(345, -100, ease((x - 2300) / 400))
    return -100 + .15 * (x - 2700)
def yp(x):
    if x < 2330: return ys(x) + 220
    if x < 2700: return 80
    return ys(x) + 180
PUMPX, PLANTX = 2330, 3900
GK = [(cut_g, 150), (w_grav, 700), (w_pump + .1, PUMPX), (w_lift + .9, PUMPX), (w_nag, PLANTX)]
def g_drop_world(t):
    x = keyed(GK, t)
    if x < PUMPX - 1: return x, yp(x)
    if t < w_lift + .9: k = ease((t - (w_pump + .2)) / max(.3, w_lift + .9 - w_pump - .2)); return PUMPX, lerp(ys(PUMPX - 1) + 220, 80, k)
    return x, yp(x)
def g_cam(t):
    z = keyed([(cut_g, 1.0), (w_thou, 1.0), (w_thou + 1.2, .62), (cut_h + LD, .62)], t)
    x, y = g_drop_world(t); _, yl = g_drop_world(t - .5)
    k = ease((t - (w_nag - 1.3)) / 1.0); x = lerp(x, PLANTX + 120, k); yl = lerp(yl, ys(PLANTX) + 60, k)
    return x, yl, z
def scene_g(t):
    cx, cy, z = g_cam(t); sx = lambda X: (X - cx) * z + 540; sy = lambda Y: (Y - cy) * z + 1150
    s, cr = surf(); ink_bg(cr)
    for i in range(-10, 60):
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
    for hx in range(-1400, PLANTX - 100, 70):
        if PUMPX - 60 < hx < 2720: continue
        gy = ys(hx); hh = 70 + (hx * 13 % 50)
        cr.set_source_rgba(.75, .75, .72, .8); cr.rectangle(sx(hx - 24), sy(gy - hh), 48 * z, hh * z); cr.fill()
        cr.set_source_rgba(.35, .38, .42, 1); cr.set_line_width(max(2, 8 * z)); cr.move_to(sx(hx), sy(gy)); cr.line_to(sx(hx), sy(yp(hx))); cr.stroke()
        if flow > 0:
            for k in range(2): fy = gy + ((t * 160 + k * 110 + hx) % 220); cr.set_source_rgba(.75, .9, 1, .9 * flow); cr.arc(sx(hx), sy(min(fy, yp(hx))), max(2.5, 6 * z), 0, 6.3); cr.fill()
    def sewer_path():
        X = -1500; cr.move_to(sx(X), sy(yp(X)))
        for X in range(-1480, PUMPX, 20): cr.line_to(sx(X), sy(yp(X)))
        cr.line_to(sx(PUMPX), sy(ys(PUMPX - 1) + 220)); cr.line_to(sx(PUMPX), sy(80))
        for X in range(PUMPX + 20, PLANTX + 20, 20): cr.line_to(sx(X), sy(yp(X)))
    sewer_path(); cr.set_source_rgba(.30, .32, .35, 1); cr.set_line_width(64 * z); cr.stroke()
    sewer_path(); cr.set_source_rgba(*rgb(BLUE, .85)); cr.set_line_width(44 * z); cr.stroke()
    sewer_path(); cr.set_source_rgba(.8, .92, 1, .8 * max(flow, .25)); cr.set_line_width(max(2, 12 * z)); cr.set_dash([6, 22], -t * 120 * spd); cr.stroke(); cr.set_dash([])
    px, py = sx(PUMPX), sy(ys(PUMPX - 1) - 10); on = clamp((t - w_pump) / .3)
    cr.set_source_rgba(.85, .85, .82, 1); cr.rectangle(px - 70 * z, py - 120 * z, 140 * z, 120 * z); cr.fill()
    cr.save(); cr.translate(px, py - 60 * z); cr.rotate(t * 9 * on)
    for k in range(4): cr.rotate(math.pi / 2); cr.set_source_rgba(*rgb(AMBER if on else (120, 120, 120), 1)); cr.rectangle(-6 * z, 0, 12 * z, 42 * z); cr.fill()
    cr.restore()
    plx, ply = sx(PLANTX), sy(ys(PLANTX))
    for k in range(3): cr.set_source_rgba(.35, .55, .6, 1); cr.rectangle(plx + (k * 110 - 40) * z, ply - 46 * z, 90 * z, 40 * z); cr.fill()
    cr.set_source_rgba(.9, .9, .88, 1); cr.rectangle(plx - 60 * z, ply - 120 * z, 80 * z, 110 * z); cr.fill()
    rv = clamp((t - w_musi) / .4); cr.set_source_rgba(*rgb(BLUE, .5 + .5 * rv)); cr.rectangle(plx + 360 * z, ply - 10 * z, 600 * z, 70 * z); cr.fill()
    im = to_rgba(s)
    put_chip(im, T('SCHEMATIC', 'ఊహా చిత్రం'), 540, 330, 1, 20)
    put_chip(im, T('THOUSANDS OF HOMES', 'వేల ఇళ్లు'), 540, 620, pop(t, w_thou, w_grav - .1), 34)
    if w_grav - .1 <= t < w_rise: put_chip(im, T('GRAVITY ↘', 'గ్రావిటీ'), 540, 620, ease((t - w_grav) / .25), 34, fg=AMBER)
    put_chip(im, T('GROUND RISES', 'ఎత్తు'), sx(2500), sy(ys(2500)) - 90, pop(t, w_rise, w_pump), 26)
    put_chip(im, T('PUMPING STATION', 'పంపింగ్ స్టేషన్'), px, py - 190 * z - 20, pop(t, w_pump, w_nag - .8, .3), 26, fg=AMBER)
    put_chip(im, T('NAGOLE STP', 'నాగోల్ STP'), plx, ply - 190 * z - 30, ease((t - w_nag + .25) / .25), 30, fg=AMBER)
    put_chip(im, T('MUSI', 'మూసీ'), plx + 660 * z, ply + 110 * z, ease((t - w_musi) / .25) if t >= w_musi else 0, 24)
    return im
def drop_g(t):
    cx, cy, z = g_cam(t); x, y = g_drop_world(t); x2, y2 = g_drop_world(t + .05); dx, dy = x2 - x, y2 - y; n = math.hypot(dx, dy) or 1
    return (x - cx) * z + 540, (y - cy) * z + 1150, S_E, 1, 120, dx / n, dy / n
# ---------- H: Nagole aerial ----------
PH = (468, 576)
ROUTE = [(PH, T('PUMPS', 'పంపులు')), ((585, 700), T('SCREENS', 'స్క్రీన్లు')), ((420, 730), T('GRIT', 'ఇసుక')),
         ((380, 1010), T('BACTERIA TANKS', 'బ్యాక్టీరియా ట్యాంకులు')), ((720, 960), T('CHLORINE', 'క్లోరిన్')), ((930, 420), T('RIVER', 'నది'))]
def h_cam(t): k = ease((t - cut_h) / 1.1); return lerp(2.05, 1.0, k), (lerp(540, PH[0], k), lerp(1150, PH[1], k))
def scene_h(t):
    z, (Sx, Sy) = h_cam(t); a_ = 1 / z
    im = still('F3_plant').transform((W, H), Image.AFFINE, (a_, 0, PH[0] - Sx * a_, 0, a_, PH[1] - Sy * a_), Image.BILINEAR, fillcolor=(30, 40, 35)).convert('RGBA')
    s, cr = surf(); M = lambda p: ((p[0] - PH[0]) * z + Sx, (p[1] - PH[1]) * z + Sy)
    rv = clamp((t - w_musi) / .4) if t >= w_musi else 0
    rk = clamp((t - w_route) / max(.8, (w_num - w_route) + .6)) * (len(ROUTE) - 1)
    if t >= w_route:
        cr.set_line_width(7); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.set_source_rgba(*rgb(AMBER, .95)); cr.set_dash([16, 12], -t * 40); cr.move_to(*M(ROUTE[0][0]))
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
    if t >= w_num:
        k = ease((t - w_num) / 1.3); a = ease((t - w_num) / .2) * (1 - ease((t - cut_j + .7) / .3))
        put_chip(im, T(f'{int(round(320 * k))} MILLION LITRES / DAY', f'రోజుకి {int(round(32 * k))} కోట్ల లీటర్లు'), 540, 1290, a, 34, fg=AMBER)
        put_chip(im, T('SOURCE: INDIAN INFRASTRUCTURE', 'మూలం: INDIAN INFRASTRUCTURE'), 540, 1362, a * .9, 18)
    return im
def drop_h(t): z, (Sx, Sy) = h_cam(t); return Sx, Sy, S_E, 1, 0, 0, 1
render_scene('e', cut_e, cut_f + LD, scene_e)
render_scene('g', cut_g, cut_h + LD, scene_g)
render_scene('h', cut_h, cut_j + LD, scene_h)
# ================= 8: the steel bars (drawn cross-section between the two halves of the bar-screen clip) =================
RACK = lambda y: 580 + (y - 560) * .09
def item(cr, kind, x, y, a=1.):
    cr.save(); cr.translate(x, y); cr.scale(1.8, 1.8)
    if kind == 0:   # bottle
        cr.set_source_rgba(.85, .92, .95, a); cr.rectangle(-36, -14, 62, 28); cr.fill(); cr.set_source_rgba(.2, .45, .9, a); cr.rectangle(26, -7, 12, 14); cr.fill()
    elif kind == 1:   # plastic bag
        cr.set_source_rgba(.55, .75, .95, .85 * a); cr.move_to(-30, 10); cr.curve_to(-40, -30, 10, -40, 30, -15); cr.curve_to(40, 5, 20, 30, -30, 10); cr.fill()
    else:   # cloth
        cr.set_source_rgba(.62, .45, .32, a); cr.move_to(-34, -16)
        for k in range(5): cr.line_to(-34 + k * 17, -16 + (8 if k % 2 else -4))
        cr.line_to(34, 16); cr.line_to(-34, 18); cr.close_path(); cr.fill()
    cr.restore()
ITEMS = [(0, 780, w_stop8 - .25), (1, 960, w_stop8 - .1), (2, 1140, w_stop8 + .05)]
def scene_l(t):
    s, cr = surf(); ink_bg(cr)
    cr.set_source_rgba(.25, .26, .28, 1); cr.rectangle(0, 1300, W, 50); cr.fill()            # channel bed
    g = cairo.LinearGradient(0, 600, 0, 1300); g.add_color_stop_rgba(0, *rgb(BLUE, .55)); g.add_color_stop_rgba(1, .1, .25, .35, .9); cr.set_source(g); cr.rectangle(0, 600, W, 700); cr.fill()
    cr.set_source_rgba(.8, .9, 1, .35); cr.set_line_width(3)
    for k in range(9):
        for j in range(4):
            x0 = ((t * 260 + j * 330 + k * 97) % 1300) - 150; y0 = 640 + k * 72; cr.move_to(x0, y0); cr.line_to(x0 + 60, y0); cr.stroke()
    for k in range(40):   # small dirt passes through the bars
        x0 = ((t * 300 + k * 61) % 1250) - 100; y0 = 630 + (k * 113 % 640); cr.set_source_rgba(.6, .5, .35, .7); cr.arc(x0, y0, 4, 0, 6.3); cr.fill()
    for y_ in range(540, 1310, 36):   # the steel bar rack (bars in section)
        cr.set_source_rgba(.62, .64, .66, 1); cr.arc(RACK(y_), y_, 13, 0, 6.3); cr.fill()
    cr.set_source_rgba(.62, .64, .66, 1); cr.set_line_width(6); cr.move_to(RACK(500), 500); cr.line_to(RACK(1310), 1310); cr.stroke()
    for kind, y_, ta in ITEMS:   # big things stop at the bars
        x_ = RACK(y_) - 80 - 360 * (1 - ease((t - (ta - 1.2)) / 1.2)) if t < ta else RACK(y_) - 80
        item(cr, kind, x_, y_ + (0 if t >= ta else 6 * math.sin(t * 5 + kind)))
    ia = pop(t, w_jam - .1)   # the pumps downstream, protected
    cr.save(); cr.translate(880, 960); cr.rotate(t * 7)
    for k in range(5): cr.rotate(2 * math.pi / 5); cr.set_source_rgba(*rgb(AMBER if ia > .5 else (150, 150, 150), 1)); cr.rectangle(-14, 0, 28, 120); cr.fill()
    cr.restore(); cr.set_source_rgba(.3, .3, .32, 1); cr.arc(880, 960, 24, 0, 6.3); cr.fill()
    im = to_rgba(s)
    put_chip(im, T('STEEL BARS', 'ఇనుప కడ్డీలు'), RACK(500), 440, 1, 28)
    put_chip(im, T('BIG THINGS STOP HERE', 'పెద్దవి ఇక్కడే ఆగుతాయి'), 300, 360, pop(t, w_stop8 - .1, w_jam - .1), 28, fg=AMBER)
    put_chip(im, T('PROTECTS THE PUMPS', 'పంపులకు రక్షణ'), 780, 360, pop(t, w_jam - .1), 28, fg=AMBER)
    put_chip(im, T('PUMP', 'పంపు'), 880, 800, ia, 24)
    return im
render_scene('l', cut_l, cut_m + LD, scene_l)
def drop_k(t): k = ease((t - cut_k) / (cut_l - cut_k + LD)); return lerp(560, 600, k), lerp(1380, 1200, k), S_E, 1, 40, 0, -1
def drop_l(t):
    x = lerp(240, RACK(960) - 34, ease((t - cut_l) / max(.3, w_stop8 - cut_l))) if t < w_stop8 else lerp(RACK(960) + 34, 760, ease((t - w_stop8) / 1.4))
    return x, 960 + 8 * math.sin(t * 4), S_E, 1, 80, 1, 0
def drop_m(t): return 700, 1330 + 10 * math.sin(t * 3), S_E, 1, 0, 0, 1
# ================= 9: fine screens · 10: grit chamber =================
def scene_n(t):
    im, M = kb('F11_finescreen', t, cut_n, cut_o + LD, (540, 900), 1.0, 1.08); s, cr = surf()
    for i in range(10):   # hair: thin strands drift in and catch on the mesh
        ts = w_hair - .2 + i * .06; k = ease((t - ts) / .5)
        if k <= 0: continue
        x0, y0 = 300 + (i * 157 % 500), 420 + (i * 233 % 800); p = M((x0, y0)); cr.set_source_rgba(.12, .1, .08, .9); cr.set_line_width(3)
        cr.move_to(p[0] - 40, p[1] - 160 * (1 - k)); cr.curve_to(p[0] - 10, p[1] - 30 - 160 * (1 - k), p[0] + 20, p[1] + 30 - 160 * (1 - k), p[0] + 50, p[1] - 160 * (1 - k)); cr.stroke()
    for i in range(4):   # wet wipes
        ts = w_wipes - .15 + i * .08; k = ease((t - ts) / .5)
        if k <= 0: continue
        p = M((330 + i * 140, 560 + (i * 211 % 600))); cr.save(); cr.translate(p[0], p[1] - 200 * (1 - k)); cr.rotate(.3 * math.sin(i))
        cr.set_source_rgba(.95, .95, .92, .9); cr.rectangle(-45, -30, 90, 60); cr.fill(); cr.restore()
    im.alpha_composite(to_rgba(s))
    put_chip(im, T('FINE SCREENS', 'సన్నని స్క్రీన్లు'), 540, 330, 1, 28)
    put_chip(im, T('HAIR', 'వెంట్రుకలు'), 300, 1300, pop(t, w_hair), 26, fg=AMBER)
    put_chip(im, T('WET WIPES', 'వెట్ వైప్స్'), 780, 1300, pop(t, w_wipes), 26, fg=AMBER)
    return im
def drop_n(t): k = ease((t - cut_n - .2) / (cut_o - cut_n)); return 600, lerp(520, 1180, k), S_E * lerp(1, .9, math.sin(math.pi * k)), 1, 60, 0, 1
GRAINS = [(520 + (i * 97 % 430), 760 + (i * 151 % 520), i * .015) for i in range(48)]
def scene_o(t):
    im, M = kb('F12_grit', t, cut_o, cut_p, (700, 1000), 1.0, 1.06); s, cr = surf()
    sp = lerp(320, 70, ease((t - w_slows) / .8))
    ph = (t - cut_o) * sp if t < w_slows else (w_slows - cut_o) * 320 + (t - w_slows) * 120
    for k in range(6):   # flow chevrons slow down on 'slows'
        y_ = 560 + ((ph + k * 160) % 960); p = M((760, y_)); cr.set_source_rgba(.85, .95, 1, .8); cr.set_line_width(6)
        cr.move_to(p[0] - 40, p[1] - 22); cr.line_to(p[0], p[1]); cr.line_to(p[0] + 40, p[1] - 22); cr.stroke()
    for x0, y0, dl in GRAINS:   # sand sinks out to the bank
        k = ease((t - w_sand - dl) / 1.2)
        if t < w_sand + dl: continue
        p = M((lerp(x0, 380 + (x0 % 170), k), lerp(y0, 1400 + (y0 % 220), k))); cr.set_source_rgba(.78, .66, .45, 1); cr.arc(p[0], p[1], lerp(7, 5, k), 0, 6.3); cr.fill()
    im.alpha_composite(to_rgba(s))
    put_chip(im, T('GRIT CHAMBER', 'గ్రిట్ ఛాంబర్'), 540, 330, 1, 28)
    put_chip(im, T('WATER SLOWS', 'నీళ్లు నెమ్మది'), 760, 470, pop(t, w_slows, w_sand), 26, fg=AMBER)
    put_chip(im, T('SAND SINKS', 'ఇసుక దిగుతుంది'), 760, 470, pop(t, w_sand, w_wear), 26, fg=AMBER)
    put_chip(im, T('PROTECTS THE MACHINES', 'మెషీన్లకు రక్షణ'), 600, 470, pop(t, w_wear), 26, fg=AMBER)
    return im
def drop_o(t):
    v = lerp(260, 60, ease((t - w_slows) / .8)); y = 820 + min(t - cut_o, w_slows - cut_o) * 260 + max(0, t - w_slows) * 60
    return 800, min(y, 1250), S_E, 1, 50 * v / 260, 0, 1
render_scene('n', cut_n, cut_o + LD, scene_n)
render_scene('o', cut_o, cut_p, scene_o)
# ================= 11, 13–14: inside your water (the drop, magnified) =================
BIG = (540, 900); SB = 12; RB = 26 * SB
def shape_points(n, seed):
    s_ = cairo.ImageSurface(cairo.FORMAT_A8, 10, 10); c = cairo.Context(s_); drop_shape(c, 0, 0, 100); rs = np.random.RandomState(seed); pts = []
    while len(pts) < n:
        u, v = rs.uniform(-.95, .95), rs.uniform(-1.2, 1.4)
        if c.in_fill(u * 100, v * 100) and v > -1.0: pts.append((u, v, rs.uniform(0, 6.28), rs.uniform(.6, 1.4)))
    return pts
DIRT = shape_points(90, 3)
def grow(t, t0, p0, d=.7):
    k = ease((t - t0) / d); return lerp(p0[0], BIG[0], k), lerp(p0[1], BIG[1], k), lerp(S_E, SB, k), k
def big_drop_bg(t, t0, bgname, cr):
    """background fades from the previous shot's picture to ink as we enter the drop"""
    ink_bg(cr)
def scene_p(t):
    x, y, sc, k = grow(t, cut_p, drop_o(cut_p)[:2]); r = 26 * sc
    base = still('F12_grit').convert('RGBA') if k < 1 else None
    s, cr = surf()
    if base is not None: ink_bg(cr); bg = Image.blend(base, to_rgba(s), k); s, cr = surf()
    else: ink_bg(cr); bg = None
    # interior: clear-looking water
    cr.save(); drop_shape(cr, x, y, r); cr.clip()
    g = cairo.RadialGradient(x, y, 0, x, y, r * 1.6); g.add_color_stop_rgba(0, .55, .78, .82, k); g.add_color_stop_rgba(1, .25, .45, .55, k); cr.set_source(g); cr.paint()
    cr.set_source_rgba(*rgb(AMBER, 1 - k)); cr.paint()
    rev = 0 if t < w_isnt else ease((t - w_isnt) / .7) * 2.2 * r   # the lens sweep reveals what's dissolved
    if rev > 0:
        for i, (u, v, ph, sz) in enumerate(DIRT):
            px, py = x + u * r + 6 * math.sin(t * 1.3 + ph), y + v * r + 6 * math.cos(t * 1.1 + ph)
            if math.hypot(px - x, py - (y + .2 * r)) > rev: continue
            typ = i % 3; hi = 1.0
            if t >= W3[0]: cur = max(j for j in range(3) if t >= W3[j]); hi = 1.0 if typ == cur else .35
            if typ == 0: cr.set_source_rgba(.55, .38, .2, hi); cr.arc(px, py, 11 * sz, 0, 6.3); cr.fill()
            elif typ == 1: cr.set_source_rgba(1, 1, 1, .9 * hi); cr.set_line_width(3); cr.arc(px, py, 8 * sz, 0, 6.3); cr.stroke()
            else: cr.set_source_rgba(.3, .2, .1, hi); cr.arc(px, py, 7 * sz, 0, 6.3); cr.fill()
        if rev < 2.2 * r: cr.set_source_rgba(*rgb(AMBER, .9)); cr.set_line_width(5); cr.arc(x, y + .2 * r, rev, 0, 6.3); cr.stroke()
    cr.restore(); drop_shape(cr, x, y, r); cr.set_source_rgba(*rgb(AMBER, 1)); cr.set_line_width(lerp(0, 7, k)); cr.stroke()
    im = to_rgba(s) if bg is None else (bg.alpha_composite(to_rgba(s)) or bg)
    put_chip(im, T('YOUR WATER, MAGNIFIED', 'మీ నీళ్లు, దగ్గరగా'), 540, 330, k, 24, fg=AMBER)
    put_chip(im, T('LOOKS CLEAN', 'శుభ్రంగా కనిపిస్తుంది'), 540, 640, pop(t, w_looks, w_isnt) * k, 28)
    put_chip(im, T("IT ISN'T", 'కానీ కాదు'), 540, 640, pop(t, w_isnt, w_diss), 28, fg=AMBER)
    if t >= w_diss: put_chip(im, T('DISSOLVED DIRT', 'కరిగిన మురికి'), 540, 640, pop(t, w_diss, W3[0] if not TE else None), 28, fg=AMBER)
    labs = [T('FOOD', 'ఆహారం'), T('SOAP', 'సబ్బు'), T('HUMAN WASTE', 'మానవ వ్యర్థాలు')]
    for j in range(3):
        if t >= W3[j]: put_chip(im, labs[j], 540, 1250, pop(t, W3[j], W3[j + 1] if j < 2 else None, .15), 30, fg=AMBER)
    return im
def drop_p(t): return BIG[0], BIG[1], SB, 0, 0, 0, 1
def drop_q(t): k = ease((t - cut_q) / (cut_r - cut_q)); return 540, lerp(1150, 1060, k), S_E, 1, 30, 0, -1
BACT = shape_points(16, 7); AMM = shape_points(30, 11)
CLU = [(-.45, .3), (.4, .1), (0, .95)]
def scene_r(t):
    x, y, sc, k = grow(t, cut_r, drop_q(cut_r)[:2]); r = 26 * sc
    s, cr = surf(); ink_bg(cr); base = still('F10_aeration').convert('RGBA') if k < 1 else None
    if base is not None: bg = Image.blend(base, to_rgba(s), k); s, cr = surf()
    else: bg = None
    air = (cut_r + .3 <= t < w_without) and not (w_onoff <= t < w_with and int((t - w_onoff) / .45) % 2 == 1)   # air on in L13; L14 shows the on/off cycle
    cr.save(); drop_shape(cr, x, y, r); cr.clip()
    g = cairo.RadialGradient(x, y, 0, x, y, r * 1.6); g.add_color_stop_rgba(0, .22, .3, .26, k); g.add_color_stop_rgba(1, .1, .15, .14, k); cr.set_source(g); cr.paint()
    cr.set_source_rgba(*rgb(AMBER, 1 - k)); cr.paint()
    if air:   # bubbles from the blowers
        for i in range(26):
            u = -.85 + (i * .37 % 1.7); ph = (t * .55 + i * .13) % 1; cr.set_source_rgba(.85, .95, 1, .7); cr.set_line_width(2.5)
            cr.arc(x + u * r, y + (1.45 - 2.6 * ph) * r, 9 + i % 4 * 3, 0, 6.3); cr.stroke()
    eat = ease((t - w_eat) / 1.6)
    for i, (u, v, ph, sz) in enumerate(DIRT[:60]):   # the dirt in your water gets eaten
        if eat >= 1: break
        cr.set_source_rgba(.55, .38, .2, k); cr.arc(x + u * r + 5 * math.sin(t + ph), y + v * r, 9 * sz * (1 - eat), 0, 6.3); cr.fill()
    cl = ease((t - w_clump) / 1.4)
    for i, (u, v, ph, sz) in enumerate(BACT):   # bacteria: swim, eat, clump into brown flakes
        cu, cv = CLU[i % 3]; cu += .12 * math.sin(t * 1.1 + i % 3 * 2); cv += .1 * math.cos(t * .9 + i % 3); bu = lerp(u + .08 * math.sin(t * 1.7 + ph), cu + .09 * math.cos(i), cl); bv = lerp(v + .08 * math.cos(t * 1.3 + ph), cv + .09 * math.sin(i * 2), cl)
        col = (lerp(.45, .5, cl), lerp(.62, .33, cl), lerp(.3, .15, cl))
        cr.save(); cr.translate(x + bu * r, y + bv * r); cr.rotate(ph + t * (.6 * (1 - cl) + .25)); cr.set_source_rgba(*col, k)
        cr.rectangle(-22, -8, 44, 16); cr.fill(); cr.arc(-22, 0, 8, 0, 6.3); cr.fill(); cr.arc(22, 0, 8, 0, 6.3); cr.fill(); cr.restore()
    if t >= w_amm:   # ammonia → nitrate (air) → nitrogen gas (no air)
        for i, (u, v, ph, sz) in enumerate(AMM):
            ta = w_amm + i * .02
            if t < ta: continue
            n2 = ease((t - w_n2 - i * .03) / 1.6)
            px, py = x + u * r + 4 * math.sin(t * 2 + ph), y + v * r - (y + v * r + 120) * n2
            col = (.95, .85, .3) if t < w_nitra + i * .02 else ((.45, .7, 1) if t < w_n2 else (.9, .95, 1))
            if n2 > 0: cr.restore(); cr.save()   # N₂ leaves the water: drawn unclipped
            cr.set_source_rgba(*col, 1); cr.arc(px, py, 7, 0, 6.3); cr.fill()
            if n2 > 0: cr.arc(px + 12, py, 7, 0, 6.3); cr.fill()
    cr.restore(); drop_shape(cr, x, y, r); cr.set_source_rgba(*rgb(AMBER, 1)); cr.set_line_width(lerp(0, 7, k)); cr.stroke()
    im = to_rgba(s) if bg is None else (bg.alpha_composite(to_rgba(s)) or bg)
    put_chip(im, T('INSIDE YOUR WATER · BACTERIA', 'మీ నీళ్లలో · బ్యాక్టీరియా'), 540, 330, k * (1 - ease((t - w_onoff) / .3)), 24, fg=AMBER)
    if t >= w_onoff: put_chip(im, T('SIMPLIFIED · TYPICAL SBR PROCESS', 'సరళీకరించిన చిత్రం · SBR ప్రక్రియ'), 540, 330, ease((t - w_onoff) / .3), 20)
    put_chip(im, T('AIR IN', 'గాలి లోపలికి'), 540, 640, pop(t, w_air13, w_eat), 28, fg=AMBER)
    put_chip(im, T('EATING THE DIRT', 'మురికి తినేస్తున్నాయి'), 540, 640, pop(t, w_eat, w_clump), 28, fg=AMBER)
    put_chip(im, T('BROWN FLAKES', 'గోధుమ ముద్దలు'), 540, 640, pop(t, w_clump, w_onoff), 28, fg=AMBER)
    put_chip(im, T('AIR ON ↔ OFF', 'గాలి ఆన్ / ఆఫ్'), 540, 640, pop(t, w_onoff, w_with), 28)
    put_chip(im, T('AIR ON', 'గాలి ఆన్'), 540, 640, pop(t, w_with, w_without), 28, fg=AMBER)
    put_chip(im, T('AIR OFF', 'గాలి ఆఫ్'), 540, 640, pop(t, w_without), 28, fg=(160, 210, 255))
    put_chip(im, T('AMMONIA (FROM URINE)', 'అమ్మోనియా (మూత్రం నుంచి)'), 540, 1250, pop(t, w_amm, w_nitra), 26, fg=(250, 220, 90))
    put_chip(im, T('→ NITRATE', 'నైట్రేట్‌గా మారుతుంది'), 540, 1250, pop(t, w_nitra, w_n2), 26, fg=(130, 190, 255))
    put_chip(im, T('→ NITROGEN GAS (N₂)', 'నైట్రోజన్ గ్యాస్‌గా (N2)'), 540, 1250, pop(t, w_n2, w_most), 26, fg=CREAM)
    if t >= w_most:
        put_chip(im, T('N₂ ≈ 78% OF THE AIR WE BREATHE', 'మనం పీల్చే గాలిలో దాదాపు 78% నైట్రోజన్'), 540, 1250, ease((t - w_most) / .25), 26, fg=AMBER)
        put_chip(im, T('SOURCE: NASA EARTH FACT SHEET', 'మూలం: NASA EARTH FACT SHEET'), 540, 1318, ease((t - w_most) / .25), 18)
    return im
def drop_r(t): return BIG[0], BIG[1], SB, 0, 0, 0, 1
render_scene('p', cut_p, cut_q + LD, scene_p)
render_scene('r', cut_r, cut_s + LD, scene_r)
# ================= 15–16: settling and draw-off (tank cross-section) =================
FLK = [(130 + (i * 89 % 820), 680 + (i * 131 % 560), i) for i in range(140)]
TOPW = 640
def scene_s(t):
    s, cr = surf(); ink_bg(cr)
    drawn = ease((t - w_pipe - .5) / 1.6); lvl = TOPW + 70 * drawn
    sink = ease((t - w_sink) / 2.4); clr = ease((t - w_clear) / 1.0); still_ = ease((t - w_still) / .8)
    g = cairo.LinearGradient(0, lvl, 0, 1300)
    g.add_color_stop_rgba(0, lerp(.42, .55, sink * .5 + clr * .5), lerp(.36, .7, sink * .5 + clr * .5), lerp(.25, .72, sink * .5 + clr * .5), 1)
    g.add_color_stop_rgba(1, .3, .24, .16, 1); cr.set_source(g); cr.rectangle(100, lvl, 880, 1300 - lvl); cr.fill()
    if t < w_stop15 + .6:   # bubbles while the air is on
        a = 1 - ease((t - w_stop15) / .6)
        for i in range(30):
            ph = (t * .7 + i * .11) % 1; cr.set_source_rgba(.9, .97, 1, .6 * a); cr.set_line_width(2); cr.arc(140 + i * 28, 1280 - ph * (1280 - lvl), 6 + i % 3 * 2, 0, 6.3); cr.stroke()
    for x0, y0, i in FLK:   # flakes: churn, go still, sink into a sludge layer
        jit = (1 - still_) * 14; xx = x0 + jit * math.sin(t * 3 + i); yy = lerp(y0 + jit * math.cos(t * 2.6 + i), 1210 + (i * 7 % 80), sink)
        cr.set_source_rgba(.42, .3, .17, 1); cr.arc(xx, max(yy, lvl + 10), 7 + i % 3, 0, 6.3); cr.fill()
    if clr > 0:   # the clear layer on top
        cr.set_source_rgba(.75, .92, .95, .25 * clr); cr.rectangle(100, lvl, 880, 300); cr.fill()
    cr.set_source_rgba(.55, .56, .58, 1); cr.set_line_width(16); cr.move_to(92, 520); cr.line_to(92, 1308); cr.line_to(988, 1308); cr.line_to(988, 520); cr.stroke()
    for i in range(6): cr.set_source_rgba(.4, .4, .42, 1); cr.rectangle(150 + i * 150, 1288, 60, 10); cr.fill()   # diffusers
    dk = ease((t - w_pipe) / .6)   # the decanter arm lowers into the top layer and draws it off
    if dk > 0:
        cr.set_source_rgba(.75, .76, .78, 1); cr.set_line_width(22); cr.move_to(1060, 460); cr.line_to(lerp(1060, 860, dk), lerp(460, lvl + 30, dk)); cr.stroke()
        cr.set_source_rgba(.75, .76, .78, 1); cr.rectangle(lerp(1060, 860, dk) - 60, lerp(460, lvl + 30, dk) - 12, 120, 24); cr.fill()
    im = to_rgba(s)
    put_chip(im, T('BACTERIA TANK · SIDE VIEW', 'బ్యాక్టీరియా ట్యాంక్ · పక్క నుంచి'), 540, 330, 1, 22)
    put_chip(im, T('AIR OFF', 'గాలి ఆఫ్'), 540, 450, pop(t, w_stop15, w_sink), 28, fg=(160, 210, 255))
    put_chip(im, T('FLAKES SINK', 'ముద్దలు దిగుతాయి'), 540, 450, pop(t, w_sink, w_clear), 28, fg=AMBER)
    put_chip(im, T('CLEARER WATER ON TOP', 'పైన శుభ్రమైన నీళ్లు'), 540, 450, pop(t, w_clear, w_pipe), 28, fg=AMBER)
    put_chip(im, T('DECANTER TAKES ONLY THE TOP', 'పై పొర మాత్రమే బయటికి'), 540, 450, pop(t, w_pipe), 28, fg=AMBER)
    return im
def drop_s(t):
    clr = ease((t - w_clear) / 1.0); dk = ease((t - w_pipe - .3) / 1.4)
    x = lerp(540, 1030, dk); y = lerp(TOPW + 50 + 6 * math.sin(t * 2), 470, ease((t - w_pipe - .9) / .8))
    return x, y, S_E * (1 + .12 * clr * (1 - dk)), 1, 60 * dk, 1, 0
render_scene('s', cut_s, cut_t + LD, scene_s)
# ================= 17: chlorine · 18: where the dirt went · 19: lab · 20: river / tankers / comparison =================
ZZ = [(685, 413), (300, 413), (300, 573), (782, 573), (800, 753), (272, 753), (272, 972), (904, 972), (928, 1273), (199, 1273)]
ZC = plen(ZZ)
def scene_t(t):
    im, M = kb('F13_chlorine', t, cut_t, cut_u + LD, (540, 840), 1.0, 1.05); s, cr = surf()
    cr.set_line_width(6); cr.set_source_rgba(*rgb(AMBER, .85)); cr.set_dash([20, 16], -t * 70); cr.move_to(*M(ZZ[0]))
    for p in ZZ[1:]: cr.line_to(*M(p))
    cr.stroke(); cr.set_dash([]); im.alpha_composite(to_rgba(s))
    put_chip(im, T('CHLORINE TANK', 'క్లోరిన్ ట్యాంక్'), 540, 300, pop(t, w_chl - .3), 28, fg=AMBER)
    put_chip(im, T('BUILT TO DISINFECT', 'శుద్ధి చేయడానికి'), 540, 362, pop(t, w_chl), 20)
    return im
def drop_t(t):
    z = lerp(1.0, 1.05, clamp((t - cut_t) / (cut_u + LD - cut_t))); x, y, dx, dy = along(ZZ, ZC, ZC[-1] * ease((t - w_pass + .3) / (cut_u - w_pass + .6)))
    return (x - 540) * z + 540, (y - 840) * z + 840, S_E, 1, 60, dx, dy
def scene_u(t):
    s, cr = surf(); ink_bg(cr); C = (540, 900)
    parts = [(math.cos(i * 2.4 + t * .5) * (40 + i % 7 * 14) + 6 * math.sin(t * 2 + i), math.sin(i * 2.4 + t * .5) * (40 + i % 7 * 14) + 6 * math.cos(t * 1.7 + i), i % 3, i) for i in range(60)]
    dest = {0: (300, 560), 1: (780, 560), 2: (540, 1220)}; when = {0: w_gas, 1: w_wat18, 2: w_more}
    for dx, dy, g_, i in parts:
        k = ease((t - when[g_] - (i % 10) * .03) / .9); d = dest[g_]
        px, py = lerp(C[0] + dx, d[0] + dx * .7, k), lerp(C[1] + dy, d[1] + dy * .7, k) - (90 * k if g_ == 0 else 0)
        if k < .5: cr.set_source_rgba(.45, .32, .18, 1); cr.arc(px, py, 12, 0, 6.3); cr.fill()
        elif g_ == 0: cr.set_source_rgba(.85, .9, .95, .8); cr.set_line_width(3); cr.arc(px, py, 11, 0, 6.3); cr.stroke()
        elif g_ == 1: cr.set_source_rgba(*rgb(BLUE, 1)); drop_shape(cr, px, py, 9); cr.fill()
        else: cr.save(); cr.translate(px, py); cr.rotate(i); cr.set_source_rgba(.45, .6, .3, 1); cr.rectangle(-16, -6, 32, 12); cr.fill(); cr.restore()
    for g_ in range(3):
        k = ease((t - when[g_]) / .5)
        if k > 0: d = dest[g_]; cr.set_source_rgba(*rgb(AMBER, .6 * k)); cr.set_line_width(3); cr.move_to(*C); cr.line_to(lerp(C[0], d[0], k * .8), lerp(C[1], d[1], k * .8)); cr.stroke()
    im = to_rgba(s)
    put_chip(im, T('AND THE DIRT?', 'మరి ఆ మురికి?'), 540, 640, pop(t, at[18]) * (1 - ease((t - w_gas) / .25)), 32, fg=AMBER)
    put_chip(im, T('GAS', 'గ్యాస్'), 300, 400, pop(t, w_gas + .3), 28)
    put_chip(im, T('WATER', 'నీళ్లు'), 780, 400, pop(t, w_wat18 + .3), 28, fg=(160, 210, 255))
    put_chip(im, T('MORE BACTERIA', 'కొత్త బ్యాక్టీరియా'), 540, 1330, pop(t, w_more + .3), 28, fg=(170, 210, 120))
    return im
def scene_v(t):
    im, M = kb('F14_sludgetruck', t, cut_v, cut_w + LD, (420, 700), 1.0, 1.08)
    put_chip(im, T('EXTRA FLAKES = SLUDGE', 'ఎక్కువైన ముద్దలు = స్లడ్జ్'), 540, 330, pop(t, cut_v + .2), 28, fg=AMBER)
    put_chip(im, T('WATER SQUEEZED OUT', 'నీళ్లు తీసేశాక'), 540, 1300, pop(t, w_removed - .1), 26)
    return im
def scene_w(t):
    im, M = kb('F4_lab', t, cut_w, cut_x + LD, (481, 900), 1.0, 1.07)
    put_chip(im, T('TESTED', 'టెస్ట్'), M((481, 600))[0], M((481, 600))[1], pop(t, w_tested), 30, fg=AMBER)
    put_chip(im, T('POLLUTION CONTROL BOARD CHECKS', 'పొల్యూషన్ కంట్రోల్ బోర్డ్ తనిఖీ'), 540, 1250, pop(t, w_board), 26, fg=AMBER)
    put_chip(im, T('SOURCE: TGPCB REPORT TO THE NGT', 'మూలం: TGPCB నివేదిక (NGT)'), 540, 1318, pop(t, w_board), 18)
    return im
def scene_y(t):
    im, M = kb('F5_tanker', t, cut_y, cut_z + LD, (520, 900), 1.0, 1.07)
    put_chip(im, T('GARDENS', 'గార్డెన్లు'), *M((812, 1180)), pop(t, w_gard), 28, fg=AMBER)
    put_chip(im, T('BUILDING SITES', 'కన్‌స్ట్రక్షన్ సైట్లు'), *M((470, 330)), pop(t, w_build), 28, fg=AMBER)
    put_chip(im, T('NOT DRINKING WATER', 'తాగే నీళ్లు కావు'), 540, 1290, pop(t, w_drink), 30, fg=(255, 120, 100))
    return im
def scene_z(t):
    im, M = kb('F4_lab', t, cut_z, cut_aa + LD, (640, 1000), 1.08, 1.14)
    put_chip(im, T('ILLUSTRATIVE', 'ఉదాహరణ'), 540, 330, 1, 20)
    put_chip(im, T('WHAT YOU FLUSHED', 'మీరు ఫ్లష్ చేసింది'), *M((800, 740)), pop(t, cut_z + .1), 26, fg=(220, 180, 120))
    put_chip(im, T('AFTER THE PLANT', 'ప్లాంట్ తర్వాత'), *M((430, 580)), pop(t, cut_z + .4), 26, fg=AMBER)
    return im
def drop_u(t): return 540, 900, S_E, 0, 0, 0, 1
def drop_v(t): return 540, 900, S_E, 0, 0, 0, 1
def drop_w(t):
    z = lerp(1.0, 1.07, clamp((t - cut_w) / (cut_x + LD - cut_w))); y = lerp(560, 880, ease((t - w_tested + .3) / .7))
    return (481 - 481) * z + 481, (y - 900) * z + 900, S_E, 1, 30, 0, 1
def drop_x(t): k = ease((t - w_musi20 + .2) / .8); return 540, lerp(1050, 1250, k), S_E, 1, 50, 0, 1
def drop_y(t): k = ease((t - cut_y - .1) / 1.4); return lerp(330, 700, k), lerp(760, 1150, k) - 120 * math.sin(math.pi * k), S_E, 1, 60, .7, .7
def drop_z(t): z = lerp(1.08, 1.14, clamp((t - cut_z) / (cut_aa + LD - cut_z))); return (481 - 640) * z + 640, (880 - 1000) * z + 1000, S_E, 1, 0, 0, 1
for nm, a_, b_, fn in (('t', cut_t, cut_u + LD, scene_t), ('u', cut_u, cut_v + LD, scene_u), ('v', cut_v, cut_w + LD, scene_v),
                       ('w', cut_w, cut_x + LD, scene_w), ('y', cut_y, cut_z + LD, scene_y), ('z', cut_z, cut_aa + LD, scene_z)):
    render_scene(nm, a_, b_, fn)
# ================= 21: the whole journey, then the workers too small to see =================
RP = [(540, 380), (540, 520), (300, 640), (300, 800), (760, 860), (760, 940), (560, 1000), (360, 1060), (560, 1120), (760, 1180), (540, 1290)]
RPL = [T('FLUSH', 'ఫ్లష్'), T('BUILDING', 'బిల్డింగ్'), T('SEWERS', 'డ్రైనేజీ'), '', T('PUMPS', 'పంపులు'), T('SCREENS', 'స్క్రీన్లు'), T('GRIT', 'ఇసుక'),
       T('BACTERIA', 'బ్యాక్టీరియా'), T('CHLORINE', 'క్లోరిన్'), T('TESTED', 'టెస్ట్'), T('RIVER', 'నది')]
RC = plen(RP)
def scene_bb(t):
    s, cr = surf(); ink_bg(cr)
    dr = ease((t - cut_bb) / max(.5, w_whole - cut_bb)) * RC[-1]
    cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.set_line_join(cairo.LINE_JOIN_ROUND); cr.set_source_rgba(*rgb(BLUE, .9)); cr.set_line_width(14); cr.move_to(*RP[0])
    for i in range(1, len(RP)):
        if dr <= RC[i - 1]: break
        k = clamp((dr - RC[i - 1]) / (RC[i] - RC[i - 1])); cr.line_to(lerp(RP[i - 1][0], RP[i][0], k), lerp(RP[i - 1][1], RP[i][1], k))
    cr.stroke()
    bk = ease((t - w_back) / .8)
    if bk > 0:   # given back: the water returns to the city's river and the cycle closes
        cr.set_source_rgba(*rgb(BLUE, .5)); cr.rectangle(0, 1280, W, 60 * bk); cr.fill()
        cr.set_source_rgba(*rgb(AMBER, .7)); cr.set_dash([14, 12], -t * 60); cr.set_line_width(4); cr.move_to(540, 1290)
        cr.curve_to(1000, 1200, 1000, 500, lerp(1000, 560, bk), lerp(1000, 380, bk)); cr.stroke(); cr.set_dash([])
    for i, p in enumerate(RP):
        if dr >= RC[i] - 1 and RPL[i]: cr.set_source_rgba(*rgb(CREAM, 1)); cr.arc(p[0], p[1], 9, 0, 6.3); cr.fill()
    im = to_rgba(s)
    prog = keyed([(w_whole, 0), (w_back + .2, RC[-1])], t)
    for i, p in enumerate(RP):
        if RPL[i] and prog >= RC[i] - 1: put_chip(im, RPL[i], p[0] + (150 if p[0] <= 540 else -150), p[1], ease((prog - RC[i]) / 60 + 1), 20, fg=AMBER if i == len(RP) - 1 else CREAM)
    put_chip(im, T('UNDER OUR CITY', 'మన సిటీ కింద'), 540, 300, pop(t, cut_bb + .2), 26, fg=AMBER)
    return im
def drop_bb(t):
    x, y, dx, dy = along(RP, RC, keyed([(w_whole, 0), (w_back + .2, RC[-1])], t)); return x, y, S_E * .9, 1, 70, dx, dy
render_scene('bb', cut_bb, cut_cc + LD, scene_bb)
# ================= the one subject: drop per segment =================
def drop_c(t):
    if t < w_follow: return None
    b = ease((t - w_follow) / .45); sk = ease((t - (at[2] + LN[2]['dur'])) / max(.3, cut_d - at[2] - LN[2]['dur']))
    return lerp(640, 700, sk), lerp(1050, 1120, sk) - 40 * b * (1 - sk), S_D * b * (1 - .25 * sk), b, 0, 0, 1
def drop_j(t): k = ease((t - w_lift7 + .1) / 1.0); return lerp(560, 760, k), lerp(1240, 760, k), S_E, 1, 90 * k * (1 - k) * 4, .4, -1
NONE_ = lambda t: (540, 900, S_E, 0, 0, 0, 1)
ORDER = [('a', None), ('b', None), ('c', drop_c), ('d', drop_d), ('e', drop_e), ('f', lambda t: (540 + 22 * math.sin(t * 2.1), 1150, S_E, 1, 50, 0, -1)),
         ('g', drop_g), ('h', drop_h), ('j', drop_j), ('k', drop_k), ('l', drop_l), ('m', drop_m), ('n', drop_n), ('o', drop_o), ('p', drop_p), ('q', drop_q),
         ('r', drop_r), ('s', drop_s), ('t', drop_t), ('u', drop_u), ('v', drop_v), ('w', drop_w), ('x', drop_x), ('y', drop_y), ('z', drop_z),
         ('aa', NONE_), ('bb', drop_bb), ('cc', NONE_)]
NAMES = [o[0] for o in ORDER]; DROPF = dict(ORDER)
LENS = set(NAMES) - {'a', 'b', 'c', 'p', 'r'}
def active(t):
    cur = None
    for name in NAMES:
        if t >= SEG[name][0] - 1e-6: cur = name
    return cur
def drop_state(t):
    n = active(t); i = NAMES.index(n); t0 = SEG[n][0]; fn = DROPF[n]; cur = fn(t) if fn else None
    if n in LENS and t < t0 + LD and i > 0:
        pf = DROPF[NAMES[i - 1]]; prev = pf(t) if pf else None; k = ease((t - t0) / LD)
        if prev and cur: return tuple(lerp(a_, b_, k) for a_, b_ in zip(prev, cur)), k
        return (cur or prev or NONE_(t)), k
    return cur, None
# ================= composite (15 s chunks, resumable) =================
class Reader:
    def __init__(s, f, start):
        s.p = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', f'{start / FPS:.4f}', '-i', f, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE); s.i = start; s.last = None
    def get(s, i):
        while s.i <= i:
            b = s.p.stdout.read(W * H * 3)
            if len(b) == W * H * 3: s.last = np.frombuffer(b, np.uint8).reshape(H, W, 3)
            s.i += 1
        return s.last
STAGES = [r[1] for r in ROUTE]
STRIP_T = [cut_j, cut_k, cut_o, cut_q, cut_t, cut_x]
def strip(im, cur, a):
    s, cr = surf(); x0, x1, y = 70, 1010, 262
    cr.set_source_rgba(*rgb(INK, .85 * a)); cr.rectangle(x0 - 10, y - 36, x1 - x0 + 20, 72); cr.fill(); n = len(STAGES); cw = (x1 - x0) / n
    for i in range(n):
        cx = x0 + cw * (i + .5)
        if i < n - 1: cr.set_source_rgba(*rgb(AMBER if i < cur else (100, 100, 100), a)); cr.set_line_width(3); cr.move_to(cx + 10, y + 20); cr.line_to(cx + cw - 10, y + 20); cr.stroke()
        col = AMBER if i == cur else ((230, 226, 215) if i < cur else (110, 108, 104)); cr.set_source_rgba(*rgb(col, a)); cr.arc(cx, y + 20, 7 if i != cur else 9, 0, 6.3); cr.fill()
    im.alpha_composite(to_rgba(s)); f = font(20 if TE else 17); d = ImageDraw.Draw(im)
    for i, st in enumerate(STAGES):
        cx = x0 + cw * (i + .5); col = AMBER if i == cur else ((230, 226, 215) if i < cur else (140, 138, 132))
        lab = st.split(' ')[0] + (' ✓' if i == 5 and cur == 5 else ''); d.text((cx, y - 8), lab, font=f, fill=col + (int(255 * a),), anchor='mm')
yy_ = np.mgrid[0:H, 0:W]
lab_musi = T('ILLUSTRATIVE · MUSI RIVER, HYDERABAD', 'ఉదాహరణ చిత్రం · మూసీ నది, హైదరాబాద్')
def overlay(name, im, cr, t):
    """per-shot overlays on footage"""
    if name in ('d',) or (name == 'e' and t < cut_e + LD):
        for ts, tm, kind, prm in JOIN:
            if t < ts or t >= tm + .25: continue
            if kind == 'above': sx_ = D3; yy2 = -60 + 1800 * max(0, t - ts - .3)
            else: yb = branch_y(t, prm); sx_ = lerp(D3 + 190, D3, ease((t - ts) / .3)); yy2 = yb
            if t < tm: drop_ctx(cr, sx_, min(yy2, y3(t)) if kind == 'above' else yy2, .5, 1, 0)
            else: k = (t - tm) / .25; cr.set_source_rgba(*rgb(AMBER, .8 * (1 - k))); cr.set_line_width(4); cr.arc(D3, y3(t), 34 + 60 * k, 0, 6.3); cr.stroke()
        if w_every <= t < w_every + .9:
            a = math.sin(math.pi * (t - w_every) / .9)
            for k in range(-4, 4):
                yb = branch_y(t, k)
                if 60 < yb < bend_y(t) - 60:
                    g = cairo.RadialGradient(D3 + 150, yb, 0, D3 + 150, yb, 70); g.add_color_stop_rgba(0, *rgb(AMBER, .6 * a)); g.add_color_stop_rgba(1, *rgb(AMBER, 0)); cr.set_source(g); cr.arc(D3 + 150, yb, 70, 0, 6.3); cr.fill()
    if name == 'cc':   # the hardest workers, too small to see: a microscope ring over the river
        k = ease((t - w_small + .3) / .5) * (1 - ease((t - CL + .3) / .4))
        if k > 0:
            R = 210 * k; cx, cy = 540, 1000
            cr.save(); cr.arc(cx, cy, R, 0, 6.3); cr.clip(); cr.set_source_rgba(.12, .2, .18, .92); cr.paint()
            cr.translate(cx + 20 * math.sin(t * 1.4), cy); cr.rotate(.4 + .15 * math.sin(t * 2)); cr.set_source_rgba(.5, .62, .3, 1)
            cr.rectangle(-60, -22, 120, 44); cr.fill(); cr.arc(-60, 0, 22, 0, 6.3); cr.fill(); cr.arc(60, 0, 22, 0, 6.3); cr.fill(); cr.restore()
            cr.set_source_rgba(*rgb(AMBER, k)); cr.set_line_width(6); cr.arc(cx, cy, R, 0, 6.3); cr.stroke()
def chips_after(name, im, t):
    if name == 'b': put_chip(im, lab_musi, 540, 250, 1, 24)
    if name == 'k':
        for txt, p, w_ in ((T('BOTTLES', 'బాటిల్స్'), (430, 880), w_bot), (T('PLASTIC', 'ప్లాస్టిక్'), (760, 600), w_pla), (T('CLOTH', 'బట్టలు'), (860, 440), w_clo)):
            put_chip(im, txt, p[0], p[1], pop(t, w_, None, .15), 26, fg=AMBER)
    if name == 'm': put_chip(im, T('THE RAKE PULLS IT OUT', 'రేక్ బయటికి లాగుతుంది'), 540, 330, pop(t, w_rake), 26, fg=AMBER)
    if name == 'q': put_chip(im, T('BACTERIA TANK', 'బ్యాక్టీరియా ట్యాంక్'), 540, 330, pop(t, cut_q + .2), 28, fg=AMBER)
    if name == 'x': put_chip(im, T('BACK TO THE MUSI', 'మళ్లీ మూసీలోకి'), 540, 330, pop(t, w_musi20), 28, fg=AMBER)
    if name == 'cc': put_chip(im, T('BACTERIA, ×1000', 'బ్యాక్టీరియా, ×1000'), 540, 1260, ease((t - w_small) / .3) * (1 - ease((t - CL + .3) / .4)), 22)
NF = round(END * FPS); CH = 450
def chunk(c0):
    out = f'{S}/c_{c0 // CH:03d}.mp4'
    if os.path.exists(out): return out
    RD = {}
    def frame_of(name, t):
        idx = int(round((t - SEG[name][0]) * FPS))
        if name not in RD: RD[name] = Reader(SEG[name][2], max(0, idx))
        return RD[name].get(idx)
    wr = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', *ENC, out + '.tmp.mp4'], stdin=subprocess.PIPE)
    for fi in range(c0, min(NF, c0 + CH)):
        t = fi / FPS; n = active(t); i = NAMES.index(n)
        base = frame_of(n, t).astype(np.float32); dstate, lk = drop_state(t)
        if lk is not None:
            old = frame_of(NAMES[i - 1], t).astype(np.float32); cx, cy = (dstate[0], dstate[1]) if dstate else (540, 900)
            R = lerp(30, 2300, lk); dist = np.sqrt((yy_[1] - cx) ** 2 + (yy_[0] - cy) ** 2)
            m = np.clip((R - dist) / 40 + .5, 0, 1)[..., None]; ring = np.exp(-((dist - R) / 14) ** 2)[..., None] * (1 - lk * .6)
            base = old * (1 - m) + base * m; base = base * (1 - ring) + np.array(AMBER, np.float32) * ring
        im = Image.fromarray(base.clip(0, 255).astype(np.uint8)).convert('RGBA'); s, cr = surf()
        overlay(n, im, cr, t)
        if dstate and dstate[3] > .01: x, y, sc, a, tail, dx, dy = dstate; drop_ctx(cr, x, y, sc, a, tail, dx, dy)
        im.alpha_composite(to_rgba(s)); chips_after(n, im, t)
        if dstate and dstate[3] > .3 and t >= w_your and not (n == 'h' and t >= w_route) and n not in ('p', 'r', 'bb') and sc < 3:
            x, y = dstate[0], dstate[1]; put_chip(im, T('YOUR WATER', 'మీ నీళ్లు'), x + 150 if x < 700 else x - 150, y + 4, ease((t - w_your) / .3) * min(1, dstate[3]), 24, fg=AMBER)
        if cut_j - .8 <= t < cut_aa:
            cur = max(j for j, tj in enumerate(STRIP_T) if t >= tj - .8); strip(im, cur, ease((t - cut_j + .8) / .4) * (1 - ease((t - cut_aa + .3) / .3)))
        wr.stdin.write(im.convert('RGB').tobytes())
    wr.stdin.close(); assert wr.wait() == 0; os.replace(out + '.tmp.mp4', out); print('chunk', c0 // CH, flush=True); return out
outs = [chunk(c0) for c0 in range(0, NF, CH)]
open(f'{S}/chunks.txt', 'w').write(''.join(f"file '{o}'\n" for o in outs))
run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{S}/chunks.txt', '-c', 'copy', f'{OUT}/pic_{L}.mp4'])
print('pictures ok', flush=True)
# ================= sound: voice, real-recording ambience, music (for finalize.py) =================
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
    if z <= a: return
    n = int((z - a) * SR); y = np.tile(y, n // len(y) + 2)[:n]
    if ramp: y = y * np.linspace(db(ramp), 1, n)
    put(amb, y, a, g, fi, fo)
CAT = json.load(open(f'{REPO}/sfx/catalog.json')); SFX = lambda k: nrm(load(f'{REPO}/sfx/{CAT[k]["file"]}'))
for n in range(1, 22): put(vox, nrm(load('/home/claude/flush/' + LN[n]['file'])), at[n], 0, .005, .03)
fl, bub, sew, hum, wf, conv = SFX('toilet_flush'), SFX('water_bubbles'), SFX('sewer_flow_amb'), SFX('machine_hum'), SFX('waterfall'), SFX('conveyor_belt_loop')
put(amb, fl, 0, -8, .002, .4); bed(wf, cut - .1, back + .2, -26, .15, .3)
put(amb, fl[int(1.6 * SR):], back - .05, -13, .05, .3); put(amb, bub[:int(.6 * SR)], w_follow, -20, .02, .3)
put(amb, fl[int(2.2 * SR):], cut_d, -17, .05, .6)
for ts, tm, kind, _ in JOIN: put(amb, bub[int(.5 * SR):int(1.0 * SR)], tm - .03, -18, .01, .15)
bed(sew, cut_e, w_col, -30, .3, .1); bed(sew, w_col, w_big1, -24, .05, .1); bed(sew, w_big1, w_big2, -19, .05, .1); bed(sew, w_big2, cut_g + .3, -14, .05, .4)
bed(sew, cut_g, cut_h, -24, .2, .3); bed(hum, w_pump - .1, w_lift + 1.0, -22, .15, .5); put(amb, SFX('pin_push'), w_nag, -14)
bed(wf, cut_h, cut_j + .3, -32, .3, .4)
for i in range(len(ROUTE)): put(amb, SFX('tick'), w_route + i * max(.8, (w_num - w_route) + .6) / (len(ROUTE) - 1), -19, .001, .02)
put(amb, SFX('scribble'), w_route + .05, -24, .02, .3)
bed(hum, cut_j - .05, cut_k + .4, -15, .08, .5); bed(sew, cut_j, cut_k + .4, -20, .2, .4)
bed(conv, cut_k, cut_l + .3, -20, .2, .3); bed(sew, cut_k, cut_n, -24, .2, .4)                        # 8: bar screen
put(amb, SFX('metal_transform'), w_stop8 - .05, -18); put(amb, SFX('sub_knock'), w_jam, -12)
bed(conv, cut_m, cut_n + .3, -18, .1, .3); put(amb, SFX('metal_transform'), w_rake + .3, -16)
bed(wf, cut_n, cut_o + .3, -30, .2, .3); bed(wf, cut_o, cut_p + .3, -34, .2, .6)                      # 9–10: screens, calm grit chamber
put(amb, bub[:int(1.2 * SR)], w_sand, -28, .05, .4)
put(amb, SFX('sub_knock'), w_isnt, -8)                                                                # 11: the twist
bed(bub, cut_q, cut_r + .5, -24, .4, .3, ramp=-8); bed(sew, cut_q, cut_r, -26, .2, .3)                 # 12
bed(bub, cut_r + .3, w_onoff, -21, .3, .2); bed(hum, cut_r + .3, w_onoff, -27, .3, .2)               # 13: air in
bed(bub, w_with, w_without, -21, .1, .3); bed(hum, w_with, w_without, -27, .1, .3)                   # 14: air on / off
put(amb, bub[:int(2.5 * SR)], w_n2, -25, .05, .6)
bed(bub, cut_s, w_stop15, -21, .1, .2); bed(hum, cut_s, w_stop15, -25, .1, .2)                       # 15: air stops → near-silence
put(amb, SFX('blower_spin_down'), w_stop15 - .05, -14, .01, 1.5)
bed(wf, w_pipe, cut_t + .3, -32, .3, .3)                                                              # 16: draw-off
bed(wf, cut_t, cut_u + .3, -30, .3, .4)                                                               # 17: chlorine channel
put(amb, bub[:int(1.0 * SR)], w_gas, -24, .05, .3); put(amb, SFX('tick'), w_wat18, -18); put(amb, SFX('sub_knock'), w_more, -16)
put(amb, SFX('sludge_drain'), cut_v, -18, .2, .8)
put(amb, SFX('sub_knock'), w_tested, -18)
bed(wf, cut_x, cut_y + .3, -24, .3, .3); bed(wf, cut_y, cut_z + .2, -30, .2, .3)                      # 20: the river returns
put(amb, fl, cut_aa, -14, .01, .6)                                                                    # 21: the flush, again
for i in range(len(RP)): put(amb, SFX('tick'), w_whole + i * (w_back + .2 - w_whole) / len(RP), -22, .001, .02)
bed(wf, cut_cc, END, -27, .4, 1.0)
mu = load(f'{REPO}/music/the_quiet_meridian.mp3'); tt = np.arange(N) / SR
OUT_A, OUT_B = w_stop15, w_clear + .8          # the music drops out for the held breath, then picks up again
music = np.zeros(N); ia = int(OUT_A * SR); music[:ia] = mu[:ia] if len(mu) >= ia else np.pad(mu, (0, ia - len(mu)))[:ia]
ib = int(OUT_B * SR); off = int(max(0, OUT_A - 14) * SR); rest = mu[off:off + (N - ib)]; music[ib:ib + len(rest)] = rest
fade = np.clip((OUT_A - tt) / .8, 0, 1) + np.clip((tt - OUT_B) / 1.5, 0, 1) * (tt > OUT_B); music *= np.clip(fade, 0, 1)
SR_ = SR
def mixes(plat):
    v = vox.copy(); cl = load(f'/home/claude/bag/work/voice_cl_{L}_{plat}.wav'); put(v, nrm(cl), CL, 0, .005, .03)
    k_ = int(.25 * SR); env = np.convolve(np.abs(v), np.ones(k_) / k_, 'same')
    mus = music * (.16 - .1 * np.clip(env / .04, 0, 1)) * np.clip((tt - cut) / 1.0, 0, 1) * np.clip((END - tt) / 1.2, 0, 1)
    sf.write(f'{OUT}/voice_{L}_{plat}.wav', np.clip(v[:int(END * SR)], -1, 1), SR)
    sf.write(f'{OUT}/bed_{L}_{plat}.wav', np.clip((v + amb + mus)[:int(END * SR)], -1, 1), SR)
for p in ('yt', 'ig'): mixes(p)
caps = []
for g, n in enumerate(range(1, 22)):
    for w in LN[n]['words']: caps.append({'w': w['w'], 's': at[n] + w['s'], 'e': at[n] + w['e'], 'g': g})
json.dump(caps, open(f'{OUT}/caps_{L}.json', 'w'), ensure_ascii=False)
json.dump({'start': 0, 'dur': END, 'cues': []}, open(f'{OUT}/cues_{L}.json', 'w'))
json.dump({'cl': CL, 'end': END, 'cld': CLD}, open(f'{OUT}/plan_{L}.json', 'w'))
print('done', L, END, flush=True)
