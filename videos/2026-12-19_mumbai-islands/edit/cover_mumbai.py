"""Mumbai covers EN/TE (BR-08): the film's own top view, split — the seven islands (1600s) on the left, the joined city on the right.
WHY? logo, the question; key content inside the Instagram 3:4 crop (y 240-1680). No faces.
python3 cover_mumbai.py <then.jpg> <now.jpg> <out_dir>"""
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
prep = lambda p: ImageEnhance.Contrast(ImageEnhance.Color(Image.open(p).convert('RGB').resize((W, H))).enhance(1.12)).enhance(1.06).convert('RGBA')
then, now = prep(THEN), prep(NOW)
X = W // 2
im = now.copy(); im.paste(then.crop((0, 0, X, H)), (0, 0))
d = ImageDraw.Draw(im); d.rectangle([X - 4, 0, X + 4, H], fill=AMBER)
v = Image.new('RGBA', (W, H)); vd = ImageDraw.Draw(v)
for y in range(H): a = int(225 * max(0, 1 - y / 760) ** 1.5 + 150 * max(0, (y - 1520) / 400) ** 1.4); vd.line([(0, y), (W, y)], fill=(8, 9, 11, min(255, a)))
im.alpha_composite(v)
LINES = {'en': [('MUMBAI WAS', CREAM), ('7 ISLANDS', AMBER), ('HOW DID THEY', CREAM), ('BECOME ONE CITY?', CREAM)],
         'te': [('ముంబై ఒకప్పుడు', CREAM), ('7 దీవులు', AMBER), ('ఒక్క నగరం', CREAM), ('ఎలా అయ్యింది?', CREAM)]}
CHIPS = {'en': ('1600s', '1838'), 'te': ('1600s', '1838')}
for L in ('en', 'te'):
    c = im.copy(); d = ImageDraw.Draw(c)
    wf = F('archivo', 52); d.text((64, 300), 'WHY', font=wf, fill=CREAM, anchor='lm'); d.text((64 + wf.getlength('WHY'), 300), '?', font=wf, fill=AMBER, anchor='lm')
    fn = 'archivo' if L == 'en' else 'te'; y = 430; step = 122 if L == 'en' else 138
    for s, col in LINES[L]:
        big = col == AMBER
        txt(c, s, (W // 2, y), fit(s, fn, (150 if big else 104) if L == 'en' else (150 if big else 112), 980), col); y += step + (22 if big else 0)
    for (x, s) in ((X // 2, CHIPS[L][0]), (X + X // 2, CHIPS[L][1])):
        tf = F('mono', 40) if s.isascii() else F('te', 44); tw = tf.getlength(s) + 60
        d.rounded_rectangle([x - tw / 2, 1530, x + tw / 2, 1606], 38, fill=AMBER); d.text((x, 1568), s, font=tf, fill=INK, anchor='mm')
    c.convert('RGB').save(f'{OUT}/cover_Mumbai_{L.upper()}.jpg', quality=92)
print('covers ok')
