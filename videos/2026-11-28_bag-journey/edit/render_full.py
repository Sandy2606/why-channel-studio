"""WHY? Bag Journey: full edit (EN/TE x YT/IG).
Footage time-mapped to the narration (speeds kept within ~0.9-1.1), code graphics for the
explanations, overlays, locked tag number, captions (ASS), CTA over the final moving scene."""
import json, subprocess, os, sys, math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import cairo
sys.path.insert(0, '/home/claude/why-channel-studio/pipeline/style_v2')
import cta_card

LANG, PLAT = sys.argv[1], sys.argv[2]          # en|te , yt|ig
STAGE = sys.argv[3] if len(sys.argv) > 3 else 'all'   # body | final | all
W, H, FPS, L = 1080, 1920, 30, 0.15
WK = '/home/claude/bag/work'; RAW = '/home/claude/bag/raw'
REPO = '/home/claude/why-channel-studio'
FD = REPO + '/brand/fonts/'
INK = (10, 10, 10); CREAM = (244, 241, 234); AMBER = (255, 178, 36)
NUM = '0345812976'; ROUTE = 'DEL → DXB'

def font(kind, px):
    if LANG == 'te' and kind in ('head', 'body'):
        return ImageFont.truetype(WK + '/fonts/WhyTeluguBlack.ttf', px, layout_engine=ImageFont.Layout.RAQM)
    f = {'head': 'ArchivoBlack-Regular.ttf', 'body': 'ArchivoBlack-Regular.ttf', 'mono': 'SpaceMono-Bold.ttf', 'monor': 'SpaceMono-Regular.ttf'}[kind]
    return ImageFont.truetype(FD + f, px, layout_engine=ImageFont.Layout.RAQM)

T = {  # on-screen text per language
 'digits': {'en': '10-DIGIT NUMBER', 'te': '10 అంకెల నంబర్'},
 'pass':   {'en': 'PASSENGER', 'te': 'ప్రయాణికుడు'},
 'flight': {'en': 'FLIGHT', 'te': 'ఫ్లైట్'},
 'example': {'en': 'EXAMPLE', 'te': 'ఉదాహరణ'},
 'which':  {'en': 'WHICH WAY?', 'te': 'ఏ దారి?'},
 'bph':    {'en': 'BAGS / HOUR', 'te': 'బ్యాగులు / గంట'},
 'delhi':  {'en': 'DELHI · TERMINAL 1', 'te': 'ఢిల్లీ · టెర్మినల్ 1'},
 'xray':   {'en': '3D X-RAY CHECK', 'te': '3D ఎక్స్‌రే చెక్'},
 'officer': {'en': 'OFFICER TAKES A LOOK', 'te': 'ఆఫీసర్ పరిశీలన'},
 'read':   {'en': 'TAG READ', 'te': 'ట్యాగ్ రీడ్'},
 'yours':  {'en': 'YOUR FLIGHT', 'te': 'మీ ఫ్లైట్'},
 'other':  {'en': 'ANOTHER FLIGHT', 'te': 'వేరే ఫ్లైట్'},
 'scan_load': {'en': 'SCANNED · LOADING', 'te': 'స్కాన్ · లోడింగ్'},
 'you':    {'en': 'YOU', 'te': 'మీరు'},
 'yoursuit': {'en': 'YOUR SUITCASE', 'te': 'మీ సూట్‌కేస్'},
 'scan_arr': {'en': 'SCANNED · ARRIVED', 'te': 'స్కాన్ · చేరింది'},
 'stat_top': {'en': '2025 · WORLDWIDE · ON AVERAGE', 'te': '2025 · ప్రపంచవ్యాప్తంగా · సగటున'},
 'stat_big': {'en': 'FEWER THAN 5', 'te': '5 కంటే తక్కువ'},
 'stat_mid': {'en': 'BAGS PER 1,000 PASSENGERS', 'te': 'ప్రతి 1,000 మంది ప్రయాణికులకి'},
 'stat_low': {'en': 'DELAYED · DAMAGED · LOST', 'te': 'ఆలస్యం · పాడైనవి · పోయినవి'},
 'source': {'en': 'SOURCE · SITA BAGGAGE IT INSIGHTS 2026', 'te': 'మూలం · SITA BAGGAGE IT INSIGHTS 2026'},
 'search': {'en': 'THE SEARCH STARTS HERE', 'te': 'వెతకడం ఇక్కడి నుంచే'},
 'bp':     {'en': 'YOUR BOARDING PASS', 'te': 'మీ బోర్డింగ్ పాస్'},
 'bt':     {'en': "YOUR SUITCASE'S BOARDING PASS", 'te': 'మీ సూట్‌కేస్ బోర్డింగ్ పాస్'},
 'comment': {'en': 'GOT A WHY? COMMENT IT', 'te': 'GOT A WHY? COMMENT IT'},
}
def tx(k): return T[k][LANG]

# ---------------- timeline ----------------
MARKS = json.load(open(f'{WK}/marks_{LANG}F.json'))
starts = [m[1] for m in MARKS]; vend = MARKS[-1][2]
cl_name = f'cl_{LANG}_{PLAT}'
cl_dur = json.load(open(f'{WK}/marks_{cl_name}.json'))[0][2]
CL_START = vend + 0.30
END = CL_START + cl_dur + 1.0
CAP = json.load(open(f'{WK}/capF_{LANG}.json'))
def wt(pred, after=0):
    for w in CAP:
        if w['s'] >= after and pred(w['w']): return w['s'] + L
    return None

