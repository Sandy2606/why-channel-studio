"""Charminar covers EN/TE (BR-08): the payoff frame from the film's own 3D world (four amber streets into Charminar),
WHY? logo, the question. Key content inside the Instagram 3:4 crop (y 240-1680). No faces, no red-box text."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import sys
W, H = 1080, 1920; REPO = '/home/claude/why-channel-studio'; OUT = sys.argv[1]
FONT = {'archivo': f'{REPO}/brand/fonts/ArchivoBlack-Regular.ttf', 'mono': f'{REPO}/brand/fonts/SpaceMono-Bold.ttf', 'te': f'{REPO}/pipeline/why_engine/engine/fonts/WhyTeluguBlack.ttf'}
F = lambda n, s: ImageFont.truetype(FONT[n], s)
AMBER, CREAM, INK = (255, 178, 36), (244, 241, 234), (10, 10, 10)
def txt(im, s, xy, font, fill, sh=8):
    o = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(o).text((xy[0], xy[1] + sh), s, font=font, fill=(0, 0, 0, 235), anchor='mm', stroke_width=6, stroke_fill=(0, 0, 0, 235))
    im.alpha_composite(o.filter(ImageFilter.GaussianBlur(9))); ImageDraw.Draw(im).text(xy, s, font=font, fill=fill, anchor='mm', stroke_width=3, stroke_fill=(0, 0, 0, 200))
def fit(s, fn, size, maxw):
    f = F(fn, size)
    while f.getlength(s) > maxw: size -= 4; f = F(fn, size)
    return f
LINES = {'en': [('WHY IS', CREAM), ('CHARMINAR', AMBER), ('IN THE MIDDLE', CREAM), ('OF THE ROAD?', CREAM)],
         'te': [('చార్మినార్', AMBER), ('రోడ్డు మధ్యలో', CREAM), ('ఎందుకు ఉంది?', CREAM)]}
for L in ('en', 'te'):
    im = ImageEnhance.Contrast(ImageEnhance.Color(Image.open(f'{OUT}/cover_bg.png').convert('RGB')).enhance(1.1)).enhance(1.06).convert('RGBA')
    v = Image.new('RGBA', (W, H)); vd = ImageDraw.Draw(v)
    for y in range(H): a = int(215 * max(0, 1 - y / 980) ** 1.6 + 120 * max(0, (y - 1560) / 360) ** 1.5); vd.line([(0, y), (W, y)], fill=(8, 9, 11, min(255, a)))
    im.alpha_composite(v); d = ImageDraw.Draw(im)
    wf = F('archivo', 52); d.text((64, 300), 'WHY', font=wf, fill=CREAM, anchor='lm'); d.text((64 + wf.getlength('WHY'), 300), '?', font=wf, fill=AMBER, anchor='lm')
    fn = 'archivo' if L == 'en' else 'te'; y = 470 if L == 'en' else 500; step = 128 if L == 'en' else 150
    for s, col in LINES[L]:
        txt(im, s, (W // 2, y), fit(s, fn, 132 if L == 'en' else 140, 960), col); y += step
    tag = 'HYDERABAD · 1591' if L == 'en' else 'హైదరాబాద్ · 1591'
    tf = F('mono', 34) if L == 'en' else F('te', 40); tw = tf.getlength(tag) + 56
    d.rounded_rectangle([(W - tw) / 2, 1560, (W + tw) / 2, 1630], 35, fill=AMBER); d.text((W / 2, 1595), tag, font=tf, fill=INK, anchor='mm')
    im.convert('RGB').save(f'{OUT}/cover_Charminar_{L.upper()}.jpg', quality=92)
print('covers ok')
