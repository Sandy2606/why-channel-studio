"""Hampi covers EN/TE (BR-08): the film's own matched pair, split down the gopuram — 1520 reconstruction left, the same street today right.
WHY? logo, the question; key content inside the Instagram 3:4 crop (y 240-1680). No faces.
python3 cover_hampi.py <then.jpg> <now.jpg> <out_dir>"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import sys
W, H = 1080, 1920; REPO = '/home/claude/why-channel-studio'; THEN, NOW, OUT = sys.argv[1:4]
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
prep = lambda p, c: ImageEnhance.Contrast(ImageEnhance.Color(Image.open(p).convert('RGB').resize((W, H))).enhance(c)).enhance(1.06).convert('RGBA')
then, now = prep(THEN, 1.12), prep(NOW, 1.05)
X = W // 2
im = now.copy(); im.paste(then.crop((0, 0, X, H)), (0, 0))
d = ImageDraw.Draw(im); d.rectangle([X - 4, 0, X + 4, H], fill=AMBER)
v = Image.new('RGBA', (W, H)); vd = ImageDraw.Draw(v)
for y in range(H): a = int(110 * max(0, 1 - y / 420) ** 1.5 + 235 * max(0, (y - 980) / 700) ** 1.3); vd.line([(0, y), (W, y)], fill=(8, 9, 11, min(255, a)))
im.alpha_composite(v)
LINES = {'en': [('WHY IS HAMPI', CREAM), ('IN RUINS?', AMBER)], 'te': [('హంపి ఎందుకు', CREAM), ('శిథిలమైంది?', AMBER)]}
CHIPS = {'en': ('1520', 'TODAY'), 'te': ('1520', 'ఇప్పుడు')}
SUB = {'en': 'THE SAME STREET, 500 YEARS APART', 'te': 'అదే వీధి · 500 ఏళ్ల తేడా'}
for L in ('en', 'te'):
    c = im.copy(); d = ImageDraw.Draw(c)
    wf = F('archivo', 52); d.text((64, 300), 'WHY', font=wf, fill=CREAM, anchor='lm'); d.text((64 + wf.getlength('WHY'), 300), '?', font=wf, fill=AMBER, anchor='lm')
    fn = 'archivo' if L == 'en' else 'te'; y = 1170
    for s, col in LINES[L]:
        big = col == AMBER
        txt(c, s, (W // 2, y), fit(s, fn, (150 if big else 104) if L == 'en' else (150 if big else 116), 980), col); y += 150 if L == 'en' else 165
    sf = F('mono', 34) if L == 'en' else F('te', 42); d.text((W // 2, y - 30), SUB[L], font=sf, fill=CREAM, anchor='mm')
    for (x, s) in ((X // 2, CHIPS[L][0]), (X + X // 2, CHIPS[L][1])):
        tf = F('mono', 40) if s.isascii() else F('te', 44); tw = tf.getlength(s) + 60
        d.rounded_rectangle([x - tw / 2, 1560, x + tw / 2, 1636], 38, fill=AMBER); d.text((x, 1598), s, font=tf, fill=INK, anchor='mm')
    cf = F('mono', 20); d.text((W - 40, 1880), 'RIGHT: PHOTO BALAJIWORLD · CC BY-SA 3.0   LEFT: RECONSTRUCTION', font=cf, fill=(220, 220, 220), anchor='rm')
    c.convert('RGB').save(f'{OUT}/cover_Hampi_{L.upper()}.jpg', quality=92)
print('covers ok')