A, B, C, D, E, F, G, I = (f'{WK}/clipA_fix.mp4', f'{WK}/clipB_fix.mp4', f'{RAW}/clipC.mp4', f'{RAW}/clipD.mp4',
                          f'{RAW}/clipE.mp4', f'{RAW}/clipF.mp4', f'{WK}/clipG_fix.mp4', f'{WK}/clipI_fix.mp4')
if LANG == 'en':
    SPEC = [[('F', A, 1.8, 9.6)],
            [('F', A, 9.6, 14.2), ('F', B, 0.0, 2.6)],
            [('G', 'tag'), ('F', B, 5.6, 10.12)],
            [('F', C, 0.6, 3.6), ('F', C, 4.0, 7.6), ('F', C, 8.0, 10.2), ('F', C, 11.0, 13.66)],
            [('F', D, 1.0, 7.0), ('G', 'sorter')],
            [('F', D, 7.3, 12.24)],
            [('F', E, 0.3, 7.7)],
            [('F', F, 0.4, 2.6), ('F', F, 3.0, 5.8), ('F', F, 6.0, 10.1)],
            [('F', G, 1.2, 3.6), ('F', G, 4.1, 6.0), ('F', G, 9.2, 11.6)],
            [('F', G, 11.6, 15.07), ('G', 'stat'), ('F', I, 2.2, 4.0)],
            [('G', 'search')],
            [('F', I, 4.5, 9.2), ('G', 'match')],
            [('F', I, 11.3, 14.85)]]
else:
    SPEC = [[('F', A, 1.5, 10.0)],
            [('F', A, 10.0, 14.2), ('F', B, 0.0, 4.0)],
            [('G', 'tag'), ('F', B, 5.4, 10.12)],
            [('F', C, 0.0, 13.66)],
            [('F', D, 0.0, 7.0), ('G', 'sorter')],
            [('F', D, 7.0, 12.24)],
            [('F', E, 0.0, 8.0)],
            [('F', F, 0.0, 10.1)],
            [('F', G, 1.0, 3.6), ('F', G, 4.0, 6.4), ('F', G, 9.0, 11.6)],
            [('F', G, 11.6, 15.07), ('G', 'stat'), ('F', I, 0.6, 4.0)],
            [('G', 'search')],
            [('F', I, 4.1, 9.2), ('G', 'match')],
            [('F', I, 11.3, 15.07)]]
bounds = [0.0] + [s + L for s in starts[1:]] + [CL_START + L, END]
items = []   # (kind, src/name, in, out, out_start, out_dur, speed)
for si, slot in enumerate(SPEC):
    S = bounds[si + 1] - bounds[si]
    Fsum = sum(it[3] - it[2] for it in slot if it[0] == 'F')
    ng = sum(1 for it in slot if it[0] == 'G')
    if ng:
        gd = S - Fsum; sp = 1.0
        if gd < 1.6: gd = 1.6; sp = Fsum / (S - gd)
        gd /= ng
    else:
        sp = max(0.9, Fsum / S); gd = 0
    t = bounds[si]
    for it in slot:
        d = (it[3] - it[2]) / sp if it[0] == 'F' else gd
        items.append((it[0], it[1], it[2] if it[0] == 'F' else 0, it[3] if it[0] == 'F' else 0, t, d, sp))
        t += d
# frame-exact boundaries
fr = [round(it[4] * FPS) for it in items] + [round(END * FPS)]
NFR = fr[-1]

def map_src(clip, st):
    for k, it in enumerate(items):
        if it[0] == 'F' and it[1] == clip and it[2] <= st <= it[3]:
            return it[4] + (st - it[2]) / it[6]
    return None

# ---------------- drawing helpers ----------------
def tw(d, s, f): return d.textlength(s, font=f)
def rr(d, box, r, fill, outline=None, width=0): d.rounded_rectangle(box, r, fill=fill, outline=outline, width=width)
def ease(x): x = max(0., min(1., x)); return 1 - (1 - x) ** 3
def prog(t, a, b): return max(0., min(1., (t - a) / max(1e-6, b - a)))

random.seed(7); BARS = [random.choice([1, 1, 1, 2, 2, 3]) for _ in range(46)]
def tag_image(w, h, glow=0.0):
    im = Image.new('RGBA', (w, h), (236, 233, 226, 255)); d = ImageDraw.Draw(im)
    bx0, bx1, by0, by1 = int(w * .12), int(w * .88), int(h * .08), int(h * .50)
    tot = sum(BARS) + len(BARS); u = (bx1 - bx0) / tot; x = bx0
    for i, b in enumerate(BARS):
        if i % 2 == 0: d.rectangle([x, by0, x + b * u, by1], fill=(18, 18, 18))
        x += (b + 1) * u
    sz = int(h * .075)
    while True:
        f1 = font('mono', sz)
        if tw(d, NUM, f1) <= w * .86 or sz < 10: break
        sz -= 2
    ny = int(h * .55)
    if glow > 0:
        pad = 8; x0 = (w - tw(d, NUM, f1)) / 2
        d.rectangle([x0 - pad, ny - 4, x0 + tw(d, NUM, f1) + pad, ny + sz * 1.25], fill=(255, 178, 36, int(255 * glow)))
    d.text(((w - tw(d, NUM, f1)) / 2, ny), NUM, font=f1, fill=(20, 20, 20))
    sz = int(h * .10)
    while True:
        f2 = ImageFont.truetype(FD + 'ArchivoBlack-Regular.ttf', sz)
        if tw(d, ROUTE, f2) <= w * .78 or sz < 10: break
        sz -= 2
    d.text(((w - tw(d, ROUTE, f2)) / 2, int(h * .70)), ROUTE, font=f2, fill=(20, 20, 20))
    return im

