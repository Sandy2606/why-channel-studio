"""Mosquito covers EN/TE (BR-08): the macro hook (a mosquito on an arm, no face), WHY? logo, the question,
an amber 'YOUR SMELL' marker (the film's subject). Key content inside the Instagram 3:4 crop (y 240–1680)."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import os, math
W, H = 1080, 1920; REPO = '/home/claude/why-channel-studio'; OUT = '/home/claude/mosq/final'; os.makedirs(OUT, exist_ok=True)
FONT = {'archivo': f'{REPO}/brand/fonts/ArchivoBlack-Regular.ttf', 'mono': f'{REPO}/brand/fonts/SpaceMono-Bold.ttf', 'te': f'{REPO}/pipeline/why_engine/engine/fonts/WhyTeluguBlack.ttf'}
F = lambda n, s: ImageFont.truetype(FONT[n], s)
AMBER, CREAM = (255, 178, 36), (244, 241, 234)
def txt(im, s, xy, font, fill, sh=10):
    o = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(o).text((xy[0], xy[1] + sh), s, font=font, fill=(0, 0, 0, 230), anchor='mm')
    im.alpha_composite(o.filter(ImageFilter.GaussianBlur(10))); ImageDraw.Draw(im).text(xy, s, font=font, fill=fill, anchor='mm')
def fit(s, fn, size, maxw):
    f = F(fn, size)
    while ImageDraw.Draw(Image.new('L', (1, 1))).textlength(s, font=f) > maxw: size -= 4; f = F(fn, size)
    return f
def marker(im, x, y, r=34):
    o = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(o)
    d.ellipse([x - r * 2.4, y - r * 2.4, x + r * 2.4, y + r * 2.4], fill=AMBER + (60,))
    for j in (-1, 0, 1):
        pts = [(x + j * r * 1.05 + math.sin(u / 13 * 7 + j * 2) * r * .45 * (.4 + u / 13), y - r * 1.3 - u / 13 * r * 5.2) for u in range(14)]
        d.line(pts, fill=AMBER + (235,), width=int(r * .28), joint='curve')
    d.ellipse([x - r * 1.25, y - r * 1.25, x + r * 1.25, y + r * 1.25], fill=CREAM); d.ellipse([x - r, y - r, x + r, y + r], fill=AMBER)
    im.alpha_composite(o)
def cover(lang):
    base = Image.open('/home/claude/private_refs/mosq/M_frame.png').convert('RGB').resize((W, H), Image.LANCZOS)
    base = ImageEnhance.Contrast(ImageEnhance.Color(base).enhance(1.08)).enhance(1.05); im = base.convert('RGBA')
    v = Image.new('RGBA', (W, H)); vd = ImageDraw.Draw(v)
    for y in range(H): a = int(225 * max(0, 1 - y / 900) ** 1.5 + 170 * max(0, (y - 1500) / 420) ** 1.4); vd.line([(0, y), (W, y)], fill=(8, 9, 11, min(255, a)))
    im.alpha_composite(v); d = ImageDraw.Draw(im); wf = F('archivo', 52)
    d.text((64, 290), 'WHY', font=wf, fill=CREAM, anchor='lm'); d.text((64 + wf.getlength('WHY'), 290), '?', font=wf, fill=AMBER, anchor='lm')
    if lang == 'en':
        txt(im, 'WHY ALWAYS', (W // 2, 450), fit('WHY ALWAYS', 'archivo', 150, 990), CREAM)
        txt(im, 'ME?', (W // 2, 610), fit('ME?', 'archivo', 190, 990), AMBER, 14)
        txt(im, 'NOT SWEET BLOOD.', (W // 2, 1560), fit('NOT SWEET BLOOD.', 'archivo', 64, 960), CREAM)
    else:
        txt(im, 'నన్నే', (W // 2, 450), fit('నన్నే', 'te', 170, 990), CREAM)
        txt(im, 'ఎందుకు?', (W // 2, 630), fit('ఎందుకు?', 'te', 190, 990), AMBER, 14)
        txt(im, 'తీపి రక్తం కాదు.', (W // 2, 1560), fit('తీపి రక్తం కాదు.', 'te', 74, 960), CREAM)
    marker(im, 560, 1180)
    d = ImageDraw.Draw(im); d.text((W // 2, H - 60), 'DRAMATIZED' if lang == 'en' else 'నాటకీయ దృశ్యం', font=F('mono' if lang == 'en' else 'te', 22), fill=(225, 225, 225), anchor='mm')
    im.convert('RGB').save(f'{OUT}/cover_Mosquito_{lang.upper()}.jpg', quality=92)
for l in ('en', 'te'): cover(l)
print('covers ok')
