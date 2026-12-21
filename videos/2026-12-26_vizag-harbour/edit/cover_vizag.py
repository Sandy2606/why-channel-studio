"""Vizag covers EN/TE (BR-08): the passenger ship going down beside Dolphin's Nose (reconstruction, the film's first frame rendered at 1080x1920).
WHY? logo and the question; key content inside the Instagram 3:4 crop (y 240-1680). No faces.
python3 cover_vizag.py <frame.png> <out_dir>"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import sys
W, H = 1080, 1920; REPO = '/home/claude/why-channel-studio'; SRC, OUT = sys.argv[1:3]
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
im = ImageEnhance.Contrast(ImageEnhance.Color(Image.open(SRC).convert('RGB').resize((W, H))).enhance(1.08)).enhance(1.05).convert('RGBA')
v = Image.new('RGBA', (W, H)); vd = ImageDraw.Draw(v)
for y in range(H): a = int(120 * max(0, 1 - y / 420) ** 1.5 + 235 * max(0, (y - 1000) / 680) ** 1.3); vd.line([(0, y), (W, y)], fill=(8, 9, 11, min(255, a)))
im.alpha_composite(v)
LINES = {'en': [('WHY SINK TWO SHIPS', CREAM), ('TO SAVE A HARBOUR?', AMBER)], 'te': [('హార్బర్ కోసం', CREAM), ('రెండు ఓడల్ని ముంచారా?', AMBER)]}
SUB = {'en': 'VIZAG · 1933', 'te': 'వైజాగ్ · 1933'}
TAG = {'en': 'RECONSTRUCTION', 'te': 'పునర్నిర్మాణ దృశ్యం'}
for L in ('en', 'te'):
    c = im.copy(); d = ImageDraw.Draw(c)
    wf = F('archivo', 52); d.text((64, 300), 'WHY', font=wf, fill=CREAM, anchor='lm'); d.text((64 + wf.getlength('WHY'), 300), '?', font=wf, fill=AMBER, anchor='lm')
    fn = 'archivo' if L == 'en' else 'te'; y = 1250
    for s, col in LINES[L]:
        big = col == AMBER
        txt(c, s, (W // 2, y), fit(s, fn, (112 if big else 96) if L == 'en' else (124 if big else 112), 980), col); y += 140 if L == 'en' else 160
    tf = F('mono', 40) if L == 'en' else F('te', 46); s = SUB[L]; tw = tf.getlength(s) + 64
    d.rounded_rectangle([W / 2 - tw / 2, y - 22, W / 2 + tw / 2, y + 54], 38, fill=AMBER); d.text((W / 2, y + 16), s, font=tf, fill=INK, anchor='mm')
    gf = F('mono', 24) if L == 'en' else F('te', 28); d.text((W - 64, 300), TAG[L], font=gf, fill=CREAM, anchor='rm')
    c.convert('RGB').save(f'{OUT}/cover_Vizag_{L.upper()}.jpg', quality=92)
print('covers ok')