def bg_panel(t):
    im = Image.new('RGB', (W, H), INK); d = ImageDraw.Draw(im)
    off = (t * 18) % 90
    for x in range(0, W + 90, 90): d.line([(x - off, 0), (x - off, H)], fill=(24, 24, 24), width=1)
    for y in range(0, H + 90, 90): d.line([(0, y - off), (W, y - off)], fill=(24, 24, 24), width=1)
    gx = 60 * math.sin(t * 0.6)
    glow = Image.new('L', (W, H), 0); ImageDraw.Draw(glow).ellipse([140 + gx, 300, 940 + gx, 1100], fill=70)
    glow = glow.filter(ImageFilter.GaussianBlur(160))
    im = Image.composite(Image.new('RGB', (W, H), (60, 42, 8)), im, glow)
    return im

def card(d, x, y, label, value, accent=True, w=None, icon=None, small=None):
    fl = font('mono', 34) if LANG == 'en' else font('body', 38)
    fv = font('head', 58) if LANG == 'en' else font('head', 60)
    fv2 = ImageFont.truetype(FD + 'ArchivoBlack-Regular.ttf', 58)
    vfont = fv if any(0x0C00 <= ord(ch) <= 0x0C7F for ch in value) else fv2
    ww = w or int(max(tw(d, label, fl), tw(d, value, vfont)) + 120)
    hh = 190 if not small else 220
    rr(d, [x, y, x + ww, y + hh], 26, fill=(24, 24, 24), outline=(70, 70, 70), width=2)
    d.rectangle([x, y + 22, x + 10, y + hh - 22], fill=AMBER if accent else CREAM)
    d.text((x + 40, y + 28), label, font=fl, fill=(190, 186, 176))
    d.text((x + 40, y + 82), value, font=vfont, fill=CREAM)
    if small:
        fs = font('mono', 26) if LANG == 'en' else font('body', 28)
        d.text((x + 40, y + 168), small, font=fs, fill=AMBER)
    return ww, hh

def person_icon(d, cx, cy, s, col):
    d.ellipse([cx - s * .3, cy - s * .55, cx + s * .3, cy + s * .05], fill=col)
    d.rounded_rectangle([cx - s * .55, cy + s * .12, cx + s * .55, cy + s * .75], int(s * .3), fill=col)

def plane_icon(d, cx, cy, s, col):
    d.polygon([(cx - s * .6, cy), (cx + s * .6, cy - s * .08), (cx + s * .7, cy), (cx + s * .6, cy + s * .08)], fill=col)
    d.polygon([(cx - s * .05, cy - s * .05), (cx + s * .2, cy - s * .55), (cx + s * .32, cy - s * .55), (cx + s * .18, cy - s * .04)], fill=col)
    d.polygon([(cx - s * .05, cy + s * .05), (cx + s * .2, cy + s * .55), (cx + s * .32, cy + s * .55), (cx + s * .18, cy + s * .04)], fill=col)

def leader(d, p0, p1, k, col=AMBER, w=6):
    k = ease(k)
    if k <= 0: return
    d.line([p0, (p0[0] + (p1[0] - p0[0]) * k, p0[1] + (p1[1] - p0[1]) * k)], fill=col, width=w)
    d.ellipse([p0[0] - 11, p0[1] - 11, p0[0] + 11, p0[1] + 11], fill=col)

# ---------------- graphic panels ----------------
def g_tag(t, t0, dur):
    im = bg_panel(t); d = ImageDraw.Draw(im, 'RGBA')
    a_in = ease(prog(t, t0, t0 + 0.45))
    tn = wt(lambda x: x.startswith('number') or x == '10', t0 - L - 0.5) or t0 + 0.6
    tnm = wt(lambda x: x.startswith('name') or x.startswith('పేరు'), t0 - L - 0.5) or t0 + 2
    tfl = wt(lambda x: x.startswith('flight') or x.startswith('ఫ్లైట్'), t0 - L - 0.5) or t0 + 3
    glow = prog(t, tn - 0.1, tn + 0.3)
    tg = tag_image(400, 680, glow)
    x = int(90 - 300 * (1 - a_in)); y = int(470 + 10 * math.sin((t - t0) * 1.7))
    im.paste(tg, (x, y), tg)
    # number label
    numy = 470 + int(680 * .55) + 20
    k1 = prog(t, tn, tn + 0.45)
    if k1 > 0:
        leader(d, (x + 400, numy), (560, numy), k1)
        if k1 > 0.6:
            fl = font('mono', 46) if LANG == 'en' else font('body', 50)
            rr(d, [560, numy - 50, 560 + tw(d, tx('digits'), fl) + 60, numy + 50], 24, fill=AMBER)
            d.text((590, numy - 34), tx('digits'), font=fl, fill=INK)
    k2 = prog(t, tnm, tnm + 0.45)
    if k2 > 0:
        leader(d, (700, numy - 50), (700, 440), k2, col=CREAM, w=5)
        if k2 > 0.6:
            card(d, 520, 220, tx('pass'), 'R. VARMA', small=tx('example'), w=520)
            person_icon(d, 975, 310, 70, AMBER)
    k3 = prog(t, tfl, tfl + 0.45)
    if k3 > 0:
        leader(d, (700, numy + 50), (700, 1130), k3, col=CREAM, w=5)
        if k3 > 0.6:
            card(d, 520, 1130, tx('flight'), ROUTE, w=520)
            plane_icon(d, 970, 1220, 80, AMBER)
    return im

