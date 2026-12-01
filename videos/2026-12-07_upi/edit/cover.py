"""UPI covers (EN/TE): Ravi scanning the QR (clip A) with the WHY? Reveal Lens opening onto the ₹15 payment request (clean plate)."""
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
    im = Image.open('/tmp/cvu/base.jpg').convert('RGBA'); eng = Image.open('/tmp/cvu/w_26.2.jpg').convert('RGBA')
    cx, cy, r = 830, 380, 200
    eng = eng.resize((720, 1280)); e2 = Image.new('RGBA', (W, H)); e2.paste(eng, (cx - 270, cy - 750)); eng = e2
    m = Image.new('L', (W, H), 0); ImageDraw.Draw(m).ellipse((cx - r, cy - r, cx + r, cy + r), fill=255); m = m.filter(ImageFilter.GaussianBlur(4))
    im = Image.composite(eng, im, m)
    gl = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(gl).ellipse((cx - r, cy - r, cx + r, cy + r), outline=(255, 178, 36, 255), width=20); im.alpha_composite(gl.filter(ImageFilter.GaussianBlur(12)))
    ImageDraw.Draw(im).ellipse((cx - r, cy - r, cx + r, cy + r), outline=(255, 226, 168, 255), width=6)
    y = np.linspace(0, 1, H); g = np.zeros((H, W, 4), np.uint8); g[..., 3] = (np.clip((y - .56) / .2, 0, 1) * 230)[:, None]; im.alpha_composite(Image.fromarray(g))
    top = np.zeros((H, W, 4), np.uint8); top[..., 3] = (np.clip((.12 - y) / .12, 0, 1) * 140)[:, None]; im.alpha_composite(Image.fromarray(top))
    d = ImageDraw.Draw(im); wf = F('ArchivoBlack-Regular.ttf', 64)
    d.text((80, 100), 'WHY', font=wf, fill=CREAM); d.text((80 + wf.getlength('WHY'), 100), '?', font=wf, fill=AMBER)
    if lang == 'en':
        txt(im, 'RAVI PAYS ₹15 BY UPI', (W // 2, 1280), F('SpaceMono-Bold.ttf', 46), CREAM)
        for i, l in enumerate(['WHAT HAPPENS IN', 'THOSE 2 SECONDS?']): txt(im, l, (W // 2, 1360 + i * 140), fit(l, 'ArchivoBlack-Regular.ttf', 124, 960), AMBER)
        txt(im, 'FOLLOW THE PAYMENT', (W // 2, 1670), F('SpaceMono-Bold.ttf', 42), CREAM)
    else:
        txt(im, 'రవి UPI తో ₹15 పే చేశాడు', (W // 2, 1260), F('WhyTeluguBlack.ttf', 56), CREAM)
        for i, l in enumerate(['ఆ 2 సెకన్లలో', 'ఏం జరుగుతుంది?']): txt(im, l, (W // 2, 1345 + i * 160), fit(l, 'WhyTeluguBlack.ttf', 124, 960), AMBER)
        txt(im, 'పేమెంట్‌తో పాటు వెళ్దాం', (W // 2, 1690), F('WhyTeluguBlack.ttf', 50), CREAM)
    im.convert('RGB').save(out, quality=92)
cover('en', '/home/claude/upi/final/cover_UPI_EN.jpg'); cover('te', '/home/claude/upi/final/cover_UPI_TE.jpg')
