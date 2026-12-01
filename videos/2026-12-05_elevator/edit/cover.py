"""Elevator covers (EN/TE): Ravi at the button (clip A) with the WHY? Reveal Lens opening onto the 3D shaft (clean plate)."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
W, H = 1080, 1920; FD = '/home/claude/bag/work/fonts/'; AMBER = (255, 176, 32); CREAM = (244, 241, 234)
def F(n, s): return ImageFont.truetype(FD + n, s)
def txt(im, s, xy, font, fill, anchor='ma'):
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).text(xy, s, font=font, fill=(0, 0, 0, 190), anchor=anchor)
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10))); ImageDraw.Draw(im).text(xy, s, font=font, fill=fill, anchor=anchor)
def fit(s, name, size, maxw):
    while ImageFont.truetype(FD + name, size).getlength(s) > maxw: size -= 4
    return F(name, size)
def cover(lang, out):
    im = Image.open('/tmp/cv/base.jpg').convert('RGBA'); eng = Image.open('/tmp/cv/w_50.2.jpg').convert('RGBA')
    cx, cy, r = 860, 330, 190
    eng = eng.resize((540, 960)); e2 = Image.new('RGBA', (W, H)); e2.paste(eng, (cx - 300, cy - 780)); eng = e2
    m = Image.new('L', (W, H), 0); ImageDraw.Draw(m).ellipse((cx - r, cy - r, cx + r, cy + r), fill=255); m = m.filter(ImageFilter.GaussianBlur(4))
    im = Image.composite(eng, im, m)
    gl = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(gl).ellipse((cx - r, cy - r, cx + r, cy + r), outline=(255, 178, 36, 255), width=20); im.alpha_composite(gl.filter(ImageFilter.GaussianBlur(12)))
    ImageDraw.Draw(im).ellipse((cx - r, cy - r, cx + r, cy + r), outline=(255, 226, 168, 255), width=6)
    y = np.linspace(0, 1, H); g = np.zeros((H, W, 4), np.uint8); g[..., 3] = (np.clip((y - .56) / .2, 0, 1) * 230)[:, None]; im.alpha_composite(Image.fromarray(g))
    top = np.zeros((H, W, 4), np.uint8); top[..., 3] = (np.clip((.12 - y) / .12, 0, 1) * 140)[:, None]; im.alpha_composite(Image.fromarray(top))
    d = ImageDraw.Draw(im); wf = F('ArchivoBlack-Regular.ttf', 64)
    d.text((80, 100), 'WHY', font=wf, fill=CREAM); d.text((80 + wf.getlength('WHY'), 100), '?', font=wf, fill=AMBER)
    if lang == 'en':
        txt(im, 'RAVI PRESSES 7', (W // 2, 1280), F('SpaceMono-Bold.ttf', 46), CREAM)
        for i, l in enumerate(['HOW DOES IT KNOW', 'WHERE TO STOP?']): txt(im, l, (W // 2, 1360 + i * 140), fit(l, 'ArchivoBlack-Regular.ttf', 124, 960), AMBER)
        txt(im, 'INSIDE AN ELEVATOR', (W // 2, 1670), F('SpaceMono-Bold.ttf', 42), CREAM)
    else:
        txt(im, 'రవి 7 నొక్కాడు', (W // 2, 1260), F('WhyTeluguBlack.ttf', 56), CREAM)
        for i, l in enumerate(['ఎక్కడ ఆగాలో', 'లిఫ్ట్‌కి ఎలా తెలుసు?']): txt(im, l, (W // 2, 1345 + i * 160), fit(l, 'WhyTeluguBlack.ttf', 124, 960), AMBER)
        txt(im, 'లిఫ్ట్ లోపల ఏం జరుగుతుంది', (W // 2, 1690), F('WhyTeluguBlack.ttf', 50), CREAM)
    im.convert('RGB').save(out, quality=92)
cover('en', '/home/claude/el/final/cover_Elevator_EN.jpg'); cover('te', '/home/claude/el/final/cover_Elevator_TE.jpg')