def g_sorter(t, t0, dur):
    im = bg_panel(t); d = ImageDraw.Draw(im, 'RGBA')
    k = prog(t, t0, t0 + dur)
    main = [(540, 1320), (540, 900)]
    br = [[(540, 900), (300, 600), (300, 330)], [(540, 900), (540, 330)], [(540, 900), (780, 600), (780, 330)]]
    def poly(pts, col, w): d.line(pts, fill=col, width=w, joint='curve')
    poly(main, (90, 90, 90), 28); [poly(b, (90, 90, 90), 28) for b in br]
    poly(main, CREAM, 8); [poly(b, CREAM, 8) for b in br]
    # bags moving
    for j in range(5):
        p = (k * 1.6 + j * 0.2) % 1.0
        yy = 1320 - p * 420
        if j != 2: d.rounded_rectangle([540 - 26, yy - 20, 540 + 26, yy + 20], 8, fill=(120, 120, 120))
    pa = ease(prog(t, t0, t0 + dur * 0.55)); yy = 1320 - pa * 420
    d.rounded_rectangle([540 - 34, yy - 26, 540 + 34, yy + 26], 10, fill=AMBER)
    q = prog(t, t0 + dur * 0.45, t0 + dur * 0.7)
    if q > 0:
        s = 1 + 0.08 * math.sin(t * 8)
        fq = ImageFont.truetype(FD + 'ArchivoBlack-Regular.ttf', int(190 * ease(q) * s) + 1)
        d.text((540 - tw(d, '?', fq) / 2, 640), '?', font=fq, fill=AMBER)
        fw = font('head', 72)
        d.text((540 - tw(d, tx('which'), fw) / 2, 180), tx('which'), font=fw, fill=CREAM)
    return im

def g_stat(t, t0, dur):
    im = bg_panel(t); d = ImageDraw.Draw(im, 'RGBA')
    ft = font('mono', 36) if LANG == 'en' else font('body', 40)
    d.text((540 - tw(d, tx('stat_top'), ft) / 2, 150), tx('stat_top'), font=ft, fill=(200, 196, 186))
    cols, rows = 40, 25; gx0, gy0, sp = 120, 240, 21
    nfill = int(1000 * ease(prog(t, t0 + 0.1, t0 + 1.4)))
    amb = {(3, 7), (17, 19), (28, 4), (34, 14), (9, 22)}
    ka = prog(t, t0 + 1.5, t0 + 2.0)
    for i in range(min(nfill, 1000)):
        r, c = divmod(i, cols); x = gx0 + c * sp; y = gy0 + r * sp
        if (c, r) in amb and ka > 0:
            rad = (6 + 6 * ease(ka)) * (1 + 0.18 * math.sin(t * 5 + c)); d.ellipse([x - rad, y - rad, x + rad, y + rad], fill=AMBER)
        else:
            d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=(150, 146, 138))
    kb = ease(prog(t, t0 + 2.0, t0 + 2.5))
    if kb > 0:
        fb = font('head', 108 if LANG == 'en' else 112)
        y = 830 + 40 * (1 - kb)
        d.text((540 - tw(d, tx('stat_big'), fb) / 2, y), tx('stat_big'), font=fb, fill=AMBER)
        fm = font('head', 60)
        d.text((540 - tw(d, tx('stat_mid'), fm) / 2, y + 170), tx('stat_mid'), font=fm, fill=CREAM)
        fl = font('mono', 42) if LANG == 'en' else font('body', 46)
        d.text((540 - tw(d, tx('stat_low'), fl) / 2, y + 265), tx('stat_low'), font=fl, fill=(200, 196, 186))
    kc = prog(t, t0 + 2.6, t0 + 3.0)
    if kc > 0:
        fs = font('mono', 28) if LANG == 'en' else font('body', 30)
        s = tx('source'); w_ = tw(d, s, fs) + 50
        rr(d, [540 - w_ / 2, 1235, 540 + w_ / 2, 1295], 30, fill=(34, 34, 34), outline=(80, 80, 80), width=2)
        d.text((540 - w_ / 2 + 25, 1247), s, font=fs, fill=(210, 206, 196))
    return im

def g_search(t, t0, dur):
    im = bg_panel(t); d = ImageDraw.Draw(im, 'RGBA')
    for j in range(3):
        p = ((t - t0) * 0.55 + j / 3) % 1.0
        r = 200 + p * 520; a = int(160 * (1 - p))
        d.ellipse([540 - r, 760 - r, 540 + r, 760 + r], outline=(255, 178, 36, a), width=6)
    tg = tag_image(380, 646, glow=0.85 * prog(t, t0 + 0.3, t0 + 0.8))
    im.paste(tg, (350, 437), tg)
    k = ease(prog(t, t0 + 0.6, t0 + 1.1))
    if k > 0:
        fh = font('head', 60 if LANG == 'en' else 66)
        s = tx('search'); y = 1150 + 30 * (1 - k)
        d.text((540 - tw(d, s, fh) / 2, y), s, font=fh, fill=CREAM)
    return im

