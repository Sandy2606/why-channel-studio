"""Maps fresh v3 · stills board (one frame per scene, final look) for owner approval before any render (WF-02, CLAUDE.md item 7).
python3 board.py  → /home/claude/maps2/board/S01..S17.jpg + BOARD_en.jpg"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math
B = '/home/claude/maps2/board'; F = '/home/claude/why-channel-studio/brand/fonts'
W, H = 1080, 1920
INK, CREAM, BLUE, RED, GREEN, AMBER = (10, 11, 13), (244, 241, 234), (76, 141, 255), (232, 57, 46), (56, 184, 97), (255, 178, 36)
def f(sz, mono=False): return ImageFont.truetype(f'{F}/{"SpaceMono-Bold" if mono else "ArchivoBlack-Regular"}.ttf', sz)
def img(p): return Image.open(p).convert('RGB').resize((W, H))
def chip(im, txt, cx, cy, sz=30, fg=CREAM, bd=(255, 255, 255), mono=False):
    d = ImageDraw.Draw(im); fo = f(sz, mono); tw = d.textlength(txt, font=fo); h = sz + 28
    d.rounded_rectangle([cx - tw / 2 - 22, cy - h / 2, cx + tw / 2 + 22, cy + h / 2], 18, fill=(10, 11, 13), outline=bd, width=2)
    d.text((cx, cy + 1), txt, font=fo, fill=fg, anchor='mm')
def label(im, txt): chip(im, txt, 540, 1846, 18, mono=True, bd=(90, 90, 90))
def dot(im, x, y, r=18, ring=0):
    d = ImageDraw.Draw(im)
    for k in range(ring): rr = r * (2.2 + k * 1.6); d.ellipse([x - rr, y - rr, x + rr, y + rr], outline=BLUE + (0,), width=4)
    d.ellipse([x - r * 1.35, y - r * 1.35, x + r * 1.35, y + r * 1.35], fill=(255, 255, 255)); d.ellipse([x - r, y - r, x + r, y + r], fill=BLUE)
def map_panel(w, h, red=1.0, dots=1):
    """the bridge on a live map, in the same dark map look as the Hyderabad scenes"""
    import random; rnd = random.Random(4); p = Image.new('RGB', (w, h), (27, 31, 37)); d = ImageDraw.Draw(p)
    for gx in range(-40, w, 120):                                                            # city blocks on both banks
        for gy in range(-30, h, 110):
            if h * .3 < gy + 50 < h * .7: continue
            c = rnd.choice([(47, 53, 62), (52, 58, 68), (60, 44, 46), (42, 52, 72)]); d.rectangle([gx + 10, gy + 10, gx + 104, gy + 94], fill=c)
    for gy in (int(h * .12), int(h * .86)): d.rectangle([0, gy - 7, w, gy + 7], fill=(63, 71, 83))
    d.rectangle([0, h * .3, w, h * .7], fill=(30, 52, 80))                                   # the river (Spree)
    d.rectangle([w * .43, 0, w * .57, h], fill=(63, 71, 83))                                    # the bridge road
    d.text((60, h * .5), 'SPREE', font=f(26, True), fill=(80, 110, 150), anchor='lm')
    if red: d.rectangle([w * .455, h * (.5 - .5 * red), w * .545, h * (.5 + .5 * red)], fill=RED)
    if dots: dot(p, int(w * .5), int(h * .5), 20, ring=2)
    return p
S = {}
# 1 · line 1: the stunt (footage, RECREATION)
im = img(f'{B}/r1_1.png'); chip(im, '2020 · BERLIN', 540, 160, 34); chip(im, '99 PHONES', 760, 1240, 30, fg=(188, 212, 255), bd=BLUE); label(im, 'RECREATION'); S[1] = im
# 2 · line 2: the street vs the map
top = img(f'{B}/r1_5.5.png').crop((0, 420, W, 420 + 960)); im = Image.new('RGB', (W, H)); im.paste(top, (0, 0)); im.paste(map_panel(W, 960), (0, 960))
ImageDraw.Draw(im).rectangle([0, 956, W, 964], fill=CREAM); chip(im, 'THE STREET', 540, 70, 28); chip(im, 'THE MAP', 540, 1030, 28); chip(im, 'JAM · 0 CARS', 540, 1640, 32, fg=(255, 176, 168), bd=RED)
label(im, 'RECREATION · MAP ILLUSTRATIVE'); S[2] = im
# 3 · line 3: into one phone in the cart — its dot is the subject
src = img(f'{B}/r1_1.png'); cx, cy = 690, 1430; z = 3.2; crop = src.crop((int(cx - W / z / 2), int(cy - H / z / 2), int(cx + W / z / 2), int(cy + H / z / 2))).resize((W, H), Image.LANCZOS)
im = crop.filter(ImageFilter.GaussianBlur(1.2)); dot(im, 540, 900, 26, ring=3); chip(im, 'THE ANSWER: ONE DOT', 540, 600, 32, fg=(188, 212, 255), bd=BLUE); label(im, 'RECREATION'); S[3] = im
# 4 · line 4: Sandeep (footage, DRAMATIZED)
im = img(f'{B}/v1.png'); chip(im, 'HYDERABAD · 9 AM', 540, 160, 32); label(im, 'DRAMATIZED'); S[4] = im
# 5 · line 5: his phone fills the frame — same dark live map as the city scenes
mp = img(f'{B}/c5_24.5.jpg'); im = img(f'{B}/v1.png').filter(ImageFilter.GaussianBlur(10)); sw, sh = 700, 1460; x0, y0 = (W - sw) // 2, 250
d = ImageDraw.Draw(im); d.rounded_rectangle([x0 - 26, y0 - 40, x0 + sw + 26, y0 + sh + 40], 70, fill=(12, 12, 14))
scr = mp.crop((80, 140, 80 + 860, 140 + int(860 * sh / sw))).resize((sw, sh)); m = Image.new('L', (sw, sh), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, sw, sh], 50, fill=255); im.paste(scr, (x0, y0), m)
chip(im, 'AMEERPET · 24 MIN', 540, y0 + 90, 34, bd=BLUE); dot(im, 540, 1080, 20, ring=2); chip(im, 'SPEED + LOCATION · ANONYMOUS', 540, 1300, 24, fg=(188, 212, 255), bd=BLUE); label(im, 'DRAMATIZED · SCREEN ILLUSTRATIVE'); S[5] = im
# 6–11, 14 · the 3D Hyderabad (channel engine, real OSM)
for n, t in ((6, '0.3'), (7, '2.5'), (8, '8.5'), (9, '17'), (10, '23'), (11, '27'), (14, '53.5')): S[n] = img(f'{B}/c5_{t}.jpg')
# 12 · line 12: the stranger's screen already says +15 MIN (footage + drawn screen, tracked)
im = img(f'{B}/v2.png'); cx, cy, hh = 98, 1057, 300; ww = int(hh * .48)
scr = img(f'{B}/c5_27.jpg').crop((0, 300, 1080, 300 + 2250)).resize((ww, hh)); im.paste(scr, (cx - ww // 2, cy - hh // 2))
d = ImageDraw.Draw(im); d.rounded_rectangle([cx - ww // 2 + 6, cy - hh // 2 + 8, cx + ww // 2 - 6, cy - hh // 2 + 44], 8, fill=RED); d.text((cx, cy - hh // 2 + 26), '+15 MIN', font=f(20), fill=CREAM, anchor='mm')
chip(im, 'HIS SCREEN: +15 MIN', 470, 760, 38, fg=(255, 176, 168), bd=RED); d.line([(330, 800), (175, 930)], fill=RED, width=5); chip(im, 'NO STOPPED CARS IN SIGHT', 540, 300, 28)
label(im, 'DRAMATIZED · SCREEN ILLUSTRATIVE'); S[12] = im
# 13 · line 13: ready style 3D Data Chart
S[13] = img(f'{B}/l13_en.png')
# 15 · line 15: callback — 99 slow dots in one cart = 99 stuck cars
top = img(f'{B}/r1_5.5.png').crop((0, 420, W, 1380)); im = Image.new('RGB', (W, H)); im.paste(top, (0, 0)); im.paste(map_panel(W, 960), (0, 960))
d = ImageDraw.Draw(im); d.rectangle([0, 956, W, 964], fill=CREAM)
for i in range(30): dot(im, 470 + (i % 3) * 70, 990 + (i // 3) * 92, 9)
chip(im, '99 SLOW DOTS', 540, 300, 34, fg=(188, 212, 255), bd=BLUE); chip(im, '= 99 STUCK CARS', 540, 1700, 34, fg=(255, 176, 168), bd=RED); label(im, 'RECREATION · MAP ILLUSTRATIVE'); S[15] = im
# 16 · line 16: somewhere ahead, someone's phone is warning you
im = img(f'{B}/c5_12.jpg'); chip(im, "SOMEONE AHEAD", 540, 300, 34, fg=(188, 212, 255), bd=BLUE); chip(im, 'ONE DAY: YOURS', 540, 1650, 34); S[16] = im
# 17 · line 17: the next question
im = img(f'{B}/c5_51.jpg'); chip(im, 'THE FASTEST WAY?', 540, 900, 46, fg=(188, 212, 255), bd=BLUE); S[17] = im
for n, im in S.items(): im.save(f'{B}/S{n:02d}.jpg', quality=90)
# contact sheet with line numbers
tw, th = 270, 480; sheet = Image.new('RGB', (tw * 6, (th + 50) * 3), (18, 18, 20)); d = ImageDraw.Draw(sheet)
for i, n in enumerate(sorted(S)):
    x, y = (i % 6) * tw, (i // 6) * (th + 50); sheet.paste(S[n].resize((tw, th)), (x, y + 50)); d.text((x + tw / 2, y + 26), f'LINE {n}', font=f(24), fill=CREAM, anchor='mm')
sheet.save(f'{B}/BOARD_en.jpg', quality=88); print('ok', len(S))
