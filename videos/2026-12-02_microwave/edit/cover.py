"""Microwave covers (EN/TE): the real bowl through the door mesh (clip A), with the WHY? Reveal Lens opening onto the
3D water molecules (clean plate from science.html). Same layout as the bag V3 covers."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
W, H = 1080, 1920; FD = '/home/claude/bag/work/fonts/'; AMBER = (255, 176, 32); CREAM = (244, 241, 234)
def F(n, s): return ImageFont.truetype(FD + n, s)
def txt(im, s, xy, font, fill, anchor='ma'):
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).text(xy, s, font=font, fill=(0, 0, 0, 180), anchor=anchor)
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10))); ImageDraw.Draw(im).text(xy, s, font=font, fill=fill, anchor=anchor)
def fit(s, name, size, maxw):
    while ImageFont.truetype(FD + name, size).getlength(s) > maxw: size -= 4
    return F(name, size)
def cover(lang, out):
    im = Image.open('/tmp/st/cvbaseA.jpg').convert('RGBA'); eng = Image.open('/tmp/st/cv_40.8.jpg').convert('RGBA')
    cx, cy, r = 540, 760, 330
    eng = eng.crop((540 - 540, 960 - cy, 540 + 540, 960 - cy + H)) if False else eng.transform((W, H), Image.AFFINE, (1, 0, 0, 0, 1, 960 - cy - 40))
    m = Image.new('L', (W, H), 0); ImageDraw.Draw(m).ellipse((cx - r, cy - r, cx + r, cy + r), fill=255); m = m.filter(ImageFilter.GaussianBlur(6))
    im = Image.composite(eng, im, m)
    gl = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(gl).ellipse((cx - r, cy - r, cx + r, cy + r), outline=(255, 178, 36, 255), width=22); im.alpha_composite(gl.filter(ImageFilter.GaussianBlur(14)))
    ImageDraw.Draw(im).ellipse((cx - r, cy - r, cx + r, cy + r), outline=(255, 226, 168, 255), width=6)
    y = np.linspace(0, 1, H); g = np.zeros((H, W, 4), np.uint8); g[..., 3] = (np.clip((y - .56) / .2, 0, 1) * 230)[:, None]; im.alpha_composite(Image.fromarray(g))
    top = np.zeros((H, W, 4), np.uint8); top[..., 3] = (np.clip((.16 - y) / .16, 0, 1) * 150)[:, None]; im.alpha_composite(Image.fromarray(top))
    d = ImageDraw.Draw(im); wf = F('ArchivoBlack-Regular.ttf', 64)
    d.text((80, 120), 'WHY', font=wf, fill=CREAM); d.text((80 + wf.getlength('WHY'), 120), '?', font=wf, fill=AMBER)
    tag = 'HOW IT WORKS' if lang == 'en' else 'ఇది ఎలా పనిచేస్తుంది'
    tf = F('SpaceMono-Bold.ttf', 34) if lang == 'en' else F('WhyTeluguBlack.ttf', 34); tw = tf.getlength(tag)
    d.rounded_rectangle((W - 80 - tw - 56, 118, W - 80, 190), radius=36, fill=(10, 10, 10, 235), outline=(120, 90, 30), width=2); d.text((W - 80 - tw / 2 - 28, 154), tag, font=tf, fill=AMBER, anchor='mm')
    if lang == 'en':
        txt(im, 'NO FLAME INSIDE', (W // 2, 1290), F('SpaceMono-Bold.ttf', 46), CREAM)
        for i, l in enumerate(['SO WHERE DOES', 'THE HEAT COME FROM?']): txt(im, l, (W // 2, 1370 + i * 140), fit(l, 'ArchivoBlack-Regular.ttf', 124, 960), AMBER)
        txt(im, 'INSIDE A MICROWAVE', (W // 2, 1680), F('SpaceMono-Bold.ttf', 42), CREAM)
    else:
        txt(im, 'లోపల మంటే లేదు', (W // 2, 1270), F('WhyTeluguBlack.ttf', 56), CREAM)
        for i, l in enumerate(['మరి ఆ వేడి', 'ఎక్కడిది?']): txt(im, l, (W // 2, 1355 + i * 160), fit(l, 'WhyTeluguBlack.ttf', 128, 960), AMBER)
        txt(im, 'మైక్రోవేవ్ లోపల ఏం జరుగుతుంది', (W // 2, 1690), F('WhyTeluguBlack.ttf', 50), CREAM)
    im.convert('RGB').save(out, quality=92)
cover('en', '/home/claude/mw/final/cover_Microwave_EN.jpg'); cover('te', '/home/claude/mw/final/cover_Microwave_TE.jpg')