def g_match(t, t0, dur):
    im = bg_panel(t); d = ImageDraw.Draw(im, 'RGBA')
    k1 = ease(prog(t, t0, t0 + 0.5)); k2 = ease(prog(t, t0 + 0.35, t0 + 0.85))
    # boarding pass (code-drawn, illustrative)
    bx = int(80 - 500 * (1 - k1)); by = int(230 + 8 * math.sin((t - t0) * 1.6))
    rr(d, [bx, by, bx + 920, by + 330], 28, fill=(236, 233, 226))
    d.rectangle([bx, by, bx + 920, by + 70], fill=(30, 30, 30))
    fbt = font('mono', 34); d.text((bx + 30, by + 14), 'BOARDING PASS', font=fbt, fill=CREAM)
    fr_ = ImageFont.truetype(FD + 'ArchivoBlack-Regular.ttf', 96)
    d.text((bx + 40, by + 110), 'DEL', font=fr_, fill=INK); d.text((bx + 600, by + 110), 'DXB', font=fr_, fill=INK)
    plane_icon(d, bx + 455, by + 170, 90, (30, 30, 30))
    fs = font('mono', 30); d.text((bx + 40, by + 250), 'PASSENGER · R. VARMA', font=fs, fill=(60, 60, 60))
    # bag tag
    tg = tag_image(360, 612)
    tx_ = int(360 + 700 * (1 - k2)); im.paste(tg, (tx_, int(640 + 8 * math.sin((t - t0) * 1.6 + 1.5))), tg)
    fl = font('head', 50) if LANG == 'te' else font('head', 52)
    if k1 > 0.7:
        s = tx('bp'); d.text((540 - tw(d, s, fl) / 2, by - 80), s, font=fl, fill=CREAM)
    tbt = wt(lambda x: x.startswith("suitcase's") or x == 'అదే', t0 - L - 2.0) or t0 + dur * 0.5
    k3 = ease(prog(t, max(t0 + 0.9, tbt - 0.2), max(t0 + 1.3, tbt + 0.2)))
    if k3 > 0:
        s = tx('bt'); y = 1275
        rr(d, [540 - tw(d, s, fl) / 2 - 36, y - 18, 540 + tw(d, s, fl) / 2 + 36, y + 78], 30, fill=AMBER)
        d.text((540 - tw(d, s, fl) / 2, y), s, font=fl, fill=INK)
    return im

GRAPH = {'tag': g_tag, 'sorter': g_sorter, 'stat': g_stat, 'search': g_search, 'match': g_match}

# ---------------- footage overlays ----------------
def S2O(x, y): return (x * 1097 / 768 - 8.5, y * 1920 / 1344)
def chip(d, t, t0, t1, x, y, text, anchor=None, accent=AMBER):
    a = prog(t, t0, t0 + 0.25) * (1 - prog(t, t1 - 0.25, t1))
    if a <= 0: return
    f = font('head', 54) if LANG == 'en' else font('head', 56)
    w_ = tw(d, text, f) + 70; h_ = 96
    x0 = x - w_ / 2
    if anchor:
        k = prog(t, t0 + 0.1, t0 + 0.45)
        d.line([(x, y + h_ / 2), (x + (anchor[0] - x) * ease(k), y + h_ / 2 + (anchor[1] - y - h_ / 2) * ease(k))], fill=accent + (int(255 * a),), width=6)
        if k > 0.9: d.ellipse([anchor[0] - 12, anchor[1] - 12, anchor[0] + 12, anchor[1] + 12], fill=accent + (int(255 * a),))
    rr(d, [x0, y, x0 + w_, y + h_], 26, fill=(14, 14, 14, int(225 * a)))
    d.rectangle([x0, y + 16, x0 + 10, y + h_ - 16], fill=accent + (int(255 * a),))
    d.text((x0 + 38, y + 16 if LANG == 'en' else y + 10), text, font=f, fill=CREAM + (int(255 * a),))

def counter(d, t, t0, t1):
    a = prog(t, t0, t0 + 0.3) * (1 - prog(t, t1 - 0.3, t1))
    if a <= 0: return
    n = int(6000 * ease(prog(t, t0 + 0.1, t0 + 1.4)))
    s = f'{n:,}'; fb = ImageFont.truetype(FD + 'ArchivoBlack-Regular.ttf', 190)
    rr(d, [110, 250, 970, 700], 40, fill=(12, 12, 12, int(215 * a)))
    d.rectangle([110, 290, 124, 660], fill=AMBER + (int(255 * a),))
    d.text((540 - tw(d, s, fb) / 2, 270), s, font=fb, fill=AMBER + (int(255 * a),))
    fm = font('head', 70); d.text((540 - tw(d, tx('bph'), fm) / 2, 500), tx('bph'), font=fm, fill=CREAM + (int(255 * a),))
    fl = font('mono', 40) if LANG == 'en' else font('body', 44)
    d.text((540 - tw(d, tx('delhi'), fl) / 2, 600), tx('delhi'), font=fl, fill=(205, 200, 190, int(255 * a)))

def arrow(d, t, t0, t1, pts, col):
    a = prog(t, t0, t0 + 0.2) * (1 - prog(t, t1 - 0.25, t1))
    if a <= 0: return
    k = ease(prog(t, t0, t0 + 0.6)); n = max(2, int(len(pts) * k))
    seg = pts[:n]; d.line(seg, fill=col + (int(255 * a),), width=14, joint='curve')
    if k > 0.95:
        (x1, y1), (x2, y2) = pts[-2], pts[-1]; ang = math.atan2(y2 - y1, x2 - x1)
        hd = [(x2 + 40 * math.cos(ang), y2 + 40 * math.sin(ang)), (x2 + 30 * math.cos(ang + 2.4), y2 + 30 * math.sin(ang + 2.4)), (x2 + 30 * math.cos(ang - 2.4), y2 + 30 * math.sin(ang - 2.4))]
        d.polygon(hd, fill=col + (int(255 * a),))

def curve(p0, p1, p2, n=24): return [((1 - s) ** 2 * p0[0] + 2 * (1 - s) * s * p1[0] + s * s * p2[0], (1 - s) ** 2 * p0[1] + 2 * (1 - s) * s * p1[1] + s * s * p2[1]) for s in [i / n for i in range(n + 1)]]

OV = []  # (t0, t1, fn)
def ov(clip, s0, s1, fn):
    t0, t1 = map_src(clip, s0), map_src(clip, s1)
    if t0 is not None and t1 is None:
        for it in items:
            if it[0] == 'F' and it[1] == clip and it[2] <= s0 <= it[3]: t1 = it[4] + it[5] - 0.05
    if t0 is None: print('OVERLAY DROPPED', os.path.basename(clip), s0, s1)
    if t0 is not None and t1 is not None: OV.append((t0, t1, fn))
