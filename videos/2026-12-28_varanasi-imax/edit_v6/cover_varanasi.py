"""Varanasi IMAX covers EN/TE (BR-08): the Rudhra charge from the official IMAX 1.43:1 trailer (2:54.0, rider far away, no
recognisable face), shown at native size with the 2.39:1 band marked, so the cover shows the video's idea: the picture outside
the band. WHY? logo and the question; key content inside the Instagram 3:4 crop (y 240-1680).
python3 cover_varanasi.py <out_dir>"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import sys, subprocess, numpy as np
W, H = 1080, 1920; REPO = '/home/claude/why-channel-studio'; OUT = sys.argv[1]
TR = '/home/claude/assets_in/raw/01-varanasi-imax-1.43-trailer-1080p.mp4'
FONT = {'archivo': f'{REPO}/brand/fonts/ArchivoBlack-Regular.ttf', 'mono': f'{REPO}/brand/fonts/SpaceMono-Bold.ttf', 'te': f'{REPO}/pipeline/why_engine/engine/fonts/WhyTeluguBlack.ttf'}
F = lambda n, s: ImageFont.truetype(FONT[n], s, layout_engine=ImageFont.Layout.RAQM)
AMBER, CREAM, INK = (255, 178, 36), (244, 241, 234), (10, 10, 10)
raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', '174.0', '-i', TR, '-frames:v', '1', '-vf', 'scale=1080:755:flags=lanczos', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
pic = Image.fromarray(np.frombuffer(raw, np.uint8).reshape(755, 1080, 3)); pic = ImageEnhance.Contrast(ImageEnhance.Color(pic).enhance(1.06)).enhance(1.05)
def txt(im, s, xy, font, fill, sh=8):
    o = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(o).text((xy[0], xy[1] + sh), s, font=font, fill=(0, 0, 0, 235), anchor='mm', stroke_width=6, stroke_fill=(0, 0, 0, 235))
    im.alpha_composite(o.filter(ImageFilter.GaussianBlur(9))); ImageDraw.Draw(im).text(xy, s, font=font, fill=fill, anchor='mm', stroke_width=3, stroke_fill=(0, 0, 0, 200))
def fit(s, fn, size, maxw):
    f = F(fn, size)
    while f.getlength(s) > maxw: size -= 4; f = F(fn, size)
    return f
# background: the same picture, enlarged and blurred, darkened (LAY-05 allows a blurred fill of the same picture)
bg = pic.resize((int(1080 * 1920 / 755 * .62), int(1920 * .62)), Image.LANCZOS).filter(ImageFilter.GaussianBlur(28))
bg = ImageEnhance.Brightness(bg).enhance(.42).resize((int(bg.width / .62), 1920), Image.LANCZOS)
base = Image.new('RGBA', (W, H), INK + (255,)); base.paste(bg.crop(((bg.width - W) // 2, 0, (bg.width - W) // 2 + W, H)), (0, 0))
PY = 372; base.paste(pic, (0, PY))
v = Image.new('RGBA', (W, H)); vd = ImageDraw.Draw(v)
for y in range(H):
    a = int(150 * max(0, 1 - y / 360) ** 1.4 + 245 * max(0, (y - 1130) / 520) ** 1.2) if not PY <= y < PY + 755 else int(200 * max(0, (y - (PY + 640)) / 115) ** 2)
    vd.line([(0, y), (W, y)], fill=(8, 9, 11, min(255, a)))
base.alpha_composite(v)
LINES = {'en': [('WHAT DID RAJAMOULI', CREAM), ('ASK IMAX?', AMBER)], 'te': [('రాజమౌళి IMAX ని', CREAM), ('ఏం అడిగాడు?', AMBER)]}
SUB = {'en': 'VARANASI · 1.43:1', 'te': 'వారణాసి · 1.43:1'}
TAG = {'en': 'IMAX 1.43:1 TRAILER', 'te': 'IMAX 1.43:1 ట్రైలర్'}
BAND = {'en': '2.39:1', 'te': '2.39:1'}
for L in ('en', 'te'):
    c = base.copy(); d = ImageDraw.Draw(c)
    # the 2.39:1 band inside the 1.43:1 frame: thin dashed cream lines, the label on the line, gold corner marks on the spire tops
    for yy in (PY + 151, PY + 604):
        for x in range(0, W, 30): d.line([(x, yy), (x + 15, yy)], fill=CREAM + (210,), width=3)
    mf = F('mono', 30); lw = mf.getlength(BAND[L]) + 28
    d.rounded_rectangle([W - 48 - lw, PY + 151 - 22, W - 48, PY + 151 + 22], 22, fill=(10, 10, 10, 200)); d.text((W - 48 - lw / 2, PY + 151), BAND[L], font=mf, fill=CREAM, anchor='mm')
    for x0, y0, x1, y1 in ((366, 88, 452, 151),):    # the temple spire and flag above the band (frame at 2:54.0)
        for (px, py, dx, dy) in ((x0, y0, 1, 1), (x1, y0, -1, 1), (x0, y1, 1, -1), (x1, y1, -1, -1)):
            d.line([(px, PY + py), (px + dx * 24, PY + py)], fill=AMBER, width=4); d.line([(px, PY + py), (px, PY + py + dy * 24)], fill=AMBER, width=4)
    wf = F('archivo', 52); d.text((64, 300), 'WHY', font=wf, fill=CREAM, anchor='lm'); d.text((64 + wf.getlength('WHY'), 300), '?', font=wf, fill=AMBER, anchor='lm')
    gf = F('mono', 26) if L == 'en' else F('te', 30); d.text((W - 64, 300), TAG[L], font=gf, fill=CREAM, anchor='rm')
    fn = 'archivo' if L == 'en' else 'te'; y = 1268
    for s, col in LINES[L]:
        big = col == AMBER
        txt(c, s, (W // 2, y), fit(s, fn, (124 if big else 92) if L == 'en' else (136 if big else 112), 980), col); y += 145 if L == 'en' else 165
    tf = F('mono', 40) if L == 'en' else F('te', 46); s = SUB[L]; tw = tf.getlength(s) + 64
    d.rounded_rectangle([W / 2 - tw / 2, y - 22, W / 2 + tw / 2, y + 54], 38, fill=AMBER); d.text((W / 2, y + 16), s, font=tf, fill=INK, anchor='mm')
    c.convert('RGB').save(f'{OUT}/cover_Varanasi_{L.upper()}.jpg', quality=92)
print('covers ok')