ov(C, 4.2, 7.5, lambda d, t, a, b: chip(d, t, a, b, 540, 200, tx('xray')))
ov(C, 8.3, 10.15, lambda d, t, a, b: chip(d, t, a, b, 560, 200, tx('officer'), anchor=(600, 560)))
ov(D, 7.6 if LANG == 'en' else 7.3, 12.2, lambda d, t, a, b: counter(d, t, a, b))
ov(E, 0.4, 3.2, lambda d, t, a, b: chip(d, t, a, b, 640, 230, tx('read'), anchor=S2O(560, 440)))
ov(E, 3.6, 7.6, lambda d, t, a, b: arrow(d, t, a, b, curve(S2O(430, 760), S2O(300, 900), S2O(110, 1080)), AMBER))
ov(E, 3.8, 7.6, lambda d, t, a, b: chip(d, t, a, b, 300, 1180, tx('yours')))
ov(E, 5.6, 7.9, lambda d, t, a, b: arrow(d, t, a, b, curve(S2O(500, 520), S2O(600, 470), S2O(720, 430)), CREAM))
ov(E, 5.7, 7.9, lambda d, t, a, b: chip(d, t, a, b, 700, 330, tx('other'), accent=CREAM))
ov(F, 0.45, 2.55, lambda d, t, a, b: chip(d, t, a, b, 540, 210, tx('scan_load')))
ov(F, 6.1, 7.9, lambda d, t, a, b: chip(d, t, a, b, 330, 300, tx('you'), anchor=S2O(270, 220)))
ov(F, 8.4, 10.05, lambda d, t, a, b: chip(d, t, a, b, 640, 420, tx('yoursuit'), anchor=S2O(420, 1000)))
ov(G, 4.2 if LANG == 'en' else 4.1, 5.95 if LANG == 'en' else 6.35, lambda d, t, a, b: chip(d, t, a, b, 540, 430, tx('scan_arr'), anchor=(455, 840)))

# ---------------- stage 1: body ----------------
def render_body():
    os.makedirs(f'{WK}/segF_{LANG}', exist_ok=True); lst = []
    for k, it in enumerate(items):
        n = fr[k + 1] - fr[k]; out = f'{WK}/segF_{LANG}/s{k:02d}.mp4'
        if it[0] == 'F':
            sp = it[6]; srcdur = it[3] - it[2]
            vf = f"trim={it[2]}:{it[3]},setpts=PTS-STARTPTS,setpts=PTS/{sp:.5f},tpad=stop_mode=clone:stop_duration=3,fps={FPS},scale=1097:1920:flags=lanczos,crop=1080:1920,setsar=1,format=yuv420p"
            af = f"atrim={it[2]}:{it[3]},asetpts=PTS-STARTPTS,atempo={sp:.5f},apad,atrim=0:{n / FPS:.4f}"
            cmd = ['ffmpeg', '-v', 'error', '-y', '-i', it[1], '-vf', vf, '-af', af, '-frames:v', str(n), '-c:v', 'libx264', '-crf', '17', '-preset', 'veryfast', '-c:a', 'aac', '-ar', '44100', '-ac', '2', out + '.tmp.mp4']
            subprocess.run(cmd, check=True)
        else:
            p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                                  '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=stereo', '-frames:v', str(n), '-t', f'{n / FPS:.4f}', '-c:v', 'libx264', '-crf', '17', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-c:a', 'aac', out + '.tmp.mp4'], stdin=subprocess.PIPE)
            t0 = fr[k] / FPS; dur = n / FPS
            for j in range(n):
                p.stdin.write(GRAPH[it[1]](t0 + j / FPS, t0, dur).convert('RGB').tobytes())
            p.stdin.close(); p.wait()
        os.replace(out + '.tmp.mp4', out); lst.append(out)
    open(f'{WK}/segF_{LANG}/list.txt', 'w').write(''.join(f"file '{p}'\n" for p in lst))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{WK}/segF_{LANG}/list.txt', '-c', 'copy', f'{WK}/bodyF_{LANG}.mp4'], check=True)
    json.dump({'items': [(i[0], os.path.basename(i[1]) if i[0] == 'F' else i[1], i[2], i[3], round(i[4], 3), round(i[5], 3), round(i[6], 3)) for i in items], 'end': END}, open(f'{WK}/timeline_{LANG}.json', 'w'), indent=1)
    print('body', LANG, NFR / FPS, 'speeds', sorted(set(round(i[6], 3) for i in items if i[0] == 'F')))

# ---------------- captions ----------------
def write_ass(path):
    CREAMA = '&H00EAF1F4'; AMBERA = '&H0024B2FF'
    fontn = 'Archivo Black' if LANG == 'en' else 'WhyTelugu Black'; size = 82 if LANG == 'en' else 88
    def ts(x): return f"{int(x // 3600)}:{int(x % 3600 // 60):02d}:{x % 60:05.2f}"
    hdr = f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,{fontn},{size},{CREAMA},{CREAMA},&H00000000,&H96000000,0,0,0,0,100,100,0,0,1,6,3,5,50,50,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    words = [dict(w) for w in CAP]
    closing = {'en': {'yt': 'Curious how things work? Subscribe to WHY?', 'ig': 'Curious how things work? Follow WHY?'},
               'te': {'yt': 'ఇలాంటివి ఇంకా తెలుసుకోవాలంటే, WHY?ని సబ్‌స్క్రైబ్ చేయండి.', 'ig': 'ఇలాంటివి ఇంకా తెలుసుకోవాలంటే, WHY?ని ఫాలో అవ్వండి.'}}[LANG][PLAT].split()
    Lw = [len(w) for w in closing]; tsum = sum(Lw); t = CL_START + 0.05; dur = cl_dur - 0.1; g = max(w['g'] for w in words) + 1
    for w, l in zip(closing, Lw):
        d_ = dur * l / tsum; words.append({'w': w, 's': t, 'e': t + d_, 'g': g}); t += d_
    maxw = 3; chunks = []; cur = []
    import re
    for i, w in enumerate(words):
        cur.append(i)
        last = i == len(words) - 1 or words[i + 1]['g'] != w['g']
        endp = re.search(r'[.,?…!]$', w['w']) is not None
        if len(cur) >= maxw or last or (endp and len(cur) >= 2): chunks.append(cur); cur = []
    ev = []
    for ci, c in enumerate(chunks):
        for k, i in enumerate(c):
            s = words[i]['s'] + (L if i < len(CAP) else 0)
            if k + 1 < len(c): e = words[c[k + 1]]['s'] + (L if c[k + 1] < len(CAP) else 0)
            else:
                e = words[i]['e'] + 0.15 + (L if i < len(CAP) else 0)
                if ci + 1 < len(chunks):
                    j = chunks[ci + 1][0]; e = min(e, words[j]['s'] + (L if j < len(CAP) else 0))
            txt = ' '.join(('{\\c' + AMBERA + '}' + words[j]['w'] + '{\\c' + CREAMA + '}') if j == i else words[j]['w'] for j in c)
            y = 1446 if s < CL_START else 1560
            ev.append(f"Dialogue: 0,{ts(s)},{ts(max(e, s + 0.05))},Cap,,0,0,0,,{{\\pos(540,{y})}}{txt}")
    open(path, 'w', encoding='utf-8').write(hdr + '\n'.join(ev) + '\n')

# ---------------- audio ----------------
def build_audio(path):
    SR = 44100; n = int(END * SR) + SR
    def load(p, gain=1.0):
        out = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
        return np.frombuffer(out, np.float32).reshape(-1, 2) * gain
    mix = np.zeros((n, 2), np.float32)
    def add(x, t, g=1.0):
        i = int(t * SR); j = min(n, i + len(x))
        if i < n: mix[i:j] += x[:j - i] * g
    voice = load(f'{WK}/voice_{LANG}F.wav'); clv = load(f'{WK}/voice_{cl_name}.wav')
    vtrack = np.zeros((n, 2), np.float32)
    vtrack[int(L * SR):int(L * SR) + len(voice)] += voice[:n - int(L * SR)]
    i = int((CL_START + L * 0) * SR); vtrack[i:i + len(clv)] += clv[:n - i]
    # body ambience
    body = load(f'{WK}/bodyF_{LANG}.mp4', 0.42)
    # music: extend 90 s score by crossfading a second pass
    sc = load(f'{RAW}/score.mp3')
    if len(sc) < n:
        a = sc[:int(62 * SR)]; b = sc[int(28 * SR):]; xf = int(2.5 * SR)
        ramp = np.linspace(0, 1, xf)[:, None]
        sc = np.concatenate([a[:-xf], a[-xf:] * (1 - ramp) + b[:xf] * ramp, b[xf:]])
    mus = np.zeros((n, 2), np.float32); mus[:min(n, len(sc))] = sc[:n] * 0.20
    # duck music under voice
    env = np.abs(vtrack).mean(1); win = int(0.25 * SR)
    env = np.convolve(env, np.ones(win) / win, 'same'); duck = 1 - 0.55 * np.clip(env / 0.05, 0, 1)
    mus *= duck[:, None]
    fo = int(1.5 * SR); mus[n - SR - fo:n - SR] *= np.linspace(1, 0, fo)[:, None]; mus[n - SR:] = 0
    mix += vtrack * 1.0 + mus
    mix[:len(body)] += body[:n]
    # sfx
    sfx = json.load(open(REPO + '/sfx/catalog.json'))
    def S(name, t, g):
        if t is None: return
        add(load(REPO + '/sfx/' + sfx[name]['file']), t, g)
    for (nm, t, g) in cta_card.events(CL_START + 0.15, PLAT): S(nm if nm in sfx else 'ui_click', t, g * 0.8)
    for k, it in enumerate(items):
        if it[0] == 'G':
            t0 = it[4]; S('paper_slide', t0, 0.25)
            if it[1] == 'stat': S('sub_knock', t0 + 2.0, 0.6)
            if it[1] == 'tag':
                for p in (lambda x: x.startswith('number') or x == '10', lambda x: x.startswith('name') or x.startswith('పేరు'), lambda x: x.startswith('flight') or x.startswith('ఫ్లైట్')):
                    S('tick', wt(p, t0 - L - 0.5), 0.5)
    for (t0, t1, fn) in OV: S('paper_slide', t0, 0.12)
    # loudness handled by ffmpeg loudnorm in the final mux
    sf_ = (np.clip(mix, -1, 1) * 32767).astype(np.int16)
    import soundfile as sf; sf.write(path, sf_, SR)

# ---------------- stage 2: final ----------------
def render_final():
    ass = f'{WK}/capF_{LANG}_{PLAT}.ass'; write_ass(ass)
    wav = f'{WK}/mixF_{LANG}_{PLAT}.wav'; build_audio(wav)
    out = f'{WK}/WHY_BagJourney_{LANG.upper()}_{PLAT.upper()}.mp4'
    dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', f'{WK}/bodyF_{LANG}.mp4', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', wav,
                            '-vf', f"ass={ass}:fontsdir={WK}/fonts", '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-map', '0:v', '-map', '1:a', '-shortest',
                            '-c:v', 'libx264', '-crf', '19', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-ar', '44100', '-movflags', '+faststart', out + '.tmp.mp4'], stdin=subprocess.PIPE)
    fsz = W * H * 3; f = 0; cta_t0 = CL_START + 0.15
    while True:
        buf = dec.stdout.read(fsz)
        if len(buf) < fsz: break
        t = f / FPS; f += 1
        act = [o for o in OV if o[0] <= t <= o[1]]
        if act or t >= cta_t0 - 0.2:
            im = Image.frombytes('RGB', (W, H), buf).convert('RGBA')
            lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
            for (t0, t1, fn) in act: fn(d, t, t0, t1)
            if t >= cta_t0 - 0.2:
                srf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(srf)
                cta_card.draw(c, t, cta_t0, PLAT, LANG, y=1120)
                arr = np.ndarray((H, W, 4), np.uint8, srf.get_data()).copy()
                cimg = Image.fromarray(arr[:, :, [2, 1, 0, 3]], 'RGBA')
                lay = Image.alpha_composite(lay, cimg)
                ka = prog(t, cta_t0 + 1.4, cta_t0 + 1.8)
                if ka > 0:
                    d2 = ImageDraw.Draw(lay); fc = ImageFont.truetype(FD + 'SpaceMono-Bold.ttf', 40); s = tx('comment')
                    d2.text((540 - d2.textlength(s, font=fc) / 2, 920), s, font=fc, fill=(244, 241, 234, int(255 * ka)), stroke_width=3, stroke_fill=(0, 0, 0, int(200 * ka)))
                # WHY? logo (profile mark) top-left
                kl = prog(t, cta_t0 - 0.2, cta_t0 + 0.2)
                if kl > 0:
                    logo = Image.open(REPO + ('/brand/avatars/why_profile_2160.png' if LANG == 'en' else '/brand/avatars/why_telugu_profile_2160.png')).convert('RGBA').resize((120, 120))
                    m = Image.new('L', (120, 120), 0); ImageDraw.Draw(m).ellipse([0, 0, 119, 119], fill=int(255 * kl)); logo.putalpha(m)
                    lay.alpha_composite(logo, (900, 150))
            im = Image.alpha_composite(im, lay).convert('RGB'); buf = im.tobytes()
        enc.stdin.write(buf)
    enc.stdin.close(); enc.wait(); dec.wait()
    os.replace(out + '.tmp.mp4', out); print('final', out)

def render_ovbody():
    """V3 hybrid: the cinematic body with the approved overlays (no captions, no CTA) plus an event list
    (graphic starts, overlay starts, tag ticks) so the hybrid mix can keep the V1 sound design."""
    out = f'{WK}/bodyOV_{LANG}.mp4'; fsz = W * H * 3; f = 0
    dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', f'{WK}/bodyF_{LANG}.mp4', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', f'{WK}/bodyF_{LANG}.mp4',
                            '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-crf', '16', '-preset', 'veryfast', '-g', '10', '-pix_fmt', 'yuv420p', '-c:a', 'copy', out + '.tmp.mp4'], stdin=subprocess.PIPE)
    while True:
        buf = dec.stdout.read(fsz)
        if len(buf) < fsz: break
        t = f / FPS; f += 1
        act = [o for o in OV if o[0] <= t <= o[1]]
        if act:
            im = Image.frombytes('RGB', (W, H), buf).convert('RGBA'); lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
            for (t0, t1, fn) in act: fn(d, t, t0, t1)
            buf = Image.alpha_composite(im, lay).convert('RGB').tobytes()
        enc.stdin.write(buf)
    enc.stdin.close(); enc.wait(); dec.wait(); os.replace(out + '.tmp.mp4', out)
    ev = []
    for k, it in enumerate(items):
        if it[0] == 'G':
            t0 = it[4]; ev.append(['paper_slide', round(t0, 3), 0.25])
            if it[1] == 'stat': ev.append(['sub_knock', round(t0 + 2.0, 3), 0.6])
            if it[1] == 'tag':
                for p in (lambda x: x.startswith('number') or x == '10', lambda x: x.startswith('name') or x.startswith('పేరు'), lambda x: x.startswith('flight') or x.startswith('ఫ్లైట్')):
                    w = wt(p, t0 - L - 0.5)
                    if w is not None: ev.append(['tick', round(w, 3), 0.5])
    for (t0, t1, fn) in OV: ev.append(['paper_slide', round(t0, 3), 0.12])
    json.dump(ev, open(f'{WK}/ov_events_{LANG}.json', 'w')); print('ovbody', out, len(ev), 'events')

if STAGE == 'ovbody': render_ovbody()
if STAGE in ('body', 'all'): render_body()
if STAGE in ('final', 'all'): render_final()

if STAGE == 'stills':
    outs = []
    for k, it in enumerate(items):
        if it[0] == 'G':
            t0 = fr[k] / FPS; dur = (fr[k + 1] - fr[k]) / FPS
            im = GRAPH[it[1]](t0 + dur * 0.92, t0, dur).convert('RGB'); outs.append(im.resize((360, 640)))
    sheet = Image.new('RGB', (360 * len(outs), 640)); [sheet.paste(o, (360 * i, 0)) for i, o in enumerate(outs)]
    sheet.save(f'{WK}/stills_{LANG}.jpg')
    for k, it in enumerate(items): print(k, it[0], os.path.basename(it[1]) if it[0]=='F' else it[1], round(it[2],2), round(it[3],2), round(it[4],2), round(it[5],2), round(it[6],3))
